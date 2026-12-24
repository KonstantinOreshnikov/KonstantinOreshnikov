from playwright.sync_api import sync_playwright
import os,hashlib
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 p=b.new_page(offline=True,has_touch=True,is_mobile=True,viewport=dict(width=360,height=780))
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('dialog',lambda d:d.accept())
 ev=p.evaluate
 old=Path('legacy.html')
 assert hashlib.sha256(old.read_bytes()).hexdigest()=='e1a88e5830793e6d45a838111450a01fcb856b2fe0d63e37dca2deadecf15230'
 p.goto(old.resolve().as_uri())
 p.tap('#go');p.wait_for_function('s.points>0');p.tap('#go')
 prior=ev('s')
 layouts=ev('panels')
 url=Path('SolarRicochet.html').resolve().as_uri()
 p.goto(url)
 assert ev('panels.slice(0,6)')==layouts
 assert ev("JSON.parse(localStorage.getItem('sun.ricochet.1'))")==prior
 for k,v in prior.items():
  if k!='v':assert ev('s')[k]==v
 print('PASS active 1.0 migration and old layouts')
 p.goto(old.resolve().as_uri())
 ev("""()=>{s=create(5,42700,1);s.blocks.forEach(o=>o.hp=0);s.broken=s.blocks.length;s.mode='won';if(!valid(s))throw Error('legacy');save();localStorage.removeItem('sun.ricochet.11')}""")
 p.goto(url)
 assert ev('s.mode==="clear"&&s.n===5&&s.points===42700')
 p.tap('#go');assert ev('s.n===6&&s.lives===3&&s.points===42700')
 p.wait_for_function('stamp>0')
 p.screenshot(path='new-phone.png',full_page=True)
 p.tap('#go');p.wait_for_function('s.clock>25')
 with p.expect_download() as dl:p.tap('#out')
 dl.value.save_as('game.json')
 snap=ev('s');p.tap('#retry')
 with p.expect_file_chooser() as fc:p.tap('#load')
 fc.value.set_files('game.json')
 p.wait_for_function('paused&&s.mode==="play"')
 assert ev('s')==snap
 p.reload();assert ev('s')==snap and ev('paused')
 p.set_input_files('#file',dict(name='bad.json',mimeType='application/json',buffer=b'{"v":0}'))
 p.wait_for_function('$("save").textContent.includes("повреж")');assert ev('s')==snap
 print('PASS migrated final, life refill, JSON, exact reload and invalid import')
 p.close()
 p=b.new_page(offline=True,viewport=dict(width=1280,height=860))
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script("""const raf=requestAnimationFrame.bind(window)
 window.requestAnimationFrame=f=>f.name==='frame'?(window.advanceFrame=f,1):raf(f)
 window.runPanel=()=>{
 let rect=board.getBoundingClientRect(),ret=0
 for(let i=0;i<4000&&s.mode==='play';i++){
 let b=s.balls.slice().sort((a,b)=>b.y-a.y)[0],vy=b.vy
 if(vy>0){
 let x=b.x+(PY-R-b.y)/vy*b.vx
 while(x<R||x>420-R)x=x<R?2*R-x:2*(420-R)-x
 x+=Math.sin(ret*7.7+3)*half()*.56
 board.dispatchEvent(new PointerEvent('pointermove',{pointerType:'mouse',clientX:rect.left+rect.width*Math.max(0,Math.min(420,x))/420}))
 }
 advanceFrame(stamp+100)
 if(vy>0&&b.vy<0&&b.y>430)ret++
 }
 return [s.n+1,s.mode,s.lives,s.points,s.clock]
 }""")
 p.goto(url);ev=p.evaluate;ev('advanceFrame(10)')
 for n in range(12):
  assert ev('s.n')==n
  if n in (6,7,11):p.screenshot(path='panel'+str(n+1)+'.png')
  for attempt in range(3):
   p.click('#go')
   print(ev('runPanel()'),flush=True)
   if ev('s.mode!=="ready"'):break
  assert ev('valid(s)&&["clear","won"].includes(s.mode)')
  if n<11:p.click('#go');ev('advanceFrame(stamp+10)')
 assert ev('s.mode==="won"')
 p.reload();ev('advanceFrame(10)');assert ev('s.mode==="won"&&document.querySelectorAll(".done").length===12')
 p.screenshot(path='campaign.png')
 p.click('#go');assert ev('s.n===0&&s.mode==="ready"')
 assert not errors,errors
 print('PASS browser UI all 12 and restart')
