()=>{
 function check(x){if(!x)throw Error('extra rules')}
 s=fresh(3,42,0,2);s.mode='play';paused=false
 for(let h of [6,6,5]){s.shots=[{i:202,d:2,mine:false}];volley();check(s.hp===h)}
 s.shots=[{i:100,d:2,mine:false},{i:99,d:1,mine:true}];discharge()
 check(s.shots.length===1&&s.shots[0].mine&&!s.emp)
 for(let i=0;i<40;i++)tick()
 check(!s.en.length&&!s.freeze);tick();check(s.en.length===1)
 s=fresh(4,42,0,1);shoot(s.p);check(s.p.fire===3)
 s.wave=4;s.delay=0;s.queue=1;spawn();check(s.en[0].boss&&s.en[0].hp===5)
 s=fresh(5,42);s.delay=0;s.queue=2;spawn()
 let e=s.en[0];check(e.sapper&&e.hp===2)
 e.i=187;e.move=0;s.p.i=170;think(e);check(e.i===202&&!s.cells[202])
 for(let k=3;k<=5;k++){
 s=fresh(3,7);s.p.hp=1;s.kills=s.scrap=3;s.queue=0;s.mode='shop';prepare(k)
 check(s.wave===2&&s.scrap===0&&valid(s)&&[s.bar===2,s.emp===2,s.p.hp===5][k-3])
 }
 return 'PASS barrier, EMP duration and interception, rapid fire, boss, sapper breach, upgrades, mechanic'
}
