# Answers — Chapter 2 The Control Design Cycle

The applied brief and several exercises have more than one defensible answer. Judge them by the evidence they require, the clarity of the requirements, and whether they avoid choosing a controller too early.

## Applied work: the changed greenhouse brief

The owner has fixed the north-wall sensor, kept the existing heater, and required a 30-minute door-opening test with a recovery check. One acceptable response is below. It is deliberately a **Frame** artifact: no controller, architecture, or gain is chosen.

**Need.** Hold crop-zone air 18–22 °C in occupied hours, including a 30-min door opening; the schedule cannot respond. The fixed north-wall sensor may not represent the crop zone.

**Variable and reference.** Crop-zone air; 18–22 °C (20 °C nominal); 07:00–19:00; crop-height test reference.

**Conditions.** Winter 2–10 °C, wind, door ≤30 min, north-wall control sensor, crop load fixed.

**Success.** Seven occupied days; ≥95% occupied minutes (5-min samples); no <17 or >25 °C >10 min. Return to band within 30 min after the door closes; record recovery. Baseline: schedule records or declared missing.

**Cold start and faults.** 12→18 °C by 07:30; stuck-high/low vs reference: alarm + heater off ≤10 min, no auto-restart; cutout before 28 °C. Stop <8/>30 °C or if alarm/cutout fails.

**Constraints.** Existing heater/mains; low-voltage controls may change; north-wall sensor stays; no bypass; extra instrumentation justified; reference not for control.

**Assumptions.** Well mixed; north-wall sensor calibrated/installed; heater output measured; door/outside logged; crop load steady. First two not accepted yet.

**Exclusions.** Humidity, lighting, growth, weather outside conditions, door openings >30 min.

**Model plan.** Heat balance: heater, structure, door, crop zone; heater authority for 30-min opening; compare north-wall/reference; validate; state limits.

**Test plan.** 5-min records: north-wall, reference, heater, door, outside; normal, 30-min door, cold, stuck-high/low; pre-agreed rules; report a sensor gap rather than lower the requirement.

**Risks and open questions.** North-wall representativeness (reference), reference unavailable (report gap), heater recovery (pre-test), baseline (collect), fault (simulate), constraint change (record).

**Decision requested.** Approve Frame; authorize model and test. No controller, architecture, or gain. If the sensor or heater cannot support the requirement, return to the owner.

A strong answer may instead recommend returning to the owner immediately: the fixed north-wall sensor may not measure the crop zone, and the existing heater may have insufficient authority. Either way, the answer must state the conflict transparently and must not hide it behind a chosen controller or gain.

## Exercises

### 1. Classify

- (a) **Requirement.** It identifies the controlled variable, the band, and the occupied condition. It is not yet a complete specification because the measurement and acceptance details are missing.
- (b) **Solution.** A thermostat and its switching band are candidate means; the requirement is the behaviour they must achieve.
- (c) **Constraint.** It limits which solutions are acceptable by fixing the heater and prohibiting a wiring change.
- (d) **Need.** It states a broad outcome without a measurable condition or time window.
- (e) **Solution.** Adding a second sensor is a proposed means of gathering information. It could be part of a design or test plan; it is not itself a requirement.

### 2. Sharpen a requirement

One acceptable rewrite:

> During occupied hours on winter test days, crop-zone air must remain within 18–22 °C for at least 95% of occupied minutes, measured at crop height at five-minute intervals, with no excursion below 17 °C longer than 10 minutes. The 95% threshold and the 10-minute limit are project targets chosen for this example.

The answer should state or label its assumptions. “Comfortable” has not been defined; a testable answer needs a quantity, a location, a time window, and an acceptance rule. A different band or percentage can be correct if the assumptions are explicit.

### 3. Find the conflict

Several tensions are present:

- The requested 19–20 °C band is narrower than the existing thermostat's stated 19/21 switching gap. The on/off behaviour may not hold a 1 °C band; the team must either change the switching rule, widen the band, or show why the gap does not produce the feared excursion.
- A test on one normal day cannot support a claim about a door opening. The test plan needs the stated disturbance condition.
- A north-wall sensor may not represent the crop zone. The measurement location must be justified or the requirement must be changed.
- A guaranteed recovery after a door opening is a claim about the existing heater's authority. It needs a capacity check and a defined recovery criterion, not only a temperature band.

### 4. Choose a model

A suitable first choice for “insulate or improve the door seal?” is a **steady heat-balance model** with a door-loss term:

- **Purpose:** compare the heat supplied by the existing heater with the heat required at the lowest expected outside temperature, with and without the specified door opening.
- **Assumptions:** the zone is approximately well mixed; heater output and losses are approximately constant over the decision period; the door opening is represented by a specified additional loss.
- **Possible data:** heater rating or measured delivered heat, outside temperature, measured temperature change, and an estimate of door loss.
- **Limits:** a steady balance cannot predict fast transients, switching, or the detailed temperature at different heights. A later dynamic model is needed for those questions.

A detailed simulation can answer more, but it also needs more parameters and validation. A measured step test can be valuable, but it must be planned and safe. The key is to state what decision the model supports and what it does not answer.

### 5. Write a test plan

An acceptable test plan includes:

