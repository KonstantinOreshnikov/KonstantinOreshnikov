from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 for name in ['old.html','IronBastion.html']:
  p=b.new_page(offline=True,viewport=dict(width=375,height=812),has_touch=True,is_mobile=True)
  p.goto(Path(name).resolve().as_uri());p.tap('#go')
  print(name,p.evaluate('''()=>new Promise(done=>{let a=performance.now(),l=a,h=[],n=s.tick;function f(){let t=performance.now();h.push(t-l);l=t;if(t-a<3200)requestAnimationFrame(f);else done([t-a,h.length,Math.max(...h),s.tick-n])}requestAnimationFrame(f)})'''))
  print(p.evaluate('''()=>Array.from({length:6},(_,m)=>{held.clear();s=fresh(m,1234);fx=[];advance();press(4);for(let i=0;i<120;i++)tick();return [s.mode,s.tick]})'''))
  p.close()
