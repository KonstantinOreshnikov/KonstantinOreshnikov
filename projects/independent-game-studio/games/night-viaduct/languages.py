import os,re
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 errors=[]
 for width,height in [(375,812),(1280,900)]:
  p=b.new_page(offline=True,viewport=dict(width=width,height=height),has_touch=width==375,is_mobile=width==375)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.goto(Path('NightViaduct.html').resolve().as_uri())
  ev=p.evaluate
  p.set_default_timeout(4500)
  for stage in ['garage','pause']:
   if stage=='pause':
    p.click('#start');p.wait_for_function('s.race.t>20');p.click('#start')
   for i in [1,2,0]:
    state=ev('s')
    p.select_option('#language',index=i)
    assert p.title()==p.inner_text('h1')=='Night Viaduct'
    assert state==ev('s') and ev('document.documentElement.scrollWidth<=innerWidth')
    if i:
     visible=ev('document.body.innerText+Array.from(document.querySelectorAll("[aria-label]"),e=>e.ariaLabel).join(" ")')
     assert not re.search('[А-Яа-яЁё]',visible),visible
    print(width,stage,i,p.inner_text('#start'),p.inner_text('#trackName'))
    p.screenshot(path=f'{stage}-{width}-{i}.png')
  p.close()
 assert not errors,errors
 print('PASS language switch, branding, no state changes, width')
