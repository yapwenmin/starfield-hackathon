#!/usr/bin/env bash
# Check the public submission the way a judge first meets it: a fresh clone, nothing else.
# Run in WSL with Docker running and no seat generating (checks compete for CPU).
#
#   scripts/verify-submission.sh https://github.com/<owner>/<repo>.git
#
# It clones into a new temporary folder and runs, in order:
#   1. harness check --track exposure       gates 1, 2 and the mandate half of gate 4
#   2. leftover placeholders and credential shapes in the tracked files
#   3. room_stats.py                        share of work per seat, @handle pairs, authors
#   4. harness run --all --mode isolated    gate 3 and the claimed stage of every folder
# What it cannot do for you: follow each RUN.md by hand and use the UI in a browser.
set -euo pipefail

url=${1:?usage: verify-submission.sh <git url>}
kit=$(cd "$(dirname "$0")/.." && pwd)
venv=${BAND_VENV:-$HOME/.venvs/band}
challenge=${BAND_CHALLENGE:-$(dirname "$kit")/starfield-buildathon-2026}
work=$(mktemp -d)
clone="$work/clone"
status=0

echo "== clone into $clone"
git clone --quiet "$url" "$clone"

# shellcheck disable=SC1091
. "$venv/bin/activate"
cd "$challenge"

echo "== 1. harness check"
python -m harness check "$clone" --track exposure || status=1

echo "== 2. placeholders and credential shapes"
if grep -nE 'TODO|TBD|FIXME' "$clone/README.md" "$clone/FACTORY.md"; then
  echo "placeholders left in README.md / FACTORY.md"; status=1
fi
if git -C "$clone" grep -nE 'sk-ant-[A-Za-z0-9_-]{8,}|band_a_[A-Za-z0-9_-]{8,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}' -- . ; then
  echo "something that looks like a credential is committed"; status=1
fi

echo "== 3. room stats"
python "$kit/tools/room_stats.py" "$clone" || status=1

echo "== 4. isolated run of every stage folder"
python -m harness run --track exposure --repo "$clone" --all --mode isolated \
  --out "$work/checks" || status=1

echo
echo "clone and logs kept in $work"
echo "still by hand: follow each stage's RUN.md from a clean container, and use the UI"
exit $status
