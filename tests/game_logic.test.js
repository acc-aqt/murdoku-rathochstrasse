const test = require("node:test");
const assert = require("node:assert/strict");
const logic = require("../murdoku/game_logic.js");

test("people stand on floor and seats, cats also on cat spots, nobody on blocked", () => {
  assert.equal(logic.canStand("floor", false), true);
  assert.equal(logic.canStand("seat", false), true);
  assert.equal(logic.canStand("cat", false), false);
  assert.equal(logic.canStand("cat", true), true);
  assert.equal(logic.canStand("blocked", true), false);
});

test("placing a character moves it and sends the previous occupant back", () => {
  const before = { Alex: "1-1", Ole: "2-2" };
  const after = logic.place(before, "Alex", "2-2");
  assert.deepEqual(after, { Alex: "2-2" });
  assert.deepEqual(before, { Alex: "1-1", Ole: "2-2" });
});

test("removing a character leaves the others", () => {
  assert.deepEqual(logic.remove({ Alex: "1-1", Ole: "2-2" }, "Alex"), { Ole: "2-2" });
});

test("characters sharing a row or a column are in conflict", () => {
  const placed = { Alex: "1-1", Ole: "1-5", Brin: "4-5", Sarah: "7-7" };
  assert.deepEqual(logic.conflicts(placed).sort(), ["Alex", "Brin", "Ole"]);
});

test("the case is solved only when everyone is placed correctly", () => {
  const solution = { Alex: "1-1", Ole: "2-2" };
  assert.equal(logic.isSolved({ Alex: "1-1" }, solution), false);
  assert.equal(logic.isSolved({ Alex: "1-1", Ole: "3-3" }, solution), false);
  assert.equal(logic.isSolved({ Alex: "1-1", Ole: "2-2" }, solution), true);
});

test("a character can be noted on several squares, and each note toggles off again", () => {
  const one = logic.toggleNote({}, "Sarah", "6-7");
  const two = logic.toggleNote(one, "Sarah", "6-9");
  assert.deepEqual(two, { Sarah: ["6-7", "6-9"] });
  assert.deepEqual(logic.toggleNote(two, "Sarah", "6-7"), { Sarah: ["6-9"] });
  assert.deepEqual(logic.toggleNote(two, "Ole", "6-7"), { Sarah: ["6-7", "6-9"], Ole: ["6-7"] });
});

test("toggling a mark adds it, and toggling again removes it", () => {
  assert.deepEqual(logic.toggleMark([], "1-1"), ["1-1"]);
  assert.deepEqual(logic.toggleMark(["1-1", "2-2"], "1-1"), ["2-2"]);
});

test("nine characters pencil their notes in three columns that fit inside a square", () => {
  assert.deepEqual(logic.noteOffset(0, 9), [-17, -17]);
  assert.deepEqual(logic.noteOffset(4, 9), [0, 0]);
  assert.deepEqual(logic.noteOffset(8, 9), [17, 17]);
});

test("eleven characters pencil their notes in four columns, no two on the same spot", () => {
  const offsets = Array.from({ length: 11 }, (_, slot) => logic.noteOffset(slot, 11));
  assert.equal(new Set(offsets.map(String)).size, 11);
  offsets.forEach(([dx, dy]) => {
    assert.ok(Math.abs(dx) <= 21 && Math.abs(dy) <= 17, `${dx}, ${dy}`);
  });
  assert.deepEqual(offsets[0].map(Math.round), [-20, -17]);
  assert.deepEqual(offsets[10].map(Math.round), [7, 17]);
});

test("thirteen characters pencil their notes in four rows that still fit inside a square", () => {
  const offsets = Array.from({ length: 13 }, (_, slot) => logic.noteOffset(slot, 13));
  assert.equal(new Set(offsets.map(String)).size, 13);
  offsets.forEach(([dx, dy]) => {
    assert.ok(Math.abs(dx) <= 21 && Math.abs(dy) <= 21, `${dx}, ${dy}`);
  });
});
