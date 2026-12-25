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
  session=p.context.new_cdp_session(p)
  def hold(id,on):
   if not mobile:
    (p.keyboard.down if on else p.keyboard.up)('Space' if id=='nitro' else 'ArrowDown')
   else:
    r=p.locator('#'+id).bounding_box()
    session.send('Input.dispatchTouchEvent',dict(type='touchStart' if on else 'touchEnd',touchPoints=[dict(x=r['x']+r['width']/2,y=r['y']+r['height']/2)] if on else []))
  for old in [True,False]:
   name=('before' if old else 'after')+str(width)
   p.goto(Path('old.html' if old else 'NightViaduct.html').resolve().as_uri())
   p.wait_for_function('stamp>0')
   if not old:
    assert p.title()==p.inner_text('h1')=='Night Viaduct'
    assert ev('s')==snap and ev('paused')
    print('1.1 migration PASS')
    click('#garage');p.wait_for_timeout(100)
   print(name,ev('[c.canvas.clientWidth,c.canvas.clientHeight,document.documentElement.scrollWidth]'))
   p.screenshot(path=name+'.png')
   if mobile:click('#start');click('#right')
   else:p.keyboard.press('Enter');p.keyboard.press('ArrowRight')
   p.wait_for_function('s.race.x===2&&s.race.t>=65')
   assert ev("""document.documentElement.scrollWidth<=innerWidth&&['nitro','brake','left','right'].every(id=>{let r=$(id).getBoundingClientRect();return r.bottom<=innerHeight&&document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)===$(id)})""")
   fuel=ev('s.race.fuel')
   hold('nitro',True);p.wait_for_function('s.race.boost');p.wait_for_timeout(420)
   assert ev('s.race.fuel')<fuel
   p.screenshot(path=name+'play.png');hold('nitro',False)
   hold('brake',True);p.wait_for_function('s.race.brake');p.wait_for_timeout(200);hold('brake',False)
   if mobile:click('#start')
   else:p.keyboard.press('p')
   snap=ev('s');p.reload();assert ev('s')==snap and ev('paused')
   print('turn, boost, brake, pause, reload PASS',snap['race']['t'])
   if old:continue
   click('#start');hold('brake',True)
   p.wait_for_function('s.mode==="loss"',timeout=20000)
   hold('brake',False);click('#start')
   assert ev('s.mode==="play"&&s.race.t<30')
   print('timeout, retry PASS')
  p.close()
 assert not errors,errors
