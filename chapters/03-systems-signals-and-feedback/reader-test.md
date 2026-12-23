# Reader Test Protocol — Chapter 3 Systems, Signals, and Feedback

| Field | Value |
|---|---|
| Status | Not yet run |
| Chapter version | Pilot draft 0.1 |
| Companion pages | Two optional figure experiments; no scored practice app or mentor pack |
| Purpose | Gather evidence for the G2 learning gate |

## Participants

Recruit at least **five target readers** who have completed Chapters 1 and 2 or can use their vocabulary. They should not have contributed to this chapter or worked as its independent reviewer. Record relevant preparation only in broad terms; do not collect unnecessary personal data.

Tell each participant:

- this is a test of the chapter, not of them;
- they may stop at any point;
- they should think aloud where possible;
- hints are allowed and will be counted, but the 80% success criteria count unaided performance;
- the session is not an examination.

Obtain consent before any audio or screen recording. The default is written notes only, with no recording.

## Materials

- the chapter and a calculator or paper;
- a blank signal-map sheet with fields for: system boundary and plant; controlled variable; reference; measurement; error; control signal; actuator; actuator action and plant input; output; disturbance; noise; sensor bias, scaling or stuck; actuator bias, scaling or saturation; sensor lag; take-off points; feedforward path; diagnostic tests; and assumptions;
- printed greenhouse and motor-loop sketches;
- a printed copy of the **exact Exercise 3 text and its described sketch**: it shows a subtraction, `error = 1000 rpm − 9.0 V = 991`, sends that number to a controller, and sends the same 9.0 V directly to the motor as a drive command. The controller and the subtraction are present; do not add or ask about a missing controller or missing subtraction. The defects are the units, the measurement-as-command path, the missing comparison scaling, and the undefined controller-output relationship;
- a scoring sheet (below).

No app, browser, or AI service is required for the core protocol. If a browser is available, the two optional experiments can be offered after the core tasks.

## Session plan (about 90–100 minutes)

1. **Introduction (5 min).** Explain the purpose and the no-judgement rule.
2. **Opening and signal vocabulary (10 min).** Ask what is wrong with the “every arrow is temperature” diagram. Record which roles and units the reader names without prompting.
3. **Scale conversion (10 min).** Use Exercise 2. Ask for the reference and measurement in volts, the error in volts, and the physical shortfall in rpm. Record whether the reader distinguishes the controller's voltage error from the physical shortfall and says which units the controller receives.
4. **Diagnose a diagram (10 min).** Use the prepared Exercise 3 stimulus. Ask for the unit error, the signal-role error, and the scaling/controller-output problem. Do not prompt with a definition; do not ask for a missing controller or missing subtraction.
5. **Faults and predictions (10 min).** Use Exercises 4 and 5. Ask the reader to place each fault — including sensor scaling and stuck, actuator scaling, and actuator saturation — and to predict the effect of a noisy or biased sensor and a biased or saturated actuator. Ask how they would distinguish a sensor fault from a real temperature change and a weak actuator from a plant disturbance.
6. **Feedforward (10 min).** Use Exercise 6. Ask where the feedforward path enters, what model and sign it needs, and what remains for feedback.
7. **Central applied task (30 min, unaided).** Use Exercise 8 for the greenhouse and a sketch of the motor loop. Ask the reader to label units, signs, fault entry points, take-off points, one feedforward path, two diagnostic tests, and assumptions. Record whether the map can be followed by another person. Give no substantive hints for this task; if the reader asks for help, give only a neutral clarification and record it. A substantive hint makes the central-task result assisted, not score 3.
8. **Optional experiments (5–10 min, only if a browser is available).** Use Experiment 3.1 to compare the error in volts and rpm and inject a fault. Use Experiment 3.2 to turn feedforward off or remove the door measurement. Record whether the experiments clarified, distracted, or were unavailable.
9. **Debrief (5 min).** Ask which term or idea is still unclear and what the reader would change.

## Scoring

Score each participant on each criterion from **0 to 3**:

