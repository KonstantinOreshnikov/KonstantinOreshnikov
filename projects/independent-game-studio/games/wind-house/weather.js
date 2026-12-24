()=>{
 const check=x=>{if(!x)throw Error(s.info)}
 for(let k=0;k<4;k++){act();for(let i=0;i<lots[k].n;i++)land(0)}
 $('tour').click()
 let start=structuredClone(s)
 act();for(let x of [-16,16,-16,16,-16])land(x)
 check(valid(s)&&s.mode==='audit'&&current()<37)
 act();check(s.done.length===4&&!s.stack.length)
 act();for(let i=0;i<5;i++)land(50)
 check(valid(s)&&s.mode==='audit'&&current()>=37)
 act();$('brace').click();act();for(let i=0;i<5;i++)land(50)
 check(s.done.length===5)
 s=structuredClone(start);let breeze=crane(0).wind
 $('homes').click();check(breeze===crane(0).wind*.45);act();land(0);check(current()===13)
 s=start
 for(let k=4;k<12;k++){
 let snap=structuredClone(s)
 let traces=[30,60,120].map(f=>{s=structuredClone(snap);acc=0;act();for(let j=0;j<f*3;j++)run(1/f);act();let d=structuredClone(s.drop);for(let j=0;j<f;j++)run(1/f);return JSON.stringify([d,s])})
 check(new Set(traces).size===1)
 s=snap;act();for(let i=0;i<lots[k].n;i++)land(0)
 }
 check(valid(s)&&s.mode==='won')
 return 'PASS population, tilt, retry, services and 30/60/120 Hz across 8 new sites'
}
