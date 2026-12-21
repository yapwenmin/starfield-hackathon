# Submission pack (drafts for the platform form)

Fill the TODOs from the real run. Do not state results the run did not produce.

## Form fields

- **Title (max 80):** Dark Factory Kit: a generic four-seat BAND software factory
- **Short description (max 280):** Four BAND seats (Lead, Builder, Optimizer, Checker) plan, build, measure and independently verify a service stage by stage from one dispatch. Generic mandates, spec-derived checks, evidence-based ACCEPT/REJECT. Track: Exposure. Reached stage TODO.
- **Long description (min 100 words):** TODO. Cover: the four seats and what each owns; why the factory is generic (mandates name no track detail; change only the job); how bad work is caught (Checker writes its own suite and reference model from the spec, kill and concurrency tests, restrictive-mode event checks, diff read for test-fitting) and recovered (named-cause rejections, three-strike escalation); the stage reached with measured time and spend; the dashboard.
- **Tracks and technologies:** BAND Desktop, Claude Code (Sonnet 5.5, Opus 5.5), Docker, the event harness, TODO languages/libraries the band chose.
- **Video:** MP4 or WebM, at most 5 min, at most 300 MB, uploaded (a link does not count).
- **Slides:** PDF, at most 50 MB.
- **Code:** public result repository URL (not this kit repo; link the kit from its README).
- **Cover image (optional):** 16:9.

## Video script (about 4:30, recorded in Band Desktop or the Band console)

1. 0:00 One line: what the factory is. Show the four seats.
2. 0:20 The single dispatch pasted into the fresh room (the only human input).
3. 0:50 A handoff in the room: Lead to Builder carrying the full spec, with @handles.
4. 1:40 A REJECT from Checker that changed the work: the clause, the command, the fix returning as a new revision.
5. 2:40 Stage results: harness output, `claimed stage: N`, the dashboard at narrow and wide widths.
6. 3:40 Cost and time table from FACTORY.md; what failed along the way.
7. 4:20 How another team reuses it.

The video must show the factory working, not slides.

## Slide outline (about 8 slides)

1. Team and track. 2. The four seats and ownership. 3. Why it is generic. 4. One run, one dispatch (autonomy). 5. A bad result the factory caught. 6. Stage reached and how it was checked. 7. Cost and time, measured. 8. What failed and what we would change.
