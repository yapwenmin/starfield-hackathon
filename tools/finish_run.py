"""After the submitted run: put the room download in place, scan it, write usage.json.

    python tools/finish_run.py <downloaded-room.json> <result-repo> [--usage-python python]

Steps: copy the download unchanged to <result>/room.json; scan the whole result repository for
credential shapes and for your own API key; run tools/usage_win.py. It never edits room.json
(the guide says do not edit it; replace a found secret only after rotating it, by hand).
"""
import pathlib, re, shutil, subprocess, sys

if len(sys.argv) < 3:
    sys.exit(__doc__)
src, repo = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
kit = pathlib.Path(__file__).resolve().parents[1]
if not src.is_file() or not (repo / ".git").is_dir():
    sys.exit("need the downloaded room file and the result repository")
shutil.copyfile(src, repo / "room.json")
print(f"copied -> {repo / 'room.json'} ({(repo / 'room.json').stat().st_size} bytes)")

patterns = {
    "anthropic key": r"sk-ant-[A-Za-z0-9_-]{10,}",
    "generic sk key": r"\bsk-[A-Za-z0-9]{20,}",
    "github token": r"\bgh[pousr]_[A-Za-z0-9]{20,}",
    "bearer": r"Bearer\s+[A-Za-z0-9._-]{20,}",
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "aws": r"\bAKIA[0-9A-Z]{16}\b",
}
keyfile = pathlib.Path.home() / "band-seats" / "anthropic-api-key.txt"
own = keyfile.read_text().strip() if keyfile.is_file() else ""
hits = 0
for f in repo.rglob("*"):
    if ".git" in f.parts or not f.is_file() or f.stat().st_size > 50_000_000:
        continue
    t = f.read_text(errors="ignore")
    for name, pat in patterns.items():
        for m in re.finditer(pat, t):
            hits += 1
            print(f"HIT {name}: {f.relative_to(repo)} offset {m.start()}")
    if own and own in t:
        hits += 1
        print(f"HIT your own API key is in {f.relative_to(repo)}")
print("no credential shapes found" if not hits else f"{hits} hit(s): rotate the credential, then replace the value with [REDACTED] by hand")
print("Also skim room.json for home paths, emails and tokens the patterns cannot know.")

r = subprocess.run([sys.executable, str(kit / "tools" / "usage_win.py"), str(repo), "--out", str(repo / "usage.json")])
sys.exit(1 if hits or r.returncode else 0)