- **Claim:** the thermostat keeps the crop zone in the required band better than the fixed schedule under the stated conditions.
- **Conditions:** a normal occupied day, a 15-minute door opening (or the test's agreed duration), a cold morning start, and a simulated stuck-sensor case, each with a pre-agreed acceptance rule.
- **Baseline:** the fixed schedule under the same heater, crop, and weather conditions; otherwise the comparison mixes the design with different conditions.
- **Measurements:** crop-zone temperature at a justified location, five-minute samples, heater state, door state, outside temperature, and sensor/measurement method.
- **Acceptance:** the 95% band rule and any excursion, recovery, and fault rules agreed before the test.
- **A refuting result:** more than 5% of occupied minutes outside the band, an excursion below 17 °C lasting longer than 10 minutes, failure to recover within the agreed time, or a stuck sensor that is not detected or safely handled.

The test plan should not specify a controller gain. The gain is a parameter inside the design, not a condition of the test.

### 6. Critique the plan

The proposed plan misses or confuses several things:

- It has no measurable success criterion or stated conditions. “The greenhouse feels warm” is not a test.
- It has no baseline or comparison. A 30-minute run cannot separate the design from weather, a warm start, or the heater.
- It has no model or validation. Saying that a model is unnecessary because feedback corrects disturbances treats a proposition as a guarantee.
- “Set the gain to 2” is a parameter choice without a stated architecture, measurement, actuator, or evidence. It is premature.
- It does not identify constraints, a test duration that matches the requirement, a sample interval, a sensor location, or a failure case.
- It claims that feedback corrects disturbances without checking whether the disturbance is measured, whether the heater has authority, or whether the loop will behave as intended.

Three concrete fixes: write a testable requirement and a one-page brief; specify a baseline and the conditions to be tested; and require a model, acceptance rules, and a design review before selecting a gain.

### 7. Read the evidence

No. The table does not support the claimed requirement:

- On the normal day, the thermostat reached 94%, below the stated 95% acceptance rule. On the single reported condition, it did not meet the requirement.
- The requirement applies over seven consecutive occupied days; the table reports one normal day. The normal-day evidence is incomplete.
- The door-open condition was not tested, so the disturbance claim is unsupported.
- The table does not show the measurement location, how the five-minute samples were aggregated, the duration, baseline data, whether values were below or above the band, or whether the readings were independent repeats.

The next step is not to lower the threshold after seeing the data. The team should check the measurement and the analysis, inspect the model and design, and then decide whether to redraw the design, repair the measurement, or ask the owner to change the requirement explicitly. It should complete the required week of normal-day records and run the missing door-open test under the agreed protocol.

### 8. Applied brief

See the sample brief at the start of this answer file. The brief should have:

- a need and a measurable success criterion;
- the controlled variable, reference, conditions, and disturbances;
- constraints and assumptions;
- exclusions;
- a model plan and a test plan;
- risks and open questions;
- a decision requested; and
- **no chosen controller, architecture, or gain**.

### 9. Compare before committing

The two candidates serve different claims:

- **A — fixed schedule with a door interlock.** The interlock addresses the door disturbance by using door position as a signal. It must respect the existing-heater and no-mains-change constraints. It needs door state and heater state as measurements. A credible result would show that the interlock reduces the loss while the door is open, but it does not measure the crop-zone temperature and therefore cannot establish the band on its own.
- **B — feedback from a crop-height sensor.** This candidate addresses the crop-zone requirement directly. It must keep the sensor accessible and may not bypass the independent cutout. It needs a crop-zone temperature measurement and a baseline. A credible result would cover a normal day, the door opening, a cold start, and a stuck-sensor case; its main risk is whether the sensor represents the crop zone.

A useful next decision is a design-review request: compare these approaches against the same requirements and constraints, and authorize the model and test plan that would distinguish them. It is not a request to select a gain.

### 10. Calculate and interpret

- 67 / 72 = 0.9306, about 93.1%, so the sample is below 95% if the samples are equally representative of the occupied minutes.
- 95% of 72 is 68.4, so at least 69 of the 72 samples (95.8%) would need to be in band.
- Before comparing with the 95% rule, the team must know the sampling interval, whether the samples cover the whole occupied period and the required seven days, how missing samples are treated, and how the samples are aggregated into occupied minutes. A percentage of one small sample is not the weekly requirement.

## Activity check: the constructed AI plan

The quoted plan in the chapter says, in effect, “use a gain of 4, test for an hour, feedback will correct the disturbance, no model is needed, keep the north-wall sensor, and increase the gain if the result is uneven.” It fails several checks:

- **Missing requirement:** no measurable band, occupied period, acceptance rule, or measurement location.
- **Missing conditions:** no door-opening, cold-start, or fault case. One hour under one set of conditions cannot support a broad claim.
- **Hidden assumptions:** that the greenhouse is fast, that the north-wall sensor represents the crop zone, that the heater has enough authority, and that “feedback” can correct every disturbance.
- **Solution-first reasoning:** “gain of 4” is a parameter choice before the architecture, sensor, actuator, and model are specified.
- **Unsupported guarantee:** feedback cannot correct a disturbance that is not measured, a heater that is too small, or a sensor giving a false reading. The plan also ignores safety and constraints.
- **Untested escalation:** “increase the gain” is not a maintenance rule; it may amplify a noisy measurement, make the response oscillate, or act on a bad reading.

A stronger response would ask for the missing Frame, a model, a test protocol, and evidence before evaluating any gain. The no-AI route is to use the five review questions and the classification table in the chapter. The point is not that an AI can never give a useful suggestion; it is that a fluent suggestion is not evidence.

If AI assistance was used, a disclosure can be short:

> **AI use note.** I asked an AI assistant to identify missing constraints and test evidence in my draft brief. It asked questions about sensor placement and the door test. I accepted the sensor question, rejected its proposed thermostat choice, collected the crop-height comparison, and revised the test plan. I checked the final brief against the chapter's review questions and the greenhouse records.

The exact wording is less important than the record: what was asked, what was used, what was changed, and how it was checked.
