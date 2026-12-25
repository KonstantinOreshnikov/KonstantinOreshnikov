from playwright.sync_api import sync_playwright
from pathlib import Path
import os,json
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME'])
 p=b.new_page(offline=True)
 p.on('dialog',lambda d:d.accept())
 p.goto(Path('base.html').resolve().as_uri())
 p.click('#b2');p.click('#m19');p.click('#copy');p.click('#tick')
 old=p.evaluate('[s,localStorage[key],localStorage[key+"M"]]')
 p.goto(Path('DeltaCity.html').resolve().as_uri())
 assert p.evaluate('s')==old[0]
 p.click('#load')
 assert p.evaluate('[s,localStorage["delta.city.02"],localStorage["delta.city.02M"]]')==[json.loads(old[2]),*old[1:]]
 print('PASS 022 manual auto')
 print(p.evaluate(Path('audit.js').read_text(),json.load(open('city.json'))))
