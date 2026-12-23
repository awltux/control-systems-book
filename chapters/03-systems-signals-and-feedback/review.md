# PDSA Review Record — Chapter 3 Systems, Signals, and Feedback

| Field | Value |
|---|---|
| Chapter | 3 — Systems, Signals, and Feedback |
| Draft | 0.1, pilot |
| Status | Draft; no quality gate is marked passed |
| Companion pages | Two optional figure experiments; no scored practice app or mentor pack |
| Gate status | G0 implementation plan approved for drafting; G1 technical, G2 learning, and G4 production not passed; G3 not applicable because there is no scored practice app |
| Reader test tail | Protocol drafted; not run |

## Plan

**Teaching hypothesis.** A reader who has completed Chapters 1 and 2 can separate a physical variable from its measurement, name the signals and units in a feedback loop, compare unity and non-unity feedback correctly, place disturbances and measurement/actuator faults at their actual entry points, explain what a feedforward path can and cannot predict, and turn a verbal loop description into a testable signal map without choosing a controller or a gain.

**Evidence that would support the hypothesis.**

- At least 80% of target readers name the reference, measured variable, measurement, error, control signal, actuator, plant, output, disturbance, noise, and one controller signal.
- At least 80% convert the motor comparison correctly and distinguish the 1.0 V controller error from the 100 rpm physical shortfall.
- At least 80% diagnose the unit, signal-role, and sign/scaling errors in a constructed diagram.
- At least 80% locate process disturbance, sensor noise, sensor bias, actuator bias or saturation, sensor lag, and scaling error at the correct path.
- At least 80% add a feedforward path with a stated model, sign, and limitation while keeping feedback.
- At least 80% complete the central applied signal-map task unaided (no substantive hints) and produce a map that another person can follow, including units, comparison signs, fault entry points, and one feedforward path.
- No reader is blocked by an unstated prerequisite or an unresolved term.

**Likely difficulties and risks.**

- Reference, set point, controlled variable, measurement, error, and tracking error are easy to conflate.
- A non-unity feedback path is normal, but the comparison can be made in volts or in output-equivalent units; the distinction between the controller's error signal and the physical shortfall is easy to miss.
- A disturbance is a physical input, while noise and bias corrupt a measurement or a delivered action. A door sensor is a feedforward measurement, not the temperature feedback sensor.
- Feedback can observe an effect without knowing its cause; a simple signal map can look complete while omitting a fault path.
- A signal vocabulary can become a terminology list unless the unit conversion, fault table, and applied maps require decisions.
- The two numbered static figures are dense at the 6 × 9 in text width; the figure experiments provide a larger view.
- An AI assistant can produce fluent unit violations, confuse a sensor with the controlled variable, or treat feedforward as a replacement for feedback.
- The chapter is a pilot and has no scored practice app or mentor pack. The two figure experiments are optional and are not a practice-app acceptance route.
- The supplied Burns text is unreliable in extraction; the cited pages were checked as page images.
- The book-owner pilot set conflicts with `AGENTS.md` and `OUTLINE.md`; those documents were not changed here.

**Scope and approval.** The implementation plan approved by the owner added Chapter 3 to the working 6 × 9 in pilot (scope Chapters 1, 2, 3, and 12), called for two numbered original figures and two optional figure experiments, and excluded a new scored app and mentor pack. The approved plan named eight exercises; the draft has nine because Exercise 9 (Explore) was added to cover the GOAL exercise ladder's explore level. The additional item is recorded here as a small scope addition. The opening diagnostic sketch was added after the pilot review to supply the drawing described in the chapter's first paragraph and is recorded below. The existing `AGENTS.md`/`OUTLINE.md` pilot-set wording remains an owner decision.

## Do

**Built.**

- `brief.md`, `chapter.md`, `answers.md`, this review record, `reader-test.md`, an opening diagnostic SVG sketch, and two original numbered SVG figures.
- The opening sketch: a four-box greenhouse loop with every arrow labelled “temperature,” supplying the drawing described in the chapter's first paragraph.
- Figure 3.1: a motor speed loop with a non-unity tachometer, a scaled reference, an error signal, load-torque disturbance, and tachometer noise.
- Figure 3.2: a greenhouse temperature-feedback loop with a separate door-state feedforward path.
- Chapter 3 in the 6 × 9 in pilot edition, with its answers in Appendix G.
- `figure-labs/03.1-loop-signals/` and `figure-labs/03.2-feedforward/` in the learner workspace: deterministic UMD models, shared-UI pinning, specifications, and Node tests. 03.1 keeps a static snapshot diagram and adds a separate illustrative fixed-parameter time view. 03.2 keeps its topology check and adds an illustrative time comparison of the five configurations, plus selected-configuration graphs of temperature error, feedback and feedforward corrections, door measurement, and heater power. Its flow diagram and time graphs are behind tabs in one pinnable panel. Both pages are optional, offline, and no-AI.

