# Reader Test Protocol — Chapter 5 From Change to Transfer Functions

| Field | Value |
|---|---|
| Status | Not yet run |
| Chapter version | Pilot draft 0.1 |
| Companion pages | Two optional figure experiments; no scored practice app or mentor pack |
| Purpose | Gather evidence for the G2 learning gate |

## Participants

Recruit at least **five target readers** who have completed Chapter 4 or can use
its balance and rate vocabulary. They should not have contributed to this chapter
or worked as its independent reviewer. Record relevant preparation only in broad
terms; do not collect unnecessary personal data.

Tell each participant:

- this is a test of the chapter, not of them;
- they may stop at any point;
- they should think aloud where possible;
- hints are allowed and will be counted, but the 80% success criteria count
  unaided performance;
- the session is not an examination.

Obtain consent before any audio or screen recording. The default is written notes
only, with no recording.

## Materials

- the chapter and a calculator or paper;
- a blank transfer-function dossier with fields for ODE, transfer function,
  pole, zero, properness, DC gain and units, impulse response, step response,
  direct simulation, assumptions, and failure condition;
- a blank complex plane and a table of Laplace pairs;
- a printed copy of the exact Exercise 7 pole-zero claim;
- a scoring sheet (below).

No app, browser, or AI service is required for the core protocol. If a browser is
available, the two optional experiments can be offered after the core tasks.

## Session plan (about 90–100 minutes)

1. **Introduction (5 min).** Explain the purpose and the no-judgement rule.
2. **Complex numbers (10 min).** Use Exercise 1. Ask for rectangular and polar
   forms, magnitude, phase, quadrant, and $jz$, with a sketch. Record whether the
   reader can explain the rotation and the 180° negative-real case.
3. **Laplace and tables (10 min).** Use Exercises 2 and 3. Ask for the entries,
   the derivative property, and the initial-condition term. Record whether the
   reader distinguishes the zero-initial-condition transfer function from the
   initial-state contribution.
4. **Let the algebra serve the physics (10 min).** Use Exercises 4 and 5. Ask for
   the tank and RC transfer functions, poles, zero status, properness, DC gain,
   and units. Record whether the reader checks the numerator and denominator
   degrees rather than reciting “linear.”
5. **Inverse responses (10 min).** Use Exercise 6. Ask for the impulse and step
   responses, initial impulse amplitude, final step, and initial slope. Record
   whether the reader links the pole to decay speed and the DC gain to the step
   final value.
6. **Diagnosis and limits (10 min).** Use Exercise 7 and the constructed Audit
   the AI item. Ask the reader to correct the five claims and name two assumptions
   that would invalidate a transfer-function model of a real system.
7. **Central applied task (30 min, unaided).** Use Exercise 9. Ask the reader to
   produce the tank and RC dossiers, compare each inverse-Laplace step response
   with a direct simulation, and state one failure condition. Give no substantive
   hints for this task; if the reader asks for help, give only a neutral
   clarification and record it. A substantive hint makes the central-task result
   assisted, not score 3.
8. **Optional experiments (5–10 min, only if a browser is available).** Use
   Experiments 5.1 and 5.2. Record whether the reader can predict the sign of the
   phase and the direction of the pole change before moving the controls.
9. **Debrief (5 min).** Ask which term or idea is still unclear and what the
   reader would change.

## Scoring

Score each participant on each criterion from **0 to 3**:

- **3 — independent:** correct and adequately explained with no substantive hint;
  may use the chapter and a calculator.
- **2 — minor hint:** completed after a minor clarification or with an incomplete
  but substantially correct explanation; recorded as assisted.
- **1 — substantial help:** completed only after a substantial hint or with a
  major gap.
- **0 — cannot begin:** cannot answer or starts in a way that would not meet the
  task.

Only **score 3** counts as a criterion being met for the 80% success criteria.
Score 2 and lower are reported separately as assisted performance. A substantive
hint on the central task makes that participant's central-task result assisted,
not score 3.

| Criterion | What must be evidenced without substantive help |
|---|---|
| C1 — Complex representation | Plots a complex number, computes magnitude and phase, gives rectangular and polar forms, and explains multiplication by $j$ and the 180° negative-real case. |
| C2 — Laplace table and initial conditions | Uses the table and linearity correctly; applies the derivative property with the initial-condition term; distinguishes zero initial conditions. |
| C3 — Transfer function from an ODE | Derives the tank and RC transfer functions from their balances, with the correct signs, numerator, denominator, and units. |
| C4 — Pole, zero, properness, DC gain | Identifies poles and zeros correctly, classifies proper/strictly proper/improper, computes DC gain and units, and does not confuse properness with stability. |
| C5 — First-order responses | Inverts simple first-order expressions for impulse and step, identifies initial impulse and final step values, and links the pole to speed. |
| C6 — Central applied task | Produces both dossiers with derivation, pole/zero, properness, DC gain, responses, direct-simulation comparison, assumptions, and a failure condition; another person can follow the work. |
| C7 — Diagnosis and limits | Corrects the Exercise 7/AI claims; states LTI, zero-initial-condition, ideal-input, and linearity limits, and names a test that would expose a model failure. |

| Participant | C1 | C2 | C3 | C4 | C5 | C6 | C7 | Hints and time | Notes |
|---|---|---|---|---|---|---|---|---|---|
| P1 | | | | | | | | | |
| P2 | | | | | | | | | |
| P3 | | | | | | | | | |
| P4 | | | | | | | | | |
| P5 | | | | | | | | | |

Add rows if the sample is larger than five. Record the number of participants and
the number of score-3 results for each criterion in [`review.md`](review.md).

## Success criteria

The chapter can move to the next learning-gate decision only when the evidence
shows:

- at least 80% of participants score 3 on **C1–C7** in the unaided scoring;
- the central applied task (C6) is completed unaided by at least 80% of
  participants, matching GOAL's pilot criterion;
- at least 80% can distinguish a pole from a zero, properness from stability, and
  a zero-initial-condition transfer function from an initial-state response; and
- no reader is blocked by an unstated prerequisite or by unfamiliar complex or
  Laplace notation.

Report the score-2 (assisted) results alongside the unaided results. Do not
replace assisted results with unaided ones.

The experiment-use observations are an optional pilot study of the figure-lab
pattern, not a G2 requirement for this chapter. Record whether the links were
usable and whether the experiments helped the reader explain the figure.

If the test fails, record the observed difficulty, revise the chapter or exercise,
and test the revised material again. Do not erase the failed observation.
