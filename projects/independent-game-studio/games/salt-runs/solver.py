import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.getenv('CHROME'))
 p=b.new_page(offline=True)
 p.goto(Path('SaltRuns.html').resolve().as_uri())
 for i in range(6,12):print(i,p.evaluate(Path('solve.js').read_text(),i),flush=True)
