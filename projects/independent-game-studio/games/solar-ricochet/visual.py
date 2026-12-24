from playwright.sync_api import sync_playwright
from pathlib import Path
import os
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
  for old in [True,False]:
   name=('before' if old else 'after')+str(width)
   p.goto(Path('old.html' if old else 'SolarRicochet.html').resolve().as_uri())
   p.wait_for_function('stamp>0')
   if not old:
    assert p.title()==p.inner_text('h1')=='Solar Ricochet'
    assert ev('s')==snap
    click('#retry');p.wait_for_timeout(100)
   print(name,ev('[board.clientWidth,board.clientHeight,document.documentElement.scrollWidth,$("retry").getBoundingClientRect().bottom]'))
   assert ev('document.documentElement.scrollWidth<=innerWidth')
   p.screenshot(path=name+'.png')
   if mobile:click('#go')
   else:p.keyboard.press('Space')
   p.wait_for_function('s.points>0')
   click('#go');snap=ev('s');p.reload()
   assert ev('s')==snap and ev('paused')
   print('score and reload PASS',snap['points'])
   if old:continue
   click('#go');click('#path summary');p.wait_for_function('paused')
   assert ev('document.querySelectorAll("#road :disabled").length===11')
   click('#road button:first-child')
   assert ev('document.querySelectorAll("#preview i").length===32')
   p.screenshot(path='map'+str(width)+'.png',full_page=True)
   click('#guide summary');p.wait_for_function('!$("path").open')
   click('#guide summary');click('#retry')
   assert ev('!s.points&&s.lives===3')
   print('preview, guide, pause and retry PASS')
   ev("""()=>{loadStage(create(11));start();bonus({kind:'split'});s.shield=1;s.drops=['wide','split','guard','slow'].map((kind,i)=>({x:65+i*96,y:292,kind}));if(!valid(s))throw Error('fixture')}""")
   p.evaluate('window.scrollTo(0,0)');p.wait_for_timeout(120)
   p.screenshot(path='stress'+str(width)+'.png')
   result=ev("""()=>new Promise(done=>{let a=performance.now(),l=a,h=[],n=s.clock;function f(){let t=performance.now();h.push(t-l);l=t;if(t-a<2200)requestAnimationFrame(f);else done([t-a,h.length,Math.max(...h),s.clock-n,s.mode,valid(s)])}requestAnimationFrame(f)})""")
   print('runtime ms, callbacks, max ms, ticks, mode, valid',result)
   assert result[-1] and result[3]>200
   click('#path summary');p.wait_for_function('paused')
   click('#road button:first-child')
   assert 'Первый луч' in p.inner_text('#caption') and ev('s.n===11')
   print('completed preview without progress change PASS')
  p.close()
 assert not errors,errors
