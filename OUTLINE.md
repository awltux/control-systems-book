# Control Systems: From Beginner to Expert — Book Outline

**Status:** planning blueprint. The chapter architecture, learning features, and source maps are defined here; manuscript chapters are not yet drafted.

This outline turns [GOAL.md](GOAL.md) into a teachable sequence. It assumes the reader starts with secondary-school mathematics, not with engineering calculus. It builds a practical competence in classical control, then extends that competence to state-space, digital, robust, and emerging approaches before an independently completed capstone.

---

## 1. The reader's journey

The book is a single climb, not a collection of unrelated topics:

| Stage | Parts | The reader moves from | The reader moves to |
|---|---|---|---|
| Foundations | I | Everyday ideas of keeping something on target | A system view, the control design cycle, and the mathematical language of change |
| Modelling and dynamics | II–III | A physical description of a plant | Validated models, time response, stability, feedback trade-offs, and accuracy |
| Classical design | IV | Analysis of a fixed loop | Designing loops with root locus and frequency-response tools, including practical limits |
| Modern methods | V | Transfer-function thinking | State-space analysis, observers, optimal design, and robustness |
| Digital and real systems | VI | A controller on paper | A sampled, constrained, embedded implementation and a safety case |
| Expert practice | VII | Separate techniques | Integrated judgment, critical use of advanced methods, and a defended capstone |

**Default route:** Parts I–VII in order.

**Targeted routes:**

- **Classical control:** Parts I–IV.
- **Modern control:** Parts I–III, chapters 18–19, then chapters 24–28.
- **Digital implementation:** Parts I–IV, then chapters 29–31; chapter 26 is recommended alongside chapter 30.
- **Expert/capstone route:** Parts I–VII, including the surveys in chapters 33–36 and the capstone in chapter 37.

AI support is an optional layer threaded through every route. No route requires AI access.

---

## 2. How the book teaches

### 2.1 The five-step design cycle

Every applied chapter uses the same cycle:

**Frame → Model → Design → Test → Learn**

The cycle is revisited at increasing depth rather than presented once and forgotten. Early chapters use it qualitatively. Later chapters use it to organise specifications, models, controller architectures, experiments, and design reviews.

### 2.2 The exercise ladder

Each chapter has practice at five levels:

1. **Concept check** — explain or classify.
2. **Calculate** — perform and check a quantitative procedure.
3. **Diagnose** — find the error in a model, plot, assumption, or design.
4. **Design** — choose parameters or structure to meet a specification.
5. **Explore** — extend to a new plant, simulation, experiment, or argument.

Most chapters also have a short "Try it now" prompt with an answer. The answer appendix provides answers and concise worked solutions; design exercises include a rubric or reference solution so that self-study readers can judge their work.

### 2.3 Mathematics just in time

Mathematical tools appear immediately before they are needed:

- Chapters 4–5 introduce rates, differential-equation ideas, complex numbers, and Laplace methods.
- Chapter 11 introduces vectors and matrices just before state-space modelling.
- Chapter 29 introduces sampling and the z-transform before digital design.
- Chapters 34–35 introduce data and learning concepts only as needed for those surveys.

"Math on-ramp" boxes give the minimum mechanics and the meaning; "Going deeper" sections give optional derivations. A reader can complete the core path without the optional depth, but not by skipping the on-ramps.

### 2.4 The companion workspace, fixed practice apps, and the AI mentor

The optional digital companion is a **git repository that DeepSeek Harness (DSH) can open as its workspace**. It contains fixed practice apps, their specs and tests, app-specific mentor packs, and a learner-facing instruction file. The authoring rules for this book are not reader-facing mentor instructions; the learner workspace needs its own mentor-facing `AGENTS.md`.

There are three layers:

- **Authoring AI (publication time).** An authoring AI may generate static apps, exercise variants, checks, and hint material from reviewed specifications. Every generated artefact is tested, reviewed, versioned, and frozen before release. It is a publication input, not a live service.
- **Static practice apps (reading time).** Fixed, deterministic, interactive exercises with visible controls, readouts, self-checks, and session export. They can provide immediate feedback and support many practice variants, but they do not call a language model. They run without AI.
- **Reader-facing AI mentor (reading time).** The mentor knows the app's mentor pack and, where available, the learner's read-only session state. It explains the app, asks questions, gives hints, critiques reasoning, and suggests the next experiment. It does not regenerate official exercises, change the app, or pretend to see controls it has not been told about.

Many practice items may be delivered as fixed applications, but an app is not the only route: each chapter retains practice that can be completed without an app. Official variants are frozen; if the mentor offers an extra variation, that variation is clearly optional and unscored.

High-value app surfaces include parameter-response explorers (first- and second-order systems, root locus, Bode and Nyquist plots); model and diagnosis drills (block diagrams, linearisation, stability); tuning and design sandboxes (PID, lead-lag, state feedback, LQR); and sampling or implementation checkers. Open-ended capstone argument, design defence, and reflective writing remain primarily written and reviewed work. Where practical, apps should be self-contained browser applications with no server or network dependency; a reference model in a scripting language may support authoring and tests. The publishing pipeline may generate a large indexed candidate bank from validated models and templates; only a reviewed subset enters an edition.

The mentor is a **thinking partner that must be checked**, not an answer machine. Every chapter has an optional mentor activity, with a mentor prompt or a design-review prompt. The prompts are portable: they work with a capable assistant that can read the app's mentor pack and can be replaced by self-explanation, peer discussion, or written reflection. DSH is the reference runtime for the workspace, while the app assets and prompts remain usable with other assistants or without AI.

The AI mentor operates under these principles:

1. **Hint before answer.** Prompts ask for a question, hint, counterexample, or alternative explanation before a full solution.
2. **Attempt before assistance.** The reader attempts the problem first, then uses the mentor to compare reasoning.
3. **Grounded in the app.** Before answering questions about app behaviour, the mentor uses the mentor pack and available session state. If an element is not documented or visible, it says so.
4. **Verify before believing.** Mentor claims are checked against equations, units, simulations, measurements, or the text.
5. **Use is optional and disclosable.** Every activity has a no-AI version. Assessed work records how AI was used.
6. **Privacy and safety come first.** No personal, proprietary, or safety-critical data goes into a public AI service; no unverified AI-generated code runs on hardware.

Two recurring devices keep this practical:

- **Mentor prompt:** a prompt that helps the reader question, explain, practise, or critique. Its useful output is usually a better question, not a final answer. Prompts refer to an app by ID and version where relevant.
- **Audit the AI:** a short, author-created example of plausible but flawed AI-style reasoning that the reader must test with the chapter's methods. This requires no live AI account and teaches verification directly. Each part includes at least one such activity.

Chapter 2 introduces how to use the workspace and the mentor. Each app includes a short help card and an app-specific mentor pack. Chapter 35 is about AI *inside* control systems; it is deliberately separate from the use of AI to learn the material. Appendix H collects prompts, a verification checklist, and a disclosure template.

