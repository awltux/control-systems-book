# 2. The Control Design Cycle

Pilot draft — not yet independently reviewed or reader-tested.

**Core · Prerequisites:** Chapter 1.

## The gain-first meeting

The greenhouse from Chapter 1 is too cold when the door is left open. At the meeting, someone opens a controller datasheet and says, “We need a faster response. Set the gain to 2 and add a correction for the door.”

The owner asks a fair question: “How will we know whether 2 is better than 1?”

No one can answer. The team has not agreed on the temperature band, the occupied hours, the test condition, or which door opening matters. They have not checked whether the heater can replace the heat lost through the door. No one has checked whether the existing sensor represents the crop zone. The last “test” was a walk through the greenhouse on a mild afternoon.

The proposed gain may eventually be useful. It cannot be judged yet. A gain is a scaling number inside a controller: a larger gain makes the controller react more strongly to the same gap between the desired and measured value. Its effect depends on what is measured, how the actuator responds, where the disturbance enters, and what the system is expected to achieve. Until those things are described, the number has no evidence on which to stand.

The first question is not “Which gain?” It is “What would make any setting successful, and what evidence would show that it is?”

This chapter develops the work that comes before the gain. You will not choose a controller. You will write a one-page design brief that makes the problem, the evidence, and the remaining decisions explicit.

By the end, you will be able to separate needs, requirements, specifications, constraints, and solutions; turn a wish into a testable requirement and test plan; use the cycle and explain when evidence sends work back to an earlier stage; choose a model for a stated decision and name its assumptions, validation, and limits; and plan an evidence-based design review and write a one-page brief without choosing a controller or a gain.

## The cycle at a glance

The book uses one cycle throughout:

**Frame → Model → Design → Test → Learn**

The cycle is a way to make the order of engineering decisions visible. Each stage produces something that the next stage can inspect.

[![A five-stage control design cycle. Frame is followed by Model, then Design, then Test, and then Learn. Return arrows show that a failed test can send the work back to Model or Design, and that a review can return it to Frame. Each stage lists the main evidence it produces.](figures/design-cycle.svg)](../../../control-systems-lab/figure-labs/02.1-design-cycle/index.html)

*Figure 2.1. The five-stage control design cycle. Each stage produces evidence that the next stage can inspect; the return arrows show how a failed test or a review can send the work back to an earlier stage.*

**Experiment 2.1:** [Open the design-cycle evidence model](../../../control-systems-lab/figure-labs/02.1-design-cycle/index.html), inspect a stage, and remove one piece of evidence. Does the stage still look ready to hand off?

- **Frame** states what problem is being solved. Its outputs include a goal, a measurable success criterion, constraints, and assumptions.
- **Model** is the representation used to reason about the plant and the proposed action. Its outputs include a purpose, assumptions, parameter sources, validation evidence, and limits.
- **Design** selects and compares candidate arrangements, components, and settings. Its outputs include candidates, trade-offs, and a decision rationale.
- **Test** compares predictions and requirements with evidence gathered under stated conditions. Its outputs include the protocol, records, and an acceptance decision.
- **Learn** turns the evidence into a decision about what to change and what to test next. Its outputs include the comparison, the decision, and the next action.

The order matters, but the cycle is not a one-way sequence. A test can show that the model left out a disturbance and send the work back to Model. A failed test can show that a design choice was wrong and return it to Design. A review that finds the requirement itself unrealistic can return the work to Frame. These returns are part of the method, not an admission that it went wrong.

A stage is not complete because a meeting was held or a slide exists. It is complete when its evidence can be inspected by another person. The test of Frame, for example, is not whether the brief sounds ambitious. It is whether someone else could run the planned test and know whether the requirement passed.

## A requirement is not a solution

The team’s sentence “set the gain to 2” names a solution. It does not say what success means. The sentence “keep the crop zone warm” names a need. It is still too vague to test. A useful requirement sits between them:

