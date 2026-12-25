from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'])
 for v in [2,'4-rc1']:
  for mobile in [True,False]:
   name=('before' if v==2 else 'after')+('-mobile' if mobile else '-desktop')
   p=b.new_page(offline=True,viewport=dict(width=375 if mobile else 1280,height=812 if mobile else 900),is_mobile=mobile,has_touch=mobile)
   p.set_default_timeout(3000)
   errors=[]
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.goto((root/f'dist/KingdomsOfEmber_v1.{v}.html').as_uri())
   js=p.evaluate
   def snap(s=''):
    p.screenshot(path=name+s+'.png')
    print(name,s,p.locator('#board').bounding_box(),js('document.documentElement.scrollWidth'),errors)
   snap()
   def hit(s):
    (p.tap if mobile else p.click)(s)
   def tile(x,y):
    r=p.locator('#board').bounding_box()
    (p.touchscreen.tap if mobile else p.mouse.click)(r['x']+(x+.5)*r['width']/16,r['y']+(y+.5)*r['height']/12)
   if v==2:
    tile(3,4);tile(5,5)
    with p.expect_download() as dl:hit('#btnExport')
    old=dl.value.path().read_bytes()
    p.close();continue
   hit('#menu summary')
   with p.expect_file_chooser() as chooser:hit('#btnImport')
   chooser.value.set_files(dict(name='old.json',mimeType='application/json',buffer=old))
   p.wait_for_function('buildingAt(5,5).owner===0')
   assert js('G')==json.loads(old)
   p.reload();assert js('G')==json.loads(old)
   hit('#btnNew');hit('#modalActions button:nth-child(4)');hit('#modalActions button:nth-child(2)')
   assert js('G.scenario===4')
   tile(4,2);tile(7,2)
   assert js('towns(0)===1')
   hit('#btnThreat');snap('-delta')
   if mobile:hit('#scale');snap('-fit')
   hit('#btnNew');hit('#modalActions button:nth-child(2)')
   tile(2,3);tile(2,4);tile(2,3)
   p.locator('#recruit button:enabled').first.click()
   assert js('G.gold[0]<850 && G.units.length===9')
   print(name,'hired',js('G.gold'))
   for turn in range(10):
    shot=js("""()=>{
     for(const a of G.units.filter(u=>!u.owner&&!u.acted))
      for(const k of [a.y*16+a.x,...Object.keys(getMoves(a))]){
       let x=k%16,y=Math.floor(k/16);
       for(const e of G.units.filter(v=>v.owner))
        if(attackPossible({...a,x,y},e))return [a.x,a.y,x,y,e.x,e.y,e.hp]
      }
    }""")
    if shot:
     x,y,i,j,a,c,h=shot
     tile(x,y)
     if (x,y)!=(i,j):tile(i,j)
     tile(a,c)
     hp=js(f'unitAt({a},{c})?.hp??0')
     print(name,'turn',js('G.turn'),shot,hp)
     assert hp<h
     snap('-combat')
     break
    hit('#endTurn')
    if p.is_visible('#overlay'):hit('#modalActions button:first-child')
    p.wait_for_function('!lock&&G.side===0')
   else:raise AssertionError('no battle')
   hit('#menu summary')
   with p.expect_download() as dl:hit('#btnExport')
   saved=dl.value.path().read_bytes()
   hit('#btnNew');hit('#modalActions button:first-child')
   hit('#menu summary')
   with p.expect_file_chooser() as chooser:hit('#btnImport')
   chooser.value.set_files(dict(name='field.json',mimeType='application/json',buffer=saved))
   p.wait_for_function('G.turn>1')
   p.reload();assert js('G')==json.loads(saved)
   assert not errors
 print('v1.2 migration + restart + Delta capture')
 for i in (4,5):
  for d in ('easy','normal','hard'):
   print(i,d,js("""([i,d])=>[false,true].map(swap=>{
     newGame(i,d);
     if(swap){
       for(const o of [...G.units,...G.buildings])if(o.owner>=0)o.owner=1-o.owner;
       G.gold.reverse()
     }
     for(let n=0;n<400&&!G.result;n++){aiTurn(G.side);if(!G.result)startSide(1-G.side)}
     if(!G.result)throw Error('timeout')
     return [G.result,G.turn,G.points,buildingAt(5,3)?.owner]
   })""",[i,d]))
 b.close()
