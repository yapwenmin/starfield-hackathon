"""Read a result repository the way a teamwork judge would: who spoke, who addressed whom,
who committed to the stage folders, and how long delivery took.

    python tools/room_stats.py <result-repo>

Reads room.json (or room-1..4.json) as downloaded from Band, and the repository's git log.
"""
import json
import pathlib
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
rooms = [root / "room.json"] if (root / "room.json").is_file() else sorted(root.glob("room-[1-4].json"))
if not rooms:
    sys.exit(f"no room.json in {root}")

messages = []
for path in rooms:
    messages += json.loads(path.read_text(encoding="utf-8"))["messages"]

seats = {m["senderId"]: m.get("senderName") or m["senderId"] for m in messages
         if str(m.get("senderType", "")).lower() == "agent"}
said = [m for m in messages if str(m.get("senderType", "")).lower() == "agent"
        and m.get("messageType") == "text"]
humans = [m for m in messages if str(m.get("senderType", "")).lower() == "user"
          and m.get("messageType") == "text"]

print(f"seats: {', '.join(sorted(seats.values()))}")
print(f"human text messages: {len(humans)}  (the submitted run should have one dispatch per stage at most)")

per_seat = Counter(seats[m["senderId"]] for m in said)
total = sum(per_seat.values()) or 1
print("\nseat text messages:")
for name, n in per_seat.most_common():
    print(f"  {name:<14}{n:>5}  {100 * n / total:5.1f}%")

edges = Counter()
for m in said:
    for sid, name in seats.items():
        if sid != m["senderId"] and f"@[[{sid}]]" in str(m.get("content") or ""):
            edges[(seats[m["senderId"]], name)] += 1
print("\n@handle edges (from -> to: count):")
for (a, b), n in sorted(edges.items()):
    print(f"  {a} -> {b}: {n}{'  (reciprocal)' if (b, a) in edges else ''}")
if not any((b, a) in edges for a, b in edges):
    print("  GATE 2 AT RISK: no reciprocal @handle exchange between two seats")


def stamp(m):
    return datetime.fromisoformat(str(m["insertedAt"]).replace("Z", "+00:00"))


if said:
    times = sorted(stamp(m) for m in said)
    print(f"\ndelivery time (first to last seat message): {times[-1] - times[0]}")

try:
    log = subprocess.run(["git", "-C", str(root), "log", "--format=%an", "--", "stage-1", "stage-2",
                          "stage-3", "stage-4"], capture_output=True, text=True, check=True).stdout
    authors = Counter(line for line in log.splitlines() if line)
    print("\ncommits touching stage folders, by author:")
    for name, n in authors.most_common():
        print(f"  {name:<20}{n:>5}")
    if len(authors) < 2:
        print("  TEAMWORK AT RISK: fewer than two authors wrote the stage folders")
    if any(re.search(r"(?i)owner|human", a) for a in authors):
        print("  WARNING: a human-looking author touched a stage folder; that code does not count")
except (subprocess.CalledProcessError, FileNotFoundError):
    print("\n(no git history readable)")
