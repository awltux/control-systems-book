# PDSA Review Record — Chapter 12

| Field | Value |
|---|---|
| Chapter | 12 First-Order Dynamics |
| Draft | 0.1 pilot, revised after independent review |
| Status | Draft; not release-ready |
| Companion app | App 12.1 v0.1.0 — First-Order Time Constant |
| Review gate | G0 self-checked; G1 technical review round 1 completed (findings addressed; confirmation pending); G2–G4 incomplete |

## Plan

**Teaching hypothesis.** A reader who has completed Chapters 5 and 8 can use two well-explained numbers, $K$ and $\tau$, to predict and interpret a first-order step response, estimate the model from a step test, and make a defensible decision about a required response time.

**Evidence that would support it.**

- target readers predict the value at $\tau$ and $3\tau$ before checking;
- target readers extract approximate $K$ and $\tau$ from the noisy data and check the 95% point;
- target readers can explain why $3\tau$ is not the final change and why the initial slope changes;
- at least four of five pilot readers can complete the central design task and explain the result;
- readers can use App 12.1 v0.1.0 and its prompt/mentor cards without reporting invented controls or unsupported answers.

**Risks.**

- The tank derivation may be heavier than needed before the landmarks.
- The ramp section may be too much for a first encounter.
- The `τ_f ≤ τ/5` screening check must not be mistaken for an accuracy guarantee when a 63.2% point is used to identify the plant.
- The App 12.1 practice values are on a different time scale from the tank example, which could confuse unless the difference is made explicit.

## Do

Built:

- [`brief.md`](brief.md);
- [`chapter.md`](chapter.md) with opening problem, steady-state balance, step and ramp responses, worked tank example, explicit design-cycle check, two-lag sensor analysis, data reading, misconceptions, mentor activity, and ten exercises;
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
  - Q7: at doubled $\tau$ the final output stays 3.0, the 95% time doubles, and the output at 4 s falls to 1.180; V2's expected output is about 2.851 at $3\tau$.
  - Q8: two first-order lags with $r=1/3$ give a 63.2% time about 1.38 times the plant time constant; $r=1/9$ gives about 1.12; $r=1/5$ gives about 1.22.
  - Q9: for Euler updates with $\Delta t=30$ s, $y(180)=0.532082$ m, $y(540)=0.769951$ m, $y(600)=0.779133$ m; the simulated 63.2% time is about 165 s, against 180 s analytically. With $\Delta t=15$ s it is about 173 s.
  - Q10: poles at $-20\ \text{s}^{-1}$ and $-5\ \text{s}^{-1}$; $K=R$ is unchanged when $A$ doubles, while $\tau=AR$ doubles.
- The two-lag table and the simulation values were checked with an independent numerical calculation.
- The SVG parses as XML and was rendered in headless Edge for a visual check.
- The App 12.1 test suite passes 11/11; the learner-workspace suite (including read-only mentor-mode checks) passes 14/14. The practice workflow was exercised in headless Edge: answer checking, hint display, and session JSON.
- All repository Markdown links resolve.

## Study

**Self-review completed.** The chapter now distinguishes the change $y$ from the absolute level, states the pre-step steady state, and bridges the app's zero-initial **Final value K·u** readout to the tank's final level. The filter discussion is a screening check plus a two-lag accuracy table, not an accuracy guarantee.

**Independent technical review — round 1.** A fresh AI reviewer (not a human target reader) reviewed draft 0.1 against the brief, outline, goal, app specification, and mentor pack. It found **no critical errors**.

Major findings were:

1. the five-times-faster sensor rule was too weak for direct 63.2%-point identification;
2. some statements used “final value” for the final change $Ku$;
3. the outline's simulation and pole-relevant practice were missing;
4. the pre-step steady state was implicit; and
5. the answer to exercise 7 had the arithmetic slip $1.182$ instead of $1.180$.

Minor findings were: ramp-lag wording relative to the gain-scaled command; the missing `ln` on-ramp; the incomplete exercise 7 readout answer and lack of an app version/fallback; the initial-slope qualification; maximum-$\tau$ rounding; and the identity of the synthetic data run.

All major and minor findings were addressed in this revision. The review was based on draft 0.1 and did not supply target-reader evidence; it is not a human sign-off.

**Target-reader study.** Not yet conducted. The planned pilot uses five readers, a central design task, a simulation/interpretation task, and a short explanation task; the protocol and reader results must be recorded before the chapter can pass G2.

**Mentor/app test.** App 12.1's deterministic and browser checks are complete. A real learner-mentor session with the read-only DSH launcher has not yet been run; the launcher and overlay configuration have been composed and documented.

## Act

**Decision:** keep as a pilot draft; do not present the chapter as complete.

**Open actions before the next cycle:**

1. record target-reader results, including any confusion between final change and final level;
2. exercise a live read-only mentor session, including a prompt card and an incorrect or unhelpful mentor answer;
3. test the filter-accuracy guidance on readers and decide whether the `τ_f ≤ τ/20` recommendation is usable;
4. inspect the figure labels at final page size;
5. confirm the corrected draft in a fresh technical review before G1 sign-off; and
6. decide whether the ramp and filter sections remain in Chapter 12 after reader evidence.
