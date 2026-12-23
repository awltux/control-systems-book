# PDSA Review Record — Chapter 5 From Change to Transfer Functions

| Field | Value |
|---|---|
| Chapter | 5 — From Change to Transfer Functions |
| Draft | 0.1, pilot |
| Status | Draft; no quality gate is marked passed |
| Companion pages | Two optional figure experiments; no scored practice app or mentor pack |
| Gate status | G0 implementation plan approved for drafting; G1 technical, G2 learning, and G4 production not passed; G3 not applicable because there is no scored practice app |
| Reader test status | Protocol drafted; not run |

## Plan

**Teaching hypothesis.** A reader who has completed Chapter 4 can use complex
numbers for magnitude and phase, apply a Laplace table and basic operational
properties, derive a first-order transfer function from a linear ODE, identify
its pole and zero status, classify properness, compute DC gain, and compare a
table-derived step or impulse response with a direct simulation.

**Evidence that would support the hypothesis.**

- At least 80% of target readers compute magnitude/phase, use `j` rotation, and
  interpret negative-real and origin cases.
- At least 80% apply the table and derivative property with initial conditions
  correctly.
- At least 80% derive the tank and RC transfer functions, with correct signs,
  degrees, poles, and units.
- At least 80% identify proper/strictly proper/improper correctly, compute DC
  gain, and distinguish poles from zeros.
- At least 80% invert simple first-order impulse/step expressions and relate the
  pole to decay speed.
- At least 80% complete the central tank/RC transfer-function dossier unaided and
  compare the prediction with a direct simulation.
- No reader is blocked by an unstated prerequisite or by complex/Laplace notation.

**Likely difficulties and risks.**

- A pole closer to the origin may be mistaken for a faster pole; the sign and
  distance from the origin must be read correctly.
- Properness may be confused with stability; zeros may be confused with poles.
- The initial-condition term in the Laplace derivative property is easy to drop.
- A transfer function may be treated as if it applied to nonlinear, time-varying,
  or nonzero-initial-condition systems.
- The Laplace integral may appear as a calculus requirement; the chapter uses
  the table and states the definition, not an integration technique.
- An improper transfer function may be labelled unstable without a pole analysis.
- The chapter must not pre-empt Chapter 12's time-constant landmarks or Chapter 10's
  frequency-response methods.
- The two figure labs are optional; no scored practice app or mentor pack is
  included.

**Scope and approval.** The owner requested Chapter 5 and approved the
implementation plan. The chapter adds two numbered figures and two optional figure
experiments, with no scored practice app and no mentor pack. The current pilot
manifest is defined by `book/book.json`; GOAL, OUTLINE, and the long-range
pilot-strategy wording in AGENTS.md were not rewritten. The earlier book-owner
pilot-set conflict remains open; this chapter records the scope expansion rather
than resolving it.

## Do

**Built.**

- `brief.md`, `chapter.md`, `answers.md`, this review record, and
  `reader-test.md`.
- Two original SVG figures: Figure 5.1 (complex numbers as magnitude and phase)
  and Figure 5.2 (first-order pole-zero map and step response).
- `figure-labs/05.1-complex-plane/` and
  `figure-labs/05.2-first-order-transfer-function/`: deterministic UMD models,
  shared-UI interfaces, specifications, and Node tests.
- Nine exercises spanning complex numbers, Laplace-table use, operational
  properties, tank and RC transfer functions, inverse responses, diagnosis,
  pole design, and the applied tank/RC dossier.
- Chapter 5 in the current pilot manifest, with its answers in Appendix G; two
  figure-lab entries in `figure-links.json`; updated pilot note, book README,
  shared root README, learner README, figure-lab README, shared UI comment, and
  package test command.

**Checks performed.**

- **Source and originality check.** Nise 2.2–2.3, Ogata 2.2, Dorf and Bishop
  2.4–2.5, Burns 3.2–3.3, and Sundaram 2–4 were used for the complex-number,
  Laplace, transfer-function, and pole/zero vocabulary. The tank/RC examples,
  figures, labs, exercises, and constructed AI audit are original; no source
  figure, table, wording, or exercise was copied.
- **Prerequisite and scope check.** The chapter uses complex numbers, a Laplace
  table, linearity, the derivative property, simple first-order inversion, and
  proper/improper/pole/zero vocabulary. It does not use Bode/frequency response,
  second-order dynamics, state-space methods, controller tuning, or Chapter 12's
  time-constant landmarks. The transfer functions assume an LTI model with zero
  initial conditions; the chapter states the limits.
