from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path('SaltRuns.html').resolve().as_uri())
 ev=p.evaluate
 print(ev(Path('edges.js').read_text()))
 snap=ev('s')
 p.reload()
 assert ev('s')==snap
 p.screenshot(path='trap.png')
 for _ in range(5):p.keyboard.press('Space')
 assert ev('!s.holes.length&&s.g[0]===at(5,1)&&valid(s)')
 ev('localStorage.setItem(key,"broken")')
 p.reload()
 assert ev('s.t===6&&valid(s)')
 for bad in ['a.p=-1','a.g=[0]','a.v=2','a.gems=[1]','a.holes=[null]','a.mode="won"']:
  ev('()=>{let a=fresh(2);'+bad+';for(let k of [key,key+".bak"])localStorage.setItem(k,JSON.stringify(a))}')
  p.reload()
  assert ev('valid(s)&&s.n===0&&!s.t')
 print('PASS trap reload through expiry, backup and six malformed records')
 assert not errors,errors
