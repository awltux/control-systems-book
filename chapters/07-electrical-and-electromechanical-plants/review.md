# Review — Chapter 7 Electrical and Electromechanical Plants

| Field | Value |
|---|---|
| Draft | Pilot 0.1 |
| Review date | 2026-12-23 |
| Reviewer | Authoring agent; this is an internal consistency check, not independent technical or learning review |
| Status | Draft — independent technical/learning review and reader testing not yet run |
| Gates | **None marked passed** |

## Sources checked

- Nise, *Control Systems Engineering*, sections 2.4 and 2.7–2.8;
- Ogata, *Modern Control Engineering*, chapter 3;
- Dorf and Bishop, *Modern Control Systems*, section 2.2;
- Burns, *Advanced Control Engineering*, section 2.5;
- Sundaram's ECE 380 notes, section 6.1.

The chapter's source map follows the OUTLINE. The RLC and motor derivations,
figures, labs, exercises, and constructed AI audit are original. No source figure,
table, wording, or exercise was copied.

## Planned and built

- Chapter package: `brief.md`, `chapter.md`, `answers.md`, `reader-test.md`, this
  review, and three original SVG figures.
- Figure 7.1 — KVL and KCL, with Experiment 07.1.
- Figure 7.2 — series RLC network, with Experiment 07.2.
- Figure 7.3 — DC motor, with Experiment 07.3.
- Nine exercises spanning concept, calculate, diagnose, design, and applied work.
- Part II manifest entry, draft answers appendix entry, figure-registry entries,
  and reader-facing counts.
- No Chapter 6, Chapter 8, Chapter 12, or later chapter was changed.
- No scored practice app, mentor pack, public URL, QR code, or App 12.1 change was
  added.

## Mathematical and model checks

- RLC: `v_in = Ri + L di/dt + v_C`, `i = C dv_C/dt`, giving
  `V_C/V_in = 1/(LCs² + RCs + 1)`. The default denominator is
  `0.005s² + 0.02s + 1`; the DC gain is 1 and the final capacitor voltage for a
  1 V step is 1 V.
- Motor: `L di/dt + Ri + K_eω = v` and
  `J dω/dt + bω = K_ti − T_L`; eliminating current gives
  `Ω/V = K_t/D(s)` and `Ω/T_L = −(Ls+R)/D(s)`, with
  `D(s)=(Ls+R)(Js+b)+K_tK_e`.
- Default motor: `D(s)=0.01s²+0.05s+0.05`; steady speed `24 rad/s`; tachometer
  `4.8 V` for `K_s=0.2`; `L/R=0.25 s`; `J/b=1.0 s`.
- Load check: `T_L=0.1 N·m` gives `20 rad/s`; the load sign lowers speed.
- Units: `K_t` in N·m/A, `K_e` in V·s/rad, `K_s` in V·s/rad, `L/R` and `J/b` in
  seconds.
- The chapter keeps the electrical and mechanical time constants distinct and
  does not claim either scalar replaces the coupled transfer function.
- The finite-step simulations use the stated equations and parameters; the
  figures and captions identify them as illustrative simulations, not
  measurements.

## Checks performed

- New lab tests: **27 passed** (9 for Experiment 07.1, 8 for Experiment 07.2, and
  10 for Experiment 07.3).
- Full learner suite: **230 tests passed**, **0 failed**.
- Book build: `python tools/build.py` passed with **207 pages** and **10 outline
  entries**. Chapter 7 starts at page 114, Figure 7.1 is on page 115, Table 7.1 is
  on page 117, Figure 7.2 is on page 120, and Figure 7.3 is on page 123. Chapter 12
  starts at page 131, and Appendix G starts at page 160.
- Figure registry: **14 entries**; generated HTML contains **29 figure-experiment
  links** (two per numbered figure plus the Chapter 3 opening-sketch link).
- Browser checks: all three experiments opened from `file://`; no console exceptions;
  no horizontal overflow at 320, 360, or 390 CSS px; readouts and pin controls
  present; the pinned-panel layout is present.
- Visual checks: all three figures, the impedance table, and lab panels were
  rendered and inspected. The KVL/KCL network, node, current directions, balance
  cards, and paired bars were checked. The RLC plot initially clipped its overshoot and overlapped the y-axis
  label; the plot range and axis title were corrected before the final build. The
  motor figure was checked for the electrical/mechanical coupling, load and
  back-emf arrows, tachometer, time-scale labels, and steady-speed line.
- Book records: scope, pilot note, README, learner READMEs, figure-lab README,
  shared-UI comment, manifest, appendix, and figure registry updated for Chapter 7.
  No obsolete chapter or experiment count remains in the checked files.

**Post-review explanation — impedance and s-domain elements.** The circuit-laws
section now defines impedance as $Z(s)=V(s)/I(s)$, gives the admittance
$Y(s)=1/Z(s)$, and derives $Z_L=Ls$ and $Z_C=1/(Cs)$ from the element laws. Table
7.1 lists the resistor, inductor, and capacitor laws and impedances. The new text
explains that $s$ acts as differentiation and $1/s$ as integration under zero
initial conditions, states the DC and large-$|s|$ limits, and records that nonzero
stored energy adds source terms rather than fitting the simple impedance relation.

**Post-review derivation — RLC transform.** “A series RLC network” now transforms
the KVL equation term by term, applies the derivative rule to the inductor and
capacitor laws, substitutes $I(s)=CsV_C(s)$, and divides by $V_{in}(s)$. It also
shows the impedance-divider algebra and the equivalent second-order time-domain
equation as checks. This removes the former jump from the time-domain laws to the
final transfer function.

