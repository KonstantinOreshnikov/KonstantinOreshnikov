()=>{
 function check(v,msg){if(!v)throw Error(msg)}
 let a=structuredClone(s)
 for(let i=0;i<1000;i++){
  if(a.cloth>=10)check(trade(a,'cloth',5,false),'export')
  check(next(a)&&valid(a)&&a.phase==='free'&&a.pop===9&&a.coin>=0,'sandbox '+i)
 }
 let result=[a.day,a.pop,a.bread,a.coin]
 a=fresh();produce(a)
 check(a.wood===21&&a.grain===4&&a.flour===0&&a.bread===19,'chain')
 a=fresh();toggle(a,8);a.grain=0
 check(produce(a).length===2&&a.bread===12,'stalls')
 check(!build(a,6,8)&&!build(a,7,1)&&!trade(a,'cloth',5,false),'limits')
 check(trade(a,'cloth',1,true)&&trade(a,'cloth',1,false)&&a.coin===33,'spread')
 a=fresh();toggle(a,10);a.bread=0;next(a)
 check(a.pop===5&&relief(a)&&!relief(a)&&toggle(a,10),'relief')
 next(a);check(a.bread===16&&a.mood===52,'recovery')
 a=fresh();a.coin=0;next(a);next(a)
 let b=structuredClone(a);next(b)
 check(b.phase==='lost'&&!next(b)&&valid(b),'bankruptcy')
 trade(a,'wood',10,false);next(a);check(!a.debt&&a.coin>=0,'settle')
 a=fresh();toggle(a,10);a.bread=0
 for(let i=0;i<6;i++){next(a);if(a.event===0)choice(a,true)}
 check(!a.pop&&valid(a)&&a.phase==='lost','exodus')
 a=fresh();build(a,1,5);build(a,2,6)
 for(let i=1;i<=30;i++){
  if(a.wood>=15)trade(a,'wood',10,false)
  check(next(a)&&valid(a),'winter '+i)
  if(i===5)check(!next(a)&&choice(a,false)&&a.dry===3,'drought')
  if(i===8)check(!a.dry,'rain')
  if(i===13){let n=a.coin;check(choice(a,true)&&a.coin===n-7,'storm')}
 }
 check(a.phase==='lost'&&a.reason.includes('Зима'),'deadline')
 return result
}
