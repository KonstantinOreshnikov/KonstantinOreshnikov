from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 p.goto(Path('SparkYard.html').resolve().as_uri())
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 ev=p.evaluate
 logs=ev(Path('rules.js').read_text())
 for row in logs:print(row)
 assert all(row[2]=='end' for row in logs[1:])
 assert {row[3][0]==2 for row in logs[1:]}=={True,False}
 ev('''()=>{s=fresh(1,false,88);start();place(0);for(let i=0;i<22;i++)tick();pause=true;save()}''')
 snap=ev('s')
 expected=ev('''()=>{let orig=s;s=structuredClone(orig);pause=false;for(let i=0;i<6;i++)tick();pause=true;let clone=s;s=orig;save();return clone}''')
 p.reload()
 assert ev('s')==snap
 assert ev('()=>{pause=false;for(let i=0;i<6;i++)tick();pause=true;return s}')==expected
 for code in ['a.units[0].i=0','a.bombs=[null]','a.v=0','a.cells=[]','a.fire[9]=-1','a.score=[8,8]']:
  ev('()=>{onpagehide=onblur=document.onvisibilitychange=null;let a=fresh();'+code+';localStorage.setItem(key,JSON.stringify(a))}')
  p.reload()
  assert ev('valid(s)&&note.length>0&&s.mode==="ready"')
 assert not errors,errors
 print('PASS exact resumed AI and fuse state, six damaged saves, zero page errors')
 print(ev(Path('extra.js').read_text()))
