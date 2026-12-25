from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=375 if mobile else 1280,height=812 if mobile else 900))
  p.on('dialog',lambda d:d.accept())
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_default_timeout(4000)
  ev=p.evaluate
  def go(*ids):
   for i in ids:
    (p.tap if mobile else p.click)('#'+i)
    assert ev('document.documentElement.scrollWidth<=innerWidth'),i
  def put(k,*cells):go('b'+str(k),*['m'+str(i) for i in cells])
  def run(n):go(*['tick']*n)
  p.goto(Path('legacy.html').resolve().as_uri())
  put(2,19,20);put(3,21);put(7,33);put(5,34);put(6,35)
  run(7);put(10,6);put(1,30);put(3,22);put(8,18);run(1);go('copy')
  snap=ev('s')
  p.goto(Path('DeltaCity.html').resolve().as_uri())
  assert ev('s')==dict(snap,v=3,metro=None)
  go('tick','load');assert ev('s.t===8&&s.m[18]===11&&JSON.parse(localStorage["delta.city"]).v===2')
  go('tick','again','district')
  assert ev('s.m.length===80&&s.c===348&&s.metro.age===0')
  p.select_option('#tax','16')
  put(1,37,45,53,61,69,68,67,66,65)
  snap=ev('s')
  go('plan','b14','m38')
  assert ev('s')==snap and '2200' in p.inner_text('#readout') and '1800' in p.inner_text('#readout')
  go('apply','plan','water')
  assert ev('model(s).water===2200 && !$("m38").classList.contains("out")')
  go('water');put(15,46);put(16,60);put(17,70);put(2,57,58,59)
  before=ev('model(s).jobs')
  put(13,25)
  snap=ev('s')
  go('plan','b13','m29')
  assert ev('s')==snap and ev('document.querySelectorAll(".line").length>0 && !model(s).line.size')
  go('apply','plan');put(13,69,66)
  for lang in ['EN','AZ','RU']:
   p.select_option('#lang',lang)
   if lang!='RU':
    import re
    assert not re.search('[А-Яа-яёЁ]',p.inner_text('body')),p.inner_text('body')
  print('PASS water + transit dry run and apply, languages')
  assert ev('model(s).jobs')>before and ev('model(s).cover===7&&model(s).exports>0')
  print('PASS migration active + manual, south, jobs',mobile,before,ev('[model(s).jobs,s.c,model(s).net]'))
  go('route')
  p.locator('#map').screenshot(path='network'+str(mobile)+'.png')
  p.screenshot(path='line'+str(mobile)+'.png',full_page=True)
  go('route','copy');put(9,53)
  assert ev('!model(s).exports&&model(s).south===0')
  go('aid');put(1,53);assert ev('model(s).exports>0&&model(s).south===3')
  go('load');run(4)
  print('heat',ev('[s.p,s.c,model(s).heat,model(s).net]'))
  assert ev('model(s).heat&&s.c>=26')
  put(9,38)
  assert ev('model(s).shortage>0&&!model(s).exports')
  n=ev('s.p');go('tick');assert ev('s.p')<n
  put(14,38);assert ev('model(s).exports>0')
  snap=ev('s');p.reload();assert ev('s')==snap
  for _ in range(20):
   if ev('!live()'):break
   go('tick')
  print('outcome',ev('[s.t,s.p,s.c,s.state,s.metro,targets(s,model(s))]'))
  assert ev("s.state==='region'&&s.metro.streak===3")
  p.screenshot(path='region'+str(mobile)+'.png',full_page=True)
  go('again');assert ev('s.state==="free"&&s.metro.done')
  if not mobile:print(ev(Path('long.js').read_text()))
  p.close()
 assert not errors,errors
 print('PASS no page errors')