### 2.5 Projects, labs, and cases

The book has three recurring technical threads:

- **Smart greenhouse** — a temperature, humidity, light, and water system that grows from a simple on/off loop into a constrained, digital, multi-loop design. It is the main capstone case.
- **DC motor** — a fast electromechanical plant for modelling, time response, PID, root locus, frequency response, state feedback, and digital implementation.
- **Inverted pendulum** — an unstable plant for linearisation, state-space design, observers, optimal control, and nonlinearity.

Each part ends with a **Part Project** that produces an artefact: a design brief, a plant dossier, a performance report, a controller design review, a state-space stabiliser, a digital implementation dossier, or the capstone. Labs are simulation-first and may be supported by a fixed practice app. Hardware extensions are optional, low-cost where possible, and never assumed. App sessions can be exported for the mentor; the app's self-checks remain the primary feedback and need no AI.

---

## 3. Sources, labels, and coverage

The source abbreviations used in chapter maps are:

| Label | Source summary |
|---|---|
| **N** | [Nise, *Control Systems Engineering*, 7th ed.](references/control-systems-engineering.md) |
| **O** | [Ogata, *Modern Control Engineering*, 5th ed.](references/modern-control-engineering.md) |
| **D** | [Dorf and Bishop, *Modern Control Systems*, 12th ed.](references/modern-control-systems.md) |
| **B** | [Burns, *Advanced Control Engineering*](references/advanced-control-engineering.md) |
| **S** | [Sundaram, ECE 380 Course Notes](references/ece380-control-systems-notes.md) |

Chapter type labels:

- **Core** — part of the main beginner-to-competent route.
- **Advanced** — assumes the core and develops professional-level methods.
- **Survey** — a guided map with explicit limits, not a specialist treatment.
- **Capstone** — integration and defended practice.

A source listed against a chapter means it is a principal or supporting source for the chapter's scope, not that its text or examples may be copied. All explanations, diagrams, and exercises will be original.

### Coverage snapshot

- **Nise** supplies the strongest teaching architecture and the main classical-control spine: outcomes, modelling, time response, stability, steady-state error, root locus, frequency response, state-space design, and digital control.
- **Ogata** supplies the most detailed worked procedures for classical design, PID, frequency-response design, process-plant modelling, state-space design, and LQR.
- **Dorf and Bishop** supply the robustness chapter, the continuous design-example idea, performance trade-offs, and application framing.
- **Burns** supplies the compact advanced route: digital design, state-space, LQR/LQG, robust control, and intelligent-control surveys.
- **Sundaram** supplies precise definitions and derivations, especially for complex numbers, Laplace methods, Bode/Nyquist reasoning, feedback, and the state-space introduction.

**Known gaps in the supplied references:** adaptive control, formal nonlinear-control theory, networked/hierarchical control, safety certification, and AI mentoring/practice-app production are not covered in depth by the five sources. Chapters 33–34 and 36 are therefore surveys; chapter 32 is a professional-practice synthesis; and the static-practice and AI-mentor layer is original to this book. Any supplementary source used while drafting those chapters must be recorded in the chapter brief.

---

## 4. Front matter

1. **Title page and contents**
2. **Preface: why this book, who it is for, and what "expert" means here**
3. **How to use this book:** chapter structure, labels, learning paths, exercise ladder, and the optional mentor layer
4. **The companion workspace and AI mentor:** how to open the repository, find app IDs, export session state, use the mentor, and verify its claims
5. **Safety, tools, and honest claims:** simulation versus hardware, model limits, and the difference between a classroom design and a certified system
6. **Conventions:** symbols, SI units, graph conventions, sign conventions for feedback, and notation for time, frequency, and transforms

---

## 5. Parts and chapters

### Part I — Foundations: from real problems to a control language

**Purpose:** establish the systems view, the design cycle, and the minimum mathematics needed for transfer functions. The reader should be able to describe a feedback loop before being asked to analyse it.

**Part Project — The first loop.** Compare a timed, open-loop heating schedule with feedback control of a small enclosure (simulated or safely instrumented). Produce a goal, block diagram, test protocol, two data records, and a reflection on disturbances. This project is deliberately qualitative: it establishes the habit of defining success measures and testing claims.

#### 1. Why Control Matters

**Core · Prerequisites:** none.

- **Driving problem:** Why can a cheap thermostat outperform a carefully planned heating schedule?
- **You will be able to:** identify a control goal, a controlled variable, a sensor, a controller, an actuator, a plant, and a disturbance; compare open-loop and closed-loop operation; explain tracking versus disturbance rejection.
- **Concept path:** everyday feedback systems; components of a loop; measurement and correction; open-loop schedules; feedback; regulator versus servo examples; failure when a disturbance changes the plant.
- **Applied work:** label the greenhouse and DC-motor loops; compare a fixed heating schedule with a feedback rule.
- **Mentor prompt:** Ask the AI mentor for three everyday feedback examples, then test each against the chapter's definition. Reject examples that are only sequential steps; correct the reasoning.
- **Practice focus:** component identification; signal-direction tracing; spotting a missing measurement; predicting what fails under a disturbance.
- **Sources:** N 1; O 1; D 1.1–1.3; B 1; S 1.

#### 2. The Control Design Cycle

**Core · Prerequisites:** chapter 1.

- **Driving problem:** Why is "choose a controller gain" the wrong first step?
- **You will be able to:** turn a vague need into measurable objectives and constraints; state assumptions; distinguish requirements from proposed solutions; use the Frame–Model–Design–Test–Learn cycle; plan an evidence-based design review.
- **Concept path:** needs versus specifications; performance, constraints, and risk; model choice; design trade-offs; test evidence; iteration; design reviews; using the AI mentor as a question-generator with verification and disclosure rules.
- **Applied work:** write a one-page design brief for a greenhouse temperature loop without choosing a controller yet.
- **Mentor prompt:** Ask for questions that expose missing constraints, then audit a short AI-generated plan for untested assumptions. The reader must decide which requirements are acceptable; the mentor does not set the goal.
- **Practice focus:** rewrite vague goals as specs; identify conflicting constraints; compare two design approaches; critique a flawed plan.
- **Sources:** N 1.5; D 1.4–1.5, 1.9; O 1.4; S 1.

#### 3. Systems, Signals, and Feedback

**Core · Prerequisites:** chapters 1–2.

- **Driving problem:** What exactly is a "signal," and how does a physical loop become a block diagram?
- **You will be able to:** draw a canonical feedback loop; distinguish reference, measurement, error, control, disturbance, and noise; represent sensors and actuators as imperfect components; explain negative feedback and feedforward.
- **Concept path:** system boundaries; inputs and outputs; sensors; actuators; set point; error; disturbance; noise; unity and non-unity feedback; feedforward paths; measurement dynamics; block-diagram conventions.
- **Applied work:** map the greenhouse and motor loops, including where disturbances and noise enter.
- **Mentor prompt:** Explain the greenhouse loop to the AI mentor, then ask it to identify ambiguities in the explanation. Compare its list with the chapter's signal definitions and redraw the diagram.
- **Practice focus:** complete a loop from a verbal description; locate each signal; predict the effect of a noisy sensor or a biased actuator.
- **Sources:** N 1.3; O 1.2–1.3; D 1.3, 4.2–4.4; B 1.2–1.3; S 1, 10.

