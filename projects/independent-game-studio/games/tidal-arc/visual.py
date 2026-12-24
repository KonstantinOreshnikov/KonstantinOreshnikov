from playwright.sync_api import sync_playwright
from pathlib import Path
import os,time
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 print(b.version)
 errors=[]
 for width,height in [(1280,900),(375,812)]:
  for old in [True,False]:
   p=b.new_page(offline=True,viewport=dict(width=width,height=height),has_touch=width<500,is_mobile=width<500)
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.on('dialog',lambda d:d.accept())
   p.set_default_timeout(7000)
   p.goto(Path('TidalArc-0.2.0.html' if old else 'TidalArc.html').resolve().as_uri())
   ev=p.evaluate
   click=p.click if width>500 else p.tap
   name=('before' if old else 'after')+str(width)
   print(name,ev("[document.documentElement.scrollWidth,fieldBox(),$('fire').getBoundingClientRect().bottom];function fieldBox(){return [c.canvas.clientWidth,c.canvas.clientHeight]}"))
   p.screenshot(path=name+'.png')
   if not old:
    assert ev("document.documentElement.scrollWidth<=innerWidth&&$('fire').getBoundingClientRect().bottom<=innerHeight&&$('wind').textContent.includes('Ветер')")
    click('#angleDown');click('#powerUp')
    assert ev('s.a===39&&s.p===89')
    click('#angleUp');click('#powerDown')
   click('#fire')
   p.wait_for_function('!!blast')
   print('impact',ev('[s.u.map(o=>o.hp),s.note]'))
   p.screenshot(path=name+'-hit.png')
   p.wait_for_function('!busy&&!side()&&s.round===2')
   snap=ev('s');p.reload();assert ev('s')==snap
   print('round',ev('[s.u.map(o=>o.hp),s.wind]'))
   p.close()
 assert not errors,errors
