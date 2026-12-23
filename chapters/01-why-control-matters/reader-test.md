# Reader Test Protocol — Chapter 1 Why Control Matters

| Field | Value |
|---|---|
| Status | Not yet run |
| Chapter version | Pilot draft 0.1 |
| Companion pages | Two optional linked figure experiments; no scored practice app |
| Purpose | Gather evidence for the G2 learning gate |

## Participants

Recruit at least **five target readers** with no prior control-engineering study. They should not have contributed to this chapter or acted as its independent reviewer. Record only relevant preparation in broad terms; do not collect unnecessary personal data.

Tell each participant:

- this is a test of the chapter, not of them;
- they may stop at any point;
- they should think aloud where possible;
- hints are allowed and will be counted;
- the session is not an examination.

Obtain consent before any audio or screen recording. The default is written notes only, with no recording.

## Materials

- the chapter and a calculator or paper;
- the chapter's four classification examples;
- a blank role table for the greenhouse and the conveyor motor;
- a copy of this record sheet.

No app, browser, or AI service is required for the core protocol. If the participant has an AI assistant, run the optional mentor activity separately and record the prompt and response. If a browser is available, the optional experiment tasks below can be offered after the core tasks.

## Session plan (about 45–65 minutes)

1. **Introduction (5 min).** Explain the purpose and the no-judgement rule.
2. **Opening explanation (5 min).** Ask the reader to explain why the thermostat did better than the timetable when the door opened.
3. **Component identification (10 min).** Give the greenhouse description and ask the reader to label the goal, controlled variable, reference, sensor, controller, actuator, plant, and a disturbance. Then give the conveyor-motor description and repeat.
4. **Classification (10 min).** Use the four examples from Exercise 2: thermostat, fixed-time sprinklers, driver steering, timed sign. Ask for the measurement/comparison/action test on each.
5. **Trace and failure (10 min).** Use Exercise 3 or 6: trace a sensor reading, then a stuck sensor, then an undersized heater.
6. **Design (10 min).** Ask the reader to choose feedback or an open-loop schedule for the greenhouse in Exercise 5, specify sensor, actuator, and two disturbances, and name a condition under which the other choice is better.
7. **Optional experiments (5 min, only if a browser is available).** Open Experiment 1.1 from the Figure 1.1 link, pin the image, try one preset, and ask what changed while the image stays at the top. Then open Experiment 1.2, switch to “Timer”, and ask whether the lower loop is still feedback. Record whether pinning and the experiments clarified, distracted, or were unavailable.
8. **Debrief (5 min).** Ask which term or idea is still unclear and what the reader would change.

## What to record

| Participant | Background | Opening explanation | Components | Classification | Failure trace | Design | Hints used | Main error or hesitation | Explanation quality (0–3) | Experiment use | Time |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 | | | | | | | | | | | |
| P2 | | | | | | | | | | | |
| P3 | | | | | | | | | | | |
| P4 | | | | | | | | | | | |
| P5 | | | | | | | | | | | |

Use **0–3** only as a convenience: 0 = cannot begin; 1 = needs substantial help; 2 = completes with a minor hint; 3 = completes independently and can explain. Record the reason for a low score, not only the score.

## Success criteria

The chapter can move to the next learning-gate decision only when the evidence shows:

- at least four of five readers correctly label the greenhouse loop;
- at least four of five classify a fixed sequence as open-loop and a thermostat as feedback, with a reason;
- at least four of five can trace a stuck-sensor failure or an undersized-heater failure;
- at least four of five can choose an architecture for the stated greenhouse requirement and justify it with a named disturbance and a trade-off; and
- no reader is blocked by an unstated prerequisite or a terminology ambiguity.

The experiment-use observations are an optional pilot study of the figure-lab pattern, not a G2 requirement for this chapter. Record whether the link was usable and whether the experiment helped the reader explain the figure.

If the test fails, record the observed difficulty, revise the chapter or exercise, and test the revised material again. Do not erase the failed observation.

## Before the session

- Give the reader the chapter and task sheet, but not this protocol or the review record.
- Confirm that no prior control-engineering study is assumed.
- Have the no-app route available. The core protocol does not need an app or AI. If a browser is available, open the two experiment links beforehand and check that they load offline.

## After the session

Record the date, sample, results, and revisions in [`review.md`](review.md). This file must not be marked “run” on the basis of an AI-only cold read. A later human target-reader result is required for G2.
