// The rules of the game board, free of any page. Cells are "row-column" strings.
const MurdokuLogic = (() => {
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

  return { canStand, remove, place, conflicts, isSolved, toggleMark, toggleNote };
})();

if (typeof module !== "undefined") module.exports = MurdokuLogic;