> Keep crop-zone air between 18 °C and 22 °C during occupied hours.

This is a requirement. It states what must be true and under what conditions. It still leaves the measurement location and acceptance details open. A testable specification adds them:

> Keep crop-zone air within 18–22 °C for at least 95% of occupied minutes, measured at crop height with five-minute samples, and tested in normal, door-open, cold-start, and stuck-sensor cases.

This is a testable specification. It includes the band, the sampling method, the measurement location, the acceptance rule, and the conditions the test must cover. It leaves the controller, sensor type, and gain open.

[![A four-level specification ladder. The top rung is a need, the next is a measurable requirement, the next is a test specification, and the bottom is a candidate solution. A side note says that constraints and assumptions apply at every rung. The example marks the candidate solution as not chosen yet.](figures/requirement-ladder.svg)](../../../control-systems-lab/figure-labs/02.2-specification-ladder/index.html)

*Figure 2.2. A need becomes a measurable requirement, then a test specification, and only then a candidate solution. Constraints and assumptions apply at every rung. The example leaves the solution unchosen.*

**Experiment 2.2:** [Open the specification-ladder model](../../../control-systems-lab/figure-labs/02.2-specification-ladder/index.html). Choose a vague requirement, then choose a solution before the requirement becomes measurable. What does the model flag?

The chapter uses these terms precisely:

- A **need** is the outcome the owner wants. “Keep the crops warm” is a need. It is the same outcome Chapter 1 called the control goal; here the need is still in the owner’s words.
- A **requirement** makes the need operational: it names the controlled variable, the desired behaviour, and the operating conditions.
- A **specification** is a requirement made testable: it includes the band, the sampling method, the measurement location, the acceptance rule, and the time window. In this book, “specification” means that testable form.
- A **constraint** is a limit on acceptable solutions. “Do not modify the mains wiring” and “use the existing heater” are constraints.
- **Performance** is how well the controlled variable meets the requirement under stated conditions. It is judged by the success criterion, not by the number of features in a design.
- A **solution** is a means of meeting the requirement: a schedule, a thermostat, a sensor placement, a controller type, or a gain.

Some statements can become constraints when the owner fixes them. If the owner insists on keeping the existing thermostat, “use the existing thermostat” is a constraint on this project, not a performance requirement. The distinction is not semantic. It tells the team what may still be changed and what must be accepted or escalated.

| Statement | What it is | What is still open |
|---|---|---|
| “Keep the crops warm.” | Need | What temperature, when, for how long, measured where? |
| “Keep crop-zone air within 18–22 °C during occupied hours.” | Requirement | Still needs sampling, measurement, and acceptance conditions. |
| “Keep crop-zone air within 18–22 °C for at least 95% of occupied minutes, measured at 5-minute intervals at crop height.” | Testable specification | The controller, sensor, and actuator remain to be designed. |
| “Fit a thermostat with a 1 °C switching band.” | Proposed solution | It may meet the requirement, but it is not the requirement. |
| “Use the existing heater and do not alter its mains wiring.” | Constraint | The design must work within this limit or the owner must change it. |

When a teammate or an AI assistant offers a solution, ask two questions: Which requirement does it serve? How would we know whether it worked? A solution that cannot answer those questions is an idea, not yet a design decision.

## Frame: write the brief

Frame is the stage that turns a request into a problem that can be tested. Its main artifact is a one-page design brief.

A usable brief answers these questions:

- **Need:** What problem are we solving, and for whom?
- **Controlled variable and reference:** What quantity is being controlled, and what is the desired value or band?
- **Conditions:** When must it work, and what disturbances or operating states matter?
- **Success criterion:** What measurable condition will the test evaluate?
- **Constraints:** What must not be changed, spent, exceeded, or put at risk?
- **Assumptions and exclusions:** What are we treating as true, and what is outside this design?
- **Model plan:** What representation will support the next decision, and what must it explain?
- **Test plan:** What will be measured, under which conditions, and what will count as failure?
- **Open questions:** What is still unknown, and who can resolve it?
- **Decision requested:** What is being asked of the review: approve the Frame, fund a model, or authorize a test?