- **Arithmetic and unit check.** For RC, $R=10\ \text{k}\Omega$ and
  $C=100\ \mu\text{F}$ give $RC=1\ \text{s}$ and $G(s)=1/(s+1)$; pole at
  $-1\ \text{s}^{-1}$; stop value 1 V. For the tank, $A=2\ \text{m}^2$ and
  $k=0.020\ \text{m}^2/\text{s}$ give $G(s)=1/(2s+0.02)$; pole
  $-0.01\ \text{s}^{-1}$; DC gain $50\ \text{s}/\text{m}^2$; final step
  $0.50\ \text{m}$ for $q_{in}=0.01\ \text{m}^3/\text{s}$. The initial slopes and
  inverse impulse/step expressions were checked.
- **Complex-number check.** The sample $3+2j$ gives magnitude
  $\sqrt{13}\approx3.606$ and phase about $33.69^\circ$; $jz=-2+3j$ has the same
  magnitude. Axis cases give 0°, 90°, 180°, and −90°; the origin has no phase.
  This matches the lab and the Figure 5.1 caption.
- **Exercise-ladder and answer check.** Nine exercises cover concept, calculate,
  diagnose, design, and applied/observe work. Answers include complex forms,
  table entries, initial-condition algebra, unit checks, the pole design, and the
  tank/RC dossiers.
- **AI check.** The mentor prompt asks for an alternative explanation and tests
  it against the complex plane, table, units, pole, and direct simulation. The
  Audit the AI item is explicitly constructed and includes wrong pole-speed,
  zero/denominator, properness, improper-instability, and DC-gain claims. The
  no-AI route and disclosure note are present. No live mentor service was tested.
- **Figure check.** Figure 5.1 was rendered from the default complex-plane model
  and inspected at native size and in the 6 × 9 in build; Figure 5.2 was rendered
  from the default RC model and inspected similarly. Fonts were enlarged and
  checked for overlap. Figure 5.1 is on page 93 and Figure 5.2 on page 106. The
  direct simulation lies close to the inverse-Laplace curve in Figure 5.2, as
  expected; the caption and legend distinguish them. The figures use
  `<title>`, `<desc>`, and alt text. A final print proof remains a production
  check.
- **Lab tests.** The two Chapter 5 model test files passed **14 + 11 = 25**
  checks. The full learner-workspace suite passed **221 tests**. Tests cover the
  complex plane, axis/origin cases, projections, formula map, conjugate, the
  RC/tank models, pole/zero/properness, DC gain, step/impulse responses,
  direct-simulation agreement, mode/view switching, presets, invalid-input
  fallback, determinism/non-mutation, offline/no-network/no-storage/no-AI rules,
  labelled controls, readouts, live regions, SVG accessibility, pin controls, and
  responsive-layout coverage.
- **Browser check.** Both Chapter 5 labs were loaded from `file://` in headless
  Chrome at 1280 and at 320, 360, and 390 CSS px. Defaults, mode/view switches,
  selected presets, pin/unpin, and the origin case were exercised; no runtime
  exceptions or horizontal overflow occurred.
- **HTML link check.** All 27 generated links to figure experiments have
  `target="_blank"` and `rel="noopener"`: 26 links for the thirteen numbered figures
  plus the Chapter 3 opening-sketch link. The current links use
  workspace-relative paths; `publicBaseUrl` remains `null`.
- **Build check.** `python tools/build.py` passed with **203 pages**, a
  432 × 648 pt page box (6 × 9 in), ten outline entries, Chapter 5 starting at
  page 92, Chapter 12 at page 127, and Appendix G at page 156. Figure 5.1 is on
  page 93 and Figure 5.2 on page 106. Generated files are ignored.
- **Documentation check.** The manifest, figure registry, pilot note, book and
  root READMEs, learner README, figure-lab README, shared UI comment, and package
  test command now name six chapter pilots and eleven figure experiments.

## Study

**Internal review only.** This is a new pilot chapter. No independent human
technical review, learning review, target-reader session, or live AI test has
been conducted. The internal checks above found no arithmetic, unit, model, or
build contradiction in the tank/RC examples.

**Known production note.** Figure 5.2's direct and inverse curves overlap at the
default scale, so the dashed direct trace is difficult to see in print. The
caption and legend state that it is the direct simulation; a production layout
pass may increase the dash contrast or add a residual panel.

