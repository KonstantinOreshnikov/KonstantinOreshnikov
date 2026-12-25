from playwright.sync_api import sync_playwright
from pathlib import Path
import os
old=Path('legacy.html').resolve().as_uri()
url=Path('GrainSail.html').resolve().as_uri()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 errors=[]
 for mobile in [False,True]:
  p=b.new_page(offline=True,has_touch=mobile,is_mobile=mobile,viewport=dict(width=375 if mobile else 1280,height=812 if mobile else 900))
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('dialog',lambda d:d.accept())
  p.set_default_timeout(7000)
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
  p.goto(url if mobile else Path('GrainSail-0.2.2.html').resolve().as_uri())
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
  if not mobile:
   click('manual');snap=ev('s');p.goto(url);assert ev('s')==snap
   click('restore');assert ev('s')==snap
   assert ev('JSON.parse(localStorage["grain.sail.02"]).guild.eta>0')
   print('PASS active trade migration')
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
  click('ending')
  print('START',ev('[s.wood,s.cloth,s.bread,s.coin,free(s)]'))
  Path('source.json').write_text(ev('JSON.stringify(s)'))
  start=ev('s')
  click('split')
  assert ev('s.guild.tools===33 && s.guild.sails===6 && s.guild.depots.cape===0 && !s.guild.depots.badge')
  assert ev('s.wood')==start['wood'] and ev('s.cloth')==start['cloth']
  assert p.is_disabled('#ship1')
  for lang in ['AZ','EN','RU']:
   p.select_option('#lang',lang)
   assert ev('document.documentElement.scrollWidth<=innerWidth')
   if lang!='RU':
    import re
    assert not re.search('[А-Яа-яёЁ]',p.inner_text('#depots')),p.inner_text('#depots')
  def shot(title):
   p.locator('#depots').evaluate('n=>n.scrollIntoView()')
   p.screenshot(path=title+str(mobile)+'.png')
  shot('stores')
  click('local0','local1')
  assert ev('s.guild.depots.cape===6&&s.guild.depots.isle===2&&s.guild.depots.cloth===4')
  days(1)
  assert ev('s.guild.tools===36&&s.guild.sails===7&&s.guild.depots.cape===4')
  if ev('s.cloth<7'):
   click('trade');p.select_option('#goods','cloth');p.select_option('#qty',label='5');click('buy','league')
  for i in range(3):
   p.select_option('#lane',str(i))
   if not i:p.select_option('#lots','2')
   else:p.select_option('#lots','1')
   if i==1:click('pilot')
   click('freight')
   assert p.is_disabled('#ship0')
   if i==2:shot('sea')
   click('manual')
   snap=ev('s');p.reload();assert ev('s')==snap
   click('league','day','restore');assert ev('s')==snap
   days(snap['guild']['eta'])
   print('arrival',i,ev('s.guild.depots'))
   assert ev('s.guild.depots.done')[i]==1
  for i in [0,1]:
   click('ship'+str(i));days(ev('s.guild.eta'))
  assert ev('s.guild.depots.badge&&s.guild.sent.join()==="3,3"')
  shot('award')
  snap=ev('s');p.reload();assert ev('s')==snap
  print('PASS charter',mobile,ev('[s.day,s.coin,s.guild.sent,s.guild.depots.badge]'))
  p.close()
 assert not errors,errors
