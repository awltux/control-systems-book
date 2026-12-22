# PDSA Review Record — Chapter 1

| Field | Value |
|---|---|
| Chapter | 1 Why Control Matters |
| Draft | 0.1 pilot |
| Status | Draft; not release-ready |
| Companion app | None; app-specific G3 checks are not applicable to this pilot |
| Review gate | G0 draft; G1, G2, and G4 not yet passed |

## Plan

**Teaching hypothesis.** A reader with no control background can distinguish a fixed sequence from a feedback loop, name the roles in a simple loop, and explain why a measured disturbance can make feedback more useful than a preplanned schedule.

**Evidence that would support it.**

- target readers correctly label the greenhouse and conveyor-motor loops;
- target readers reject a timed sequence as feedback and give the missing measurement/comparison/action;
- target readers trace a sensor fault and an undersized-heater failure;
- at least four of five pilot readers can choose an architecture for the greenhouse and justify it with a named disturbance; and
- the static Audit the AI activity is solvable without a live AI service.

**Risks.**

- The “cheap thermostat” framing could be mistaken for a universal claim that feedback always wins.
- The plant/actuator boundary for a motor is a modelling decision and needs explicit treatment.
- A reader may treat any sensor or any automatic device as feedback.
- The chapter has no calculations; the cognitive demand must stay in reasoning and evidence.
- A real heating experiment would be unsafe at mains voltage, so the chapter uses a constructed example and points to simulation or supervised work.

## Do

Built:

- [`brief.md`](brief.md);
- [`chapter.md`](chapter.md) with the two-greenhouse opening, component vocabulary, open/closed-loop distinction, regulator/servo comparison, worked greenhouse example, conveyor-motor application, failure analysis, design-cycle miniature, mentor activity, audit, and eight exercises;
- [`answers.md`](answers.md), including the conveyor-motor role assignment and an activity check;
- [`figures/schedule-vs-thermostat.svg`](figures/schedule-vs-thermostat.svg), a constructed illustrative comparison;
- [`figures/open-vs-feedback.svg`](figures/open-vs-feedback.svg), an original block diagram comparing open-loop and feedback operation.

Checks performed:

- The chapter uses no equations and no algebra beyond comparisons with stated thresholds.
- The two figures were rendered in headless Edge and visually inspected; both SVGs carry title/description metadata and the Markdown images have alt text.
- The component roles and the sensor/actuator failure examples were read against the chapter definitions.
- Figure 1.1 is explicitly labelled constructed. For reproducibility, it was produced with a simple lumped heat model: heat capacity 0.25 kWh/°C, loss coefficient 0.04 kW/°C, heater 2.0 kW, outside temperature 5 °C, an extra 1.0 kW loss during 14:00–15:00, a timetable with 18 min of heating in every 60 min, and a thermostat switching on below 19 °C and off above 21 °C. These parameters are not presented as a real greenhouse.
- No companion app exists for this chapter, so no app test suite or session export applies.

## Study

**Self-review completed.** The vocabulary is introduced before it is used. The chapter repeatedly separates measurement, comparison, and action, and distinguishes the controller from feedback itself. The open-loop and feedback figures use the same greenhouse components so the information path, not the hardware list, is the visible difference. The opening and Figure 1.1 are consistent: the timetable ignores its thermometer; the thermostat uses it.

**Independent technical review.** Not yet requested.

**Target-reader study.** Not yet conducted. The planned five-reader protocol is in [`reader-test.md`](reader-test.md). AI cold reads are not target-reader evidence.

## Act

**Decision:** keep as a pilot draft; do not present the chapter as complete.

**Open actions before the next cycle:**

1. request an independent technical review of the definitions, examples, and failures;
2. run target-reader sessions and record component-label errors, classification errors, and design reasoning;
3. check the figures at final page size for label legibility;
4. decide whether the Part I Audit belongs here or in Chapter 2 when the two chapters are reviewed together; and
5. verify Chapter 2 assumes the vocabulary established here without redefining it incompatibly.
