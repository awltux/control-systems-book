# Chapter Brief — 4 Describing Change

| Field | Value |
|---|---|
| Status | Pilot draft; internal consistency review recorded. Independent technical/learning review and target-reader testing not yet completed |
| Chapter type | Core |
| Prerequisites | Chapters 1–3 |
| Companion pages | Two optional figure experiments (Figures 4.1 and 4.2); no scored practice app and no new mentor pack |
| Source map | O 2; D 2.2; B 2.2–2.3; S 1 |

## Reader and prerequisites

The reader has completed Chapters 1–3. They can identify a physical variable, a
measurement, a reference, a control signal, an actuator, a plant, a disturbance
and a noise source; read a block diagram; and use whole numbers, decimals, and
simple units. They can compute a difference and a ratio.

No calculus is assumed. The reader has not yet used a Laplace transform, a
transfer function, the exponential function, a time constant, matrices, or a
controller tuning method. The chapter introduces rate notation as a label for a
slope and uses finite steps; it does not require differentiation rules or solve
a first-order equation symbolically.

## Purpose and outcomes

The opening is a greenhouse water tank. It has cross-sectional area
$A=2.0\ \text{m}^2$, initial level $h_0=0.10\ \text{m}$, inflow
$q_{in}=8\ \text{L/s}$, and a linear leak $q_{out}=k h$ with
$k=0.020\ \text{m}^2/\text{s}$. At the opening instant the leak is $2\ \text{L/s}$,
so the net inflow is $6\ \text{L/s}$ and the level rate is $3\ \text{mm/s}$. As
the level rises, the leak rises and the rate falls. The reader must explain why,
find the condition at which the rate would be zero, and decide what a step-by-step
prediction can claim.

By the end, the reader can:

1. identify a changing variable, a parameter, a state, an input, an output, and
   an equilibrium, with units;
2. read a rate of change as a graph slope and an accumulation as an area under a
   rate graph, using finite differences and finite time steps;
3. translate a word balance for a water tank or a heater into a first-order
   balance equation, with correct signs and units;
4. find a model's equilibrium and use the initial condition to predict the
   direction of change; and
5. explain linearity and superposition for changes from equilibrium, distinguish
   them from an ambient-offset (affine) relation, and state when a linear leak
   or lumped model is not justified.

The central task is to produce a two-balance sheet for the tank and heater:
state, input, output, parameters, word balance, symbols, units, signs,
equilibrium, initial rate and direction, one-step prediction, and assumptions.
The reader then checks the predictions against the two figure experiments. This
supplies the Model-language component of the Part I project *The first loop* and
prepares the reader for Chapter 5's transfer functions and Chapter 12's
first-order response.

## Teaching plan

- **Driving problem:** How can a change be described over time without already
  knowing calculus?
- **Opening:** the leaking tank. Its rate is positive but shrinking; the reader
  must distinguish a rate from an amount and explain why the rate changes while
  the pump stays on.
- **Concept sequence:** variables versus parameters; state, input and output;
  rate as slope; accumulation as area; word balance to symbols; first-order
  balance; initial condition and equilibrium; the heater and its ambient-offset
  variable; units and sign checks; linearity and superposition; a nonlinear-leak
  contrast; finite-step simulation; assumptions and limits.
- **Mathematical on-ramp:** rate notation $dh/dt$ is introduced as “the slope of
  $h$ against time at an instant.” A step uses
  $h_{next}=h+\Delta t(q_{in}-k h)/A$. No symbolic differentiation, exponential
  solution, Laplace transform, or time constant is required. An optional boxed
  aside identifies the accumulation as the integral of net flow; no integration
  rule is required to use the rectangle, sign, or units.
- **Figure 4.1 — Tank balance:** an original two-panel schematic and default
  response, showing the linear leak, initial slope, and equilibrium $0.40\ \text{m}$.
  It links to optional Experiment 4.1.
- **Figure 4.2 — Heater balance:** an original two-panel schematic and default
  response, showing thermal mass $C$, heater power $P$, ambient loss
  $k(T-T_{amb})$, and equilibrium $30\ ^\circ\text{C}$. It links to optional
  Experiment 4.2.
- **Rate-sign banner (unnumbered):** an original two-panel h-versus-time banner
  inserted beside the definition of $dh/dt$. It marks a positive tangent slope
  on the left and a negative tangent slope on the right, with the labels
  $dh/dt>0$ and $dh/dt<0$. It is a static explanatory graphic, not a numbered
  figure or a scored experiment.
- **Accumulation banner (unnumbered):** an original two-panel q-net-versus-time
  banner inserted beside the rectangle-area explanation. It shows the rectangle
  height $q_{net}$ and width $\Delta t$ above and below the zero line; the shaded
  area is labelled $\Delta V$, with a positive area for volume added and a
  negative area for volume removed. The adjacent boxed aside identifies the same
  accumulation as an integration formula. It is a static explanatory graphic, not
  a numbered figure or a scored experiment.
- **Figure experiments:** 04.1 varies tank area, inflow, leak coefficient, initial
  level, and a time marker; 04.2 varies heater power, loss coefficient, thermal
  mass, initial temperature, and a time marker. Both are deterministic, offline,
  pinnable, accessible, and no-AI. They are exploratory figure labs, not scored
  practice apps.
- **Worked examples:** the tank with $A=2.0\ \text{m}^2$,
  $q_{in}=8\ \text{L/s}$, $k=0.020\ \text{m}^2/\text{s}$, $h_0=0.10\ \text{m}$;
  and the heater with $C=20\,000\ \text{J}/^\circ\text{C}$, $P=2000\ \text{W}$,
  $k=100\ \text{W}/^\circ\text{C}$, $T_{amb}=10\ ^\circ\text{C}$,
  $T_0=15\ ^\circ\text{C}$. The tank equilibrium is $0.40\ \text{m}$; the heater
  equilibrium is $30\ ^\circ\text{C}$. Both initial rates are computed and one
  finite step is checked.
