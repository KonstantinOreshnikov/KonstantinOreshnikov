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
  p.set_default_timeout(75000)
  p.goto(Path('NightViaduct.html').resolve().as_uri())
  ev=p.evaluate
  p.wait_for_function('stamp>0')
  assert ev('valid(s)&&document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path='phone.png' if mobile else 'garage.png')
  if mobile:
   p.tap('#start');p.tap('#left');p.tap('#left')
   p.wait_for_function('s.race.x===0')
   p.tap('#start');snap=ev('s')
   assert ev('paused&&valid(s)')
   p.reload();assert ev('s')==snap and ev('paused')
   p.tap('#start')
   p.screenshot(path='race-phone.png')
   p.wait_for_function('s.mode==="loss"')
   print('mobile',ev('[s.mode,s.race.crashes,s.race.gate,s.money]'))
   assert ev('s.race.crashes>0&&!s.money')
   p.screenshot(path='loss.png')
   p.tap('#start');assert ev('s.mode==="play"&&s.race.crashes===0')
   p.tap('#garage')
   p.set_viewport_size(dict(width=800,height=360))
   assert ev('s.mode==="garage"&&document.documentElement.scrollWidth<=innerWidth')
   print('PASS mobile boundary pause reload contact defeat replay')
  else:
   for k in range(3):
    if k==1:
     p.select_option('#car',index=1);p.click('#buy')
     assert ev('s.money===80&&s.car===1')
    if k==2:
     p.click('#motor');p.click('#tires')
     assert ev('s.motor[1]===1&&s.tires[1]===1&&s.money===370')
    p.keyboard.press('Enter');p.keyboard.press('ArrowRight')
    p.wait_for_function('s.race.t>190')
    p.keyboard.down('Space')
    p.wait_for_function('s.race.boost')
    if k:p.wait_for_function('s.race.z>track().len*.31');p.keyboard.press('ArrowRight')
    p.screenshot(path='track'+str(k)+'.png')
    p.wait_for_function('s.mode!=="play"')
    p.keyboard.up('Space')
    print('keyboard',k,ev('[s.mode,rank(),s.race.t,s.race.crashes,s.money,s.won]'))
    assert ev('s.won')==k+1 and ev('rank()===1&&valid(s)')
    snap=ev('s');p.reload();assert ev('s')==snap
    if k==2:p.screenshot(path='champion.png')
    p.click('#start')
   assert ev('s.mode==="garage"&&s.won===3&&s.money===1270')
   print('PASS career, purchases, upgrades, nitro, finish reload and single rewards')
  p.close()
 assert not errors,errors
