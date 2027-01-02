// The rules of the game board, free of any page. Cells are "row-column" strings.
// A game is { placed, notes, marks, struck, solved, selected, noting }; a puzzle is
// { isCat, solution, culprit, victim }. Every turn takes a game and returns the next
// one as { game, say }, where say is a message key with its values, or absent.
const MurdokuLogic = (() => {
  const NOTE_STEP = 17;
  const NOTE_SPAN = 41;

  function canStand(kind, isCat) {
    if (kind === "blocked") return false;
    return kind !== "cat" || isCat;
  }

  function remove(placed, name) {
    const rest = { ...placed };
    delete rest[name];
    return rest;
  }

  function place(placed, name, cell) {
    const others = Object.entries(placed).filter(
      ([other, where]) => other !== name && where !== cell,
    );
    return { ...Object.fromEntries(others), [name]: cell };
  }

  function conflicts(placed) {
    const entries = Object.entries(placed).map(([name, cell]) => [name, ...cell.split("-")]);
    return entries
      .filter(([name, row, col]) =>
        entries.some(([other, r, c]) => other !== name && (r === row || c === col)),
      )
      .map(([name]) => name);
  }

  function isSolved(placed, solution) {
    return Object.keys(solution).every((name) => placed[name] === solution[name]);
  }

  function toggle(list, item) {
    return list.includes(item) ? list.filter((other) => other !== item) : [...list, item];
  }

  function fresh() {
    return {
      placed: {},
      notes: {},
      marks: [],
      struck: [],
      solved: false,
      selected: null,
      noting: false,
    };
  }

  // A saved game comes back without the names and squares the puzzle no longer has.
  function restore(saved, puzzle, cellExists) {
    const known = (name) => name in puzzle.isCat;
    try {
      const { placed = {}, notes = {}, marks = [], struck = [], solved } = saved || {};
      return {
        ...fresh(),
        placed: Object.fromEntries(
          Object.entries(placed).filter(([name, cell]) => known(name) && cellExists(cell)),
        ),
        notes: Object.fromEntries(
          Object.entries(notes)
            .filter(([name]) => known(name))
            .map(([name, cells]) => [name, cells.filter(cellExists)]),
        ),
        marks: marks.filter(cellExists),
        struck: struck.filter(known),
        solved: solved === true,
      };
    } catch {
      return fresh();
    }
  }

  function toSave({ placed, notes, marks, struck, solved }) {
    return { placed, notes, marks, struck, solved };
  }

  function hasProgress(game) {
    const noted = Object.values(game.notes).flat().length;
    return Object.keys(game.placed).length + noted + game.marks.length + game.struck.length > 0;
  }

  function askWhere(game) {
    return [game.noting ? "whereNote" : "wherePlace", { name: game.selected }];
  }

  function putDown(game, cell, kind, puzzle) {
    const name = game.selected;
    if (!canStand(kind, puzzle.isCat[name])) {
      return { game, say: [kind === "blocked" ? "blocked" : "catsOnly", {}] };
    }
    if (game.noting) {
      const notes = { ...game.notes, [name]: toggle(game.notes[name] || [], cell) };
      return { game: { ...game, notes }, say: ["keepNoting", { name }] };
    }
    const placed = place(game.placed, name, cell);
    const marks = game.marks.filter((mark) => mark !== cell);
    const count = Object.keys(placed).length;
    const total = Object.keys(puzzle.isCat).length;
    return {
      game: { ...game, placed, marks, selected: null },
      say: [count === total ? "allPlaced" : "placedCount", { count, total }],
    };
  }

  function click(game, cell, kind, puzzle) {
    if (game.solved) return { game };
    if (game.selected) return putDown(game, cell, kind, puzzle);
    const occupant = Object.keys(game.placed).find((name) => game.placed[name] === cell);
    if (occupant) {
      return {
        game: { ...game, placed: remove(game.placed, occupant), selected: occupant },
        say: ["pickedUp", { name: occupant }],
      };
    }
    if (kind === "blocked") return { game };
    return { game: { ...game, marks: toggle(game.marks, cell) } };
  }

  function pick(game, name) {
    if (game.solved) return { game };
    const next = { ...game, selected: game.selected === name ? null : name };
    return { game: next, say: next.selected ? askWhere(next) : ["welcome", {}] };
  }

  function toggleNotes(game) {
    if (game.solved) return { game };
    const next = { ...game, noting: !game.noting };
    if (next.selected) return { game: next, say: askWhere(next) };
    return { game: next, say: [next.noting ? "notesOn" : "welcome", {}] };
  }

  function strike(game, name) {
    return { game: { ...game, struck: toggle(game.struck, name) } };
  }

  function check(game, puzzle) {
    if (game.solved) return { game };
    if (isSolved(game.placed, puzzle.solution)) {
      return {
        game: { ...game, solved: true, selected: null },
        say: ["solved", { name: puzzle.culprit }],
      };
    }
    const count = Object.keys(game.placed).length;
    const total = Object.keys(puzzle.isCat).length;
    if (count < total) return { game, say: ["placeFirst", { count, total }] };
    if (conflicts(game.placed).length) return { game, say: ["clash", {}] };
    return { game, say: ["notQuite", { victim: puzzle.victim }] };
  }

  function startOver(game) {
    return { game: { ...fresh(), noting: game.noting }, say: ["welcome", {}] };
  }

  // Where a character's note badge sits in a square, from the square's centre: every
  // character has a slot of its own, in as many columns as it takes to fit the cast.
  function noteOffset(slot, total) {
    const columns = Math.ceil(Math.sqrt(total));
    const rows = Math.ceil(total / columns);
    const step = Math.min(NOTE_STEP, NOTE_SPAN / (columns - 1));
    const rise = Math.min(NOTE_STEP, NOTE_SPAN / Math.max(rows - 1, 1));
    const dx = ((slot % columns) - (columns - 1) / 2) * step;
    const dy = (Math.floor(slot / columns) - (rows - 1) / 2) * rise;
    return [dx, dy];
  }

  return {
    fresh,
    restore,
    toSave,
    hasProgress,
    click,
    pick,
    toggleNotes,
    strike,
    check,
    startOver,
    conflicts,
    noteOffset,
  };
})();

if (typeof module !== "undefined") module.exports = MurdokuLogic;
