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
   def start(file='TidalArc.html'):
    p=ctx.new_page()
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('dialog',lambda d:d.accept())
    p.set_default_timeout(7000)
    p.goto(Path(file).resolve().as_uri())
    return p
   def snap():return p.evaluate('[s,localStorage[key]]')
   def check(lang):
    assert p.input_value('#language')==lang and p.evaluate('document.documentElement.lang')==lang.lower()
    assert p.inner_text('#fire')==labels[lang]
    assert snap()==saved
   ctx=launch();p=start('previous.html')
   labels={'RU':p.inner_text('#fire'),'EN':'Fire','AZ':'Atəş'}
   p.select_option('#language','EN');p.reload();assert p.input_value('#language')=='RU'
   print(width,'0.2.1 EN reset to RU reproduced')
   p.select_option('#rival',index=2)
   p.click('#angleUp');p.click('#powerUp')
   saved=snap();p.close();p=start();check('RU')
   for lang in ['EN','AZ','RU']:
    p.select_option('#language',lang);check(lang)
    p.reload();check(lang)
    p.close();p=start();check(lang)
    ctx.close();ctx=launch();p=start();check(lang)
    print(width,lang,'PASS reload, reopen, cold restart, active match')
    p.screenshot(path='restart'+lang+str(width)+'.png')
   for val in ['xx','en','{}','']:
    p.evaluate('v=>localStorage.setItem("tidalArc.language",v)',val);p.reload();check('RU')
   p.select_option('#language','AZ');p.reload();check('AZ')
   p.click('#angleUp')
   if width==375:p.tap('#fire')
   else:p.keyboard.press('Space')
   flight=p.evaluate('s.flight');assert flight
   p.reload();assert p.evaluate('s.flight')==flight
   p.wait_for_function('!busy&&s.turn===2')
   assert p.input_value('#language')=='AZ'
   saved=snap();p.reload();check('AZ')
   print(width,'PASS fallback, mid-flight reload',flight,'turn',saved[0]['turn'])
   ctx.close()
  assert not errors,errors
