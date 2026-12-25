(start)=>{
 const ok=(v,msg)=>{if(!v)throw Error(JSON.stringify(msg))},clone=x=>JSON.parse(JSON.stringify(x))
 ok(separate(start)&&valid(start),'split')
 let delays=0,total=0,runs=0,badges=0
 for(let i=0;i<128;i++)for(let l=0;l<3;l++)for(let p of [true,false]){
 let a=clone(start),g=a.guild,d=g.depots,n=i%3+1
 g.jobs.fill(false);g.tech[1]=!!(i%2);d.seed=Math.imul(i+1,2654435761)>>>0;a.cloth=20
 let sum=()=>{let f=d.cargo,r=f?freightLots[f.lane].map(x=>x*f.lots):[0,0,0];return [a.wood+d.cape+d.isle+r[0],a.cloth+d.cloth+r[1],g.tools+d.tools+r[2]].join()}
 let initial=sum()
 ok(loadCargo(a,l,n,p)&&!loadCargo(a,l,n,p)&&!order(a,'ship0')&&!separate(a),'busy')
 delays+=Number(d.cargo.delay);total++
 let eta=g.eta;g.storm=2
 for(let t=1;t<=6;t++){
 a.day++;guildDay(a,[])
 ok(valid(clone(a))&&sum()===initial&&a.coin===150-n-3*p&&g.eta===Math.max(0,eta-Math.max(0,t-2)),[i,l,p,t,a])
 }
 ok(d.done[l]===1,'duplicate')
 }
 for(let changes of [{wood:0},{coin:0},{pop:10},{guild:{storm:1}},{cloth:4}]){
 let a=clone(start);if(changes.guild)a.guild.storm=1;else Object.assign(a,changes)
 let before=JSON.stringify(a)
 ok(!loadCargo(a,1,1,false)&&before===JSON.stringify(a),changes)
 }
 let a=clone(start)
 guildDay(a,[])
 ok(a.wood===35&&a.cloth===7&&a.guild.tools===33&&a.guild.sails===6,'leak')
 ok(!loadCargo(a,3,1,false)&&!loadCargo(a,0,4,true)&&!order(a,'ship1'),'reject')
 a.coin=9;ok(!localLot(a,0),'cash')
 for(let patch of [{tools:-1},{seed:0.1},{badge:true},{cargo:{lane:2,lots:1,pilot:false,delay:false}}]){
 let b=clone(start);Object.assign(b.guild.depots,patch);ok(!valid(b),patch)}
 for(let i=1;i<=20;i++){
 let a=clone(start);a.guild.depots.seed=i*987654
 for(let t=0;t<500;t++){
 let g=a.guild,d=g.depots
 if(a.wood>=30)trade(a,'wood',10,false)
 if(a.cloth>=18)trade(a,'cloth',5,false)
 if(a.bread<12)trade(a,'bread',10,true)
 if(!g.eta){
 if(d.cape<2)loadCargo(a,0,2,false)
 else if(d.cloth<2)loadCargo(a,1,1,false)
 else if(d.tools<2)loadCargo(a,2,2,false)
 else if(g.sent[0]<=g.sent[1])order(a,'ship0')
 else order(a,'ship1')
 }
 let money=a.coin+levy(a)+(g.eta===1&&!g.storm&&!d.cargo?needs[g.route][4]:0),prev=d.badge
 ok(next(a)&&valid(clone(a))&&a.coin===money+45*Number(!prev&&d.badge)&&a.phase==='free',[i,t,a])
 if(!prev&&d.badge)badges++
 runs++
 }
 ok(a.guild.depots.badge,'charter')
 }
 return {total,delays,runs,badges}
}
