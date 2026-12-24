'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const seed=require('./mars-fixture.cjs');
const url=f=>require('node:url').pathToFileURL(path.resolve(f)).href;
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME});
 try{
 const p=await browser.newPage({viewport:{width:1366,height:900}}),errors=[];
 p.setDefaultTimeout(8000);
 p.on('pageerror',e=>errors.push(String(e)));
 p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())});
 p.on('dialog',d=>d.accept());
 const target=url(process.env.GOW_HTML||'packages/Genesis-Atlas.html');
 await p.goto(target);
 const click=s=>p.click(s);
 const read=()=>p.evaluate(()=>copy(current()));
 const open=async()=>{if(!await p.locator('#atlas').evaluate(e=>e.open))await click('#atlas-title')};
 const resolve=async()=>{
  const c=await read();
  if(c.progress.event||c.civil.crisis){
   assert.equal(await p.evaluate(()=>speed),0);await click('#time-reason');
   if(c.progress.event)await click('[data-event=decline]');
   if(c.civil.crisis)await click('[data-crisis=defer]');
   await click('[data-tab=overview]');
  }
 };
 await p.selectOption('#lang','ru');await click('#atlas-new');assert.equal(await p.locator('#atlas').evaluate(e=>e.open),true);
 await click('[data-pin="0"]');assert.equal(await p.evaluate(()=>document.activeElement.id),'atlas-site-0');
 assert.ok(await p.isDisabled('[data-atlas="2"]'));
 await click('[data-atlas="0"]');await click('#step');
 const started=await read();assert.equal(started.atlas.left,2);
 await click('#save');await click('#step');await click('#load');
 assert.deepEqual(await read(),started);
 await p.reload();await click('#continue');assert.deepEqual(await read(),started);
 console.log('PASS fresh Mars and in-flight manual save, restore, reload');
 await p.setInputFiles('#import-file',{name:'synthetic-mars-r2.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(seed))});
 await p.waitForFunction(()=>current().progress.wonAt!==null);
 await open();
 for(const lang of ['en','az','ru']){
  await p.selectOption('#lang',lang);await p.setViewportSize({width:390,height:844});
  assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth));
  assert.equal(await p.locator('#atlas svg').count(),1);
  assert.ok((await p.locator('#atlas-title').textContent()).includes({ru:'Атлас',en:'Atlas',az:'atlası'}[lang]));
 }
 await p.setViewportSize({width:1366,height:900});
 const run=async i=>{
  await resolve();
  await click('[data-atlas="'+i+'"]');
  assert.equal((await read()).atlas.job,i);
  let remaining=(await read()).atlas.left;
  while(remaining--){
   await resolve();await click('#step');
   assert.equal((await read()).atlas.left,remaining);
  }
  await resolve();
 };
 for(const r of [0,1]){
  await click('[data-region="'+r+'"]');
  for(const i of [0,1,2])await run(3*r+i);
  await click('[data-supply="'+r+'"]');
  if(process.env.SHOTS)await p.locator('#atlas svg').screenshot({path:path.join(process.env.SHOTS,'region-'+r+'.png')});
 }
 assert.equal((await read()).atlas.supply,3);
 for(const i of [6,7,6,7,8])await run(i);
 const end=await read();assert.equal(end.atlas.lift,end.planet.year);
 assert.ok((await p.locator('#atlas-title').textContent()).includes('торговля'));
 const [download]=await Promise.all([p.waitForEvent('download'),click('#export')]);
 const bytes=fs.readFileSync(await download.path());assert.deepEqual(JSON.parse(bytes),end);
 await p.reload();await click('#continue');assert.deepEqual(await read(),end);
 await p.setInputFiles('#import-file',{name:'atlas.json',mimeType:'application/json',buffer:bytes});
 await p.waitForFunction(()=>book.campaigns.length===3);
 assert.deepEqual((await read()).atlas,end.atlas);
 console.log('PASS three languages, phone width, both maps and city policies, four convoys, victory elevator, JSON export/import',end.atlas);
 const old=await p.evaluate(()=>{const b=blankBook();b.campaigns=[copy(book.campaigns[0])];delete b.campaigns[0].atlas;b.active='c1';b.next=2;localStorage.setItem('gow-v095-campaign-book',JSON.stringify(b));localStorage.removeItem(storage);return JSON.stringify(b)});
 await p.reload();await click('#continue');
 assert.equal(await p.evaluate(()=>JSON.stringify(book)),old);
 assert.equal(await p.evaluate(()=>localStorage.getItem('gow-v095-campaign-book')),old);
 assert.deepEqual(errors,[]);console.log('PASS R2 book copied intact, no runtime network/errors');
 }finally{await browser.close()}
})();
