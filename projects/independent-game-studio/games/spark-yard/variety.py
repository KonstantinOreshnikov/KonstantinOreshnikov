from playwright.sync_api import sync_playwright
import os
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 p.goto(Path('SparkYard.html').resolve().as_uri())
 print(p.evaluate("""()=>{let pilot="""+Path('pilot.js').read_text()+"""
 let log=[]
 for(let map=0;map<5;map++)for(let task=0;task<3;task++){
 let totals=[0,0,0],seeds=[],goal=0
 for(let seed=1;seed<=20;seed++){
 s=fresh(map,false,seed,[0,0],1,task);start()
 while(s.mode==='live'){
 for(let k of pilot())if(k>=0){press(0,k);release()}
 tick()
 if(s.time%20===0&&!valid(s))throw Error('state')
 if(s.time>1200)throw Error('time')
 }
 if(!valid(s))throw Error('end')
 totals[s.winner+1]++
 if(!s.winner)seeds.push(seed)
 if(task&&s.points[0]===(task===1?3:120))goal++
 }
 log.push([map,task,totals,seeds,goal])
 }
 return log}"""))
