from playwright.sync_api import sync_playwright
from pathlib import Path
import json,sys,os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME','/usr/bin/chromium'))
 p=b.new_page(offline=True)
 for name in sys.argv[1:]:
  p.goto(Path(name).resolve().as_uri())
  results=p.evaluate(Path('holdout.js').read_text())
  for k in range(4):
   rows=[r for r in results if r[0]==k]
   print(name,k,[(i,sum(r[4]==i for r in rows)) for i in ['first','second','draw']],flush=True)
  Path(name+'.holdout.json').write_text(json.dumps(results,ensure_ascii=False))