**Post-review explanation — admittance.** The first definition of admittance now
has a box explaining $Y(s)=1/Z(s)=I(s)/V(s)$, its siemens unit, the three element
admittances, parallel addition versus series impedance addition, and the difference
between an element relation and a material conductivity. It also records the
$s=0$ open/short limits. This box appears on page 116.

**Post-review display improvement — KVL/KCL balances.** The Experiment 7.1 balance
cards now show the nonzero left and right sides of each balance—for example
$3.000\ \text{A}=1.500\ \text{A}+1.500\ \text{A}$ and
$12.000\ \text{V}=6.000\ \text{V}+6.000\ \text{V}$—with paired comparison bars.
The residual values remain in the readout table so the check is still explicit
without making the main panel look like a set of zeros. Static Figure 7.1 was
regenerated, and the caption now describes the nonzero sides.

**Post-review notation — subscripts.** In Figure 7.1 and Experiment 7.1, the
resistor labels are now $R_1$, $R_2$, and $R_3$, and the resistor-voltage
variables are written as $V_{R1}$, $V_{R2}$, and $V_{R3}$ with $V_s$ for the
source. The static figure and the lab controls/readouts use the same notation.
The SVG subscript implementation was then changed from accumulated `dy` offsets to
`baseline-shift`, so each subscript returns to the baseline and later variables no
longer drift downward. The static figure was regenerated after that correction.

**Post-review notation — Figure 7.2.** The source and output labels now typeset
$v_{in}$ and $v_C$ as baseline subscripts rather than literal `v_in` and `v_C`
strings. The live lab, static figure, and visible details text use the same
notation. The renumbered 07.2 and 07.3 labs also had inherited mojibake in their
Unicode units and punctuation from the earlier directory rename; those files were
repaired and their figure titles renumbered correctly.

**Post-review default — unequal branches.** Figure 7.1 and Experiment 7.1 now use
$R_2=3\ \Omega$ and $R_3=5\ \Omega$ with $R_1=2\ \Omega$ and $V_s=12\ \text{V}$.
The default node voltage is $5.806\ \text{V}$ and the currents are
$3.097\ \text{A}$, $1.935\ \text{A}$, and $1.161\ \text{A}$, so the two branches
carry visibly different currents while the KCL and KVL residuals remain zero. The
deliberately named balanced-branches preset keeps $R_2=R_3$ as a comparison case.

## Findings

### Critical

None.

### Major

None found in the internal checks. Independent technical and learning review
remain open; this record cannot substitute for them.

### Minor

- The Chapter 7 figure text is compact in the 6 × 9 in trim; labels were checked
  for overlap, and the axis titles are preferred over rotated labels where the
  latter crowded the plots.
- The ideal motor ignores magnetic saturation, commutation, thermal drift, sensor
  noise, backlash, actuator limits, and controller action. These are stated
  limits, not omissions to repair in this pilot.
- The motor's load torque and voltage are both applied as steps from rest in
  Experiment 07.3. The page labels this as a two-input step test; the voltage
  case can be isolated by setting load torque to zero.

### Opportunity

- A later sample-specific lab or an extension exercise could add a separate
  load-step operating-point test, after the chapter's zero-initial-condition
  treatment is secure.
- A short measurement exercise could use a current-shunt reading from an actual
  safe low-voltage bench; hardware is not required for the pilot.

## Open actions

- Independent technical reviewer: recalculate the RLC and motor transfer
  functions, steady values, load signs, units, answers, and the time-constant
  distinctions.
- Learning/accessibility reviewer: check KVL/KCL, motor signs, the block
  schematic, the capture of `K_t`/`K_e`, and the transition from Chapter 5.
- Target-reader test: run `reader-test.md` with at least five readers and record
  unaided and assisted results. No reader test has been run.
- Book owner: decide whether the three figure labs remain unnumbered exploratory
  experiments or later gain a companion module. No decision is assumed here.
- Chapter 6 remains unimplemented. Chapter 7 is valid at its stated prerequisites;
  Chapter 12 still lacks Chapter 8.

## AI and safety record

- The chapter includes an optional mentor prompt and a constructed, clearly
  labelled Audit the AI item. No live AI service is used or tested.
- The no-AI route is the equations, units, steady-state calculation, and
  simulation.
- The optional observation asks the reader to observe a safe everyday electrical
  or motor system without opening it or defeating a guard. No mains-voltage or
  airborne hazard is required.
- AI prompts ask for redaction of personal, commercial, and site information.
- No AI-generated figure was treated as evidence; both figures were drawn for
  this project and checked against the equations.

## PDSA record

**Plan.** Test whether a circuit-to-motor sequence can move a Chapter 5 reader to
KVL/KCL, impedance, RLC and motor transfer functions, load and measurement
scaling, without turning into a controller or second-order performance chapter.

**Do.** Built the Chapter 7 package, three labs, and integration. Ran the model,
page, full-suite, build, figure-link, and narrow-viewport checks.

**Study.** All implemented checks passed. The main content risk remains the
second-order RLC/motor material: it is derived and simulated but deliberately not
classified by damping ratio, natural frequency, settling, or overshoot. The
Chapter 7 outline's time-constant requirement was met with `L/R` and `J/b` and a
clear statement of coupling. Independent reader evidence is still absent.

**Act.** Process to independent technical/learning review and target-reader
testing. Do not mark G1 or G2 passed. No chapter-template change is requested by
this internal record.

## Reader-facing disclosure

Chapter 7 is a pilot draft. It uses one optional mentor prompt and three optional
offline experiments, not a scored practice app. The chapter's static text,
answers, and figures work without AI or a network connection.
