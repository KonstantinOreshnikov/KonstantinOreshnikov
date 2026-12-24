"""Touch and language checks using Chromium mobile emulation."""
import os,re
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROME'))
    errors=[]
    for code,army,east,trade,sell in [('ru','Карта и армия','Восток','Торговля','Продать'),('en','Map and army','East','Trade','Sell'),('az','Xəritə və ordu','Şərq','Ticarət','Sat')]:
        p=browser.new_page(offline=True,viewport=dict(width=390,height=844),is_mobile=True,has_touch=True)
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_default_timeout(10000)
        p.goto(Path('index.html').resolve().as_uri())
        def tap(name):
            p.get_by_role('button',name=name,exact=True).first.tap()
        def check(stage):
            if code!='ru':
                assert not re.search('[А-яЁё]',p.locator('body').inner_text()),p.locator('body').inner_text()
            assert p.locator("body").evaluate("b=>b.scrollWidth<=window.innerWidth+1")
            p.screenshot(path=f'mobile-{code}-{stage}.png',full_page=True)
        p.locator('#setup select.language').select_option(code)
        p.locator('#setup button').first.tap()
        tap(army)
        tap(east)
        tap('Ⅱ 3·4')
        assert 'Ⅱ 3·4' in p.locator('#right h3').first.inner_text()
        check('east')
        tap(trade)
        tap(sell)
        assert p.get_by_role('button',name=sell,exact=True).count()==0
        check('trade')
        print(code,'PASS',flush=True)
        p.close()
    assert not errors,errors
