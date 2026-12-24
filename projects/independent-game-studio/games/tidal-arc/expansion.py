import os,json,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=360 if mobile else 1280,height=800 if mobile else 930))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(8000)
  ev=p.evaluate
  click=p.tap if mobile else p.click
  old=Path('legacy.html')
  assert hashlib.sha256(old.read_bytes()).hexdigest()=='fbca7aaeb9f0a823deaa1aaf08543c919ba86a66205b637f68643741393ad4b9'
  p.goto(old.resolve().as_uri());click('#next');click('#mode')
  legacy=ev('localStorage.getItem(key)')
  p.goto(Path('TidalArc.html').resolve().as_uri())
  assert ev('s.bur&&s.steps===2&&s.u[0].x===122&&s.v===2&&valid(s)')
  assert ev("localStorage.getItem('tidalArc.01')")==legacy
  print('PASS old-key migration',mobile)
  for i in [1,2,3,0]:
   p.select_option('#arena',index=i)
   assert ev('valid(s)&&document.documentElement.scrollWidth<=innerWidth&&s.map')==i
   if not mobile:p.screenshot(path=f'arena{i}.png',full_page=True)
  p.select_option('#arena',index=2)
  p.select_option('#rival',index=2)
  click('#mode');click('#mode')
  assert ev('s.pulse&&!s.bur')
  click('#fire');p.reload()
  p.wait_for_function('!busy&&s.turn===2')
  assert ev('!$("panel").disabled&&s.ammo.join()==="0,1"')
  click("#next" if ev("!$('next').disabled") else "#back");click('#fire');p.wait_for_function('!busy&&!side()')
  assert ev('s.water===406&&s.round===2')
  snap=ev('s')
  with p.expect_download() as dl:click('#out')
  dl.value.save_as('snapshot.json')
  click('#reset');assert ev('s.map===2&&s.mode===2&&s.ammo[0]===1')
  with p.expect_file_chooser() as fc:click('#inp')
  fc.value.set_files('snapshot.json')
  p.wait_for_function('s.round===2');assert ev('s')==snap
  p.set_input_files('#file',dict(name='bad.json',mimeType='application/json',buffer=b'{"v":5}'))
  p.wait_for_function('$("save").textContent.includes("повреж")')
  assert ev('s')==snap
  print('PASS local duel impulse reload restart export import invalid file')
  p.select_option('#rival',index=1)
  click('#fire');p.wait_for_function('s.round===2&&!busy')
  assert ev('valid(s)&&s.mode===1')
  if mobile:
   p.set_viewport_size(dict(width=812,height=375))
   assert ev('document.documentElement.scrollWidth<=innerWidth')
   assert ev('document.getElementById("fire").getBoundingClientRect().bottom<=innerHeight')
   p.screenshot(path='wide.png',full_page=True)
  else:
   print(ev("""()=>{
    s=fresh(2);hit({x:100,y:Y(s.u[0])},false,true)
    if(s.u[0].hp||s.ammo[0]||!valid(s))throw Error('push')
    s=fresh();hit({x:100,y:Y(s.u[0])},false,true)
    if(s.u[0].x!==186||s.u[0].hp!==100)throw Error('land')
    let results=[]
    for(let map=0;map<4;map++)for(let mode of [0,1])for(let wind of [-13,14]){
     s=fresh(map,mode);s.wind=wind
     let shots=0
     while(!s.end&&shots<90){
      let orig=JSON.stringify(s),[a,p,b,q]=bot()
      if(orig!==JSON.stringify(s))throw Error('AI side effect')
      hit(trace(a,p).at(-1),b,q)
      if(!valid(s))throw Error('bad state')
      shots++
     }
     if(!s.end)throw Error('hang')
     results.push([map,mode,wind,shots,s.end])
    }
    return results
   }"""))
  p.close()
 assert not errors,errors
 print('PASS captain and both widths, no page errors')
