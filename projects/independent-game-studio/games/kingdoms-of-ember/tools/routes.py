"""Pure UI routes. State reads are assertions. No calls to game actions."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parents[1]
errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'])
 def start(v,m,i):
  global p
  p=b.new_page(offline=True,viewport=dict(width=375 if m else 1280,height=812 if m else 900),is_mobile=m,has_touch=m)
  p.set_default_timeout(5000)
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.on('request',lambda r:errors.append(r.url) if r.url.startswith('http') else None)
  p.goto((root/f'dist/KingdomsOfEmber_v{v}.html').as_uri())
  hit('#btnNew')
  hit(f'#modalActions button:nth-child({i})')
  hit('#modalActions button:nth-child(2)')
  assert p.evaluate('G.scenario')==i
  if m:hit('#scale')
 def hit(s):(p.tap if m else p.click)(s)
 def tile(x,y):
  r=p.locator('#board').bounding_box()
  (p.touchscreen.tap if m else p.mouse.click)(r['x']+(x+.5)*r['width']/16,r['y']+(y+.5)*r['height']/12)
 def end():
  hit('#endTurn')
  if p.is_visible('#overlay') and not p.evaluate('G.result'):hit('#modalActions button:first-child')
  p.wait_for_function('!lock&&G.side===0')
 for m in [True,False]:
  for i in [4,5]:
   start('1.3.1',m,i)
   for x,y in ([(4,2),(7,2)] if i==4 else [(2,3),(5,3)]):tile(x,y)
   end()
   hit('#menu summary')
   with p.expect_download() as dl:hit('#btnExport')
   data=dl.value.path().read_bytes()
   p.close()
   start('1.4-rc1',m,i)
   hit('#menu summary')
   with p.expect_file_chooser() as fc:hit('#btnImport')
   fc.value.set_files(dict(name='131.json',mimeType='application/json',buffer=data))
   p.wait_for_function('G.turn===2')
   p.reload()
   assert p.evaluate('G')==json.loads(data)
   end()
   assert p.evaluate('G.turn===3&&validateGame(G)')
   print(m,i,'1.3.1 turn 2 exact, continued to turn 3')
   p.close()
   for active in [False,True]:
    start('1.4-rc1',m,i)
    for n in range(8):
     if p.evaluate('G.result'):break
     if i==4:
      if not n:tile(4,2);tile(7,2)
      if n==1 and active:tile(7,2);tile(7,5)
     elif not n:
      tile(2,3);tile(5,3)
      if active:
       tile(3,5);tile(4,3)
       tile(2,3);hit('button[onclick*="golem"]')
       p.locator('#board').scroll_into_view_if_needed()
       assert p.evaluate('unitAt(2,3).type==="golem"')
     elif active and p.evaluate('unitAt(5,3)?.hp<145'):
      tile(4,3);tile(5,3)
     if n==0:assert p.evaluate('G.scenario===4?towns(0)===1:buildingAt(5,3).owner===0')
     end()
    p.wait_for_selector('#overlay')
    print(m,i,active,p.evaluate('[G.result,G.turn,G.points,buildingAt(5,3)?.owner,G.buildings.slice(0,2).map(b=>b.owner)]'))
    p.screenshot(path=f'route-{m}-{i}-{active}.png')
    p.close()
 assert not errors,errors
 b.close()
