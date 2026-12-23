# PDSA Review Record — Chapter 2 The Control Design Cycle

| Field | Value |
|---|---|
| Chapter | 2 — The Control Design Cycle |
| Draft | 0.1, pilot |
| Status | Draft; no quality gate is marked passed |
| Companion pages | Two optional figure experiments; no scored practice app or mentor pack |
| Gate status | G0 brief drafted; G1 technical, G2 learning, and G4 production not passed; G3 not applicable because there is no scored practice app |
| Reader test tail | Protocol revised and not yet run |

## Plan

**Teaching hypothesis.** A reader who has completed Chapter 1 can learn to separate a need, requirement, specification, constraint, and solution; turn an owner's wish into a testable requirement and test plan; use the five-stage cycle and explain when evidence sends work back; choose a model for a stated decision; and write a one-page design brief without choosing a controller, architecture, or gain.

**Evidence that would support the hypothesis.**

- At least 80% of target readers classify the Exercise 1 statements correctly and rewrite a vague request into a measurable requirement with at least one stated condition.
- At least 80% identify the missing door test, the incomplete seven-day record, and the missed 95% target in Exercise 7.
- At least 80% compare two candidate approaches and name the evidence and design-review decision they would request without choosing a gain.
- At least 80% produce a compact brief that includes a need, measurable criterion, constraints, assumptions, test plan, and open questions, and leaves the controller and gain unchosen.
- At least 80% name three missing elements in the gain-first plan and notice that a stuck sensor cannot be judged from a normal-day record.
- No reader is blocked by an unstated prerequisite or an unresolved terminology conflict.

**Likely difficulties and risks.**

- “Need,” “requirement,” “specification,” “constraint,” and “solution” are easy to conflate.
- A process chapter can read as management advice unless every claim stays tied to the greenhouse and to testable evidence.
- A one-page brief may encourage a false impression of completeness; the test plan must make the remaining evidence visible.
- Cold-start and sensor-fault cases can imply safety claims. The worked numbers are constructed targets, not real design advice.
- An AI assistant can sound authoritative while inventing a constraint, a measurement, or a controller.
- The supplied sources support design-process concepts and vocabulary but must not be overstated as supplying this chapter's own testing sequence.

## Do

**Built.**

- `brief.md`, `chapter.md`, `answers.md`, this review record, `reader-test.md`, and the two original SVGs.
- `figure-labs/02.1-design-cycle/` and `figure-labs/02.2-specification-ladder/` in the learner workspace: static pages, deterministic UMD models, shared-UI pinning, specifications, and Node tests.
- Chapter 2 in the 6 × 9 in pilot edition, with the chapter answer source in Appendix G.

**Checks performed.**

- **Source check.** Read the relevant Nise 1.5, Ogata 1.4, Dorf and Bishop 1.4–1.5 and 1.9, and Sundaram chapter 1 material. No source figure, table, wording, or exercise was copied. The source attribution now assigns the design-process and iteration frame to Nise and Dorf and Bishop and keeps Sundaram for system/feedback vocabulary and course context.
- **Terminology and prerequisite check.** The chapter avoids calculus, differential equations, transfer functions, PID, and gain tuning. The need-to-requirement-to-specification distinction was tightened; the Chapter 1 “control goal” mapping was recorded; and “tolerance,” “confounds,” “replicates,” “noise,” and “stable” were replaced where they exceeded the reader's current vocabulary.
- **Worked-example check.** The base Frame brief is a compact one-page artifact (214 words in the source) with baseline, seven-day test period, risk detection/reduction, concrete cold-start and fault rules, a cutout threshold, and a stop condition. The sample says its values are constructed. The applied answer is a compact second sample for the fixed north-wall sensor and 30-minute door opening.
- **Safety check.** The chapter states that fault cases use simulation or a supervised low-energy setup, that the independent cutout must not be bypassed, and that a real greenhouse needs competent supervision. The constructed stop and cut-out values are labelled as teaching targets.
- **Figure check.** Figure 2.1 now includes Frame assumptions and shows a failed-test return to Model or Design and a review return to Frame. The caption, alt text, SVG description, and lab 2.1 parity note match. Figure 2.2 retains the all-four-test-conditions example. Both SVGs were rendered in the 6 × 9 in build and inspected.
- **AI check.** The optional mentor prompt is short, model-agnostic, and constrained. It now tells the reader to redact names, addresses, commercial details, crop/owner information, and credentials. The constructed Audit the AI item is solvable with no live AI; the no-AI route and disclosure note are present. The prompt was not tested with a live mentor.
- **Lab tests.** `npm test` in `control-systems-lab/` ran 64 tests, all passing: the existing app and mentor checks, Chapter 1 labs, 17 Figure 2.1 checks, and 16 Figure 2.2 checks. The tests cover model determinism, presets, stage/evidence counts, the Frame-assumption addition, offline/no-network/no-storage/no-AI rules, accessible labelled controls, and pinned-image structure.
- **Narrow-layout check.** The two new pages were loaded through Chrome DevTools device emulation at 320, 360, and 390 CSS px. Each reported `scrollWidth` equal to the viewport, the live image appeared before the controls, and pin/unpin left the live panel sticky with the unpin control visible. The page-level tests also exercise the pin structure and offline rules.
- **HTML link check.** The build postprocessing adds `target="_blank" rel="noopener"` to figure-image and Experiment links that point to `control-systems-lab/figure-labs/`. The generated HTML was checked for all four experiments (eight links: one image and one text link for each figure). PDF printing is unaffected.
- **Build check.** `python tools/build.py` passed with 78 pages at 432 × 648 pt, five PDF outline entries, and Appendix G containing Chapter 2 answers. The base worked brief fits on one 6 × 9 page.
- **AI review.** A fresh reviewer read the package before the final edits and identified no critical defects and six major findings. Those findings and their disposition are recorded under Study. This was an AI review, not target-reader evidence and not a gate approval.

