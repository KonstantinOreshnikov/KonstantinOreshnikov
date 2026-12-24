from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 p.goto(Path('SolarRicochet.html').resolve().as_uri())
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 ev=p.evaluate
 print('PASS physics, steering speeds',ev(Path('physics.js').read_text()))
 print('PASS prism, cascade, streak cap, shield, slow and 5 FPS schedules',ev(Path('extra.js').read_text()))
 for i in range(4):
  logs=ev(Path('sim.js').read_text(),i)
  print(i,logs)
  assert len(logs)==12 and logs[-1][1]=='won' and ev('valid(s)')
 p.reload()
 p.wait_for_function('stamp>0&&s.mode==="won"')
 p.screenshot(path='win.png')
 p.click('#go')
 assert ev('valid(s)&&s.n===0&&s.mode==="ready"')
 print('PASS victory reload and new game')
 for val in ['bad','{}','{"v":3}']:
  p.evaluate("""val=>{onblur=onpagehide=document.onvisibilitychange=null;localStorage.setItem(K,val)}""",val)
  p.reload()
  assert ev('valid(s)&&notice.length>0')
 assert not errors,errors
 print('PASS damaged saves, zero page errors')
