from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 print(b.version)
 for width,height in [(1280,900),(375,812)]:
  ctx=b.new_context(offline=True,viewport=dict(width=width,height=height),has_touch=width==375,is_mobile=width==375)
  dialogs=[];errors=[];approve=False
  def openfile(file):
   p=ctx.new_page()
   p.on('pageerror',lambda e:errors.append(str(e)))
   def answer(d):
    dialogs.append(d.message)
    if approve:d.accept()
    else:d.dismiss()
   p.on('dialog',answer)
   p.goto(Path(file).resolve().as_uri())
   return p
  def go(*ids):
   for i in ids:(p.tap if width==375 else p.click)('#'+i)
  p=openfile('baseline.html')
  go('b2','m0')
  assert not dialogs and p.evaluate('s.c===286 && s.m[0]===2 && !model(s).active[0]')
  print(width,'0.2.1',p.inner_text('#msg'),p.evaluate('s.c'))
  p.select_option('#lang','EN');p.reload();assert p.input_value('#lang')=='RU'
  print('0.2.1 EN -> RU reproduced')
  p.select_option('#tax','16');p.select_option('#fund','2');go('copy','tick')
  def snap():return p.evaluate('[s,localStorage[key],localStorage[key+"M"],localStorage[key+"B"]]')
  old=snap();p.close()
  if os.getenv('BASEONLY'):continue
  p=openfile('DeltaCity.html');assert snap()==old
  for lang,part in [('EN','road'),('AZ','yol'),('RU','дорог')]:
   p.select_option('#lang',lang)
   p.reload()
   assert p.input_value('#lang')==lang and snap()==old
   p.close();p=openfile('DeltaCity.html')
   assert p.input_value('#lang')==lang and snap()==old and p.evaluate('document.documentElement.lang')==lang.lower()
   go('b2','m1')
   assert len(dialogs)==1 and part in dialogs[0].lower() and '24' in dialogs[0] and snap()==old
   print(width,lang,'PASS reload, reopen, cancel',dialogs.pop())
   go('plan','b2','m1','apply')
   assert len(dialogs)==1 and snap()==old
   dialogs.clear();go('plan')
  approve=True
  cash=p.evaluate('s.c')
  go('b2','m1')
  assert len(dialogs)==1 and p.evaluate('s.c')==cash-24 and p.evaluate('s.m[1]===2&&!model(s).active[1]')
  dialogs.clear();go('b2','m19')
  assert not dialogs and p.evaluate('s.c')==cash-48
  go('plan','b1','m2','apply')
  assert len(dialogs)==1 and p.evaluate('s.c')==cash-53
  assert snap()[2]==old[2]
  p.reload();assert p.evaluate('s.c')==cash-53
  p.screenshot(path='confirmed'+str(width)+'.png')
  assert not errors,errors
  print(width,'PASS confirmed isolated home, connected home without prompt, isolated road via preview, save')
  ctx.close()
