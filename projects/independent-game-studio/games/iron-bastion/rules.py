from playwright.sync_api import sync_playwright
import os
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path('IronBastion.html').resolve().as_uri())
 ev=p.evaluate
 logs=ev(Path('rules.js').read_text())
 for l in logs:print(l)
 assert not errors,errors
 assert all(any(row[:2]==['defend',m] and row[3]=='win' for row in logs) for m in range(6))
 for code in ['s.v=0','s.en=[null]','s.p.i=217','s.cells[33]=0','s.shots=[{}]','s.hp=-1','s.mode="shop"']:
  ev('()=>{window.onpagehide=null;window.onblur=null;document.onvisibilitychange=null;let s=fresh(0,42);'+code+';localStorage.setItem(key,JSON.stringify(s))}')
  p.reload()
  assert ev('valid(s)&&s.mode==="start"&&warning.length>0')
 ev('window.onpagehide=null;window.onblur=null;document.onvisibilitychange=null;localStorage.setItem(key,"{")')
 p.reload()
 assert ev('valid(s)&&warning.length>0')
 print('PASS malformed JSON and 7 invalid states')
 for mode in ['shop','win','lose']:
  ev("""mode=>{
   s=fresh(1,132);s.mode=mode;s.tick=35
   if(mode==='lose')s.hp=0
   else {s.wave=mode==='shop'?1:3;s.queue=0;s.kills=s.scrap=mode==='shop'?3:12}
   save()
  }""",mode)
  snap=ev('s')
  p.reload()
  p.wait_for_function('stamp>0')
  assert ev('s')==snap
  p.screenshot(path=mode+'.png')
  if mode=='shop':
   p.click('#l')
   assert ev('s.wave===2&&s.cells[199]===1&&s.mode==="play"')
  else:
   p.click('#go')
   assert ev('s.wave===1&&!s.kills&&s.mode==="play"')
 print('PASS workshop, victory, defeat reload and UI replay')
 ev('''()=>{s=fresh(0,9);s.mode='play';paused=true;s.shots=[{i:171,d:1,mine:false}];move(3);volley()}''')
 assert ev('s.p.hp===4')
 ev('''()=>{s=fresh(1,33);s.mode='play';paused=true;for(let j=0;j<57;j++)tick();shoot(s.p);save()}''')
 before=ev('s')
 assert before['shots'] and before['en']
 next_state=ev('()=>{let old=s;s=structuredClone(old);tick();let out=s;s=old;return out}')
 p.reload()
 assert ev('s')==before
 assert ev('()=>{tick();return s}')==next_state
 print('PASS contact, active projectiles and deterministic next tick')
 assert not errors,errors
 print(ev(Path('extra.js').read_text()))
