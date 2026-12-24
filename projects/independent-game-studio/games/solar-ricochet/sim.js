seed=>{
 loadStage(create())
 let time=0,returns=0,results=[],last=0
 for(let n=0;n<12;n++){
 if(s.n!==n)throw Error('wrong panel')
 start()
 while(s.mode==='play'&&time<500000){
 let b=s.balls.slice().sort((a,b)=>b.y-a.y)[0]
 if(b.vy>0){
 let t=(PY-R-b.y)/b.vy,x=b.x+t*b.vx
 while(x<R||x>420-R)x=x<R?2*R-x:2*(420-R)-x
 target=x+Math.sin(seed*5+returns*7.7)*half()*.68
 }
 let vy=b.vy
 tick();time++
 if(b.y>480&&vy>0&&b.vy<0)returns++
 if(time%50===0&&!valid(s))throw Error('state '+JSON.stringify(s.balls))
 if(s.mode==='ready')start()
 }
 results.push([s.n,s.mode,time-last,s.points,s.lives]);last=time
 if(s.mode!=='clear')break
 start()
 }
 return results
}
