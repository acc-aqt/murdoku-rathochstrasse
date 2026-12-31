// The rules of the game board, free of any page. Cells are "row-column" strings.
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

  function toggleMark(marks, cell) {
    return marks.includes(cell) ? marks.filter((mark) => mark !== cell) : [...marks, cell];
  }

  function toggleNote(notes, name, cell) {
    return { ...notes, [name]: toggleMark(notes[name] || [], cell) };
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

  return { canStand, remove, place, conflicts, isSolved, toggleMark, toggleNote, noteOffset };
})();

if (typeof module !== "undefined") module.exports = MurdokuLogic;
