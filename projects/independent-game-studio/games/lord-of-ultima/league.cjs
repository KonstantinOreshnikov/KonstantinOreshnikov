const fs=require("node:fs"),assert=require("node:assert/strict")
const src=fs.readFileSync("index.html","utf8").split("<script>")[1].split("let elapsed")[0]
function verify(){
  function campaign(seed,mode,reload){
    world=fresh(seed,mode,"Amber")
    const step=n=>{
      for(let i=0;i<n;i++){
        tick()
        validate(world)
        for(const c of world.cities)assert(c.r.every(x=>x>=0&&x<=cap(c)))
        if(reload)world=JSON.parse(JSON.stringify(world))
      }
    }
    function build(id,t){
      const c=at(id)
      assert.equal(enqueue(c,options(c,t)[0].i,t),"")
    }
    const deal=(id,i,k)=>assert.equal(leagueAction(at(id),i,k),"")
    assert(ratify())
    assert(leagueAction(at(22),0,'focus'))
    for(let t of [1,2,3,4,12,11])build(22,t)
    step(7)
    build(22,14)
    const old=rates(at(22))
    deal(22,0,"focus")
    assert.equal(rates(at(22))[0],old[0]+40)
    assert.equal(rates(at(22))[4],old[4]-2)
    const checkpoint=JSON.stringify(world)
    assert.equal(leagueAction(at(22),0,"gift",true),"")
    assert.equal(JSON.stringify(world),checkpoint)
    deal(22,0,"gift")
    assert(leagueAction(at(22),0,"gift"))
    assert(leagueAction(at(22),2,"focus"))
    step(3)
    deal(22,0,"sign")
    assert.equal(recruit(at(22),0,1),"")
    assert.equal(recruit(at(22),4,1),"")
    assert.equal(send(at(22),132,5,at(22).army),"")
    step(11)
    assert.equal(banners(),1)
    assert(ratify())
    build(132,3)
    step(5)
    deal(132,2,"focus")
    deal(132,2,"gift")
    assert(ship(at(132),22,0))
    step(4)
    deal(132,2,"sign")
    step(5)
    assert.equal(banners(),2)
    let gold=world.players[0].gold
    assert.equal(ratify(),"")
    assert.equal(world.players[0].gold,gold-400)
    assert(ratify())
    assert(world.leagueWin&&world.end==="Победа")
    return JSON.stringify(world)
  }
  for(const mode of [0,1,2])for(let seed=1;seed<=10;seed++){
    assert.equal(campaign(seed,mode,false),campaign(seed,mode,true))
    console.log(mode,seed,world.h,world.players[0].gold)
  }
  world=fresh(2312,1,'A')
  const c=at(22)
  assert.equal(enqueue(c,options(c,2)[0].i,2),"")
  tick()
  const act=k=>assert.equal(leagueAction(c,1,k),"")
  act('focus');act('gift');settlePacts();settlePacts()
  act('cash')
  const gold=lord(c).gold
  for(let i=0;i<5;i++)settlePacts()
  assert.equal(lord(c).gold,gold+220)
  assert.equal(world.pacts[1].trust,0)
  c.r[1]=1000
  act('gift');settlePacts();settlePacts();act('leave')
  assert(!bindings(c))
  act('gift');c.owner=1;settlePacts()
  assert(!bindings(c))
  console.log('PASS trade replay, cash, lock, cancellation and loss of source city')
}
eval(src+";("+verify.toString()+")()")
