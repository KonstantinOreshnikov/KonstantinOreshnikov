from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 p=b.new_page(offline=True)
 p.goto(Path('GrainSail.html').resolve().as_uri())
 print(p.evaluate(Path('freight-test.js').read_text(),json.load(open('source.json'))))
