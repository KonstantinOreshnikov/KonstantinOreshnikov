()=>{
 const check=(v,msg)=>{if(!v)throw Error(msg)}
 loadStage(create(6));start()
 let prism=s.blocks.find(o=>o.kind==='p')
 let ball={x:prism.x+23,y:prism.y+29,vx:0,vy:-340,chain:0}
 fly(ball,step)
 check(!prism.hp&&ball.vy>0&&Math.abs(ball.vx)>100&&Math.abs(Math.hypot(ball.vx,ball.vy)-340)<1e-7,'prism')
 loadStage(create(7));start()
 let first=s.blocks.find(o=>o.kind==='x'),locks=remaining()
 strike(s.balls[0],first)
 check(remaining()<locks&&s.broken>=4&&s.series===5&&s.window===300&&valid(s),'chain')
 s.balls=[{x:100,y:310,vx:150,vy:-200,chain:0}]
 s.drops=[{x:210,y:480,kind:'guard'},{x:210,y:480,kind:'slow'}]
 tick()
 check(s.shield===1&&s.slow===720,'pickup')
 let x=s.balls[0].x;tick()
 check(Math.abs(s.balls[0].x-x-.625)<1e-7,'slow speed')
 s.balls=[{x:15,y:523.9,vx:150,vy:200,chain:0}]
 tick();check(!s.shield&&s.balls[0].vy<0&&s.lives===3,'guard')
 s.window=s.slow=1;tick()
 check(!s.series&&!s.slow&&valid(s),'expiration')
 const logs=[]
 for(let panel of [0,6,11]){
 let ref
 for(let fps of [30,60,90,120,144]){
 loadStage(create(panel));start();acc=0;stamp=100
 bonus({kind:'guard'});if(panel)bonus({kind:'slow'})
 for(let i=1;i<=fps*3;i++){
 if(i===fps+1)direction=1
 if(i===fps*2+1)direction=-1
 let now=100+i*1000/fps
 update((now-stamp)/1000);stamp=now
 }
 check(valid(s)&&s.clock===360,'time '+s.clock)
 if(!ref)ref=JSON.stringify(s)
 check(JSON.stringify(s)===ref,'FPS divergence '+fps)
 }
 logs.push([panel+1,s.clock,s.points])
 }
 return logs
}
