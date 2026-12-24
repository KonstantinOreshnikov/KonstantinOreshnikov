()=>{
 const u=s.units[0]
 if(u.cd||!u.alive)return []
 const risk=new Set(s.bombs.flatMap(b=>[...rays(b)]))
 const rivals=s.units.slice(1).filter(v=>v.alive).map(v=>v.i)
 const goal=s.task===1?s.gems:s.task===2?zone:rivals
 function find(haz,escape){
 let q=[[u.i,-1,0]],seen=new Set([u.i]),best=Infinity,pick=-1
 for(let [j,d,n] of q){
 if(n&&!haz.has(j)&&!burning(j,s.time+45)){
 if(escape)return d
 let score=n*.2+Math.min(...goal.map(i=>dist(i,j)))-(s.items[j]?.2:0)
 if(score<best){best=score;pick=d}
 }
 for(let k of [1,2,3,0]){
 let z=next(j,k)
 if(seen.has(z)||!free(z)||s.fire[z]||burning(z,s.time+n*3+4)||!escape&&haz.has(z))continue
 seen.add(z);q.push([z,n?d:k,n+1])
 }
 }
 return pick
 }
 if(risk.has(u.i)||burning(u.i,s.time+45))return [find(risk,true)]
 let line=rays({i:u.i,r:u.range}),fight=rivals.some(i=>line.has(i))
 let stay=s.task===2&&zone.includes(u.i)
 let d=find(risk,false)
 if(stay&&!rivals.some(i=>zone.includes(i)))return []
 if(fight||[...line].some(i=>s.cells[i]===1)&&(!s.task||d<0||s.time%15===0)){
 let way=find(new Set([...line,...risk]),true)
 if(way>=0&&!s.bombs.some(b=>!b.owner))return [4,way]
 }
 return [d]
}