#### 4. Describing Change

**Core · Prerequisites:** chapters 1–3.

- **Driving problem:** How can we describe something that changes over time without already knowing calculus?
- **You will be able to:** interpret a graph's slope as a rate; write simple balances as differential equations; explain state, input, output, equilibrium, and linearity; check an equation's units and signs.
- **Concept path:** variables versus parameters; rate of change; accumulation; first-order balances; initial conditions; steady state; linear versus nonlinear systems; superposition; dimensional checking.
- **Applied work:** turn a water-tank balance and a simple heater balance into word equations and then differential equations; compare predicted slopes with a simulation.
- **Mentor prompt:** Ask for a physical explanation of each term in an equation, then check the explanation against a graph, the sign conventions, and a direct simulation. Ask for the explanation, not the solution.
- **Practice focus:** read slopes and areas; identify state and input; write a balance; check units; diagnose a sign error.
- **Sources:** O 2; D 2.2; B 2.2–2.3; S 1.

#### 5. From Change to Transfer Functions

**Core · Prerequisites:** chapter 4.

- **Driving problem:** Can we stop solving every differential equation by hand and still see speed, oscillation, and stability?
- **You will be able to:** use complex numbers for magnitude and phase; apply the Laplace transform to common signals using a table; obtain a transfer function from a linear differential equation; identify poles and zeros; interpret simple inverse transforms.
- **Concept path:** complex plane; Laplace transform as a tool; operational properties; simple inverse transforms; transfer functions; proper and improper systems; poles and zeros; impulse response; limits of the method.
- **Applied work:** derive the transfer function of a tank and an RC network; compare the predicted step response with a direct differential-equation simulation.
- **Mentor prompt:** Ask for an alternative explanation of complex frequency, then test it on a simple first-order system by checking signs, units, and limiting behaviour. Audit a plausible but incorrect pole-zero statement.
- **Practice focus:** complex arithmetic; simple Laplace transforms; transfer functions from ODEs; pole/zero identification; dimensional consistency.
- **Sources:** N 2.2–2.3; O 2.2; D 2.4–2.5; B 3.2–3.3; S 2–4.

---

### Part II — Models of Real Plants

**Purpose:** turn physical behaviour into useful models, including the decision to linearise. The reader learns that a model is a purposeful approximation, not a photograph of reality.

**Part Project — Plant dossier.** Produce and validate models for a water tank, a DC motor, and one greenhouse zone. Each dossier includes purpose, assumptions, free-body or balance diagram, equations, operating point, validation data, and a statement of where the model should not be trusted.

#### 6. Mechanical Plants

**Core · Prerequisites:** chapters 4–5.

- **Driving problem:** How do mass, spring, and damper decide how a vent flap or robot joint moves?
- **You will be able to:** draw free-body diagrams; set sign conventions; model translation and rotation; include inertia, stiffness, damping, and gears; derive a transfer function.
- **Concept path:** force/torque balances; mass–spring–damper; rotational analog; gears; lossless and lossy couplings; friction; energy and limiting cases.
- **Applied work:** model a greenhouse vent actuator or a mass–spring–damper; compare the predicted response with simulation.
- **Mentor prompt:** Ask the AI mentor to list the assumptions in a mechanical model, then compare the list with the chapter's model and identify a neglected torque or sign convention.
- **Practice focus:** free-body diagrams; sign errors; gear ratios; rotational inertia; predict the effect of added damping.
- **Sources:** N 2.5–2.8; O 3; D 2.2; B 2.4; S 6.1.

#### 7. Electrical and Electromechanical Plants

**Core · Prerequisites:** chapters 4–5.

- **Driving problem:** How does an applied voltage become torque and speed in a DC motor?
- **You will be able to:** model electrical networks using KVL/KCL and impedance; derive transfer functions for RLC and DC-motor systems; include back emf and torque constant; distinguish electrical and mechanical time constants.
- **Concept path:** circuit laws; Laplace-domain impedances; DC motor electromechanical coupling; load torque; back emf; inductance versus inertia; measurement transfer functions.
- **Applied work:** derive the DC-motor speed model and compare open-loop step responses with different parameters.
- **Mentor prompt:** Ask for a critique of a motor model that omits back emf, inductance, or friction. Test the critique against the equations and a simulation; do not accept a list without checking each term.
- **Practice focus:** circuit transfer functions; polarity and sign conventions; unit checks; predict the effect of load torque.
- **Sources:** N 2.4, 2.7–2.8; O 3; D 2.2; B 2.5; S 6.1.

#### 8. Fluid, Thermal, and Process Plants

**Core · Prerequisites:** chapters 4–5.

- **Driving problem:** Why does a tank level respond slowly while a heater may have a delay?
- **You will be able to:** use mass and energy balances; model tank level, valve flow, and lumped thermal systems; identify flow nonlinearities; recognise transport delay; find an operating-point time constant.
- **Concept path:** conservation balances; inflow/outflow; valve and orifice behaviour; hydrostatic head; thermal capacitance and resistance; lumped versus distributed models; dead time; actuator limits.
- **Applied work:** model a water tank and a greenhouse thermal zone with lumped parameters; locate the operating point and test a small disturbance.
- **Mentor prompt:** Ask the AI mentor to list the measurements needed to identify your thermal model, then challenge every unstated assumption about mixing, losses, and transport delay.
- **Practice focus:** flow and energy balances; linear versus nonlinear valve terms; operating-point shifts; delay versus time constant.
- **Sources:** O 4; B 2.6–2.7; D 2.2.

#### 9. Block Diagrams and System Interconnections

**Core · Prerequisites:** chapters 3, 5, 6–8.

- **Driving problem:** When subsystems are connected, how do we calculate overall behaviour without getting lost?
- **You will be able to:** manipulate block diagrams; compute closed-loop transfer functions; handle multiple inputs and disturbances; use superposition; convert a schematic into a loop model.
- **Concept path:** series, parallel, and feedback rules; moving pick-off points and summing junctions; canonical loops; disturbance transfer functions; multiple-input/multiple-output signal paths; when signal-flow methods help.
- **Applied work:** reduce the greenhouse loop and compute the disturbance-to-temperature transfer function; verify with simulation.
- **Mentor prompt:** Ask for an alternative reduction sequence, then check it algebraically and numerically. Compare the final transfer functions; locate the step where a mentor shortcut changes the result.
- **Practice focus:** reduce a diagram; reconstruct it from equations; track a disturbance; identify a missing feedback path.
- **Sources:** N 5; O 2.3; D 2.6–2.7; B 4.2; S 6.2.

#### 10. Linearization and Operating Points

