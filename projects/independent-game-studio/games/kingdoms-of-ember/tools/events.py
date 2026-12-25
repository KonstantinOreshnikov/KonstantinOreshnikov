from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'])
 p=b.new_page(offline=True)
 p.goto((Path(__file__).resolve().parents[1]/'dist/KingdomsOfEmber_v1.4-rc1.html').as_uri())
 fixtures={}
 for l in ('ru','en','az'):
  p.select_option('#lang',l)
  fixtures[l]=p.evaluate("""()=>{
   const a=uName('scout'),d=uName('medic'),c=tName('castle')
   return ['⚔ '+tr('scenarios')[5],'✚ '+d+' +30 HP',
     '⚔ '+a+' → '+d+' −20 HP','☄ '+d+' → '+a+' −10 HP',
     '✦ '+tr('defeat')+' · '+a,'↩ '+tr('counter')+': −3 HP',
     '★ '+a+' · Lv.2','➜ '+a+' [12,5]',
     '✺ '+uName('catapult')+' → '+c+' −40 HP','◈ '+c+' → '+tName('ruins'),
     '⚑ '+a+' · '+c,'✚ '+tr('repair')+' · +35',
     '✚ '+a+' · −200 '+tr('gold'),
     ...['yourUnits','enemyUnits'].map(k=>'◈ '+tr('incomeSummary')+' +180 · '+tr(k))]
  }""")
 for src,rows in fixtures.items():
  p.evaluate('rows=>{G.history=rows.map(msg=>({msg,kind:""}));render()}',rows)
  for dst,target in fixtures.items():
   p.select_option('#lang',dst)
   assert p.locator('#log p').all_text_contents()==target
   print(src,dst,len(rows),'fixture rows')
 b.close()
