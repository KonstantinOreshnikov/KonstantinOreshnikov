from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 for name in ['old.html','IronBastion.html']:
  p=b.new_page(offline=True)
  p.add_init_script('window.requestAnimationFrame=cb=>window.runFrame=cb')
  p.goto(Path(name).resolve().as_uri())
  results=[]
  for hz in [30,60,120]:
   out=p.evaluate('''hz=>Array.from({length:6},(_,m)=>{
    held.clear();s=fresh(m,1234);fx=[];stamp=acc=0;advance();press(4)
    for(let i=1;i<=hz*4;i++)runFrame(4000*i/(4*hz)+0.001)
    if(s.tick!==80||!valid(s))throw Error(s.tick)
    return s
   })''',hz)
   results.append(out)
  assert results[0]==results[1]==results[2]
  if name=='old.html':original=out
  else:assert out==original
  print(name,'6 maps × 30/60/120 Hz × 80 ticks PASS')
  p.close()
 print('exact state parity PASS')