**Core · Prerequisites:** chapters 5, 8.

- **Driving problem:** Real plants are nonlinear, yet our design tools are linear. When is the linear approximation honest?
- **You will be able to:** find equilibria; linearise one-dimensional and multivariable models using a first-order expansion; interpret local validity; test a range of operation; identify phenomena that disappear in linear models.
- **Concept path:** equilibrium; perturbation variables; truncation; local slope; operating-point dependence; linearisation of tank flow and pendulum equations; nonlinear effects such as friction, saturation, and dead zone.
- **Applied work:** linearise a tank and the inverted pendulum about chosen operating points; compare responses at small and large amplitudes.
- **Mentor prompt:** Ask for an explanation of local validity, then design and run a simulation that breaks the approximation. Audit an AI claim that "linearisation makes the system linear."
- **Practice focus:** equilibrium selection; derivative/coefficient calculation; validity-range testing; reading an operating-point shift.
- **Sources:** N 2.10–2.11, 3.7; O 2.7; D 2.2–2.3; B 2.2–2.3; S 17.2.

#### 11. State-Space Models

**Core · Prerequisites:** chapters 5, 8, 10.

- **Driving problem:** What if the future behaviour depends on more than one internal variable?
- **You will be able to:** define a state vector; build A, B, C, D matrices; write a vector first-order equation; relate state space to a transfer function; recognise non-unique state choices; use matrices for bookkeeping.
- **Concept path:** state variables; state equation and output equation; matrix on-ramp; dimension checks; block-diagram construction; state-space forms of the tank, motor, and pendulum; relation to transfer functions; simulation.
- **Applied work:** construct state-space models for the motor and inverted pendulum; compare their transfer functions and responses with the earlier models.
- **Mentor prompt:** Ask for an alternative state vector and check that it gives the same input–output response. Use the AI mentor to explain the coordinate change, then verify the equivalence.
- **Practice focus:** interpreting matrix dimensions; writing state equations; converting between models; checking a transformation; identifying physically meaningful states.
- **Sources:** N 3; O 2.4–2.6; D 3; B 8; S 17.1.

---

### Part III — Dynamics, Stability, and Feedback

**Purpose:** learn to predict, measure, and explain dynamic behaviour, and to judge a feedback design by more than "it settles."

**Part Project — Performance verdict.** For the plants modelled in Part II, predict and then measure time response, stability, steady-state error, and sensitivity. Recommend one change and quantify its benefit and cost. The report must separate model error from controller limitation.

#### 12. First-Order Dynamics

**Core · Prerequisites:** chapters 5, 8.

- **Driving problem:** Why does a tank fill quickly at first and then creep toward its final level?
- **You will be able to:** interpret a time constant; predict first-order step and ramp responses; read steady-state gain; relate pole location to speed; fit a time constant to data.
- **Concept path:** first-order transfer function; time constant; 63% point; initial slope; settling; steady-state gain; pole location; measurement lag; why a "fast" process still has a limit.
- **Applied work:** identify the water-tank time constant from simulation and from noisy data; propose a sensor/filter change.
- **Mentor prompt:** Ask for everyday first-order examples, then check whether each really has a single dominant time constant. Correct any example that hides a second dynamic effect.
- **Practice focus:** predict response; extract time constant; interpret a pole; identify the physical cause of a slow response.
- **Sources:** N 4.3; O 5.2; D 5.2–5.3; B 3.5; S 7.1.

#### 13. Second-Order Dynamics and Performance

**Core · Prerequisites:** chapter 12.

- **Driving problem:** Why does a faster motor position loop overshoot or ring?
- **You will be able to:** use the standard second-order form; explain natural frequency and damping ratio; relate them to overshoot, rise time, peak time, and settling time; choose parameters for sensible trade-offs.
- **Concept path:** complex poles; underdamped, critically damped, and overdamped cases; performance measures; settling-time conventions; pole locations; design specifications; speed versus oscillation trade-off.
- **Applied work:** map a motor's step responses for several damping ratios; choose a response envelope for a positioning task.
- **Mentor prompt:** Ask the AI mentor to predict how each performance measure changes when damping or natural frequency changes, then compare its prediction with simulated responses and correct any absolute claims.
- **Practice focus:** read a second-order plot; compute specifications; diagnose excessive oscillation or sluggishness; design for a stated response envelope.
- **Sources:** N 4.4–4.6; O 5.3; D 5.3; B 3.6–3.7; S 7.2, 8.

#### 14. Higher-Order Systems and Dominant Dynamics

**Core · Prerequisites:** chapter 13.

- **Driving problem:** Real plants have extra lags, filters, and delays. When can a second-order approximation be trusted?
- **You will be able to:** identify dominant poles; explain the effects of additional poles and zeros; recognise a nonminimum-phase zero; distinguish a delay from an extra pole; test a reduced model.
- **Concept path:** time-scale separation; dominant-pole approximation; pole-zero near-cancellation and its dangers; right-half-plane zero; nonminimum-phase response; pure delay; model reduction; simulation-based validation.
- **Applied work:** add a sensor filter and a delay to a motor loop; compare the original and reduced models.
- **Mentor prompt:** Ask which poles dominate and which effects a simplified model misses. Audit an AI response that ignores a right-half-plane zero; verify with a step response.
- **Practice focus:** rank poles; predict extra dynamics; refuse an invalid simplification; test model-reduction claims.
- **Sources:** N 4.7–4.9; O 5.4; D 5.4, 5.8; B 3.8.

#### 15. Stability and the Routh–Hurwitz Test

**Core · Prerequisites:** chapters 5, 9, 13.

- **Driving problem:** At what gain does a correcting loop become an oscillator or a runaway system?
- **You will be able to:** define bounded-input/bounded-output and internal stability; locate closed-loop poles; apply the Routh–Hurwitz criterion; handle special cases; find a gain range; assess relative stability.
- **Concept path:** characteristic equation; right-half-plane poles; marginal stability; Routh array; special rows; parameter ranges; eigenvalue connection; hidden unstable modes.
- **Applied work:** find the stable gain range for the greenhouse loop; simulate at and near the boundaries.
- **Mentor prompt:** Ask for special-case Routh problems and edge cases, then verify each by direct pole calculation. Treat an AI-derived stability condition as a hypothesis.
- **Practice focus:** Routh arrays; special cases; parameter design; diagnose sign errors; interpret a marginally stable case.
- **Sources:** N 6; O 5.6; D 6; B 5.1–5.2; S 9.

#### 16. The Benefits and Costs of Feedback

**Core · Prerequisites:** chapters 3, 9, 15.

