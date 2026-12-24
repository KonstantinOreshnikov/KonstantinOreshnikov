import os,ast
from pathlib import Path
from playwright.sync_api import sync_playwright
paths=[ast.literal_eval(row.split(' ',1)[1])[0] for row in Path('routes.txt').read_text().splitlines()]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True,has_touch=True,is_mobile=True,viewport=dict(width=360,height=800))
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('dialog',lambda d:d.accept())
 ev=p.evaluate
 old=Path('legacy.html').resolve().as_uri()
 url=Path('SaltRuns.html').resolve().as_uri()
 p.goto(old);p.tap('#R');snap=ev('s');p.goto(url)
 assert ev('s')==dict(snap,v=11,frost=0)
 p.goto(old)
 ev("""paths=>{localStorage.removeItem('salt.runs.11');localStorage.removeItem('salt.runs.11.bak');s=fresh();for(let path of paths){if(s.mode==='clear')resume();for(let d of path)step(s,d)}save()}""",paths[:6])
 assert ev("s.mode==='won'")
 p.goto(url);assert ev("s.n===5&&s.mode==='clear'&&s.score===3420&&JSON.parse(localStorage['salt.runs.1']).mode==='won'")
 p.tap('#go');start=ev('s')
 for i in range(3):p.tap('#R')
 assert ev('s.score===3570&&!s.gems.includes(rooms[6].rune)')
 p.tap('#undo');assert ev('s.score===3420&&s.gems.includes(rooms[6].rune)')
 p.keyboard.press('z');assert ev('s.t===1')
 p.tap('#retry');assert ev('s')==start
 for width,height in [(360,800),(800,360)]:
  p.set_viewport_size(dict(width=width,height=height));ev('scrollTo(0,0)')
  p.screenshot(path=f'gate{width}.png')
  print(width,ev("[$('undo').getBoundingClientRect().bottom,document.documentElement.scrollWidth]"))
  assert ev("document.documentElement.scrollWidth<=innerWidth&&$('undo').getBoundingClientRect().bottom<=innerHeight")
 print('PASS old active and old victory migration, touch key/undo/retry, keyboard undo')
 print(ev("""()=>{
 function check(x,msg){if(!x)throw Error(msg)}
 let a=fresh(6)
 a.p=at(9,1);check(!step(a,'R')&&!a.t,'gate')
 a.gems.shift();check(step(a,'R')&&a.p===rooms[6].gate,'open')
 a=fresh(7);a.p=at(3,7);a.holes=[{i:at(4,8),left:5}];check(!step(a,'R'),'above')
 a=fresh(6);a.p=at(5,7);step(a,'R');check(a.frost===5,'ice')
 let guards=String(a.g)
 for(let j=0;j<5;j++){step(a,'W');check(String(a.g)===guards,'frozen')}
 step(a,'W');step(a,'W');check(!a.frost&&String(a.g)!==guards,'thaw')
 for(let n of [6,9])check([1,2,3,4,5,6].map(t=>+moves({n,t},1)).join('')===(n===6?'001001':'110110'),'cadence')
 let seed=947,steps=0
 for(let n=0;n<12;n++){
 for(let i=0;i<30;i++){
 let b=fresh(n,500)
 for(let j=0;j<65&&b.mode==='play';j++){
 seed=(Math.imul(seed,1664525)+1013904223)>>>0
 if(step(b,'LLRRUDWQE'[seed%9]))steps++
 check(valid(b),JSON.stringify(b))
 }
 s=b;reset(false);check(s.bank===500&&s.n===n&&s.mode==='play'&&!s.t,'reset')
 }
 }
 return ['PASS gate, fall, freeze, thaw, cadence, 360 recovery trials',steps]
 }"""))
 assert not errors,errors
