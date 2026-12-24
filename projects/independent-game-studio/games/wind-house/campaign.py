from playwright.sync_api import sync_playwright
from pathlib import Path
import os
url=Path('WindHouse.html').resolve().as_uri()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 p=b.new_page(offline=True,is_mobile=True,has_touch=True,viewport=dict(width=360,height=800))
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('dialog',lambda d:d.accept())
 p.set_default_timeout(4000)
 ev=p.evaluate
 old=Path('legacy.html').resolve().as_uri()
 p.goto(old);p.tap('#go');p.tap('canvas');p.keyboard.press('p')
 snap=ev('s');p.goto(url)
 assert ev('paused&&valid(s)') and all(ev('s')[k]==v for k,v in snap.items() if k!='v')
 assert ev("JSON.parse(localStorage['wind.house.v1'])")==snap
 p.goto(old)
 ev("""()=>{paused=false;s=fresh();for(let k=0;k<4;k++){act();for(let i=0;i<lots[k].n;i++)land(0)}if(!valid(s))throw Error();save();localStorage.removeItem('wind.house.v11');localStorage.removeItem('wind.house.v11.bak')}""")
 p.goto(url);assert ev('s.mode==="won"&&!s.extended')
 p.tap('#tour');p.tap('#homes');p.tap('#go');p.tap('canvas');p.keyboard.press('p')
 snap=ev('s');p.reload();assert ev('s')==snap and ev('paused&&s.service===1')
 with p.expect_download() as dl:p.tap('#out')
 dl.value.save_as('save.json')
 p.tap('#reset')
 with p.expect_file_chooser() as fc:p.tap('#load')
 fc.value.set_files('save.json');p.wait_for_function('s.extended&&paused');assert ev('s')==snap
 p.set_input_files('#file',dict(name='bad.json',mimeType='application/json',buffer=b'{'))
 p.wait_for_function("document.querySelector('#save').textContent.includes('повреждён')")
 assert ev('s')==snap
 for x,y in [(360,800),(800,360)]:
  p.set_viewport_size(dict(width=x,height=y));ev('scrollTo(0,0)')
  print(x,ev("[document.documentElement.scrollWidth,$('calm').getBoundingClientRect().bottom]"))
  assert ev("document.documentElement.scrollWidth<=innerWidth&&$('calm').getBoundingClientRect().bottom<=innerHeight")
  p.screenshot(path=f'port{x}.png')
 print('PASS legacy airborne and won, JSON roundtrip, bad import, mobile')
 p.close()
 p=b.new_page(offline=True)
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script("""const raf=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>f.name==='frame'?(window.gameFrame=f,1):raf(f);window.render=()=>gameFrame(stamp+1000/120)""")
 p.goto(url);ev=p.evaluate;ev('render()')
 for k,n in enumerate([4,5,7,9,5,6,8,9,6,8,10,12]):
  if k==4:
   assert ev('s.mode==="won"')
   p.click('#tour');ev('render()')
  if k>=4:
   p.click('#'+['wind','homes','brace'][k%3]);ev('render()')
  p.keyboard.press('Space');ev('render()')
  for i in range(n):
   if i==2 and k>=4:
    p.keyboard.press('c');assert ev('s.armed')
   ev("""()=>{let n=0;while(n<800){let t=(s.t+n)*dt,p=project(crane(t));if(abs(p.x-mid-sway(t+p.seconds))<2.7)break;n++}if(n===800)throw Error('timeout');while(n){let j=min(n,15);gameFrame(stamp+j*1000/120);n-=j}}""")
   p.keyboard.press('Space')
   assert ev('s.mode==="fall"')
   if i==2 and k>=4:assert ev('!s.armed&&!s.drop.wind')
   ev('while(s.drop)gameFrame(stamp+100);render()')
   assert ev('valid(s)&&!s.miss')
   if i==4 and k==11:p.screenshot(path='summit.png')
  print(k+1,ev('[s.mode,totals()]'))
  assert ev('s.done.length')==k+1
  snap=ev('s');p.reload();ev('render()');assert ev('s')==snap
 assert ev('s.mode==="won"&&s.done.flat().length===89')
 p.screenshot(path='final.png')
 p.click('#go');ev('render()');assert ev('s.mode==="city"&&!s.done.length')
 print('PASS keyboard 89 floors controlled frames, reload every lot and replay')
 print(ev(Path('weather.js').read_text()))
 assert not errors,errors
