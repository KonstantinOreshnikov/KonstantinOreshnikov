'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const seed=require('./mars-fixture.cjs');
function engine(file){
 const code=fs.readFileSync(__dirname+'/../play/'+file+'.html','utf8').split('<script>')[1].split('/* GOW_MOLA_DATA */')[0];
 const context={};vm.runInNewContext(code,context);return context;
}
const m=engine('GenesisOfWorlds_Atlas'),r=engine('GenesisOfWorlds_v0.9.5');
function tick(c,engine){
 if(c.progress.event)c=engine.resolveEvent(c,'decline');
 if(c.civil.crisis)c=engine.respondCrisis(c,'defer');
 return engine.advanceCampaign(c);
}
let c=seed,base=seed;
for(let i=0;i<500;i++){
 c=tick(c,m);base=tick(base,r);
 assert.equal(JSON.stringify(c),JSON.stringify(base));
}
console.log('PASS R2 equivalence, 500 developed years');
c=seed;
const dispatch=i=>{
 const q=m.atlasQuote(i),start=c.planet.year,paid=c.credits;
 c=m.atlasStart(c,i);
 assert.equal(c.credits,paid-q[0]);
 assert.throws(()=>m.atlasStart(c,i));
 for(let j=1;j<=q[4];j++){
  c=JSON.parse(JSON.stringify(tick(c,m)));
  assert.ok(m.validCampaign(c));assert.equal(c.atlas.left,q[4]-j);
 }
 assert.equal(c.planet.year,start+q[4]);assert.equal(c.atlas.job,null);
 if(c.progress.event)c=m.resolveEvent(c,'decline');
 if(c.civil.crisis)c=m.respondCrisis(c,'defer');
};
assert.throws(()=>m.atlasStart(c,2));
assert.throws(()=>m.atlasStart({...c,ore:0},0));
assert.throws(()=>m.atlasStart({...c,worldId:'earth'},1));
for(const i of [0,1,2,3,4,5])dispatch(i);
assert.equal(c.atlas.built,63);
for(const i of [0,1])c=m.atlasSwitch(c,i);
assert.equal(c.atlas.supply,3);
for(const i of [6,7,6,7])dispatch(i);
assert.throws(()=>m.atlasStart(c,7));
assert.throws(()=>m.atlasStart({...c,progress:{...c.progress,wonAt:null}},8));
dispatch(8);assert.equal(c.atlas.lift,c.planet.year);
assert.throws(()=>m.atlasStart(c,8));
for(const fields of [{job:6,left:3},{built:4},{loads:[3,0]},{supply:5},{lift:c.planet.year+1},{job:null,left:2}]){
 assert.equal(m.validCampaign({...c,atlas:{...c.atlas,...fields}}),false);
}
const year=c.planet.year;
for(let i=0;i<5000;i++){
 c=tick(c,m);assert.ok(m.validCampaign(c));assert.equal(c.planet.year,year+i+1);
 if(i%50===0)c=JSON.parse(JSON.stringify(c));
}
console.log('PASS both cities, 4 convoys, orbital elevator, 6 invalid saves, 5000 years and 100 JSON round trips');