- **Driving problem:** Feedback rejects disturbances and reduces sensitivity—so why is it not always the right answer?
- **You will be able to:** compute and interpret sensitivity; show how feedback reduces parameter sensitivity and disturbance effects; explain noise amplification and loop bandwidth; articulate the cost of feedback.
- **Concept path:** error feedback; sensitivity functions; disturbance transfer; sensor noise; bandwidth; robustness–performance trade-offs; feedback versus feedforward; when the measurement is the limiting component.
- **Applied work:** compare open- and closed-loop greenhouse behaviour under a disturbance and a noisy sensor.
- **Mentor prompt:** Ask the AI mentor to argue for and against adding feedback to a specific system. Require it to name the evidence for each claim; check the arguments against the simulations.
- **Practice focus:** compute sensitivity; predict noise and disturbance effects; critique one-sided design claims; choose a feedback architecture.
- **Sources:** N 5.3, 7.7; D 4; B 4.1–4.3; S 10.

#### 17. Steady-State Accuracy and Integral Action

**Core · Prerequisites:** chapters 7, 15–16.

- **Driving problem:** The oven sits two degrees low forever. Why does the controller not fix it?
- **You will be able to:** define steady-state error; classify system type; calculate error for step and ramp inputs; use error constants; explain integral action; recognise actuator limits and potential instability.
- **Concept path:** error definitions; unity-feedback error; system type; static error constants; disturbance error; integral action; reset action; wind-up preview; how accuracy interacts with stability.
- **Applied work:** compare proportional and integral control for a greenhouse temperature loop; quantify error and settling.
- **Mentor prompt:** Ask for system-type problems, then check each answer's assumptions and units. Identify a case where increasing gain improves an error number but destroys stability.
- **Practice focus:** classify system type; compute error; add integral action; diagnose persistent offset; evaluate the cost of accuracy.
- **Sources:** N 7; O 5.8; D 5.6; S 11.

---

### Part IV — Classical Design

**Purpose:** design loops, not just analyse them. The reader learns to move deliberately among time, root-locus, and frequency descriptions, and to recognise when the "textbook loop" is no longer the real problem.

**Part Project — Controller design review.** Build and compare at least two credible controllers for the greenhouse (for example, PID and a lead-lag compensator). Present specifications, design calculations, simulation evidence, robustness checks, and a recommendation. The review must name the conditions under which the recommendation would change.

#### 18. Root Locus

**Core · Prerequisites:** chapters 9, 13, 15.

- **Driving problem:** How do closed-loop poles move as a controller parameter changes, and how do we choose that parameter?
- **You will be able to:** derive the root-locus conditions; sketch a locus; identify breakaway points and asymptotes; select gain for a transient specification; explain positive and negative loci; interpret sensitivity.
- **Concept path:** magnitude and phase conditions; construction rules; real-axis segments; asymptotes; breakaway/break-in; gain selection; generalised locus; design with a variable parameter.
- **Applied work:** sketch and compute a motor or greenhouse root locus; choose gain; compare the predicted response with simulation.
- **Mentor prompt:** Ask for a qualitative prediction before plotting, then compare it with the rules and a numerical plot. When the prediction is wrong, locate the rule or convention that was ignored.
- **Practice focus:** sketch from rules; compute locus points; select gain; diagnose a missed branch or sign.
- **Sources:** N 8–9; O 6; D 7; B 5.3–5.4; S 13.

#### 19. PID Control

**Core · Prerequisites:** chapters 17–18.

- **Driving problem:** How can an operator tune a real loop without turning the plant into an oscillator?
- **You will be able to:** explain the physical action of P, I, and D; choose a PID structure; tune using at least two methods; recognise wind-up, derivative noise, and derivative kick; tune with actuator limits; state the limits of a tuning rule.
- **Concept path:** proportional, integral, and derivative effects; parallel/standard/ideal forms; integral wind-up; anti-windup; derivative filtering; Ziegler–Nichols and other tuning starting points; two-degree-of-freedom and modified structures; model-based tuning; practical commissioning.
- **Applied work:** tune a greenhouse temperature loop and a motor speed loop under noise and saturation constraints; compare with the predictions.
- **Mentor prompt:** Ask for tuning hypotheses from described data, then test them in simulation. Audit an AI claim that a tuning rule is universal, and record the assumptions the rule requires.
- **Practice focus:** identify P/I/D contributions; tune with constraints; diagnose oscillation, offset, and noise amplification; modify an unsafe tuning.
- **Sources:** O 8; D 7.6, 9.9, 12.6; B 4.5; S 12; N 9.

#### 20. Frequency Response and Bode Plots

**Core · Prerequisites:** chapters 5, 12–13.

- **Driving problem:** How can a sinusoidal test reveal speed, stability, and sensitivity across frequency?
- **You will be able to:** obtain a frequency response; construct Bode plots; use asymptotes; read gain and phase margins; relate bandwidth and resonance to time response; explain the effect of zeros and delays.
- **Concept path:** sinusoidal steady state; jω substitution; decibels; poles and zeros; Bode asymptotes; bandwidth; resonance; nonminimum-phase systems; experimental transfer-function estimation.
- **Applied work:** identify a simulated motor's frequency response and compare Bode predictions with step-response behaviour.
- **Mentor prompt:** Ask for a time-domain interpretation of a Bode feature, then check it against the step response. If the interpretation is vague, ask for a falsifiable prediction and test it.
- **Practice focus:** sketch Bode plots; read magnitude/phase; interpret bandwidth; diagnose an incorrect asymptote or sign.
- **Sources:** N 10; O 7.2; D 8; B 6.1–6.3; S 4–5, 14.

#### 21. Nyquist Plots and Stability Margins

**Core · Prerequisites:** chapters 15, 20.

- **Driving problem:** Bode margins are useful, but what does a Nyquist plot add—and why must encirclements be counted carefully?
- **You will be able to:** construct and interpret a Nyquist plot; apply the encirclement criterion; handle poles on the imaginary axis; read gain and phase margins; explain conditionally stable systems.
- **Concept path:** complex mapping; Nyquist contour; open-loop poles; encirclement count; stability criterion; margins; relative stability; delays and nonminimum-phase systems.
- **Applied work:** plot a loop's Nyquist diagram; verify its margins against Bode; test a time-delayed loop.
- **Mentor prompt:** Ask the AI mentor to explain the encirclement counting, then check its sign and orientation against a worked example. Deliberately look for the convention error that enters many generated explanations.
- **Practice focus:** count encirclements; determine closed-loop stability; compare margins; diagnose a contour or orientation error.
- **Sources:** N 10.3–10.7; O 7.5–7.7; D 9; B 6.4; S 16.

#### 22. Lead, Lag, and Loop Shaping

**Core · Prerequisites:** chapters 18, 20, 21.

- **Driving problem:** A plant is too slow, too inaccurate, or too oscillatory. How do we reshape its loop without creating a worse problem elsewhere?
- **You will be able to:** design lead and lag compensation; use root-locus and Bode methods; explain how each network shifts performance; iterate against noise and bandwidth limits; compare compensator structures.
- **Concept path:** lead phase and speed; lag and low-frequency gain; lag-lead; PI/PD links; design procedures from both root locus and Bode; prefiltering; design iteration; interaction with actuator limits.
- **Applied work:** design a lead-lag compensator for the DC motor; compare it with PID for the same specifications.
- **Mentor prompt:** Ask for two design alternatives and their trade-offs, then simulate both. Require the AI to identify the condition under which each design fails.
- **Practice focus:** design to a specification; calculate network parameters; compare candidates; diagnose a design that meets one measure but violates another.
- **Sources:** N 11; O 7.10–7.13; D 10; B 6.6; S 15.

