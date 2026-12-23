# Reader Test Protocol — Chapter 12 First-Order Dynamics

| Field | Value |
|---|---|
| Status | Not yet run |
| Chapter version | Pilot draft after independent technical review |
| Companion app | App 12.1 v0.1.0 |
| Figure experiment | `fig-12.1` v0.1.0 (optional) |
| Purpose | Gather evidence for the G2 learning gate |

## Participants

Recruit at least **five target readers** who have completed Chapters 5 and 8. They should not have contributed to this chapter or worked as the independent reviewer. Record relevant preparation only in broad terms; do not collect unnecessary personal data.

Tell each participant:

- this is a test of the chapter, not of them;
- they may stop at any point;
- they should think aloud where possible;
- hints are allowed and will be counted;
- the session is not an examination.

Obtain consent before any audio or screen recording. The default is written notes only, with no recording.

## Materials

- the chapter and a calculator or paper;
- the synthetic data table and the exercises being tested;
- App 12.1 v0.1.0, if available;
- the Figure 12.1 experiment, if a browser is available (optional);
- a copy of this record sheet.

The test must also be runnable **without** the app. For the app tasks, use the paper alternative given in the chapter.

## Session plan (about 60–75 minutes)

1. **Introduction (5 min).** Explain the purpose and the no-judgement rule.
2. **Explain the shape (10 min).** After the opening, ask the reader to explain why the tank fills quickly at first and then slowly. Do not accept “because the pump slows down”; ask what the balance is doing.
3. **Core prediction (10 min).** Give `K = 2.0`, `u = 1.5`, `τ = 4.0 s`. Ask for the final change, the value at `τ`, and the value at `3τ`. Ask the reader to say what happens to the final change when `τ` doubles.
4. **Diagnosis and design (15 min).** Use exercise 4 (the 4 °C room / 0.2 °C / 15 min design) and exercise 8 (the 60 s filter). Ask for a decision and its reasoning. This is the central task.
5. **Test and interpretation (10 min).** Use exercise 9 (the Euler simulation) or exercise 10 (pole and physical cause). If no spreadsheet is available, provide the simulation table and ask the reader to interpret it.
6. **App, experiment, and mentor (10 min, optional).** Use prompt card 1 from the companion workspace, then the chapter’s mentor prompt. Check that the mentor asks for an attempt, does not invent a control or value, and states when the pack does not cover something. If a browser is available, also open the Figure 12.1 experiment, switch to Absolute, and ask which changes affect height and which affect timing. Record the actual prompt and response used.
7. **Debrief (5 min).** Ask which idea is still unclear and what the reader would change. Thank them.

## What to record

| Participant | Preparation | Task 2 | Task 3 | Task 4 | Task 5 | Hints used | Main error or hesitation | Explanation quality (0–3) | Time |
|---|---|---|---|---|---|---|---|---|---|
| P1 | | | | | | | | | |
| P2 | | | | | | | | | |
| P3 | | | | | | | | | |
| P4 | | | | | | | | | |
| P5 | | | | | | | | | |

Use **0–3** only as a convenience: 0 = cannot begin; 1 = needs substantial help; 2 = completes with a minor hint; 3 = completes independently and can explain. Record the reason for a low score, not only the score.

## Success criteria

The chapter can move to the next learning-gate decision only when the evidence shows:

- at least four of five readers complete the central design task and can explain the result;
- at least four of five readers correctly state that the value at `3τ` is about 95% and not the final change;
- no reader is blocked by an unstated prerequisite or a clear notation failure;
- at least four of five readers correctly distinguish the final change from the tank’s final level;
- the app tasks can be completed without reporting invented features;
- the optional figure experiment can be used without reporting invented features, and the reader can distinguish normalised height from absolute height; and
- the no-AI and no-app routes are usable.

If the test fails, record the observed difficulty, revise the chapter or exercise, and test the revised material again. Do not erase the failed observation.

## Before the session

- Confirm that the companion app version is 0.1.0.
- Confirm that the optional Figure 12.1 experiment loads from the workspace.
- Confirm that the reader has not previously seen the chapter.
- Give the reader the chapter and task sheet, but not this protocol or the open review record.
- Print or prepare the no-app alternatives.

## After the session

Record the date, sample, results, and revisions in [`review.md`](review.md). This file must not be marked “run” on the basis of an AI-only cold read. A later human target-reader result is required for G2.
