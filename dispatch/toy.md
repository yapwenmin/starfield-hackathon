# Dispatch: toy (practice, unscored)

Use this to rehearse the whole loop: seats, @handle handoffs, reviewer-run checks, room
download and `harness check`. Unlike the submitted run, you may step in here, and you should
note everything that went wrong so the mandates can be fixed. Replace `<WORKSPACE>` with
the folder holding `starfield-buildathon-2026/` and `band-work/`, and `<KIT>` with this
kit's absolute path.

```text
@lead You are the lead seat for our factory. Build all four stages of the toy track,
coordinating the other seats and keeping every stage in its own complete, buildable folder.

Workspace root: <WORKSPACE>
Challenge package (read-only): <WORKSPACE>/starfield-buildathon-2026
Track: toy
Result repository: <WORKSPACE>/band-work/toy-result
Specs: <WORKSPACE>/starfield-buildathon-2026/challenges/toy/spec/stage-1.md to stage-4.md
Event checks (use absolute paths and a new --out folder each time):
  <KIT>/scripts/harness.sh run --track toy --repo <WORKSPACE>/band-work/toy-result --stage N --out <WORKSPACE>/band-work/checks/<new-name>
  (seats running on Windows: <KIT>\scripts\harness.cmd with the same arguments; it runs the harness in WSL)

Build each stage from its own spec, starting from the previous stage's folder. Do not open
a later stage's spec until the stage before it is final. Each folder needs its own
Dockerfile, RUN.md and source. Paste the complete spec into every handoff.
```

After the run, judge the factory, not the counter:

- Did the Lead paste the whole spec into each handoff?
- Did Checker (not Builder) run the event checks, and post ACCEPT/REJECT with a revision?
- Did both Builder and Optimizer commit? (`python tools/room_stats.py <repo>`)
- Did anyone ask you a question? Then a mandate needs a sharper "never ask" rule.
- Download the room, run `harness check ... --track toy`, and fix every problem it lists.
