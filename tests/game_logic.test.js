const test = require("node:test");
const assert = require("node:assert/strict");
const logic = require("../murdoku/game_logic.js");

const puzzle = {
  isCat: { Alex: false, Ole: false, Mau: true },
  solution: { Alex: "1-1", Ole: "2-2", Mau: "3-3" },
  culprit: "Ole",
  victim: "Brin",
};

function game(changes = {}) {
  return { ...logic.fresh(), ...changes };
}

test("a fresh game is empty, with nobody selected and notes off", () => {
  assert.deepEqual(logic.fresh(), {
    placed: {},
    notes: {},
    marks: [],
    struck: [],
    solved: false,
    selected: null,
    noting: false,
  });
});

test("picking a character asks where it was, and picking it again lets go", () => {
  const picked = logic.pick(game(), "Alex");
  assert.equal(picked.game.selected, "Alex");
  assert.deepEqual(picked.say, ["wherePlace", { name: "Alex" }]);
  const dropped = logic.pick(picked.game, "Alex");
  assert.equal(dropped.game.selected, null);
  assert.deepEqual(dropped.say, ["welcome", {}]);
});

test("picking a character in notes mode asks where it could be", () => {
  const picked = logic.pick(game({ noting: true }), "Alex");
  assert.deepEqual(picked.say, ["whereNote", { name: "Alex" }]);
});

test("turning notes on and off says what to do next", () => {
  const on = logic.toggleNotes(game());
  assert.equal(on.game.noting, true);
  assert.deepEqual(on.say, ["notesOn", {}]);
  const off = logic.toggleNotes(on.game);
  assert.equal(off.game.noting, false);
  assert.deepEqual(off.say, ["welcome", {}]);
});

test("turning notes on or off with a character in hand asks about that character", () => {
  const on = logic.toggleNotes(game({ selected: "Ole" }));
  assert.deepEqual(on.say, ["whereNote", { name: "Ole" }]);
  assert.deepEqual(logic.toggleNotes(on.game).say, ["wherePlace", { name: "Ole" }]);
});

test("clicking a square puts the selected character down and counts the placed", () => {
  const before = game({ selected: "Alex" });
  const after = logic.click(before, "1-1", "floor", puzzle);
  assert.deepEqual(after.game.placed, { Alex: "1-1" });
  assert.equal(after.game.selected, null);
  assert.deepEqual(after.say, ["placedCount", { count: 1, total: 3 }]);
  assert.deepEqual(before, game({ selected: "Alex" }));
});

test("placing the last character says everyone is on the plan", () => {
  const before = game({ placed: { Alex: "1-1", Ole: "2-2" }, selected: "Mau" });
  const after = logic.click(before, "3-3", "cat", puzzle);
  assert.deepEqual(after.say, ["allPlaced", { count: 3, total: 3 }]);
});

test("placing a character moves it and sends the previous occupant back", () => {
  const before = game({ placed: { Alex: "1-1", Ole: "2-2" }, selected: "Alex" });
  const after = logic.click(before, "2-2", "seat", puzzle);
  assert.deepEqual(after.game.placed, { Alex: "2-2" });
  assert.deepEqual(after.say, ["placedCount", { count: 1, total: 3 }]);
});

test("placing a character clears the mark on that square", () => {
  const before = game({ marks: ["1-1", "4-4"], selected: "Alex" });
  assert.deepEqual(logic.click(before, "1-1", "floor", puzzle).game.marks, ["4-4"]);
});

test("nobody stands on a blocked square, and only a cat on a cat spot", () => {
  const person = game({ selected: "Alex" });
  const blocked = logic.click(person, "5-5", "blocked", puzzle);
  assert.deepEqual(blocked.game, person);
  assert.deepEqual(blocked.say, ["blocked", {}]);
  const catSpot = logic.click(person, "3-3", "cat", puzzle);
  assert.deepEqual(catSpot.game, person);
  assert.deepEqual(catSpot.say, ["catsOnly", {}]);
  const cat = logic.click(game({ selected: "Mau" }), "5-5", "blocked", puzzle);
  assert.deepEqual(cat.say, ["blocked", {}]);
});

test("clicking a character on the plan picks it up", () => {
  const before = game({ placed: { Alex: "1-1", Ole: "2-2" } });
  const after = logic.click(before, "1-1", "floor", puzzle);
  assert.deepEqual(after.game.placed, { Ole: "2-2" });
  assert.equal(after.game.selected, "Alex");
  assert.deepEqual(after.say, ["pickedUp", { name: "Alex" }]);
});

test("clicking an empty square with nobody selected toggles a mark, silently", () => {
  const marked = logic.click(game(), "1-1", "cat", puzzle);
  assert.deepEqual(marked.game.marks, ["1-1"]);
  assert.equal(marked.say, undefined);
  assert.deepEqual(logic.click(marked.game, "1-1", "cat", puzzle).game.marks, []);
});

test("a blocked square takes no mark", () => {
  const after = logic.click(game(), "5-5", "blocked", puzzle);
  assert.deepEqual(after.game, game());
  assert.equal(after.say, undefined);
});

test("in notes mode a character is noted on several squares and stays selected", () => {
  const one = logic.click(game({ selected: "Alex", noting: true }), "6-7", "floor", puzzle);
  assert.deepEqual(one.say, ["keepNoting", { name: "Alex" }]);
  assert.equal(one.game.selected, "Alex");
  assert.deepEqual(one.game.placed, {});
  const two = logic.click(one.game, "6-9", "floor", puzzle);
  assert.deepEqual(two.game.notes, { Alex: ["6-7", "6-9"] });
  assert.deepEqual(logic.click(two.game, "6-7", "floor", puzzle).game.notes, { Alex: ["6-9"] });
});

