"""Write usage.json from the seats' Claude Code logs on Windows.

`python -m harness usage` reads the session logs in the home folder of whoever runs it. Our
seats run Claude Code on Windows, so their logs are in %USERPROFILE%\\.claude, which the
harness cannot see from WSL (its home there is /root). This runs the harness's own usage
code with Windows Python, which needs no third-party packages.

    python tools\\usage_win.py C:\\Users\\<you>\\band-work\\result --out C:\\Users\\<you>\\band-work\\result\\usage.json
        [--challenge C:\\Users\\<you>\\starfield-buildathon-2026] [--exclude <session id>]

The workspace must be exactly the folder the seats worked in. Read the "counted" lines: a
session that is not a seat's (this kit's own maintenance sessions, for example) is left out
with --exclude.
"""
import argparse
import pathlib
import sys

kit = pathlib.Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
parser.add_argument("workspace")
parser.add_argument("--out", required=True)
parser.add_argument("--challenge", default=str(kit.parent / "starfield-buildathon-2026"))
parser.add_argument("--home", action="append", type=pathlib.Path)
parser.add_argument("--exclude", action="append", metavar="NAME")
args = parser.parse_args()

sys.path.insert(0, args.challenge)
from harness import usage  # noqa: E402  (path set above)

sys.exit(usage.cmd_usage(args))
