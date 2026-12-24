()=>{
 let result=[]
 const test=(ok,k)=>{if(!ok)throw Error(k)}
 for(let [tax,f] of [[10,0],[10,2],[16,1],[22,0]]){
 let a=structuredClone(s);a.tax=tax;a.f=f
 let low=a.p,high=a.p
 for(let i=0;i<3000;i++){
 let b=model(a),c=a.c,p=a.p
 test(b.jobs<=b.rawJobs&&b.busy<=b.jobs&&b.busy<=Math.floor(a.p/2)&&b.smoke>=0&&b.cover<=b.capHomes&&b.ratio>=0&&b.ratio<=1,'range')
 test(b.income===Math.floor(b.busy*tax/100)+b.exports+b.fare&&b.out>=0,'budget')
 step(a)
 test(a.c===c+b.net&&a.p===p+b.growth&&a.p>=0&&Number.isSafeInteger(a.c),'transition')
 low=Math.min(low,a.p);high=Math.max(high,a.p)
 if(a.state==='debt'){test(a.d===3,'debt');break}
 }
 result.push([tax,f,a.t,a.state,low,high,a.c])
 }
 for(let edit of [a=>a.m.pop(),a=>a.metro.age=-1,a=>a.m[0]=17,a=>a.m[24]=13,a=>a.metro.streak=5]){
 let a=structuredClone(s);edit(a);localStorage.setItem('bad.delta',JSON.stringify(a));test(!read('bad.delta'),'corrupt')
 }
 localStorage.removeItem('bad.delta')
 return result
}
