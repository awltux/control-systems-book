# PDSA Review Record — Chapter 4 Describing Change

| Field | Value |
|---|---|
| Chapter | 4 — Describing Change |
| Draft | 0.1, pilot |
| Status | Draft; no quality gate is marked passed |
| Companion pages | Two optional figure experiments; no scored practice app or mentor pack |
| Gate status | G0 implementation plan approved for drafting; G1 technical, G2 learning, and G4 production not passed; G3 not applicable because there is no scored practice app |
| Reader test status | Protocol drafted; not run |

## Plan

**Teaching hypothesis.** A reader who has completed Chapters 1–3 can describe a
changing quantity without calculus: identify a state, input, output, and
parameter; read a rate as a slope; accumulate a net rate as an area; write a
balanced first-order equation with correct signs and units; find equilibrium;
distinguish equilibrium from zero flow; and explain linearity and superposition
for a tank and a heater.

**Evidence that would support the hypothesis.**

- At least 80% of target readers identify the tank and heater states, inputs,
  outputs, and parameters with units.
- At least 80% read a rate with quantity-per-time units and estimate an
  accumulation from a rate graph.
- At least 80% write the tank and heater balances with correct signs and check
  their units.
- At least 80% find equilibrium and choose the initial direction of change from
  the initial condition.
- At least 80% explain that the tank is linear in level and the heater is linear
  in the rise above ambient, not in absolute temperature; they can test a
  doubling or a sum of inputs.
- At least 80% complete the central two-balance sheet unaided.
- No reader is blocked by an unstated prerequisite or an ambiguous rate symbol.

**Likely difficulties and risks.**

- The word “rate” may be confused with an amount; the tank's flow and level rate
  must be distinguished.
- The derivative notation $dh/dt$ can look like a calculus demand even when the
  chapter only uses slopes and finite steps.
- Equilibrium may be misread as zero flow or the heater being off.
- The heater's absolute temperature includes an ambient offset; superposition in
  absolute temperature is not valid.
- The linear tank leak is an approximation; learners may treat it as exact plant
  physics.
- A finite-step simulation can be mistaken for an exact solution or a measurement.
- The chapter must not pre-empt Chapter 5's transfer functions or Chapter 12's
  time constant; those are forward links, not results here.
- The two figure labs are optional and are not scored practice surfaces.
- The chapter has no independent technical/learning review or reader test yet.

**Scope and approval.** The owner requested Chapter 4 after Chapters 1–3 and
approved the implementation plan. The chapter adds two numbered figures and two
optional figure experiments, with no scored practice app and no mentor pack. The
current pilot manifest is defined by `book/book.json`; GOAL, OUTLINE, and the
pilot-strategy wording in AGENTS.md were not rewritten. The earlier book-owner
pilot-set conflict remains an open item; this chapter records the scope expansion
rather than resolving it.

## Do

**Built.**

- `brief.md`, `chapter.md`, `answers.md`, this review record, and
  `reader-test.md`.
- Two original numbered SVG figures: Figure 4.1 (tank balance and default
  response) and Figure 4.2 (heater balance and default response). Two unnumbered
  banners were added later: the rate-sign banner beside the definition of
  $dh/dt$, and the accumulation-rectangle banner beside the area explanation.
- `figure-labs/04.1-tank-balance/` and
  `figure-labs/04.2-heater-balance/`: deterministic UMD models, shared-UI
  interfaces, specifications, and Node tests.
- Nine exercises spanning concept, calculation, diagnosis, balance writing,
  equilibrium, linearity, design, the applied balance sheet, and an
  audit/explore item.
- Chapter 4 in the current pilot manifest, with its answers in Appendix G; two
  figure-lab entries in `figure-links.json`; updated pilot note, book README,
  shared root README, learner README, figure-lab README, shared UI comment, and
  package test command.

**Checks performed.**

- **Source check.** Ogata chapter 2, Dorf and Bishop section 2.2, Burns sections
  2.2–2.3, and Sundaram's ECE 380 notes chapter 1 were used for the variable,
  parameter, state, input, output, balance, and linear-system vocabulary. No
  source figure, table, wording, or exercise was copied. The tank and heater
  examples, figures, banners, labs, exercises, and AI audit are original.
- **Prerequisite and scope check.** No calculus rule, Laplace transform,
  transfer function, exponential solution, time constant, or controller/tuning
  method is used. The chapter introduces rate notation as a slope, uses finite
  differences and a 0.5 s Euler step, and forward-links to Chapters 5 and 12. An
  optional boxed aside identifies the accumulation as an integral, but no
  integration rule is required to use the rectangle, sign, or units.
