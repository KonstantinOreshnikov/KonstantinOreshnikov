import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 errors=[]
 for width,height in [(375,812),(1280,900)]:
  p=b.new_page(offline=True,viewport=dict(width=width,height=height),is_mobile=width==375,has_touch=width==375)
  p.on('dialog',lambda d:d.accept());p.on('pageerror',lambda e:errors.append(str(e)))
  p.set_default_timeout(8000)
  ev=p.evaluate
  def go(i):(p.tap if width==375 else p.click)('#'+i)
  p.goto(Path('baseline.html').resolve().as_uri())
  go('next');solo=ev('s')
  p.goto(Path('TidalArc.html').resolve().as_uri())
  assert ev('s')==solo
  go('cup');assert ev('!!s.cup')
  for lang in ['EN','AZ','RU']:
   p.select_option('#language',lang)
   assert ev('document.documentElement.scrollWidth<=innerWidth')
  p.screenshot(path='cup'+str(width)+'.png')
  if width==375:go('angleUp');go('fire')
  else:p.keyboard.press('ArrowUp');p.keyboard.press('Space')
  assert ev('s.flight[0]===41')
  p.reload();p.wait_for_function('!busy&&s.turn===2')
  snap=ev('s');go('cup');assert ev('s')==solo
  go('cup');assert ev('s')==snap
  print(width,'PASS real time input + in-flight reload + solo isolation')
  def load(a):
   p.set_input_files('#file',dict(name='cup.json',mimeType='application/json',buffer=json.dumps(a).encode()))
   p.wait_for_function('s.round===12||s.end')
  for j in range(8):
   a=ev('s')
   assert a['map']==j//2 and len(a['cup']['log'])==j
   a.update(round=12,water=306,turn=2,a=75,p=20)
   for u in a['u']:a['h'][u['x']]=304
   load(a);go('fire');p.wait_for_function('!busy&&s.end==="Ничья"')
   t=ev('tally(s)');assert t['A']==t['B']==j+1
   p.reload();assert ev('tally(s)')==t
   if j!=7:go('advance')
  assert ev('tally(s).done')
  p.screenshot(path='draw'+str(width)+'.png')
  print(width,'PASS 8 forced flood draws, no double count')
  go('advance');assert ev('s.cup.log.length===0')
  print(ev("""()=>{
   let tests=0
   for(let start=0;start<4;start++)for(let i=0;i<6561;i++){
    let n=i,log=[],A=0,B=0
    for(let j=0;j<8;j++){
     let win=n%3;n=Math.floor(n/3)
     let a={cup:{start,log},end:['Победа','Поражение','Ничья'][win]}
     let pts=win===2?1:win===j%2?2:0
     A+=pts;B+=2-pts
     let t=tally(a)
     if(t.A!==A||t.B!==B||t.done!==(j===7)||t.swap!==j%2)throw Error('score')
     log.push(pts);tests++
    }
   }
   return tests
  }"""))
  for bad in [dict(start=5,log=[]),dict(start=0,log=[3]),dict(start=0,log=[1]*8),dict(start=0,log=[1,1])]:
   assert ev('g=>!cupValid({...s,cup:g})',bad)
  go('cup');assert ev('s')==solo
  p.close()
 assert not errors,errors
