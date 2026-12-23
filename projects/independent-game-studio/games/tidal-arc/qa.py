import os
from playwright.sync_api import sync_playwright
from pathlib import Path
import datetime
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME'))
 print(datetime.datetime.now(datetime.timezone.utc),b.version,flush=True)
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(viewport=dict(width=375 if mobile else 1280,height=812 if mobile else 900),has_touch=mobile,is_mobile=mobile,offline=True)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.goto(Path('TidalArc.html').resolve().as_uri())
  ev=p.evaluate
  assert ev('document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path='touch.png' if mobile else 'desktop.png')
  if mobile:
   p.tap('#next');p.tap('#mode')
  else:
   p.keyboard.press('ArrowRight');p.keyboard.press('q')
  assert ev('s.steps===2&&s.bur&&actor().x===122')
  before=ev('s');p.reload();assert ev('s')==before
  p.click('#reset')
  assert ev('s.steps===3&&!s.bur')
  for i in range(18):
   if ev('s.end'):break
   a,power=([75,25] if mobile else ev('''() => {let best=1e6,out;for(let a=23;a<=54;a+=3)for(let p=36;p<=100;p++){let {x,y}=trace(a,p).at(-1);for(let u of s.u.slice(2))if(u.hp){let d=hypot(x-u.x,y-Y(u))+u.hp;if(d<best){best=d;out=[a,p]}}}return out}'''))
   for name,n in [('angle',a),('power',power)]:
    p.locator('#'+name).fill(str(n))
   if not mobile and not i:p.keyboard.press('q')
   print('aim',a,power,flush=True)
   if mobile:p.tap('#fire')
   else:p.keyboard.press('Space')
   if not i:
    p.wait_for_function('side()===1&&!busy')
    before=ev('s');p.reload();assert ev('s')==before
   p.wait_for_function('!busy&&(s.end||!side())',timeout=8000)
   print(mobile,i,ev('[s.u.map(u=>u.hp),s.note,s.end]'),flush=True)
  assert ev('s.end')==('Поражение' if mobile else 'Победа')
  assert ev('s.h.some((v,i)=>v>fresh().h[i])')
  p.reload();assert ev('!!s.end&&$("panel").disabled')
  p.click('#reset');assert ev('!s.end&&s.round===1')
  p.close()
 assert not errors,errors
 print('PASS offline keyboard victory, touch loss, terrain, reset, save, AI resume, terminal lock, width, zero page errors')
