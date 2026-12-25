from playwright.sync_api import sync_playwright
from pathlib import Path
import os,re
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 errors=[]
 for width,height in [(375,812),(1280,900)]:
  p=b.new_page(viewport=dict(width=width,height=height),offline=True,is_mobile=width==375,has_touch=width==375)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  ev=p.evaluate
  def go(*ids):
   for i in ids:
    (p.tap if width==375 else p.click)('#'+i)
    assert ev('document.documentElement.scrollWidth<=innerWidth')
  for n,file in [('before','old.html'),('after','DeltaCity.html')]:
   p.goto(Path(file).resolve().as_uri())
   p.screenshot(path=n+str(width)+'.png')
   print(n,width,ev('[$("map").clientWidth,$("m0").clientWidth]'))
   if n=='before':snap=ev('s');go('copy')
   else:assert ev('s')==snap
  go('zoom');assert ev('document.querySelector("#map").clientWidth>document.querySelector("#viewport").clientWidth*1.4');go('zoom')
  go('plan','b5','m34')
  assert ev('s')==snap and ev('document.querySelectorAll(".covered").length>5 && !$("apply").hidden')
  p.locator('#layers').evaluate('n=>n.scrollIntoView()')
  p.screenshot(path='preview'+str(width)+'.png')
  for lang in ['EN','AZ','RU']:
   p.select_option('#lang',lang)
   assert ev('document.title==="Delta City"&&document.documentElement.scrollWidth<=innerWidth')
   if lang!='RU':assert not re.search('[А-Яа-яёЁ]',p.inner_text('body')),p.inner_text('body')
  go('apply');assert ev('s.c===274&&s.m[34]===5&&model(s).reach[0]===2')
  go('m34');assert ev('$("apply").hidden')
  go('load');assert ev('s')==snap
  go('b2','m19','tick','copy');snap=ev('s');p.reload();assert ev('s')==snap
  go('reset','load');assert ev('s')==snap
  p.close()
 assert not errors,errors
 print('PASS service preview, no spend, apply, invalid, RU EN AZ, copy and reload')
