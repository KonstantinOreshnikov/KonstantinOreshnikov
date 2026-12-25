// One shared fabrication line, two competing schedules and a closed waste cycle.
const PH_COST=[[120,18,0,0,2],[65,7,0,0,1],[60,0,8,5,2],[240,0,30,30,4]];
function validPhobos(c){
 const p=c.phobos;
 if(p===undefined)return true;
 if(!c.atlas?.lift||!p||!integer(p.hull,0,4)||!integer(p.bio,0,4)||
    p.bio>p.hull||p.hull-p.bio>2||!integer(p.job,0,4)||!integer(p.left,0,4)||
    !integer(p.settled,0,c.planet.year))return false;
 const ready=p.bio===4;
 if(p.settled)return ready&&!p.job&&!p.left&&p.settled>=c.atlas.lift+16;
 if(!p.job)return !p.left;
 return p.left>0&&p.left<=PH_COST[p.job-1][4]&&phAllowed(p,p.job-1);
}
function phAllowed(p,i){
 if(i===3)return p.bio===4;
 if(i===2)return p.hull>p.bio;
 const size=i===0?2:1;
 return p.hull+size<=4&&p.hull-p.bio+size<=2;
}
function phReason(c,i){
 if(!c.atlas?.lift||c.world.failed)return 1;
 const p=c.phobos||{hull:0,bio:0};
 if(p.settled||p.job)return 2;
 if(c.civil.crisis||c.progress.event)return 3;
 if(!phAllowed(p,i))return i===3?4:i===2?5:6;
 if(c.planet.year+PH_COST[i][4]>1000000)return 7;
 return ATLAS_KEYS.some((k,j)=>c[k]<PH_COST[i][j])?8:0;
}
function phOrder(c,i){
 if(!integer(i,0,3)||phReason(c,i))return c;
 const n=copy(c),p=n.phobos??={hull:0,bio:0,settled:0};
 ATLAS_KEYS.forEach((k,j)=>n[k]-=PH_COST[i][j]);
 p.job=i+1;p.left=PH_COST[i][4];
 return n;
}
function phTick(c){
 const p=c.phobos;
 if(!p)return;
 if(p.settled){
  for(const k of ["food","water"])c[k]=Math.min(1e9,c[k]+6);
 }else if(p.job&&!--p.left){
  if(p.job===4)p.settled=c.planet.year;
  else if(p.job===3)p.bio++;
  else p.hull+=p.job===1?2:1;
  p.job=0;
 }
}
