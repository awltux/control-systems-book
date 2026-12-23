# Control Systems: From Beginner to Expert — Book Project

This is the authoring repository for *Control Systems: From Beginner to Expert*. It is separate from the learner-facing companion repository in the shared DSH workspace.

## Start here

1. [GOAL.md](GOAL.md) — audience, promise, scope, and success criteria.
2. [OUTLINE.md](OUTLINE.md) — 37-chapter blueprint, part projects, practice-app layer, and source mapping.
3. [AGENTS.md](AGENTS.md) — authoring workflow, Plan–Do–Study–Act, quality gates, and AI guardrails.
4. [references/](references/) — chapter-level summaries of the supplied reference books.

## Current state

The foundation documents and five reference summaries are in place. Seven chapter pilots are now started:

- [Chapter 1 — Why Control Matters](chapters/01-why-control-matters/chapter.md): pilot draft with linked, pinnable experimental models for both figures; no independent review or reader testing yet.
- [Chapter 2 — The Control Design Cycle](chapters/02-the-control-design-cycle/chapter.md): pilot draft with linked, pinnable figure experiments; independent review and reader testing pending.
- [Chapter 3 — Systems, Signals, and Feedback](chapters/03-systems-signals-and-feedback/chapter.md): pilot draft with linked, pinnable figure experiments; independent review and reader testing pending.
- [Chapter 4 — Describing Change](chapters/04-describing-change/chapter.md): pilot draft with linked, pinnable figure experiments; independent review and reader testing pending.
- [Chapter 5 — From Change to Transfer Functions](chapters/05-from-change-to-transfer-functions/chapter.md): pilot draft with linked, pinnable figure experiments; independent review and reader testing pending.
- [Chapter 7 — Electrical and Electromechanical Plants](chapters/07-electrical-and-electromechanical-plants/chapter.md): pilot draft with linked, pinnable figure experiments; independent review and reader testing pending.
- [Chapter 12 — First-Order Dynamics](chapters/12-first-order-dynamics/chapter.md): pilot draft with independent technical review confirmed, a linked figure experiment, and reader testing pending.

Chapter 1 is the no-prerequisite entry point, Chapter 2 requires Chapter 1, Chapter 3 requires Chapters 1 and 2, Chapter 4 requires Chapters 1–3, and Chapter 5 requires Chapter 4. Chapter 7 requires Chapters 4–5 and does not depend on Chapter 6. Chapter 12 formally requires Chapters 5 and 8; Chapter 5 is present, but Chapter 8 is not included. Starting Chapters 1–5 is necessary but not sufficient to make Chapter 12 ready for its place in the sequence; the remaining prerequisite chapters are not yet drafted.

The first learner-facing practice application is maintained separately. The shared outer workspace README explains how to reach it and which `AGENTS.md` applies.

The thirteen numbered figures in Chapters 1, 2, 3, 4, 5, 7, and 12 link to optional offline **figure experiments** in the learner workspace; the Chapter 3 opening sketch also links to Experiment 3.1. Each experiment can pin its live image to the top of the viewport while the controls are adjusted. In the HTML edition, the link on each figure opens the experiment in a new tab; each numbered figure also has its own Experiment instruction. The numbered figures' stable mapping is in [`figure-links.json`](figure-links.json). The current links use workspace-relative paths; `publicBaseUrl` remains `null`, so print QR codes and public links are deferred until a host is chosen.

## Build stage

The pilot edition can be built as one HTML file and one PDF from the chapter packages. The build is configured by [book/book.json](book/book.json) and the pilot note in [book/front/pilot-note.md](book/front/pilot-note.md). It contains only Chapters 1, 2, 3, 4, 5, 7, and 12, Appendix B (Laplace and z-transform tables), and Appendix G (draft answers); it is not the complete 37-chapter book.

Requirements:

- Python 3.10 or newer, with the packages in [`tools/requirements.txt`](tools/requirements.txt);
- Node.js 18 or newer (the build uses the vendored KaTeX runtime to render mathematics as static MathML);
- Chrome, Edge, or Chromium for the PDF print.

Install the Python dependencies once, then run the stage:

```powershell
python -m pip install -r tools/requirements.txt
python tools/build.py
```

The stage writes:

- `book.md` — the compiled single-file Markdown, with LaTeX math preserved;
- `book.html` — the static HTML edition with rendered MathML, contents, and reading links;
- `book.pdf` — a 6 × 9 in PDF with contents page numbers, page folios from the Contents onward, and a chapter-level outline.

The build reads `chapter.md`, the configured appendices, and the configured answers sources from the chapter packages. It deliberately excludes chapter briefs, reviews, reader-test records, source PDFs, and source summaries. The generated files are build artifacts and are ignored by Git. The final KDP no-links interior and index pass is not part of this pilot build.

The manifest records no author or publisher because none has been supplied; those fields are omitted rather than invented. The ISBN is “To be assigned at print” and the draft trim is 6 × 9 in. The manifest's `trim` field drives the print page size; the current layout uses 0.75 in margins.

## Chapter package layout

Chapter pilots live under `chapters/NN-slug/`:

- `brief.md` — plan, outcomes, sources, risks, and evidence needs.
- `chapter.md` — the manuscript draft.
- `answers.md` — draft answers that will move to the answer appendix at final assembly.
- `review.md` — review status, findings, and open actions.
- `reader-test.md` — the target-reader test protocol and any recorded results.
- `figures/` — original figures for the chapter.

The book root also contains [`figure-links.json`](figure-links.json), which maps the numbered figures to their optional experiments and records the future public base URL. Chapters 1, 2, 3, 4, 5, 7, and 12 are the current pilots for that pattern.

The current pilots are [Chapter 1](chapters/01-why-control-matters/), [Chapter 2](chapters/02-the-control-design-cycle/), [Chapter 3](chapters/03-systems-signals-and-feedback/), [Chapter 4](chapters/04-describing-change/), [Chapter 5](chapters/05-from-change-to-transfer-functions/), [Chapter 7](chapters/07-electrical-and-electromechanical-plants/), and [Chapter 12](chapters/12-first-order-dynamics/).

## Reference material

The five source PDFs remain in [`references/`](references/) for local study, but they are excluded from Git by `.gitignore` because they are third-party copyrighted books. The tracked chapter-level summaries record their structure, mathematical/visual character, limitations, and provenance. Do not publish or redistribute the PDFs without permission.

For concept lookup, start with [`references/index.json`](references/index.json); [`references/index.csv`](references/index.csv) is a flat export of the same records. The JSON index links 55 concepts to 1-based PDF page ranges, marks primary versus supporting sources, and records the back-of-book index locations where the supplied PDFs have them. The schema, page offsets, and limits are documented in [`references/README.md`](references/README.md).

## Working rules

Follow [AGENTS.md](AGENTS.md). It defines how chapters are planned, built, tested, and released, including the companion-app and AI-mentor gates. The public success bar is reader learning, technical correctness, and explicit limits—not page count.

## Rights

No public licence has been chosen for this book project. Source books and any future quoted material remain subject to their original rights.
