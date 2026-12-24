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
  p.set_default_timeout(9000)
  p.goto(Path('TwinLights.html').resolve().as_uri())
  ev=p.evaluate
  p.wait_for_function('stamp>0')
  assert ev('valid(s)&&document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path='phone.png' if mobile else 'desktop.png')
  if mobile:
   for k in ['go','left','turn','down','go']:p.tap('#'+k)
   snap=ev('s')
   assert snap['piece']['x']==2 and snap['piece']['rot']==1 and snap['piece']['y']>=1
   p.reload();assert ev('s')==snap and ev('paused')
   p.tap('#again');p.tap('#go');p.tap('#drop')
   p.wait_for_function('s.phase==="clear"')
   assert ev('s.score===640')
   p.tap('#go')
   for j in range(20):
    if ev('s.phase==="lost"'):break
    p.tap('#drop')
    p.wait_for_function('["fall","lost"].includes(s.phase)')
   assert ev('s.phase==="lost"')
   p.screenshot(path='lost.png')
   p.reload();assert ev('s.phase==="lost"')
   p.tap('#go');assert ev('s.phase==="fall"&&s.n===1&&s.score===640')
   p.tap('#new');assert ev('s.phase==="ready"&&!s.score')
   p.set_viewport_size(dict(width=800,height=360))
   assert ev('document.documentElement.scrollWidth<=innerWidth')
   print('PASS touch move turn fall pause reload restart win loss replay and both orientations')
  else:
   routes=ev('''()=>{let old=s;let result=('''+Path('solve.js').read_text()+''')(42);s=old;return result}''')
   for n,mode,path,score,left in routes:
    p.keyboard.press('Enter')
    for rot,delta in path:
     for _ in range(rot):p.keyboard.press('ArrowUp')
     for _ in range(abs(delta)):p.keyboard.press('ArrowLeft' if delta<0 else 'ArrowRight')
     p.keyboard.press('Space')
     p.wait_for_function('!["flash","settle"].includes(s.phase)')
    print('keyboard',n,ev('[s.phase,s.score]'),score)
    assert ev('s.phase')==mode and ev('s.score')==score
    if n==2:p.screenshot(path='third.png')
    if n>=5:p.screenshot(path='level'+str(n+1)+'.png')
   assert ev('s.phase==="won"')
   p.reload();p.wait_for_function('stamp>0&&s.phase==="won"')
   p.screenshot(path='won.png')
   p.click('#go');assert ev('s.n===0&&!s.score')
   print('PASS full campaign keyboard and final replay')
  p.close()
 assert not errors,errors
