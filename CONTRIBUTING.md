# Contributing

Thanks for contributing to the Starfield × BAND Dark Factory Hackathon project. These rules keep development coordinated and protect the submission-ready `main` branch.

## Branch strategy

We use two long-lived branches:

- **`main`** — stable, reviewed project state. Do not develop directly on this branch.
- **`dev`** — shared integration branch. All accepted development changes are merged here first.

### Standard contribution workflow

1. Start from the latest `dev` branch.
2. Create a focused branch for your work, using a descriptive name, for example:
   - `feat/update-architecture-docs`
   - `fix/harness-path-handling`
   - `docs/contribution-guide`
3. Make your changes in that branch. Keep commits focused and write clear commit messages.
4. Push your branch and open a pull request **targeting `dev`**.
5. Explain what changed, why it changed, and how you tested it. Link related issues or evidence where relevant.
6. Respond to review feedback and update the pull request. Once reviewed, it can be merged into `dev`.

Do not push feature work directly to `main`. Avoid direct pushes to `dev` as well; use pull requests so changes can be reviewed and tracked.

## Releasing from `dev` to `main`

Changes reach `main` only through a pull request with:

- **Base:** `main`
- **Compare:** `dev`

Only these two maintainers are authorized by the team process to approve and merge pull requests from `dev` into `main`:

- **Yap Wen Min** — [@yapwenmin](https://github.com/yapwenmin)
- **Muhammad Zulqarnain Abdullah** — [@Mzaq1559](https://github.com/Mzaq1559)

Other contributors may review, comment on, and help prepare the release pull request, but must not merge it into `main`.

Before merging a release PR, the maintainers should confirm that the intended changes are present in `dev`, relevant checks pass, documentation is updated, and no credentials or private configuration have been committed.

## Pull request checklist

Before requesting review:

- [ ] The PR targets the correct branch (`dev` for normal development).
- [ ] The change is focused and its purpose is explained.
- [ ] Relevant tests, scripts or validation checks have been run.
- [ ] Documentation is updated where necessary.
- [ ] No API keys, tokens, passwords, personal configuration or other secrets are included.
- [ ] Screenshots, logs or other evidence are attached when they help reviewers.

## Team coordination

- Discuss large or cross-cutting changes before implementation.
- Avoid overlapping edits to the same files without coordinating.
- Do not force-push shared branches or rewrite shared history.
- Keep the `PROGRESS.md` checklist accurate when completing a milestone.
- Keep generated hackathon result repositories and run evidence distinct from this factory repository.

## Repository settings note

This document defines the team's agreed workflow. GitHub will not technically prevent unauthorized merges unless repository rules are configured. The maintainers should enable branch protection or a ruleset for `main` that requires pull requests and restricts who can update or merge into it, where the repository plan and permissions allow.
