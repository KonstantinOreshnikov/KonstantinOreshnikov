"""Offline Chromium. Only visible controls, downloads and the normal game clock."""
import os, re, tempfile, json
legacy=os.getenv("AMBER_011")
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

with sync_playwright() as pw, tempfile.TemporaryDirectory() as profile:
    errors=[]
    def launch(path="index.html"):
        ctx=pw.chromium.launch_persistent_context(profile,executable_path=os.getenv('CHROME'),offline=True,viewport={'width':1366,'height':768})
        p=ctx.pages[0]
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.set_default_timeout(10000)
        p.goto(Path(path).resolve().as_uri())
        return ctx,p

    ctx,p=launch(legacy or 'index.html')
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
        if os.getenv("RELOAD_TAB") and not legacy:
            p.reload()
        else:
            ctx.close()
            ctx,p=launch()
        if legacy:
            if p.locator("#setup").is_visible(): click("Начать на паузе")
            p.once("dialog",lambda d:d.accept())
            p.locator("input[type=file]").set_input_files(dict(name="old.json",mimeType="application/json",buffer=saved))
            expect(p.locator("#nav")).to_contain_text("Amber")
            before=json.loads(saved)
            assert before["version"]==1 and before["missions"]
            assert json.loads(export())==dict(before,version=3,cargo=[],pacts=[dict(city=None,trust=0,trip=None)]*4)
            print("Migration PASS",flush=True)
        else:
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
        if legacy:
            click("Восток")
            p.screenshot(path="east.png")
            send("Ⅱ 3·4")
            advance(27)
            expect(p.locator("#nav")).to_contain_text("Форт Ⅱ 3·4")
            click("Торговля")
            click("Продать")
            expect(p.locator("#left")).to_contain_text("Заказ выполнен")
            p.locator("#right").get_by_role("button",name=re.compile("^Лес ")).first.click()
            sent=export()
            m=json.loads(sent)["cargo"][0]
            assert m["to"]==132 and m["eta"]==9
            p.screenshot(path="cargo.png")
            p.reload()
            assert export()==sent
            advance(37)
            click("Форт Ⅱ 3·4")
            result=json.loads(export())
            assert result["cargo"][0]["eta"]==0
            print("Storage wait PASS",flush=True)
            click("Склад")
            p.get_by_role("button",name=re.compile("^Доход ")).click()
            click("Построить")
            advance(39)
            expect(p.locator("#hud")).to_contain_text("/ 2000")
            result=json.loads(export())
            assert not result["cargo"]
            assert sum("доставлено Лес 200" in s and "Форт Ⅱ" in s for s in result["log"])==1
            assert not errors,errors
            print("East PASS",flush=True)
            raise SystemExit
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
