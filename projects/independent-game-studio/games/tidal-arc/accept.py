from playwright.sync_api import sync_playwright
from pathlib import Path
import os,time
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 print(b.version)
 errors=[]
 for width,height in [(1280,900),(375,812)]:
  p=b.new_page(offline=True,viewport=dict(width=width,height=height),has_touch=width<500,is_mobile=width<500)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(8500)
  ev=p.evaluate
  click=p.click if width>500 else p.tap
  p.goto(Path('TidalArc-0.2.0.html').resolve().as_uri())
  click('#next');click('#mode');snap=ev('s')
  p.goto(Path('TidalArc.html').resolve().as_uri())
  assert ev('s')==snap
  print(width,'migration PASS')
  labels=set()
  for i in [1,2,0]:
   p.select_option('#language',index=i)
   labels.add(p.inner_text('#fire'))
   assert p.title()==p.inner_text('h1')=='Tidal Arc' and ev('document.documentElement.scrollWidth')<=width and ev('s')==snap
  print(labels)
  assert len(labels)==3
  p.select_option('#rival',index=2);click('#lead')
  assert ev('s.turn===2&&s.lead===1')
  click('#fire');p.wait_for_function('!busy&&s.turn===0')
  assert ev('s.water===416')
  click('#fire');p.wait_for_function('!busy&&s.round===2&&side()===1')
  assert ev('s.water===406')
  snap=ev('s');p.reload();assert ev('s')==snap
  print('lead and tide PASS')
  p.select_option('#rival',index=0)
  click('#angleDown');click('#powerDown')
  assert ev('s.a===39&&s.p===87')
  a,v=ev('''()=>{let best=1e9,out;for(let a=28;a<=60;a++)for(let p=55;p<=100;p++){let {x,y}=trace(a,p).at(-1); for(let o of s.u.slice(2)){let d=hypot(x-o.x,y-Y(o));if(d<best){out=[a,p];best=d}}}return out}''')
  p.fill('#angle',str(a));p.fill('#power',str(v));click('#fire')
  p.wait_for_function('!!blast');p.wait_for_timeout(75)
  p.screenshot(path=f'damage{width}.png')
  print(a,v,ev('s.u.map(o=>o.hp)'))
  assert ev('s.u[2].hp+s.u[3].hp<200')
  p.wait_for_function('!busy&&s.round===2')
  snap=ev('s');p.reload();assert ev('s')==snap and not errors
  print('damage and reload PASS')
