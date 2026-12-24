()=>{
 let rows=[]
 for(let k=0;k<6;k++)for(let i=0;i<5;i++)for(let lane=0;lane<4;lane++){
 s=fresh();s.track=k;s.won=k;s.owned[i]=true;s.car=i
 newRace();s.race.lane=lane
 while(s.mode==='play'){
 if(s.race.t>190)held.add('nitro')
 if(k===3)s.race.lane=track().lanes[s.race.gate];else if(k>0&&s.race.z>track().len*.31&&lane===2)steer(1)
 tick()
 if(!valid(s))throw Error(JSON.stringify(s))
 }
 rows.push([k,i,lane,s.mode,s.race.crashes,round(s.race.t/6)/10,rank()])
 }
 return rows
}
