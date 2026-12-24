from playwright.sync_api import sync_playwright
import os
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 p=b.new_page(offline=True,viewport=dict(width=1280,height=900))
 p.goto(Path('TwinLights.html').resolve().as_uri())
 p.keyboard.press('t');p.keyboard.press('Enter')
 path=p.evaluate("""()=>{
 let prior=s,r=91,random=n=>((r=(Math.imul(r,1664525)+1013904223)>>>0)>>>8)%n
 try{
 for(let trial=0;trial<4000;trial++){
 s=structuredClone(prior);let path=[]
 for(let j=0;j<10&&s.phase==='fall';j++){
 let rot=random(4);for(let k=0;k<rot;k++)rotate()
 let from=s.piece.x,x=1+random(6)
 while(s.piece.x!==x&&shift(Math.sign(x-s.piece.x),0)){}
 path.push([rot,s.piece.x-from])
 while(shift(0,1)){}lock()
 while(['flash','settle'].includes(s.phase)){
 if(s.chain>=2)return path
 advance()
 }
 }
 }
 }finally{s=prior}
}""")
 print('planned moves',path)
 assert path
 for j,(rot,delta) in enumerate(path):
  for _ in range(rot):p.keyboard.press('ArrowUp')
  for _ in range(abs(delta)):p.keyboard.press('ArrowRight' if delta>0 else 'ArrowLeft')
  p.keyboard.press('Space')
  if j+1==len(path):
   p.wait_for_function("s.phase==='flash'&&s.chain>=2",timeout=6000)
   p.screenshot(path='cascade.png')
   print('PASS keyboard cascade',p.evaluate('[s.phase,s.chain,s.score,s.serial]'))
  else:p.wait_for_function("s.phase==='fall'",timeout=5000)
