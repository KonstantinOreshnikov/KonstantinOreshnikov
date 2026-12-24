import ast,datetime,os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 print(b.version,datetime.datetime.now(datetime.timezone.utc))
 errors=[]
 for mobile in [True,False]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=360 if mobile else 1280,height=800 if mobile else 850))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.goto(Path('SaltRuns.html').resolve().as_uri())
  ev=p.evaluate
  assert ev('valid(s)&&document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path='phone.png' if mobile else 'desktop.png')
  if mobile:
   p.tap('#R');assert ev('s.p===152&&s.t===1')
   p.tap('#retry')
   for _ in range(45):
    if ev('s.mode==="lost"'):break
    p.tap('#W')
   assert ev('s.mode==="lost"&&valid(s)')
   p.reload();p.screenshot(path='lost.png')
   p.tap('#go')
   assert ev('s.mode==="play"&&!s.t')
   p.set_viewport_size(dict(width=800,height=360))
   assert ev('document.documentElement.scrollWidth<=innerWidth')
   print('PASS touch movement retry wait capture replay landscape')
  else:
   score=0
   for row in Path('routes.txt').read_text().splitlines():
    n,route=row.split(' ',1);n=int(n);path,points,_=ast.literal_eval(route)
    p.screenshot(path='room'+str(n+1)+'.png')
    for i,d in enumerate(path):
     p.keyboard.press(dict(R='ArrowRight',L='ArrowLeft',U='ArrowUp',D='ArrowDown',E='e',Q='q',W='Space')[d])
     assert ev('valid(s)')
     if ev('s.frost===5') or d in 'QE' or i==len(path)//2:
      snap=ev('s')
      assert ev('valid(s)')
      p.reload()
      assert ev('s')==snap
    score+=points
    print(n+1,len(path),ev('[s.t,s.score,s.mode,s.gems.length]'))
    assert ev('s.mode')==('won' if n==11 else 'clear') and ev('s.t')==len(path) and ev('s.score')==score and ev('valid(s)&&!s.gems.length')
    if n<11:p.keyboard.press('Enter')
   p.reload();assert ev('s.mode==="won"')
   p.screenshot(path='won.png')
   p.click('#go');assert ev('!s.n&&!s.score')
   print('PASS 12 rooms with AI, exact active reload, score and campaign replay')
  p.close()
 assert not errors,errors
