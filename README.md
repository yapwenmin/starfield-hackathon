# Dark Factory: A BAND-Coordinated Multi-Agent Software Factory

A reusable software-factory kit for the Starfield Labs × BAND Dark Factory Hackathon (Exposure track), where four specialist coding agents plan, build, optimize and independently check a staged software deliverable.

## Demo and video

- **Demo:** [TODO: add the public result repository or live demo URL]
- **Video:** [TODO: add the hackathon demo video URL]

> This repository contains the factory setup, not the generated Exposure application. A run creates a separate result repository.

## Problem

A multi-stage software challenge requires more than generating code: work must be divided, changes must remain traceable, and each stage must be checked against its specification. This project provides a repeatable BAND-coordinated workflow for delegating implementation and optimization while keeping acceptance testing independent.

## How it works

The factory uses four BAND agent seats. Each seat has a standing role mandate in `mandates/`. A single dispatch prompt starts the run; the Lead coordinates subsequent agent-to-agent handoffs.

| Agent | Responsibility | Model (Claude Code) |
|---|---|---|
| **Lead** | Plans the work, delegates tasks, controls stage order and records the final report. Does not write product code. | `claude-sonnet-5-5` |
| **Builder** | Implements the service interface, validation, errors, storage, persistence, state transfer and UI required by the specification. | `claude-sonnet-5-5` |
| **Optimizer** | Owns specification-defined decisions and measured objectives; evaluates performance and resource limits. | `claude-opus-5-5` |
| **Checker** | Writes an independent specification-based test suite and issues evidence-backed ACCEPT/REJECT verdicts. Does not edit implementation code. | `claude-sonnet-5-5` |

All four seats run Claude Code through BAND Desktop. Models are accessed through the Anthropic API via the seat launcher; no local model runtime is configured in the repository.

### Coordination flow

```text
Human team
   |
   | one Exposure dispatch
   v
BAND room
   |
   v
Lead (plan + delegate)
   |--------------------|--------------------|
   v                    v                    v
Builder              Optimizer             Checker
(implements)         (measures/improves)   (independent tests)
   |                    |                    |
   +--------------------+------------------->|
                                              |
                                  ACCEPT / REJECT + evidence
                                              |
                                      Lead coordinates fixes
                                              |
                                              v
                                  Stage result repository
                                              |
                                      Event harness checks
```

The intended loop is **plan → delegate → implement/optimize → independently verify → revise or accept**. Handoffs identify an owner, work item, specification and committed revision. The Checker reports the clause, command and observed-versus-expected result for a rejection. The Lead advances stages only when the mandate's acceptance conditions are met.

The Exposure dispatch defines four separate stage folders. Each stage is intended to contain its own Dockerfile, `RUN.md` and source; later stages start from the previous stage's folder. The event harness is used for track checks. A completed run must be evidenced by its BAND room transcript, Git history and harness output; this README does not claim a completed run or a particular score.

## Tech stack

- **Coordination:** BAND Desktop and BAND CLI
- **Coding agents:** Claude Code
- **Models:** Claude Sonnet 5.5 (Lead, Builder, Checker); Claude Opus 5.5 (Optimizer)
- **Model access:** Anthropic API through the seat launcher
- **Automation and tooling:** Python 3.12+, Bash, PowerShell, Git
- **Execution and validation:** Docker, WSL2, Starfield event harness
- **Repository workflow:** Git and GitHub

## Quick start

### Prerequisites

- Windows with WSL2 Ubuntu, or a compatible Linux environment
- Docker running and available to WSL2
- Python 3.12+
- BAND Desktop, BAND CLI and the coding-agent plugin
- Claude Code available on `PATH`
- The Starfield hackathon challenge package, available beside this repository as `starfield-buildathon-2026/`
- An Anthropic API key configured for the BAND seats outside the repository

### Setup

1. Clone this repository and place the challenge package beside it.
2. Create and activate the harness virtual environment at `~/.venvs/band`, with the event harness dependencies installed. **[TODO: add the verified dependency-install command.]**
3. Confirm Docker and BAND are ready.
4. On Windows, create the seat configuration folders and seats:

   ```powershell
   powershell -File scripts\new-seat-configs.ps1 -Fresh
   powershell -File scripts\new-seats.ps1 -Workdir C:\path\to\band-work\result
   ```

