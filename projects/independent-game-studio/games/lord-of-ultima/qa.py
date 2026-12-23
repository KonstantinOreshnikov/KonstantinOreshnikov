import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROME'))
    page = browser.new_page(viewport={'width':1366,'height':768}, offline=True)
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_default_timeout(12000)
    page.goto(Path('index.html').resolve().as_uri())
    page.get_by_text('Начать на паузе').click()
    assert page.locator('.cell').count()==441,errors
    page.screenshot(path='city.png')
    page.get_by_text('Доход ',exact=False).first.click()
    page.get_by_text('Построить',exact=True).click()
    saved=page.evaluate('JSON.stringify(world)')
    page.reload()
    assert saved==page.evaluate('JSON.stringify(world)')
    page.get_by_text('Карта и армия').click()
    assert page.locator('.cell').count()==100
    page.screenshot(path='region.png')
    assert not errors,errors
    page.locator('.cell').nth(31).click()
    assert page.locator('#right').inner_text().find('Нужен барон')>=0
    page.get_by_text('Янтарск',exact=True).click()
    page.get_by_text('×',exact=True).click()
    assert page.evaluate("world.cities[0].q.length")==0
    with page.expect_download() as event:
        page.get_by_text('Экспорт JSON').click()
    data=event.value.path().read_bytes()
    page.get_by_text('Построить',exact=True).click()
    assert page.evaluate('world.cities[0].q.length')==1
    page.on('dialog',lambda d:d.accept())
    page.locator('input[type=file]').set_input_files(dict(name='save.json',mimeType='application/json',buffer=data))
    page.wait_for_function("world.cities[0].q.length===0 && world.seed===2312")
    assert page.evaluate('JSON.stringify(world)')==data.decode()
    assert not errors,errors
    print('offline UI PASS',browser.version)
