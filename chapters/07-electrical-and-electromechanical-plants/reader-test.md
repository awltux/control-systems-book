# Reader Test Protocol — Chapter 7 Electrical and Electromechanical Plants

| Field | Value |
|---|---|
| Status | Not yet run |
| Chapter version | Pilot draft 0.1 |
| Companion pages | Three optional figure experiments; no scored practice app or mentor pack |
| Purpose | Gather evidence for the G2 learning gate |

## Participants

Recruit at least **five target readers** who have completed Chapter 5 or can use
its transfer-function notation. They should not have contributed to this chapter
or worked as its independent reviewer. Record preparation only in broad terms; do
not collect unnecessary personal data.

Tell each participant:

- this tests the chapter, not them;
- they may stop at any point;
- they should think aloud where possible;
- hints are allowed and counted;
- the session is not an examination.

Obtain consent before any recording. The default is written notes only.

## Materials

- the chapter and a calculator or paper;
- a blank electromechanical dossier with fields for schematic, KVL/KCL or balance,
  transfer function, parameters, units, time scales, steady output, measurement,
  simulation comparison, assumptions, and failure condition;
- a table of Laplace impedances and the motor equations;
- a printed copy of the constructed Audit the AI statement;
- a scoring sheet.

No app, browser, or AI service is required for the core protocol. The two figure
experiments can be offered after the core tasks if a browser is available.

## Session plan (about 90–100 minutes)

1. **Introduction (5 min).** Explain the purpose and no-judgement rule.
2. **Circuit laws and impedance (10 min).** Use Exercise 1. Ask the reader to
   write KVL, the capacitor relation, and the transfer function. Record whether
   they can replace `L` and `C` by impedances.
3. **RLC transfer function (10 min).** Use Exercise 2. Ask for the denominator,
   storage terms, and the 1 V final capacitor voltage.
4. **Motor equations (10 min).** Use Exercise 3. Ask for the electrical and
   mechanical equations and the sign of back emf, torque, friction, and load.
5. **Transfer functions and time scales (15 min).** Use Exercises 4 and 5. Ask
   for `Ω/V`, `Ω/T_L`, `D(s)`, `L/R`, and `J/b`. Record whether the reader can
   explain why the two scales are not interchangeable.
6. **Load and measurement (10 min).** Use Exercises 6 and 7. Ask for the steady
   speed with and without load, the tachometer gain, and the effect of load on
   speed.
7. **Diagnosis and limits (10 min).** Use Exercise 8 and the constructed AI
   statement. Ask the reader to correct each claim and state one failure condition.
8. **Central applied task (30 min, unaided).** Use Exercise 9. Ask for the RLC and
   motor dossiers, the steady/measurement predictions, a simulation comparison,
   and one failure condition. Give no substantive hints. If the reader asks for
   help, give only a neutral clarification and record it; a substantive hint
   makes the central-task result assisted.
9. **Optional experiments (5–10 min).** Use Experiments 7.1, 7.2, and 7.3. Record whether
   the reader can predict the effect of a parameter or load change before moving
   the control.
10. **Debrief (5 min).** Ask which term or idea remains unclear.

## Scoring

Score each criterion from **0 to 3**:

- **3 — independent:** correct and adequately explained with no substantive hint.
- **2 — minor hint:** completed with a clarification or with an incomplete
  explanation; reported as assisted.
- **1 — substantial help:** completed only after a substantial hint or with a major
  gap.
- **0 — cannot begin.**

Only **score 3** counts as meeting the 80% criterion. Score 2 and lower are
reported separately as assisted performance. A substantive hint on the central
task makes that result assisted.

| Criterion | What must be evidenced without substantive help |
|---|---|
| C1 — Circuit laws and impedance | Writes KVL/KCL, replaces `R`, `L`, and `C` by their Laplace impedances, and checks the circuit relation. |
| C2 — RLC transfer function | Derives `V_C/V_in`, identifies the two storage terms, and computes the final value. |
| C3 — Motor equations and signs | Writes the electrical and mechanical equations with correct back-emf, torque, friction, and load signs. |
| C4 — Motor transfer functions | Eliminates current, gives `Ω/V`, `Ω/T_L`, and `D(s)`, and computes steady speed. |
| C5 — Time scales and load | Computes `L/R` and `J/b`, explains why they differ, and predicts the effect of load torque. |
| C6 — Central applied task | Produces both dossiers with schematic/equations, transfer functions, time scales, predictions, simulation comparison, measurement relation, assumptions, and a failure condition; another person can follow it. |
| C7 — Diagnosis and limits | Corrects the Audit the AI claims and states the model's linear, lumped, ideal-motor, and measurement limits. |

| Participant | C1 | C2 | C3 | C4 | C5 | C6 | C7 | Hints and time | Notes |
|---|---|---|---|---|---|---|---|---|---|
| P1 | | | | | | | | | |
| P2 | | | | | | | | | |
| P3 | | | | | | | | | |
| P4 | | | | | | | | | |
| P5 | | | | | | | | | |

Add rows if the sample is larger. Record the number of participants and score-3
results for each criterion in [`review.md`](review.md).

## Success criteria

The chapter can move to the next learning-gate decision only when:

- at least 80% of participants score 3 on **C1–C7**;
- at least 80% complete the central dossier unaided, matching GOAL's pilot
  criterion;
- at least 80% distinguish back emf from applied voltage, `Ω/V` from `Ω/T_L`,
  and `L/R` from `J/b`; and
- no reader is blocked by an unstated prerequisite or by the KVL/KCL or motor
  sign conventions.

Report assisted results alongside unaided results. Do not replace them. The
optional figure-experiment observations are a pilot study of the lab pattern, not
a G2 requirement. If the test fails, record the difficulty, revise the chapter or
exercise, and retest. Do not erase the failed observation.
