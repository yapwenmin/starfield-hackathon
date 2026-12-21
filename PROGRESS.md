# Progress

Our deadline: **Mon 21 Dec 2026, 17:00 UTC (18:00 Warsaw), editing locks then.** The earlier Dec 16/17 plan slipped. Aim to start the submitted run by about 09:00 UTC and submit by 15:30 UTC. Tick items as they are done and
commit this file, so the history shows where we are.

## 1. Environment (Dec 14–15)

- [x] WSL2 Ubuntu running
- [x] Docker Desktop installed with WSL integration (`docker run hello-world` in WSL)
- [x] Python 3.12+ in WSL; harness venv at `~/.venvs/band`; `scripts\harness.cmd --help` works
- [x] Band Desktop installed, CLI + coding-agent plugin, readiness checks green
- [x] Seat config folders created: `scripts\new-seat-configs.ps1`
- [x] Seats run Claude Code in Band's bare mode (no personal config) with the API key from `%USERPROFILE%\band-seats\anthropic-api-key.txt` via `scripts\seat-claude.cmd` (replaces the per-seat `CLAUDE_CONFIG_DIR` plan)
- [ ] Each seat, asked to list loaded skills, plugins, CLAUDE.md and memory, answers "none"
- [x] First isolated `harness run` timed (it is slow the first time): 917 s on the toy scaffold (2 pass / 6 fail, as expected)

## 2. Factory setup (Dec 15)

- [x] Four seats created, named exactly Lead, Builder, Optimizer, Checker (`scripts\new-seats.ps1`)
- [x] Each seat's mandate live-linked from `mandates/`; `Model:` lines match what the seat runs (Lead/Builder/Checker Sonnet 5.5, Optimizer Opus 5.5)
- [x] Each seat has its own git identity
- [x] `python tools/check_mandates.py` passes

## 3. Toy rehearsal (Tue 15; stop after stage 2)

- [ ] Toy run 1: dispatch from `dispatch/toy.md`, room downloaded as `room.json`
- [ ] `harness check --track toy` clean; `tools/room_stats.py` shows reciprocal @handles and 2+ stage authors
- [ ] `python tools\usage_win.py <toy-result> --out ...` counts the seats' sessions (proves bare-mode seats leave logs that usage.json can read)
- [ ] Mandate fixes from what went wrong (note them in FACTORY.md "What we tried that failed")
- [ ] After the toy run: switch each seat to `scripts\seats\<seat>.cmd` (`band runtime template set --as yapwenmin/<seat> --spawn-command ...`) so commits carry per-seat authors; confirm with one commit per seat
- [ ] Toy run 2 (optional) confirms the fixes

## 4. Submitted run (Wed 16, start in the morning)

- [ ] Seat memory emptied: `scripts\new-seat-configs.ps1 -Fresh`, then sign seats in again
- [ ] Fresh room, fresh repo (`scripts/new-result-repo.sh <WS> result`)
- [ ] One dispatch from `dispatch/exposure.md`; nothing sent afterwards
- [ ] Lead's final report posted; stages reached: __
- [ ] Room downloaded (full session) as `room.json`; read through for credentials
- [ ] `python tools\usage_win.py <result> --out <result>\usage.json` (Windows Python; the WSL harness cannot see the seats' logs); "counted" lines list only seat sessions

## 5. Submission (Wed 16 evening, Thu 17 at the latest)

- [ ] FACTORY.md and README.md TODOs replaced with real numbers from the run
- [ ] Pushed to a public GitHub repo; `scripts/verify-submission.sh <url>` passes (check, placeholders, secrets, room stats, isolated run of every folder)
- [ ] Each RUN.md followed by hand from a clean container; UI used at a narrow and a wide width
- [ ] Video (≤5 min, recorded in Band Desktop/console: room, handoff, result)
- [ ] Presentation
- [ ] Submitted URL + video + presentation; receipt kept

## Log

| Date | What happened |
|---|---|
| 2026-12-14 | Kit built: mandates, dispatch prompts, templates, setup script, checking tools |
| 2026-12-14 | Harness venv in WSL; seat config folders in `%USERPROFILE%\band-seats`; toy repo at `band-work\toy-result`; filled toy dispatch at `band-work\DISPATCH-toy.txt` |
| 2026-12-15 | Docker WSL integration on. Band preflight green: `band plugin install` could not drive the npm `claude`, so installed by hand from `%LOCALAPPDATA%\Band`: `claude plugin marketplace add ./claude-plugin-marketplace` then `claude plugin install band-peer@jam`. First isolated toy run on the scaffold: 917 s |
| 2026-12-15 | Claude Code updated 2.1.37 → 2.1.346 (Band needs `--bare` and the `auto` permission mode). Lead switched to Sonnet. Tutorial agents (planner/builder/reviewer) deleted to free `@builder`. Four seats created in bare mode with an API key; `agent_config.yaml` keys are now dead |
| 2026-12-15 | Mandates hardened from a backend review (validation order and strict types, flushed durability, retry responses in the same commit, one writer, append-only history, versioned formats, anytime search with validator guard, checker's reference model, kill/concurrency/volume tests). Second isolated run 47 s (runner cached). Added `tools/usage_win.py`, `scripts/verify-submission.sh` |
| 2026-12-15 | Toy run 1 in progress. Gate 2 handshake passed (Lead↔Checker). Findings so far: all commits carried one git author (Band's `--git-author-*` is Docker-only) → per-seat launchers `scripts\seats\*.cmd`; the new durability default clashed with a spec allowing memory-only state (Lead resolved it from the clause) → mandates now say the spec beats a default. Spend $2.54 during stage 1 |
| 2026-12-21 | Mandates reworded to be domain-neutral (no hints of later stages), work-distribution and recovery rules added; templates and `SUBMISSION.md` drafted. Result repo must be public; the kit repo stays separate |

## Remaining order (Mon 21 Dec, UTC)

1. Quick toy run to stage 2: proves @handle exchange both ways and the room download.
2. Submitted run: fresh room, fresh result repo, empty seat memory, one dispatch, then hands off.
3. During the run: write FACTORY.md and README.md from real numbers; record the video; build slides.
4. `room.json` full download, read for credentials; `usage_win.py`; public repo.
5. Fresh clone: `harness check`, isolated `--all`, each RUN.md by hand. Submit by 15:30.
