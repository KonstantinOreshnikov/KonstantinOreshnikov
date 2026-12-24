// Optional Mars scenario. The six bits are independent of the three base colonies.
// Per basin, establish a resource station and a supply line before founding a city.
const ATLAS_SITES=[
  // credits, ore, food, water, years, annual export, amount
  [90,8,0,5,3,"ore",2], [80,6,8,0,2,"water",2], [300,40,25,25,5,"credits",8],
  [85,7,5,0,3,"water",3], [110,10,0,8,4,"food",3], [350,35,35,20,6,"credits",10]
];
const ATLAS_KEYS=["credits","ore","food","water"];
const ATLAS_ROUTES=[
  [160,25,0,45,4], [160,10,50,0,4], [600,90,90,90,8]
];
const ATLAS_MASK=[0,0,3,0,0,24,36,36,63];
function atlasState(){return {built:0,supply:0,job:null,left:0,loads:[0,0],founded:[0,0],lift:0}}
function atlasQuote(i){return i<6?ATLAS_SITES[i]:ATLAS_ROUTES[i-6]}
function atlasUnlocked(c,a,i){
  if((a.built&ATLAS_MASK[i])!==ATLAS_MASK[i])return false;
  if(i<6)return !(a.built&(1<<i));
  if(i<8)return a.loads[i-6]<2;
  return !a.lift && c.progress.wonAt!==null && a.loads.every(n=>n===2);
}
function validAtlas(c){
  const a=c.atlas;
  if(a===undefined)return true;
  if(c.worldId!=="mars"||!a||!integer(a.built,0,63)||!integer(a.supply,0,3)||((a.supply&1)&&!(a.built&4))||((a.supply&2)&&!(a.built&32))||!Array.isArray(a.loads)||a.loads.length!==2||
     !a.loads.every(x=>integer(x,0,2))||!Array.isArray(a.founded)||a.founded.length!==2||
     !a.founded.every(x=>integer(x,0,c.planet.year))||!integer(a.lift,0,c.planet.year))return false;
  for(const i of [2,5]){
    if(a.built&(1<<i)){
      if((a.built&ATLAS_MASK[i])!==ATLAS_MASK[i]||!a.founded[i===2?0:1])return false;
    }else if(a.founded[i===2?0:1])return false;
  }
  if(a.loads.some(Boolean)&&(a.built&36)!==36)return false;
  if(a.lift&&(c.progress.wonAt===null||a.lift<c.progress.wonAt||!a.loads.every(x=>x===2)))return false;
  return a.job===null?a.left===0:integer(a.job,0,8)&&atlasUnlocked(c,a,a.job)&&integer(a.left,1,atlasQuote(a.job)[4]);
}
function atlasBlocker(c,i){
  const a=c.atlas||atlasState();
  if(c.worldId!=="mars"||!integer(i,0,8)||c.world.failed)return "locked";
  if(c.progress.event||c.civil.crisis)return "decision";
  if(a.job!==null)return "busy";
  if(!atlasUnlocked(c,a,i))return "locked";
  const q=atlasQuote(i);
  if(c.planet.year+q[4]>1000000)return "limit";
  return ATLAS_KEYS.some((k,j)=>c[k]<q[j])?"cost":"";
}
function atlasStart(c,i){
  if(atlasBlocker(c,i))throw Error("badBuild");
  const n=copy(c),q=atlasQuote(i);
  n.atlas??=atlasState();
  ATLAS_KEYS.forEach((k,j)=>n[k]-=q[j]);
  n.atlas.job=i;n.atlas.left=q[4];
  return n;
}
function atlasSwitch(c,r){
  if(!integer(r,0,1)||!c.atlas||!(c.atlas.built&(r?32:4))||c.progress.event||c.civil.crisis)throw Error("badBuild");
  const n=copy(c);
  n.atlas.supply^=1<<r;
  return n;
}
function atlasTick(c){
  const a=c.atlas;
  if(!a)return;
  const add=(k,n)=>c[k]=Math.min(1000000000,c[k]+n);
  for(let i=0;i<6;i++)if(a.built&(1<<i)){
    if(i===2 && (a.supply&1))add("food",4);
    else if(i===5 && (a.supply&2))add("ore",3);
    else {const row=ATLAS_SITES[i];add(row[5],row[6])}
  }
  if(a.lift)add("credits",40);
  if(a.job===null||--a.left)return;
  const i=a.job;
  if(i<6){
    a.built|=1<<i;
    if(i===2||i===5)a.founded[i===2?0:1]=c.planet.year;
  }else if(i<8){
    a.loads[i-6]++;
    add(i===6?"food":"water",60);
  }else a.lift=c.planet.year;
  a.job=null;
}
