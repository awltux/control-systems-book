# Chapter Brief — 3 Systems, Signals, and Feedback

| Field | Value |
|---|---|
| Status | Pilot draft; fresh internal consistency review recorded. Independent technical/learning review and target-reader testing not yet completed |
| Chapter type | Core |
| Prerequisites | Chapters 1 and 2 |
| Companion pages | Two optional figure experiments (Figures 3.1 and 3.2); no scored practice app and no new mentor pack |
| Source map | N 1.3; O 1.2–1.3; D 1.1, 1.3, 4.2–4.4; B 1.2–1.3; S 1 and 10 |

## Reader and prerequisites

The reader has completed Chapters 1 and 2. They can identify a control goal, controlled variable, reference, sensor, controller, actuator, plant, and disturbance; distinguish open-loop and feedback operation; and use the Frame → Model → Design → Test → Learn cycle to state a requirement and test plan. They can read simple inequalities and use ordinary arithmetic and units.

No calculus, differential equations, Laplace methods, transfer functions, matrices, programming, or controller tuning background is required. The chapter is about the information paths that later mathematics will describe.

## Purpose and outcomes

The opening is a greenhouse sketch in which every arrow is labelled “temperature.” The team has the right boxes but has not separated the physical variable, the sensor measurement, the error signal, the actuator command, a disturbance, or noise. The chapter turns that sketch into a labelled signal map.

By the end, the reader can:

1. state a system boundary and name the reference, controlled variable, measurement, error, control signal, actuator, actuator action/plant input, output, disturbance, and noise;
2. draw a feedback block diagram with summing signs, take-off points, labels, and consistent units;
3. distinguish unity from non-unity feedback and distinguish the controller's error signal from the physical tracking error;
4. locate disturbance, noise, bias, scaling, stuck, saturation, and lag faults, and predict qualitatively what feedback can and cannot observe; and
5. explain a feedforward path, its model and sign dependence, and why it does not replace feedback.

The central task is to produce a labelled signal map for the greenhouse and conveyor-motor loops, including units, one disturbance and one measurement or actuator fault, one feedforward path, and diagnostic tests. The task supplies the signal-map component of the Part I project, *The first loop*. No controller architecture or gain is chosen.

This chapter prepares the reader for Chapter 4's treatment of change and accumulation and for later block-diagram and transfer-function work. It does not supply the Chapter 5 and 8 prerequisites of Chapter 12.

## Teaching plan

- **Driving problem:** What exactly is a signal, and how does a physical loop become a block diagram?
- **Opening:** the greenhouse sketch in which every arrow is labelled “temperature.” The picture cannot show the reference, measurement, error, fault entry points, or the difference between a disturbance and sensor noise.
- **Concept sequence:** signals versus physical variables; system boundaries; blocks, arrows, summing junctions, and take-off points; signal names and units; negative feedback and summing signs; unity/non-unity feedback; controller error and physical tracking error; disturbance/noise/bias/scaling/stuck/saturation/lag faults; feedforward; diagram testing.
- **Mathematical on-ramp:** none beyond simple scaling arithmetic and units. The motor example uses 0.010 V/rpm × 900 rpm = 9.0 V and 1000 rpm × 0.010 V/rpm = 10.0 V. No differential equations or transfer functions appear.
- **Figure 3.1:** an original motor speed loop with a non-unity tachometer. The reference and measurement are in volts at the comparator; the physical output is in rpm. It marks the load-torque disturbance and tachometer noise. It links to optional Experiment 3.1.
- **Figure 3.2:** an original greenhouse loop with a temperature feedback path and a door-state feedforward path. It shows the door disturbance, feedforward block, heater, plant, sensor, and a note that feedback remains necessary. It links to optional Experiment 3.2.
- **Figure experiments:** 03.1 keeps the signal snapshot for the motor loop (open/closed loop, comparison in volts or rpm, selected faults) and adds a separate illustrative fixed-parameter time view with four measurement-point traces. 03.2 compares feedback-only, feedforward-only, and combined operation in the greenhouse and puts its topology and fixed illustrative time graphs behind **Flow diagram** and **Time graphs** tabs in one pinnable panel; the time graphs show temperature, error, feedback and feedforward correction, door measurement, and heater power across the configurations. Both are deterministic, offline, pinnable, accessible, and no-AI; neither is a scored practice surface.
- **Worked example:** the motor loop with reference 1000 rpm, actual speed 900 rpm, tachometer 0.010 V/rpm, reference scaling 10.0 V, measurement 9.0 V, and error 1.0 V representing a 100 rpm shortfall. The controller block is deliberately empty of a rule or gain.
- **Applied work:** two complete signal maps (greenhouse and conveyor motor) with units, disturbances, measurement/actuator faults, one feedforward path, and diagnostic tests.
- **Part Project link:** Part I Project — *The first loop*. Chapter 3 supplies the block diagram and signal map; Chapter 2 supplied the Frame and test plan. The project supplies the comparison records.
- **Companion pages:** two optional figure experiments in `control-systems-lab/figure-labs/`. There is no scored practice app and no app-specific mentor pack.
- **Mentor use:** explain the greenhouse loop to an AI assistant and ask it to question the explanation for missing labels, wrong directions, inconsistent units, and confused roles. Do not ask it to redesign the loop or choose a controller. The constructed Audit the AI item tests an explanation that mixes units and misclassifies feedforward and feedback. A no-AI route and a disclosure note are included.

