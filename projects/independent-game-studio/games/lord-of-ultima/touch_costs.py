"""Check the fixed action bar with longer prices and different locales."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get("CHROME"))
    for lang in ["ru","en","az"]:
        p=b.new_page(offline=True,is_mobile=True,has_touch=True,viewport=dict(width=375,height=812))
        p.set_default_timeout(10000)
        p.goto(Path("index.html").resolve().as_uri())
        p.locator("#setup select.language").select_option(lang)
        p.locator("#setup button").first.tap()
        p.locator(".work button").last.tap()
        choice=p.locator("#choice")
        for el in [choice,choice.locator("p"),choice.locator("button")]:
            bb=el.bounding_box()
            assert bb['y']>=0 and bb['y']+bb['height']<=812.1 and bb['x']>=0 and bb['x']+bb['width']<=375,bb
            assert el.evaluate("e=>e.scrollWidth<=e.clientWidth+1")
        assert all(x in choice.locator('p').inner_text() for x in ['116','87','45','20'])
        print(lang,choice.inner_text(),flush=True)
        p.screenshot(path='price-'+lang+'.png')
        choice.locator('button').tap()
        assert '1/6' in p.locator('#hud').inner_text()
        p.close()
