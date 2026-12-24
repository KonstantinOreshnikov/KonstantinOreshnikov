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
  p.set_default_timeout(9000)
  for old in [True,False]:
   name=('before' if old else 'after')+str(width)
   p.goto(Path('old.html' if old else 'TwinLights.html').resolve().as_uri())
   p.wait_for_function('stamp>0')
   if not old:
    assert p.title()==p.inner_text('h1')=='Twin Lights'
    assert ev('s')==snap and ev('paused')
    print('1.1 migration PASS')
    click('#again');p.wait_for_timeout(100)
   print(name,ev('[c.canvas.clientWidth,c.canvas.clientHeight,document.documentElement.scrollWidth,$("hold").getBoundingClientRect().bottom]'))
   assert ev('document.documentElement.scrollWidth<=innerWidth')
   p.screenshot(path=name+'.png')
   if mobile:click('#go');click('#hold');click('#left')
   else:p.keyboard.press('Enter');p.keyboard.press('c');p.keyboard.press('ArrowLeft')
   p.wait_for_function('s.used&&s.piece.x===2')
   p.screenshot(path=name+'play.png')
   click('#go');snap=ev('s');p.reload()
   assert ev('s')==snap and ev('paused')
   if old:continue
   assert ev("""$('hold').getBoundingClientRect().bottom<=innerHeight&&['pair','reserve'].every(k=>$(k).children.length===2&&$(k).scrollWidth<=$(k).clientWidth)&&[.1,.5,.9].every(x=>[.1,.5,.9].every(y=>{let r=c.canvas.getBoundingClientRect();return document.elementFromPoint(r.x+r.width*x,r.y+r.height*y)===c.canvas}))""")
   click('#go');click('#levels summary');p.wait_for_function('paused')
   assert ev('$("route").children.length===10')
   click('#help summary');p.wait_for_function('!$("levels").open')
   click('#help summary');click('#again');click('#go');click('#drop')
   p.wait_for_function('s.phase==="flash"');p.screenshot(path='flash'+str(width)+'.png')
   p.wait_for_function('s.phase==="clear"')
   assert ev('s.score===640&&s.medals===1')
   p.reload();assert ev('s.score===640&&s.medals===1')
   print('preview, hold, guide, pause, drop, clear and reload PASS')
  p.close()
 assert not errors,errors
