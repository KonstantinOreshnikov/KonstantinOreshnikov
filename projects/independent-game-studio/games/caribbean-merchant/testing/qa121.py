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
 for f in [base,rc]:
  for interval in [45,120,0]:
   go(f)
   js=Path(f).read_text().split('<script>')[1].split('</script>')[0]
   p.evaluate("localStorage.clear()")
   p.reload()
   p.evaluate('()=>{'+js.replace('load();ensureEmpire();bind();bindV1();render();','load();ensureEmpire();window.sim=interval=>{'+"""
   const e=ensureEmpire(),w=livingWorld(),ports=PORTS.filter(x=>x.id!==state.current).slice(0,5);
   state.gold=100000;
   for(const p of ports)e.industries[p.id][p.produces[0]]={level:1,stored:0,capacity:100,autoPct:100};
   let raids=0,days=0,max=0,warn=0,min=100;
   const seen=new Set();
   for(let i=1;i<=720;i++){
    if(interval&&i%interval===0)for(const p of ports)recordVisit(p.id);
    for(const p of ports)state.stocks[p.id][p.produces[0]]=90;
    empireDaily(1);
    const a=Object.values(w.threats);
    for(const t of a){seen.add(t.id);min=Math.min(min,t.control)}
    if(a.length)days++;
    max=Math.max(max,a.length);
    if(ports.some(p=>alertLevel(p.id)==='warning'))warn++;
   }
   const result={interval,raids:seen.size,days,max,min,warn,gold:state.gold,revenue:e.stats.autoRevenue,sold:e.stats.autoSold,outposts:w.outposts.length};
   if(typeof settleRaid==="function"&&interval===0){
    const id=ports[0].id;w.threats={};createCityThreat(id,state.day);w.threats[id].control=40;
    hireCityGuards(id);empireDaily(4);if(citySecurity(id)!==55)throw Error("guards");
    const cash=state.gold;resolveLivingBattle(id,"threat");
    if(citySecurity(id)!==100||state.gold!==cash+3500||riskDay(id)<state.day+120)throw Error("victory");
   }
   return result
   };""")+'}')
   r=p.evaluate('n=>sim(n)',interval)
   print(f,r,flush=True)
   assert r['gold'] and r['sold'] and r['outposts']==4
   if f==rc:assert r['max']<=1 and (r['raids']==0 if interval==45 else 0<r['days']<300)
 go(rc)
 p.set_default_timeout(2500)
 snap='CaribbeanGame.getSnapshot()'
 p.on('dialog',lambda d:d.accept())
 for f in [old,base]:
  go(f)
  p.evaluate('localStorage.clear()')
  p.reload()
  initial=p.evaluate(snap)
  p.locator('.quick-buy:visible:enabled').first.click()
  data=p.evaluate(snap)
  assert data['gold']<initial['gold']
  go(rc)
  p.evaluate('localStorage.clear()')
  p.reload()
  p.locator("#helpBtn").click()
  p.locator("[data-action=importSave]").click()
  p.locator('#saveFilePicker').set_input_files(dict(name='legacy.json',mimeType='application/json',buffer=json.dumps(data).encode()))
  p.wait_for_function('CaribbeanGame.getSnapshot().gold==='+str(data['gold']))
  p.reload()
  assert p.evaluate(snap)['cargo']==data['cargo']
  p.locator('#waitBtn').click()
  p.reload()
  assert p.evaluate(snap)['day']==data['day']+1
  print('PASS',f,'buy/import/wait/reload')
 assert not errors,errors
