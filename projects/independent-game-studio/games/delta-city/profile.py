from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
from pathlib import Path
import os
with sync_playwright() as w,TemporaryDirectory() as folder:
 for n,lang in enumerate(['EN','AZ','RU','EN']):
  ctx=w.chromium.launch_persistent_context(folder,executable_path=os.environ['CHROME'],offline=True)
  p=ctx.pages[0];p.goto(Path('DeltaCity.html').resolve().as_uri())
  if n:
   assert p.input_value('#lang')==previous and p.evaluate('s')==saved
   print('PASS cold restart',previous,saved['tax'],saved['f'])
  else:
   p.select_option('#fund','2');p.select_option('#tax','16');p.click('#tick');saved=p.evaluate('s')
  p.select_option('#lang',lang);previous=lang
  ctx.close()
