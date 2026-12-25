# Murdoku at Rathochstraße

A Murdoku logic puzzle set in the flat: nine characters on a 9×9 plan, one per row and column.
Page 1 of the output is the puzzle, page 2 the solution and the reveal.

Needs Python 3.12 or newer, nothing else.

```sh
python3 -m murdoku          # writes out/murdoku.html; print it to A4 PDF from a browser
python3 -m unittest         # checks the clues give exactly one solution
```

- `murdoku/grid.py`: the rooms, furniture, doors and windows.
- `murdoku/puzzle.py`: the cast, the clues and the texts.
- `murdoku/solver.py`: finds every placement that fits the rules and clues.
- `murdoku/render.py`: draws the page.

The solution is not stored anywhere. The solver works it out each time the page is built,
and the build stops if the clues allow more or fewer than one solution.
