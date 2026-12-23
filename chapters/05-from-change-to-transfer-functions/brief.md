# Chapter Brief — 5 From Change to Transfer Functions

| Field | Value |
|---|---|
| Status | Pilot draft; internal consistency review recorded. Independent technical/learning review and target-reader testing not yet completed |
| Chapter type | Core |
| Prerequisites | Chapter 4 |
| Companion pages | Two optional figure experiments (Figures 5.1 and 5.2); no scored practice app and no new mentor pack |
| Source map | N 2.2–2.3; O 2.2; D 2.4–2.5; B 3.2–3.3; S 2–4 |

## Reader and prerequisites

The reader has completed Chapter 4 and can identify a state, input, output, and
parameter; read a rate as a slope; write a first-order balance; check units; and
compare a finite-step prediction with a simulation. The reader has not yet used
complex numbers or a Laplace transform and has no assumed calculus course.

The chapter introduces complex numbers and the Laplace transform as working
tools. It uses the transform table and simple algebra; it does not require
integration techniques, partial-fraction tricks beyond simple first-order forms,
frequency-response methods, or controller design.

## Purpose and outcomes

The opening compares the Chapter 4 tank and a series RC network. Both have one
storage element and one loss path, and both produce a single decaying exponential
after a step. The chapter asks whether there is a common language that reveals the
pole and the response without solving every differential equation by hand.

By the end, the reader can:

1. use complex numbers in rectangular and polar form, compute magnitude and phase,
   and explain the effect of multiplying by $j$;
2. apply the Laplace transform table, linearity, and the derivative property to
   common signals and invert simple first-order expressions;
3. derive a transfer function from a linear differential equation under zero
   initial conditions;
4. classify a transfer function as proper, strictly proper, or improper; identify
   its poles, zeros, and DC gain; and interpret a first-order step or impulse
   response; and
5. compare a transfer-function prediction with a direct simulation and state the
   LTI, zero-initial-condition, and ideal-component limits.

The central task is a **transfer-function dossier** for the tank and the RC
network: the ODE, transfer function, pole, zero status, properness, DC gain,
units, step and impulse responses, a direct-simulation comparison, assumptions,
and one failure condition. A design item asks for a component choice that places
a pole at a stated value while respecting component ranges. This supplies the
model-language bridge from Part I to Part II and prepares Chapter 12's
first-order time-constant treatment.

## Teaching plan

- **Driving problem:** Can we stop solving every differential equation by hand
  and still see speed, decay, and pole location?
- **Opening:** the tank and RC network; both are first-order; their responses
  share a shape; the pole changes the speed.
- **Why a transform:** time-domain models require differentiation and integration;
  the Laplace transform moves the model to the complex-frequency domain, where the
  equations become algebraic and a table of standard pairs replaces the calculus.
- **Concept sequence:** complex numbers and the complex plane; complex frequency
  $s=\sigma+j\omega$ and exponential modes; Laplace transform as a table;
  linearity and derivative property; simple
  inverse transforms; transfer functions from ODEs; proper/improper systems;
  poles, zeros, DC gain, and units; impulse and step responses; direct
  simulation; limits.
- **Mathematical on-ramp:** $j^2=-1$, rectangular/polar forms, magnitude and
  phase, and a boxed explanation of why the polar form is written as
  $|z|e^{j\phi}$; the table entries for an impulse, a step, and $e^{-at}$; the
  derivative property with an initial condition; and simple first-order
  inversion. No integration rules or general partial fractions are required.
- **Figure 5.1 — Complex numbers: magnitude and phase:** an original complex-plane
  figure with a sample vector $z=3+2j$, dashed real/imaginary projections $a$ and
  $b$, length $|z|$, phase arc $\phi$, rotation $jz=-2+3j$, conjugate
  $\bar z=3-2j$, a right-angle square between $z$ and $jz$, and a **Formula map**
  for the rectangular, magnitude, phase, polar, rotation, conjugate, and product
  relations. It links to optional Experiment 5.1.
- **Figure 5.2 — First-order transfer function, pole, and response:** an original
  two-panel figure showing the pole-zero map for $G(s)=1/(s+1)$ and the step
  response with inverse-Laplace and direct-simulation curves. It links to
  optional Experiment 5.2.
- **Complex-frequency map (unnumbered):** an original two-panel diagram for
  $s=\sigma+j\omega$. The left panel shows the $s$-plane point, its $\sigma$ and
  $\omega$ projections, and the decay/growth half-planes; the right panel shows
  the real and imaginary parts of $e^{st}$ with the envelope $\pm e^{\sigma t}$.
  The figure relates $s$, $\sigma$, $\omega$, $t$, $e^{st}$, $e^{\sigma t}$,
  $\cos\omega t$, and $j\sin\omega t$. It is a static mathematical illustration,
  not a measured or designed system.
- **Figure experiments:** 05.1 varies the real and imaginary parts of a complex
  number and shows the projections, magnitude, phase, quadrant, polar form, $jz$,
  and conjugate $\bar z$; 05.2 switches
  between RC and tank first-order models, varies their parameters, and switches
  between step and impulse views to compare inverse-Laplace and direct
  predictions. Both are deterministic, offline, pinnable, accessible, and no-AI;
  neither is a scored practice surface.
