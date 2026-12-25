from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 for width,height in [(375,812),(1280,900)]:
  p=b.new_page(offline=True,has_touch=width==375,is_mobile=width==375,viewport=dict(width=width,height=height))
  p.goto(Path('GrainSail.html').resolve().as_uri())
  p.click('#t19');p.keyboard.press('Tab');assert p.evaluate("document.activeElement.id==='t20'")
  p.screenshot(path='focus'+str(width)+'.png')
  p.keyboard.press('Enter');assert p.evaluate('pick===20')
  for lang in ['RU','AZ','EN']:
   p.select_option('#lang',lang)
   (p.tap if width==375 else p.click)('#voyage')
   amounts=[t.split()[-1] for t in p.locator('#manifest div').all_inner_texts()]
   print(width,lang,amounts)
   assert amounts==['0/1','2/2','16/4','2/5','12/10','35/5']
   assert p.is_disabled('#sail') and p.locator('#manifest .low').count()==2
