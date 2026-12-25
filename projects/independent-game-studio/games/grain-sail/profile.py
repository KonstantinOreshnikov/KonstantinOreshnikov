from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
from pathlib import Path
import os
with sync_playwright() as w,TemporaryDirectory() as folder:
 for n,lang in enumerate(['EN','AZ','RU',None]):
  ctx=w.chromium.launch_persistent_context(folder,executable_path=os.environ['CHROME'],offline=True)
  p=ctx.pages[0];p.goto(Path('GrainSail.html').resolve().as_uri())
  def snap():return p.evaluate('[s,localStorage[key],localStorage[key+".manual"]]')
  if n:
   assert p.input_value('#lang')==previous and snap()==saved
   print('PASS cold restart',previous)
  else:
   p.click('#t1');p.click('#b5');p.click('#manual');p.click('#day');saved=snap()
  if lang:p.select_option('#lang',lang);previous=lang
  ctx.close()
