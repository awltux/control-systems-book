# PDSA Review Record — Chapter 12

| Field | Value |
|---|---|
| Chapter | 12 First-Order Dynamics |
| Draft | 0.1 pilot, revised after independent review |
| Status | Draft; G1 technical review confirmed; reader testing pending |
| Companion app | App 12.1 v0.1.0 — First-Order Time Constant |
| Figure experiment | `fig-12.1` v0.1.0 — The first-order step response |
| Review gate | G0 self-checked; G1 independent technical review confirmed (round 2); G2–G4 incomplete |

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
- [`figures/first-order-step-response.svg`](figures/first-order-step-response.svg), an original normalised response figure;
- an optional Figure 12.1 experiment in the shared learner workspace, using the App 12.1 analytic model.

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

**Confirmatory technical review — round 2.** A second fresh AI reviewer independently recomputed the two-lag table, the worked-example and exercise values, the Euler simulation, and the App 12.1 values. It found **no critical, major, or minor technical findings** and no new mathematical or conceptual error. It confirmed that the sensor/filter guidance is correctly framed as a screening rule, that the final-change/level bridge and the new exercises are sound, and that the revised chapter satisfies the technical focus of the outline. It did not rerun the browser, mentor, or target-reader studies and did not approve publication.

**Target-reader study.** Not yet conducted. The protocol is in [`reader-test.md`](reader-test.md): five readers, a central design task, a simulation/interpretation task, and a short explanation task. Results must be recorded there and summarized here before the chapter can pass G2.

**Mentor/app test.** App 12.1's deterministic and browser checks are complete. On 22 December 2026 the dedicated clean `mentor` DSH web profile was exercised: it started from `control-systems-lab`, bound to `127.0.0.1:3088` (not the LAN), and served its tokenised UI with HTTP 200. An earlier trial using the authoring `web` profile was rejected because it inherited author-specific plugins and the LAN host. In a live headless DSH session using the same read-only overlay, the mentor read `AGENTS.md`, the mentor pack, and the prompt cards, then asked one question for the learner's next step without giving the answer. A write-tool attempt and a PowerShell write attempt were both denied with `[sandbox: file access denied under read-only mode]`; the agent did not escalate. The headless profile needed a test-only credential mount; the clean reader Web profile mounts the credential store itself. A browser-driven learner conversation and the unhelpful/wrong-assistant test remain outstanding.

## Act

**Decision:** keep as a pilot draft; do not present the chapter as complete.

**Open actions before the next cycle:**

1. record target-reader results, including any confusion between final change and final level;
2. run a browser-driven read-only mentor conversation and record how the activity behaves with an unhelpful or wrong assistant;
3. test the filter-accuracy guidance on readers and decide whether the `τ_f ≤ τ/20` recommendation is usable;
4. inspect the figure labels at final page size; and
5. decide whether the ramp and filter sections remain in Chapter 12 after reader evidence.

## Figure experiment addendum — 23 December 2026

A Figure 12.1 experiment (`fig-12.1` v0.1.0) was added after the independent technical review. It links from the figure and Experiment 12.1 instruction, uses the same analytic model as App 12.1 v0.1.0, and adds a normalised view, an absolute view, the initial tangent, final-change line, landmarks, a time marker, and presets.

Checks performed:

- the model wrapper tests passed 17/17, including parity with the App 12.1 final value, the 63.2% and 95% landmarks, the exact 95% time, K/u height scaling, τ timing scaling, presets, invalid input, and the normalised/absolute views;
- the learner-workspace suite passed 81/81 after adding the lab;
- the page was rendered in headless Chrome in the normalised and absolute views and at 320, 360, and 390 CSS px; there was no horizontal overflow, the pinned state was sticky, and the page reported no network, storage, or AI dependencies;
- the generated book HTML contains the new experiment link and both image and text links open in a new tab.

This is not a new independent technical review of the chapter. The experiment reuses the App 12.1 model and does not change the chapter's mathematics or design claims. Reader testing and the separate checks in the open actions above remain outstanding.
