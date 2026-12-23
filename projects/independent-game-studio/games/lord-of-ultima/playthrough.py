"""Offline Chromium. Only visible controls, downloads and the normal game clock."""
import os, re, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as pw, tempfile.TemporaryDirectory() as profile:
    errors=[]
    def launch():
        ctx=pw.chromium.launch_persistent_context(profile,executable_path=os.getenv('CHROME'),offline=True,viewport={'width':1366,'height':768})
        p=ctx.pages[0]
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.set_default_timeout(5000)
        p.goto(Path('index.html').resolve().as_uri())
        return ctx,p

    ctx,p=launch()
    def click(name,n=0):
        p.get_by_role('button',name=name,exact=True).nth(n).click()
    def advance(hour):
        click('10×')
        expect(p.locator('#hud')).to_contain_text(f'Час {hour}',timeout=30000)
        click('Пауза')
        print(hour,p.locator('#hud').inner_text().replace('\n',' '),flush=True)
    def hire(unit,n):
        for _ in range(n//5): click('+5',unit)
        for _ in range(n%5): click('Нанять',unit)
    def send(xy):
        click(xy)
        click('Отправить')
        expect(p.locator('#msg')).to_contain_text('Приказ принят')
    def export():
        with p.expect_download() as download: click('Экспорт JSON')
        return download.value.path().read_bytes()
    try:
        p.locator('#town').fill('Amber')
        p.locator('#seed').fill('2312')
        click('Начать на паузе')
        for kind in ['Лесоруб','Каменоломня','Рудник','Ферма','Казарма','Особняк']:
            click(kind)
            expect(p.locator('#left h3').last).to_contain_text(kind)
            p.get_by_role('button',name=re.compile('^Доход ')).click()
            click('Построить')
        advance(7)
        click('Карта и армия')
        hire(0,10)
        click('Вся армия')
        send('5·3')
        saved=export()
        ctx.close()
        ctx,p=launch()
        assert export()==saved
        advance(10)
        click('Академия')
        p.get_by_role('button',name=re.compile('^Доход ')).click()
        click('Построить')
        click('Карта и армия')
        click('Вся армия')
        send('6·5')
        advance(17)
        hire(4,1)
        p.locator('#left').get_by_text('+',exact=True).first.click()
        click('Все',4)
        send('2·4')
        advance(22)
        expect(p.locator('#nav')).to_contain_text('Форт')
        for hour in [26,30,34,38,42]:
            hire(0,8)
            advance(hour)
        hire(4,1)
        hire(3,2)
        click('Вся армия')
        send('8·8')
        click('10×')
        expect(p.locator('#right h2')).to_have_text('Победа',timeout=24000)
        p.screenshot(path='victory.png')
        assert not errors,errors
        print('PASS',p.locator('#right').inner_text())
    except Exception:
        print(errors,p.locator('body').inner_text()[-1200:])
        p.screenshot(path='failure.png')
        raise
    finally:
        ctx.close()
