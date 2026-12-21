# Runbook: toy rehearsal, submitted run, wrap-up (Windows)

Times are for 21 Dec; submissions close 17:00 UTC. Do the steps in order.

## 0. Start the machinery (about 5 min)

1. Start Docker Desktop; wait until `docker info` answers. Then `wsl -d Ubuntu -- docker run --rm hello-world`.
2. `cd C:\Users\lite\starfield-hackathon`, then `git checkout chore/submission-readiness` (or `dev` once PR #4 is merged) so the live-linked mandates are the reworded ones.
3. `python tools\check_mandates.py C:\Users\lite\starfield-buildathon-2026` must print `ok`.
4. Open Band Desktop; every seat (Lead, Builder, Optimizer, Checker) shows online; Settings, Runtime, Re-check is green.
5. Seat memory empty: `scripts\new-seat-configs.ps1 -Fresh`, then sign the seats in again.

## 1. Toy rehearsal to stage 2 (target 45 min)

1. The old toy repo holds the old mandates. Move it: `ren C:\Users\lite\band-work\toy-result toy-result-old`, then in WSL `scripts/new-result-repo.sh /mnt/c/Users/lite toy-result`.
2. New room "Toy", add all four seats, send each an `@handle` hello and see a reply.
3. Paste `C:\Users\lite\band-work\DISPATCH-toy.txt` once. Stop watching after stage 2 is final.
4. Download the room (Band console, Sessions, the room's menu, Download, **Download full session**). Then:
   `python tools\finish_run.py <download> C:\Users\lite\band-work\toy-result`
5. `python C:\Users\lite\starfield-buildathon-2026\... harness check` for toy: in WSL, `python -m harness check /mnt/c/Users/lite/band-work/toy-result --track toy`.
   You need both a reciprocal `@handle` exchange and two or more stage authors.
6. Write down anything that went wrong in the mandates (not in this run's room). Fix it in the PR branch, nothing else.

## 2. Submitted run (start by 09:00 UTC)

1. WSL: `scripts/new-result-repo.sh /mnt/c/Users/lite result`. Fresh repo, fresh room named "Exposure", all four seats added, memory still empty.
2. Paste `C:\Users\lite\band-work\DISPATCH-exposure.txt` once, as the only message. Then send nothing at all: no "continue", no hints, no approvals asked of you. If a seat blocks, the Lead records it; that is the outcome.
3. Meanwhile (not in the room): write `FACTORY.md` and `README.md` in a separate copy until the run ends; record the video from the room; build slides.
4. Do not commit anything under `stage-N/`, and never rebase or squash the result repo.

## 3. After the Lead's final report

1. Download the full session, then `python tools\finish_run.py <download> C:\Users\lite\band-work\result`. Read the HIT lines and skim `room.json` for private values; rotate and replace by hand if any.
2. Check the `counted` lines of `usage.json`; exclude sessions that are not the seats' with `--exclude`.
3. `python tools\room_stats.py` for delivery time, reciprocal handles and per-seat commits; copy real numbers into FACTORY.md and README.md; remove every TODO.
4. Commit only `FACTORY.md`, `README.md`, `room.json`, `usage.json` (never inside `stage-N/`).
5. `scripts/publish-result.sh /mnt/c/Users/lite <owner>/<repo>` (asks you to confirm before it makes anything public).
6. `scripts/verify-submission.sh <public url>`, then follow each `RUN.md` by hand once.
7. Submit URL, video (MP4/WebM upload), slides (PDF) on the platform before 15:30 UTC; keep the receipt.
