const assert = require("node:assert/strict"),
  fs = require("node:fs");
const src = fs
  .readFileSync("index.html", "utf8")
  .split("<script>")[1]
  .split("let elapsed")[0];
function test() {
  world = fresh(2312, 1, "Amber");
  const c = at(22),
    d = city(132, 0, "Fort", 133);
  world.cities.push(d);
  assert.equal(route(22, 132), 18);
  assert.equal(route(132, 22), 18);
  assert.equal(route(22, 77), 10);
  assert.equal(rates(d)[0], 85);
  const start = stock(c),
    o = offer();
  assert.equal(sell(c), "");
  assert.equal(stock(c)[o.r], start[o.r] - 250);
  assert.equal(lord(c).gold, start[4] + o.price);
  assert(sell(d));
  world.h = 12;
  assert.equal(sell(d), "");
  assert(ship(c, 22, 0));
  assert(ship(c, 77, 0));
  let initial = c.r[0] + d.r[0];
  assert.equal(ship(c, d.id, 0), "");
  assert(ship(c, d.id, 1));
  assert.equal(c.r[0] + d.r[0] + 200, initial);
  for (let i = 0; i < 8; i++) deliver();
  assert.equal(world.cargo[0].eta, 1);
  world = JSON.parse(JSON.stringify(world));
  validate(world);
  deliver();
  assert.equal(at(22).r[0] + at(132).r[0], initial);
  assert.equal(world.cargo.length, 0);
  at(132).r[1] = 1000;
  assert.equal(ship(at(22), 132, 1), "");
  for (let i = 0; i < 15; i++) deliver();
  assert.equal(world.cargo[0].eta, 0);
  at(132).r[1] = 800;
  deliver();
  deliver();
  assert.equal(at(132).r[1], 1000);
  assert.equal(world.cargo.length, 0);
  let iron = at(22).r[2];
  assert.equal(ship(at(22), 132, 2), "");
  at(132).owner = 1;
  for (let i = 0; i < 18; i++) deliver();
  assert.equal(at(22).r[2], iron);
  assert.equal(world.cargo.length, 0);
  for (let seed of [3, 4]) {
    world = fresh(seed, 0, "A");
    for (let i = 0; i < 100; i++) tick();
    const fort = cities(1)[1];
    assert(fort && level(fort, 13));
    assert.equal(coast(fort.id), seed === 3 ? 1 : 0);
    assert.equal(lord(fort).sold !== undefined, seed === 4);
  }
  // Isolate simultaneous claim resolution and intercontinental troop return.
  world = fresh(7, 0, "A");
  const a = at(22),
    b = at(77);
  for (const base of [a, b]) {
    base.army = [5, 0, 0, 0, 1];
    assert.equal(send(base, 151, 5, base.army), "");
  }
  const settle = world.missions.splice(0);
  settle.forEach(resolve);
  assert.equal(world.cities.filter((c) => c.id === 151).length, 1);
  assert.equal(world.missions.length, 1);
  resolve(world.missions.shift());
  assert.deepEqual(b.army, [5, 0, 0, 0, 1]);
  assert.deepEqual(stock(b), [700, 650, 450, 550, 500]);
  const outpost = at(151);
  outpost.army = [20, 0, 0, 0, 0];
  assert.equal(send(outpost, 155, 0, outpost.army), "");
  resolve(world.missions.shift());
  assert(world.cleared.includes(155));
  resolve(world.missions.shift());
  assert(power(outpost.army) > 0);
  assert(send(outpost, 155, 0, outpost.army));
  validate(world);
  console.log(
    "PASS ferry, bonuses, fair, conservation, reload, overflow, return, AI",
  );
}
eval(src + ";(" + test.toString() + ")()");