A number alone does not make a requirement. “95% of occupied minutes” needs a sampling rule and a definition of the occupied period. “Within 18–22 °C” needs a measurement location. A requirement is testable when someone else could run the test and know whether it passed.

An **assumption** is something you are treating as true for the draft but have not established. A **risk** is an uncertain event that could keep the design from meeting a requirement or cause harm; the brief should say how it would be noticed and what would reduce it. An **exclusion** marks something that is outside this design, so that the team does not quietly assume it has been covered.

Use numbers where they affect the decision, and say where they came from. A target chosen by the owner is different from a manufacturer’s specification or an estimate from a model. If a number is a guess, label it as a target or an unknown rather than presenting it as a fact.

The greenhouse example also shows why constraints belong in the brief. The owner may allow only the existing heater, may require that the sensor remain accessible for cleaning, and may refuse a test that risks the crop. Those limits are as important as the temperature band. A design that meets the band only by replacing the heater has not met this project’s requirements.

The Frame is finished enough to hand off when the goal, success criterion, constraints, and test plan can be restated without disagreement. It is not finished when the team has merely chosen a controller and promised to try it.

## Model: choose the simplification

A model is a simplified representation of something. It can be a sketch, a block diagram, a word balance, a set of equations, a simulation, or a set of measurements used to predict what will happen. This chapter uses the word broadly on purpose. The mathematical models of later chapters are powerful, but they are not the only useful models.

Model choice starts with a decision: **what will this model help us decide?**

For the greenhouse, a model used to check whether the existing heater has enough authority for the door opening may need only a steady balance between heat supplied and heat lost through the structure. A model used to predict how quickly the temperature recovers after a door is closed must represent how that temperature changes over time. A model used to check whether a sensor at the north wall represents the crop zone will need a measurement of the spatial difference, not a new equation.

The right model has four visible pieces:

1. **Purpose.** The decision or test it supports.
2. **Assumptions.** What it treats as uniform, fixed, negligible, or known.
3. **Data.** Where the parameters and measurements come from, with units and uncertainty.
4. **Limits.** What the model was not built to answer and where it should not be trusted.

A more detailed model is not automatically better. It can consume time, require parameters the team cannot measure, and create confidence that the evidence does not support. A simpler model can be honest and useful when its assumptions are stated. The question is not “Which model is most realistic?” but “Which model is adequate for the decision, and how would we notice if it is wrong?”

The model must include the parts that matter to the claim. A model that omits the door opening cannot test a requirement about door openings. A model that ignores the sensor location cannot tell the team whether the measured temperature represents the crop zone. A model that assumes the actuator is unlimited cannot reveal an undersized heater.

Models also link to tests. Before using a model to claim performance, compare its prediction with an independent measurement. If the prediction and measurement disagree, the disagreement is information. It may send the work back to Model. It may show that the sensor is in the wrong place. It may show that the requirement needs an operational limit. That is the cycle working.

For the present chapter, it is enough to state what the model must explain and what it omits. The equations and dynamic analysis arrive in Chapters 4–10. Do not pretend that a model has been validated because it produced a tidy number.

## Design: compare before committing

Design is the stage that chooses among candidate means. It is not a single moment of inspiration, and it is not confined to tuning a controller.

For the greenhouse, candidate designs might include a fixed schedule, a thermostat with a switching band, a more capable feedback controller, a change in sensor location, a different actuator, or a combination. The candidates differ in what they measure, where they measure it, how they act, and which disturbances they can correct. Chapter 1 already showed why these are different architectures, not different settings of one knob.

Keep the requirements and constraints in front of the candidates. A candidate that cannot measure the controlled variable at crop height does not meet a requirement about the crop zone. A candidate that depends on replacing the heater conflicts with a constraint that the heater must remain. A candidate that meets the band on a normal day but has no plan for the door opening may fail the disturbance requirement.

