from playwright.sync_api import sync_playwright
from pathlib import Path
import os,hashlib
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 def page(touch=False):
  p=b.new_page(offline=True,is_mobile=touch,has_touch=touch,viewport=dict(width=360 if touch else 1280,height=800 if touch else 850))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(6000)
  return p
 url=Path('SparkYard.html').resolve().as_uri()
 p=page(True);ev=p.evaluate
 old=Path('legacy.html')
 assert hashlib.sha256(old.read_bytes()).hexdigest()=='5cebf7d7786fb169135058322f0fd02515c7b7635b0c21e1e547d5c28a213cf7'
 p.goto(old.resolve().as_uri());p.tap('#go');p.tap('#p04');p.tap('#go')
 prior=ev('s');initial=ev('[layout(0),layout(1)]')
 p.goto(url);assert ev('[layout(0),layout(1)]')==initial
 assert ev("JSON.parse(localStorage.getItem('spark.yard.1'))")==prior
 assert ev('valid(s)&&pause&&s.v===11&&s.bombs.length===1')
 for k,v in prior.items():
  if k not in ('v','units'):assert ev('s')[k]==v
 print('PASS legacy migration')
 p.select_option('#arena',index=4);p.select_option('#task',index=1);p.select_option('#mode',index=1)
 p.tap('#go');p.tap('#p01');assert ev('s.units[0].shield===1')
 with p.expect_download() as dl:p.tap('#out')
 dl.value.save_as('match.json')
 snap=ev('s');p.tap('#reset')
 with p.expect_file_chooser() as fc:p.tap('#load')
 fc.value.set_files('match.json')
 p.wait_for_function('s.mode==="live"');assert ev('s')==snap
 p.set_input_files('#file',dict(name='bad.json',mimeType='application/json',buffer=b'{}'))
 p.wait_for_function('$("save").textContent.includes("повреж")')
 assert ev('s')==snap
 p.tap('#go')
 for width,height in [(360,800),(800,360)]:
  p.set_viewport_size(dict(width=width,height=height));p.wait_for_timeout(170)
  print('screen',width,ev('[$("p14").getBoundingClientRect().bottom,innerHeight]'))
  assert ev('document.documentElement.scrollWidth<=innerWidth&&document.querySelector("canvas").getBoundingClientRect().top>=0&&$("p10").getBoundingClientRect().top>=0&&$("p14").getBoundingClientRect().bottom<=innerHeight')
  p.screenshot(path=str(width)+'.png',full_page=True)
 p.close()
 print('PASS JSON and mobile')
 p=page();ev=p.evaluate
 p.add_init_script("""let seed=1;Date.now=()=>seed++
 const raf=requestAnimationFrame.bind(window)
 window.requestAnimationFrame=f=>f.name==='frame'?(window.runFrame=f,1):raf(f)
 window.stepFrame=()=>runFrame(last+50)
 window.keyTap=code=>{for(let k of ['keydown','keyup'])window.dispatchEvent(new KeyboardEvent(k,{code,bubbles:true}))}
 """)
 p.goto(url);ev('stepFrame()')
 p.select_option('#mode',index=1);p.click('#go')
 p.keyboard.press('Space');p.keyboard.press('Enter')
 ev('()=>{for(let i=0;i<48;i++)stepFrame()}')
 assert ev('valid(s)&&s.mode==="over"&&s.winner===-1&&s.score.join()==="0,0"')
 p.screenshot(path='draw.png')
 print('PASS simultaneous PvP draw')
 for m in range(5):
  for trial in range(16):
   p.click('#mission');ev('stepFrame()')
   assert ev('s.map')==m
   p.click('#go')
   if trial==0:
    ev('stepFrame()');p.screenshot(path='stage'+str(m)+'.png')
   result=ev("""()=>{let pilot="""+Path('pilot.js').read_text()+"""
   while(s.mode==='live'&&s.time<1200){
    for(let k of pilot())if(k>=0)keyTap(['KeyW','KeyD','KeyS','KeyA','Space'][k])
    stepFrame()
    if(!valid(s))throw Error('invalid')
   }
   return [s.map,s.task,s.winner,s.time,s.points,s.marks]}""")
   print(result)
   if result[2]==0:break
  assert ev('s.marks')==2**(m+1)-1
  if m==2:
   snap=ev('s');p.reload();ev('stepFrame()');assert ev('s')==snap
 p.reload();ev('stepFrame()')
 assert ev('s.marks===31&&$("mission").disabled')
 p.screenshot(path='route.png')
 p.click('#reset');assert ev('s.marks===31&&s.mode==="ready"')
 assert not errors,errors
 print('PASS all five missions, progress, restart')
