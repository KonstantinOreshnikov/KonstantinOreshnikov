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
  p.set_default_timeout(8000)
  for old in [True,False]:
   name=('before' if old else 'after')+str(width)
   p.goto(Path('old.html' if old else 'WindHouse.html').resolve().as_uri())
   p.wait_for_function('stamp>0')
   if not old:
    assert p.title()==p.inner_text('h1')=='Wind House'
    assert ev('s')==snap and ev('paused')
    print('1.1 flight migration PASS')
    click('#reset');p.wait_for_timeout(100)
   print(name,ev('[c.canvas.clientWidth,c.canvas.clientHeight,document.documentElement.scrollWidth,$("go").getBoundingClientRect().bottom]'))
   assert ev('document.documentElement.scrollWidth<=innerWidth&&$("go").getBoundingClientRect().bottom<=innerHeight')
   p.screenshot(path=name+'.png')
   if mobile:click('#go')
   else:p.keyboard.press('Space')
   p.wait_for_function('s.t>25')
   p.screenshot(path=name+'play.png')
   p.wait_for_function('abs(project(crane(s.t*dt)).x-mid)>111')
   if mobile:click('canvas')
   else:p.keyboard.press('Space')
   p.keyboard.press('p');snap=ev('s')
   assert snap['mode']=='fall'
   p.reload();assert ev('s')==snap and ev('paused')
   if old:continue
   click('#go');p.wait_for_function("s.miss===1")
   click('#retry');p.wait_for_function("s.mode==='swing'")
   p.wait_for_function("landing(crane(s.t*dt)).result!==null&&abs(landing(crane(s.t*dt)).x-mid)<30")
   p.screenshot(path='safe'+str(width)+'.png')
   p.wait_for_function("abs(landing(crane(s.t*dt)).x-mid)<8")
   if mobile:click('canvas')
   else:p.keyboard.press('Space')
   p.wait_for_function("s.stack.length===1")
   print('miss, retry and landing PASS',ev('s.stack'))
  p.close()
 assert not errors,errors
