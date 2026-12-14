"""Check mandates/ against every track's banned vocabulary and the Harness/Model lines,
using the event harness's own code, without needing a room or Docker.

    python tools/check_mandates.py [path/to/starfield-buildathon-2026] [mandates-dir]

Exit code 0 means no problems.
"""
import pathlib
import sys

kit = pathlib.Path(__file__).resolve().parents[1]
challenge = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else kit.parent / "starfield-buildathon-2026"
mandates = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else kit / "mandates"
sys.path.insert(0, str(challenge))

from harness import check, vocabulary  # noqa: E402
from harness.challenges import available  # noqa: E402

problems = []
for track in available():
    # _mandates expects a repository root holding mandates/
    root = mandates.parent
    for p in check._mandates(root, track):  # pylint: disable=protected-access
        if p not in problems:
            problems.append(p)

# Stricter than the harness: also flag any identifier-shaped token at all, so a human can
# judge it before a judge does.
for path in sorted(mandates.glob("*.md")):
    for n, line in enumerate(path.read_text().splitlines(), 1):
        for kind, term in vocabulary.terms_in(line):
            if kind == "endpoint":
                problems.append(f"review: {path.name}:{n} has a path-like token `{term}`")

for p in problems:
    print(p)
print(f"{len(problems)} problem(s) in {mandates}" if problems else f"ok: {mandates}")
sys.exit(1 if problems else 0)