- **Worked examples:** the RC network $R=10\ \text{k}\Omega$,
  $C=100\ \mu\text{F}$ gives $G(s)=1/(s+1)$ with pole $-1\ \text{s}^{-1}$; the
  tank $A=2.0\ \text{m}^2$, $k=0.020\ \text{m}^2/\text{s}$ gives
  $G(s)=1/(2s+0.02)$ with pole $-0.01\ \text{s}^{-1}$. The chapter computes the
  step and impulse responses and checks them against a direct simulation.
- **Applied work:** the transfer-function dossier for tank and RC. The student
  compares inverse-Laplace predictions with direct ODE simulation, states the
  units of each transfer function, and identifies a condition under which the
  LTI model would fail.
- **Part Project link:** Part I Project — *The first loop*. Chapter 5 supplies
  the mathematical language for why a first-order loop responds at a particular
  speed; it does not choose a controller or a gain.
- **Companion pages:** two optional figure experiments in
  `control-systems-lab/figure-labs/`. There is no scored practice app and no
  app-specific mentor pack.
- **Mentor use:** ask an AI assistant for an alternative explanation of complex
  frequency and of why a pole controls decay speed, then test the explanation
  against a table, units, limiting behavior, the pole-zero map, and a direct
  simulation. A constructed “Audit the AI” item tests a plausible but incorrect
  pole/zero/properness claim. The reader is not asked to solve a controller
  problem.

## Practice and evidence

- **Exercise ladder:** complex arithmetic and magnitude/phase; Laplace table
  pairs; operational properties; tank transfer function; RC transfer function and
  properness; inverse step/impulse expressions; diagnosis of a pole-zero claim;
  design of a pole through a component choice; and the applied tank/RC dossier
  with an LTI-limit reflection. The chapter has nine exercises spanning concept,
  calculate, diagnose, design, and applied/explore work.
- **Answers:** in [`answers.md`](answers.md), with complex forms, Laplace-table
  entries, ODE derivations, pole/zero and properness checks, unit checks, the
  design decision's constraints, and the direct-simulation comparison.
- **Success evidence:** readers move from a balance ODE to a transfer function,
  identify the pole correctly, predict step and impulse behavior, and test the
  prediction against a simulation. The central dossier must be completed unaided
  for GOAL's 80% pilot criterion. The target-reader protocol is in
  [`reader-test.md`](reader-test.md). No reader test has been run.
- **Likely misconceptions:** a pole closer to the origin is faster; a zero is a
  root of the denominator; improper means unstable; DC gain is the same as final
  value for every input; a transfer function applies to any initial condition or
  nonlinear plant; and $j$ changes a real number without changing magnitude.
- **Accessibility:** complex-plane, formula-map, complex-frequency, and response
  figures use text labels and colour plus distinct styles; the labs use keyboard controls, visible readouts,
  accessible titles/descriptions, and pin/unpin buttons. Equations are paired
  with word descriptions and units.

## Sources and risks

- **Primary sources:** Nise, *Control Systems Engineering*, sections 2.2–2.3;
  Ogata, *Modern Control Engineering*, section 2.2; Dorf and Bishop, *Modern
  Control Systems*, sections 2.4–2.5; Burns, *Advanced Control Engineering*,
  sections 3.2–3.3; Sundaram, ECE 380 notes, chapters 2–4. The sources inform the
  complex-number, Laplace, and transfer-function notation and the properness and
  pole/zero vocabulary.
- **Supplementary sources:** none needed for this draft.
- **Originality:** the complex-plane figure, complex-frequency map, RC/tank examples, response figure,
  labs, exercises, AI audit, and explanations are original. No source figure,
  table, wording, or exercise is copied.
- **Technical risk:** the chapter uses ideal LTI first-order models with zero
  initial conditions. It must not imply that a transfer function covers nonlinear
  or time-varying plants, nonzero initial conditions, or ideal impulses in real
  hardware. It uses the pole $-a$ and avoids Chapter 12's time-constant landmarks.
- **Pedagogical risk:** complex numbers and Laplace notation can become symbol
  manipulation without meaning. The chapter ties magnitude/phase to a vector,
  the transfer function to a balance equation, and the pole to decay speed; it
  stops before frequency-response design.
- **Rights:** no permissions are needed for the original material.
- **Safety and privacy:** no hardware is required. The optional everyday
  observation asks the reader to observe, not dismantle or modify equipment. AI
  prompts require redaction of personal and site information.

| Asset | Origin and rights |
|---|---|
| Figure 5.1 — complex number as magnitude and phase | Original drawing for this project; no source tracing, crop, or restyling. |
| Figure 5.2 — pole-zero map and first-order response | Original drawing for this project; no source tracing, crop, or restyling. |
| Complex-frequency map (unnumbered) | Original drawing for this project; no source tracing, crop, or restyling. |
| Laplace table, transfer-function derivations, exercises, and constructed AI audit | Original wording and organization; source concepts cited in the chapter. |
| Labs 05.1 and 05.2 | Original deterministic models, SVG diagrams, interfaces, and tests. |

## Boundaries

This chapter does not design a controller, choose a gain, or tune a loop. It does
not use Bode/frequency response, second-order dynamics, state-space methods, or
Chapter 12's time-constant landmarks. The transfer functions describe ideal LTI
models under zero initial conditions; the chapter states the limits and does not
claim a real RC component, tank, or greenhouse has been measured. There is no
scored practice app and no new mentor pack.
