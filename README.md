# Control Systems: From Beginner to Expert — Book Project

This is the authoring repository for *Control Systems: From Beginner to Expert*. It is separate from the learner-facing companion repository in the shared DSH workspace.

## Start here

1. [GOAL.md](GOAL.md) — audience, promise, scope, and success criteria.
2. [OUTLINE.md](OUTLINE.md) — 37-chapter blueprint, part projects, practice-app layer, and source mapping.
3. [AGENTS.md](AGENTS.md) — authoring workflow, Plan–Do–Study–Act, quality gates, and AI guardrails.
4. [references/](references/) — chapter-level summaries of the supplied reference books.

## Current state

The foundation documents and five reference summaries are in place. Two chapter pilots are now started:

- [Chapter 1 — Why Control Matters](chapters/01-why-control-matters/chapter.md): pilot draft, no independent review or reader testing yet.
- [Chapter 12 — First-Order Dynamics](chapters/12-first-order-dynamics/chapter.md): pilot draft with independent technical review confirmed; reader testing pending.

Chapter 1 is the no-prerequisite entry point. Chapter 12 formally requires Chapters 5 and 8, which in turn build from Chapters 1–4. Starting Chapter 1 is necessary but not sufficient to make Chapter 12 ready for its place in the sequence; the remaining prerequisite chapters are not yet drafted.

The first learner-facing practice application is maintained separately. The shared outer workspace README explains how to reach it and which `AGENTS.md` applies.

## Chapter package layout

Chapter pilots live under `chapters/NN-slug/`:

- `brief.md` — plan, outcomes, sources, risks, and evidence needs.
- `chapter.md` — the manuscript draft.
- `answers.md` — draft answers that will move to the answer appendix at final assembly.
- `review.md` — review status, findings, and open actions.
- `reader-test.md` — the target-reader test protocol and any recorded results.
- `figures/` — original figures for the chapter.

The current pilots are [Chapter 1](chapters/01-why-control-matters/) and [Chapter 12](chapters/12-first-order-dynamics/).

## Reference material

The five source PDFs remain in [`references/`](references/) for local study, but they are excluded from Git by `.gitignore` because they are third-party copyrighted books. The tracked chapter-level summaries record their structure, mathematical/visual character, limitations, and provenance. Do not publish or redistribute the PDFs without permission.

## Working rules

Follow [AGENTS.md](AGENTS.md). It defines how chapters are planned, built, tested, and released, including the companion-app and AI-mentor gates. The public success bar is reader learning, technical correctness, and explicit limits—not page count.

## Rights

No public licence has been chosen for this book project. Source books and any future quoted material remain subject to their original rights.
