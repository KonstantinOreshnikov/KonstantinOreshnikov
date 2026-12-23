const assert = require("node:assert/strict");
const fs = require("node:fs");
const source = fs
  .readFileSync("index.html", "utf8")
  .split("<script>")[1]
  .split("let elapsed")[0];
function campaigns() {
  function run(seed, reload, mode) {
    world = fresh(seed, mode, "Amber");
    const home = () => at(22);
    const wait = (n) => {
      for (let i = 0; i < n && !world.end; i++) {
        tick();
        validate(world);
        for (let c of world.cities) assert(c.r.every((x) => x <= cap(c)));
        if (reload) world = JSON.parse(JSON.stringify(world));
      }
    };
    let c = home(),
      pos = options(c, 1)[0].i,
      initial = rates(c),
      delta = forecast(c, pos, 1);
    assert(recruit(c, 0, 1));
    assert(enqueue(c, 220, 1));
    assert(enqueue(c, -1, 2));
    assert(send(c, 24, 0, [1, 0, 0, 0, 0]));
    assert(send(c, 24, 0, zeros()));
    assert.equal(enqueue(c, pos, 1), "");
    let paid = stock(c);
    assert(enqueue(c, pos, 1));
    assert.deepEqual(stock(c), paid);
    for (let t of [2, 3, 4, 12, 11])
      assert.equal(
        enqueue(
          c,
          c.cells.findIndex((x, i) => !x && !c.q.some((j) => j.i === i)),
          t,
        ),
        "",
      );
    assert(enqueue(c, 220, 0));
    wait(1);
    assert.deepEqual(
      rates(home()),
      initial.map((x, i) => x + delta[i]),
    );
    wait(6);
    assert(recruit(home(), 4, 1));
    assert.equal(recruit(home(), 0, 10), "");
    assert(send(home(), 77, 4, home().army));
    assert(send(home(), 22, 2, home().army));
    assert(send(home(), 31, 5, home().army));
    assert(send(home(), 77, 1, home().army));
    assert.equal(send(home(), 24, 0, home().army), "");
    assert.equal(power(home().army), 0);
    wait(3);
    assert.equal(
      enqueue(
        home(),
        home().cells.findIndex((x) => !x),
        14,
      ),
      "",
    );
    assert.equal(send(home(), 45, 0, home().army), "");
    wait(7);
    assert.equal(world.players[0].fame >= 40, true);
    assert.equal(recruit(home(), 4, 1), "");
    assert.equal(send(home(), 31, 5, [1, 0, 0, 0, 1]), "");
    wait(5);
    assert.equal(cities(0).length, 2);
    assert(!empty(31));
    for (let i = 0; i < 5; i++) {
      assert.equal(recruit(home(), 0, 8), "");
      wait(4);
    }
    assert.equal(recruit(home(), 4, 1), "");
    assert.equal(recruit(home(), 3, 2), "");
    assert.equal(send(home(), 77, 4, home().army), "");
    wait(15);
    assert.equal(world.end, "Победа");
    assert.equal(world.players[1].probed, mode ? 31 : undefined);
    return JSON.stringify(world);
  }
  for (const mode of [0, 1, 2])
    for (let i = 1; i <= 10; i++) {
      assert.equal(run(i, false, mode), run(i, true, mode));
      let win = world.h;
      world = fresh(i, mode, "Amber");
      while (world.h < 150 && !world.end) {
        tick();
        validate(world);
      }
      assert.equal(world.end, mode ? "Поражение" : "");
      assert(world.players[1].expanded);
      console.log(mode, "seed", i, "win", win, mode ? "loss" : "still peaceful at", world.h);
    }
}
eval(source + ";(" + campaigns.toString() + ")()");
