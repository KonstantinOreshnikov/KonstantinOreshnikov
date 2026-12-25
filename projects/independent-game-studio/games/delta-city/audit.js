a=>{
 const ok=(x,y)=>{if(!x)throw Error(JSON.stringify(y))}
 let z=structuredClone(a);z.m.fill(0)
 for(let j of [24,25,26,27,28,29,37,45,53,61])z.m[j]=1
 z.m[16]=2;z.m[60]=16;z.p=200
 ok(!model(z).busy,'walk')
 z.m[25]=13;ok(!model(z).busy,'one')
 z.m[53]=13;ok(model(z).busy===100,'bus')
 z.m[45]=0;ok(!model(z).busy,'broken')
 for(let links of [-1,4,'3',null]){
 localStorage.setItem('test',JSON.stringify({...a,links}));ok(!read('test'),'invalid')}
 let count=0
 for(let seed=1;seed<=32;seed++){
 let x=seed,b=structuredClone(a);b.links=0
 for(let t=0;t<200;t++){
 x=(Math.imul(x,1664525)+1013904223)>>>0
 let i=[25,29,53,66,69,74,60,70,38,35,21,22][x%12]
 b.m[i]=x%17<5?0:a.m[i]
 b.tax=[10,16,22][x%3]
 const f=model(b),d=f.links,used={},care={}
 let total=0
 for(let row of d.rows){
 ok(row.demand>=row.filled,'demand')
 for(let trip of [...row.trips,row.care].filter(Boolean)){
 let j=row.home
 for(let k of trip.path){ok(road(b.m[k])&&dist(j,k)===1,'path');j=k}
 ok(dist(j,trip.dest)===1,'end')
 if(trip.count){total+=trip.count;used[trip.dest]=(used[trip.dest]||0)+trip.count
 ok(trip.path.length<=4||trip.path.length<=10&&trip.path.filter(k=>b.m[k]===13).length>=2,'distance')}
 else {care[trip.dest]=(care[trip.dest]||0)+1;ok(trip.path.length<=4&&care[trip.dest]<=4,'clinic')}
 }}
 ok(total===f.busy&&total<=f.jobs&&total<=d.workers,'workers')
 for(let j in used)ok(used[j]<=({3:140,8:230,15:60,16:220,17:180})[b.m[j]],'jobs')
 let money=b.c+f.income-f.out,pop=b.p+f.growth
 step(b);ok(b.c===money&&b.p===pop&&pop>=0,'ledger')
 localStorage.setItem('test',JSON.stringify(b));ok(read('test'),b);count++
 if(b.state==='debt')break
 }}
 return {count}
}
