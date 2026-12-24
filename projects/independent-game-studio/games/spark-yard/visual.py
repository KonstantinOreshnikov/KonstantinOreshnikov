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
  p.set_default_timeout(7000)
  for old in [True,False]:
   name=('before' if old else 'after')+str(width)
   p.goto(Path('old.html' if old else 'SparkYard.html').resolve().as_uri())
   p.wait_for_function('last>0')
   if not old:
    assert p.title()==p.inner_text('h1')=='Spark Yard'
    assert ev('s')==snap and ev('pause')
    print('1.1 migration PASS')
    click('#reset');p.wait_for_timeout(100)
   print(name,ev('[c.canvas.clientWidth,c.canvas.clientHeight,document.documentElement.scrollWidth,$("p04").getBoundingClientRect().bottom]'))
   assert ev('document.documentElement.scrollWidth<=innerWidth')
   p.screenshot(path=name+'.png')
   if mobile:click('#go');click('#p04');click('#p01')
   else:p.keyboard.press('Enter');p.keyboard.press('Space');p.keyboard.press('ArrowRight')
   p.wait_for_function('s.time>5')
   assert ev('s.units[0].i===15&&s.bombs.some(b=>b.i===14)')
   p.screenshot(path=name+'play.png')
   click('#go');snap=ev('s');p.reload()
   assert ev('s')==snap and ev('pause')
   if old:continue
   click('#go')
   assert ev("""$('p04').getBoundingClientRect().bottom<=innerHeight&&[.1,.5,.9].every(x=>[.1,.5,.9].every(y=>{let r=c.canvas.getBoundingClientRect();return document.elementFromPoint(r.x+r.width*x,r.y+r.height*y)===c.canvas}))""")
   area=ev('Array.from(rays(s.bombs.find(b=>b.i===14)))')
   p.wait_for_function('s.mode==="over"')
   assert ev('s.winner===1&&s.score[1]===1&&!s.units[0].alive')
   assert all(ev('s.fire['+str(i)+']') for i in area)
   p.screenshot(path='impact'+str(width)+'.png')
   print('zone',area,'outcome',ev('s.score'))
   p.reload();assert ev('s.score[1]===1')
   click('#go');assert ev('s.round===2&&s.mode==="live"')
   click('#reset');assert ev('s.mode==="ready"&&s.time===0')
   print('loss, reload, next, reset PASS')
  p.close()
 assert not errors,errors
