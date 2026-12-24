from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 for name in ['old.html','WindHouse.html']:
  p=b.new_page(offline=True)
  p.goto(Path(name).resolve().as_uri())
  traces=p.evaluate("""()=>{let all=[];s=fresh();paused=false
  for(let k=0;k<12;k++){
   if(k===4)$('tour').click()
   let snap=structuredClone(s)
   for(let hz of [30,60,120]){
    s=structuredClone(snap);acc=0;act()
    for(let i=0;i<3*hz;i++)run(1/hz)
    act();let flight=structuredClone(s)
    for(let i=0;i<hz;i++)run(1/hz)
    all.push([flight,structuredClone(s)])
   }
   s=snap;act();for(let j=0;j<lots[k].n;j++)land(0)
  }
  return all}""")
  assert all(traces[i]==traces[i+1]==traces[i+2] for i in range(0,36,3))
  if name=='old.html':ref=traces
  else:assert traces==ref
  print(name,'30/60/120 all 12 identical')
  p.close()
 print('full state 1.1 vs 1.1.1 PASS')
 p=b.new_page(offline=True)
 p.goto(Path('WindHouse.html').resolve().as_uri())
 print(p.evaluate("""()=>{s=fresh();paused=false;let count=0,miss=0,perfect=0
 for(let k=0;k<12;k++){
  if(k===4)$('tour').click()
  act()
  for(let j=0;j<lots[k].n;j++){
   let snap=structuredClone(s)
   for(let t=0;t<480;t+=17){
    s=structuredClone(snap);s.t=t
    let a=landing(crane(s.t*dt))
    if(a.x<13||a.x>407)throw Error('clip')
    act();while(s.mode==='fall')tick()
    let o=(s.done[k]||s.stack)[j]
    if(!!o!==!!a.result||o&&o.streak!==a.result.streak)throw Error('prediction')
    count++;if(!o)miss++;else if(o.streak)perfect++
   }
   s=snap;land(j%2?0:3)
  }
 }
 return {count,miss,perfect}}"""))
