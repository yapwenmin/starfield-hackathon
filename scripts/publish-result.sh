#!/usr/bin/env bash
# Publish the submitted result repository to a NEW PUBLIC GitHub repository.
#
#   scripts/publish-result.sh <WORKSPACE> <github-owner>/<repo-name>
#
# Run after the submitted run is finished, room.json is downloaded and usage.json written.
# It refuses to publish unless the offline check passes and the repository is clean, then asks
# you to type the repository name before it makes anything public. It never rewrites history.
set -euo pipefail

ws=${1:?usage: publish-result.sh <WORKSPACE> <owner>/<repo>}
target=${2:?usage: publish-result.sh <WORKSPACE> <owner>/<repo>}
kit=$(cd "$(dirname "$0")/.." && pwd)
repo="$ws/band-work/result"
pkg="$ws/starfield-buildathon-2026"

[ -d "$repo/.git" ] || { echo "no result repository at $repo" >&2; exit 1; }
for f in README.md FACTORY.md room.json usage.json stage-1/Dockerfile stage-1/RUN.md; do
  [ -e "$repo/$f" ] || { echo "missing $f" >&2; exit 1; }
done
if grep -rn "TODO" "$repo/README.md" "$repo/FACTORY.md" >/dev/null; then
  echo "README.md or FACTORY.md still has TODO placeholders:" >&2
  grep -n "TODO" "$repo/README.md" "$repo/FACTORY.md" >&2
  exit 1
fi
if [ -n "$(git -C "$repo" status --porcelain)" ]; then
  echo "result repository has uncommitted changes; commit them first" >&2; exit 1
fi
if find "$repo" -mindepth 2 -name .git -not -path "$repo/.git/*" | grep -q .; then
  echo "a stage folder holds its own .git; delete it (it would arrive empty for a judge)" >&2; exit 1
fi

( cd "$pkg" && python -m harness check "$repo" --track exposure )

echo
echo "About to create PUBLIC repository $target and push $(git -C "$repo" rev-parse --short HEAD)."
echo "room.json is published as-is: read it for private values first."
read -r -p "Type the repository name ($target) to continue: " answer
[ "$answer" = "$target" ] || { echo "aborted"; exit 1; }

gh repo create "$target" --public --source "$repo" --remote origin --push
echo
echo "Now verify from a fresh clone:"
echo "  git clone https://github.com/$target /tmp/verify && $kit/scripts/verify-submission.sh https://github.com/$target"