#### 23. Practical Limits: Noise, Saturation, Delay, and Uncertainty

**Core · Prerequisites:** chapters 16, 19–22.

- **Driving problem:** The design passes the assignment and fails the equipment. What has been left out?
- **You will be able to:** identify and model practical limits; include sensor noise, actuator saturation, rate limits, and time delay; evaluate robustness margins; design filters and anti-windup; produce a test plan.
- **Concept path:** measurement noise; filtering; actuator saturation and rate limits; integration wind-up; dead time; unmodelled dynamics; parameter uncertainty; filters and bandwidth; commissioning tests; safe fallback.
- **Applied work:** stress-test the greenhouse controller; show how noise, saturation, and delay degrade it; add anti-windup and a sensor filter; retest.
- **Mentor prompt:** Ask the AI mentor for a failure-mode list, then rank the modes by evidence and test the top three. Mentor suggestions are hypotheses, not findings.
- **Practice focus:** diagnose a limit-induced failure; choose a filter; design an anti-windup measure; write an acceptance test.
- **Sources:** N 10.12–10.13; O 5.7; D 4.7, 9.7, 12; B 6.7; S 12.4.

---

### Part V — State-Space and Modern Control

**Purpose:** move beyond input–output thinking to internal dynamics, estimation, optimality, and robustness. This part provides the working vocabulary for modern control and the foundation for advanced study.

**Part Project — Stabilise and trade off.** Model an inverted pendulum, test controllability and observability, design state feedback and an observer, and compare pole placement with an LQR design. Test the design under realistic uncertainty and sensor noise.

#### 24. State-Space Analysis

**Advanced · Prerequisites:** chapter 11.

- **Driving problem:** How do eigenvalues and eigenvectors reveal the internal modes of a system?
- **You will be able to:** solve the linear state equation; compute the state-transition matrix; interpret eigenvalues and eigenvectors; transform coordinates; relate modes to physical behaviour.
- **Concept path:** state solutions; matrix exponential; eigenvalues and modes; eigenvectors and coupling; diagonalisation; similarity transformations; transfer-function relation; stability from eigenvalues.
- **Applied work:** analyse the motor and inverted-pendulum models; identify modes and simulate them.
- **Mentor prompt:** Ask for a physical interpretation of an eigenvector, then verify it by simulating an initial condition along that direction. Mentor labels are not evidence.
- **Practice focus:** compute and interpret eigenvalues; solve simple state equations; test coordinate transformations; diagnose a missing mode.
- **Sources:** N 3, 5.7; O 9; D 3, 6.4; B 8.1–8.3; S 17.

#### 25. Controllability, Observability, and Realisation

**Advanced · Prerequisites:** chapter 24.

- **Driving problem:** Can the available actuator shape every mode? Can the available sensor see every mode?
- **You will be able to:** test controllability and observability; explain them physically; relate them to transfer-function cancellations; identify uncontrollable or unobservable modes; specify sensor/actuator placement requirements.
- **Concept path:** controllability matrix; observability matrix; rank tests; physical interpretation; minimum realisation; hidden modes; duality; MIMO cases.
- **Applied work:** test sensor and actuator arrangements for a pendulum and a motor; find a placement that cannot stabilise or observe a mode.
- **Mentor prompt:** Ask for a counterexample to a plausible "more sensors always help" claim, then verify the ranks and modes. Audit an AI answer that confuses controllability with observability.
- **Practice focus:** perform tests; interpret rank; connect a hidden mode to a physical arrangement; diagnose an unobservable sensor choice.
- **Sources:** N 12.3, 12.6; O 9.6–9.7; D 11.2; B 8.4; S 17.5.

#### 26. State Feedback, Pole Placement, and Observers

**Advanced · Prerequisites:** chapters 24–25.

- **Driving problem:** If the state is not measured, can it be estimated well enough to control the system?
- **You will be able to:** design state feedback; place poles; design an observer; combine feedback and observer; analyse separation; include reference inputs and steady-state accuracy.
- **Concept path:** feedback gain; pole-placement conditions; Ackermann and alternative methods; observer dynamics; separation principle; observer-based compensator; noise sensitivity; servo design; integral action.
- **Applied work:** stabilise an inverted pendulum with state feedback and an observer; simulate sensor noise and initial-state errors.
- **Mentor prompt:** Ask for a design review of a feedback/observer pair, then test each objection with simulation. Require the AI to identify which state is hardest to estimate and why.
- **Practice focus:** compute gains; place poles; test an observer; diagnose an unstable observer; compare state measurement with estimation.
- **Sources:** N 12; O 10; D 11; B 8.4; S 17.5.

#### 27. Optimal Control and Linear Quadratic Regulation

**Advanced · Prerequisites:** chapter 26.

- **Driving problem:** If performance is a trade-off between error and effort, can we state it as an optimisation problem?
- **You will be able to:** define a quadratic cost; explain LQR weights; interpret the Riccati solution; compare designs; explain the limits of optimality; outline the Kalman filter/LQG idea.
- **Concept path:** cost functions; state and control weighting; LQR; Riccati equation; closed-loop properties; trade-off studies; LQG and separability; model dependence of optimal designs.
- **Applied work:** perform an LQR weight-trade-off study on the motor or pendulum; compare the result with pole placement.
- **Mentor prompt:** Ask for an interpretation of each weight and its likely effect, then simulate the weight sweep. Do not rely on the AI mentor to compute or verify the Riccati solution.
- **Practice focus:** interpret weights; compare responses; assess control effort; identify a poorly specified cost.
- **Sources:** O 10.8; D 11.7; B 9.1–9.5.

#### 28. Robust Control and Uncertainty

**Advanced · Prerequisites:** chapters 21, 23, 26–27.

- **Driving problem:** The model is wrong and the plant changes. What can a design still guarantee?
- **You will be able to:** describe uncertainty with parameter, additive, and multiplicative models; interpret sensitivity and complementary sensitivity; assess stability and performance robustness; explain the idea of H-infinity design; compare robust approaches.
- **Concept path:** uncertainty sources; nominal definitions of stability and performance; robust stability; small-gain intuition; robust PID/IMC concepts; H-infinity as a design framework; trade-offs and conservatism.
- **Applied work:** stress-test the greenhouse or pendulum design with parameter variation and unmodelled delay; compare nominal and robust designs.
- **Mentor prompt:** Ask for realistic uncertainty scenarios, then test them with simulations. Identify which mentor scenario is physically implausible and why.
- **Practice focus:** define an uncertainty set; check robustness; interpret sensitivity; diagnose a design that is optimal but fragile.
- **Sources:** D 12; B 9.6–9.9; O 10.9.

