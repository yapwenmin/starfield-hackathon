#!/usr/bin/env bash
# Run the event harness from anywhere, inside WSL (or Linux/macOS):
#   scripts/harness.sh run --track toy --repo /abs/path/band-work/toy-result --stage 1 --out /abs/path/band-work/checks/toy-s1
# Windows paths such as C:\Users\me\band-work\result are converted to WSL paths, so a seat
# running on Windows can call scripts\harness.cmd with the paths it knows.
#   BAND_VENV       the harness venv           (default ~/.venvs/band)
#   BAND_CHALLENGE  the challenge package dir  (default: starfield-buildathon-2026 next to this kit)
set -euo pipefail

kit=$(cd "$(dirname "$0")/.." && pwd)
venv=${BAND_VENV:-$HOME/.venvs/band}
challenge=${BAND_CHALLENGE:-$(dirname "$kit")/starfield-buildathon-2026}

args=()
for a in "$@"; do
  if [[ $a =~ ^[A-Za-z]:[\\/] ]] && command -v wslpath >/dev/null; then
    args+=("$(wslpath -u "$a")")
  else
    args+=("$a")
  fi
done

# shellcheck disable=SC1091
. "$venv/bin/activate"
cd "$challenge"
exec python -m harness "${args[@]}"
