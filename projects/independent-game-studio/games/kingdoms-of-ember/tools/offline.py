"""Run with Python Playwright and system Chromium."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
errors = []
with TemporaryDirectory() as profile, sync_playwright() as pw:
    def launch(file):
        global browser, page, js
        browser = pw.chromium.launch_persistent_context(profile, executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'), offline=True)
        page = browser.pages[0]
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.on('request', lambda r: errors.append(r.url) if r.url.startswith('http') else None)
        page.goto(file.as_uri())
        js = page.evaluate
        assert js('G.map.length===192 && W===16 && H===12')
        print(browser.browser.version, file.name)

    launch(next(root.glob('history/*/*.html')))
    browser.close()
    file = next(root.glob('dist/*.html'))
    launch(file)
    def tile(x,y):
        box = page.locator('#board').bounding_box()
        page.mouse.click(box['x']+(x+.5)*box['width']/16,box['y']+(y+.5)*box['height']/12)

    tile(3,4)
    tile(5,5)
    assert js('buildingAt(5,5).owner===0')
    tile(2,3)
    tile(2,4)
    tile(2,3)
    page.locator('#recruit button:enabled').first.click(timeout=2000)
    assert js('G.gold[0]<850 && G.units.length===9')
    page.click('#endTurn')
    page.click('#modalActions button:first-child')
    page.wait_for_function('G.turn===2 && G.side===0',timeout=3000)
    with page.expect_download() as download:
        page.click('#btnExport')
    snapshot = download.value.path().read_bytes()
    page.click('#btnNew')
    page.click('#modalActions button:first-child')
    page.set_input_files('#loadFile',dict(name='save.json',mimeType='application/json',buffer=snapshot))
    page.wait_for_function('G.turn===2',timeout=3000)
    assert js('G') == __import__('json').loads(snapshot)
    before = js('G')
    browser.close()
    launch(file)
    assert before == js('G')
    print('capture, recruit, turn and restart PASS')
    js("newGame(0);startSide(1);save()")
    page.reload()
    assert js('G.turn===2 && G.side===0')
    js("newGame(0);Object.assign(G.units[5],{x:4,y:5});render()")
    tile(4,4)
    tile(4,5)
    assert js('G.units[3].acted && G.units[5].hp<UT.soldier.hp && G.units[3].hp<UT.spear.hp')
    for i in range(4):
        for d in ['easy','normal','hard']:
            print(i,d,js("""([i,d])=>{
                newGame(i,d)
                if(G.scenario!==i || G.map.length!==192)throw Error('scenario')
                for(let n=0;n<400&&!G.result;n++){
                    aiTurn(G.side)
                    if(!G.result)startSide(1-G.side)
                }
                if(!G.result || !validateGame(G))throw Error('unfinished or invalid')
                return [G.result,G.turn,G.kills]
            }""",[i,d]))
    js("""newGame(1); G.units=G.units.filter(u=>u.x!==13||u.y!==8);
        Object.assign(G.units[1],{x:13,y:8}); captureUnit(G.units[1])""")
    assert js("G.result==='win'")
    page.wait_for_selector('#overlay',timeout=2000)
    page.keyboard.press('Escape')
    page.click('#endTurn',timeout=2000)
    assert page.is_visible('#overlay')
    browser.close()
    launch(file)
    assert js("G.result==='win'") and page.is_visible('#overlay'), 'missing campaign continuation'
    page.click('#modalActions button:first-child')
    assert js('G.scenario===2 && G.wins===1')
    js("G.buildings[0].owner=1;checkFinish()")
    browser.close()
    launch(file)
    assert js("G.result==='lose'") and page.is_visible('#overlay')
    page.click('#modalActions button:first-child')
    assert js('G.scenario===2 && !G.result')
    browser.close()
    assert not errors, errors
    print('campaign and retry PASS')
