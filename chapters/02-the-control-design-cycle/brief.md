# Chapter Brief — 2 The Control Design Cycle

| Field | Value |
|---|---|
| Status | Pilot draft; fresh review report recorded in review.md; independent technical or learning review and target-reader testing not yet completed |
| Chapter type | Core |
| Prerequisites | Chapter 1 |
| Companion pages | Two optional figure experiments (Figures 2.1 and 2.2); no scored practice app |
| Source map | N 1.5; O 1.4; D 1.4–1.5, 1.9; S 1 |

## Reader and prerequisites

The reader has completed Chapter 1 and can name a control goal, controlled variable, reference, sensor, controller, actuator, plant, and disturbance. They can distinguish feedback from an open-loop schedule and can read simple inequalities such as “between 18 °C and 22 °C.”

No calculus, differential equations, transfer functions, matrices, programming, or controller-tuning background is required. Chapter 2 is deliberately about the order of engineering decisions before those tools appear.

The reader can:

- state a measurable success criterion instead of a vague wish;
- separate a requirement from a proposed solution;
- explain the difference between a need, a specification, a constraint, and a design choice; and
- describe a loop using the Chapter 1 vocabulary.

## Purpose and outcomes

The opening is a design meeting that starts at the wrong place: someone wants to choose a controller gain before the team has defined success, measured the greenhouse, or agreed on the constraints. The chapter explains why a gain cannot be judged until the goal, plant, measurement, action, and test are described.

By the end, the reader can:

1. turn a vague need into measurable objectives, acceptance criteria, and explicit constraints;
2. state assumptions and distinguish a requirement from a proposed solution;
3. use the Frame → Model → Design → Test → Learn cycle and explain when evidence requires a return to an earlier stage;
4. choose a model with a stated purpose, assumptions, validation, and limits; and
5. plan an evidence-based design review and write a one-page design brief for the greenhouse loop without choosing a controller or gain.

The central task is to write a one-page design brief for the greenhouse temperature loop under stated constraints, including a test plan and an open-questions/risk section. The brief must not choose a controller, an architecture, or a gain.

This chapter prepares the reader for the signal and feedback language of Chapter 3, the plant modelling of Chapters 6–10, and the full design reviews of later parts. It does not supply the Chapter 5 and 8 prerequisites of Chapter 12.

## Teaching plan

- **Driving problem:** why is “choose a controller gain” the wrong first step?
- **Opening:** a greenhouse meeting proposes a controller gain and a correction before measurable success criteria, a model, a sensor arrangement, or a test have been agreed. The team cannot tell whether a setting is good, bad, or irrelevant.
- **Concept sequence:** needs versus requirements and solutions; measurable specifications; constraints and risk; model choice and assumptions; candidate architectures and trade-offs; test evidence; iteration and design review; AI question-generation, verification, and disclosure.
- **Mathematical on-ramp:** none. The chapter uses ordinary language, simple inequalities, percentages, and a one-page specification template. Equations and dynamics arrive in Chapter 4 and later.
- **Visuals:** an original five-stage design-cycle diagram and an original need-to-requirement ladder. Both are original project material and link to optional offline experiments.
- **Figure experiments:** Figure 2.1 links to a process model that lets the reader inspect the cycle and change whether each stage's evidence is present. Figure 2.2 links to a specification-ladder model that changes requirement quality, test coverage, constraints, and solution timing. Both are deterministic, offline, pinnable, and no-AI; neither is a greenhouse simulation.
- **Worked example:** a complete one-page greenhouse brief, clearly labelled as constructed and illustrative, that leaves the controller and gain unchosen.
- **Applied work:** rewrite the brief for a changed greenhouse situation (fixed north-wall sensor, existing heater that cannot be replaced, and recovery after a door opening). The reader must keep the controller unchosen and state what still needs testing.
- **Part Project link:** Part I Project — The first loop. Chapter 2 supplies the goal, specification, constraints, and test-plan structure the project requires; it does not complete the comparison of two architectures.
- **Companion pages:** two optional figure experiments in `control-systems-lab/figure-labs/`. There is no scored practice app and no app-specific mentor pack.
- **Mentor use:** ask an AI assistant for questions that expose missing constraints, assumptions, and test evidence, not for a controller or a finished goal. Then verify each question against the brief and the chapter's review questions. The Audit the AI item supplies a constructed gain-first plan for critique; a no-AI route and a disclosure note are included.

## Practice and evidence

- **Exercise ladder:** classification; requirement rewriting; conflict diagnosis; model choice; test planning; critique of a gain-first plan; interpretation of incomplete evidence; the applied one-page brief; comparison of two candidate approaches; and arithmetic interpretation of evidence.
- **Answers:** in [`answers.md`](answers.md), including a compact sample brief and a review checklist. The sample is illustrative, not the only acceptable answer.
- **Success evidence:** readers distinguish requirements from solutions, write measurable requirements, identify untested conditions, compare candidate approaches, and produce a brief that leaves the controller unchosen. The target-reader protocol is in [`reader-test.md`](reader-test.md). No reader test has been run.
- **Likely misconceptions:** a requirement is a solution in disguise; a controller gain is a goal; a model must be as detailed as possible; a successful demonstration is a test; a failed test means the process failed; an AI can set the goal; a test plan can be written after seeing the results.
- **Accessibility:** the figures use text labels as well as colour; the labs have keyboard controls, live text summaries, and a pin/unpin button with `aria-pressed`; the chapter uses short labels and no equation-only reasoning.

## Sources and risks

- **Primary sources:** Nise, *Control Systems Engineering*, 1.5 (PDF pp. 34–38); Ogata, *Modern Control Engineering*, 1.4 (p. 20); Dorf and Bishop, *Modern Control Systems*, 1.4–1.5 (pp. 43–46) and 1.9 (pp. 54–57); Sundaram, ECE 380 notes, chapter 1 (pp. 9–12).
- **Supplementary sources:** none needed for this draft.
- **Originality:** the design-cycle figure, ladder, greenhouse brief, tests, AI audit, and exercises are original. The design-process concepts are informed by the sources; no source figure, table, wording, or exercise is copied.
- **Technical risk:** “requirement,” “specification,” “constraint,” and “solution” are easily conflated. The chapter defines each term and revisits the distinction in a figure, a worked brief, and exercises. It does not claim that a single brief guarantees a good design.
- **Pedagogical risk:** a process chapter can feel like management training rather than control engineering. Every stage stays tied to the greenhouse loop and to the evidence a later technical chapter will need.
- **Safety risk:** no hardware is required. The chapter warns readers not to modify mains-powered heaters or defeat safety devices; real tests, if attempted later, must be simulated or supervised. The cold-start, fault, cutout, and stop values in the worked example are constructed teaching targets, not recommendations for a real greenhouse.
- **Link risk:** the current figure links use paths that work only in the shared workspace. The stable mapping is in [`figure-links.json`](../../figure-links.json); a public base URL and QR generation remain to be set before print release.
- **Rights:** no permissions are needed for the original material, figures, or experiments.