- **Applied work:** a two-balance sheet for the tank and heater, with predictions
  compared with the experiments and with the model's assumptions stated.
- **Part Project link:** Part I Project — *The first loop*. Chapter 4 supplies the
  rate-and-accumulation language for explaining how a controlled quantity
  changes between the project's records; it adds no controller design.
- **Companion pages:** two optional figure experiments in
  `control-systems-lab/figure-labs/`. There is no scored practice app and no
  app-specific mentor pack.
- **Mentor use:** ask an AI assistant for a physical explanation of each term in
  the tank and heater balances, then check its explanation against the graph,
  sign conventions, units, equilibrium, and a direct simulation. Do not ask it
  to choose a controller or to replace the reader's own prediction. A constructed
  “Audit the AI” item tests an explanation that confuses equilibrium with zero
  flow and applies superposition to absolute temperature.

## Practice and evidence

- **Exercise ladder:** classify state/input/output/parameters; read slopes and
  areas; diagnose a sign or unit error; write balances for a two-inflow tank and
  a heater; find equilibrium and direction; test linearity and superposition;
  choose a design value under a constraint; complete the applied two-balance sheet;
  and explore a safe everyday storage system while auditing the chapter's
  constructed AI claim. The chapter has nine exercises spanning concept,
  calculate, diagnose, design, and explore.
- **Answers:** in [`answers.md`](answers.md), with worked arithmetic, unit checks,
  the design decision's assumptions, the applied balance sheet, and the AI-audit
  corrections. The central balance sheet has more than one acceptable layout;
  judge it by the identified quantities, units, signs, equations, equilibrium,
  and clearly stated assumptions.
- **Success evidence:** readers write the two balances with correct units and
  signs, find equilibrium and direction, predict a one-step change, and state
  what linearity does and does not allow. The central task must be completed
  unaided to meet GOAL's 80% pilot criterion. The target-reader protocol is in
  [`reader-test.md`](reader-test.md). No reader test has been run.
- **Likely misconceptions:** equilibrium means the inflow and outflow are both
  zero; rate is proportional to level; doubling heater power doubles absolute
  temperature; a model that is linear in a deviation is linear in absolute
  temperature; area under any graph has the same units; and a small time step makes
  a simulation exact.
- **Accessibility:** figures and the two unnumbered banners use text labels as
  well as colour and have alt text; the labs use keyboard controls, visible readouts,
  live text summaries, and pin/unpin buttons with `aria-pressed`. Equations are
  accompanied by word balances and unit checks.

## Sources and risks

- **Primary sources:** Ogata, *Modern Control Engineering*, chapter 2
  (mathematical modelling: variables, parameters, state, input, output, and
  linear systems); Dorf and Bishop, *Modern Control Systems*, section 2.2
  (mathematical models and differential equations); Burns, *Advanced Control
  Engineering*, sections 2.2–2.3 (system modelling and linear systems);
  Sundaram, ECE 380 notes, chapter 1 (introduction and physical modelling).
- **Supplementary sources:** none needed for this draft. The linear leak and
  lumped thermal capacity are deliberately simplified local models; real
  hydraulic and thermal examples are revisited in later plant-modelling chapters.
- **Originality:** the tank and heater examples, the two figures, the two
  unnumbered banners, the two labs, the exercises, the AI audit, and the
  explanations are original. No source figure, table, wording, or exercise is
  copied.
- **Technical risk:** a tank leak is often nonlinear and a real heater has
  distributed, radiative, and delayed effects. The chapter uses a linear leak as
  a local model and states the limit; it does not claim the model is universally
  valid. It separates absolute temperature from a deviation variable so that the
  superposition claim is correct.
- **Pedagogical risk:** rate notation can become a calculus exercise. The chapter
  keeps the focus on signs, units, accumulation, and a finite-step check. It
  deliberately stops before the exponential solution and time constant.
- **Safety and privacy:** no hardware is required. The Explore prompt asks the
  reader to observe only, not dismantle or modify a storage or heating system.
  AI prompts require redaction of personal, commercial, and site information.
- **Link risk:** figure links use workspace-relative paths; a public base URL and
  QR generation remain deferred. The HTML build opens figure-experiment links in
  a new tab.
- **Rights:** no permissions are needed for the original material, figures, or
  experiments.

| Asset | Origin and rights |
|---|---|
| Figure 4.1 — tank balance and default response | Original drawing for this project; no source tracing, crop, or restyling. |
| Figure 4.2 — heater balance and default response | Original drawing for this project; no source tracing, crop, or restyling. |
| Rate-sign banner (unnumbered) | Original drawing for this project; no source tracing, crop, or restyling. |
| Accumulation-rectangle banner (unnumbered) | Original drawing for this project; no source tracing, crop, or restyling. |
| Balance equations, examples, exercises, and constructed AI audit | Original wording and organization; source concepts cited in the chapter. |
| Labs 04.1 and 04.2 | Original deterministic models, SVG diagrams, interfaces, and tests. |

## Boundaries

This chapter does not choose a controller, a gain, a sensor, an actuator, or a
tuning method. It does not solve the balance equations symbolically or introduce
the time constant. The figures and labs show a simple illustrative model, not a
template for a real tank or greenhouse. The chapter has no scored practice app and
no new mentor pack; the existing App 12.1 and its mentor pack belong to Chapter 12
and are not changed here.