5. Create a fresh result repository:

   ```bash
   scripts/new-result-repo.sh /absolute/path/to/workspace result
   ```

6. Add the four seats to one BAND room and send the single dispatch in `dispatch/exposure.md`. The dispatch expects the challenge package and result repository paths to match its instructions.

### Environment variable names

- `BAND_VENV` — harness virtual-environment path (defaults to `~/.venvs/band`)
- `BAND_CHALLENGE` — challenge-package directory (defaults to `starfield-buildathon-2026` beside this repository)
- `SEAT_KEY_FILE` — optional override for the external seat API-key file path
- `ANTHROPIC_API_KEY` — set internally by the seat launcher from the external key file

Never commit API keys, tokens, or private seat configuration.

### Run

Check the harness wrapper:

```bash
scripts/harness.sh --help
```

Run an Exposure stage check (replace paths with your workspace paths):

```bash
scripts/harness.sh run --track exposure --repo /absolute/path/to/band-work/result --stage 1 --out /absolute/path/to/band-work/checks/exposure-stage-1
```

For the Windows wrapper, use `scripts\harness.cmd` with the same arguments. Follow the stage-specific `RUN.md` in the generated result repository to run a built service.

## Example

**Input:** the Exposure dispatch asks the Lead to build all four stages, coordinating the seats and keeping each stage in a separate, complete, buildable folder.

**Output shape:** a fresh result repository containing `stage-1/` through `stage-4/` as stages are completed. Each stage folder is specified to contain a Dockerfile, `RUN.md` and source code. The Checker's verdicts and event-harness output provide the evidence for whether a stage is accepted. Actual stage completion and results depend on the submitted BAND run.

## Project structure

| Path | Purpose |
|---|---|
| `mandates/` | Role instructions for Lead, Builder, Optimizer and Checker |
| `dispatch/` | Toy rehearsal and Exposure run prompts |
| `templates/` | README and FACTORY templates copied into a result repository |
| `scripts/new-result-repo.sh` | Initializes a fresh result repository |
| `scripts/new-seats.ps1` | Creates the four BAND agent seats |
| `scripts/new-seat-configs.ps1` | Creates isolated seat configuration folders |
| `scripts/harness.sh`, `scripts/harness.cmd` | Runs the event harness from Linux/WSL or Windows |
| `scripts/verify-submission.sh` | Clones and checks a public result repository |
| `tools/check_mandates.py` | Checks mandate requirements against track vocabulary |
| `tools/room_stats.py` | Summarizes room collaboration and Git activity |
| `tools/usage_win.py` | Collects per-seat model usage from Windows logs |
| `PROGRESS.md` | Setup, rehearsal and submission checklist |
| `CONTRIBUTING.md` | Branch, review and release workflow |

## Limitations and next steps

- This repository is the factory kit; the generated Exposure service lives in a separate result repository.
- A successful end-to-end submitted run, final stage count, scores, usage totals and performance measurements are not documented here. Add them only from the actual run evidence.
- The event harness and challenge package must be supplied separately; they are not installed by this repository.
- The setup instructions still need a verified command for installing the challenge harness dependencies.
- Add the public result repository and demo video links above when available.
- Planned improvements listed in earlier design notes are not presented as implemented functionality here.

## Team and acknowledgments

Five human team members are listed in the repository's existing team record:

- **Muhammad Zulqarnain Abdullah** (Team Lead) — [@Mzaq1559](https://github.com/Mzaq1559)
- **Yap Wen Min** — [@yapwenmin](https://github.com/yapwenmin)
- **Aiman Saleem** — [@neuroscientist_03](https://github.com/aiman03aps-wq)
- **Yomna Yaser Ibrahim Abdel…** — [@yomna](https://github.com/yomna)
- **Muhammad Hassan Ibrah…** — [@malik_hassan](https://github.com/malik_hassan)

Thanks to **BAND** for the multi-agent coordination platform and **Starfield Labs** for the Dark Factory Hackathon and Exposure challenge.

## License

[TODO: add the repository's license. No license file was identified in the inspected project files.]
