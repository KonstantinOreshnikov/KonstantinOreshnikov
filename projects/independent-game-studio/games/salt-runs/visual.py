from playwright.sync_api import sync_playwright
from pathlib import Path
import os,ast
paths=[ast.literal_eval(row.split(' ',1)[1])[0] for row in Path('routes.txt').read_text().splitlines()]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 errors=[]
 print(b.version)
 for width,height in [(375,812),(1280,900)]:
  mobile=width==375
  p=b.new_page(offline=True,viewport=dict(width=width,height=height),has_touch=mobile,is_mobile=mobile)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  ev=p.evaluate;click=p.tap if mobile else p.click
  def move(k):
   if mobile:p.tap('#'+k)
   else:p.keyboard.press(dict(R='ArrowRight',L='ArrowLeft',U='ArrowUp',D='ArrowDown',E='e',Q='q',W='Space',undo='z')[k])
  for old in [True,False]:
   name=('before' if old else 'after')+str(width)
   p.goto(Path('old.html' if old else 'SaltRuns.html').resolve().as_uri())
   if not old:
    assert p.title()==p.inner_text('h1')=='Salt Runs'
    assert ev('s')==snap
    print('1.1 migration PASS')
    click('#retry')
   print(name,ev('[c.canvas.clientWidth,c.canvas.clientHeight,document.documentElement.scrollWidth,$("undo").getBoundingClientRect().bottom]'))
   assert ev('document.documentElement.scrollWidth<=innerWidth&&$("undo").getBoundingClientRect().bottom<=innerHeight')
   p.screenshot(path=name+'.png')
   original=ev('s')
   move('W');assert ev('s.t===1')
   move('undo');assert ev('s')==original
   move('R');snap=ev('s');assert snap['t']==1
   p.screenshot(path=name+'play.png')
   p.reload();assert ev('s')==snap
   if old:continue
   pred=ev('waitPlan(s)');move('W');assert ev('s')==pred
   print('wait preview PASS',pred['g'])
   click('#retry')
   for n in range(2):
    for d in paths[n]:move(d)
    assert ev('s.mode==="clear"')
    click('#go')
   move('R');move('R');move('Q')
   assert ev('s.n===2&&s.holes.length===1')
   p.screenshot(path='dig'+str(width)+'.png')
   snap=ev('s');p.reload();assert ev('s')==snap
   print('room 3 dig and reload PASS')
   click('#reset')
   seen=ev("""paths=>{let out=[]
   for(let [n,path] of paths.entries()){
    let a=fresh(n)
    for(let d of path){
     let next=typeof waitPlan==='function'?waitPlan(a):structuredClone(a)
     if(typeof waitPlan!=='function')step(next,'W')
     out.push([next.p,...next.g,next.mode,next.frost])
     if(!step(a,d))throw Error('path')
    }
   }return out}""",paths)
   if mobile:ref=seen
   else:assert ref==seen
   p.goto(Path('old.html').resolve().as_uri())
   prev=ev("""paths=>{let out=[]
   for(let [n,path] of paths.entries()){
    let a=fresh(n)
    for(let d of path){
     let next=structuredClone(a);step(next,'W')
     out.push([next.p,...next.g,next.mode,next.frost])
     if(!step(a,d))throw Error('path')
    }
   }return out}""",paths)
   assert seen==prev
   print('vs 1.1 projected wait states PASS',len(seen))
  p.close()
 assert not errors,errors
