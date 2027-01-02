# AGENTS.md

## Checks

Run `scripts/check.sh` after every change. It runs the Python tests, the game-logic tests and the build, and CI runs the same script (`.github/workflows/test.yml`).

```sh
python3 -m unittest
node --test tests/game_logic.test.js
python3 -m murdoku
```

To run it on every commit: `git config core.hooksPath scripts/git-hooks`.

## Rules

- The project needs Python 3.12 and nothing else. Add no Python dependency.
- No solution is stored in the source. The solver works it out at build time, and every case must have exactly one.
- Every English text has a German and a Slovenian translation, in `murdoku/german.py` and `murdoku/slovenian.py`. A new text ships with both.
- The rules of the board live in `murdoku/game_logic.js`, tested in `tests/game_logic.test.js`. `murdoku/game_ui.js` only draws and listens.
- A new case is a module of its own, listed in `murdoku/cases.py` and in the README.

## Software factory

Labels start agents in GitHub Actions (`.github/workflows/agent-*.yml`). Each workflow runs a Sandcastle script from `.sandcastle/agent-workflows/`; `package.json` and Node's packages are there only for that.

| Label | On | What happens |
| --- | --- | --- |
| `agent:explore` | issue | Investigates the issue, then labels it `agent:implement` or `needs-a-human`. |
| `agent:implement` | issue | Builds the ticket, opens a draft PR and adds `agent:review`. |
| `agent:review` | PR | Reviews the diff, commits fixes, posts a verdict and marks the PR ready. A human merges. |
| `agent:implement-spec` | spec issue | Splits the spec into `agent:queued` tickets and builds them one at a time. |

While a run works, the item carries `agent:in-progress`. A failed run adds `agent:blocked` and comments how to retry: re-add the trigger label. Agents commit through `scripts/git-hooks/pre-commit`. The workflows need the secrets `CLAUDE_CODE_OAUTH_TOKEN` and `FACTORY_PAT`.
