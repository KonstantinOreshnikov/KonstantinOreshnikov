from playwright.sync_api import sync_playwright
from pathlib import Path
from PIL import Image,ImageChops
from io import BytesIO
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 print(b.version)
 for width,height in [(375,812),(1280,900)]:
  ctx=b.new_context(offline=True,has_touch=width==375,is_mobile=width==375,viewport=dict(width=width,height=height))
  errors=[]
  def start(file):
   p=ctx.new_page()
   p.on('dialog',lambda d:d.accept())
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.goto(Path(file).resolve().as_uri())
   return p
  def go(*ids):
   for i in ids:(p.tap if width==375 else p.click)('#'+i)
  def snap():return p.evaluate('[s,Object.entries(localStorage).filter(([k])=>k.startsWith(key)).sort()]')
  def check(label,old=False):
   go('t3')
   cell=p.locator('#t20')
   def shot():
    p.mouse.move(1,1)
    return Image.open(BytesIO(cell.screenshot())).convert('RGB')
   prev=shot();go('voyage','find')
   assert p.evaluate('pick===20')
   cur=shot()
   p.locator('#map').screenshot(path=label+str(width)+'.png')
   diff=ImageChops.difference(cur,prev)
   x,y=cur.size
   changed=diff.crop((0,round(y*.72),x,y)).getbbox()
   print(width,label,'label difference',changed)
   assert bool(changed)==old and diff.getbbox()
  p=start('baseline.html')
  check('before',True)
  p.select_option('#lang','EN');p.reload();assert p.input_value('#lang')=='RU'
  print('0.2.1 EN reset reproduced')
  go('t20','unlock','b8','manual','day')
  saved=snap();p.close()
  if os.getenv('BASEONLY'):continue
  p=start('GrainSail.html');assert snap()==saved
  for lang in ['EN','AZ','RU']:
   p.select_option('#lang',lang)
   p.reload();assert p.input_value('#lang')==lang and snap()==saved
   p.close();p=start('GrainSail.html')
   assert p.input_value('#lang')==lang and p.evaluate('document.documentElement.lang')==lang.lower() and snap()==saved
   check('built'+lang)
   go('voyage')
   assert p.is_disabled('#sail') and p.locator('#manifest div').count()==6 and p.locator('#manifest .low').count()>0
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.select_option('#lang','AZ');go('restore');assert p.evaluate('s.day===0&&s.tile[20]===8')
  go('restart');assert p.input_value('#lang')=='AZ'
  check('marker')
  assert not errors,errors
  print(width,'PASS migration, manual, reload, reopen, languages, resources, selection')
  ctx.close()
