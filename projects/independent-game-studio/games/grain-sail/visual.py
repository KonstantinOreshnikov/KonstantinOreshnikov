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
  click=p.tap if width==375 else p.click
  ev=p.evaluate
  for n,file in [('before','old.html'),('after','GrainSail.html')]:
   p.goto(Path(file).resolve().as_uri())
   if n=='after':
    assert ev('s')==snap;click('#restart')
   ev('scrollTo(0,0)')
   p.screenshot(path=n+str(width)+'.png')
   print(n,width,ev('document.querySelector("canvas").clientWidth'))
   if n=='before':
    click('#t1');click('#b5');click('#manual');snap=ev('s')
   else:
    p.goto(Path('old.html').resolve().as_uri());click('#restore');assert ev('s')==snap
    p.goto(Path(file).resolve().as_uri());assert ev('s')==snap
    click('#restore');assert ev('s')==snap
  click('#restart')
  for lang in ['EN','AZ','RU']:
   p.select_option('#lang',lang)
   for tab in ['build','trade','league','voyage']:
    click('#'+tab)
    assert ev('document.documentElement.scrollWidth<=innerWidth && document.title==="Grain & Sail"')
    if lang!='RU':
     bad=re.findall('[^\\n]*[А-Яа-яёЁ][^\\n]*',p.inner_text('body'))
     assert not bad,bad
   p.locator('#tabs').evaluate('n=>n.scrollIntoView()');p.screenshot(path='cargo'+lang+str(width)+'.png')
   p.screenshot(path=lang+str(width)+'.png',full_page=True)
   assert ev('document.querySelectorAll("#manifest .low").length>=2')
   click('#find');assert ev('pick===20')
  click('#unlock');click('#b8');click('#voyage');click('#find');assert ev('s.tile[pick]===8')
  click('#manual');snap=ev('s');click('#day');p.reload();assert ev('s.day===1')
  click('#restore');assert ev('s')==snap
  p.close()
 assert not errors,errors
 print('PASS pier, manual, reload, widths')
