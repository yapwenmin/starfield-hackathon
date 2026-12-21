# FACTORY

<!-- DRAFT. Every line marked TODO must be replaced with measured values from the
submitted run before you submit. The guide says placeholders count against you. -->

Our factory is four coding-agent seats in one Band Desktop room. They take a written
specification, split it into owned work items, build a service one stage at a time, and
accept a stage only on independent evidence. One human message starts the run; nothing
else from a human enters it.

## Seats

| Seat | Owns | Harness / model | Mandate |
|---|---|---|---|
| Lead | Plan, handoffs, stage order, acceptance, final report. Writes no product code. | Claude Code / claude-sonnet-5-5 | [mandates/lead.md](mandates/lead.md) |
| Builder | Interface, validation, errors, storage, persistence, state transfer, UI | Claude Code / claude-sonnet-5-5 | [mandates/builder.md](mandates/builder.md) |
| Optimizer | Decisions the spec leaves to the service, the measured objective, latency and concurrency | Claude Code / claude-opus-5-5 | [mandates/optimizer.md](mandates/optimizer.md) |
| Checker | Spec-derived acceptance suite, every verdict. Never edits the implementation. | Claude Code / claude-sonnet-5-5 | [mandates/checker.md](mandates/checker.md) |

TODO: if you change a harness or model, change it here, in the mandate's first lines, and
check it matches `usage.json`.

## Standing it up

1. Band Desktop with the CLI and coding-agent plugin; readiness checks green.
2. Put an Anthropic API key in `<home>\band-seats\anthropic-api-key.txt` (one line, outside
   every repository).
3. Create the four seats, **Lead**, **Builder**, **Optimizer** and **Checker**, with
   `scripts\new-seats.ps1 -Workdir <absolute path of the result repository>` from our factory
   kit. Each seat runs Claude Code in Band's **bare** mode, so it loads no personal
   settings, skills, plugins, CLAUDE.md or saved memory: nothing outside `mandates/` gives a
   seat standing instructions. Its mandate is live-linked from `mandates/<seat>.md`, it runs
   the model and effort that mandate declares, and it commits under its own git author.
   `scripts\seat-claude.cmd` hands the API key to the seat process only.
4. Create one room, add all four seats, confirm each answers an `@handle` message.
5. Paste one job (ours: [`dispatch/exposure.md`] in our factory kit). Send nothing else.

## Using it on a different problem

The mandates name no endpoint, field or error code. To point the factory at another
problem, change only the job: the specifications, the result repository, the stage order.
Seats, ownership, handoffs, verdicts and the escalation rule stay as they are. Nothing under
`mandates/` needs editing, and nothing a seat knows comes from outside `mandates/`: the
seats run in a mode that loads no personal settings, skills, plugins or memory.

## Design choices, and why

- **Two building seats, split by concern, not by stage.** Builder owns the contract
  (every request, error and stored fact); Optimizer owns the judgement calls and the
  limits. They work in parallel on one stage, so the work is shared and each commit traces
  to one owner's handoff.
- **The checker writes its own tests from the spec before the code lands.** The event ships
  only a few percent of its checks. A coverage list mapping every numbered rule to a test
  is how the factory finds what the shipped checks never ask — and it stops the builders
  from writing to the tests.
- **Baseline before improvement.** Optimizer first implements the spec's starting behaviour
  exactly and gets it accepted, then improves it measured on the event's simulator over
  several seeds. A better score that breaks a rule is treated as a regression.
- **Full spec in every handoff.** Seats never depend on reading back through the room, so a
  handoff is self-contained and reviewable.
- **One stage at a time; finished folders are frozen.** Each stage starts as an unchanged
  copy of the previous folder, so its diff shows exactly what that stage's requirements
  added.
- **The lead never codes.** It keeps its context for planning and acceptance and makes the
  distribution of work visible.
- **Opus only where the judgement is.** Lead, Builder and Checker run Sonnet: their work is
  splitting, relaying full specs, implementing and verifying, which is token-heavy but
  well-specified. Optimizer runs Opus because it owns the open-ended decisions the measured
  objective depends on. Sonnet is half Opus's per-token price and faster, which also
  shortens delivery time.

## How the factory catches and recovers from bad work

- Every handoff names a committed revision; Checker rebuilds that revision from a clean
  container, runs its suite and the event checks, kills the container mid-run to test
  durability, loads it with concurrent requests and times the slowest one.
- A REJECT names the clause, the command and observed vs expected output; the author fixes
  and returns a new revision.
- Three rejections on one item escalate to Lead, which narrows, reassigns or ships the last
  accepted revision. The band records blockers instead of asking the human.
- TODO: one real example from the submitted run — what was rejected, why, what changed
  (quote the room message ids).

## Reused work

TODO: say what was reused (open-source libraries the band chose, our own earlier tooling in
`tools/` and `scripts/`, the event's harness). Nothing under `stage-N/` was written by a
human.

## What we tried that failed

TODO: at least three entries, each with what happened, what it cost and what changed in the mandates. From the toy and practice runs (e.g. a mandate wording that made a seat ask the human,
a handoff that pointed at a message instead of carrying the spec, checks run in parallel
timing out).

## Cost and time (submitted run)

| Stage | Start (UTC) | End (UTC) | Wall clock | Rejections | Claimed on shipped checks |
|---|---|---|---|---|---|
| 1 | TODO | TODO | TODO | TODO | TODO |
| 2 | TODO | TODO | TODO | TODO | TODO |
| 3 | TODO | TODO | TODO | TODO | TODO |
| 4 | TODO | TODO | TODO | TODO | TODO |

| Seat | Model | Input tokens | Output tokens | Est. spend |
|---|---|---|---|---|
| TODO (from `usage.json`) | | | | |

Delivery time (first to last seat message): TODO (`python tools/room_stats.py`).

Human input in the submitted run: one dispatch per run, nothing afterwards (TODO confirm from `room.json`).

Work distribution (commits per seat, from `tools/room_stats.py`): TODO.

Exposure estimate per stage (our seeds, vs our own baseline build): TODO.
