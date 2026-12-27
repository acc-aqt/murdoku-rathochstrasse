# Murdoku at Rathochstraße

A Murdoku logic puzzle set in the flat: nine characters on a 9×9 plan, one per row and column.

The output is one HTML file. In a browser it is a game: pick a character, click a square,
press Check, then accuse the culprit. The solution stays hidden until the case is solved.
Printed, it is two A4 pages: the puzzle, then the solution and the reveal.

Building needs Python 3.12 or newer, nothing else. Node is only needed for the game-logic tests.

```sh
python3 -m murdoku          # writes out/murdoku.html; open it in a browser to play
python3 -m unittest         # checks the clues give exactly one solution, and the game data
node --test tests/game_logic.test.js   # checks the rules of the game board
```

- `murdoku/grid.py`: the flat as a plan of rooms, furniture, doors and windows, alone and with the terrace around it.
- `murdoku/case.py`, `murdoku/cases.py`: what a case is made of, and the list of cases.
- `murdoku/lifeless_cat.py`: the cast, the clues and the texts of the first case.
- `murdoku/petrified_tomcat.py`: the second case, on the flat with its terrace and eleven characters.
- `murdoku/slovenian.py`: the Slovenian for every English text; the page carries both and a toggle.
- `murdoku/solver.py`: finds every placement that fits the rules and clues.
- `murdoku/render.py`, `murdoku/art.py`: draw the page and the comic artwork.
- `murdoku/game.py`: the board data the page needs to be playable.
- `murdoku/game_logic.js`, `murdoku/game_ui.js`: the game itself, inlined into the page.

The solution is not stored in the source. The solver works it out each time the page is built,
and the build stops if the clues allow more or fewer than one solution. In the page it is
base64-encoded, which keeps it from being read at a glance, not from anyone who looks for it.