Trade-offs are normal. A design may improve the band but increase energy use. It may reduce cost but require more maintenance. It may react faster but become more sensitive to a noisy measurement. The point of the brief is not to eliminate trade-offs by declaring one value to be “best.” It is to state the criteria and the evidence on which the choice depends.

A design decision record should name:

- the candidates considered;
- the requirement each candidate serves;
- the evidence available for and against it;
- the assumptions and risks that remain;
- what would cause the team to change the decision.

A gain is a parameter inside a candidate design. It is meaningful only after the sensor, actuator, disturbance path, and success criterion are specified. Choosing a gain before those are known is like selecting a bolt before deciding what the structure must hold. The bolt may be correct later; it cannot be justified now.

## Test: evidence that could change your mind

A test is a planned comparison. It asks whether the design meets the stated requirement under stated conditions. A demonstration shows that something can happen once. A test is designed so that an unfavorable result would be recognized.

A **baseline** is the comparison case. For the greenhouse, it might be the current schedule under the same heater, crop, and weather conditions. The baseline must be measured or calculated under conditions that make the comparison fair.

Write the acceptance rule before collecting the data. “It looked steady” is not an acceptance rule. “At least 95% of occupied minutes in the 18–22 °C band, measured at crop height every five minutes” is a rule that can be checked. The rule must match the requirement; a test of a different variable or a different location cannot support the claim.

A useful test plan names:

| Element | Greenhouse example |
|---|---|
| Claim | The design holds crop-zone air within the required band during occupied hours. |
| Conditions | A normal occupied day, a day with the specified door disturbance, a cold morning start, and a simulated stuck-sensor case. |
| Baseline | The current schedule under the same heater, crop, and weather conditions, if feedback is being considered as a candidate. |
| Measurements | Crop-zone temperature, heater state, door state, outside temperature, and the sampling times. |
| Acceptance | The stated percentage of occupied minutes in band and any stated limit on an excursion. |
| Failure record | What happened, when, and what it may imply for the model or design. |

The test must include the conditions that can falsify the claim. A test of a door-opening requirement that never opens the door is not evidence for that requirement. A test of a temperature band that measures near the heater instead of the crop zone is not evidence for the crop-zone requirement. A test that records only a final value misses how long an excursion lasted.

Some checks need their own acceptance rules. A cold morning start tests whether the heater can change the temperature in the available time. A simulated stuck-sensor case tests whether the design notices a false reading or moves to a safe state; a normal-day temperature record does not answer that question. Write the rule for each case before the test, and use simulation or a supervised low-energy setup for any failure case.

For the constructed greenhouse example, make these failure rules explicit rather than leaving them to be agreed later:

- **Cold start:** start at 12 °C at 07:00, reach 18 °C by 07:30, and do not overshoot 25 °C.
- **Simulated stuck sensor:** use a calibrated crop-height reference and simulate both stuck-high and stuck-low readings. Require an alarm and a fail-safe state of heater de-energized, with no automatic restart, within 10 minutes. The independent high-temperature cutout must act before actual crop-zone air reaches 28 °C.
- **Stop condition:** end the test if actual air falls below 8 °C or rises above 30 °C, or if the alarm or independent cutout does not act as required. The owner resets the system.

These are constructed targets, not recommendations for a real greenhouse. The fail-safe state prioritizes stopping heat and alerting the owner; it does not promise that the crop remains in the band. A real test needs competent supervision and independent protection.

Fair comparison matters. If the thermostat test uses a new heater but the schedule test uses the old one, the comparison mixes the control decision with the equipment change. The conditions, the baseline, and the measurement method must be recorded alongside the result.

Record evidence, not only a conclusion. A table of raw readings, the times, the sensor location, the heater state, and the disturbances is more useful than a sentence saying that the greenhouse “felt warmer.” The evidence can be a simulation record or a measured record; label which one it is. A simulated result can support a design decision, but it is not a measurement of a real greenhouse.