**Post-review correction — Figure 5.1 axis labels.** At the owner's request after
this review, the complex-plane axes were relabelled at their positive ends as
**Re** (horizontal) and **Im** (vertical), with arrowheads and an origin **0**.
The old floating “Real axis” and “Imaginary axis” labels were removed. The
static Figure 5.1 was regenerated from the live default; the caption, lab
specification, accessible description, and the 05.1 page test were updated to
match. No model or interaction behaviour changed, and no quality gate is marked
passed by this correction.

**Post-review enhancement — Figure 5.1 formula map.** At the owner's request after
the axis correction, Figure 5.1 was extended to map the section's formulas onto
the plane. The graph now includes a right-angle square between `z` and `jz` and
marks the dashed projections `a` and `b`, labels the
vector length `|z|` and arc `φ`, draws the conjugate vector `z̄`, and includes a
side **Formula map** for the rectangular, magnitude, phase, polar, rotation,
conjugate, and product relations. The live page now reports the conjugate in its
readout table. The static figure, caption, lab specification, accessible
description, tests, and a new formula-map test were updated. No model physics or
interaction behaviour changed, and no quality gate is marked passed by this
enhancement.

**Post-review clarification — arg notation.** At the owner's request, the
complex-plane section now puts its explanation in a boxed aside and states that
**arg** is short for *argument*, that
$\arg z$ is the angle from the positive Re axis with counterclockwise positive,
and that it is a function value rather than a product of the letters $a$, $r$,
and $g$. The default example $\arg(3+2j)\approx33.7^\circ$ is included. No
mathematical result or quality-gate claim changed.

**Post-review explanation — polar shorthand.** At the owner's request, a boxed
aside was added after the polar/rectangular comparison. It gives Euler's formula
$e^{j\phi}=\cos\phi+j\sin\phi$, identifies $e^{j\phi}$ as the unit vector at
angle $\phi$, scales it by the positive real magnitude $|z|$, and concludes
$z=|z|(\cos\phi+j\sin\phi)=|z|e^{j\phi}$. The box states that the exponential is
compact notation for the same magnitude-and-phase pair, not a new physical
quantity. The chapter brief now records the boxed on-ramp. No quality gate is
marked passed.

**Post-review explanation — complex frequency.** At the owner's request, the
introduction to $s=\sigma+j\omega$ was expanded. It now identifies $s$ as the
Laplace variable, gives the exponential mode
$e^{st}=e^{\sigma t}(\cos\omega t+j\sin\omega t)$, explains the envelope and
rotation roles of the real and imaginary parts, states the unit convention, and
distinguishes a real pole from an oscillatory pole pair. The chapter brief's
concept sequence was updated. No quality gate is marked passed.

**Post-review explanation — complex-frequency map.** At the owner's request, an
unnumbered two-panel complex-frequency map was added at the end of the section.
The left panel places an illustrative $s=-0.2+j2.0$ on the $s$-plane with its
$\sigma$ and $\omega$ projections and decay/growth half-planes; the right panel
shows $\operatorname{Re}(e^{st})$ and $\operatorname{Im}(e^{st})$ with the
envelope $\pm e^{\sigma t}$. The caption relates $s$, $\sigma$, $\omega$, $t$,
$e^{st}$, $e^{\sigma t}$, $\cos\omega t$, and $j\sin\omega t$. The brief records
the map as an unnumbered asset. No quality gate is marked passed.

**Post-review explanation — why the Laplace table helps.** At the owner's request,
the start of “The Laplace transform as a table” now contrasts time-domain
differentiation and integration with the algebraic $s$-domain route. It explains
that differentiation becomes multiplication by $s$, integration becomes division
by $s$, initial conditions become separate terms, and a table of standard pairs
supplies the transform results without evaluating the defining integral. The
chapter brief records this motivation. No quality gate is marked passed.

**Owner revision — linearity presentation.** The current working draft presents
the linearity rule as an ordinary bold paragraph rather than a boxed aside. It
still states that $a$ and $b$ are constants that do not depend on time or $s$,
that $f(t)$ and $g(t)$ are two time-domain signals with transforms $F(s)$ and
$G(s)$, and that $g(t)$ need not be related to $f(t)$. This owner edit is
preserved. No quality gate is marked passed.

