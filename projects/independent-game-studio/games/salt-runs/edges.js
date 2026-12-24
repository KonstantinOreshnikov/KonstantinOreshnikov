()=>{
 let log=[]
 function ok(v,t){if(!v)throw Error(t)}
 let a=fresh()
 ok(!step(a,'L')&&!step(a,'D')&&!step(a,'Q')&&!step(a,'E')&&!a.t,'edge')
 a.p=at(5,10);step(a,'U');ok(a.p===at(5,9),'climb')
 step(a,'D');ok(a.p===at(5,10),'down')
 a=fresh();a.p=at(3,1);ok(!step(a,'Q'),'ladder protection')
 a.p=at(4,1);a.g=[at(6,1),at(13,10)]
 ok(step(a,'E')&&a.holes[0].left===6,'dig')
 ok(!step(a,'E')&&a.t===1,'double dig')
 step(a,'W')
 ok(a.g[0]===at(5,2)&&a.gold.includes(at(5,1))&&valid(a),'guard trap')
 for(let i=0;i<4;i++)step(a,'W')
 ok(a.holes[0].left===1&&a.g[0]===at(5,2),'timer')
 step(a,'W')
 ok(!a.holes.length&&a.g[0]===at(5,1)&&valid(a),'actor restored')
 log.push('bounds, ladder, hard floor, trap, gold, restoration PASS')
 a=fresh(2)
 step(a,'R');step(a,'R');step(a,'Q');step(a,'L')
 ok(a.p===at(3,4)&&a.gems.length===2&&a.score===200,'drop')
 a=fresh();a.p=at(12,1);step(a,'R')
 ok(a.mode==='play'&&a.gems.length===4,'locked exit')
 a=fresh();a.gems=[at(10,1)];a.p=at(9,1);step(a,'R')
 ok(!a.gems.length&&a.score===100,'last gem')
 a=fresh();a.gold=[at(2,10)];step(a,'R');ok(a.score===50&&!a.gold.length,'gold pickup')
 log.push('drop, locked exit, last gem and bonus PASS')
 for(let n=0;n<12;n++){
 let b=fresh(n),m=rooms[n]
 ok(valid(b),'spawn')
 for(let i of [b.p,...b.g,...b.gems,m.exit])ok(!blocked(m,i),'floor '+n)
 }
 s=fresh();s.p=at(4,1);s.g=[at(6,1),at(13,10)];step(s,'E');step(s,'W');save();draw()
 return log
}
