from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json,sys
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 print(b.version)
 p=b.new_page(offline=True);name=sys.argv[1]
 p.goto(Path(name).resolve().as_uri())
 with open(name+'.jsonl','w') as f:
  for m in range(4):
   for seed in range(100,124):
    for row in p.evaluate(Path('study.js').read_text(),[m,seed]):print(json.dumps(row,separators=(',',':')),file=f)
    f.flush()
   print(m,'PASS')