**Checks performed.**

- **Source check.** Read Nise 1.3, Ogata 1.2–1.3, Dorf and Bishop 1.1, 1.3, and 4.2–4.4, and Sundaram chapters 1 and 10. Checked the cited Burns sections 1.2–1.3 against rendered page images because the extracted text is unreliable. Dorf 4.2 is used only for the tracking-error definition it states under unity feedback; non-unity feedback and the actuating-signal vocabulary are cross-checked against Nise 1.3 and Burns 1.2.3/1.3.1. No source figure, table, wording, or exercise was copied. The opening sketch, the two numbered figures, and both labs are original drawings or redrawings.
- **Terminology and prerequisite check.** The chapter defines signal, reference, controlled variable, measurement, error, control signal, actuator, actuator action/plant input, plant, output, disturbance, noise, additive bias, multiplicative scaling/gain error, stuck, saturation, lag, comparison-scaling error, and model error. It uses simple scaling arithmetic only: no calculus, differential equations, transfer functions, Laplace methods, PID, or controller tuning.
- **Arithmetic check.** The worked motor values are consistent: 1000 rpm × 0.010 V/rpm = 10.0 V; 900 rpm × 0.010 V/rpm = 9.0 V; 10.0 − 9.0 = 1.0 V; the physical shortfall is 100 rpm. The 100 rpm and 1.0 V expressions are two encodings of that shortfall. The greenhouse exercise uses 20 °C × 0.10 V/°C = 2.00 V; 2.00 − 1.85 = 0.15 V, representing 1.5 °C.
- **Exercise-ladder check.** Nine exercises cover concept, calculate, diagnose, classify/predict, design (feedforward and scaling), applied signal maps, and a safe everyday Explore. Answers are in `answers.md`; the applied answer gives two structured signal maps and a checklist.
- **AI check.** The optional mentor prompt asks for one question at a time about ambiguities in a greenhouse-loop explanation, constrains the assistant against redesign or controller proposals, and leads to a redraw and comparison. The Audit the AI item is a constructed motor/door example with unit, arithmetic, signal-role, feedback/feedforward, and evidence errors. The no-AI route, privacy redaction, and disclosure note are present. No live mentor service was tested.
- **Figure check.** All three SVGs were rendered at their native sizes and in the 6 × 9 in build and inspected for labels, arrows, units, and clipping. After the fresh review, the main block labels were enlarged to 22 units, the Figure 3.1 title to 26, and support text/notes to 18–20; Figures 3.1 and 3.2 were re-rendered. The opening sketch was added after review and inspected in the PDF; it uses large labels and states the same “temperature” word on each arrow. The static figures and the experiment presets share the same topologies and values. The figures use `<title>`/`<desc>` and alt text. The notes remain the smallest text (about 6.1–6.8 pt at trim), so a final print proof is still a production check.
- **Lab tests.** The two new lab packages passed 33 and 35 checks respectively: the Figure 3.1 snapshot model (24), the Figure 3.1 illustrative time model (9), the Figure 3.2 topology model (23), and the Figure 3.2 illustrative time model (12). The full learner-workspace suite passed **201 tests**: App 12.1 and mentor-mode checks and all eleven figure-lab suites for Chapters 1, 2, 3, 4, 5, and 12. Tests cover model IDs/versions, defaults, Figure presets, units, faults, presets, invalid-input fallback, determinism, the illustrative time models and four fault paths/configuration comparisons, offline/no-network/no-storage/no-AI rules, labelled controls, live regions, SVG accessibility, tab semantics, combined-panel pinning, and pin controls.
- **Browser check.** Both pages were loaded from `file://` in headless Chrome at 1280 and at 320, 360, and 390 CSS px. The pages reported no horizontal overflow, no runtime or console errors, and only local `file://` resources. Presets changed the model and image; the Figure 3.1 rpm preset produced a 100 rpm error, and the Figure 3.2 door-not-measured preset made the feedforward path inactive and raised its warning. The Figure 3.2 flow and time views were exercised in their tabs for feedback-only, feedforward-only, reversed-sign, door-not-measured, reset, and pin/unpin; graph labels and readouts updated. Tab selection, keyboard Left/Right and Home/End, and the combined pinned panel were exercised; the pinned time panel became internally scrollable at shorter viewports. Pin/unpin changed the control state and sticky panel. The parent's DevTools check independently confirmed no overflow at 320, 360, and 390 px.
- **HTML link check.** All 23 generated links to figure experiments have `target="_blank"` and `rel="noopener"`: 22 links for the eleven numbered figures (one image link and one Experiment link per figure) plus the opening-sketch link to Experiment 3.1. The current links use workspace-relative paths; `publicBaseUrl` remains `null`.
- **Build check.** `python tools/build.py` passed with **167 pages**, a 432 × 648 pt page box (6 × 9 in), eight outline entries, Chapter 3 starting at page 45, Chapter 4 at page 68, Chapter 5 at page 90, Chapter 12 at page 108, Appendix G at page 125, and the Chapter 3 answer source present. The opening sketch is on page 45; Figures 3.1 and 3.2 are on pages 53 and 59. The six-chapter preface fits on one page. Generated files are ignored.
- **Documentation check.** The book manifest, figure registry, book README, pilot note, shared root README, learner workspace README, figure-labs README, shared UI comment, and package test command all name Chapters 1, 2, 3, 4, 5, and 12 and eleven figure experiments. The pre-existing uncommitted Chapter 1 wording edit was left untouched.

