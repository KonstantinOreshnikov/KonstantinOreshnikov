"""Exercise both non-Russian menus and the cash settlement choice."""
import re,os
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROME'))
    for code,build,hour,pause,tab,focus,gift,sell in [
        ('en','Build','Hour','Pause','League','Choose','Gift','Sell'),
        ('az','Tik','Saat','Fasilə','Liqa','Seç','Hədiyyə','Sat')]:
        p=b.new_page(offline=True,viewport=dict(width=1280,height=900))
        p.set_default_timeout(15000)
        p.goto(Path('index.html').resolve().as_uri())
        p.locator('#setup select.language').select_option(code)
        p.locator('#setup button').first.click()
        def click(name):
            p.get_by_role('button',name=name,exact=True).first.click()
        def wait(h):
            click('10×')
            expect(p.locator('#hud')).to_contain_text(f'{hour} {h}',timeout=25000)
            click(pause)
        click(build)
        wait(3)
        click(tab)
        click(focus+' · 80')
        click(gift+' · 200 → 1/2')
        wait(6)
        for side in ['left','right']:
            text=p.locator('#'+side).inner_text()
            assert not re.search('[А-яЁё]',text),text
        p.screenshot(path=f'league-{code}.png')
        click(sell+' 350 → 220 '+('gold' if code=='en' else 'qızıl')+' · 0/2')
        wait(9)
        expect(p.locator('#right')).to_contain_text('0/2')
        assert p.title().startswith('Amber Frontier')
        print(code,'cash PASS')
        p.close()
