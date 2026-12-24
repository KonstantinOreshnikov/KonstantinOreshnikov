from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 p.goto(Path('TwinLights.html').resolve().as_uri())
 ev=p.evaluate
 for seed in [42,1,7,2026]:
  logs=ev(Path('solve.js').read_text(),seed)
  print(seed,[(n,mode,len(path),score,left) for n,mode,path,score,left in logs])
  assert len(logs)==10 and logs[-1][1]=='won'
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 snap=ev(Path('edges.js').read_text())
 p.reload()
 assert ev('paused&&valid(s)') and ev('s')==snap
 snap=ev('()=>{advance();save();return s}')
 p.reload()
 assert ev('s')==snap and ev('s.phase==="settle"')
 ev('advance();advance()')
 assert ev('s.phase==="flash"&&s.chain===2&&s.score===80')
 ev('advance();advance()')
 assert ev('s.phase==="clear"&&s.score===240&&valid(s)')
 print('PASS cross, wrap, walls, floor, occupied spawn, bond, orphan, flash and gravity reload, cascade x2')
 ev('s=stage(2,22);spawn();paused=true;save();shift(1,0);save()')
 snap=ev('JSON.parse(localStorage.getItem(key+".bak"))')
 ev('onblur=onpagehide=document.onvisibilitychange=null;localStorage.setItem(key,"broken")')
 p.reload()
 assert ev('s')==snap and ev('paused&&note.length>0')
 for bad in ['a.next=[1,1]','a.board[11]={id:0,color:1}','a.piece.x=10','a.timer=-4','a.v=2','a.board=[]']:
  ev('()=>{onblur=onpagehide=document.onvisibilitychange=null;let a=structuredClone(s);'+bad+';for(let k of [key,key+".bak"])localStorage.setItem(k,JSON.stringify(a))}')
  p.reload()
  assert ev('valid(s)&&s.phase==="ready"&&note.length>0')
  ev('spawn();paused=true')
 assert not errors,errors
 print('PASS backup recovery, six double-corruption fixtures, zero page errors')
