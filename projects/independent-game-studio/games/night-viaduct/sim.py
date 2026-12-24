import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 p.goto(Path('NightViaduct.html').resolve().as_uri())
 ev=p.evaluate
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 rows=ev(Path('sim.js').read_text())
 for row in rows:print(row)
 assert len(rows)==120
 for k in range(3):
  for i in range(3):
   assert any(t==k and car==i and mode in ['champion','win'] for t,car,lane,mode,*rest in rows)
 print('PASS all 9 original track/car combinations have a winning strategy')
 print(ev(Path('edge.js').read_text()))
 before=ev('s')
 after=ev('()=>{let original=s;s=structuredClone(original);paused=false;tick();paused=true;let copy=s;s=original;return copy}')
 p.reload()
 assert ev('paused') and ev('s')==before
 assert ev('()=>{paused=false;tick();paused=true;return s}')==after
 ev('save()')
 ev('onblur=onpagehide=document.onvisibilitychange=null;localStorage.setItem(key,"broken")')
 p.reload();assert ev('s')==before
 for bad in ['a.won=-1','a.track=2','a.car=1','a.owned=[]','a.money=-1','a.mode="play"','a.v=5']:
  ev('()=>{onblur=onpagehide=document.onvisibilitychange=null;let a=fresh();'+bad+';for(let k of [key,key+".bak"])localStorage.setItem(k,JSON.stringify(a))}')
  p.reload()
  assert ev('valid(s)&&s.mode==="garage"&&s.car===0')
 assert not errors,errors
 print('PASS exact next step, backup, seven invalid records, zero page errors')