## Study

**Fresh-review findings.** A fresh internal consistency review was obtained on 23 December 2026. It found **no critical issues and six major findings**: (M1) additive bias and multiplicative scaling/gain error were conflated, and sensor stuck was not classified; (M2) the chapter incorrectly separated actuator action from plant input; (M3) the Exercise 3 answer claimed a missing controller and missing subtraction that the exercise did not contain; (M4) the reader-test scoring grid could not evidence all outcomes or compute its 80% thresholds, and the central task was not explicitly unaided; (M5) source attribution overstated what Dorf 4.2 supports for non-unity feedback and cited the wrong Dorf section for general block-diagram material; and (M6) figure labels were too small at 6 × 9 in. The review also identified minor wording, exercise, figure-label, timing, coverage, and document-consistency issues. It did not review the lab pages (those were checked separately) and did not approve a gate.

**Disposition.**

- M1: bias is now defined as additive; scaling/gain is multiplicative; sensor scaling, sensor stuck, actuator scaling, and actuator saturation are separate rows; Exercise 4 has cases (h)–(j); Exercise 5 predicts actuator scaling and saturation; the brief outcome and chapter table were updated.
- M2: the control signal is now distinguished from the actuator's output/plant input; the Exercise 1 answer identifies the 60% command and the 2.4 kW delivered action.
- M3: the Exercise 3 answer no longer invents a missing controller or subtraction; it lists the present unit, measurement-as-command, missing comparison-scale, undefined controller-output, and actuator-labelling defects.
- M4: the reader-test was rewritten with C1–C7 scoring criteria, a per-participant 0–3 grid, an explicit rule that only unaided score 3 meets the 80% criteria, a 30-minute central task in a 90–100-minute session, a complete materials/map field list, and a printed Exercise 3 stimulus that states the subtraction and controller are present.
- M5: the source map now uses Dorf 1.1 for the general block diagram, Dorf 4.2 only for the tracking-error definition under unity feedback, and Nise 1.3/Burns 1.2.3 and 1.3.1 for non-unity and actuating-signal vocabulary; Burns is cited as pp. 18–21.
- M6: main figure labels were enlarged from 14–17 to 18–22 units, notes to 18–20, and the figures were re-rendered and inspected; a final print proof remains a production check.
- Minor findings: negative-feedback wording now distinguishes reverse-acting devices with matched controller sign; unity/non-unity and the 100 rpm/1.0 V coincidence are explicit; the Nise actuating-signal term is introduced; Figure 3.1 now shows the 10.0 V and error values and states unspecified command/drive units; Figure 3.2 now shows the feedforward plus sign and °C comparison; the review record exists; the reader-test timing changed to 30 minutes; the Exercise 7 answer follows the stated voltage-input premise; the Audit explanation says 991 is a meaningless result of unlike units; the applied-map note matches the supplied 0.15 V map; the feedforward wording and “before pasting” text were corrected; and the pilot note now says the shared-path links are present while public URLs/QR codes are pending.
- Not changed here: Chapter 1's “measured value is the system’s output” wording (outside this chapter and colliding with a pre-existing uncommitted Chapter 1 edit); the AGENTS/OUTLINE pilot-set conflict; the OUTLINE's Chapter 3 source-map entry; and a visible internal title on Figure 3.2 (the caption supplies the title). These are recorded as follow-ups.

**Post-review enhancement — Experiment 3.1 time view.** At the book owner's request after this review, Experiment 3.1 was extended without changing the static Figure 3.1 diagram or its snapshot model. The page now adds a separate illustrative closed-loop time view with four measurement-point lanes, a fixed controller/motor, fault injection at t = 2.0 s for all four fault paths, and a labelled event banner/vertical marker. The controller and load/actuator magnitudes are illustrative, not a design. The book's Experiment 3.1 text, the chapter brief, the lab specification, and the time model/tests were updated; no quality gate is marked passed by this addition.

