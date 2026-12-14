#!/usr/bin/env bash
# Create a fresh result repository for a run, with the factory files in place.
# Run inside WSL2 (Windows) or any POSIX shell.
#
#   scripts/new-result-repo.sh <WORKSPACE> [result|toy-result]
#
# <WORKSPACE> is the absolute folder that holds starfield-buildathon-2026/.
# The repository is created at <WORKSPACE>/band-work/<name>; it must not exist yet,
# because the submitted run has to start from a fresh repository.
set -euo pipefail

ws=${1:?usage: new-result-repo.sh <WORKSPACE> [result|toy-result]}
name=${2:-result}
kit=$(cd "$(dirname "$0")/.." && pwd)
repo="$ws/band-work/$name"

if [ -e "$repo" ]; then
  echo "refusing: $repo already exists (the submitted run needs a fresh repository)" >&2
  exit 1
fi

mkdir -p "$repo/mandates" "$ws/band-work/checks"
git -C "$repo" init -q -b main
cp "$kit"/mandates/*.md "$repo/mandates/"
cp "$kit/templates/README.md" "$kit/templates/FACTORY.md" "$repo/"

# The human commits only factory files; stage folders are left to the band.
git -C "$repo" add mandates README.md FACTORY.md
git -C "$repo" -c user.name="${HUMAN_NAME:-Factory owner}" \
    -c user.email="${HUMAN_EMAIL:-owner@example.test}" \
    commit -q -m "Factory setup: mandates and docs (no product code)"

echo "created $repo"
echo "give every seat this absolute path as its working directory: $repo"
echo "each seat sets its own identity in that repository, for example:"
echo "  git -C $repo config user.name Builder; git -C $repo config user.email builder@example.test"
echo "(per-seat identity is easiest via GIT_AUTHOR_NAME/GIT_COMMITTER_NAME in each seat's env)"
