([map,seed])=>{
 let r=seed*17713+map*23891+1425,rand=()=>((r=Math.imul(1664525,r)+1013904223)>>>0)/4294967296
 let wind=Math.floor(rand()*37)-18,x=[110,316,789,583].map(v=>v+Math.floor(rand()*33)-16),rows=[]
 for(let variant of [0,1,2])for(let lead of [0,1]){
 s=fresh(map,1);s.lead=lead;s.turn=lead*2;s.wind=variant?-wind:wind
 if(variant)s.h.reverse()
 s.u.forEach((o,i)=>o.x=variant?899-x[i^2]:x[i])
 if(!valid(s))throw Error('start')
 let moves=[]
 while(!s.end&&moves.length<86){
 let turn=s.turn,w=s.wind,[a,p,b,q]=bot(),pt=trace(a,p).at(-1),round0=s.round
 hit(pt,b,q)
 if(variant===2&&round0!==s.round)s.wind=-s.wind
 if(!valid(s))throw Error('state')
 moves.push([turn,w,a,p,b,q,pt.x,pt.y,s.u.map(o=>[o.x,o.hp]),s.water])
 }
 if(!s.end)throw Error('stall')
 rows.push({map,seed,x,wind,variant,lead,winner:['Победа','Поражение','Ничья'].indexOf(s.end),moves})
 }
 return rows
}
