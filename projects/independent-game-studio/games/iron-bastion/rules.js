() => {
 let log=[]
 const ok=(test,msg)=>{if(!test)throw Error(msg+' '+JSON.stringify([s.map,s.tick,s.mode,s.p,s.en]))}
 const shot=(i,d,mine)=>({i,d,mine})
 const setup=(map=0,seed=42)=>{held.clear();fx=[];s=fresh(map,seed);s.mode='play';paused=true}
 setup();s.p.i=174
 s.shots=[shot(171,1,true),shot(172,3,false)];volley();ok(!s.shots.length&&s.p.hp===5,'swap')
 s.shots=[shot(170,1,true),shot(172,3,false)];volley();ok(!s.shots.length,'head-on')
 s.shots=[shot(18,2,true)];volley();ok(s.cells[33]===2&&!s.shots.length,'steel')
 s.shots=[shot(187,2,true)];volley();ok(!s.cells[202],'breach')
 s.shots=[shot(202,2,true)];volley();ok(s.hp===6,'friendly base')
s.p.i=172;s.p.hp=2;s.loot=[{i:171,type:0},{i:170,type:1}];move(3);ok(s.p.hp===4,'repair')
 s.p.move=0;move(3);s.shots=[shot(169,1,false)];volley();ok(s.p.shield===120&&s.p.hp===4,'shield')
 s.p.shield=0;s.p.hp=1;s.shots=[shot(169,1,false)];tick();ok(s.mode==='lose'&&valid(s),'armour loss')
 setup();s.hp=1;s.shots=[shot(202,2,false)];tick();ok(s.mode==='lose'&&valid(s),'generator loss')
 setup();s.queue=1;s.delay=0;spawn();let e=s.en[0]
 for(let hp=2;hp>=0;hp--){s.shots=[shot(e.i+15,0,true)];volley();ok(e.hp===hp,'heavy')}
 ok(!s.en.length&&s.loot.length===1,'drop')
 setup();s.queue=1;s.delay=0;spawn();e=s.en[0];e.i=187;s.p.i=170;e.move=0;e.fire=0
 think(e);volley();ok(!s.cells[202],'sealed generator route')
 setup();s.kills=3;s.queue=0;s.mode='shop';s.scrap=3;prepare(0);ok(s.cells[199]&&s.wave===2&&!s.scrap,'west')
 setup();s.kills=3;s.queue=0;s.mode='shop';s.scrap=3;prepare(1);ok(s.cells[205]&&s.wave===2&&!s.scrap,'east')
 setup();s.kills=3;s.queue=0;s.mode='shop';s.scrap=3;s.hp=1;prepare(2);ok(s.hp===4&&s.wave===2&&!s.scrap,'fix')
 log.push('PASS intercept x2, steel, brick, friendly base, repair, shield, both losses, heavy, drop, route, 3 workshop options')
 for(let map=0;map<6;map++)for(let seed of [1,42,2026,7,15,33]){
 setup(map,seed)
 while(s.mode==='play'&&s.tick<2000)tick()
 ok(s.mode==='lose'&&valid(s),'idle timeout')
 log.push(['idle',map,seed,s.tick,s.hp,s.p.hp])
 }
 for(let map=0;map<6;map++)for(let seed of [1,42,2026,7,15,33]){
 setup(map,seed)
 while(s.tick<4500&&!['win','lose'].includes(s.mode)){
 if(s.mode==='shop'){if(s.hp<6)prepare(2);else if(slots(s.wave%2).length)prepare(s.wave%2);else prepare(3)}
 let p=s.p,targets=s.en.slice().sort((a,b)=>b.i-a.i)
 let target=targets.find(o=>X(o.i)===X(p.i)||Y(o.i)===Y(p.i))||targets[0]
 if(target){
 let dx=X(target.i)-X(p.i),dy=Y(target.i)-Y(p.i)
 if(!dx)p.d=dy>0?2:0
 else if(!dy)p.d=dx>0?1:3
 else if(Math.abs(dx)<=2||Y(target.i)>=8)move(dx>0?1:3)
 else if(X(p.i)!==7)move(X(p.i)>7?3:1)
 else p.d=0
 shoot(p)
 }
 tick()
 ok(valid(s),'invariant')
 }
 ok(s.mode==='win'||s.mode==='lose','timeout')
 log.push(['defend',map,seed,s.mode,s.tick,s.kills,s.hp,s.p.hp])
 }
 return log
}
