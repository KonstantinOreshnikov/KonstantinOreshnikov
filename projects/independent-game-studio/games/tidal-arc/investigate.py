from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
rows=list(map(json.loads,open('baseline.html.jsonl')))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 p=b.new_page(offline=True);p.goto(Path('baseline.html').resolve().as_uri())
 for row in rows:
  if row['map'] or (row['seed'],row['lead'],row['variant']) not in [(103,0,0),(103,1,2),(109,1,0),(109,0,2)]:continue
  print(row['seed'],row['variant'],p.evaluate("""r=>{
   s=fresh(0,1);s.turn=2*r.lead;s.lead=r.lead;s.wind=r.variant?-r.wind:r.wind
   s.u.forEach((o,i)=>o.x=r.variant?899-r.x[i^2]:r.x[i])
   let [a,p,b,q]=bot()
   hit(trace(a,p).at(-1),b,q)
   let scores=[]
   let test=eval('('+bot.toString().replace('if(score>best)','scores.push([score,a,p,k]);if(score>best)')+')')
   let choice=test()
   return [choice,scores.sort((a,b)=>b[0]-a[0]).slice(0,4)]
  }""",row))
