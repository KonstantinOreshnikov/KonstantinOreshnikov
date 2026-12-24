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
    file = root/'dist/KingdomsOfEmber_v1.1.html'
    launch(file)
    def tile(x,y):
        page.locator('#board').scroll_into_view_if_needed()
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
    browser.close()
    file = root/'dist/KingdomsOfEmber_v1.2.html'
    launch(file)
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
    for i in range(6):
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
    print('migration and campaign PASS')
    launch(file)
    def chapter(i):
        page.click('#btnNew')
        page.locator('#modalActions button').nth(i-1).click()
        page.locator('#modalActions button').nth(1).click()
        assert js('G.scenario')==i and js('validateGame(G)')
    def end():
        page.click('#endTurn')
        if page.is_visible('#overlay') and not js('G.result'):
            page.locator('#modalActions button').first.click()
        page.wait_for_function('!lock && G.side===0',timeout=3000)
    js("newGame(3);G.buildings[1].owner=0;checkFinish()")
    page.locator('#modalActions button').first.click()
    assert js("G.scenario===4 && G.wins===1 && G.points.join()==='0,0'")
    js("""newGame(4);startSide(1);
        const patient=unitAt(13,7);
        patient.acted=true;
        patient.hp=30;
        Object.assign(patient,{x:13,y:6});
        aiTurn()""")
    assert js('unitAt(13,6).hp===60 && unitAt(12,6).acted')
    chapter(4)
    assert js("canStep(unitAt(4,2),5,2)===1 && canStep(unitAt(3,4),5,2)===3")
    js('unitAt(3,4).hp=50')
    tile(3,5)
    tile(3,4)
    assert js('unitAt(3,4).hp===80 && unitAt(3,5).acted')
    chapter(4)
    tile(4,2)
    tile(7,2)
    assert js('towns(0)===1')
    page.reload()
    assert js('towns(0)===1')
    end()
    assert js('G.points[0]===1')
    checkpoint = js('G')
    browser.close()
    launch(file)
    assert js('G') == checkpoint
    tile(7,2)
    tile(7,5)
    assert js('towns(0)===2 && !G.result')
    for _ in range(6):
        if js('G.result'): break
        end()
        print(js('[G.points,G.result]'))
    assert js("G.result==='win'")
    page.locator('#modalActions button').first.click()
    assert js('G.scenario===5 && G.wins===1')
    tile(2,3)
    tile(5,3)
    assert js('buildingAt(5,3).owner===0')
    tile(3,5)
    tile(4,3)
    tile(2,3)
    page.locator('button[onclick*="golem"]').click()
    assert js("unitAt(2,3).type==='golem'")
    page.locator('#board').scroll_into_view_if_needed()
    for i in range(8):
        assert not js('G.result')
        if js('unitAt(5,3)?.hp<145'):
            tile(4,3)
            tile(5,3)
        end()
    assert js("G.result==='win'")
    page.locator('#modalActions button').first.click()
    assert js('G.scenario===0')
    chapter(5)
    for _ in range(8):
        if js('G.result'): break
        end()
    assert js("G.result==='lose'")
    page.locator('#modalActions button').first.click()
    chapter(4)
    for i in range(25):
        if js('G.result'):
            break
        end()
    assert js("G.result==='lose'")
    print('UI defeat',js('[G.turn,towns(1)]'))
    page.locator('#modalActions button').first.click()
    page.set_viewport_size(dict(width=390,height=844))
    for lang in ['ru','en','az']:
        page.select_option('#lang',lang)
        print(lang,js('[document.documentElement.scrollWidth,cv.clientWidth]'))
        assert js('document.documentElement.scrollWidth<=390')
    page.locator('#board').scroll_into_view_if_needed()
    tile(4,2)
    tile(7,2)
    assert js('towns(0)===1')
    browser.close()
    assert not errors, errors
    print('campaign and retry PASS')
