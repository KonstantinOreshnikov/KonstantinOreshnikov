from playwright.sync_api import sync_playwright
from pathlib import Path
import os,datetime
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 print(b.version,datetime.datetime.now(datetime.timezone.utc))
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport={'width':375 if mobile else 1280,'height':812 if mobile else 900})
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.goto(Path('IronBastion.html').resolve().as_uri())
  ev=p.evaluate
  p.wait_for_function('stamp>0')
  assert ev('valid(s)&&s.mode==="start"&&document.documentElement.scrollWidth<=innerWidth')
  if mobile:
   p.tap('#go');p.tap('#west');p.tap('#fire')
  else:
   p.keyboard.press('Enter');p.keyboard.press('ArrowLeft');p.keyboard.press('Space')
  p.wait_for_function('s.tick>2')
  assert ev('s.p.i===171&&s.en.length===1&&s.p.d===3')
  p.screenshot(path='mobile.png' if mobile else 'desk.png')
  p.click('#go')
  snap=ev('s')
  p.reload()
  assert ev('s')==snap and ev('paused')
  p.click('#go')
  p.wait_for_function('s.tick>'+str(snap['tick']))
  p.keyboard.down("Space");p.keyboard.press("ArrowRight");p.keyboard.up("Space")
  assert ev("s.p.i===171&&s.p.d===1")
  p.click('#reset')
  assert ev('s.tick===0&&s.mode==="start"')
  p.select_option('#arena',index=2)
  assert ev('s.map===2')
  print('controls, pause, resume, reset, arena PASS',mobile)
  p.close()
 assert not errors,errors
