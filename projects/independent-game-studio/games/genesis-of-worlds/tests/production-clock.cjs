'use strict';
const {chromium}=require('playwright'),assert=require('node:assert/strict'),seed=require('./mars-fixture.cjs');
const url=require('node:url').pathToFileURL(require('node:path').resolve(process.env.GOW_HTML)).href;
(async()=>{
 const b=await chromium.launch({executablePath:process.env.CHROME});
 try{
 const p=await b.newPage({viewport:{width:1366,height:900}});
 const errors=[];p.on('pageerror',e=>errors.push(String(e)));
 await p.goto(url);await p.selectOption('#mode','beginner');await p.click('#new');
 await p.evaluate(()=>{
  window.samples=[];window.tasks=[];window.inputs=[];let last=performance.now();
  requestAnimationFrame(function sample(t){samples.push(t-last);last=t;requestAnimationFrame(sample)});
  new PerformanceObserver(l=>tasks.push(...l.getEntries().map(e=>e.duration))).observe({type:'longtask'});
  document.addEventListener('click',e=>{if(e.target.matches('[data-speed]')&&e.isTrusted)inputs.push(performance.now()-e.timeStamp)});
 });
 // Optional second fixture exercises both operating towns, the open maps and elevator.
 let fixture=process.env.ATLAS_ACTIVE?await p.evaluate(c=>{
  for(const i of [0,1,2,3,4,5,6,7,6,7,8]){
   c=atlasStart(c,i);
   while(c.atlas.job!==null){
    c=advanceCampaign(c);
    if(c.progress.event)c=resolveEvent(c,"decline");
    if(c.civil.crisis)c=respondCrisis(c,"defer");
   }
  }
  c=atlasSwitch(atlasSwitch(c,0),1);
  document.getElementById("atlas").open=true;
  return c;
 },seed):seed;
 if(process.env.PHOBOS){
  fixture=await p.evaluate(c=>{
   for(const i of [0,2,2,0,2,2,3]){
    c=phOrder(c,i);
    if(!c.phobos?.job)throw Error("fixture blocked "+i);
    if(i===3)break;
    while(c.phobos.job){
     c=advanceCampaign(c);
     if(c.progress.event)c=resolveEvent(c,"decline");
     if(c.civil.crisis)c=respondCrisis(c,"defer");
    }
   }
   return c;
  },fixture);
 }
 console.log(JSON.stringify({synthetic:true,phobos:fixture.phobos,year:fixture.planet.year,cities:fixture.cities.length,won:fixture.progress.wonAt,atlas:fixture.atlas||null}));
 for(const n of [1,5,20]){
  await p.evaluate(c=>commit(c),fixture);await p.waitForFunction(()=>hdTex?.W===1024&&!previewOnly);
  await p.waitForTimeout(700);await p.evaluate(()=>{samples=[];tasks=[];inputs=[]});
  const click=k=>p.click('[data-speed="'+k+'"]',{timeout:5000});
  await click(n);
  const start=Date.now(),end=start+(n===5?90000:6000);
  let decisions=0,paused=0,movingDuringDecision=0;
  while(Date.now()<end){
   await p.waitForTimeout(300);
   const decision=await p.evaluate(()=>!!(current().progress.event||current().civil.crisis));
   if(decision){
    const t=Date.now();decisions++;
    if(await p.evaluate(()=>speed)!==0)movingDuringDecision++;
    await p.evaluate(n=>{
     document.getElementById('time-reason').click();
     document.querySelector('[data-event=decline]')?.click();
     document.querySelector('[data-crisis=defer]')?.click();
     document.querySelector('[data-tab=overview]').click();
     document.querySelector('[data-speed="'+n+'"]').click();
    },n);
    paused+=Date.now()-t;
   }
  }
  await click(0);
  const r=await p.evaluate(()=>({year:current().planet.year,frames:samples.length,p95:samples.sort((a,b)=>a-b)[Math.floor(samples.length*.95)],longTasks:tasks.slice(),peak:Math.max(0,...tasks),input:Math.max(...inputs),count:inputs.length,decision:!!(current().progress.event||current().civil.crisis)}));
  const pass=r.p95<=67&&r.peak<=150&&r.input<=250;
  console.log(JSON.stringify({n,elapsed:Date.now()-start,years:r.year-fixture.planet.year,decisions,movingDuringDecision,handlingMs:paused,...r,pass}));
  // Correctness checks after measurement. No wrappers or extra serialization while playing.
  assert.equal(movingDuringDecision,0);
  if(process.env.PHOBOS)assert.ok(await p.evaluate(()=>current().phobos.settled));
  assert.ok(r.count>=2&&r.year>fixture.planet.year);
  assert.ok(await p.evaluate(()=>validBook(book)&&JSON.stringify(book)===localStorage.getItem(storage)&&speed===0));
  await p.waitForTimeout(400);assert.equal(await p.evaluate(()=>current().planet.year),r.year);
 }
 assert.deepEqual(errors,[]);
 }finally{await b.close()}
})();
