// Build a synthetic post-victory state via the existing strategy. No owner data.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const read=p=>fs.readFileSync(path.resolve(__dirname,p),'utf8');
const test=read('fresh-victory-v0.9.test.cjs');
const play=JSON.parse(test.slice(test.indexOf('"function play('),test.indexOf(';"+"\\nfor(const x')+2))
 .split('const fullResults=')[0].replace('return {id,mode,won:', 'return c;return {id,mode,won:');
const state=vm.runInNewContext([read('../src/engine.js'),read('../src/campaign-v0.9.5.js'),play,
 "let c=play('mars','beginner');",
 "if(!c.progress?.wonAt)throw Error(JSON.stringify(c));",
 "Object.assign(c,{credits:8000,ore:800,food:800,water:800});",
 "for(const site of ['elysium','noachis'])if(!c.cities.some(x=>x.site===site))c=found(c,site);",
 "if(!validCampaign(c))throw Error('fixture');c"].join('\n'),{});
module.exports=JSON.parse(JSON.stringify(state));
if(require.main===module)console.log(JSON.stringify(state));
