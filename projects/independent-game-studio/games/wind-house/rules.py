from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path('WindHouse.html').resolve().as_uri())
 ev=p.evaluate
 print(ev(Path('rules.js').read_text()))
 ev('s=fresh();act();for(let i=0;i<4;i++)land(0);act();act();while(s.mode==="fall")tick();paused=true;save()')
 snap=ev('s')
 assert snap['mode']=='miss'
 p.reload()
 assert ev('paused') and ev('s')==snap
 ev('act();while(s.drop)tick()')
 assert ev('s.miss===1&&s.done.length===1')
 ev('retry()')
 assert ev('s.done.length===1&&!s.stack.length')
 print('PASS sliding miss reload, preserve first house')
 ev('s.t=50;save();s.t=60;save()')
 ev('onblur=onpagehide=document.onvisibilitychange=null;localStorage.setItem(key,"invalid")')
 p.reload()
 assert ev('paused&&s.t===50&&valid(s)')
 for bad in ['a.v=2','a.done=[[]]','a.stack=[null]','a.miss=4','a.mode="won"','a.mode="fall"']:
  ev('()=>{onblur=onpagehide=document.onvisibilitychange=null;let a=fresh();'+bad+';for(let k of [key,key+".bak"])localStorage.setItem(k,JSON.stringify(a))}')
  p.reload()
  assert ev('s.mode==="city"&&valid(s)&&notice.length>0')
 assert not errors,errors
 print('PASS backup and six corruption cases, zero page errors')
