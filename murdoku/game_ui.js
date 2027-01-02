// Makes the printed plan playable: pick a character, click a square.
(() => {
  const SVG = "http://www.w3.org/2000/svg";
  const LANGUAGE_KEY = "murdoku-language";
  const CASE_KEY = "murdoku-case";
  const MESSAGES = {
    en: {
      welcome:
        "Pick a character above, then click a square. Turn on Notes to mark every square a character could be on.",
      blocked: "Nobody can be there.",
      catsOnly: "Only a cat fits there.",
      keepNoting: "Keep clicking: mark every square {name} could be on.",
      allPlaced: "Everyone is on the plan. Press Check!",
      placedCount: "{count} of {total} placed.",
      pickedUp: "Picked up {name}. Click a square to put {name} down.",
      solved: "Everyone is where they really were, so it was {name}! Case closed. Read on below.",
      wherePlace: "Where was {name}? Click a square.",
      whereNote: "Where could {name} be? Click every possible square.",
      notesOn: "Notes on: pick a character, then click every square they could be on.",
      placeFirst: "{count} of {total} placed. Put everyone on the plan first.",
      clash: "Some characters share a row or a column. Look for the red rings.",
      notQuite: "Not quite: a statement does not hold yet, or nobody was alone in a room with {victim}.",
      confirmClear: "Clear the whole plan and start over?",
      closed: "Case closed. Scroll down for the solution.",
    },
    de: {
      welcome:
        "Wähle oben eine Figur, dann klicke auf ein Feld. Schalte Notizen ein und markiere jedes Feld, auf dem eine Figur sein könnte.",
      blocked: "Dort kann niemand sein.",
      catsOnly: "Dort passt nur eine Katze hin.",
      keepNoting: "Klick weiter: Markiere jedes Feld, auf dem {name} sein könnte.",
      allPlaced: "Alle sind auf dem Plan. Drück auf Prüfen!",
      placedCount: "{count} von {total} gesetzt.",
      pickedUp: "{name} ist wieder in der Hand. Klicke auf ein Feld für den neuen Platz.",
      solved: "Alle sind dort, wo sie wirklich waren, also war es {name}! Fall gelöst. Lies unten weiter.",
      wherePlace: "Wo war {name}? Klicke auf ein Feld.",
      whereNote: "Wo könnte {name} sein? Klicke auf jedes mögliche Feld.",
      notesOn: "Notizen an: Wähle eine Figur, dann klicke auf jedes Feld, auf dem sie sein könnte.",
      placeFirst: "{count} von {total} gesetzt. Setze erst alle auf den Plan.",
      clash: "Einige Figuren teilen sich eine Zeile oder eine Spalte. Achte auf die roten Ringe.",
      notQuite: "Noch nicht ganz: Eine Aussage stimmt noch nicht, oder niemand war mit {victim} allein in einem Raum.",
      confirmClear: "Den ganzen Plan leeren und neu anfangen?",
      closed: "Fall gelöst. Die Lösung steht weiter unten.",
    },
    sl: {
      welcome:
        "Zgoraj izberi lik, nato klikni polje. Vklopi Zapiske in označi vsa polja, kjer bi lik lahko bil.",
      blocked: "Tam ne more biti nihče.",
      catsOnly: "Tja lahko samo mačka.",
      keepNoting: "{name}: klikaj naprej in označi vsa možna polja.",
      allPlaced: "Vsi so na tlorisu. Pritisni Preveri!",
      placedCount: "Postavljenih: {count} od {total}.",
      pickedUp: "{name} je spet v roki. Klikni polje za novo mesto.",
      solved:
        "Vsi so tam, kjer so res bili, torej je krivec {name}! Primer je rešen. Beri naprej spodaj.",
      wherePlace: "{name}: klikni polje, kamor sodi.",
      whereNote: "{name}: klikni vsa možna polja.",
      notesOn: "Zapiski so vklopljeni: izberi lik, nato klikni vsa polja, kjer bi lahko bil.",
      placeFirst: "Postavljenih: {count} od {total}. Najprej postavi vse na tloris.",
      clash: "Nekateri liki so v isti vrstici ali stolpcu. Poišči rdeče kroge.",
      notQuite: "Ne še: ena od izjav še ne drži ali pa nihče ni bil sam v sobi z žrtvijo.",
      confirmClear: "Počistim ves tloris in začnem znova?",
      closed: "Primer je rešen. Spodaj je rešitev.",
    },
  };

  const page = JSON.parse(document.getElementById("game-data").textContent);
  let language = startingLanguage();

  function startingLanguage() {
    let saved = null;
    try {
      saved = localStorage.getItem(LANGUAGE_KEY);
    } catch {
      // Without storage the language follows the browser.
    }
    if (saved in MESSAGES) return saved;
    return Object.keys(MESSAGES).find((code) => navigator.language.startsWith(code)) ?? "en";
  }

  function text(key, values = {}) {
    return MESSAGES[language][key].replace(/\{(\w+)\}/g, (_, name) => values[name]);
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
