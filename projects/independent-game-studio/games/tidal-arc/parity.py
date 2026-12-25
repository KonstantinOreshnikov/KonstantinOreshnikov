from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 for script in ['pairs','holdout']:
  js=Path(script+'.js').read_text().replace('let rows=[]','let history=[],rows=[]').replace('hit(pt,b,q)','hit(pt,b,q);history.push([a,p,b,q,pt,s.u.map(o=>[o.x,o.hp]),s.water,s.end])').replace('return rows','return [rows,history]')
  for name in ['baseline.html','TidalArc.html']:
   p=b.new_page(offline=True)
   p.goto(Path(name).resolve().as_uri())
   rows,history=p.evaluate(js)
   assert len(rows)==64 and len(history)==sum(r[-1] for r in rows)
   Path(name+'.'+script+'.json').write_text(json.dumps([rows,history],ensure_ascii=False))
   if name=='baseline.html':expected=rows,history
   else:assert expected==(rows,history)
   print(script,name,len(rows),len(history),sum(r[4]=='first' for r in rows))
   p.close()
  print('PASS exact shot choices, impact coordinates, positions, HP, tide and outcomes')
