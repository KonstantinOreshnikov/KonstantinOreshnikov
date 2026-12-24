()=>{
 const check=(x,m)=>{if(!x)throw Error(m)}
 let rows=[]
 for(let strategy of [0,1,2]){
 let a=structuredClone(s),g=a.guild
 for(let i=0;i<5000;i++){
 if(a.bread<18&&a.coin>=30)trade(a,'bread',10,true)
 if(!g.eta&&!order(a,'ship'+(strategy===0?0:1)))order(a,'ship0')
 if(strategy===2&&i%20===0)order(a,'job1')
 check(next(a)&&valid(a)&&a.phase==='free'&&a.pop===12&&a.mood>=65,'balance '+strategy+' '+i)
 }
 rows.push([strategy,a.day,a.coin,a.pop,a.bread,g.sent])
 }
 let a=structuredClone(s),g=a.guild
 check(!remove(a,13)&&!order(a,'tech1')&&!order(a,'site0'),'repeat or pier')
 g.age=4;g.sent=[0,0];g.award=false
 check(order(a,'ship0')&&!order(a,'ship1'),'one ship')
 next(a);check(a.event===2&&choice(a,false),'ice')
 let eta=g.eta
 for(let i=0;i<3;i++)next(a)
 check(g.eta===eta&&g.storm===0,'ice delay')
 for(let i=0;i<3;i++)next(a)
 check(a.event===3&&g.sent[0]===1&&choice(a,true),'fair')
 a.cloth=3;a.tile[2]=-6;let canvas=g.canvas;g.jobs[3]=false
 next(a);check(g.canvas===canvas,'reserve')
 order(a,'reserve');a.cloth=3;next(a);check(g.canvas===canvas+2,'release')
 a=structuredClone(s);a.bread=0;toggle(a,10)
 for(let i=0;i<5;i++){next(a);check(valid(a)&&free(a)>=0,'worker loss')}
 check(busy(a)<4,'release staff')
 for(let change of [g=>g.jobs=[],g=>g.ore=-1,g=>g.eta=3,g=>g.tech=[true],g=>g.sites=[false,true]]){
 a=structuredClone(s);change(a.guild);check(!valid(a),'corruption')
 }
 return ['PASS reserve, ice, fair, workforce, 5 malformed states and long economies',rows]
}