The chapter's greenhouse figures and brief are constructed teaching material. A real test that involves mains-powered heaters needs competent supervision, safe limits, and independent protection. Never bypass a safety device to obtain a reading.

## Learn: review and iterate

Learning is a decision about what the evidence means and what to do next. At a design review, the team should be able to answer five questions:

1. **What decision is being requested?** For example: approve Frame, authorize a model, choose a candidate, or approve a test.
2. **Which requirement does it serve?** The proposal must connect to the brief, not only to a preference.
3. **What evidence supports it?** Predictions, measurements, source data, and calculations must be available for inspection.
4. **What assumptions and risks remain?** The review records what is still uncertain and what could go wrong.
5. **What would change the decision?** A design that cannot name a disconfirming result is not ready for a strong claim.

A failed test does not by itself mean that the controller is wrong. The requirement may be unattainable. The model may have omitted a loss. The sensor may be in the wrong place. The test may not have measured the claim. The team should decide which of these is best supported by the evidence and record the decision.

Changing a requirement to match the data is allowed when the owner agrees and the change is recorded. Silently moving the acceptance threshold after seeing the result is not learning. It is changing the question.

The result of Learn is a decision and a next action. That action might be “proceed to design,” “repeat the model with a door loss,” “move the sensor and retest,” “widen the target with the owner's approval,” or “stop because the constraint cannot be met.” The cycle is complete when the next action is clear, not merely when a report has been written.

For the Part I project, **The first loop**, this stage is where the reader compares the timed schedule with feedback and reflects on what the evidence supports. The chapter supplies the Frame and the review questions; the project supplies the comparison and the records.

## Worked example: a brief, not a gain

The following is a complete one-page Frame artifact for the greenhouse. Every value and condition is constructed for teaching; it is not measured data, and the safety values are project targets for this example, not recommendations for a real greenhouse. The brief deliberately leaves the controller, architecture, and gain unchosen.

**Need.** Hold crop-zone air 18–22 °C in occupied hours, including a 15-min door opening; the schedule cannot respond.

**Variable and reference.** Crop-zone air; 18–22 °C (20 °C nominal); 07:00–19:00; at crop height.

**Conditions.** Winter 2–10 °C, wind, door ≤15 min, crop load fixed.

**Success.** Seven occupied days; ≥95% occupied minutes (5-min samples); no <17 or >25 °C >10 min. Baseline: schedule records or declared missing.

**Cold start and faults.** 12→18 °C by 07:30; stuck-high/low vs crop-height reference: alarm + heater off ≤10 min, no auto-restart; cutout before 28 °C. Stop <8/>30 °C or on alarm/cutout failure.

**Constraints.** Existing heater/mains; low-voltage controls may change; sensor accessible; no bypass; extra instrumentation justified.

**Assumptions.** Well mixed; calibrated sensor; heater output measured; door/outside logged; crop load steady.

**Exclusions.** Humidity, lighting, growth, outside weather.

**Model plan.** Heat balance: heater, structure, door, crop zone; normal and door loss; validate vs baseline; state limits.

**Test plan.** 5-min records: air, heater, door, outside, reference; normal, door, cold, fault cases; pre-agreed rules; simulation for faults.

**Risks and open questions.** Sensor location (reference), heater capacity (pre-test), baseline (collect), fault (simulate), constraint change (record); who provides the reference and baseline?

**Decision requested.** Approve Frame; proceed to Model. No controller, architecture, or gain selected.

The brief is not a controller design. It is not even an architecture selection. It is the package of claims and conditions that a later design and test must answer. The team can still reject the proposed schedule, choose feedback, change the sensor, or widen the band if the evidence and the owner support it.

## Applied work: write the brief for a changed greenhouse

The owner confirms the base constraints, including the existing heater and mains wiring, and changes these conditions:

