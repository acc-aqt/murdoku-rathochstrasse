#!/usr/bin/env bash
# Every check a change must pass: both test suites, then the build, which stops
# when a case has more or fewer than one solution. The pre-commit hook in
# scripts/git-hooks runs it.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

python3 -m unittest
node --test tests/game_logic.test.js
python3 -m murdoku
