from playwright.sync_api import sync_playwright
from pathlib import Path
import os,datetime
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 print(b.version,datetime.datetime.now(datetime.timezone.utc))
 errors=[]
 for mobile in [True,False]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=360 if mobile else 1280,height=800 if mobile else 850))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(11000)
  p.goto(Path('WindHouse.html').resolve().as_uri())
  ev=p.evaluate
  p.wait_for_function('stamp>0')
  p.screenshot(path='phone.png' if mobile else 'city.png')
  assert ev('valid(s)&&document.documentElement.scrollWidth<=innerWidth')
  if mobile:
   p.tap('#go');p.wait_for_function('!document.getElementById("pause").disabled');p.tap('canvas');p.keyboard.press('p')
   snap=ev('s')
   assert snap['mode']=='fall' and ev('paused')
   p.reload();assert ev('s')==snap and ev('paused')
   p.tap('#go')
   p.wait_for_function('s.mode==="swing"')
   assert ev('s.miss===1')
   for _ in range(2):
    p.wait_for_function('Math.abs(crane(s.t*dt).x-210)>117')
    p.tap('canvas')
    p.wait_for_function('s.mode==="swing"||s.mode==="lost"')
   assert ev('s.mode==="lost"&&s.miss===3')
   p.screenshot(path='lost.png')
   p.reload();p.tap('#go')
   assert ev('s.mode==="swing"&&s.miss===0')
   p.tap('#reset')
   assert ev('s.mode==="city"')
   print('PASS mobile flight restore, defeat, replay, reset')
  else:
   for k,n in enumerate([4,5,7,9]):
    p.keyboard.press('Space')
    if k==0:p.screenshot(path='crane.png')
    for i in range(n):
     p.wait_for_function('''()=>{let t=s.t*dt,d=crane(t),r=project(d);return s.mode==='swing'&&Math.abs(r.x-210-sway(t+r.seconds))<10}''')
     p.keyboard.press('Space')
     p.wait_for_function('!s.drop')
     assert ev('s.miss===0&&valid(s)')
    print('built',k,ev('[s.mode,totals()]'))
    assert ev('s.done.length')==k+1
    snap=ev('s');p.reload();assert ev('s')==snap
    p.wait_for_function('stamp>0')
    p.screenshot(path='city'+str(k+1)+'.png')
   assert ev('s.mode==="won"&&best===totals().points')
   p.click('#go');assert ev('s.mode==="city"&&best>0&&!s.done.length')
   print('PASS all four lots, victory, best score')
  p.close()
 assert not errors,errors
