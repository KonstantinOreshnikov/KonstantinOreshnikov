()=>{
 let rows=[],base=hit
 for(let map=0;map<4;map++)for(let seed=8;seed<16;seed++)for(let lead of [0,1]){
 s=fresh(map,1)
 // Identical starting terrain, wind and positions for both leads.
 let rnd=seed*167+371,random=()=>((rnd=(Math.imul(rnd,1664525)+1013904223)>>>0)/4294967296)
 s.wind=seed<2?[-13,14][seed]:round(random()*36-18)
 if(seed>=2)for(let i of [0,1]){s.u[i].x+=round(random()*32-16);s.u[i+2].x=899-s.u[i].x}
 let wind=s.wind
 s.turn=lead*2
 if(document.title.endsWith('0.2.0'))hit=lead?eval('('+base.toString().replace('if(enemy){s.water','if(!enemy){s.water')+')'):base
 else s.lead=lead
 let shots=0
 while(!s.end&&shots<86){
 let [a,p,b,q]=bot(),pt=trace(a,p).at(-1)
hit(pt,b,q)
 if(!valid(s))throw Error('invalid')
 shots++
 }
 if(!s.end)throw Error('stall')
 rows.push([map,seed,lead,wind,s.end==='Ничья'?'draw':(s.end==='Победа')===(!lead)?'first':'second',shots])
 }
 hit=base;return rows
}
