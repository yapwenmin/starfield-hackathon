# TODO team name: Dark Factory entry

<!-- DRAFT. Replace every TODO before submitting. -->

**Track:** exposure. **Team:** TODO names.

This repository is the output of one dark-factory run: four Band Desktop seats building
the exposure service stage by stage from a single dispatched job.

## How to read it

| Path | What it is |
|---|---|
| [FACTORY.md](FACTORY.md) | The factory: seats, design choices, costs and time, failure handling |
| [mandates/](mandates/) | One standing instruction per seat (Lead, Builder, Optimizer, Checker) |
| [room.json](room.json) | The full Band room session, downloaded unchanged |
| [usage.json](usage.json) | Tokens per model, from `python -m harness usage` |
| `stage-1/` … `stage-4/` | One complete service per stage reached, each with Dockerfile, RUN.md, source and the Checker's tests |

To run a stage, follow its `RUN.md`. The operations dashboard is at `/dashboard` from
stage 2 onward.

Stages reached: TODO. Video: TODO link. Slides: TODO.

## The run in numbers

TODO from the submitted run: stages claimed on the shipped checks, delivery time, rejections
that changed the work, spend per seat.

## Reuse and honesty

The factory is generic: see "Using it on a different problem" in FACTORY.md. No human wrote
or edited anything under `stage-N/`. History is as the seats made it, with no rebasing or
squashing. Reused material is listed in FACTORY.md.
