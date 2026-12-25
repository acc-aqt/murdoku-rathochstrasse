// Makes the printed plan playable: pick a character, click a square.
(() => {
  const SVG = "http://www.w3.org/2000/svg";
  const WELCOME =
    "Pick a character above, then click a square. Turn on Notes to mark every square a character could be on.";
  const NOTE_STEP = 17;

  const data = JSON.parse(document.getElementById("game-data").textContent);
  const secret = JSON.parse(atob(data.secret));
  const isCat = Object.fromEntries(data.cast.map((character) => [character.name, character.isCat]));
  const total = data.cast.length;
  const STORAGE_KEY = `murdoku-${data.puzzleId}`;

  const plan = document.getElementById("play-plan");
  const tokenLayer = plan.querySelector("#tokens");
  const markLayer = plan.querySelector("#marks");
  const noteLayer = plan.querySelector("#notes");
  const notesButton = document.getElementById("notes-mode");
  const message = document.getElementById("message");

  let state = load();
  let selected = null;
  let accusing = false;
  let noting = false;

  function freshState() {
    return { placed: {}, notes: {}, marks: [], struck: [], solved: false };
  }

  function cellExists(cell) {
    return plan.querySelector(`.cell[data-cell="${cell}"]`) !== null;
  }

  function load() {
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY)) || {};
      const placed = Object.entries(saved.placed || {}).filter(
        ([name, cell]) => name in isCat && cellExists(cell),
      );
      const notes = Object.entries(saved.notes || {})
        .filter(([name]) => name in isCat)
        .map(([name, cells]) => [name, cells.filter(cellExists)]);
      return {
        placed: Object.fromEntries(placed),
        notes: Object.fromEntries(notes),
        marks: (saved.marks || []).filter(cellExists),
        struck: (saved.struck || []).filter((name) => name in isCat),
        solved: saved.solved === true,
      };
    } catch {
      return freshState();
    }
  }

  function save() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    } catch {
      // Without storage the game still works; it just forgets on reload.
    }
  }

  function say(text) {
    message.textContent = text;
  }

  function centre(cell) {
    const box = plan.querySelector(`.cell[data-cell="${cell}"]`);
    const half = Number(box.getAttribute("width")) / 2;
    return [Number(box.getAttribute("x")) + half, Number(box.getAttribute("y")) + half];
  }

  function shape(tag, attributes) {
    const element = document.createElementNS(SVG, tag);
    Object.entries(attributes).forEach(([key, value]) => element.setAttribute(key, value));
    return element;
  }

  function drawTokens() {
    const clashing = MurdokuLogic.conflicts(state.placed);
    tokenLayer.replaceChildren();
    Object.entries(state.placed).forEach(([name, cell]) => {
      const [x, y] = centre(cell);
      tokenLayer.append(shape("use", { href: `#token-${name}`, x, y }));
      if (clashing.includes(name)) {
        tokenLayer.append(shape("circle", { cx: x, cy: y - 3, r: 24, class: "clash" }));
      }
    });
  }

  function drawMarks() {
    markLayer.replaceChildren();
    state.marks.forEach((cell) => {
      const [x, y] = centre(cell);
      const d = `M${x - 11} ${y - 12} L${x + 12} ${y + 11} M${x + 11} ${y - 11} L${x - 12} ${y + 12}`;
      markLayer.append(shape("path", { d, class: "cross" }));
    });
  }

  function drawNotes() {
    const occupied = Object.values(state.placed);
    noteLayer.replaceChildren();
    data.cast.forEach(({ name }, slot) => {
      if (name in state.placed) return;
      const dx = ((slot % 3) - 1) * NOTE_STEP;
      const dy = (Math.floor(slot / 3) - 1) * NOTE_STEP;
      (state.notes[name] || [])
        .filter((cell) => !occupied.includes(cell))
        .forEach((cell) => {
          const [x, y] = centre(cell);
          noteLayer.append(shape("use", { href: `#note-${name}`, x: x + dx, y: y + dy }));
        });
    });
  }

  function draw() {
    drawTokens();
    drawMarks();
    drawNotes();
    notesButton.setAttribute("aria-pressed", String(noting));
    const occupied = Object.values(state.placed);
    plan.querySelectorAll("[data-label]").forEach((label) => {
      label.style.visibility = occupied.includes(label.dataset.label) ? "hidden" : "";
    });
    document.querySelectorAll(".pick").forEach((button) => {
      button.classList.toggle("selected", button.dataset.name === selected);
      button.classList.toggle("placed", button.dataset.name in state.placed);
    });
    document.querySelectorAll(".statement").forEach((statement) => {
      statement.classList.toggle("struck", state.struck.includes(statement.dataset.name));
    });
    document.body.classList.toggle("solved", state.solved);
    document.body.classList.toggle("accusing", accusing);
  }

  function changed() {
    save();
    draw();
  }

  function clickCell(cell, kind) {
    if (state.solved) return;
    accusing = false;
    const occupant = Object.keys(state.placed).find((name) => state.placed[name] === cell);
    if (selected) {
      if (!MurdokuLogic.canStand(kind, isCat[selected])) {
        say(kind === "blocked" ? "Nobody can be there." : "Only a cat fits there.");
        return;
      }
      if (noting) {
        state.notes = MurdokuLogic.toggleNote(state.notes, selected, cell);
        say(`Keep clicking: mark every square ${selected} could be on.`);
        changed();
        return;
      }
      state.placed = MurdokuLogic.place(state.placed, selected, cell);
      state.marks = state.marks.filter((mark) => mark !== cell);
      selected = null;
      const count = Object.keys(state.placed).length;
      say(count === total ? "Everyone is on the plan. Press Check!" : `${count} of ${total} placed.`);
    } else if (occupant) {
      state.placed = MurdokuLogic.remove(state.placed, occupant);
      selected = occupant;
      say(`Picked up ${occupant}. Click a square to put ${occupant} down.`);
    } else if (kind !== "blocked") {
      state.marks = MurdokuLogic.toggleMark(state.marks, cell);
    }
    changed();
  }

  function accuse(name) {
    if (name === data.victim) {
      say(`${name} is the one lying there! Who was alone with ${name}?`);
    } else if (name === secret.culprit) {
      accusing = false;
      state.solved = true;
      say(`Yes, it was ${name}! Case closed. Read on below.`);
      changed();
      document.getElementById("solution").scrollIntoView({ behavior: "smooth" });
    } else {
      say(`${name} has an alibi: ${name} was not alone in a room with ${data.victim}. Try again.`);
    }
  }

  function pickPrompt(name) {
    return noting
      ? `Where could ${name} be? Click every possible square.`
      : `Where was ${name}? Click a square.`;
  }

  function toggleNoting() {
    if (state.solved) return;
    noting = !noting;
    if (selected) say(pickPrompt(selected));
    else say(noting ? "Notes on: pick a character, then click every square they could be on." : WELCOME);
    draw();
  }

  function clickPick(name) {
    if (state.solved) return;
    if (accusing) {
      accuse(name);
      return;
    }
    selected = selected === name ? null : name;
    say(selected ? pickPrompt(name) : WELCOME);
    draw();
  }

  function check() {
    if (state.solved) return;
    const count = Object.keys(state.placed).length;
    accusing = false;
    if (count < total) {
      say(`${count} of ${total} placed. Put everyone on the plan first.`);
    } else if (MurdokuLogic.conflicts(state.placed).length) {
      say("Some characters share a row or a column. Look for the red rings.");
    } else if (MurdokuLogic.isSolved(state.placed, secret.solution)) {
      accusing = true;
      selected = null;
      say("Everyone is where they really were! So who did it? Click the culprit above.");
    } else {
      say(`Not quite: a statement does not hold yet, or nobody was alone in a room with ${data.victim}.`);
    }
    draw();
  }

  function hasProgress() {
    const noted = Object.values(state.notes).flat().length;
    return Object.keys(state.placed).length + noted + state.marks.length + state.struck.length > 0;
  }

  function startOver() {
    if (!state.solved && hasProgress() && !confirm("Clear the whole plan and start over?")) return;
    state = freshState();
    selected = null;
    accusing = false;
    say(WELCOME);
    changed();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function toggleStruck(name) {
    state.struck = MurdokuLogic.toggleMark(state.struck, name);
    changed();
  }

  plan.querySelectorAll(".cell").forEach((cell) => {
    cell.addEventListener("click", () => clickCell(cell.dataset.cell, cell.dataset.kind));
  });
  document.querySelectorAll(".pick").forEach((button) => {
    button.addEventListener("click", () => clickPick(button.dataset.name));
  });
  document.querySelectorAll(".statement").forEach((statement) => {
    statement.addEventListener("click", () => toggleStruck(statement.dataset.name));
  });
  document.getElementById("check").addEventListener("click", check);
  notesButton.addEventListener("click", toggleNoting);
  document.querySelectorAll(".start-over").forEach((button) => {
    button.addEventListener("click", startOver);
  });

  say(state.solved ? "Case closed. Scroll down for the solution." : WELCOME);
  draw();
})();