---

### Part VI — Digital and Real Systems

**Purpose:** turn a continuous-time idea into an implemented, safe, and testable system. The reader learns what sampling, computation, sensors, actuators, and constraints do to a design.

**Part Project — Digital implementation dossier.** Convert one Part IV or Part V controller to a digital design; choose a sample rate; implement it in simulation or on a safe development board; test noise, saturation, timing, and fault conditions; document the safe operating envelope.

#### 29. Sampling and the z-Transform

**Advanced · Prerequisites:** chapters 5, 12–13, 20.

- **Driving problem:** A computer sees the plant only at clock ticks. What changes?
- **You will be able to:** explain sampling and aliasing; use Shannon's sampling theorem as a design constraint; derive and use z-transforms; obtain discrete-time models; test stability in the z-plane.
- **Concept path:** sample-and-hold; sampling period; aliasing; Shannon's theorem; z-transform; mapping between s- and z-planes; discrete transfer functions; stability; discrete state-space preview.
- **Applied work:** sample a motor loop at several rates; demonstrate aliasing and stability changes; compare continuous and discrete responses.
- **Mentor prompt:** Ask for alias examples at different sample rates, then verify the frequencies mathematically and in simulation. Mentor explanations of phase wrapping are useful only after the convention is checked.
- **Practice focus:** compute z-transforms; map poles; predict sampling effects; diagnose an aliasing error.
- **Sources:** N 13; D 13; B 7.1–7.5.

#### 30. Digital Control Design and Implementation

**Advanced · Prerequisites:** chapters 19, 22, 29.

- **Driving problem:** A continuous controller works on paper. How do we implement it without breaking stability or performance?
- **You will be able to:** discretise a continuous controller; choose a sample time; design digital compensation; handle quantisation and timing; structure the computation; test implementation effects.
- **Concept path:** zero-order hold; Euler, Tustin, and other approximations; direct digital design; sample-rate selection; digital root locus; integrator realisation; finite word length; timing jitter; code structure and testing.
- **Applied work:** convert a PID and a lead-lag design to digital form; compare sample rates; implement a structured controller in simulation.
- **Mentor prompt:** Use the AI mentor to review implementation code and propose tests, then independently verify every arithmetic step and run the tests. Audit a generated implementation plan that fails to check the sample-period limit or numerical stability. Do not run unverified generated code on hardware.
- **Practice focus:** choose a sample rate; discretise; check stability; diagnose an implementation difference; design a regression test.
- **Sources:** N 13.3–13.11; D 13.4–13.9; B 7.4–7.7.

#### 31. Sensors, Actuators, and Embedded Control

**Advanced · Prerequisites:** chapters 19, 23, 30.

- **Driving problem:** The controller is fine, but the measurement is noisy, the valve sticks, and the motor driver saturates.
- **You will be able to:** select and model sensors; design filters; account for ADC/DAC, PWM, motor drivers, and actuator dynamics; implement anti-windup and rate limits; plan fault tests; understand embedded timing and wiring constraints.
- **Concept path:** sensor characteristics; noise and bias; calibration; analog/digital conversion; filtering; PWM; H-bridges; actuator dynamics; saturation and rate limits; watchdogs; timing; diagnostics; safe states.
- **Applied work:** implement a temperature or motor controller with sensor filtering, output saturation, and a safe stop; test fault and noise cases.
- **Mentor prompt:** Ask for a hazard and test-plan review, then verify code line by line. The mentor may suggest unsafe shortcuts; require physical and logical safeguards before any hardware test.
- **Practice focus:** choose a sensor; design a filter; identify quantisation; diagnose saturation; write a hardware test plan.
- **Sources:** B 7.1; N 13.11 and lab features; D 1.6; S 12.4.

#### 32. Safety, Reliability, and Professional Practice

**Advanced · Prerequisites:** Parts I–V; can be read alongside chapter 31.

- **Driving problem:** What could go wrong, who is affected, and when should a control system not be deployed?
- **You will be able to:** identify hazards; perform a basic FMEA; distinguish verification from validation; design fail-safe behaviour and redundancy; discuss reliability, cybersecurity, ethics, and professional responsibility; evaluate the limits of AI in safety-critical contexts.
- **Concept path:** hazards and risk; normal versus fault behaviour; FMEA; fail-safe and fail-operational states; redundancy; testing and commissioning; data integrity; human factors; standards and certification awareness; sustainability; AI opacity and accountability.
- **Applied work:** build a safety case for the greenhouse; include failure modes, safe states, and an incident exercise.
- **Mentor prompt:** Use the AI mentor to challenge a safety case and enumerate failure modes, then check each claim against failure analysis and evidence. Do not treat a generated checklist as a certification argument.
- **Practice focus:** identify hazards; complete an FMEA; design a safe state; critique a weak safety claim; analyse an incident.
- **Sources:** D 1.4, 1.7, 4.7; N 1.7; this chapter requires supplementary professional-practice sources, which must be documented in the chapter brief.

---

### Part VII — Expert Practice

**Purpose:** develop judgment at the edges of classical control. The surveys give the reader a map of major frontiers, the vocabulary to ask better questions, and the discipline to distinguish a demonstration from a guarantee.

**Part Project — Capstone.** Design, test, and defend a complete control system. The default is the smart greenhouse; a student may propose another system with the same scope. The capstone must integrate a model, a controller, a digital implementation, a safety analysis, and an evidence-based design review.

#### 33. Nonlinear Control

**Survey · Prerequisites:** chapters 10, 15, 19, 24–28.

- **Driving problem:** Linear control works near an operating point. What happens when the plant moves far from it?
- **You will be able to:** identify nonlinearities; explain saturation, dead zone, friction, and hysteresis; recognise limit cycles and multiple equilibria; explain gain scheduling and feedback linearisation; state the assumptions of a linear design and test its range.
- **Concept path:** nonlinear phenomena; phase-plane intuition; equilibrium classification; limit cycles; describing-function idea; gain scheduling; feedback linearisation; Lyapunov stability as a concept; simulation-based verification.
- **Applied work:** simulate an inverted pendulum or tank over a large range; design a gain-scheduled controller; compare local and global behaviour.
- **Mentor prompt:** Ask the AI mentor to list the nonlinear effects in a model, then select and test the ones that matter. The mentor often defaults to generic lists; evidence decides.
- **Practice focus:** identify nonlinearity; test validity; design and compare a switched or scheduled scheme; diagnose a limit cycle.
- **Sources:** N 4.9; O 2.7; S 17.2. Formal nonlinear-control coverage requires supplementary sources and must be recorded.

#### 34. Adaptive and Learning Control

**Survey · Prerequisites:** chapters 26–27.

