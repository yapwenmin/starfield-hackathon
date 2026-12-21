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

## Planned features & improvements

The following items are **proposed improvements**, not claims about functionality already implemented. We will prioritize them based on rehearsal results, available time and compatibility with the hackathon's Exposure requirements.

| Planned improvement | Intended outcome |
|---|---|
| **Structured agent handoff contracts** | Standardize task scope, expected files, acceptance criteria, dependencies and completion evidence passed between agents. |
| **Stage-level verification gates** | Require the Checker to run relevant tests and report an evidence-backed ACCEPT/REJECT before work advances. |
| **Git-based change traceability** | Make it easy to trace each stage's changes, authoring agent, review feedback and final accepted revision. |
| **Failure recovery and bounded retries** | Define what happens when a stage fails, including actionable feedback, retry limits and escalation to the Lead. |
| **Run metrics and collaboration reports** | Summarize task completion, handoffs, review cycles, test outcomes, elapsed time and model usage/cost where available. |
| **Reproducible clean-environment validation** | Verify the generated result from a clean clone/container and preserve the commands and outputs needed to reproduce checks. |
| **Final submission evidence bundle** | Collect the room transcript, commit history, harness output, architecture notes and demo assets into a clear audit trail. |

## Reference project: EvoGit (AgentX — 1st place, Multi-agent Track)

**EvoGit** is a useful research reference for our project because it also explores collaborative software development by multiple coding agents. It won **1st place in the Multi-agent Track** of the AgentX LLM Agents competition hosted by UC Berkeley RDI. Its approach is notably different: independent agents propose code changes, while coordination emerges through a Git-based version-lineage graph rather than a central coordinator and explicit message passing.

- [EvoGit source code](https://github.com/BillHuang2001/evogit)
- [AgentX competition results and project summary](https://rdi.berkeley.edu/agentx/)

### How EvoGit relates to our factory

| Dimension | Our Dark Factory | EvoGit |
|---|---|---|
| Coordination | BAND room with a Lead coordinating specialist seats | Decentralized agents coordinate through Git history/lineage |
| Agent roles | Explicit Lead, Builder, Optimizer and Checker mandates | Independent coding agents proposing changes |
| Handoffs | Explicit task delegation and review feedback | Coordination emerges from shared repository evolution |
| Verification | Dedicated Checker plus event harness | Research evaluation across software-building tasks |
| Main emphasis | A repeatable, role-based factory workflow for the Exposure track | Decentralized multi-agent code evolution |

**What we can learn from EvoGit:** preserve clear Git provenance, make agent contributions independently inspectable, and evaluate the resulting software rather than judging collaboration by agent activity alone. We should treat its decentralized Git coordination as an alternative design to study, not copy it blindly: our current BAND workflow intentionally uses a Lead and explicit handoffs.

EvoGit is a reference project, not an implementation dependency or an affiliation. Its award is not an award received by our team.

## Repository map

| Path | Purpose |
|---|---|
| [PROGRESS.md](PROGRESS.md) | Dated setup, rehearsal and submission checklist — start here |
| [mandates/](mandates/) | Standing instructions for Lead, Builder, Optimizer and Checker |
| [dispatch/](dispatch/) | Run prompts: [toy rehearsal](dispatch/toy.md) and [Exposure run](dispatch/exposure.md) |
| [templates/](templates/) | Draft README and FACTORY documents for the generated result repository |
| [scripts/new-result-repo.sh](scripts/new-result-repo.sh) | Creates a fresh result repository with mandates and documentation |
| [scripts/publish-result.sh](scripts/publish-result.sh) | Checks and publishes the finished result repository as a new public GitHub repository |
| [SUBMISSION.md](SUBMISSION.md) | Draft platform form fields, video script and slide outline |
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

All development changes must go through pull requests targeting `dev`. The `main` branch is reserved for reviewed releases. Only Yap Wen Min and Muhammad Zulqarnain Abdullah may merge PRs from `dev` into `main`. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
