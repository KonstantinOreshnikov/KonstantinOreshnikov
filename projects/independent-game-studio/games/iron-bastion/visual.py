from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 print(b.version)
 errors=[]
 for width,height in [(375,812),(1280,900)]:
  mobile=width==375
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=width,height=height))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  ev=p.evaluate
  click=p.tap if mobile else p.click
  for old in [True,False]:
   name=('before' if old else 'after')+str(width)
   p.goto(Path('old.html' if old else 'IronBastion.html').resolve().as_uri())
   p.wait_for_function('stamp>0')
   if not old:
    assert ev('s')==snap and ev('paused')
    print('1.1 restore PASS')
    click('#reset')
    p.wait_for_timeout(110)
    assert p.title()==p.inner_text('h1')=='Iron Bastion'
   print(name,ev('''[ctx.canvas.clientWidth,document.documentElement.scrollWidth,$("fire").getBoundingClientRect().bottom]'''))
   p.screenshot(path=name+'.png')
   click('#go')
   p.wait_for_function('s.tick>=4')
   if mobile:click('#fire')
   else:p.keyboard.press('Space')
   assert ev('s.p.fire>0||s.shots.some(a=>a.mine)')
   p.screenshot(path=name+'play.png')
   if mobile:click('#pulse')
   else:p.keyboard.press('e')
   assert ev('s.emp===0&&s.freeze>0')
   if not old:
    assert ev("""document.documentElement.scrollWidth<=innerWidth&&$('fire').getBoundingClientRect().bottom<=innerHeight&&[.1,.5,.9].every(x=>[.1,.5,.9].every(y=>{let r=ctx.canvas.getBoundingClientRect();return document.elementFromPoint(r.x+r.width*x,r.y+r.height*y)===ctx.canvas}))""")
    print('RAF',ev('''()=>new Promise(done=>{let a=performance.now(),l=a,h=[],n=s.tick;function f(){let t=performance.now();h.push(t-l);l=t;if(t-a<2400)requestAnimationFrame(f);else done([t-a,h.length,Math.max(...h),s.tick-n])}requestAnimationFrame(f)})'''))
   click('#go');snap=ev('s')
  p.reload();assert ev('s')==snap
  click('#go');p.wait_for_function("s.mode==='lose'",timeout=65000)
  p.wait_for_timeout(100);p.screenshot(path='loss'+str(width)+'.png')
  print('loss',ev('s.tick'));click('#go');p.wait_for_function("s.mode==='play'&&s.tick<15")
  print('retry PASS')
  p.close()
 assert not errors,errors
