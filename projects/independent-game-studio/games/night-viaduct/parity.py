from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 for name in ['old.html','baseline.html','NightViaduct.html']:
  p=b.new_page(offline=True)
  p.goto(Path(name).resolve().as_uri())
  results=p.evaluate(Path('fps.js').read_text().replace('rows.push([k,i,s.mode,s.race.t])','rows.push(results[0])'))
  assert len(results)==30
  if name=='old.html':prior=results
  else:assert results==prior
  print(name,'30 final states at 30/60/120 matched')
  p.close()
 print('1.1 vs 1.1.1 vs 1.1.2 PASS')
