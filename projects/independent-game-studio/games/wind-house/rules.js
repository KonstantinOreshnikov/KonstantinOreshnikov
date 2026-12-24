()=>{
 function check(ok,msg){if(!ok)throw Error(msg)}
 let report=[]
 s=fresh();act()
 let w=plot().w
 check(judge(w)===null&&judge(-w)===null,'zero overlap')
 check(judge(w/2)&&judge(-w/2)&&!judge(w/2+.001)&&!judge(-w/2-.001),'support threshold')
 check(judge(w*.075).x===0&&judge(w*.075+.001).x!==0,'snap edge')
 land(55);check(!judge(95),'mass')
 let before=sway(.6);land(55);check(sway(.6)<before,'damping')
 report.push('PASS zero/half overlap, epsilon, perfect edge, mass and damping')
 let samples=[]
 for(let fps of [30,60,120]){
 s=fresh();act();acc=0
 for(let j=0;j<fps*3;j++)run(1/fps)
 samples.push([s.t,crane(s.t*dt).x])
 }
 check(samples.every(o=>o[0]===360&&o[1]===samples[0][1]),'fps')
 report.push(samples)
 for(let offset of [-.18,0,.18]){
 s=fresh();paused=false
 for(let k=0;k<4;k++){
 act()
 for(let j=0;j<lots[k].n;j++){
 let wanted=(j%2?0:offset*plot().w)
 let error=()=>{let r=project(crane(s.t*dt));return abs(r.x-mid-sway(s.t*dt+r.seconds)-wanted)}
 let wait=0
 while(error()>2&&wait++<600)tick()
 check(wait<600,'unreachable')
 act()
 let landing=project(s.drop),drift=sway(s.t*dt+landing.seconds)
 let snapshot=JSON.stringify(s)
 act();check(JSON.stringify(s)===snapshot,'duplicate release')
 let count=0
 while(s.drop&&count++<200){tick();check(valid(s),'invalid flight')}
 check(!s.drop&&!s.miss,'timeout')
 let placed=(s.done[k]||s.stack)[j]
 if(!placed.streak)check(abs(placed.x+mid+drift-landing.x)<3||s.mode!=='swing','prediction')
 }
 check(s.done.length===k+1,'lot goal')
 }
 check(s.mode==='won'&&valid(s),'won')
 report.push([offset,totals()])
 }
 return report
}