- **Arithmetic and unit check.** The tank balance has m³/s on both sides; the
  heater balance has W on both sides. The opening tank numbers give
  $q_{out}=2\ \text{L/s}$, net $6\ \text{L/s}$, rate $3\ \text{mm/s}$, and
  $h^*=0.40\ \text{m}$. The heater numbers give loss $500\ \text{W}$, net
  $1500\ \text{W}$, rate $0.075\ ^\circ\text{C}/\text{s}$, $\theta^*=20\ ^\circ\text{C}$,
  and $T^*=30\ ^\circ\text{C}$. The one-step values are checked separately.
- **Table check.** Table 4.1 uses the model's illustrative values and reports
  the preceding-interval average rate; the falling rates are consistent with
  the increasing leak.
- **Linearity and superposition check.** The chapter states that the tank is
  linear in level and inflow for a linear leak, the heater is linear in the
  temperature rise above ambient and heater power, and absolute temperature has
  an ambient offset. The doubling example is $30\ ^\circ\text{C}$ at 2 kW and
  $50\ ^\circ\text{C}$ at 4 kW, not $60\ ^\circ\text{C}$. A square-root leak is
  used only as a nonlinear contrast.
- **Exercise-ladder and answer check.** Nine exercises cover concept, calculate,
  diagnose, design, applied, and explore/AI-audit work. The answers include unit
  checks, the design decision's assumptions, the two-balance sheet, and the
  corrections to the constructed AI claim.
- **AI check.** The mentor prompt asks for a physical explanation and verification
  rather than a finished solution. The Audit the AI item is explicitly
  constructed and tests zero-flow equilibrium, the ambient offset, and
  superposition in absolute temperature. The no-AI route and disclosure note are
  present. No live mentor service was tested.
- **Figure check.** Both numbered figures were rendered from the default lab
  models and inspected at native size and in the 6 × 9 in build. Text was enlarged
  to the book's figure scale, labels were checked for overlaps, and the PDF pages
  were inspected. Figure 4.1 is on page 69, the rate-sign banner on page 73, the
  accumulation-rectangle banner on page 74, and Figure 4.2 on page 79. The
  figures and banners use `<title>`, `<desc>`, and alt text. The rate-sign banner
  shows a positive tangent slope on the left and a negative tangent slope on the
  right. The accumulation banner shows a positive rectangle above the zero line
  for volume added and a negative rectangle below it for volume removed. The
  shaded area is labelled $\Delta V$ with the Greek delta; the height $q_{net}$
  uses a subscript “net,” and the width is $\Delta t$. Both are static
  explanatory graphics, not new numbered figures or measured responses. The tank/heater
  graphics and time plots are illustrative model output, not measured data. A
  final print proof remains a production check.
- **Lab tests.** The two Chapter 4 model test files passed **13 + 14 = 27**
  checks. The full learner-workspace suite passed **201 tests**. The tests cover model
  identity/defaults, equilibrium, rate and net-flow signs, area-related initial
  conditions, presets, marker sampling, deterministic/non-mutating behavior,
  invalid-input fallback, offline/no-network/no-AI rules, labelled controls,
  live regions, SVG accessibility, pin controls, and responsive-layout coverage.
- **Browser check.** Both labs were loaded from `file://` in headless Chrome at
  1280 and at 320, 360, and 390 CSS px. No runtime exceptions or horizontal
  overflow occurred. Defaults, selected presets, reset, and pin/unpin were
  exercised. The model tests cover the time-marker sampling at other times.
- **HTML link check.** All 23 generated figure-experiment links have
  `target="_blank"` and `rel="noopener"`: 22 links for the eleven numbered figures
  plus the Chapter 3 opening-sketch link. The banner is unlinked and has no
  figure-lab entry. The current links use workspace-relative paths;
  `publicBaseUrl` remains `null`.
- **Build check.** `python tools/build.py` passed with **168 pages**, a
  432 × 648 pt page box (6 × 9 in), eight outline entries, Chapter 4 starting at
  page 68, Chapter 5 at page 91, and Chapter 12 at page 109. The Chapter 4 answers
  are in Appendix G at page 126. Generated files are ignored.
- **Documentation check.** The manifest, figure registry, pilot note, book and
  root READMEs, learner README, figure-lab README, shared UI comment, and package
  test command now name six chapter pilots and eleven figure experiments.

## Study

