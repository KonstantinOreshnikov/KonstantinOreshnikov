from pathlib import Path
import os,tempfile,json
from playwright.sync_api import sync_playwright
with sync_playwright() as w,tempfile.TemporaryDirectory() as tmp:
 def openpage():
  ctx=w.chromium.launch_persistent_context(tmp,executable_path=os.environ['CHROME'],offline=True,viewport=dict(width=375,height=812),is_mobile=True,has_touch=True)
  p=ctx.pages[0];p.on('dialog',lambda d:d.accept());p.set_default_timeout(6000)
  p.goto(Path('TidalArc.html').resolve().as_uri())
  return ctx,p
 ctx,p=openpage()
 p.select_option('#arena',index=3);p.tap('#mode');solo=p.evaluate('s')
 p.tap('#cup');p.tap('#next');p.select_option('#language','EN')
 saved=p.evaluate('s');assert saved['map']==3
 with p.expect_download() as out:p.tap('#out')
 out.value.save_as('series.json')
 assert json.load(open('series.json'))==saved
 ctx.close();ctx,p=openpage()
 assert p.evaluate('s')==saved and p.input_value('#language')=='EN'
 p.tap('#cup');assert p.evaluate('s')==solo
 p.set_input_files('#file','series.json');p.wait_for_function('!!s.cup')
 assert p.evaluate('s')==saved
 p.evaluate("localStorage.setItem(cupKey,'{')");p.reload()
 assert p.evaluate('s')==solo
 print('PASS series restart, JSON export/import, damaged series fallback, solo state preserved')
 ctx.close()