test("notes mode refuses squares the character cannot stand on", () => {
  const before = game({ selected: "Alex", noting: true });
  const after = logic.click(before, "3-3", "cat", puzzle);
  assert.deepEqual(after.game, before);
  assert.deepEqual(after.say, ["catsOnly", {}]);
});

test("once the case is solved, clicks, picks and notes change nothing and say nothing", () => {
  const solved = game({ placed: puzzle.solution, solved: true });
  [
    logic.click(solved, "1-1", "floor", puzzle),
    logic.click(solved, "4-4", "floor", puzzle),
    logic.pick(solved, "Alex"),
    logic.toggleNotes(solved),
    logic.check(solved, puzzle),
  ].forEach((turn) => {
    assert.deepEqual(turn.game, solved);
    assert.equal(turn.say, undefined);
  });
});

test("checking the right plan closes the case and names the culprit", () => {
  const before = game({ placed: puzzle.solution, selected: "Alex" });
  const after = logic.check(before, puzzle);
  assert.equal(after.game.solved, true);
  assert.equal(after.game.selected, null);
  assert.deepEqual(after.say, ["solved", { name: "Ole" }]);
});

test("checking before everyone is placed asks to place everyone first, clash or not", () => {
  const after = logic.check(game({ placed: { Alex: "1-1", Ole: "1-2" } }), puzzle);
  assert.equal(after.game.solved, false);
  assert.deepEqual(after.say, ["placeFirst", { count: 2, total: 3 }]);
});

test("checking a full plan with a shared row or column points at the clash", () => {
  const after = logic.check(game({ placed: { Alex: "1-1", Ole: "1-2", Mau: "3-3" } }), puzzle);
  assert.deepEqual(after.say, ["clash", {}]);
});

test("checking a full plan without clashes that is still wrong says not quite", () => {
  const after = logic.check(game({ placed: { Alex: "1-2", Ole: "2-1", Mau: "3-3" } }), puzzle);
  assert.equal(after.game.solved, false);
  assert.deepEqual(after.say, ["notQuite", { victim: "Brin" }]);
});

test("striking a statement toggles it, silently, even once the case is solved", () => {
  const struck = logic.strike(game({ solved: true }), "Alex");
  assert.deepEqual(struck.game.struck, ["Alex"]);
  assert.equal(struck.say, undefined);
  assert.deepEqual(logic.strike(struck.game, "Alex").game.struck, []);
});

test("starting over empties the plan but keeps notes mode", () => {
  const before = game({
    placed: { Alex: "1-1" },
    notes: { Ole: ["2-2"] },
    marks: ["4-4"],
    struck: ["Alex"],
    solved: true,
    selected: "Ole",
    noting: true,
  });
  const after = logic.startOver(before);
  assert.deepEqual(after.game, game({ noting: true }));
  assert.deepEqual(after.say, ["welcome", {}]);
});

test("a game has progress once anything is placed, noted, marked or struck", () => {
  assert.equal(logic.hasProgress(game()), false);
  assert.equal(logic.hasProgress(game({ selected: "Alex", noting: true })), false);
  assert.equal(logic.hasProgress(game({ notes: { Alex: [] } })), false);
  assert.equal(logic.hasProgress(game({ placed: { Alex: "1-1" } })), true);
  assert.equal(logic.hasProgress(game({ notes: { Alex: ["1-1"] } })), true);
  assert.equal(logic.hasProgress(game({ marks: ["1-1"] })), true);
  assert.equal(logic.hasProgress(game({ struck: ["Alex"] })), true);
});

test("only the plan is kept when saving, not the selection or notes mode", () => {
  const kept = logic.toSave(game({ placed: { Alex: "1-1" }, selected: "Ole", noting: true }));
  assert.deepEqual(kept, {
    placed: { Alex: "1-1" },
    notes: {},
    marks: [],
    struck: [],
    solved: false,
  });
});

test("restoring drops names and squares the puzzle no longer has", () => {
  const cellExists = (cell) => cell !== "9-9";
  const saved = {
    placed: { Alex: "1-1", Ole: "9-9", Gone: "2-2" },
    notes: { Alex: ["1-2", "9-9"], Gone: ["1-1"] },
    marks: ["4-4", "9-9"],
    struck: ["Ole", "Gone"],
    solved: true,
    selected: "Alex",
    noting: true,
  };
  assert.deepEqual(logic.restore(saved, puzzle, cellExists), {
    placed: { Alex: "1-1" },
    notes: { Alex: ["1-2"] },
    marks: ["4-4"],
    struck: ["Ole"],
    solved: true,
    selected: null,
    noting: false,
  });
});

test("restoring nothing, half a save or a broken save gives a game that works", () => {
  const anywhere = () => true;
  assert.deepEqual(logic.restore(null, puzzle, anywhere), logic.fresh());
  assert.deepEqual(logic.restore({ marks: ["1-1"], solved: "yes" }, puzzle, anywhere), game({ marks: ["1-1"] }));
  assert.deepEqual(logic.restore({ notes: { Alex: 7 }, marks: ["1-1"] }, puzzle, anywhere), logic.fresh());
});

test("characters sharing a row or a column are in conflict", () => {
  const placed = { Alex: "1-1", Ole: "1-5", Brin: "4-5", Sarah: "7-7" };
  assert.deepEqual(logic.conflicts(placed).sort(), ["Alex", "Brin", "Ole"]);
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