1. The temperature sensor must remain on the north wall; it cannot be moved to crop height.
2. The door-opening test is now 30 minutes, and the brief must say how the team will check whether the crop zone recovers afterward.

The base Frame's normal-day, cold-start, and stuck-sensor cases still apply; rewrite their rules for the fixed-sensor situation. A temporary calibrated reference at crop height may be proposed for testing, but it must not be used for control.

Write a one-page design brief for this changed greenhouse. Use the same headings as the worked example. Keep the controller and gain unchosen. Identify where the fixed sensor may fail to represent the crop zone, what evidence is missing, and which test conditions you would add. State which requirement or constraint you would ask the owner to revisit if the evidence cannot support the intended band.

The worked example is a model for structure. It is not a template to copy. The changed constraints may change the risk, the model plan, the acceptance rule, or the entire Frame. This task is Exercise 8.

## Working with an AI mentor

The two figure experiments run offline and need no AI. The activities below can be done on paper or with an AI assistant used under the book's rules.

A useful use of an AI here is to generate questions, not to choose the goal or supply a controller. Try this prompt:

> **Mentor prompt (optional).** Read this draft design brief: [paste a redacted brief]. Do not propose a controller, a gain, or a finished solution. Ask me one question at a time about missing measurable objectives, constraints, assumptions, or test evidence. Do not set the goal for me. After at most five questions, list the questions I have not answered and wait for me to revise the brief.

Redact names, addresses, commercial details, and crop or owner information before pasting; use the constructed example if that is easier. Do not send credentials or other private data to an AI service.

Then verify the questions. Does each one point to a real gap in your brief? Does it confuse a requirement with a solution? Does it invent a constraint, a measurement, or a piece of greenhouse data? Mark each question as accepted, rejected, or needing the owner's answer. If the assistant proposes a controller or a gain anyway, put that proposal aside and ask again for the missing evidence.

An AI cannot see your greenhouse, your heater, your crop, or your records. It can only work from what you provide. A confident answer about a sensor's accuracy, a heater's capacity, or how much temperature change the crop can tolerate is a question for the owner or a measurement, not a fact established by the assistant. Ask for the reasoning and the evidence behind any claim.

> **Audit the AI (Part I).** This is a constructed AI-style plan, not a live quotation: *“The greenhouse responds quickly enough, so use a gain of 4. Test it for an hour. Feedback keeps the temperature near the target, so a model is not needed. Keep the north-wall sensor because it is already installed. If the temperature is uneven, increase the gain.”*

Test the plan against this chapter. Which requirement is missing? Which conditions would the hour-long test need to include? Which assumptions are hidden? Which statements are solutions or parameters rather than requirements? What evidence would the team need before it could evaluate a gain? What could happen if the north-wall sensor does not represent the crop zone? The plan contains a great deal of technical confidence and very little testable evidence.

No-AI route: use the five design-review questions and ask a second person to review the brief. If no second person is available, compare the brief with the worked example and mark every statement that is a requirement, a solution, a constraint, an assumption, or an open question. That classification alone will expose many gaps.

If an AI helps with the brief, record what you asked, what it suggested, what you kept or changed, and how you checked it. A short disclosure note is enough; the point is that the reader remains responsible for the requirement and the evidence.

## Summary

- Begin with a measurable success criterion and stated constraints, not with a controller gain.
- A need is the outcome; a requirement is a condition; a specification makes the requirement testable; a solution is a means of meeting it.
- A one-page brief states the goal, success criterion, conditions, constraints, assumptions, model plan, test plan, risks, and decision requested.
- A model is chosen for a decision. Its purpose, assumptions, data, validation, and limits belong in the record.
- A test must be able to fail. Include the disturbances and failure cases that the requirement claims to handle.
- Learn means comparing evidence with the requirement, deciding what to change, and recording the next action.
- AI can help generate questions. It does not set the owner's goal and its claims must be checked against measurements, the model, and the brief.
- The Part I project uses the Frame and test-plan structure from this chapter. Chapter 3 gives names to the signals inside the loop.