**Internal review only.** This is a new pilot chapter. No independent human
technical review, learning review, target-reader session, or live AI test has
been conducted. The internal checks above found no arithmetic or unit
contradiction in the tank/heater examples and no failed lab or build check.

**Known production note.** Figure 4.1 starts at the top of page 69, leaving
unused space at the foot of page 68. This is a pilot layout artifact, not a
content error; a later production pass may move or resize the figure. The
Chapter 3 opening sketch, the eleven numbered figures, and both unnumbered
banners remain in place. The rate-sign banner follows the definition of $dh/dt$
and starts at the top of page 73 after the definition paragraph at the foot of
page 72. The accumulation banner starts at the top of page 74 beside the area
explanation and immediately before the boxed Integration aside. Neither
banner is a linked figure experiment.

**Post-review enhancement — rate-sign banner.** At the book owner's request after
this review, an unnumbered two-panel SVG banner was added immediately after the
paragraph that defines $dh/dt$ as the instantaneous slope. The banner shows a
rising curve with $dh/dt>0$ on the left and a falling curve with $dh/dt<0$ on the
right; both have a marked point and dashed tangent. The image has alt text and a
caption, and the chapter brief records it as an original asset. It is not a
numbered figure, does not link to a lab, and does not change the two-experiment
scope. At the time of the rate-sign addition the build remained 167 pages with no
change to chapter positions; the later accumulation banner produced the current
168-page build. No quality gate is marked passed by this addition.

**Post-review enhancement — accumulation-rectangle banner.** At the book owner's
request after the rate-sign banner, an unnumbered two-panel SVG banner was added
beside the rectangle-area explanation. The left panel shows a positive net flow
as a rectangle above the zero line and labels the volume added; the right shows a
negative net flow below the line and labels the volume removed. Both panels
label the rectangle height $q_{net}$ (with “net” as a subscript), the width
$\Delta t$, and the shaded area $\Delta V$ (Greek delta). The adjacent boxed
aside now states that the accumulation is an integration formula,
$dV=q_{net}\,dt$ and $\Delta V=\int q_{net}\,dt$, with the rectangle as the
small-interval approximation. The chapter brief records the banner as an original
asset. It is not a numbered figure, does not link to a lab, and does not change
the two-experiment scope. The build is 168 pages; no quality gate is marked
passed by this addition.

**Findings still open.**

- No independent human technical or learning review.
- No target reader has run `reader-test.md`; the 80% criteria are plans, not
  results.
- The AI mentor activity has not been tested with a live assistant that is
  unhelpful or wrong.
- The chapter uses a linear tank leak and linear heater loss; their limits are
  stated but no real plant data are used.
- The current pilot manifest is larger than the long-range pilot wording in
  AGENTS.md; the governance discrepancy remains for the book owner.
- Figure 4.1 begins on page 69 rather than page 68; a later production layout
  pass can reconsider the image/caption block.
- No scored practice app is added; the outline's companion-app launch and
  session-export introduction still has no Chapter 4 app-specific home.

## Act

**Decision: keep as a pilot and test it.** The chapter and both experiments are
usable for internal review. Do not mark G1, G2, or G4 passed. The two labs are
optional figure experiments and do not create a scored practice app or mentor
pack.

**Changes made from plan.** No new controller, exponential solution, time
constant, scored app, or mentor pack was added. The tank leak is explicitly
linearized; the heater's deviation form and the nonlinear-leak contrast are
included. A 27-test lab addition was made to the learner workspace.

**Next tests.** Independent technical and learning review; target readers under
`reader-test.md`; a live AI-mentor test with an unhelpful or wrong response; and
a book-owner decision on the pilot-set governance wording.

**Gate status.**

| Gate | Status | Evidence or remaining work |
|---|---|---|
| G0 — Plan | Approved for drafting | Owner request and approved implementation plan; brief, source map, outcomes, and test plan. |
| G1 — Technical | Not passed | Arithmetic, units, balance forms, model tests, build, and link checks performed; independent technical review remains. |
| G2 — Learning | Not passed | Internal exercise and reader-test protocol; target-reader evidence remains. |
| G3 — Companion | Not applicable | No scored practice app or mentor pack; figure labs were checked separately. |
| G4 — Production | Not passed | Build, figures, links, originality, safety, privacy, and documentation checks recorded; independent review and production sign-off remain. |

**Open actions.** Run the target-reader protocol; obtain independent technical
and learning review; test the mentor prompt with a live, potentially unreliable
assistant; reconsider the page-68 figure placement in a production layout pass;
and resolve the AGENTS/OUTLINE pilot-set wording with the book owner.