- **Driving problem:** What if the plant changes, so a fixed controller becomes inaccurate—or unsafe?
- **You will be able to:** distinguish adaptation from learning; explain system identification, self-tuning, model-reference adaptive control, iterative learning, and reinforcement learning at a conceptual level; discuss stability, data, and safety limits.
- **Concept path:** why adapt; online identification; parameter adaptation; MRAC; self-tuning; iterative learning; learning from data; exploration versus safety; simulation-to-reality gap; validation.
- **Applied work:** simulate a motor with changing gain; compare fixed, scheduled, and adaptive control; state the stability conditions you can test.
- **Mentor prompt:** Ask the AI mentor to explain an adaptive scheme, then identify which stability claim is unproven. The mentor can help generate ways to falsify a learning algorithm, not certify it.
- **Practice focus:** reason about adaptation and data; test a claim; design a safe experiment; identify a dangerous exploration strategy.
- **Sources:** B 10 (neural/evolutionary ideas only); adaptive control requires supplementary sources, clearly recorded.

#### 35. Intelligent and Data-Driven Control

**Survey · Prerequisites:** chapters 28, 34; basic data concepts from the chapter's on-ramp.

- **Driving problem:** When models are unavailable or poor, can data and approximate reasoning help—and how would we know?
- **You will be able to:** explain fuzzy control, neural-network models, and data-driven control at a conceptual level; identify data requirements and failure modes; distinguish correlation from intervention; design a validation plan; explain opacity, overfitting, and safety concerns.
- **Concept path:** data on-ramp (samples, features, labels, train/test split, and metrics); fuzzy sets and rules; neural-network basics; supervised learning; reinforcement learning; data quality and leakage; model validation; hybrid model-based/data-driven designs; interpretability; safety; AI *inside* the control loop versus AI *for learning*.
- **Applied work:** implement a simple fuzzy or learned controller for a simulated plant; compare it with a classical design; document data, validation, and failure cases.
- **Mentor prompt:** Use the AI mentor to compare approaches and challenge claims. Audit an AI claim that low training error proves good control, then test it on held-out data and a different operating condition. A fluent explanation is not evidence of generalization.
- **Practice focus:** identify a data problem; design a validation test; critique an overconfident result; compare model-based and learned approaches.
- **Sources:** B 10; D 1.8; N, O, and S do not provide a substantial data-driven-control treatment.

#### 36. MIMO, Networked, and Hierarchical Systems

**Survey · Prerequisites:** chapters 25–26.

- **Driving problem:** What changes when there are many inputs and outputs, distributed sensors, and communication delays?
- **You will be able to:** explain interaction and coupling; identify when single-loop designs fail; describe decentralised, hierarchical, and networked architectures; recognise delay, packet loss, and coordination limits; state the assumptions of a coordinated design.
- **Concept path:** MIMO coupling; interaction measures; decentralised versus centralised control; hierarchy and coordination; network delays and packet loss; time synchronisation; scalability; security and privacy.
- **Applied work:** build a two-zone greenhouse or two-motor example; test a decentralised design and then a networked delay.
- **Mentor prompt:** Ask the AI mentor for an interaction or failure scenario, then test it. Check whether its proposed architecture survives delay and sensor loss.
- **Practice focus:** identify coupling; choose an architecture; test a network effect; diagnose a coordination failure.
- **Sources:** B 8.4, 9.9; O 9–10; D 11.2. Networked and hierarchical control require supplementary sources and must be labelled as a survey.

#### 37. Capstone: Design, Prove, and Explain

**Capstone · Prerequisites:** Parts I–VI and at least two survey chapters.

- **Driving problem:** Can you take a real need from an idea to a tested, safe, defensible design?
- **You will be able to:** define requirements; choose and validate models; compare architectures; design and test a controller; implement it digitally; evaluate safety, cost, and limits; present a coherent evidence-based case.
- **Concept path:** project framing; requirements and test plan; design reviews; model and controller selection; implementation; verification and validation; safety case; cost and maintainability; ethics; technical communication; AI-use disclosure.
- **Applied work:** the default smart greenhouse integrates temperature, humidity, light, and water loops, but the student may choose another system of comparable scope. Deliverables include a requirements brief, model, design comparison, test evidence, safety analysis, implementation notes, and a final defence.
- **Mentor prompt:** Use the AI mentor as a design-review partner: ask for missing assumptions, adversarial tests, and alternative architectures; require it to name the evidence behind each claim. Keep an AI-use log, verify every substantive claim, and present what the mentor got wrong.
- **Practice focus:** milestone reviews; peer red-teaming; design defence; post-test diagnosis; a reflective report on decisions, evidence, and limits.
- **Sources:** N design/case-study apparatus; O worked design examples; D continuous design example; B case studies; S theory. The capstone is a new synthesis, not a source exercise.

---

## 6. Back matter

- **Appendix A — Math on-ramps:** algebra, graphs, trigonometry, rates and sums, complex numbers, and the minimum calculus intuition used in the text.
- **Appendix B — Laplace and z-transform tables,** with the conventions used in the book and a short guide to partial fractions.
- **Appendix C — Matrix and linear-system reference:** notation, operations, eigenvalues, and solving small systems.
- **Appendix D — Simulation and measurement cookbook:** model setup, numerical solver choices, plotting, unit checks, data fitting, and reproducibility notes.
- **Appendix E — Units, symbols, and notation:** SI units, time and frequency conventions, signal names, and sign conventions.
- **Appendix F — Lab and hardware safety:** safe low-voltage practice, actuators, heat, batteries, emergency stops, and when not to build.
- **Appendix G — Answers, hints, and worked solutions:** answers and brief checks for all exercises, with fuller solutions for representative and design tasks.
- **Appendix H — Learning with the AI mentor:** tool-neutral mentor prompts, a verification checklist, a disclosure template, privacy rules, and the "Audit the AI" protocol.
- **Appendix I — Companion workspace guide:** repository setup, app catalogue, controls and session export, mentor-pack conventions, and safe use of the workspace.
- **Appendix J — Glossary and further reading:** terms in plain language and a guide to the supplied references and further study.

The index and final cross-reference pass are production tasks, not content-development tasks.

---

## 7. Editorial invariants for every chapter

1. The opening problem must be understandable before the new mathematics.
2. Every symbol must be defined at first use; every equation carries units and, where relevant, a limiting-case check.
3. Every chapter must contain at least one fully worked example, at least one diagnostic task, and at least one design decision.
4. Every chapter must state its assumptions and the conditions under which the model or method fails.
5. Every chapter must connect its methods to the design cycle and to at least one running case or project.
6. Every chapter must distinguish what the model says from what a real system might do.
7. Every chapter must provide an optional mentor activity that has a no-AI equivalent and a verification step.
8. Figures and exercises must be original or properly licensed. A source figure may be used to understand an idea, not copied into the manuscript.
9. Each chapter must name its primary sources and any supplementary sources used for gaps or surveys.
10. No chapter may depend on a specific AI model, proprietary tool, or external service.
11. Any practice app must run without AI, pass deterministic tests, and be versioned with the mentor pack that describes its controls and expected behaviour.
12. Official exercises, answer keys, and app variants are frozen at publication; anything the mentor generates at reading time is clearly optional and unscored.
