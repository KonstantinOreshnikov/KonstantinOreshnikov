from playwright.sync_api import sync_playwright
from pathlib import Path
import os,datetime
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 print(b.version,datetime.datetime.now(datetime.timezone.utc))
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=375 if mobile else 1340,height=812 if mobile else 980))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(5000)
  p.goto(Path('GrainSail.html').resolve().as_uri())
  ev=p.evaluate
  def click(*ids):
   for i in ids:(p.tap if mobile else p.click)('#'+i)
  def days(n):
   for _ in range(n):click('day')
  assert ev('valid(s)&&document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path='phone.png' if mobile else 'start.png',full_page=True)
  click('t1','b5','t2','b6','t3','b7')
  assert ev('free(s)===0&&beds(s)===9')
  days(3)
  click('trade')
  p.select_option('#qty',label='5')
  click('sell')
  print('sale',ev('[s.coin,s.pop,s.bread,s.cloth]'))
  click('t4','unlock','t13','b8')
  days(2)
  assert ev('s.event===0')
  snap=ev('s');p.reload();assert ev('s')==snap
  click('yes','day','manual')
  assert ev('s.pop===8')
  click('trade');p.select_option('#qty',label='5');click('sell')
  days(2)
  if mobile:
   click('restore');assert ev('s.day===6&&s.pop===8')
   click('fast');p.wait_for_function('s.day===7');assert ev('s.debt===1&&!speed');click('trade','helpMe','fast','fast')
   assert ev('!speed')
   print('PASS touch market expansion reload manual and speed')
  else:
   days(2);p.select_option('#goods','wood');p.select_option('#qty',label='10');click('sell','sell')
   click('voyage','sail')
   assert ev('s.trip===4')
   days(2)
   snap=ev('s');p.reload();assert ev('s')==snap
   click('day','no','day')
   # storm
   print('home',ev('[s.day,s.pop,s.bread,s.coin,s.phase]'))
   assert ev('s.phase==="won"&&s.back&&valid(s)')
   p.screenshot(path='win.png',full_page=True)
   click('ending')
   assert ev('s.phase==="free"&&s.day===14')
   print('PASS desktop victory and sandbox storm')
   print('PASS rules and 1000 days',ev(Path('rules.js').read_text()))
   ev("onpagehide=null;localStorage.setItem(key,'{')");p.reload();assert ev('s.phase==="won"')
   ev("onpagehide=null;localStorage.setItem(key,'{}');localStorage.setItem(key+'.bak','null')");p.reload();assert ev('s.day===0')
   print('PASS backup and corrupt slots')
  p.close()
 assert not errors,errors
