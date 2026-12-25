from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
root=Path(__file__).resolve().parents[1]
url=lambda v:(root/f'dist/KingdomsOfEmber_v{v}.html').as_uri()
locales=['ru','en','az']
titles=['⚔ Пограничная застава','⚔ Border Watch','⚔ Sərhəd keşikçisi']
errors=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROMIUM'])
 print(b.version)
 for w,h in [(1280,900),(375,812)]:
  ctx=b.new_context(offline=True,viewport=dict(width=w,height=h),has_touch=w==375,is_mobile=w==375)
  def openpage(v):
   global p
   p=ctx.new_page()
   p.set_default_timeout(5000)
   p.on('pageerror',lambda e:errors.append(str(e)))
   p.on('request',lambda r:errors.append(r.url) if r.url.startswith('http') else None)
   p.goto(url(v))
  def hit(s):(p.tap if w==375 else p.click)(s)
  def switch(l):p.select_option('#lang',l)
  def rows():return p.locator('#log p').all_text_contents()
  def turn():
   hit('#endTurn')
   if p.is_visible('#overlay'):hit('#modalActions button:first-child')
   p.wait_for_function('!lock && G.side===0')
  def load(data):
   hit('#menu summary')
   with p.expect_file_chooser() as choice: hit('#btnImport')
   choice.value.set_files(dict(name='old.json',mimeType='application/json',buffer=json.dumps(data).encode()))
   p.wait_for_function('s=>JSON.stringify(G.history)===JSON.stringify(s)',arg=data['history'])
   assert p.evaluate('G')==data
  native={}
  saves=[]
  for v,l in zip(['1.1','1.2','1.3'],['en','az','ru']):
   ctx.close();ctx=b.new_context(offline=True,viewport=dict(width=w,height=h),has_touch=w==375,is_mobile=w==375)
   openpage(v)
   if v=='1.3':
    switch('en')
    assert rows()==[titles[0]]
    print(w,'reproduced',rows())
    p.locator('#log').screenshot(path=f'{w}-before.png')
   switch(l)
   hit('#btnNew');hit('#modalActions button:nth-child(2)')
   turn()
   native[l]=rows()
   assert native[l][-1]==titles[locales.index(l)]
   if v=='1.3':hit('#menu summary')
   with p.expect_download() as dl:hit('#btnExport')
   saves.append(json.loads(dl.value.path().read_bytes()))
   p.close()
  ctx.close();ctx=b.new_context(offline=True,viewport=dict(width=w,height=h),has_touch=w==375,is_mobile=w==375)
  openpage('1.4-rc1')
  for l,title in zip(locales,titles):
   switch(l);assert rows()==[title]
  for i,s in enumerate(saves):
   load(s)
   for l in locales:
    switch(l)
    assert rows()==native[l],(rows(),native[l])
    p.reload()
    assert p.locator('#lang').input_value()==l and rows()==native[l] and p.evaluate('G')==s
   print(w,'1.'+str(i+1),'native rows matched',len(rows()))
  switch('en');turn()
  switch('ru');turn()
  state=p.evaluate('G')
  assert state['turn']==4
  for l in locales:
   switch(l)
   expected=rows()
   assert expected[-1]==titles[locales.index(l)] and not any(' · ' in r and r.startswith(('Original','Оригинал','Orijinal')) for r in expected)
   p.close();openpage('1.4-rc1')
   assert p.evaluate('G')==state and rows()==expected and p.locator('#lang').input_value()==l
   p.locator('#log').screenshot(path=f'{w}-{l}.png')
   print(w,l,'reopened',len(expected),expected[:2])
  raw='⚔ Пограничная застава <old> & 77'
  state['history'].insert(0,dict(msg=raw,kind='econ'))
  load(state)
  for l,label in zip(locales,['Оригинал','Original','Orijinal']):
   switch(l);p.reload()
   assert rows()[0]==label+' · '+raw and p.evaluate('G')==state
  print(w,'legacy literal preserved')
  for i in range(6):
   p.evaluate('i=>newGame(i)',i)
   for l in locales:
    switch(l)
    assert rows()==['⚔ '+p.evaluate('tr("scenarios")[G.scenario]')]
  ctx.close()
 assert not errors,errors
 b.close()
