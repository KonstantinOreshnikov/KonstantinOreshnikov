from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
from pathlib import Path
import os
with sync_playwright() as w:
 for width,height in [(375,812),(1280,900)]:
  errors=[]
  with TemporaryDirectory() as folder:
   def launch():
    return w.chromium.launch_persistent_context(folder,executable_path=os.environ['CHROME'],offline=True,viewport=dict(width=width,height=height),is_mobile=width==375,has_touch=width==375)
   def start(file='NightViaduct.html'):
    p=ctx.new_page();p.set_default_timeout(6000)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(Path(file).resolve().as_uri())
    return p
   def snap():return p.evaluate('[s,localStorage[key],localStorage[key+".bak"]]')
   def check(lang):
    assert p.input_value('#language')==lang and p.evaluate('document.documentElement.lang')==lang.lower()
    assert p.inner_text('#start')==dict(EN='Resume',AZ='Davam et',RU='Продолжить')[lang],p.inner_text('#start')
    assert snap()==saved and p.evaluate('paused')
   ctx=launch();p=start('baseline.html')
   p.select_option('#language','EN');p.reload();assert p.input_value('#language')=='RU'
   print(width,'1.1.1 EN reset to RU reproduced')
   def action():
    if width==375:p.tap('#start')
    else:p.click('#start')
   action();p.wait_for_function('s.race.t>20');action();p.wait_for_function('paused')
   saved=snap();p.close();p=start();check('RU')
   for lang in ['EN','AZ','RU']:
    p.select_option('#language',lang);check(lang)
    p.reload();check(lang)
    p.close();p=start();check(lang)
    ctx.close();ctx=launch();p=start();check(lang)
    print(width,lang,'PASS reload, reopen, cold restart, saved race and backup')
    p.screenshot(path='restart'+lang+str(width)+'.png')
   for val in ['xx','en','{}','']:
    p.evaluate('v=>localStorage.setItem("viaduct.language",v)',val);p.reload();check('RU')
   p.select_option('#language','AZ');p.reload();check('AZ')
   action();p.wait_for_function('!paused && s.race.t>'+str(saved[0]['race']['t']+3))
   print('PASS invalid preference fallback, switch after corruption, resume')
   ctx.close()
  assert not errors,errors
