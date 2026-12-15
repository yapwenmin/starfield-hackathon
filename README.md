# Dark Factory Kit — Starfield × BAND Hackathon

Our team's factory for the **Starfield Labs × BAND Dark Factory Hackathon** (track: **Exposure**). This repository contains the reusable factory setup and run instructions. The actual hackathon submission is generated in a separate, fresh result repository during the submitted BAND run.

## Team

| Member | GitHub |
|---|---|
| **Muhammad Zulqarnain Abdullah** — Team Lead | [@mzaq](https://github.com/Mzaq1559) |
| **Yap Wen Min** | [@mint](https://github.com/yapwenmin) |
| **Aiman Saleem** | [@neuroscientist_03](https://github.com/neuroscientist_03) |
| **Yomna Yaser Ibrahim Abdel…** | [@yomna](https://github.com/yomna) |
| **Muhammad Hassan Ibrah…** | [@malik_hassan](https://github.com/malik_hassan) |

There are five human team members. The four BAND seats below are AI agents, not additional human team members.

## Project overview

We are building and operating a multi-agent software factory for the Exposure track. A BAND room coordinates four specialist coding-agent seats. The agents receive standing role mandates and a single dispatch prompt, collaborate through explicit handoffs and reviews, and produce a result repository that is validated with the event harness.

## Architecture

```mermaid
flowchart TD
    H["Human team"] -->|"Prepare factory and dispatch"| F["Factory repository"]
    H -->|"Start run"| B["BAND Desktop room"]
    F -->|"Mandates + track dispatch"| B

    subgraph Seats["Four collaborating BAND agent seats"]
      L["Lead — plans, delegates, coordinates"]
      BU["Builder — implements scoped work"]
      O["Optimizer — measures and improves"]
      C["Checker — independent tests and verdicts"]
      L -->|"Complete scoped handoffs"| BU
      L -->|"Optimization work items"| O
      L -->|"Coverage and review requests"| C
      BU -->|"Committed revision"| C
      O -->|"Measured candidate"| C
      C -->|"ACCEPT / REJECT with evidence"| L
      C -->|"Findings for correction"| BU
      C -->|"Validation feedback"| O
    end

    B <--> Seats
    Seats -->|"Build stage folders"| R["Fresh result repository"]
    R -->|"Track checks"| V["Event harness"]
    V -->|"Pass/fail evidence"| B
    R -->|"Verified deliverable"| S["Public hackathon submission"]
```

The intended control loop is **plan → delegate → implement/optimize → independently verify → revise or accept**. Each stage is kept buildable and is checked against the event requirements. The actual room transcript, commits and harness output are the evidence for a completed run.

## Repository map

| Path | Purpose |
|---|---|
| [PROGRESS.md](PROGRESS.md) | Dated setup, rehearsal and submission checklist — start here |
| [mandates/](mandates/) | Standing instructions for Lead, Builder, Optimizer and Checker |
| [dispatch/](dispatch/) | Run prompts: [toy rehearsal](dispatch/toy.md) and [Exposure run](dispatch/exposure.md) |
| [templates/](templates/) | Draft README and FACTORY documents for the generated result repository |
| [scripts/new-result-repo.sh](scripts/new-result-repo.sh) | Creates a fresh result repository with mandates and documentation |
| [scripts/harness.sh](scripts/harness.sh) / [scripts/harness.cmd](scripts/harness.cmd) | Runs the event harness from the project environment |
| [scripts/new-seat-configs.ps1](scripts/new-seat-configs.ps1) | Creates per-seat Claude Code configuration folders |
| [scripts/new-seats.ps1](scripts/new-seats.ps1) | Creates the four BAND agent seats |
| [tools/check_mandates.py](tools/check_mandates.py) | Checks mandate requirements against track vocabulary |
| [tools/room_stats.py](tools/room_stats.py) | Summarizes room collaboration and Git activity |
| [tools/usage_win.py](tools/usage_win.py) | Reads per-seat usage logs on Windows |

## Workflow

1. Prepare the challenge package and Python harness environment in WSL2, with Docker available.
2. Validate the standing mandates with `tools/check_mandates.py`.
3. Create a fresh result repository and rehearse with `dispatch/toy.md`.
4. Review the rehearsal, room statistics and harness results; improve the factory where needed.
5. For the submitted run, create a fresh room and result repository, reset seat memory, and send the Exposure dispatch.
6. Download and inspect the room transcript, run the Exposure checks, and populate the result repository's documentation with facts from the real run.
7. Verify the public result repository from a clean clone, then prepare the demo video and presentation.

See [PROGRESS.md](PROGRESS.md) for the current checklist and exact commands. See [CONTRIBUTING.md](CONTRIBUTING.md) for the development branch, pull-request and release rules.

## Safety and reproducibility

- Keep BAND credentials and `agent_config.yaml` out of Git.
- Do not manually commit into generated `stage-N/` directories or rewrite the result repository's history.
- Keep the submitted run separate from practice runs.
- Report actual run evidence; do not fill submission metrics with estimates.

## Contributing

All development changes must go through pull requests targeting `dev`. The `main` branch is reserved for reviewed releases. Only Yap Wen Min and Muhammad Zulqarnain Abdullah may merge a pull request from `dev` into `main`. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
