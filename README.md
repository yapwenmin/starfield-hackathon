# Dark Factory kit

Our factory for the Starfield x BAND Dark Factory hackathon (track: **exposure**). This repo
holds the factory, not the submission: the submission is a fresh result repository that the
band fills during one dark-factory run.

| Path | What it is |
|---|---|
| [PROGRESS.md](PROGRESS.md) | Dated checklist from setup to submission: **start here** |
| [mandates/](mandates/) | Generic standing instructions for the four seats: Lead, Builder, Optimizer, Checker |
| [dispatch/](dispatch/) | The one message that starts a run: [toy](dispatch/toy.md) for practice, [exposure](dispatch/exposure.md) for the submitted run |
| [templates/](templates/) | Drafts of the submission's README.md and FACTORY.md (fill the TODOs from the real run) |
| [scripts/new-result-repo.sh](scripts/new-result-repo.sh) | Creates a fresh result repo with mandates and docs committed |
| [scripts/harness.sh](scripts/harness.sh) / [harness.cmd](scripts/harness.cmd) | Run the event harness from anywhere; the `.cmd` lets a Windows seat run it inside WSL with `C:\` paths |
| [scripts/new-seat-configs.ps1](scripts/new-seat-configs.ps1) | Creates an empty Claude Code config folder per seat (`-Fresh` empties practice memory before the submitted run) |
| [tools/check_mandates.py](tools/check_mandates.py) | Runs the event's gate-1/gate-4 mandate checks against every track's vocabulary |
| [tools/room_stats.py](tools/room_stats.py) | Reads a downloaded room and git log like a teamwork judge: share per seat, @handle pairs, authors, delivery time |

## Workflow

Everything runs in **WSL2** (the guide requires it on Windows), with Docker reachable there.

```sh
# 0. Once: the challenge package next to this repo, with the harness venv
cd <WORKSPACE>/starfield-buildathon-2026
python3.12 -m venv .venv && . .venv/bin/activate
python -m pip install -r harness/requirements.txt && python -m playwright install chromium

# 1. Mandates stay generic
python <KIT>/tools/check_mandates.py <WORKSPACE>/starfield-buildathon-2026

# 2. Practice on the toy (as many times as you like; you may step in)
<KIT>/scripts/new-result-repo.sh <WORKSPACE> toy-result
#    paste dispatch/toy.md into the room, then:
python -m harness check <WORKSPACE>/band-work/toy-result --track toy
python <KIT>/tools/room_stats.py <WORKSPACE>/band-work/toy-result

# 3. The submitted run: fresh room, fresh repo, empty memory, one dispatch, no steering
<KIT>/scripts/new-result-repo.sh <WORKSPACE> result
#    paste dispatch/exposure.md, wait for Lead's final report, download the room, then:
python -m harness usage <WORKSPACE> --out <WORKSPACE>/band-work/result/usage.json
python -m harness check <WORKSPACE>/band-work/result --track exposure
python -m harness run --track exposure --repo <WORKSPACE>/band-work/result --all --mode isolated
```

Never commit into `stage-N/` yourself, never rewrite the result repo's history, and keep
`agent_config.yaml` (BAND keys) out of every repository.
