# Dispatch: exposure (the submitted run)

Paste the block below into the fresh room, addressed to the Lead seat, once. It is the only
human input of the run. Send nothing after it: no "looks good", no hints, no second
dispatch. Replace `<WORKSPACE>` with the absolute path that holds both
`starfield-buildathon-2026/` and `band-work/`, and `<KIT>` with this kit's absolute path.

Before pasting:

- Fresh room, fresh result repository (`scripts/new-result-repo.sh`), every seat added.
- Saved memory empty for every seat. No global CLAUDE.md / AGENTS.md, skills or plugins that
  are not in `mandates/`.
- Docker running, harness venv working, no local model generating on this machine.

```text
@lead You are the lead seat for our factory. Build all four stages of the exposure track,
coordinating the other seats and keeping every stage in its own complete, buildable folder.

Workspace root: <WORKSPACE>
Challenge package (read-only): <WORKSPACE>/starfield-buildathon-2026
Track: exposure
Result repository: <WORKSPACE>/band-work/result
Specs: <WORKSPACE>/starfield-buildathon-2026/challenges/exposure/spec/stage-1.md to stage-4.md
Stage N's simulator: <WORKSPACE>/starfield-buildathon-2026/challenges/exposure/test/world_N.py
(open it only when stage N starts; held.py turns a loss into a score)
Event checks (use absolute paths and a new --out folder each time):
  <KIT>/scripts/harness.sh run --track exposure --repo <WORKSPACE>/band-work/result --stage N --out <WORKSPACE>/band-work/checks/<new-name>
  (seats running on Windows: <KIT>\scripts\harness.cmd with the same arguments; it runs the harness in WSL)
  add --mode isolated for a stage's final verdict

Build each stage from its own spec, starting from the previous stage's folder. Do not open
a later stage's spec or simulator until the stage before it is final, and do not change a
stage folder once the next spec is open. Folder layout in the result repository: stage-1/,
stage-2/, stage-3/, stage-4/. Each folder needs its own Dockerfile, RUN.md and source.
Do not commit anything else outside stage folders.

Paste the complete spec into every handoff. Save wall-clock time: run independent work in
parallel, avoid repeating verified work, and run one event check at a time.
```
