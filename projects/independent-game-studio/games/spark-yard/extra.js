()=>{
 const ok=(v,m)=>{if(!v)throw Error(m)}
 function init(task){
 s=fresh(2,true,42,[0,0],1,task);start();s.cells=s.cells.map(k=>k===1?0:k)
 }
 init(2)
 let [a,b]=s.units
 a.i=70;b.i=72;tick();ok(!s.points[0]&&!s.points[1],'contested')
 b.i=128
 for(let i=0;i<120;i++)tick()
 ok(s.winner===0&&s.points[0]===120&&valid(s),'control')
 init(1);a=s.units[0];b=s.units[1]
 a.i=16;move(a,1);ok(s.points[0]===1&&s.gems.length===5,'gem')
 a.i=20;a.cd=0;move(a,1);a.i=69;a.cd=0;move(a,1);finish()
 ok(valid(s)&&s.winner===0&&s.points[0]===3,'race')
 init(0);a=s.units[0];move(a,1);ok(a.shield===1,'shield')
 s.fire[15]=9;tick();ok(a.alive&&!a.shield&&a.safe===10,'absorb')
 for(let i=0;i<10;i++)tick()
 s.fire[15]=9;tick();ok(!a.alive,'spent')
 init(0);a=s.units[0];move(a,2);ok(a.boost===160,'speed')
 a.i=40;a.cd=0;move(a,1);ok(a.i===41&&a.cd===4,'mud sprint')
 a.i=40;a.cd=a.boost=0;move(a,1);ok(a.cd===6,'mud')
 init(0);s.time=799;s.units[0].shield=1;tick();ok(!s.units[0].alive,'border')
 init(2);s.time=1199;s.units[0].i=70;s.units[1].i=72;s.points=[1,2];tick()
 ok(s.winner===1&&valid(s),'timeout points')
 s=fresh(3,false,42,[0,0],1,2);start();s.units[2].i=70;bot(2);ok(s.units[2].i===70,'keeper')
 for(let code of [a=>a.task=4,a=>a.points=[3,3],a=>a.marks=32,a=>a.units[0].boost=161,a=>a.gems.push(17)]){
 let state=fresh(2,true,42,[0,0],1,1);code(state);ok(!valid(state),'bad state')
 }
 return 'PASS contested beacon, race, bonus, shield expiry, mud, rim, timeout, AI keeper, five invalid states'
}
