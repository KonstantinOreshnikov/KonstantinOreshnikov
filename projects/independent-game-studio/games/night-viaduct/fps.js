()=>{
 let rows=[]
 for(let k=0;k<6;k++)for(let i=0;i<5;i++){
 let results=[30,60,120].map(f=>{
 s=fresh();s.won=k;s.track=k;s.owned[i]=true;s.car=i;s.money=1080
 for(let u of ['motor','tires','tank']){upgrade(u);upgrade(u)}
 if(s.money!==0)throw Error('economy')
 s.tune=k===5?1:0
 newRace();steer(k===3?-1:1)
 while(s.mode==='play'){
 if(s.race.t>=192)held.add('nitro')
 if(k===3)s.race.lane=track().lanes[s.race.gate]
 else if(k&&s.race.z>track().len*.31)steer(1)
 for(let j=0;j<f/30;j++)run(1/f)
 }
 if(!valid(s))throw Error('invalid')
 return JSON.stringify(s)
 })
 if(new Set(results).size!==1)throw Error('FPS '+k+'/'+i)
 rows.push([k,i,s.mode,s.race.t])
 }
 return rows
}
