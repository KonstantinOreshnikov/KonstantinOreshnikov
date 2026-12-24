from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json,hashlib
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 def page(touch=False):
  p=b.new_page(offline=True,has_touch=touch,is_mobile=touch,viewport=dict(width=375 if touch else 1280,height=812 if touch else 900))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(8000)
  return p
 url=Path('IronBastion.html').resolve().as_uri()
 p=page(True);ev=p.evaluate
 old=Path('legacy.html')
 assert hashlib.sha256(old.read_bytes()).hexdigest()=='b5e72b87cf3f53131436cbaf454a6c9f64f2693f9c448bbdec1a36bf19df0850'
 p.goto(old.resolve().as_uri());p.tap('#go');p.tap('#west');p.tap('#fire');p.tap('#go')
 snap=ev('s');p.goto(url)
 assert ev('valid(s)&&paused&&s.v===11')
 for k,v in snap.items():
  if k!='v':assert ev('s')[k]==v
 assert ev("JSON.parse(localStorage.getItem('ironBastion.v1'))")==snap
 print('PASS real 1.0 migration')
 p.select_option('#arena',index=5);p.select_option('#perk',index=2);p.tap('#go')
 p.wait_for_function('s.en.length>0');p.tap('#pulse');p.tap('#go')
 snap=ev('s');assert snap['freeze'] and snap['bar']==2 and not snap['emp']
 p.reload();assert ev('s')==snap
 with p.expect_download() as dl:p.tap('#out')
 dl.value.save_as('battle.json')
 p.tap('#reset')
 with p.expect_file_chooser() as fc:p.tap('#load')
 fc.value.set_files('battle.json')
 p.wait_for_function('s.freeze>0');assert ev('s')==snap
 p.set_input_files('#file',dict(name='broken.json',mimeType='application/json',buffer=b'{}'))
 p.wait_for_function('warning.length>0');assert ev('s')==snap
 p.tap('#go')
 for width,height in [(375,812),(812,375)]:
  p.set_viewport_size(dict(width=width,height=height))
  p.wait_for_timeout(100)
  assert ev('document.documentElement.scrollWidth<=innerWidth&&$("fire").getBoundingClientRect().bottom<=innerHeight')
  p.screenshot(path=str(width)+'.png',full_page=True)
 print('PASS mobile new map, perk, pulse, pause, reload, file transfer and responsive')
 p.close()
 p=page();ev=p.evaluate
 # Step the actual animation callback with a 50 ms browser clock. Keyboard events and buttons only.
 p.add_init_script("""const realRAF=requestAnimationFrame.bind(window)
 window.requestAnimationFrame=f=>f.name==='frame'?(window.playFrame=f,1):realRAF(f)
 let seed=42;Date.now=()=>seed++
 window.stepFrame=()=>playFrame(stamp+50)
 window.tapKey=(code,down)=>window.dispatchEvent(new KeyboardEvent(down?'keydown':'keyup',{code,bubbles:true}))
 window.defend=()=>{
 let p=s.p,targets=s.en.slice().sort((a,b)=>b.i-a.i)
 let t=targets.find(o=>X(o.i)===X(p.i)||Y(o.i)===Y(p.i))||targets[0]
 if(!t){tapKey('Space',false);return}
 let dx=X(t.i)-X(p.i),dy=Y(t.i)-Y(p.i),rotate=!dx||!dy,dir=!dx?dy>0?2:0:!dy?dx>0?1:3:Math.abs(dx)<=2||Y(t.i)>=8?dx>0?1:3:X(p.i)!==7?X(p.i)>7?3:1:0
 if(dx&&dy&&dir===0)rotate=true;let arrow=['ArrowUp','ArrowRight','ArrowDown','ArrowLeft'][dir]
 if(rotate){if(!held.has(4))tapKey('Space',true);tapKey(arrow,true);tapKey(arrow,false)}
 else {tapKey('Space',false);tapKey(arrow,true);tapKey(arrow,false);tapKey('Space',true)}
 }""")
 p.goto(url);ev('stepFrame()');p.click('#go')
 ev('()=>{for(let i=0;i<1500&&s.mode==="play";i++)stepFrame()}')
 assert ev('s.mode==="lose"');print('PASS idle UI loss',ev('s.tick'))
 p.click('#reset');ev('stepFrame()')
 for m in range(6):
  assert ev('s.map')==m
  for attempt in range(8):
   p.select_option('#perk',index=1);p.click('#go')
   for j in range(5):
    print('turn',m,ev("""()=>{for(let i=0;i<1500&&s.mode==='play';i++){
     if(s.p.hp<=2&&s.emp&&s.en.length) {tapKey('KeyE',true);tapKey('KeyE',false)} defend();stepFrame()
     if(!valid(s))throw Error('state')
    }return [s.mode,s.wave,s.kills,s.hp,s.p.hp]}"""))
    if ev('s.mode!=="shop"'):break
    if m==3 and j==0:
     snap=ev('s');p.reload();ev('stepFrame()');assert ev('s')==snap
     p.screenshot(path='workshop.png')
    p.click('#plate' if ev('s.p.hp<=3') else '#fix' if ev('s.hp<6') else '#wall' if ev('s.bar<4') else '#charge')
   if ev('s.mode==="win"'):break
   p.click('#reset');ev('stepFrame()')
  assert ev('s.mode==="win"')
  if m<5:p.click('#forward');ev('stepFrame()')
 p.reload();ev('stepFrame()');assert ev('s.marks===63&&s.mode==="win"&&$("forward").hidden')
 p.screenshot(path='final.png',full_page=True)
 p.click('#reset');ev('stepFrame()');assert ev('s.marks===63&&s.mode==="start"')
 assert not errors,errors
 print('PASS full campaign and replay')
