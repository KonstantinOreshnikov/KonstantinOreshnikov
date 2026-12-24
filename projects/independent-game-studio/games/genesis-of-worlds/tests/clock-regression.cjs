'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(process.env.GOW_HTML||__dirname+'/../play/GenesisOfWorlds_v0.9.5.html','utf8');
const clock=html.slice(html.indexOf('let clockTimer'),html.indexOf('function setScreen'));
let now=0,timer=0,changes,years=0;
const pending=new Map();
const context={
 document:{hidden:false,addEventListener(name,fn){assert.equal(name,'visibilitychange');changes=fn},querySelectorAll(){return []}},
 performance:{now:()=>now},setTimeout(fn,d){pending.set(++timer,{fn,due:now+d});return timer},
 clearTimeout(id){pending.delete(id)},detailTimer:0,fastView:false,speed:0,screen:'game',lang:'en',t:k=>k,$:()=>({}),advance(n){years+=n}
};
vm.runInNewContext(clock,context);
function run(ms){
 const end=now+ms;
 while(pending.size){
  assert.ok(pending.size<=2);
  const [id,{fn,due}]=[...pending].sort((a,b)=>a[1].due-b[1].due)[0];
  if(due>end)break;
  pending.delete(id);now=Math.max(now,due);fn();
 }
 now=end;
}
for(const speed of [1,5,20]){
 years=0;context.setSpeed(speed);run(3600000);assert.equal(years,3600*speed);
 context.setSpeed(0);run(60000);assert.equal(pending.size,0);
}
years=0;
for(let i=0;i<100;i++){context.setSpeed(5);run(199);context.setSpeed(1);run(999)}
assert.equal(years,0);run(1);assert.equal(years,1);
context.document.hidden=true;changes();run(3600000);assert.equal(years,1);
context.document.hidden=false;changes();run(999);assert.equal(years,1);
now+=15000;run(0);assert.equal(years,2);run(999);assert.equal(years,2);
console.log('PASS simulated 3 hours, 200 switches, hidden tab, stalled main thread');
const src=['engine.js','campaign-v0.9.5.js'].map(f=>fs.readFileSync(__dirname+'/../src/'+f,'utf8')).join('\n');
vm.runInNewContext(src+`
let c=makeCampaign('c1','beginner','mars');c.ore=500;c.credits=50000;
c=found(found(c,'elysium'),'noachis');
for(let i=1;i<=5000;i++){
 if(c.progress.event)c=resolveEvent(c,'decline');
 if(c.civil.crisis)c=respondCrisis(c,'defer');
 c=advanceCampaign(c);
 if(i%50===0)c=JSON.parse(JSON.stringify(c));
 assert.equal(c.planet.year,i);assert.ok(validCampaign(c));
}
console.log('PASS 5000 Mars years, three colonies, 100 JSON round trips');
`,{assert,console});
