()=>{
 let log=[]
 const ok=(test,msg)=>{if(!test)throw Error(msg)}
 s=fresh();choose(2);upgrade('tires')
 ok(!s.money&&!s.owned[2]&&!s.tires[0],'overdraft')
 s.money=1000;choose(1);choose(1);upgrade('motor');upgrade('motor');upgrade('motor')
 ok(s.money===220&&s.motor[1]===2,'price and cap')
 newRace();choose(2);upgrade('tires');ok(s.car===1&&s.money===220,'garage lock')
 for(let j=0;j<5;j++)steer(-1)
 for(let j=0;j<60;j++)tick()
 ok(s.race.x===0,'left edge')
 for(let j=0;j<5;j++)steer(1)
 for(let j=0;j<90;j++)tick()
 ok(s.race.x===3,'right edge')
 log.push('PASS economy, double buy, cap, garage lock and bounds')
 s=fresh();newRace()
 tick();ok(s.race.draft&&s.race.fuel>65,'draft')
 held.add('nitro');let fuel=s.race.fuel;tick()
 ok(s.race.boost&&s.race.fuel<fuel,'boost')
 held.add('brake');while(s.mode==='play')tick()
 ok(s.mode==='loss'&&s.race.gate===0&&s.race.t===540&&!s.money,'missed gate')
 log.push('PASS draft, boost, brake priority, timeout')
 s=fresh();newRace()
 let hit=false
 while(s.mode==='play'&&!s.race.crashes){tick();ok(s.race.ai[0].z-s.race.z>=4.999,'overtake')}
 ok(s.race.hit&&s.race.crashes===1,'collision')
 for(let i=0;i<15;i++)tick()
 ok(s.race.crashes===1,'cooldown')
 log.push('PASS contact and separation')
 let times=[]
 for(let fps of [30,60,120]){
 s=fresh();newRace();steer(1)
 while(s.mode==='play'){run(1/fps)}
 ok(s.mode==='win'&&s.money===500,'win')
 times.push(s.race.t)
 finish(true);tick();ok(s.money===500,'duplicate reward')
 }
 ok(new Set(times).size===1,'frame rate')
 log.push(['PASS time 30/60/120 and single award',times])
 garage();newRace();steer(1)
 while(s.mode==='play')tick()
 ok(s.money===650&&s.won===1,'replay')
 log.push('PASS repeat award')
 s=fresh();newRace();steer(1)
 for(let j=0;j<102;j++)tick()
 paused=true;save()
 return log
}
