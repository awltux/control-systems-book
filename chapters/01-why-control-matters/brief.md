# Chapter Brief — 1 Why Control Matters

| Field | Value |
|---|---|
| Status | Pilot draft in progress; no independent review or reader testing yet |
| Chapter type | Core |
| Prerequisites | None |
| Companion pages | Two optional figure experiments (Figures 1.1 and 1.2); no scored practice app |
| Source map | N 1; O 1; D 1.1–1.3; B 1; S 1 |

## Reader and prerequisites

The reader has completed, or is close to completing, secondary school and is comfortable with simple graphs and arithmetic. No prior control engineering, calculus, complex numbers, matrices, or programming is required.

The chapter assumes only that the reader can:

- interpret a simple graph;
- use inequalities such as “below 19 °C”;
- describe everyday machines such as a room heater or an electric motor.

## Purpose and outcomes

The opening compares a carefully planned heating timetable with a simple thermostat. The plan uses a forecast; the thermostat uses a measurement of the actual temperature. The chapter gives names to the difference and establishes the central habit of looking for the measurement, the comparison, and the action.

By the end, the reader can:

1. identify a control goal, controlled variable, reference or setpoint, sensor, controller, actuator, plant, and disturbance in a described loop;
2. distinguish an open-loop system from a closed-loop (feedback) system by how the measurement is used;
3. distinguish a regulator, which holds a target against disturbances, from a servo, which follows a changing target;
4. trace the direction of measurement and action around a block diagram and identify a missing measurement; and
5. explain why feedback can correct an unpredicted disturbance, while naming conditions under which it cannot or is a poor choice.

The central task is to label the greenhouse loop, decide whether a feedback loop or a timetable is appropriate for a stated greenhouse requirement, and justify the decision under an unpredicted disturbance.

This chapter prepares the reader for the design cycle in Chapter 2 and the signal-and-feedback language of Chapter 3. It is the first step in the book's prerequisite chain; it does not by itself supply the Chapters 5 and 8 prerequisites of Chapter 12.

## Teaching plan

- **Driving problem:** why can a simple thermostat outperform a carefully planned heating timetable?
- **Opening:** two otherwise identical greenhouses, one with a fixed timetable and a logging thermometer, one with a thermostat. A windy afternoon and an open ventilation door provide the disturbance.
- **Concept sequence:** everyday feedback; the parts of a loop; measurement, comparison, and correction; open-loop schedules; closed-loop feedback; regulator versus servo; failure when the disturbance changes the plant.
- **Mathematical on-ramp:** none. The chapter uses only comparisons, simple inequalities, and graph reading. The signal and equation language is introduced later.
- **Visuals:** an original constructed comparison chart and an original open-loop/closed-loop block diagram. The chart is explicitly labelled as illustrative, not measured data. Both figures link to optional offline experiments that let the reader vary the heater, disturbance, and loop structure.
- **Figure experiments:** Figure 1.1 links to a thermal model experiment; Figure 1.2 links to a signal-path experiment. Both pages provide a pin-image control that keeps the live image at the top of the viewport while the reader scrolls through and adjusts the controls. They are supplemental, deterministic, no-AI experiments, not scored practice items.
- **Worked example:** the greenhouse loop, including sensor placement and a trace through a door-opening disturbance.
- **Applied work:** label the conveyor-motor loop (or compare it with the greenhouse loop) and compare a timetable with feedback. The Part I project turns this into a recorded comparison.
- **Part Project link:** Part I Project — The first loop. This chapter supplies the vocabulary and the architecture comparison the project needs.
- **Companion pages:** two optional figure experiments in `control-systems-lab/figure-labs/`. There is no scored practice app and no app-specific mentor pack in this pass.
- **Mentor use:** ask an AI assistant for three everyday feedback examples, then test each against the three conditions (measurement, comparison, action). Reject sequences and correct the reasoning. A static Audit the AI item tests the suspicious claim that a timed heater is feedback. Both have a no-AI route. The figure experiments do not require or use AI.

## Practice and evidence

- **Exercise ladder:** concept check; classification; signal tracing; diagnosis of a timer-plus-logger claim; design of a greenhouse loop; prediction of sensor and actuator failures; exploration of examples at home or school; and a regulator-versus-servo comparison.
- **Answers:** in [`answers.md`](answers.md), including the conveyor-motor label and the activity check.
- **Success evidence:** target readers correctly label the greenhouse loop; separate a fixed sequence from feedback; trace a missing-measurement fault; and justify one architecture with a named disturbance. The planned five-reader protocol is in [`reader-test.md`](reader-test.md). No reader test has been run. Optional browser evidence will record whether the linked experiments clarify or distract.
- **Likely misconceptions:** a sensor alone makes feedback; a timer or programme is automatically feedback; feedback always improves performance; a controller must be electronic; the controller measures the disturbance directly; feedback can overcome an undersized heater or achieve an impossible target.
- **Accessibility:** every symbol and term is defined; the block diagram uses text labels as well as colour; the chart has a clear legend and a caption that identifies it as constructed. The linked experiments expose their pin/unpin state and keep the image visible while controls are adjusted.

## Sources and risks

- **Primary sources:** Nise, *Control Systems Engineering*, chapter 1; Ogata, *Modern Control Engineering*, chapter 1; Dorf and Bishop, *Modern Control Systems*, chapter 1, sections 1.1–1.3; Burns, *Advanced Control Engineering*, chapter 1; Sundaram, ECE 380 notes, chapter 1.
- **Supplementary sources:** none needed for this draft.
- **Originality:** the two-greenhouse comparison, figures, experiments, motor example, exercises, and explanations are original. No source figure or exercise is copied.
- **Technical risk:** “controller” can be used to mean either a feedback controller or any decision device. The chapter defines it broadly and uses “open-loop controller” for a timer or sequencer. The plant/actuator boundary for a motor is also a modelling choice; it is stated explicitly in the answer.
- **Pedagogical risk:** the chapter has no mathematics, so it may feel too easy. The design-cycle application and evidence questions are intended to keep the cognitive demand in reasoning rather than calculation.
- **Safety risk:** no mains or real heating hardware is needed. The opening is a constructed example. The Part I project must use simulation or a safely instrumented setup with supervision. The chapter warns readers not to bypass safety devices or modify mains heaters.
- **Framing risk:** the “cheap thermostat” framing could be read as a universal claim. The text and chart make clear that feedback corrects an unpredicted disturbance; a schedule may be more efficient when conditions are predictable.
- **Link risk:** the current figure links use paths that work only in the shared workspace. The stable mapping is in [`figure-links.json`](../../figure-links.json); a public base URL and QR generation remain to be set before print release.
- **Rights:** no permissions are needed for the original material, including the two figure experiments.
