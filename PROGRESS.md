# Progress

Deadline: **Mon 21 Dec 2026, 17:00 UTC** (18:00 Warsaw). Tick items as they are done and
commit this file, so the history shows where we are.

## 1. Environment (Dec 14–15)

- [x] WSL2 Ubuntu running
- [ ] Docker Desktop installed with WSL integration (`docker run hello-world` in WSL)
- [x] Python 3.12+ in WSL; harness venv at `~/.venvs/band`; `scripts\harness.cmd --help` works
- [ ] Band Desktop installed, CLI + coding-agent plugin, readiness checks green
- [x] Seat config folders created: `scripts\new-seat-configs.ps1`
- [ ] In Band Desktop, each seat's env has `CLAUDE_CONFIG_DIR=%USERPROFILE%\band-seats\<seat>`, and each seat is signed in
- [ ] Each seat, asked to list loaded skills, plugins, CLAUDE.md and memory, answers "none"
- [ ] First isolated `harness run` timed (it is slow the first time)

## 2. Factory setup (Dec 15)

- [ ] Four seats created, named exactly Lead, Builder, Optimizer, Checker
- [ ] Each seat's mandate pasted from `mandates/`; `Model:` lines match what the seat runs
- [ ] Each seat has its own git identity
- [ ] `python tools/check_mandates.py` passes

## 3. Toy rehearsal (Dec 15–16)

- [ ] Toy run 1: dispatch from `dispatch/toy.md`, room downloaded as `room.json`
- [ ] `harness check --track toy` clean; `tools/room_stats.py` shows reciprocal @handles and 2+ stage authors
- [ ] Mandate fixes from what went wrong (note them in FACTORY.md "What we tried that failed")
- [ ] Toy run 2 (optional) confirms the fixes

## 4. Submitted run (Dec 17–19)

- [ ] Seat memory emptied: `scripts\new-seat-configs.ps1 -Fresh`, then sign seats in again
- [ ] Fresh room, fresh repo (`scripts/new-result-repo.sh <WS> result`)
- [ ] One dispatch from `dispatch/exposure.md`; nothing sent afterwards
- [ ] Lead's final report posted; stages reached: __
- [ ] Room downloaded (full session) as `room.json`; read through for credentials
- [ ] `harness usage` → `usage.json`

## 5. Submission (Dec 19–20)

- [ ] FACTORY.md and README.md TODOs replaced with real numbers from the run
- [ ] Pushed to a public GitHub repo; fresh clone passes `harness check --track exposure`
- [ ] Fresh clone: `harness run --all --mode isolated`; each RUN.md followed by hand; UI used
- [ ] Video (≤5 min, recorded in Band Desktop/console: room, handoff, result)
- [ ] Presentation
- [ ] Submitted URL + video + presentation; receipt kept

## Log

| Date | What happened |
|---|---|
| 2026-12-14 | Kit built: mandates, dispatch prompts, templates, setup script, checking tools |
| 2026-12-14 | Harness venv in WSL; seat config folders in `%USERPROFILE%\band-seats`; toy repo at `band-work\toy-result`; filled toy dispatch at `band-work\DISPATCH-toy.txt` |
