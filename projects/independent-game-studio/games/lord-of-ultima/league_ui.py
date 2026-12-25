"""Unmodified file entry point, ordinary controls, 10x clock and JSON exports."""
import os, re, json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
width=int(sys.argv[1])
phone=width==375
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get("CHROME"))
    p=b.new_page(offline=True,viewport=dict(width=width,height=812 if phone else 900),has_touch=phone,is_mobile=phone)
    errors=[]
    p.on("pageerror",lambda e:errors.append(str(e)))
    p.set_default_timeout(12000)
    def start(path):
        p.goto(Path(path).resolve().as_uri())
        p.locator('#town').fill('Amber')
        click('Начать на паузе')
    def tap(el):
        if phone:el.tap()
        else:el.click()
    def click(name,n=0):
        tap(p.get_by_role('button',name=name,exact=True).nth(n))
    def snap(stage):
        assert p.locator('body').evaluate('e=>e.scrollWidth<=innerWidth+1')
        p.screenshot(path=f'league-{width}-{stage}.png',full_page=phone)
    def export():
        with p.expect_download() as req:click("Экспорт JSON")
        return req.value.path().read_bytes()
    def advance(hour):
        click('10×')
        expect(p.locator('#hud')).to_contain_text('Час '+str(hour),timeout=35000)
        click('Пауза')
        print('hour',hour,flush=True)
    def build(kind):
        click(kind)
        tap(p.get_by_role('button',name=re.compile('^Доход ')).first)
        click('Построить')
    try:
        start(os.environ['AMBER_021'])
        snap('old')
        build('Лесоруб')
        old=export()
        p.goto(Path("index.html").resolve().as_uri())
        if p.locator("#setup").is_visible():click("Начать на паузе")
        else:
            assert json.loads(export())==dict(json.loads(old),version=3,pacts=[dict(city=None,trust=0,trip=None)]*4)
            click("Новая игра")
            click("Начать на паузе")
        p.once('dialog',lambda d:d.accept())
        p.locator('input[type=file]').set_input_files(dict(name='021.json',mimeType='application/json',buffer=old))
        expect(p.locator('#hud')).to_contain_text('1/6')
        migrated=json.loads(export())
        assert migrated.pop('pacts')==[dict(city=None,trust=0,trip=None)]*4
        assert migrated==dict(json.loads(old),version=3)
        print('migration PASS',flush=True)
        for k in ['Каменоломня','Рудник','Ферма','Казарма','Особняк']:build(k)
        advance(7)
        build('Академия')
        click('Лига')
        click('Выбрать · 80')
        click('Дар · 200 → 1/2')
        saved=export()
        assert json.loads(saved)['pacts'][0]['trip']
        p.reload()
        assert export()==saved
        advance(10)
        click('Лига')
        snap('terms')
        click('Договор · 350 + 90 золота → 2/2')
        click('Карта и армия')
        click('Нанять',0)
        click('Нанять',4)
        click('Вся армия')
        click('Восток')
        click('Ⅱ 3·4')
        click('Отправить')
        advance(21)
        click('Форт Ⅱ 3·4')
        build('Рудник')
        advance(26)
        click('Лига')
        click('Выбрать · 80')
        click('Дар · 200 → 1/2')
        advance(30)
        click('Лига')
        click('Договор · 350 + 90 золота → 2/2')
        advance(35)
        click('Лига')
        snap('charters')
        click('Основать лигу · 400')
        expect(p.locator('#right')).to_contain_text('Торговая победа')
        snap('victory')
        p.reload()
        result=json.loads(export())
        assert result['leagueWin'] and result['end']=='Победа'
        assert not any(('Amber →' in row or 'Форт Ⅱ' in row) and any(x in row for x in ['Набег','Грабёж','Штурм','Осада']) for row in result['log'])
        assert result['players'][0]['gold']==472
        assert [pact['trust'] for pact in result['pacts']]==[2,0,2,0]
        assert not errors,errors
        print('Trade victory PASS',width,result['h'],result['players'][0]['gold'],flush=True)
    except Exception:
        print(errors,p.locator('body').inner_text()[-1100:])
        p.screenshot(path=f'league-{width}-failure.png',full_page=True)
        raise
