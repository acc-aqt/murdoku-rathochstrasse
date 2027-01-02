# Murdoku at Rathochstraße

Click [here](https://acc-aqt.github.io/murdoku-rathochstrasse/) to play.

Murdoku logic puzzles set in the flat, with one character per row and column. Case 1 is the
warm-up for children of nine or ten: six characters on a small 6×6 plan of the flat, one simple clue
each, solved without guessing. Case 2 puts nine characters on the 9×9 flat. Case 3 adds the terrace
around it: eleven characters on an 11×11 plan. Case 4 is a summer barbecue on the same plan, with
the terrace furnished for it. Case 5 plays on the flat as it is really laid out and furnished:
thirteen characters on thirteen columns and fifteen rows, so two rows stay empty.

The output is one HTML file holding every case. In a browser it is a game: choose a case, pick a
character, click a square, then press Check. The solution stays hidden until
the case is solved, and each case keeps its own progress. Printed, the case on screen is two A4
pages: the puzzle, then the solution and the reveal.

Building needs Python 3.12 or newer, nothing else. Node is only needed for the game-logic tests.

```sh
python3 -m murdoku          # writes out/murdoku.html; open it in a browser to play
python3 -m unittest         # checks every case has exactly one solution, and the game data
node --test tests/game_logic.test.js   # checks the rules of the game board
```

- `murdoku/grid.py`: the flat as a plan of rooms, furniture, doors and windows: drawn small, alone, with the terrace around it, with that terrace set for summer, true to the real layout, and that layout with the terrace laid for coffee.
- `murdoku/case.py`, `murdoku/cases.py`: what a case is made of, and the list of cases.
- `murdoku/vanished_sausage.py`: the warm-up case, six characters on the small plan.
- `murdoku/lifeless_cat.py`: the cast, the clues and the texts of the first case on the whole flat.
- `murdoku/petrified_tomcat.py`: the next case, on the flat with its terrace and eleven characters.
- `murdoku/horizontal_host.py`: the same eleven at a barbecue, with clues that relate and count characters.
- `murdoku/silent_spritz.py`: Franzi and Steffi as guests, on the true plan with two rows to spare.
- `murdoku/false_coffee.py`: the last case, with Caro as a guest, on the true plan with the terrace laid for coffee.
- `murdoku/german.py`, `murdoku/slovenian.py`: the German and the Slovenian for every English text.
- `murdoku/english.py`: how English says where someone is, as the other two languages do.
- `murdoku/languages.py`: the languages the page carries, all at once, with a toggle between them, and the game's messages.
- `murdoku/solver.py`: finds every placement that fits the rules and clues, and how far a case is solved without guessing.
- `murdoku/render.py`, `murdoku/art.py`: draw the page and the comic artwork.
- `murdoku/game.py`: the board data the page needs to be playable.
- `murdoku/game_logic.js`, `murdoku/game_ui.js`: the game itself, inlined into the page.

The solution is not stored in the source. The solver works it out each time the page is built,
and the build stops if the clues of a case allow more or fewer than one solution. In the page it is
base64-encoded, which keeps it from being read at a glance, not from anyone who looks for it.
