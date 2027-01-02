// Makes the printed plan playable: pick a character, click a square.
(() => {
  const SVG = "http://www.w3.org/2000/svg";
  const LANGUAGE_KEY = "murdoku-language";
  const CASE_KEY = "murdoku-case";
  const page = JSON.parse(document.getElementById("game-data").textContent);
  let language = startingLanguage();

  function startingLanguage() {
    let saved = null;
    try {
      saved = localStorage.getItem(LANGUAGE_KEY);
    } catch {
      // Without storage the language follows the browser.
    }
    if (saved in page.messages) return saved;
    return Object.keys(page.messages).find((code) => navigator.language.startsWith(code)) ?? "en";
  }

  function text(key, values = {}) {
    return page.messages[language][key].replace(/\{(\w+)\}/g, (_, name) => values[name]);
  }

  function remember(key, value) {
    try {
      localStorage.setItem(key, value);
    } catch {
      // Without storage the game still works; it just forgets on reload.
    }
  }

  // One case on the page: its own plan, tray, statements and saved progress.
  function play(root, data) {
    const puzzle = {
      ...JSON.parse(atob(data.secret)),
      isCat: Object.fromEntries(data.cast.map((character) => [character.name, character.isCat])),
      victim: data.victim,
    };
    const total = data.cast.length;
    const STORAGE_KEY = `murdoku-${data.puzzleId}`;

    const plan = root.querySelector(".play-plan");
    const tokenLayer = plan.querySelector(".tokens");
    const markLayer = plan.querySelector(".marks");
    const noteLayer = plan.querySelector(".notes");
    const notesButton = root.querySelector(".notes-mode");
    const message = root.querySelector(".message");

    let game = MurdokuLogic.restore(stored(), puzzle, cellExists);
    let kept = JSON.stringify(MurdokuLogic.toSave(game));
    let said = ["welcome", {}];

    function cellExists(cell) {
      return plan.querySelector(`.cell[data-cell="${cell}"]`) !== null;
    }

    function stored() {
      try {
        return JSON.parse(localStorage.getItem(STORAGE_KEY));
      } catch {
        return null;
      }
    }

    function save() {
      const keep = JSON.stringify(MurdokuLogic.toSave(game));
      if (keep === kept) return;
      kept = keep;
      remember(STORAGE_KEY, keep);
    }

    function say(key, values = {}) {
      said = [key, values];
      message.textContent = text(key, values);
    }

    function retell() {
      say(...said);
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
      const clashing = MurdokuLogic.conflicts(game.placed);
      tokenLayer.replaceChildren();
      Object.entries(game.placed).forEach(([name, cell]) => {
        const [x, y] = centre(cell);
        tokenLayer.append(shape("use", { href: `#token-${data.key}-${name}`, x, y }));
        if (clashing.includes(name)) {
          tokenLayer.append(shape("circle", { cx: x, cy: y - 3, r: 24, class: "clash" }));
        }
      });
    }

    function drawMarks() {
      markLayer.replaceChildren();
      game.marks.forEach((cell) => {
        const [x, y] = centre(cell);
        const d = `M${x - 11} ${y - 12} L${x + 12} ${y + 11} M${x + 11} ${y - 11} L${x - 12} ${y + 12}`;
        markLayer.append(shape("path", { d, class: "cross" }));
      });
    }

    function drawNotes() {
      const occupied = Object.values(game.placed);
      noteLayer.replaceChildren();
      data.cast.forEach(({ name }, slot) => {
        if (name in game.placed) return;
        const [dx, dy] = MurdokuLogic.noteOffset(slot, total);
        (game.notes[name] || [])
          .filter((cell) => !occupied.includes(cell))
          .forEach((cell) => {
            const [x, y] = centre(cell);
            noteLayer.append(shape("use", { href: `#note-${data.key}-${name}`, x: x + dx, y: y + dy }));
          });
      });
    }

    function draw() {
      drawTokens();
      drawMarks();
      drawNotes();
      notesButton.setAttribute("aria-pressed", String(game.noting));
      const occupied = Object.values(game.placed);
      plan.querySelectorAll("[data-label]").forEach((label) => {
        label.style.visibility = occupied.includes(label.dataset.label) ? "hidden" : "";
      });
      root.querySelectorAll(".pick").forEach((button) => {
        button.classList.toggle("selected", button.dataset.name === game.selected);
        button.classList.toggle("placed", button.dataset.name in game.placed);
      });
      root.querySelectorAll(".statement").forEach((statement) => {
        statement.classList.toggle("struck", game.struck.includes(statement.dataset.name));
      });
      root.classList.toggle("solved", game.solved);
    }

    function take(turn) {
      game = turn.game;
      if (turn.say) say(...turn.say);
      save();
      draw();
    }

    function check() {
      const wasSolved = game.solved;
      take(MurdokuLogic.check(game, puzzle));
      if (game.solved && !wasSolved) {
        root.querySelector(".solution").scrollIntoView({ behavior: "smooth" });
      }
    }

    function startOver() {
      const asks = !game.solved && MurdokuLogic.hasProgress(game);
      if (asks && !confirm(text("confirmClear"))) return;
      take(MurdokuLogic.startOver(game));
      window.scrollTo({ top: 0, behavior: "smooth" });
    }

    plan.querySelectorAll(".cell").forEach((cell) => {
      cell.addEventListener("click", () => {
        take(MurdokuLogic.click(game, cell.dataset.cell, cell.dataset.kind, puzzle));
      });
    });
    root.querySelectorAll(".pick").forEach((button) => {
      button.addEventListener("click", () => take(MurdokuLogic.pick(game, button.dataset.name)));
    });
    root.querySelectorAll(".statement").forEach((statement) => {
      statement.addEventListener("click", () => take(MurdokuLogic.strike(game, statement.dataset.name)));
    });
    root.querySelector(".check").addEventListener("click", check);
    notesButton.addEventListener("click", () => take(MurdokuLogic.toggleNotes(game)));
    root.querySelectorAll(".start-over").forEach((button) => {
      button.addEventListener("click", startOver);
    });

    if (game.solved) say("closed");
    draw();
    return { retell };
  }

  const roots = [...document.querySelectorAll(".case")];
  const games = roots.map((root) =>
    play(root, page.cases.find((data) => data.key === root.dataset.case)),
  );

  function showLanguage() {
    document.documentElement.lang = language;
    document.title = page.title[language];
    document.querySelectorAll(".language").forEach((button) => {
      button.setAttribute("aria-pressed", String(button.dataset.language === language));
    });
    games.forEach((game) => game.retell());
  }

  function showCase(key) {
    roots.forEach((root) => root.classList.toggle("active", root.dataset.case === key));
    document.querySelectorAll(".case-pick").forEach((button) => {
      button.setAttribute("aria-pressed", String(button.dataset.case === key));
    });
  }

  function startingCase() {
    let saved = null;
    try {
      saved = localStorage.getItem(CASE_KEY);
    } catch {
      // Without storage the page opens on the first case.
    }
    return roots.some((root) => root.dataset.case === saved) ? saved : roots[0].dataset.case;
  }

  document.querySelectorAll(".language").forEach((button) => {
    button.addEventListener("click", () => {
      language = button.dataset.language;
      remember(LANGUAGE_KEY, language);
      showLanguage();
    });
  });
  document.querySelectorAll(".case-pick").forEach((button) => {
    button.addEventListener("click", () => {
      remember(CASE_KEY, button.dataset.case);
      showCase(button.dataset.case);
      window.scrollTo({ top: 0 });
    });
  });

  showCase(startingCase());
  showLanguage();
})();