## Study

**Fresh-review findings.** The review identified the following major issues: (M1) the worked brief was not one page, and its test plan omitted a baseline, a test-week definition, and risk detection/reduction; (M2) cold-start and stuck-sensor acceptance rules were placeholders, with no safe state or upper limit; (M3) Figure 2.1 showed only one return path and omitted Frame assumptions; (M4) Exercise 7 compared “percentage of readings” with “percentage of occupied minutes”; (M5) the review record was missing and the governing book-level pilot set was inconsistent; and (M6) the practice set lacked a two-approach comparison, an explicit return-stage decision, and a calculation item.

**Disposition.**

- M1: the base brief is now a compact one-page artifact (214 words); its test week, baseline, risks, and concrete failure rules are present. The applied answer is also compact, but at 275 words it still spans more than one 6 × 9 page; the base example is the genuine one-page specimen. The teaching-length label was removed.
- M2: the chapter and both samples now state cold-start entry, stuck-high/stuck-low simulation, alarm and fail-safe timing, an independent high-temperature cutout threshold, and a stop condition. The safe state and its limits are explicit.
- M3: Frame assumptions were added to Figure 2.1 and the lab; the text, caption, SVG description, and lab parity notes now describe the Test-to-Model/Design and Learn-to-Frame returns consistently.
- M4: Exercise 7 now reports percentages of occupied minutes from five-minute samples; the exercise states the seven-day requirement. The answer and reader-test key were aligned.
- M5: this review record was created. The AGENTS.md book-level pilot set and the stale OUTLINE manuscript status still conflict with the current 1, 2, 12 pilot; that is a book-owner decision and was not changed here.
- M6: Exercises 9 (comparison of two candidate approaches and next review decision) and 10 (percentage calculation and sampling interpretation) were added. The chapter now restates the five outcomes, the Exercise 7 and reader-test protocol cover the comparison and return-stage outcomes, and the exercises span calculation, diagnosis, design comparison, and the applied brief.

**Additional fixes from the same report.** The applied-work conditions now distinguish the new requirements from the base constraints; the low-voltage-control wiring clarification is in the brief; Exercise 4 no longer proposes replacing the fixed heater; the reader-test timing and 80% thresholds were corrected; “review rubric” was changed to “review checklist”; and the source attribution for Sundaram was narrowed.

**Findings still open.**

- No independent human technical or learning review has been completed.
- The applied answer sample is 275 words and spans more than one 6 × 9 page, although the base worked brief fits one page and both are compact.
- No target reader has run the protocol; the 80% criteria are plans, not results.
- The book-owner conflict over the pilot set remains: `AGENTS.md` still names Chapters 1, 12, 19 and `OUTLINE.md` still says manuscript chapters are not drafted, while the current pilot manifest and README describe Chapters 1, 2, 12.
- Chapter 2 has no scored practice app, so the outline's companion-workspace launch and session-export introduction does not have an app-specific home here. It is deferred to a chapter with a scored app, or to a book-owner scope decision.
- The smallest labels in Figures 2.1 and 2.2 are small at the 6 × 9 in text width. They remain legible and the dynamic experiments provide a larger view, but this is a production polish item.
- The figure labs' optional experiment pattern is automated-tested but has not been tested with target readers or with the live mentor.

## Act

**Decision.** Keep Chapter 2 as a pilot draft. Do not mark it complete or pass G1, G2, or G4. Keep the fixed figure-lab experiments linked; they are optional and do not replace the chapter or its evidence.

**What changed.** The chapter and answer text were revised for the fresh-review findings, the figure/lab parity was aligned, and the HTML experiment links open in a new tab. No book-level pilot-set change was made without owner approval.

**Next tests.**

1. Book owner: reconcile the 1, 2, 12 pilot set and the manuscript status in `AGENTS.md` and `OUTLINE.md`, or decide to restore the original pilot set.
2. Independent technical and learning review of the revised chapter, including the safety wording and answer samples.
3. Target-reader sessions under the revised protocol, with n and results recorded.
4. Decide whether Chapter 2 needs a short workspace/mentor introduction even though it has no scored app.
5. Before print release, set a public base URL, generate QR codes if used, and complete the final figure-label/legibility pass.

This record does not mark a gate passed and does not replace target-reader evidence.
