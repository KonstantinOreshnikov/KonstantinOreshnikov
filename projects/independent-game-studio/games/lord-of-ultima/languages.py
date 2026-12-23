"""Check rendered text, map navigation and persistence, without engine hooks."""
import os,re
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv("CHROME"))
    errors=[]
    for lang,launch,army,log,city in [
        ('en','Start paused','Map and army','Chronicle','Amberford'),
        ('az','Fasilədə başla','Xəritə və ordu','Salnamə','Kəhrəba')]:
        p=browser.new_page(offline=True,viewport=dict(width=1366,height=768))
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_default_timeout(8000)
        p.goto(Path('index.html').resolve().as_uri())
        def check(stage):
            text=p.locator('body').inner_text()
            untranslated=[s for s in text.splitlines() if re.search('[А-яЁё]',s)]
            if untranslated: errors.append((lang,stage,untranslated))
            assert p.locator('footer').bounding_box()['y']<768
            p.screenshot(path=f'{lang}-{stage}.png')
        p.locator('#setup select.language').select_option(lang)
        check('launch')
        p.get_by_text(launch,exact=True).click()
        check('city')
        assert p.locator('.pick').count()==3
        p.reload()
        assert p.locator('footer select').input_value()==lang
        for name,stage in [(army,'army'),(log,'log'),(city,'return')]:
            p.get_by_role('button',name=name,exact=True).click()
            check(stage)
        p.locator('footer select').select_option('ru')
        assert 'Мастерская' in p.locator('#left').inner_text()
        p.close()
    assert not errors,errors
    print('EN/AZ PASS')