**Post-review transformation step — derivative example.** At the owner's request,
the worked example after “transforming both sides gives” now shows the direct
transform $T[sY(s)-y(0)]+Y(s)=KU(s)$, then the zero-initial-condition form
$TsY(s)+Y(s)=KU(s)$, and only then the collected result $(Ts+1)Y(s)=KU(s)$. No
new claim or approximation was added.

**Post-review explanation — partial fractions.** At the owner's request, the
unit-step calculation now has a box explaining the split
$b/[s(s+a)]=(b/a)/s-(b/a)/(s+a)$. The box states that the split is algebra, not a
new transform rule: it writes one rational function as a sum of simpler table
entries, solves for the coefficients by matching the constant and $s$ terms, and
then uses linearity to invert the sum. No quality gate is marked passed.

**Post-review definition — poles and zeros.** The first concrete first-order
transfer function now has a boxed definition of both terms: for
$G(s)=N(s)/D(s)$, a pole is a value of $s$ with $D(s)=0$ and a zero is a value
with $N(s)=0$. The box identifies the pole at $-a$ for $G(s)=b/(s+a)$, links it
to the mode $e^{-at}$, explains that a zero weights modes rather than creating a
new one, and notes that this numerator is a nonzero constant, so the transfer
function has no finite zero. The later derivation refers back to the definition.
No quality gate is marked passed.

**Post-review examples — properness.** The proper/strictly-proper/improper section
now has a three-row example table: $(s+3)/(s+2)$ for proper but not strictly
proper, $1/(s+1)$ for strictly proper, and $(s^{2}+2)/(s+1)$ for improper. Each
row states the numerator and denominator degrees. The following paragraph explains
the degree comparison and also gives the polynomial example $s+1$ as an improper
differentiator-plus-gain. No quality gate is marked passed.

**Post-review figure lab — fixed axes.** Experiment 5.2 now fixes the response
time axis at the mode maximum (5 s for the RC network, 1000 s for the tank) and
fixes the pole-zero real axis at the mode maximum pole magnitude (100 s⁻¹ for the
RC network, 0.05 s⁻¹ for the tank). The response window stays at 5/a and ends at
a dashed marker when it is inside the fixed time axis. The static Figure 5.2 was
regenerated from the new default; Figure 5.2 is now on page 106. No quality gate
is marked passed.

**Findings still open.**

- No independent human technical or learning review.
- No target reader has run `reader-test.md`; the 80% criteria are plans, not
  results.
- The AI mentor activity has not been tested with a live assistant that is
  unhelpful or wrong.
- The chapter uses ideal LTI models; no real circuit, tank, or plant data are used.
- The current pilot manifest is larger than the long-range pilot wording in
  AGENTS.md; the governance discrepancy remains for the book owner.
- Figure 5.2's direct simulation is nearly coincident with the inverse-Laplace
  curve at print size; the distinction is primarily in the caption/legend.
- No scored practice app is added; the chapter's optional labs are not a
  practice-app acceptance route.

## Act

**Decision: keep as a pilot and test it.** The chapter and both experiments are
usable for internal review. Do not mark G1, G2, or G4 passed.

**Changes made from plan.** No controller, Bode/frequency-response method,
second-order system, or Chapter 12 time-constant landmark was added. The complex
plane and first-order transfer-function labs were implemented; the latter uses
the pole `s = -a` and the general form `G(s)=b/(s+a)` rather than Chapter 12's
time-constant notation.

**Next tests.** Independent technical and learning review; target readers under
`reader-test.md`; a live AI-mentor test with an unhelpful or wrong response; and
a book-owner decision on the pilot-set governance wording.

**Gate status.**

| Gate | Status | Evidence or remaining work |
|---|---|---|
| G0 — Plan | Approved for drafting | Owner request and approved implementation plan; brief, source map, outcomes, and test plan. |
| G1 — Technical | Not passed | Arithmetic, units, complex/pole/zero/properness checks, model tests, build, and link checks performed; independent technical review remains. |
| G2 — Learning | Not passed | Internal exercises and reader-test protocol; target-reader evidence remains. |
| G3 — Companion | Not applicable | No scored practice app or mentor pack; figure labs were checked separately. |
| G4 — Production | Not passed | Build, figures, links, originality, safety, privacy, and documentation checks recorded; independent review and production sign-off remain. |

**Open actions.** Run the target-reader protocol; obtain independent technical
and learning review; test the mentor prompt with a live, potentially unreliable
assistant; reconsider Figure 5.2's direct-simulation contrast in a production
layout pass; and resolve the AGENTS/OUTLINE pilot-set wording with the book owner.
