# Chapter Brief — 12 First-Order Dynamics

| Field | Value |
|---|---|
| Status | Pilot draft; independent technical review confirmed; reader testing not yet conducted |
| Chapter type | Core |
| Prerequisites | Chapters 5 and 8 |
| Companion app | App 12.1 v0.1.0 — First-Order Time Constant |
| Source map | N 4.3; O 5.2; D 5.2–5.3; B 3.5; S 7.1 |

## Reader and prerequisites

The reader can already:

- write and read a transfer function;
- use a Laplace transform to move between time and frequency descriptions;
- interpret a linear first-order differential equation and a step input;
- distinguish a model from the system it represents.

The chapter does not assume a calculus course beyond the working ideas introduced in Chapters 4–5. The exponential and natural logarithm are used as known shapes, with a short on-ramp.

## Purpose and outcomes

The reader meets a tank whose level rises quickly at first and then more slowly. It is modelled by one balance equation. The aim is to make the time constant a usable idea rather than a formula to memorise.

By the end, the reader can:

1. explain the shape of a first-order step response using the balance between drive and remaining gap;
2. identify the steady-state gain `K`, the time constant `τ`, and the final change `K u`;
3. predict an output at multiples of `τ`, including the 63.2% and 95% landmarks;
4. estimate `K` and `τ` from step-response data, including mildly noisy data, and test the result with a simple simulation; and
5. explain the pole’s effect on speed, the response to a ramp, the physical storage/resistance cause of a slow response, and why a slow sensor changes what is observed.

The central task is a design check: a tank has a required settling tolerance and a deadline. The reader must determine whether the current time constant meets the requirement and judge how much sensor/filter lag is acceptable for identifying it.

## Teaching plan

- **Driving problem:** a tank fills quickly at first and then creeps toward its final level. Why does the rate fall even though the pump stays on?
- **Concept sequence:** a one-storage balance; `K` and `τ`; transfer function and pole; step response; initial tangent; 63.2% and 95% landmarks; worked tank example and design check; ramp lag; reading data and noise; two-lag sensor/filter bias; common errors.
- **Mathematical on-ramp:** `e^{-t/τ}` as the remaining part of the change; `ln` as the inverse exponential; reading a negative real pole; no new calculus technique is required.
- **Worked example:** the opening tank with `K = 0.4 m` per flow unit, `u = 2.0` flow units, `τ = 180 s`, and initial level 1.00 m. Final level, 63.2% point, 95% point, initial slope, and the 10-minute design check are computed.
- **Visual explanation:** an original normalised response figure showing the asymptote, the 63.2% point, the 95% point, and the initial tangent.
- **Figure experiment:** Figure 12.1 links to an optional offline model that adds a normalised/absolute view, the initial tangent, landmarks, and a time marker. It uses the App 12.1 analytic model and is not scored.
- **Practical work:** estimating `K` and `τ` from a synthetic noisy tank data set; an explicit numerical simulation of the tank balance; App 12.1 exploration and prediction tasks.
- **Companion app:** App 12.1 v0.1.0 uses the same `K`, `u`, and `τ`. Its Explore mode shows the final output and the markers; Practice mode freezes four variants.
- **Mentor activity:** ask for everyday systems that might be first-order and identify features that would expose a second time constant or delay. A constructed “Audit the AI” item tests the claim that a first-order response is finished at `3τ`.

## Practice and evidence

- **Exercise ladder:** concept explanation; calculation; diagnosis of a 100%-at-3τ claim; design of a maximum `τ`; estimation from a single response value; ramp prediction; App 12.1 exploration; sensor-filter judgment; a numerical simulation; and pole/physical-cause interpretation.
- **Answers:** concise worked solutions in [`answers.md`](answers.md). Design and diagnostic items include the reasoning, not only a number.
- **Success evidence:** a target reader can predict the response at `τ` and `3τ`, estimate `τ` from data and a simple simulation, and defend a design decision about a quoted requirement. The target is for at least five pilot readers to attempt the central design task and explain their result; this test has not yet been run.
- **Likely misconceptions:** `τ` is the time to settle; `3τ` means exactly finished; `K` controls speed; the final change is `K` rather than `K u`; and a sensor can be treated as ideal regardless of its lag.
- **Accessibility:** every symbol is defined at first use; the plot has an alt text and a caption; the table gives the values needed without relying on colour.

## Sources and risks

- **Primary sources:** Nise, *Control Systems Engineering*, chapter 4 section 3; Ogata, *Modern Control Engineering*, chapter 5 section 2; Dorf and Bishop, *Modern Control Systems*, chapter 5 sections 2–3; Burns, *Advanced Control Engineering*, chapter 3 section 5; Sundaram, ECE 380 notes, chapter 7 section 1.
- **Supplementary sources:** none needed for this draft.
- **Originality:** the figure, tank example, synthetic data, exercises, and explanations are original. No source figure or exercise is copied.
- **Technical risk:** the common `τ_f ≤ τ/5` screening check is not an accuracy guarantee. The chapter gives two-lag 63.2% values, recommends about `τ_f ≤ τ/20` for roughly 5% bias when the 63.2% point is used directly, and requires a two-lag fit otherwise. This guidance still needs reader testing.
- **Pedagogical risk:** a tank derivation with area and resistance may feel heavy before the main landmarks; the derivation can be compressed if the pilot readers struggle while keeping the balance idea.
- **Scope risk:** ramp response and pole location may overload Chapter 12. They are retained because the outline promises them, but they are kept concise and do not replace the step-response core.
- **Rights:** no permissions are needed for the original material.
