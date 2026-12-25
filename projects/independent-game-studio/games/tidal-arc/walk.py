from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 p=b.new_page(offline=True,viewport={'width':1280,'height':900})
 errors=[]
 p.on('dialog',lambda d:d.accept());p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_default_timeout(6000)
 p.add_init_script("""const raf=requestAnimationFrame.bind(window),timer=setTimeout.bind(window);window.requestAnimationFrame=f=>raf(t=>f(t+2500));window.setTimeout=(fn,t)=>timer(fn,t===460?10:t)""")
 p.goto(Path('TidalArc.html').resolve().as_uri())
 p.click('#cup')
 ev=p.evaluate
 total=0
 for j in range(8):
  assert ev('s.map')==j//2
  for i in range(86):
   if ev('!!s.end'):break
   a,power,drill,pulse=ev('side()===(s.cup.log.length%2)?bot():[75,20,false,false]')
   for z in range(3):
    if ev('[s.bur,s.pulse]')==[drill,pulse]:break
    p.keyboard.press('q')
   p.fill('#angle',str(a));p.fill('#power',str(power))
   p.keyboard.press('Space');p.wait_for_function('!busy')
   total+=1
  assert ev('!!s.end')
  t=ev('tally(s)')
  assert t['A']+t['B']==2*(j+1)
  print(j,ev('s.end'),t)
  p.reload();assert ev('tally(s)')==t
  if j!=7:p.click('#advance')
 assert t['done'] and t['A']>t['B'] and not errors
 p.screenshot(path='winner.png')
 print('PASS 8 games keyboard + slider with accelerated presentation',total)
