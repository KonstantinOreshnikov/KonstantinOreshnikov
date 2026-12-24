from playwright.sync_api import sync_playwright
from pathlib import Path
import os,datetime
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 print(b.version,datetime.datetime.now(datetime.timezone.utc))
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=360 if mobile else 1280,height=780 if mobile else 850))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(10000)
  p.goto(Path('SolarRicochet.html').resolve().as_uri())
  ev=p.evaluate
  p.wait_for_function('stamp>0')
  assert ev('valid(s)&&document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path='phone.png' if mobile else 'pc.png')
  if mobile:
   p.tap('canvas',position={'x':85,'y':210})
   p.wait_for_function('s.x<145')
   p.tap('#go')
  else:
   p.keyboard.down('ArrowLeft');p.wait_for_function('s.x<145');p.keyboard.up('ArrowLeft')
   p.keyboard.press('Space')
  p.wait_for_function('s.mode==="play"&&s.clock>20')
  p.click('#go')
  assert ev('paused')
  snap=ev('s');p.reload()
  assert ev('s')==snap and ev('paused')
  p.click('#go')
  p.wait_for_function('s.points>0')
  p.screenshot(path='flight-phone.png' if mobile else 'flight.png')
  p.click('#retry')
  assert ev('s.mode==="ready"&&s.lives===3&&!s.points')
  print('PASS viewport movement launch pause exact reload hit and restart',mobile)
  if not mobile:p.close()
 p.set_viewport_size(dict(width=812,height=375))
 assert ev('document.documentElement.scrollWidth<=innerWidth')
 p.set_viewport_size(dict(width=360,height=780))
 print('PASS landscape width')
 for i in range(3):
  p.tap('#go')
  p.wait_for_function('s.mode==="play"')
  p.tap('canvas',position={'x':10,'y':300})
  p.wait_for_function('s.mode!=="play"')
  print('miss',i,ev('[s.mode,s.lives,s.points]'))
  if ev('s.mode==="ready"'):
   p.tap('canvas')
   p.wait_for_function('Math.abs(s.x-210)<2')
 assert ev('s.mode==="lost"')
 p.reload();p.wait_for_function('s.mode==="lost"&&stamp>0')
 p.screenshot(path='lost.png')
 p.tap('#go')
 assert ev('valid(s)&&s.lives===3&&s.mode==="ready"')
 print('PASS defeat and replay')
 assert not errors,errors
