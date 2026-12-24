n=>{
 let root=fresh(n),q=[{a:root,path:''}],seen=new Set()
 let key=a=>[a.p,...a.g,a.t%6,a.frost,a.gems.join('.'),a.holes.map(h=>h.i+':'+h.left).join('.')].join('/')
 let total=0
 while(q.length&&total<45000){
 let nextLayer=[]
 for(let node of q){
 total++
 let {a,path}=node
 let actions='LRUDW'
 if(n===2&&Y(a.p)===1&&X(a.p)<6||n===5&&Y(a.p)===1&&X(a.p)<4)actions+='QE'
 for(let d of actions){
 let b={...a,g:a.g.slice(),holes:a.holes.map(h=>({...h})),gems:a.gems.slice(),gold:a.gold.slice()}
 if(!step(b,d)||b.mode==='lost')continue
 if(b.mode!=='play')return [path+d,b.score,total]
 let id=key(b)
 if(!seen.has(id)){
 seen.add(id)
 let dist=Math.min(...(b.gems.length?b.gems:[rooms[n].exit]).map(i=>Math.abs(X(b.p)-X(i))+Math.abs(Y(b.p)-Y(i))))
 nextLayer.push({a:b,path:path+d,weight:b.gems.length*18+dist+b.holes.length*2})
 }
 }
 }
 q=nextLayer.sort((a,b)=>a.weight-b.weight).slice(0,130)
 }
 return ['FAIL',total]
}
