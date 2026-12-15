# Contributing

Thanks for helping with the Starfield × BAND Dark Factory Hackathon project. These guidelines keep contributions compatible with the existing factory architecture and protect the stable `main` branch.

## 1. Branch strategy

We use two long-lived branches:

- **`main`** — stable, reviewed project state. Do not develop directly on this branch.
- **`dev`** — shared development and integration branch. All accepted development changes must land here first.

### Standard workflow

1. Update your local copy and branch from the latest `dev`.
2. Create a focused working branch, for example:
   - `feat/clear-description`
   - `fix/harness-validation`
   - `docs/update-architecture`
3. Make a focused change and commit it with clear messages.
4. Push your branch and open a pull request **with `dev` as the base branch**.
5. In the PR description, explain what you changed, why it is needed, how you tested it, and how it fits the current architecture.
6. Respond to review feedback. Once approved, the change can be merged into `dev`.

Do not push feature work directly to `main`. Avoid direct pushes to `dev`; use PRs so changes can be reviewed and tracked.

## 2. Contribution scope and architecture compatibility

Contributions are welcome when they fit the current project architecture and do not conflict with the hackathon requirements or the responsibilities of existing components.

Before implementing a change:

- Read the relevant README sections, mandates, dispatch instructions and scripts.
- Explain the problem or improvement your change addresses.
- Identify the components/files it affects and how it fits the existing architecture.
- Keep changes focused and avoid duplicating existing functionality.
- If the proposed change does not fit the current architecture, explain the required architectural change in the PR rather than silently restructuring the project.

A contributor may open a PR proposing a feature, fix, documentation change or other improvement. The PR must clearly state the proposed change and its architectural impact. The team will review whether it is compatible and appropriate before accepting it.

### Major or architectural changes

For major changes — including changes to the agent roles or mandates, BAND orchestration, dispatch/run workflow, repository structure, harness integration, or branch/release process — **discuss the proposal with Yap Wen Min before starting implementation**. Share the problem, proposed design, affected components and trade-offs, and wait for alignment before making a broad or breaking change.

For smaller changes that fit the existing architecture, open a focused PR targeting `dev` and explain the change in the PR description.

## 3. Release process: `dev` → `main`

Changes reach `main` only through a pull request with:

- **Base:** `main`
- **Compare/head:** `dev`

Only these two maintainers are authorized under the team's workflow to merge a PR from `dev` into `main`:

- **Yap Wen Min** — [@yapwenmin](https://github.com/yapwenmin)
- **Muhammad Zulqarnain Abdullah** — [@Mzaq1559](https://github.com/Mzaq1559)

Other contributors may review, comment on and help prepare the release PR, but must not merge it into `main`.

Before merging, the maintainers should confirm that the intended changes are present in `dev`, relevant checks pass, documentation is updated, and no credentials or private configuration have been committed.

## 4. Pull request checklist

Before requesting review:

- [ ] The PR targets `dev` for normal development.
- [ ] The PR explains what changed and why.
- [ ] The change is compatible with the current architecture, or clearly explains the proposed architectural impact.
- [ ] Major changes were discussed with Yap Wen Min before implementation.
- [ ] Relevant tests, scripts or validation checks have been run.
- [ ] Documentation is updated where necessary.
- [ ] No API keys, tokens, passwords, personal configuration or other secrets are included.
- [ ] Screenshots, logs or other evidence are attached when useful.

## 5. Team coordination and quality

- Coordinate before editing the same files or overlapping components.
- Keep PRs small enough to review and test.
- Do not force-push shared branches or rewrite shared history.
- Keep `PROGRESS.md` accurate when completing a milestone.
- Keep generated hackathon result repositories and run evidence distinct from this factory repository.
- Do not weaken tests or event checks to make a change pass.

## 6. Repository protection

This document records the team's agreed process. Documentation alone does not technically restrict GitHub permissions. To enforce the policy, maintainers should configure branch protection or a repository ruleset for `main` that requires pull requests and restricts who can update or merge the branch, where GitHub's plan and repository permissions support it.
