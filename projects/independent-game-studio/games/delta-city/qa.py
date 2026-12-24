from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 print(b.version)
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=375 if mobile else 1320,height=812 if mobile else 940))
  p.on('dialog',lambda d:d.accept())
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(Path('DeltaCity.html').resolve().as_uri())
  ev=p.evaluate
  def go(*ids):
   for i in ids:(p.tap if mobile else p.click)('#'+i)
  def put(k,*cells):go('b'+str(k),*['m'+str(i) for i in cells])
  def run(n):go(*['tick']*n)
  def info():return ev('[s.t,s.p,s.c,s.state,model(s).net,model(s).mood]')
  assert ev('document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path='touch.png' if mobile else 'start.png',full_page=True)
  p.select_option('#tax','22');run(2);assert ev('s.p===200&&s.c>310')
  p.select_option('#tax','6');run(2);assert ev('s.p===370')
  print('PASS high tax exodus and low tax recovery');go('reset')
  go('copy');put(9,25);run(1)
  assert ev('s.p===250&&model(s).jobs===140')
  put(1,25);run(1);assert ev('s.p>250')
  go('load');assert ev('s.t===0&&s.c===310')
  print('PASS road break repair manual')
  put(2,19,20);put(3,21);put(7,33);put(5,34);put(6,35)
  p.select_option('#fund','0');low=ev('model(s).bonus')
  p.select_option('#fund','1');assert ev('model(s).bonus')>low
  run(7);print(info())
  put(10,6);money=ev('s.c');go('m7');assert ev('s.c')==money
  put(1,30);put(3,22);put(8,18)
  print(info())
  assert ev('s.m[18]===12&&model(s).jobs===420')
  run(1);snap=ev('s');p.reload();assert ev('s')==snap
  run(1);assert ev('model(s).jobs===650&&model(s).smoke===0')
  for _ in range(15):
   if ev('!live()'):break
   run(1)
  print(info());assert ev('s.state==="won"')
  p.screenshot(path='phone-win.png' if mobile else 'win.png',full_page=True)
  go('again')
  assert ev('()=>{for(let i=0;i<2000;i++){step(s);if(s.state!=="free"||s.p!==1000||s.c<0)return false}return true}')
  print('PASS growth retrofit reload victory +2000')
  go('reset');put(6,0,1,2,3,4,5,8);put(2,9)
  p.select_option('#tax','6');run(2);print(info());assert ev('s.d===2')
  go('copy','aid');put(9,0,1,2,3,4,5,8,9);p.select_option('#tax','10');run(2)
  assert ev('!s.d&&model(s).net>0&&s.aid')
  go('load','tick');assert ev('s.state==="debt"')
  go('again');run(24);assert ev('s.state==="time"')
  print('PASS fiscal recovery bankruptcy deadline')
  go('again','tick')
  ev("let a={...s,v:1};delete a.f;delete a.aid;localStorage.setItem(key,JSON.stringify(a))")
  p.reload();assert ev('s.v===3&&s.t===1&&s.aid&&s.f===1')
  run(1);ev("localStorage.setItem(key,'{')");p.reload();assert ev('s.t===1')
  ev("localStorage.setItem(key,'{}');localStorage.setItem(key+'B','null')");p.reload();assert ev('s.t===0')
  print('PASS synthetic v1 migration backup fallback')
  p.close()
 assert not errors,errors
 print('PASS no page errors')
