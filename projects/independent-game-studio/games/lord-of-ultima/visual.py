"""Offline UI verification. AMBER_020 points at the original HTML."""
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
import os,json
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for width,height in [(375,812),(1280,900)]:
        phone=width==375
        errors=[]
        def run(path,label):
            p=b.new_page(viewport=dict(width=width,height=height),offline=True,has_touch=phone,is_mobile=phone)
            p.set_default_timeout(10000)
            p.on("pageerror",lambda e:errors.append(str(e)))
            p.goto(Path(path).resolve().as_uri())
            def button(name):return p.get_by_role('button',name=name,exact=True).first
            def click(name):
                el=button(name)
                if phone:el.tap()
                else:el.click()
            def snap(stage):
                p.screenshot(path=f'{label}-{width}-{stage}.png')
            def visible(el):
                x=el.bounding_box()
                assert x and x['x']>=0 and x['x']+x['width']<=width+.5 and x['y']>=0 and x['y']+x['height']<=height+.5,x
            def download():
                with p.expect_download() as d:click("Экспорт JSON")
                return d.value.path().read_bytes()
            visible(button('Начать на паузе'))
            snap('popup')
            click('Начать на паузе')
            assert p.locator('.cell').count()==441
            snap('city')
            if label=='after':
                visible(button('Построить'))
                visible(p.locator('#choice'))
                for word in ['Лесоруб','Лес 64','Камень 48']:
                    expect(p.locator('#choice')).to_contain_text(word)
                assert p.locator('body').evaluate('b=>b.scrollWidth<=innerWidth')
                assert p.locator('#zoom button').count()==3
                print(width,p.locator('#choice').inner_text(),button('Построить').bounding_box(),flush=True)
                click('+')
                click('9·9')
                expect(p.locator('.chosen')).to_have_attribute('aria-label','9·9')
                click('10·9')
                click('−')
            click("Построить")
            click("1×")
            expect(p.locator('#hud')).to_contain_text("Час 1",timeout=20000)
            click("Пауза")
            expect(p.locator('#hud')).to_contain_text('+55/ч')
            p.reload()
            expect(p.locator('#hud')).to_contain_text('+55/ч')
            snap('built')
            click("Карта и армия")
            assert p.locator('.cell').count()==100
            snap('map')
            if label=='after':
                assert p.locator('body').evaluate('b=>b.scrollWidth<=innerWidth')
                click('Новая игра')
                click('Вернуться')
                assert not p.locator('#setup').is_visible()
            data=download()
            p.close()
            return data
        old=run(os.environ['AMBER_020'],'before')
        new=run('index.html','after')
        assert dict(json.loads(old),version=3,pacts=[dict(city=None,trust=0,trip=None)]*4)==json.loads(new)
        p=b.new_page(offline=True,viewport=dict(width=width,height=height),has_touch=phone,is_mobile=phone)
        p.goto(Path('index.html').resolve().as_uri())
        p.locator('#setup button').first.click()
        p.once("dialog",lambda d:d.accept())
        p.locator("input[type=file]").set_input_files(dict(name="old.json",mimeType="application/json",buffer=old))
        expect(p.locator('#hud')).to_contain_text('+55/ч')
        assert not errors,errors
        print(width,"PASS",flush=True)
        p.close()
