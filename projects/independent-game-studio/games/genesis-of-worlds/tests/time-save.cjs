'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path'),fs=require('node:fs');
const url=f=>require('node:url').pathToFileURL(path.resolve(f)).href;
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME});
 try{
 const page=await browser.newPage({viewport:{width:390,height:844},reducedMotion:'reduce'});
 const errors=[];
 page.on('pageerror',e=>errors.push(String(e)));
 await page.goto(url('play/GenesisOfWorlds_v0.9.html'));
 await page.click('#new');await page.click('#step');await page.click('#save');
 const old=await page.evaluate(()=>JSON.stringify(book));
 const [download]=await Promise.all([page.waitForEvent('download'),page.click('#export')]);
 const bytes=fs.readFileSync(await download.path());
 const expected=JSON.parse(bytes);
 assert.equal(expected.planet.year,1);
 await page.goto(url(process.env.GOW_HTML||'play/GenesisOfWorlds_v0.9.5.html'));
 await page.evaluate(old=>{
   localStorage.removeItem('gow-v095-campaign-book');
   localStorage.setItem('gow-v09-campaign-book',old);
 },old);
 await page.reload();
 assert.equal(await page.evaluate(()=>JSON.stringify(book)),old);
 await page.click('#continue');
 await page.selectOption('#lang','ru');
 await page.click('[data-speed="5"]');
 await page.waitForFunction(()=>current().planet.year>=3);
 await page.click('[data-speed="0"]');
 const paused=await page.evaluate(()=>current().planet.year);
 await page.click("[data-tab=cities]");
 assert.equal(await page.evaluate(()=>hiddenPanelsStale),false);
 await page.click("[data-tab=overview]");
 assert.equal(await page.locator('#clock-status').textContent(),await page.evaluate(()=>t('pause')));
 assert.equal(await page.evaluate(()=>localStorage.getItem('gow-v09-campaign-book')),old);
 await page.click('#step');
 assert.equal(await page.evaluate(()=>current().planet.year),paused+1);
 await page.setInputFiles('#import-file',{name:'old.json',mimeType:'application/json',buffer:bytes});
 await page.waitForFunction(()=>book.campaigns.length===2);
 const imported=await page.evaluate(()=>copy(current()));
 expected.campaignId=imported.campaignId;
 assert.deepEqual(imported,expected);
 await page.reload();await page.click('#continue');
 assert.deepEqual(await page.evaluate(()=>copy(current())),expected);
 assert.equal(await page.evaluate(()=>document.body.scrollWidth<=innerWidth),true);
 assert.deepEqual(errors,[]);
 console.log('PASS mobile 390x844, v0.9 storage copy, original retained, JSON import, reload, RU pause/step');
 }finally{await browser.close()}
})();