- **3 — independent:** correct and adequately explained with no substantive hint; may use the chapter and a calculator.
- **2 — minor hint:** completed after a minor clarification or with an incomplete but substantially correct explanation; recorded as assisted.
- **1 — substantial help:** completed only after a substantial hint or with a major gap.
- **0 — cannot begin:** cannot answer or starts in a way that would not meet the task.

Only **score 3** counts as a criterion being met for the 80% success criteria. Score 2 and lower are reported separately as assisted performance. A substantive hint on the central task makes that participant's central-task result assisted, not score 3.

| Criterion | What must be evidenced without substantive help |
|---|---|
| C1 — Boundary and roles | States the system boundary and plant; names the controlled variable, reference, measurement, control signal, actuator, actuator action/plant input, and output. |
| C2 — Comparison, units, and signs | Compares reference and measurement in compatible units; distinguishes unity and non-unity feedback; shows sum signs and take-off points; assigns units to the compared signals and the error. |
| C3 — Error and tracking | Distinguishes the 1.0 V controller error from the 100 rpm physical shortfall; explains that they coincide only when the comparison is in output units. |
| C4 — Faults and predictions | Places process disturbance, sensor noise, sensor bias, sensor scaling, sensor stuck, actuator bias, actuator scaling, actuator saturation, sensor lag, and comparison scaling; predicts the effect of a noisy or biased sensor and a biased or saturated actuator; states what feedback can and cannot distinguish. |
| C5 — Feedforward | Adds a feedforward path with the measured door state or known command, a model, the sign, and a stated limitation; keeps feedback for unmeasured effects and model error. |
| C6 — Central applied task | Produces the greenhouse and motor signal maps with boundary, roles, units, signs, take-off points, fault entry points, one feedforward path, diagnostic tests, and assumptions; another person can follow the map; explains why it is justified. |
| C7 — Diagnosis and assumptions | Finds the present defects in the Exercise 3 stimulus without inventing missing parts; states one test that separates sensor bias from a real output change and one that separates actuator bias/scaling/saturation from a plant disturbance; names remaining assumptions. |

| Participant | C1 | C2 | C3 | C4 | C5 | C6 | C7 | Hints and time | Notes |
|---|---|---|---|---|---|---|---|---|---|
| P1 | | | | | | | | | |
| P2 | | | | | | | | | |
| P3 | | | | | | | | | |
| P4 | | | | | | | | | |
| P5 | | | | | | | | | |

Add rows if the sample is larger than five. Record the number of participants and the number of score-3 results for each criterion in [`review.md`](review.md).

## Success criteria

The chapter can move to the next learning-gate decision only when the evidence shows:

- at least 80% of participants score 3 on **C1–C7** in the unaided scoring;
- the central applied task (C6) is completed unaided by at least 80% of participants, matching GOAL's pilot criterion;
- at least 80% can explain what feedback can and cannot distinguish and name a test that separates a faulty sensor or actuator from a real output change;
- no reader is blocked by an unstated prerequisite or a terminology ambiguity.

Report the score-2 (assisted) results alongside the unaided results. Do not replace assisted results with unaided ones.

The experiment-use observations are an optional pilot study of the figure-lab pattern, not a G2 requirement for this chapter. Record whether the link was usable and whether the experiment helped the reader explain the figure.

If the test fails, record the observed difficulty, revise the chapter or exercise, and test the revised material again. Do not erase the failed observation.

## Before the session

- Confirm that the reader can use the Chapter 1 and Chapter 2 vocabulary; do not assume calculus, transfer functions, or controller tuning.
- Have the no-app route available. The core protocol does not need an app or AI.
- If a browser is available, open the two experiment links beforehand and confirm that they load offline.
- Check that the Exercise 3 stimulus includes the subtraction and the controller and that the tester does not describe them as missing.

## After the session

Record the date, sample, unaided and assisted scores, results, and revisions in [`review.md`](review.md). This file must not be marked “run” on the basis of an AI-only cold read. A later human target-reader result is required for G2.
