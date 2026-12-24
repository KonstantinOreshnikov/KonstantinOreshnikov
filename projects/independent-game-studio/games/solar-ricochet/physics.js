()=>{
 const ok=(a,t)=>{if(!a)throw Error(t)}
 let ball=(x,y,vx=0,vy=400)=>({x,y,vx,vy,chain:0})
 loadStage(create())
 let velocities=[]
 for(let dx of [-41,-20,0,20,41]){
 let b=ball(s.x+dx,PY-7)
 fly(b,step)
 ok(Math.abs(Math.hypot(b.vx,b.vy)-400)<.001&&b.vy<0,'speed')
 velocities.push(Math.round(b.vx))
 }
 ok(velocities.every((v,i)=>!i||v>velocities[i-1]),'steering')
 let b=ball(7,7,-210,-220);fly(b,step)
 ok(b.vx>0&&b.vy>0,'wall corner')
 let m=s.blocks[0]
 b=ball(m.x-5,m.y-5,280,280);fly(b,step)
 ok(!m.hp&&b.vx<0&&b.vy<0,'block corner')
 loadStage(create(1));m=s.blocks.find(o=>o.kind==='a')
 b=ball(m.x+23,m.y-9);fly(b,step)
 ok(m.hp===1&&b.vy<0,'armor')
 b=ball(m.x+23,m.y-10);fly(b,.08)
 ok(!m.hp&&b.vy<0,'fast ball')
 loadStage(create(1));m=s.blocks.find(o=>o.kind==='a')
 b=ball(m.x+23,m.y-7);b.chain=3;fly(b,step)
 ok(!m.hp&&b.vy>0&&!b.chain,'pierce')
 start()
 s.drops=[{x:s.x,y:481,kind:'wide'},{x:s.x,y:481,kind:'split'}];tick()
 ok(s.wide&&s.balls.length===2&&valid(s),'bonuses')
 s.balls[0]=ball(120,545);tick()
 ok(s.lives===3&&s.balls.length===1,'multiball')
 s.wide=1;tick();ok(half()===42,'expiry')
 for(let i=0;i<12;i++)ok(panels[i].every(r=>r.length===8),'width')
 loadStage(create(3,4500,2));start();s.points+=200;repeat()
 ok(s.n===3&&s.points===4500&&s.lives===2,'checkpoint')
 return velocities
}
