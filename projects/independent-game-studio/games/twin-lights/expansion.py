from playwright.sync_api import sync_playwright
from pathlib import Path
import os,hashlib
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True,is_mobile=True,has_touch=True,viewport=dict(width=360,height=800))
 errors=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('dialog',lambda d:d.accept())
 p.set_default_timeout(6000)
 ev=p.evaluate
 old=Path('legacy.html')
 assert hashlib.sha256(old.read_bytes()).hexdigest()=='27e9127b3081fe9dbc486f199a61a79e24b93cfd71196f4f5cdd0d28edc0a996'
 url=Path('TwinLights.html').resolve().as_uri()
 p.goto(old.resolve().as_uri())
 boards=ev('[0,1,2,3,4].map(n=>stage(n,42).board)')
 p.tap('#go');p.tap('#turn');p.tap('#left');p.tap('#go');prior=ev('s')
 p.goto(url)
 assert ev('[0,1,2,3,4].map(n=>stage(n,42).board)')==boards
 assert ev("JSON.parse(localStorage.getItem('twinlights.1'))")==prior
 for k,v in prior.items():
  if k!='v':assert ev('s')[k]==v
 print('PASS active 1.0 migration and five boards')
 p.goto(old.resolve().as_uri())
 ev("""()=>{s=stage(4,42,6000);s.board.fill(null);s.phase='won';s.score=7200;if(!valid(s))throw Error('old');save();localStorage.removeItem('twinlights.11');localStorage.removeItem('twinlights.11.bak')}""")
 p.goto(url);assert ev('s.phase==="clear"&&s.score===7200')
 p.tap('#pace');p.tap('#go')
 assert ev('s.n===5&&s.calm&&s.bank===7200')
 first=ev('s.piece.colors')
 p.tap('#hold');p.wait_for_timeout(1200)
 assert ev('s.stash')==first and ev('s.used&&s.piece.y===0&&$("hold").disabled&&valid(s)')
 p.screenshot(path='training.png',full_page=True)
 with p.expect_download() as dl:p.tap('#out')
 dl.value.save_as('save.json')
 snap=ev('s');p.tap('#again')
 with p.expect_file_chooser() as fc:p.tap('#load')
 fc.value.set_files('save.json')
 p.wait_for_function('paused&&s.used')
 assert ev('s')==snap
 p.reload();assert ev('s')==snap and ev('paused')
 p.set_input_files('#file',dict(name='bad.json',mimeType='application/json',buffer=b'{}'))
 p.wait_for_function('$("save").textContent.includes("Неверный")');assert ev('s')==snap
 p.tap('#go');p.tap('#drop')
 p.wait_for_function('s.phase==="fall"&&!s.used')
 p.keyboard.press('c');assert ev('s.piece.colors')==first
 p.keyboard.press('t');p.wait_for_function('s.piece.y>0')
 p.tap('#go')
 for width,height in [(360,800),(800,360)]:
  p.set_viewport_size(dict(width=width,height=height));p.wait_for_timeout(160)
  print(width,ev('[scrollY,document.querySelector("canvas").getBoundingClientRect().top,$("hold").getBoundingClientRect().bottom,innerHeight]'))
  assert ev('document.querySelector("canvas").getBoundingClientRect().top>=0&&document.documentElement.scrollWidth<=innerWidth&&$("hold").getBoundingClientRect().bottom<=innerHeight')
 print('PASS old finale, step mode, hold, exchange, JSON, reload, auto, layouts')
 print(ev("""()=>{
 let ok=(v,t)=>{if(!v)throw Error(t)}
 s=stage(7);s.board.fill(null);s.serial=5
 for(let j=0;j<4;j++)s.board[112+j]={color:1,id:j+1}
 s.board[113]={color:1,id:0,star:true}
 s.board[121]={color:2,id:0,star:true}
 s.board[122]={color:0,id:0,ice:true}
 s.board[120]={color:0,id:0}
 scan();ok(hits(s.board).size===7,'chain footprint')
 advance();ok(remaining()===1&&!s.board[122].ice&&s.score===610,'ice or star')
 for(let i=119;i>116;i--)s.board[i]={color:0,id:i-116}
 s.board[123]={color:0,id:5};s.board[124]={color:0,id:4};s.board[125]={color:0,id:3}
 scan();ok(s.chain===2,'second')
 advance();ok(!remaining()&&s.score===1080,'cascade bonus')
 s=stage(5);s.board.fill(null);s.serial=9;scan();ok(s.phase==='clear'&&s.medals===32,'par')
 start();ok(s.medals===32,'carry')
 s=stage(6);s.board.fill(null);s.serial=15;scan();ok(!s.medals,'no award')
 for(let edit of [a=>a.stash=[1,1],a=>a.used=true,a=>a.medals=1024,a=>a.board.find(Boolean).star=true,a=>a.board.find(Boolean).ice=true]){
 let a=stage(1);edit(a);ok(!valid(a),'bad')
 }
 return 'PASS star propagation, ice, chain multiplier, bonus, medals and invalid states'
}"""))
 assert not errors,errors
