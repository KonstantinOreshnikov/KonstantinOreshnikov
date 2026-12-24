()=>{
 const ok=(v,msg)=>{if(!v)throw Error(msg+' '+JSON.stringify([s.map,s.time,s.mode,s.units,s.score]))}
 let log=[]
 function setup(duo=true){
 s=fresh(0,duo);pause=false;s.mode='live';s.cells=s.cells.map(v=>v===1?0:v);input=[-1,-1]
 }
 function charge(i,t=48,r=2,owner=0){return {i,t,r,owner}}
 setup()
 ok([0,12,130,142].every(i=>!free(i))&&next(12,1)<0&&next(13,3)<0,'bounds')
 ok(place(0)&&!place(0),'duplicate')
 move(s.units[0],1);ok(!place(0),'cap')
 s.units[0].cd=0;move(s.units[0],3);ok(s.units[0].i===15,'reentry')
 setup()
 s.bombs=[charge(14,0),charge(16),charge(42),charge(40)]
 ok(explode()===4&&!s.bombs.length&&explode()===0,'cycle')
 setup();s.cells[16]=1;s.bombs=[charge(14,0,6),charge(42,0,6)]
 explode();ok(!s.cells[16]&&!s.fire[17]&&!s.fire[28],'crate and stone')
 setup();s.bombs=[charge(42,0,5)]
 ok(s.cells[44]===3,'mirror layout');explode()
 ok(s.cells[44]===4&&s.fire[31]&&!s.fire[45],'turn')
 setup();s.items[15]=1;s.items[16]=2
 let u=s.units[0];move(u,1);u.cd=0;move(u,1)
 ok(u.range===3&&u.cap===2&&!s.items[16],'items')
 setup();s.bombs=[charge(14,1),charge(128,1,2,1)];tick()
 ok(s.mode==='over'&&s.winner===-1&&!s.score[0]&&!s.score[1]&&valid(s),'draw')
 setup();s.time=1199;s.units[0].i=70;s.units[1].i=72;tick()
 ok(s.mode==='over'&&s.winner===-1&&s.units.every(u=>u.alive),'timeout')
 setup(false);s.bombs=[charge(128,30,2,1)]
 for(let j=0;j<31;j++)tick()
 ok(s.units[1].alive&&s.units[1].i!==128,'escape')
 log.push('PASS edges cap reentry cycle cover mirror items simultaneous draw timeout bot escape')
 for(let map=0;map<2;map++)for(let seed of [1,7,42,111,2026,901]){
 s=fresh(map,false,seed);start()
 let times=[],wins=[]
 for(let round=0;round<8;round++){
 while(s.mode==='live'){
 if(s.time%4===0)bot(0)
 tick()
 if(!(s.time%20))ok(valid(s),'state')
 ok(s.time<=1200,'hang')
 }
 ok(valid(s),'round')
 times.push(s.time);wins.push(s.winner)
 if(s.mode==='end')break
 start()
 }
 log.push([map,seed,s.mode,s.score,times,wins])
 }
 return log
}
