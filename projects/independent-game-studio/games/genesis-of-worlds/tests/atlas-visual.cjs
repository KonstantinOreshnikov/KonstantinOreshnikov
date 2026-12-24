'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),path=require('node:path');
const before=process.env.BASELINE==='1';
const file=before?process.env.BEFORE:process.env.GOW_HTML;
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME});
 try{
 for(const [width,height] of [[1280,900],[375,812]]){
 const p=await b.newPage({viewport:{width,height},hasTouch:width===375}),errors=[];
 p.on('pageerror',e=>errors.push(String(e)));p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())});
 p.setDefaultTimeout(7000);
 const shot=async key=>{await p.waitForTimeout(200);await p.screenshot({path:path.join(process.env.OUT,(before?'old':'new')+'-'+width+'-'+key+'.png')})};
 const click=s=>width===375?p.tap(s):p.click(s);
 await p.goto(require('node:url').pathToFileURL(file).href);
 await shot('menu');
 const launch=await p.locator('#atlas-new').boundingBox();
 console.log(width,'launch',launch,'viewport',height);
 if(!before){
  for(const lang of ['ru','az','en']){
   await p.selectOption('#lang',lang);
   for(const id of ['earth','mars']){
    await click('[data-world="'+id+'"]');
    assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth));
    const btn=await p.locator(id==='mars'?'#atlas-new':'#new').boundingBox();
    assert.ok(btn.y>=0&&btn.y+btn.height<=height);
    assert.ok(await p.evaluate(()=>document.getElementById("new").textContent.includes(t(chosen))));
   }
  }
 }
 await click('#atlas-new');
 await p.waitForFunction(()=>hdTex?.W===1024);
 await shot('atlas');
 await click('[data-region="1"]');
 await shot('hellas');
 await click('[data-atlas="3"]');
 assert.equal(await p.evaluate(()=>current().atlas.left),3);
 await shot('dispatch');
 for(let i=0;i<3;i++)await click('#step');
 assert.equal(await p.evaluate(()=>current().planet.year),3);
 assert.equal(await p.evaluate(()=>current().atlas.built),8);
 await click('[data-region="1"]');await shot('online');
 await p.evaluate(()=>window.scrollTo(0,0));await shot('planet');
 const saved=await p.evaluate(()=>JSON.stringify(current()));
 await p.reload();await click('#continue');
 assert.equal(await p.evaluate(()=>JSON.stringify(current())),saved);
 assert.deepEqual(errors,[]);console.log('PASS',width,'Dispatch, 3 manual years, Deep well, reload');
 await p.close();
 }
 }finally{await b.close()}
})();
