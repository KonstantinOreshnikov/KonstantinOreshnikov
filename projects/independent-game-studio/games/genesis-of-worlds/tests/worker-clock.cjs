'use strict';
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const url=require('node:url').pathToFileURL(require('node:path').resolve(
  process.env.GOW_HTML||'play/GenesisOfWorlds_v0.9.5.html')).href;
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME});
 try{
  for(const fallback of [false,true]){
   const page=await browser.newPage({reducedMotion:'reduce'});
   const errors=[];
   page.on('pageerror',e=>errors.push(String(e)));
   if(fallback)await page.addInitScript(()=>{window.Worker=class{constructor(){throw Error('blocked')}}});
   await page.goto(url);
   await page.click('#new');
   await page.waitForFunction(()=>hdGeo && !framePending && !dirty);
   assert.equal(await page.evaluate(()=>previewOnly),fallback);
   const pixels=await page.evaluate(()=>cv.toDataURL());
   await page.click('#left');
   await page.waitForFunction(()=>!framePending && !dirty);
   assert.notEqual(await page.evaluate(()=>cv.toDataURL()),pixels);
   await page.evaluate(()=>{
    const c=copy(current());c.progress.event='dust';commit(c);
   });
   assert.ok(await page.isDisabled('[data-speed="5"]'));
   await page.click('#time-reason');
   await page.click('[data-event=decline]');
   await page.click('[data-tab=overview]');
   await page.evaluate(()=>{
    const c=copy(current());c.civil.next=c.planet.year+1;commit(c);
   });
   await page.click('[data-speed="20"]');
   await page.waitForFunction(()=>current().civil.crisis && speed===0);
   await page.click('#event-alert');
   await page.click('[data-crisis=defer]');
   assert.ok(await page.isEnabled('[data-speed="5"]'));
   await page.click('[data-tab=overview]');
   await page.click('[data-speed="5"]');
   await page.waitForFunction(()=>current().planet.year>=3);
   await page.click('[data-speed="0"]');
   await page.waitForFunction(()=>!framePending && !dirty && !fastView && hdGeo.N===512);
   assert.equal(await page.evaluate(()=>hdTex.W),fallback?128:1024);
   assert.deepEqual(errors,[]);
   console.log('PASS',fallback?'fallback':'worker','turn, event, crisis, resume, pause, detail restore');
   await page.close();
  }
 }finally{await browser.close()}
})();
