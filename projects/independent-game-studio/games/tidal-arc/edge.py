import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 p.set_default_timeout(9000)
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('dialog',lambda d:d.accept())
 p.goto(Path('TidalArc.html').resolve().as_uri())
 ev=p.evaluate
 print('Chromium',b.version,flush=True)
 for bad in ['s.u[2]=null','s.h[4]=null','s.round=999','s.turn=9','s.u[0].hp=0','s.flight=[10,Infinity]']:
  ev('() => {let s=fresh();'+bad+';localStorage.setItem(key,JSON.stringify(s))}')
  p.reload()
  assert ev('valid(s)&&s.note.length>0&&!busy&&!$("panel").disabled')
 print('PASS 6 damaged saves')
 ev('s=fresh();s.round=12;s.water=306;s.turn=2;s.u.forEach(o=>s.h[o.x]=304);s.flight=[30,85,false];save()')
 p.reload()
 p.wait_for_function('s.end==="Ничья"&&!busy')
 assert ev('s.u.every(o=>!o.hp)&&s.water===296')
 p.reload()
 assert ev('s.end==="Ничья"&&$("panel").disabled')
 p.screenshot(path='draw.png')
 print('PASS forced simultaneous flood and terminal reload')
 p.click('#reset')
 p.keyboard.press('Space')
 assert ev('busy&&Boolean(s.flight)')
 p.reload()
 assert ev('busy&&s.flight[1]===88')
 p.wait_for_function('blast&&side()===1')
 snap=ev('s')
 p.reload()
 assert ev('s')==snap
 p.wait_for_function('busy&&side()===1&&Boolean(s.flight)')
 aim=ev('s.flight')
 p.reload()
 assert ev('s.flight')==aim
 p.wait_for_function('!busy&&!side()')
 assert ev('s.round===2&&s.water===406&&!s.flight')
 print('PASS player flight, blast, AI flight, one tide')
 ev('shoot(45,100,false)')
 p.click('#reset')
 p.wait_for_timeout(2100)
 assert ev('JSON.stringify(s)===JSON.stringify(fresh())&&!busy')
 print('PASS reset during flight')
 print(ev("""() => {
 let log=[]
 for(let i=0;i<12;i++){
  s=fresh();s.wind=[-18,0,18][i%3]
  s.u[0].x=38+12*i;s.u[2].x=861-12*i
  if(i%2)s.u[1].hp=0
  if(i%4===2)s.u[3].hp=0
  if(i%3===2)s.turn=2
  let n=0
  while(!s.end&&n<50){
   if(!valid(s))throw Error('invalid '+i)
   let [a,p,b,pulse]=side()?bot():[[12,20,false],[75,100,true],[45,100,false],[26,71,true]][(i+n)%4]
   let path=trace(a,p)
   if(!path.length||path.length>=599)throw Error('trace')
   hit(path.at(-1),b,pulse);n++
  }
  if(!s.end||!valid(s))throw Error('stall '+i)
  log.push([i,n,s.end])
 }
 return log
}"""))
 print('PASS 12 distinct AI simulations (synchronous browser logic)')
 p.reload()
 ev('s.u[0].x=38;ready()')
 assert ev('$("back").disabled')
 for _ in range(5):p.keyboard.press('ArrowRight')
 assert ev('s.steps===0&&actor().x===74')
 assert not errors,errors
 print('PASS shoreline, step budget, zero page errors')
