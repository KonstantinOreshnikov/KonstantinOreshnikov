const { chromium } = require('playwright'), path=require('node:path'), assert=require('node:assert/strict');
(async()=>{
 const browser=await chromium.launch({executablePath:process.env.CHROME||'/usr/bin/chromium'});
 try{
 const page=await browser.newPage({viewport:{width:1366,height:900}});
 const errors=[];page.on('pageerror',e=>errors.push(String(e)));
 await page.goto(require('node:url').pathToFileURL(path.resolve(process.env.GOW_HTML||'play/GenesisOfWorlds_v0.9.5.html')).href);
 await page.selectOption('#mode','beginner');
 await page.click('#new');
 await page.waitForFunction(()=>hdTex?.W===1024 && !previewOnly);
 page.on('dialog',d=>d.accept());
 console.log(await page.evaluate(()=>{
   let c=current(); c.ore+=100;c.credits+=5000;
   for(const site of Object.keys(SITES).filter(k=>k!=='ares').slice(0,2)) c=found(c,site);
   commit(c);
   const times={};for(const [name,fn] of Object.entries({year:()=>advanceCampaign(c),save:persist,dom:renderGame,forecast:()=>forecast(c),texture:()=>hdTexture(c.worldId,c.planet,true)})){
    let start=performance.now();fn();times[name]=performance.now()-start;
   }
   return times;
 }));
 await page.evaluate(()=>{
  window.framesMs=[];window.slow=[];window.latencies=[];let prev=performance.now();
  new PerformanceObserver(l=>slow.push(...l.getEntries().map(e=>e.duration))).observe({type:'longtask'});
  requestAnimationFrame(function frame(now){framesMs.push(now-prev);prev=now;requestAnimationFrame(frame)});
  document.addEventListener('click',e=>{
    if(e.target.matches('[data-speed]'))latencies.push(performance.now()-e.timeStamp)
  });
  window.checks=0;window.blocks=0;
  const original=advance;
  advance=n=>{
    const expected=advanceCampaign(current());
    original(n);
    if(JSON.stringify(current())!==JSON.stringify(expected))throw Error('wrong tick');
    if(JSON.stringify(JSON.parse(localStorage.getItem(storage)))!==JSON.stringify(book))throw Error('save mismatch');
    checks++;
  };
 });
 if(process.env.TRACE)await page.evaluate(()=>{
   window.spans=[];
   function time(name,fn){
     return (...args)=>{
       const start=performance.now(),v=fn(...args),ms=performance.now()-start;
       if(ms>3)spans.push([name,Math.round(start),Math.round(ms),current()?.planet.year]);
       return v;
     };
   }
   draw=time("draw",draw);
   renderGame=time("render",renderGame);
   persist=time("save",persist);
   advanceCampaign=time("model",advanceCampaign);
   advance=time("tick+checks",advance);
   new PerformanceObserver(l=>{
    for(const e of l.getEntries())if(e.duration>65)spans.push(["task",Math.round(e.startTime),Math.round(e.duration),current()?.planet.year]);
   }).observe({type:"longtask"});
   new PerformanceObserver(l=>{
    for(const e of l.getEntries())if(e.duration>75)spans.push(["frame",Math.round(e.startTime),Math.round(e.duration),current()?.planet.year, e.scripts.map(x=>[x.sourceFunctionName,x.duration,x.forcedStyleAndLayoutDuration])]);
   }).observe({type:"long-animation-frame"});
 });
 const click=n=>page.click('[data-speed="'+n+'"]');
 for(const n of [1,5,20]){
  await page.evaluate(()=>{framesMs=[];slow=[];latencies=[]});
  await click(n);
  const until=Date.now()+(n===5?Number(process.env.STRESS_MS||90000):6000);
  while(Date.now()<until){
   await page.waitForTimeout(300);
   await page.evaluate(n=>{
    let c=current();
    if(c.progress.event||c.civil.crisis){
      if(speed||!document.querySelector('[data-speed="5"]').disabled)throw Error('missed block');
      blocks++;
      if(c.progress.event)c=resolveEvent(c,'decline');
      if(c.civil.crisis)c=respondCrisis(c,'defer');
      commit(c);
      document.querySelector('[data-speed="'+n+'"]').click();
    }
   },n);
  }
  await click(0);
  const result=await page.evaluate(()=>({year:current().planet.year,checks,blocks,frames:framesMs.length,p95:framesMs.sort((a,b)=>a-b)[Math.floor(framesMs.length*.95)],max:Math.max(...slow,0),input:Math.max(...latencies),speed,previewOnly}));
  console.log(n,result);
  if(process.env.TRACE)console.log("TRACE",JSON.stringify(await page.evaluate(()=>spans.splice(0))));
  assert.equal(result.speed,0);assert.equal(result.previewOnly,false);
  assert.equal(result.year,result.checks);assert.ok(result.year>0);
  console.log("budget",n,result.p95<=67&&result.max<=150&&result.input<=250?"PASS":"FAIL");
  await page.waitForTimeout(400);
  assert.equal(await page.evaluate(()=>current().planet.year),result.year);
  // A decision may arrive between the final polling turn and the pause click.
  // Confirm the real blocker and resolve it outside the timed sample.
  if(await page.isDisabled('#step')){
   assert.ok(await page.evaluate(()=>!!(current().progress.event||current().civil.crisis)));
   await page.click('#time-reason');
   if(await page.evaluate(()=>!!current().progress.event))await page.click('[data-event=decline]');
   if(await page.evaluate(()=>!!current().civil.crisis))await page.click('[data-crisis=defer]');
   assert.ok(await page.isEnabled('#step'));
   await page.click('[data-tab=overview]');
   console.log('PASS decision at sample boundary',result.year);
  }
 }
 await page.click('#save');
 const saved=await page.evaluate(()=>JSON.stringify(current()));
 await page.click('#step');await page.click('#load');
 assert.equal(await page.evaluate(()=>JSON.stringify(current())),saved);
 await page.reload();await page.click('#continue');
 assert.equal(await page.evaluate(()=>JSON.stringify(current())),saved);
 assert.equal(await page.evaluate(()=>speed),0);
 assert.deepEqual(errors,[]);
 console.log('PASS save/load/reload');
 }finally{await browser.close()}
})();
