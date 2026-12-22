# PDSA Review Record — Chapter 12

| Field | Value |
|---|---|
| Chapter | 12 First-Order Dynamics |
| Draft | 0.1 pilot |
| Status | Draft; not release-ready |
| Companion app | App 12.1 — First-Order Time Constant |
| Review gate | G0 self-checked; G1–G4 incomplete |

## Plan

**Teaching hypothesis.** A reader who has completed Chapters 5 and 8 can use two well-explained numbers, $K$ and $\tau$, to predict and interpret a first-order step response, estimate the model from a step test, and make a defensible decision about a required response time.

**Evidence that would support it.**

- target readers predict the value at $\tau$ and $3\tau$ before checking;
- target readers extract approximate $K$ and $\tau$ from the noisy data and check the 95% point;
- target readers can explain why $3\tau$ is not the final value and why the initial slope changes;
- at least four of five pilot readers can complete the central design task and explain the result;
- readers can use App 12.1 and its Prompt/mentor cards without reporting invented controls or unsupported answers.

**Risks.**

- The tank derivation may be heavier than needed before the landmarks.
- The ramp section may be too much for a first encounter.
- The filter rule of thumb could be over-generalised.
- The App 12.1 practice values are on a different time scale from the tank example, which could confuse unless the difference is made explicit.

## Do

Built:

- [`brief.md`](brief.md);
- [`chapter.md`](chapter.md) with opening problem, derivation, step and ramp responses, worked tank example, design check, data reading, misconceptions, mentor activity, and eight exercises;
- [`answers.md`](answers.md);
- [`figures/first-order-step-response.svg`](figures/first-order-step-response.svg), an original normalised response figure.

Technical checks performed:

- The worked-example values were recalculated with an independent script:
  - final change 0.800 m; final level 1.800 m;
  - $y(180)=0.505696$ m; $y(540)=0.760170$ m; $y(600)=0.771461$ m;
  - initial slope 0.004444 m/s; 95% time 539.23 s; maximum $\tau$ for a ten-minute 95% deadline 200.28 s.
- Exercise values were recalculated:
  - Q2: final temperature 21.0 °C; at $\tau$ 19.896 °C; 95% time 359.49 s; initial slope 0.025 °C/s.
  - Q4: $\tau_{\max}=300.43$ s; the proposed 250 s passes.
  - Q5: $5.06/8=0.6325$; $\tau\approx5.99$ s.
  - Q6: slope 0.03 m/s; lag 20 s; equivalent lag 0.6 m.
  - Q7: at doubled $\tau$ the final value stays 3.0, the 95% time doubles, and the output at 4 s falls to 1.182; V2's expected output is about 2.851 at $3\tau$.
- The SVG parses as XML and was rendered in headless Edge for a visual check.
- The App 12.1 test suite passes 11/11. The practice workflow was exercised in headless Edge: answer checking, hint display, and session JSON.
- All repository Markdown links resolve.

## Study

**Self-review completed.** No critical arithmetic or unit errors found in the self-check. The "level approaches $Ru$" phrasing was corrected to make clear that $y$ is the change from the initial level. The app was marked optional in the chapter and in the exploration exercise. The sensor/filter discussion is labelled as a practical starting rule rather than a theorem.

**Independent review.** Not yet recorded. The chapter is explicitly marked as a pilot draft pending independent technical review.

**Target-reader study.** Not yet conducted. The planned pilot uses five readers, a central design task, and a short explanation task; the exact protocol and reader results must be recorded before the chapter can pass G2.

**Mentor/app test.** App 12.1's deterministic and browser checks are complete. A real learner-mentor session with read-only DSH has not yet been run; the launcher and overlay configuration have been composed and documented.

## Act

**Decision:** keep as a pilot draft; do not present the chapter as complete.

**Open actions before the next cycle:**

1. obtain and address an independent technical review;
2. test the chapter and App 12.1 with target readers and record the results;
3. exercise a live read-only mentor session, including a prompt card and an incorrect or unhelpful mentor answer;
4. inspect the figure labels at final page size;
5. decide whether the ramp and filter sections remain in Chapter 12 after reader evidence.
