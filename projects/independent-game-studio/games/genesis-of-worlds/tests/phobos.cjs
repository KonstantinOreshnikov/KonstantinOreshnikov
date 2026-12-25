'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),seed=require('./mars-fixture.cjs');
const url=f=>require('node:url').pathToFileURL(f).href;
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME});
 try{
 const base=await b.newPage();
 await base.goto(url(process.env.BEFORE));
 const old=await base.evaluate(c=>{
  for(const i of [0,1,2,3,4,5,6,7,6,7,8]){
   c=atlasStart(c,i);
   while(c.atlas.job!==null){
    c=advanceCampaign(c);
    if(c.progress.event)c=resolveEvent(c,"decline");
    if(c.civil.crisis)c=respondCrisis(c,"defer");
   }
  }
  return c;
 },seed);
 assert.ok(old.atlas.lift);await base.close();
 for(const [width,height] of [[375,812],[1280,900]]){
 const p=await b.newPage({viewport:{width,height},hasTouch:width===375});
 p.setDefaultTimeout(6000);
 const errors=[];
 p.on('pageerror',e=>errors.push(String(e)));p.on('dialog',d=>d.accept());
 p.on('request',r=>{if(/^https?:/.test(r.url()))errors.push(r.url())});
 const click=s=>width===375?p.tap(s):p.click(s);
 const read=()=>p.evaluate(()=>copy(current()));
 const shot=async k=>{
  await p.locator('#phobos').evaluate(e=>e.scrollIntoView({block:'start'}));
  await p.waitForTimeout(220);
  await p.screenshot({path:process.env.OUT+'/'+width+'-'+k+'.png'});
 };
 const resolve=async()=>{
  const c=await read();
  if(c.progress.event||c.civil.crisis){
   await click('#time-reason');
   if(c.progress.event)await click('[data-event=decline]');
   if(c.civil.crisis)await click('[data-crisis=defer]');
   await click('[data-tab=overview]');
  }
 };
 await p.goto(url(process.env.GOW_HTML));await click('#atlas-new');
 assert.ok(await p.isHidden('#phobos'));
 assert.ok(await p.evaluate(()=>phOrder(current(),0)===current()));
 await p.setInputFiles('#import-file',{name:'survey.json',mimeType:'application/json',buffer:Buffer.from(JSON.stringify(old))});
 await p.waitForSelector('#phobos');
 assert.deepEqual((await read()).atlas,old.atlas);
 for(const lang of ['ru','az','en']){
  await p.selectOption('#lang',lang);
  assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth));
  assert.ok((await p.innerText('#phobos')).includes({ru:'Фобос',az:'Fobos',en:'Phobos'}[lang]));
  await shot(lang);
 }
 assert.ok(await p.evaluate(()=>{
  const c=copy(current());c.ore=0;
  if(phOrder(c,0)!==c)return false;
  const alt=phOrder(current(),1);
  if(alt.phobos.left!==1||phOrder(alt,0)!==alt)return false;
  const a=alt.phobos;
  return [{left:0},{job:6},{bio:1},{hull:3},{hull:5},{settled:1},{job:4},{job:3}].every(x=>!validCampaign({...alt,phobos:{...a,...x}}));
 }));
 for(const i of [0,2,2,1,1,2,2,3]){
  await resolve();
  if(i!==3)assert.ok(await p.isDisabled('[data-ph="3"]'));
  await click('[data-ph="'+i+'"]');
  const order=await read();assert.equal(order.phobos.job,i+1);
  if(i===3){
   await shot('flight');await click('#save');await click('#step');await click('#load');
   assert.deepEqual(await read(),order);
   await p.reload();await click('#continue');assert.deepEqual(await read(),order);
  }
  for(let y=0;y<order.phobos.left;y++){await resolve();await click('#step')}
  if(i===0){assert.ok(await p.isDisabled('[data-ph="1"]'));await shot('full')}
 }
 await resolve();
 const end=await read();
 assert.equal(end.phobos.settled,old.atlas.lift+16);assert.equal(end.progress.wonAt,old.progress.wonAt);
 await shot('settled');
 assert.ok(await p.evaluate(()=>{
  const n=copy(current()),f=n.food,w=n.water;phTick(n);
  return n.food===f+6&&n.water===w+6&&phOrder(n,0)===n;
 }));
 const [d]=await Promise.all([p.waitForEvent('download'),click('#export')]);
 const bytes=require('fs').readFileSync(await d.path());assert.deepEqual(JSON.parse(bytes),end);
 await p.setInputFiles('#import-file',{name:'phobos.json',mimeType:'application/json',buffer:bytes});
 await p.waitForFunction(()=>book.campaigns.length===3);
 assert.deepEqual((await read()).phobos,end.phobos);
 await p.reload();await click('#continue');assert.deepEqual((await read()).phobos,end.phobos);
 assert.deepEqual(errors,[]);console.log('PASS',width,end.phobos);await p.close();
 }
 }finally{await b.close()}
})();
