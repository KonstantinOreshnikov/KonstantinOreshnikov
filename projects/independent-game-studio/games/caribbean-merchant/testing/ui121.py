from playwright.sync_api import sync_playwright
from pathlib import Path
import json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 p=b.new_page(offline=True)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.add_init_script('let seed=121;Math.random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)')
 old='play/CaribbeanMerchant_v1.1.html'
 base='releases/CaribbeanMerchant_v1.2.html'
 rc='play/CaribbeanMerchant_v1.2.1-RC.html'
 def go(f):
  p.goto(Path(f).resolve().as_uri())
  assert not errors,errors
 p.set_default_timeout(2300)
 def snap():return p.evaluate('CaribbeanGame.getSnapshot()')
 def click(s):
  p.locator(s+':visible').first.click()
  assert not errors,errors
 def load(x):
  p.evaluate('x=>localStorage.setItem(CaribbeanGame.getSaveKey(),JSON.stringify(x))',x)
  p.reload()
  assert not errors,errors
 go(rc)
 start=snap()
 city=start['current']
 for fail in [False,True]:
  load(start)
  p.set_viewport_size(dict(width=390 if fail else 1366,height=844))
  click('[data-tab=contracts]')
  print('width',p.evaluate('[innerWidth,document.documentElement.scrollWidth]'))
  click('[data-empire-accept]')
  x=snap()
  j=x['activeContracts'][0]
  print(j)
  assert x['cargo'][j['good']]>=j['qty'] and x['gold']<start['gold']
  if fail:
   for n in range(j['deadline']-x['day']):click('#waitBtn')
   assert snap()['activeContracts']
   click('#waitBtn')
   assert not snap()['activeContracts'] and snap()['reputation']==x['reputation']-2
   assert 'Контракт просрочен' in str(snap()['log'])
   print('expiry PASS')
  else:
   click('[data-target-route="'+j['to']+'"]')
   click('#sailBtn')
   y=snap()
   assert y['current']==j['to'],y['combat']
   click('[data-tab=contracts]')
   click('[data-contract-complete]')
   z=snap()
   print(z["activeContracts"],z["gold"]-y["gold"],z["cargo"],z["log"][:4])
   assert not z['activeContracts'] and z['gold']==y['gold']+j['reward']+300 and z['cargo'][j['good']]==0
   print('delivery PASS',y['day'],z['gold']-y['gold'])
 p.set_viewport_size(dict(width=1366,height=900))
 for win in [True,False]:
  x=json.loads(json.dumps(start))
  x.update(day=105,gold=50000)
  if win:x.update(ship='manowar',hull=400,crew=110)
  e=x['empire']
  g=next(iter(x['stocks'][city]))
  e['industries'][city][g]=dict(level=1,stored=0,capacity=150,autoPct=100)
  x['stocks'][city][g]=70
  w=e['living']
  w['threats'][city]=dict(id='raid-test',city=city,type='pirate',attacker=None,created=90,lastDamage=104,control=70)
  if not win:p.set_viewport_size(dict(width=390,height=844))
  go(base)
  for key in ['restUntil','earliest']:w.pop(key,None)
  load(x)
  click('#waitBtn')
  legacy=snap()
  go(rc)
  load(legacy)
  assert snap()['empire']['living']['threats']==w['threats']
  click('#waitBtn')
  before=snap()
  p.reload()
  assert snap()['empire']['living']['threats']==w['threats']
  click('[data-tab=adventure]')
  click('[data-living-defend]')
  print('tactical widths',p.evaluate('[innerWidth,document.documentElement.scrollWidth,document.querySelector(".tactical-modal").scrollWidth]'))
  for n in range(75):
   if not snap()['combat']:break
   fire='[data-tactical-act^=fire]:enabled'
   if win and p.locator(fire).count():click(fire)
   if not snap()['combat']:break
   if n==4:click('[data-tactical-sail="0"]')
   click('[data-tactical-act=move]')
  y=snap()
  print('battle',win,n,y['hull'],y['gold'],y['winCount'],y['log'][:2])
  assert not y['combat'] and (city not in y['empire']['living']['threats'])==win
  if win:
   click('#waitBtn')
   rev=lambda s:s['empire']['stats']['autoRevenue']
   print('income',rev(before)-rev(legacy),rev(snap())-rev(y))
   assert rev(snap())-rev(y)>rev(before)-rev(legacy)>0
  else:assert y['gold']==before['gold']-int(before['gold']*.08)