**Post-review correction — Chapter 3 opening sketch.** The chapter's first paragraph described a team's sketch with every arrow labelled “temperature” but did not include that sketch. The paragraph now introduces the opening sketch, which is provided as `figures/opening-sketch-too-many-temperatures.svg` and links to Experiment 3.1. The sketch adds the visual that the opening problem describes, and the book README's figure count and the chapter brief's asset record were updated accordingly. At the time of the addition the build remained 113 pages; the current six-chapter build is 167 pages. No quality gate is marked passed by this addition.

**Post-review enhancement — Experiment 3.2 time view.** At the book owner's request after this review, Experiment 3.2 was extended without removing its topology check. It now adds a five-configuration temperature comparison and a selected-configuration graph of door measurement, temperature error, feedback correction, feedforward correction, and total heater power. The fixed illustrative plant uses a 600 W actual door loss and a 500 W feedforward model; the difference shows why feedforward alone cannot remove model error. The book's Experiment 3.2 text, chapter brief, lab specification, lab page, and time model/tests were updated. No quality gate is marked passed by this addition.

**Post-review update — Experiment 3.2 tabbed panel.** At the book owner's request after the time graphs were added, Experiment 3.2's flow diagram and time graphs were moved into one panel behind **Flow diagram** and **Time graphs** tabs. The panel pin now pins the combined panel; when the pinned time view is taller than the viewport it scrolls internally so both graphs remain reachable. Tab semantics, keyboard selection, pin labels, and all “separate time view” wording were updated in the page, model messages, specification, chapter, brief, and tests. The book's Experiment 3.2 text and chapter brief describe the tabbed panel. No quality gate is marked passed by this addition.

**Findings still open.**

- No independent human technical or learning review has been completed.
- No target reader has run `reader-test.md`; the 80% criteria are plans, not results.
- The AI mentor activity has not been tested with a live assistant that is unhelpful or wrong; the constructed Audit item and the no-AI route are present but untested in use.
- The learner-workspace AGENTS.md labels this repository as mentor mode; the developer/authoring work here was performed under the explicit cross-project request and book-owner plan, not as a learner session. This is a process note, not a learner-facing claim.
- The book-owner conflict over the pilot set remains: `AGENTS.md` still names Chapters 1, 12, 19 and `OUTLINE.md` still says manuscript chapters are not drafted, while the current pilot manifest and README describe Chapters 1, 2, 3, 4, 5, and 12.
- Chapter 3 has no scored practice app, so the outline's companion-workspace launch and session-export introduction has no app-specific home here. It remains deferred.
- The figure notes are now larger but still small (about 6.1–6.8 pt at trim); a print proof remains a production check. Figure 3.2 relies on its caption for a title.
- Chapter 1's “measured value is the system’s output” wording contradicts this chapter's physical-output/measurement distinction; it was not edited because of scope and the pre-existing uncommitted Chapter 1 edit.
- The two new labs have automated tests and browser checks; they have not been tested with target readers or with a live mentor.

## Act

**Decision: keep as a pilot and standardise the signal-map pattern.** The chapter and both experiments are usable for review. Do not mark G1, G2, or G4 passed. The two figure labs fit the existing optional-experiment pattern; no scored app or mentor pack is added.

**Changes made from plan.** Added Exercise 9 to satisfy the explore level; expanded the fault taxonomy to separate additive bias, multiplicative scaling, stuck measurements, and actuator limits; corrected the source attribution for Dorf, Nise, and Burns; rewrote the reader-test scoring and central-task rules; enlarged both figures and added the missing units, signs, and values; corrected the Exercise 3, 5, 7, and 8 answers; and aligned the mentor prompt with the OUTLINE's greenhouse-loop explanation and redraw activity. The two experiments were added to the learner-workspace package test command.

**Next tests.** Independent technical and learning review; target-reader sessions under `reader-test.md`; a live AI mentor test with an unhelpful/wrong response; and book-owner resolution of the pilot-set conflict.

**Gate status.**

| Gate | Status | Evidence or remaining work |
|---|---|---|
| G0 — Plan | Approved for drafting | Implementation plan approved by the owner; brief, source map, outcomes, and test plan drafted. |
| G1 — Technical | Not passed | Arithmetic, units, source map, and lab models checked; independent human technical review remains. |
| G2 — Learning | Not passed | Cold-read/internal exercises and reader-test protocol; target-reader evidence remains. |
| G3 — Companion | Not applicable | No scored practice app or mentor pack; figure experiments were checked separately. |
| G4 — Production | Not passed | Build, links, figures, rights/originality, safety, privacy, and twenty-three experiment-link checks recorded; independent review and production sign-off remain. |

**Open actions.** Run the target-reader protocol; obtain independent technical and learning review; test the mentor prompt with a live, potentially unreliable assistant; decide whether the figure experiments need a portable app-style spec or mentor material; and resolve the AGENTS/OUTLINE pilot-set conflict.