## Practice and evidence

- **Exercise ladder:** concept classification; scaling calculation; diagram diagnosis; disturbance/noise/fault classification; fault prediction; feedforward design; scaling choice; applied signal-map; safe everyday observation. The chapter has nine exercises spanning concept, calculate, diagnose, design, and explore.
- **Answers:** in [`answers.md`](answers.md), including a motor signal table, sample maps in structured text, and a review checklist. The maps have more than one acceptable layout; judge them by label clarity, units, signs, path direction, and fault placement.
- **Success evidence:** readers label signals with units, convert a non-unity feedback loop correctly, locate faults, explain feedforward, and produce two signal maps that a second person can follow. The central applied task must be completed unaided to meet GOAL's 80% pilot criterion. The target-reader protocol is in [`reader-test.md`](reader-test.md). No reader test has been run.
- **Likely misconceptions:** the measurement is the physical output; reference and measurement may be compared without scaling; a door sensor is automatically feedback; noise and disturbance are the same; feedforward can replace feedback; a block diagram is a wiring diagram; a controller's error signal is the physical tracking error.
- **Accessibility:** figures use text labels as well as colour; labs have keyboard controls, visible readouts, live text summaries, and pin/unpin buttons with `aria-pressed`; the chapter uses short labels and no equation-only reasoning.

## Sources and risks

- **Primary sources:** Nise, *Control Systems Engineering*, section 1.3 (PDF pp. 26–28); Ogata, *Modern Control Engineering*, sections 1.2–1.3 (pp. 15–19); Dorf and Bishop, *Modern Control Systems*, section 1.1 (pp. 28–30) for the general block diagram, section 1.3 (pp. 36–42) for application context, section 4.2 (pp. 263–264) for tracking error (unity feedback), and section 4.4 (pp. 268–272) for disturbance and noise entry; Burns, *Advanced Control Engineering*, sections 1.2–1.3 (pp. 18–21); Sundaram, ECE 380 notes, chapter 1 (pp. 9–12) and chapter 10 (pp. 83–88). Non-unity feedback and the actuating-signal vocabulary are cross-checked against Nise 1.3 and Burns 1.2.3/1.3.1 because Dorf 4.2 assumes unity feedback.
- **Supplementary sources:** none needed for this draft.
- **Originality:** the motor loop, greenhouse signal maps, figures, experiments, AI audit, exercises, and explanations are original. No source figure, table, wording, or exercise is copied.

| Asset | Origin and rights |
|---|---|
| Opening sketch — “too many temperatures” | Original diagnostic drawing for this project; no source tracing, crop, or restyling. |
| Figure 3.1 — motor loop and signals | Original drawing for this project; no source tracing, crop, or restyling. |
| Figure 3.2 — feedback and feedforward | Original drawing for this project; no source tracing, crop, or restyling. |
| Signal-role and fault tables | Original wording and organization; source concepts cited in the chapter. |
| Exercises, answers, and constructed AI audit | Original to this project. |
| Labs 03.1 and 03.2 | Original deterministic models, SVG diagrams, interfaces, and tests; 03.1 also has an illustrative fixed-parameter time model. |
- **Technical risk:** “reference,” “setpoint,” “measurement,” “error,” “disturbance,” and “noise” are easy to confuse. The chapter defines each term, uses the same roles in both examples, and grounds the non-unity distinction in units.
- **Pedagogical risk:** a signal chapter can become a vocabulary exercise. The motor unit conversion, the fault table, and the applied maps make the distinctions observable.
- **Safety and privacy:** no hardware is required. Readers are told to observe, not dismantle, modify, or bypass any safety function. AI prompts require redaction of personal, commercial, and crop/owner information.
- **Source risk:** the extracted text of the supplied Burns copy is unreliable; any claim attributed to it must be checked against rendered pages. Dorf and Bishop sections 4.2–4.4 use transfer-function notation that this chapter deliberately does not use.
- **Link risk:** figure links use workspace-relative paths; a public base URL and QR generation remain deferred. The HTML build opens figure-experiment links in a new tab.
- **Rights:** no permissions are needed for the original material, figures, or experiments.

## Boundaries

This chapter has no scored practice app. The existing App 12.1 and its mentor pack belong to Chapter 12 and are not changed here. The figure labs are optional concept experiments, not official exercises. The chapter makes no claim that a diagram guarantees a safe or correct design; it is a model to be tested.
