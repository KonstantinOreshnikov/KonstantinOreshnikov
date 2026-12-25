from playwright.sync_api import sync_playwright
from pathlib import Path
import os
old=Path('legacy.html').resolve().as_uri()
url=Path('GrainSail.html').resolve().as_uri()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=360 if mobile else 1340,height=800 if mobile else 980))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(2500)
  ev=p.evaluate
  def click(*ids):
   for i in ids:
    if p.locator('#'+i).is_disabled():raise AssertionError([i,ev('s')])
    (p.tap if mobile else p.click)('#'+i)
    assert ev('valid(s)&&document.documentElement.scrollWidth<=innerWidth'),i
  def days(n):
   for _ in range(n):click('day')
  def sell(item,n,times):
   click('trade');p.select_option('#goods',item);p.select_option('#qty',label=str(n))
   click(*(['sell']*times))
  p.goto(old)
  p.click('#t1');p.click('#b5');p.click('#manual');p.click('#day')
  snap=ev('s');p.goto(url);assert ev('s')==dict(snap,v=2,guild=None)
  click('restore');assert ev('s.day===0&&s.tile[1]===5')
  assert ev('JSON.parse(localStorage["grain.sail.01"]).v===1')
  click('restart','t1','b5','t2','b6','t3','b7')
  days(3);sell('cloth',5,1);click('t4','unlock','t13','b8')
  days(2);click('yes','day','manual')
  days(3);assert ev("s.phase==='lost'&&s.debt===3")
  click('restore','day','day');assert ev('s.debt===2')
  sell('cloth',5,1);days(2);assert ev('s.debt===0')
  sell('wood',10,2);click('voyage','sail');days(3);click('no','day')
  assert ev("s.phase==='won'&&s.day===14")
  print('PASS migration, bankruptcy, manual restore, debt rescue, winter',mobile,ev('[s.wood,s.coin,s.cloth]'))
  click('ending','join','t14','b7')
  sell('wood',10,2);click('league','site0','job0','job1')
  days(2);click('tech0','portDay','ship0')
  snap=ev('s');p.reload();assert ev('s')==snap
  click('league');days(2);assert ev('s.event===2')
  click('yes','day');assert ev('s.guild.sent[0]===1')
  click('site1','job2','job3','reserve','reserve')
  for lang in ["EN","AZ","RU"]:
   p.select_option("#lang",lang)
   if lang!="RU":
    import re
    assert not re.search("[А-Яа-яёЁ]",p.inner_text("body")),p.inner_text("body")
  p.locator('#tabs').evaluate('n=>n.scrollIntoView()');p.screenshot(path='route'+str(mobile)+'.png')
  p.screenshot(path='islands'+str(mobile)+'.png',full_page=True)
  days(1);sell('grain',10,2);sell('bread',10,2);click('league','tech1');days(2)
  click('ship1','manual');days(2)
  assert ev('s.event===3')
  snap=ev('s');p.reload();assert ev('s')==snap
  click('no','league','day','ship0')
  days(2);click('ship1');days(3)
  print('union',ev('[s.phase,s.day,s.pop,s.coin,s.mood,s.guild]'))
  assert ev("s.phase==='union'&&s.guild.award")
  p.screenshot(path='charter'+str(mobile)+'.png',full_page=True)
  click('ending','day')
  assert ev('s.phase==="free"&&s.guild.award')
  if not mobile:print(ev(Path('stress.js').read_text()))
  p.close()
 assert not errors,errors