## Exercises

Work through these before using [`answers.md`](answers.md).

1. **Classify.** Say whether each statement is a need, requirement, constraint, or solution, and give one reason.
   - (a) “Keep crop-zone air within 18–22 °C during occupied hours.”
   - (b) “Fit a thermostat with a 1 °C switching band.”
   - (c) “Use the existing heater and do not alter its mains wiring.”
   - (d) “Keep the greenhouse warmer in winter.”
   - (e) “Install a second temperature sensor near the door.”
2. **Sharpen a requirement.** Rewrite “Keep the greenhouse comfortable and responsive” as a testable requirement. State the quantity, conditions, band, sampling, time window, measurement, and acceptance rule. Label any value that is only an assumption.
3. **Find the conflict.** The owner wants (i) crop-zone air to remain within 19–20 °C at all occupied times, (ii) the existing thermostat that switches on below 19 °C and off above 21 °C, (iii) the sensor left on the north wall, and (iv) a test on one normal day. Identify at least two conflicts or tensions and say what evidence or requirement change would resolve each.
4. **Choose a model.** The team must decide whether to add insulation or improve the door seal. Choose a model that could support that decision. State its purpose, assumptions, likely data sources, what it omits, and what it cannot answer.
5. **Write a test plan.** The claim is: “The thermostat keeps the crop-zone within 18–22 °C better than the fixed schedule.” List the conditions, baseline, measurements, acceptance rule, and at least one result that would refute the claim. Include a cold start and a simulated stuck-sensor case, each with its own rule. Do not specify a controller gain.
6. **Critique the plan.** A colleague proposes: “Install a thermostat, set the gain to 2, and test it for 30 minutes. If the greenhouse feels warm, the requirement is met. A model is unnecessary because feedback corrects disturbances.” Identify at least four missing or confused elements and propose three concrete fixes.
7. **Read the evidence.** A constructed trial reports:

   | Test condition | Schedule | Thermostat |
   |---|---:|---:|
   | One normal occupied day, five-minute samples | 82% of occupied minutes in band | 94% of occupied minutes in band |
   | Day with a 15-minute door opening | Not tested | Not tested |

   The stated requirement is at least 95% of occupied minutes in band over seven consecutive occupied days, with normal-day and door-open tests. Does the table support the claim that the thermostat meets the requirement? What is missing? What should the team do next?
8. **Applied brief.** Complete the Applied work task above: write the one-page brief for the changed greenhouse, keep the controller and gain unchosen, and identify the evidence still needed.
9. **Compare before committing.** Two candidate approaches are on the table: (A) keep the fixed schedule and add a door interlock that turns the heater on when the door opens; (B) use feedback from a crop-height sensor. For each, state which requirement it serves, one constraint it must respect, one measurement it needs, and one result that would make it more credible. Identify the next design decision you would request, without choosing a gain.
10. **Calculate and interpret.** A test log contains 72 five-minute samples: 67 are in band. What percentage is that? How many of the 72 would need to be in band to reach 95%? If the log does not say how the samples map to occupied minutes or the test week, what must be checked before comparing it with the 95% rule?

## Sources

The chapter's five-stage cycle is the project's own teaching structure. The design-process and iteration material is informed by Nise, *Control Systems Engineering*, section 1.5, and Dorf and Bishop, *Modern Control Systems*, sections 1.4–1.5. Dorf and Bishop section 1.9 supplies design examples, and Ogata, *Modern Control Engineering*, section 1.4 supplies design context. Sundaram's ECE 380 notes, chapter 1, supply the system and feedback vocabulary and the modelling–analysis–design course context; they do not supply this chapter's testing and iteration sequence. The greenhouse brief, requirement ladder, figures, experiments, AI audit, exercises, and explanations are original to this project. No source figure, table, wording, or exercise is copied.
