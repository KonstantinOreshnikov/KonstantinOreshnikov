from playwright.sync_api import sync_playwright
from pathlib import Path
import os
url=Path('NightViaduct.html').resolve().as_uri()
old=Path('legacy.html').resolve().as_uri()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 p=b.new_page(offline=True,is_mobile=True,has_touch=True,viewport=dict(width=360,height=800))
 p.on('pageerror',lambda e:errors.append(str(e)))
 ev=p.evaluate
 p.goto(old);p.tap('#start');p.tap('#right');p.tap('#start');snap=ev('s')
 p.goto(url);assert ev('paused&&valid(s)') and ev('s.race')==snap['race']
 p.goto(old)
 ev("""()=>{localStorage.removeItem('viaduct.11');localStorage.removeItem('viaduct.11.bak');paused=false;s=fresh()
 for(let i=0;i<3;i++){
 s.track=i;newRace();steer(1)
 while(s.mode==='play'){if(s.race.t>190)held.add('nitro');if(i&&s.race.z>track().len*.31)steer(1);tick()}
 if(!i){garage();choose(1)}
 if(i===1){garage();upgrade('motor');upgrade('tires')}
 }
 save()}""")
 assert ev('s.mode==="champion"')
 p.goto(url)
 assert ev('valid(s)&&s.mode==="win"&&s.won===3&&s.motor[1]===1&&s.money===1270&&JSON.parse(localStorage["viaduct.1"]).mode==="champion"')
 p.tap('#start');assert ev('s.track===3')
 p.tap('#start');p.tap('#left');p.tap('#start')
 assert ev('s.race.lane===0&&paused')
 for x,y in [(360,800),(800,360)]:
  p.set_viewport_size(dict(width=x,height=y));ev('scrollTo(0,0)')
  assert ev("document.documentElement.scrollWidth<=innerWidth&&$('nitro').getBoundingClientRect().bottom<=innerHeight")
  p.screenshot(path=f'slalom{x}.png')
 print('PASS v1 active + champion, legacy intact, touch slalom portrait/landscape')
 p.close()
 p=b.new_page(offline=True,viewport=dict(width=1280,height=850))
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script("""const raf=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>f.name==='frame'?(window.gameFrame=f,1):raf(f);window.paint=()=>gameFrame(stamp+0.01)""")
 p.goto(url);ev=p.evaluate;ev('paint()')
 def advance(test):
  ev("""()=>{let n=0;while(s.mode==='play'&&!("""+test+""")){gameFrame(stamp+150);if(++n>220)throw Error('stalled')}}""")
 for k in range(6):
  assert ev('s.track')==k
  if k in [1,3,5]:
   idx={1:1,3:3,5:4}[k]
   p.select_option('#car',index=idx);p.click('#buy');assert ev('s.car')==idx
  if k==2:p.click('#motor');p.click('#tires')
  if k==3:p.click('#tank');assert ev('s.tank[3]===1')
  if k>=3:p.select_option('#tune',index=2 if k<5 else 1)
  ev('paint()')
  p.keyboard.press('Enter')
  if k in [3,4]:
   money=ev('s.money')
   advance('false')
   assert ev('s.mode==="loss"&&valid(s)') and ev('s.money')==money
   assert ev('s.race.crashes')==(k==4)
   p.screenshot(path=f'fail{k}.png')
   p.click('#start')
  p.keyboard.press('ArrowLeft' if k==3 else 'ArrowRight')
  advance('s.race.t>=193')
  if k>=3:
   p.keyboard.press('p');snap=ev('s');p.reload();ev('paint()')
   assert ev('paused&&valid(s)') and ev('s')==snap
   p.keyboard.press('p')
  p.keyboard.down('Space')
  advance('s.race.z>=track().len*.27')
  p.screenshot(path=f'event{k}.png')
  if k==3:
   advance('s.race.gate===1')
   for _ in range(3):p.keyboard.press('ArrowRight')
   advance('s.race.gate===2')
   for _ in range(2):p.keyboard.press('ArrowLeft')
  elif k:
   advance('s.race.z>track().len*.31');p.keyboard.press('ArrowRight')
  advance('false');p.keyboard.up('Space')
  print(k+1,ev('[car().name,s.mode,s.race.t,s.race.crashes,s.money,s.won]'))
  assert ev('valid(s)&&s.mode!=="loss"') and ev('s.won')==k+1
  snap=ev('s');p.reload();ev('paint()');assert ev('s')==snap
  if k==5:
   assert ev('s.mode==="champion"&&s.best.every(x=>x>0)')
   p.screenshot(path='cup.png')
  p.click('#start');ev('paint()')
 assert ev('s.mode==="garage"&&s.won===6')
 print('PASS keyboard campaign, purchases, checkpoints, contacts, retry, reload, controlled frames')
 print(ev(Path('fps.js').read_text()))
 assert not errors,errors
