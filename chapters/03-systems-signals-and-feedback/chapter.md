# 3. Systems, Signals, and Feedback

*Pilot draft — not yet independently reviewed or reader-tested.*

**Core · Prerequisites:** Chapters 1 and 2.

## The diagram with too many temperatures

A greenhouse team has drawn the loop from Chapter 1; the result is the opening sketch below. The crop-zone air goes to a temperature sensor; the sensor goes to a thermostat; the thermostat drives a heater; the heater warms the greenhouse; a temperature reading goes back to the thermostat. Every arrow in the sketch is labelled “temperature.”

[![Opening sketch: a four-box greenhouse loop from air to sensor to thermostat to heater and back, with every arrow labelled temperature.](figures/opening-sketch-too-many-temperatures.svg)](../../../control-systems-lab/figure-labs/03.1-loop-signals/index.html)

*Opening sketch. The team's redrawing of the Chapter 1 loop labels every arrow “temperature.” It cannot show which quantity is the physical output, which is the measurement, what is compared, or where a command, disturbance, noise, or actuator fault enters. Compare it with the labelled motor loop and the fault and time views in Experiment 3.1.*

The picture contains the right boxes, but it cannot answer the questions that matter. Is the sensor reading the same quantity as the crop-zone air? What is the controller comparing? Where does a door opening enter? Where does electrical noise enter? Why does a thermostat with a biased sensor behave differently from one with a noisy sensor? The diagram has mixed a physical variable, a measurement, a command, and a disturbance into one word.

A block diagram is not a decoration around a control loop. It is a model of what information moves between parts, in which direction, and in what units. This chapter makes that model explicit. It does not choose a controller or its gain; it describes the signals that any later controller must receive, compare, and act on.

By the end of this chapter, you will be able to:

- identify the system boundary and the signals that cross it;
- name the reference, controlled variable, measurement, error, control signal, actuator, actuator action (plant input), plant, output, disturbance, noise, bias, scaling, stuck, saturation, and lag;
- draw a feedback block diagram with summing signs, labelled take-off points, and consistent units;
- distinguish unity from non-unity feedback and explain the difference between the controller's error signal and the physical tracking error;
- locate faults and add a feedforward path, while stating what feedback and feedforward can and cannot correct.

## A block diagram is a model of information

A **signal** is a quantity that carries information from one part of a system to another. It may be a temperature, a pressure, a voltage, a speed, a flow command, or a number in a computer. Its physical form matters less than its information: a voltage that represents a temperature is a signal, and the same temperature may be represented by several different signals in different parts of the loop.

An **arrow** in a block diagram shows the direction in which a signal is passed. It is not necessarily a wire, a pipe, or a path along which energy travels. A signal arrow from a temperature sensor to a controller means that the controller receives information produced by the sensor. A block shows a relationship between its input and its output; it may be a sensor, a controller, a valve, a heater, a motor, or a calculation.

Three conventions are worth fixing from the start:

- A **block** takes an input signal and produces an output signal according to a stated relationship.
- A **summing junction** forms an algebraic sum of its inputs. Each input carries a plus or minus sign.
- A **take-off point** copies a signal to another path. It does not take energy away from the original signal and does not change the original value.

The boundary around a plant is an engineering choice. In one diagram the plant may be the greenhouse, with the heater and its switch as the actuator. In another, the heater may be included in the plant. The motor and conveyor may be the plant, with the drive amplifier as the actuator; another engineer may draw the drive and motor as one unit. Neither choice is automatically wrong. What matters is that the boundary is stated, the signals crossing it are named, and the diagram supports the decision it is being used for.

This is where the design cycle enters. The Frame defines the controlled variable, reference, conditions, constraints, and evidence. The block diagram is part of the Model: it states what the team believes each part does to each signal. Design chooses the measurement and action paths. Test checks whether those paths behave as the diagram claims. Learn changes the diagram when the evidence shows a missing part or a wrong relationship. A diagram that cannot be tested is a picture, not yet a model.

## Name the signals first

The words for messages are not interchangeable. The following definitions are the working vocabulary for the rest of the book.

A **reference** (also called a setpoint when it is fixed) is the desired value or trajectory of the controlled variable. It is the answer to “what should this part of the world be doing?” For the greenhouse it might be a 20 °C nominal target inside an acceptable 18–22 °C band. For the conveyor motor it might be 1000 rpm. If the desired value is a band, the comparison must use defined thresholds or a target; “the middle of the band” is not automatically the reference unless the design says so.

The **controlled variable** is the physical quantity whose behaviour is being controlled: crop-zone air temperature or shaft speed. It is the actual output of the plant, not a number in the controller.

A **sensor** measures the controlled variable and produces a **measurement**. A measurement may be a voltage, a current, a pulse rate, a digital number, or a copy of the physical quantity. It is related to the controlled variable, but it is not the variable itself. A sensor can be scaled incorrectly, biased, noisy, stuck, or slow.

The **error** is the signal produced by the comparison and fed to the controller. In the simple negative-feedback case, the comparator forms

> error = reference − measurement.

Nise calls this signal the **actuating signal** when the input and feedback transducers do not both have unity gain; in this book, “controller's error signal” means that signal. The comparison is meaningful only when the reference and the measurement are expressed in compatible units. If they are not, the subtraction is a unit error, not a small error. Later in this chapter you will see a motor loop in which a 1000 rpm reference is converted to 10.0 V and the tachometer output is 9.0 V before the comparison.

The **control signal** is the output of the controller, such as a heater command or a drive command. The **actuator** turns that command into an action on the plant: a relay switches a heater, a valve admits flow, or an amplifier applies a motor voltage. The actuator's output is the **plant input** (for example, heater power or motor voltage). The actuating device can fail to deliver what the controller requested, so the controller's command and the actuator's delivered action are separate signals.

The **output** is the controlled variable as it actually leaves the plant. A **disturbance** is an unwanted input that changes the plant or its output: wind, an open door, a changing load, or a load torque. **Noise** is an unwanted signal in a measurement or signal path, such as electrical pickup on a thermistor cable or fluctuation in a tachometer reading. **Bias** is an additive, persistent offset between the quantity that is measured or delivered and the value that is reported or expected. **Scaling or gain error** is multiplicative: the sensor or actuator consistently reports or delivers a wrong proportion, such as 1.1 times the true value. **Stuck** means the measurement stops responding to the controlled variable. A slow sensor adds **lag**: its output reflects an earlier value and arrives late.

| Signal | Greenhouse loop | Conveyor motor loop |
|---|---|---|
| Reference | 20 °C nominal target | 1000 rpm |
| Controlled variable | Crop-zone air temperature | Shaft speed |
| Measurement | Temperature-transmitter signal | Tachometer signal |
| Controller input | Chosen comparison of reference and measurement | Chosen comparison of reference and measurement |
| Control signal | Heater command | Drive command |
| Actuator | Heater and switch | Drive amplifier |
| Actuator action / plant input | Heat delivered to the greenhouse | Motor voltage or torque delivered |
| Plant | Greenhouse air, crop, and structure | Motor and conveyor |
| Output | Actual crop-zone temperature | Actual shaft speed |
| Process disturbance | Door opening, wind, outside temperature | Load torque, added boxes |
| Measurement noise | Cable pickup, contact noise | Tachometer noise |
| Measurement bias | Sensor offset | Tachometer offset |

The table is a model, not an inventory. In a particular greenhouse, the thermostat may contain the sensor, the comparison, and the switching action in one housing. In a particular motor, the drive amplifier may be integrated with the motor. The table separates roles so that the logic can be discussed.

## The comparison and the sign

A **negative-feedback** loop uses a subtraction at the comparison: the net effect around the loop must oppose a rise in the measurement. Negative feedback is a statement about the sign of that net effect, not a statement that the error signal is always negative. A cooling valve can open more when the temperature rises and still form a negative-feedback loop if the controller and actuator signs are matched. If the sign is reversed relative to the plant's effect, the loop can become positive feedback. The diagram must show the sign, and the physical wiring and calibration must be checked against it.

The comparison may be unity or non-unity. In **unity feedback**, the feedback path has no scaling relative to the reference, so the measurement can be compared directly with the reference in the same units. For example, a speed sensor conditioned to report speed in rpm can be compared with a 1000 rpm reference. In **non-unity feedback**, the feedback path contains a conversion or scaling, such as a tachometer that reports 0.010 V per rpm. The comparison can still be negative feedback, but the reference must be converted to the same units as the measurement, or the measurement must be converted to the units of the reference.

Suppose the motor reference is 1000 rpm and the tachometer output is 0.010 V per rpm:

- If the comparison is made in **output units**, the conditioned measurement at 900 rpm is 900 rpm, and the error is 100 rpm.
- If the comparison is made in **sensor units**, the reference is scaled to 10.0 V and the tachometer measurement is 9.0 V. The controller input is 1.0 V. That 1.0 V represents a 100 rpm shortfall only because the scaling is known.

Both comparisons are valid. What is not valid is subtracting 1000 rpm and 9.0 V and calling the result an error. The controller does not know the physical error directly; it receives the signal that its comparison produces. Its input must therefore have a defined unit and scale.

A physical **tracking error** can be defined as the desired output minus the actual output. In the motor example that is 100 rpm. The **controller's error signal** is the signal entering the controller: 100 rpm in the speed comparison and 1.0 V in the sensor-unit comparison. In the speed comparison they coincide; in the sensor-unit comparison they do not. Confusing them causes two common mistakes: treating a voltage difference as a speed with no conversion, and assigning the wrong scale to the controller's input.

## Worked example: the motor speed loop

The conveyor motor from Chapter 1 is a useful concrete case because its sensor has a different unit from its output. Figure 3.1 shows the loop at one instant. The reference is 1000 rpm, the actual speed is 900 rpm, and the tachometer produces 0.010 V per rpm. The reference path scales 1000 rpm to 10.0 V. The tachometer produces 9.0 V. The comparator subtracts the measurement from the reference, so the error is 1.0 V. That voltage is a scaled representation of the 100 rpm shortfall.

[![A motor speed loop with a 1000 rpm reference scaled to 10 V, a tachometer producing 9 V at 900 rpm, a 1 V error, and labelled disturbance and noise entry points.](figures/motor-loop-signals.svg)](../../../control-systems-lab/figure-labs/03.1-loop-signals/index.html)

*Figure 3.1. A motor speed loop with a non-unity tachometer. At the instant shown, the 1000 rpm reference is scaled to 10.0 V and the 900 rpm output produces 9.0 V, so the controller receives a 1.0 V error. That error represents a physical shortfall of 100 rpm. The controller block has no chosen rule or gain; this is a signal model, not a controller design.*

**Experiment 3.1 (optional):** [Open the loop-signals model](../../../control-systems-lab/figure-labs/03.1-loop-signals/index.html). Compare the error in volts and in rpm, remove the feedback path, and select each fault. Where does the fault enter, and what can the controller actually observe? The diagram is a snapshot; the page adds a separate, illustrative fixed-parameter time view below it. That time view starts from the same 900 rpm and injects the selected fault at t = 2.0 s; it is not a controller design.

The diagram contains several distinct things that the word “temperature” would hide in the opening sketch:

- The physical output is 900 rpm.
- The tachometer measurement is 9.0 V.
- The reference is 1000 rpm, and the converted reference is 10.0 V.
- The error is 1.0 V in sensor units and 100 rpm in output units.
- The controller command and the actuator's motor drive are separate signals.
- A load-torque disturbance enters the plant; a tachometer-noise signal enters the measurement path.

This diagram is not a time response; the separate experiment time view is illustrative. A controller may change the drive after receiving this error. What the diagram establishes is the meaning of the signals at the instant before that action is assessed. Its value is that a later test can be stated in the correct units: the controller is being asked to reduce a 1.0 V error that corresponds to 100 rpm, or a 100 rpm error that corresponds to 1.0 V, depending on the chosen comparison. The physical measurement and the controller signal must not be silently exchanged.

There is one more check. If the tachometer is biased, the 9.0 V reading may not correspond to 900 rpm. If the tachometer is noisy, a single reading may contain a temporary error. The controller sees the voltage and acts on its comparison; it cannot know whether the voltage came from the speed, the sensor, or the difference between them. This is the subject of the next section.

## Faults have addresses

A reliable signal map says where each fault enters. Figure 3.1 already distinguishes the two most important paths:

- **Disturbance** enters the plant or its input. A load torque changes the motor's speed; an open door changes the greenhouse's heat loss. The plant output changes because of the disturbance. The controller learns about it through the sensor, after the output has begun to change.
- **Noise** enters a measurement or signal path. Electrical pickup on a tachometer cable changes the voltage that the controller receives; it does not itself change the shaft speed. The controller sees a false error and may send a false correction.

Other faults have their own addresses:

- **Sensor bias** is an additive, persistent offset. The sensor reports a value that differs consistently from the true quantity. It is not the same as random noise; it may be invisible in a short test.
- **Sensor scaling error** is multiplicative: the reported value is a consistently wrong proportion of the true quantity, for example 1.1 times the temperature.
- **Sensor stuck** means the measurement has stopped responding to the controlled variable. The reading may look plausible while it ignores changes.
- **Actuator bias** is an additive offset between the command and the delivered action. A sticking valve can create it.
- **Actuator scaling error** is multiplicative: the actuator delivers a consistently wrong proportion of the requested action. A mis-set amplifier or linkage can create it.
- **Saturation** occurs when the actuator is asked for more than it can deliver. The controller may continue to increase its command, but the plant receives no more action.
- **Sensor lag** is a dynamic limitation. The measurement at time t reflects the output at an earlier time, so the controller is acting on stale information. A slow filter has the same kind of effect.
- **Comparison scaling error** enters at a comparison or conversion. It makes an otherwise valid measurement or reference look like the wrong number.
- **Model error** is not an extra signal. It is a mismatch between the diagram's relationship and the real plant: an omitted heat loss, a missing delay, a linear relation used outside its range, or a path that was not drawn.

| Fault | Where it enters | What the controller may see | What feedback cannot distinguish |
|---|---|---|---|
| Load torque or door loss | Plant input or plant | An output change through the measurement | The cause of the change; the size of the physical disturbance |
| Tachometer or thermistor noise | Measurement path | A fluctuating error | Noise from a real output change |
| Sensor bias | Measurement path | A persistent additive offset | A biased measurement from an actual offset |
| Sensor scaling error | Measurement path | A proportionally wrong measurement | Scale error from a real output gain |
| Sensor stuck | Measurement path | A reading that ignores a change | A frozen sensor from a steady plant |
| Actuator bias | Actuator action | A persistent error after a command | An additive delivery error from a plant change |
| Actuator scaling error | Actuator action | A proportionally wrong response | A delivered-gain error from a plant change |
| Actuator saturation | Actuator action | A growing error after the command exceeds the limit | A saturated actuator from an insufficient plant input |
| Sensor lag | Sensor path | A late or smoothed measurement | Delay from a real slow plant |
| Comparison scaling error | Comparison or conversion | An error in the wrong units or scale | A unit mistake from a large physical error |

This table explains why a feedback loop can be correct in its logic and still fail. The controller may be applying the right rule to a wrong signal. A signal map that shows only the forward path and the return path has not yet shown where faults live.

Feedback cannot tell a disturbance from a biased sensor, because both can change the measurement. It can reduce the effect of a disturbance after observing the output; it can also amplify sensor noise. The signal map locates these possibilities. Later chapters quantify how much the loop changes each one. A stronger response does not automatically mean a better loop on both counts.

## Feedforward: act before the error

Feedback acts after the output has changed and the measurement has noticed the change. A **feedforward path** uses information about a disturbance or a command before that error develops. It passes that information through a second path that modifies the actuator action.

Figure 3.2 shows a greenhouse door example. The temperature sensor and the feedback path still measure the crop-zone temperature and correct the remaining error. A door-state switch measures the door state, and the feedforward model predicts the resulting heat loss. When the door opens, the feedforward block adds heat in a direction that opposes the expected loss. The feedforward signal enters the actuator or plant input, not the temperature feedback path. If the door state is not measured, if the feedforward sign is reversed, or if the model of the door's heat loss is wrong, the feedforward action can fail or make the disturbance worse.

[![A greenhouse feedback loop with a temperature sensor and a separate feedforward path from a door sensor to the heater command; the door disturbance enters the plant.](figures/feedback-with-feedforward.svg)](../../../control-systems-lab/figure-labs/03.2-feedforward/index.html)

*Figure 3.2. Feedback and feedforward in the greenhouse. The temperature sensor provides feedback after the error develops. A door-state sensor provides a separate feedforward path that can add heat before the temperature falls. The door disturbance still enters the plant; unmeasured disturbances and model errors remain for the feedback loop to address.*

**Experiment 3.2 (optional):** [Open the feedforward model](../../../control-systems-lab/figure-labs/03.2-feedforward/index.html). Switch feedback and feedforward on and off, remove the door measurement, and reverse the feedforward sign. Which disturbances are addressed by which path, and what remains for feedback? The same panel, which can be pinned, has a **Flow diagram** tab and a **Time graphs** tab. The Time graphs tab compares the configurations' temperature and shows the selected configuration's error, feedback correction, feedforward correction, door measurement, and heater power. It is a fixed teaching model, not a controller design.

A feedforward path is not an alternative to feedback. It is a prediction. It needs a model of how the measured disturbance or the commanded change will affect the plant, and it needs a reliable measurement of the disturbance or the known command. It can act early, but it cannot know whether its prediction was correct. Feedback can act later, but it can observe whether the result actually changed. A practical loop often uses both: feedforward for a known, measurable disturbance and feedback for the residual and for unmeasured effects.

The same logic applies to a reference command. A motor drive may apply a preplanned acceleration to compensate for the inertia of a known load, and a greenhouse may preheat before a scheduled occupied period. That is feedforward from the command or a known condition. It differs from measuring a door opening: the command path predicts what the reference will require, while the feedforward model uses the door state to predict what the disturbance will require. Both are open-loop paths with respect to the output error, because they do not use the controlled output to choose their action.

## Applied work: map the greenhouse and conveyor loops

Return to the greenhouse from Chapter 2 and the conveyor motor from Chapter 1. Complete two signal maps, using the same conventions you have practised. Use an arrow for each signal, a block for each causal component, plus and minus signs at the comparison, and a take-off point where a signal is reused.

For each loop:

1. State the system boundary and name the plant.
2. Label the reference, controlled variable, measurement, error, control signal, actuator, output, disturbance, and noise.
3. Give the unit or scale of each signal. If the measurement or reference is converted, show the conversion. If the comparator is non-unity, state where the conversion occurs.
4. Mark one process disturbance and one measurement noise entry. Add one sensor bias, sensor scaling error, sensor stuck, actuator bias, actuator scaling error, saturation, or sensor lag that the design should test for.
5. Add one feedforward path and state what it measures or predicts, where it enters the actuator or plant, and what it cannot handle.
6. State one test that would distinguish a real output change from a faulty measurement, and one that would distinguish a weak actuator from a plant disturbance.
7. State which signals remain assumptions that a measurement or an owner decision must confirm.

Do not choose a controller or a gain. This task supplies the diagram that the Part I project, **The first loop**, needs. The project will add a test protocol and records; this chapter supplies the signal map and the diagnostic questions those records must answer.

The greenhouse and motor should look different, but their signal roles should correspond. If one map has a noise arrow entering the plant and the other has it entering the sensor, at least one map has confused a physical disturbance with a measurement error.

## Working with an AI mentor

The two figure experiments run offline and need no AI. The activity below can be done on paper or with an AI assistant under the book's rules.

A useful use of an AI here is to ask questions about a signal map, not to design the loop. Try this prompt:

> **Mentor prompt (optional).** I will explain the greenhouse feedback loop in words. Ask me one question at a time about ambiguities in my explanation: missing labels, wrong signal directions, inconsistent units, or quantities that may be a reference, measurement, error, control, disturbance, or noise. Do not redesign the loop or propose a controller. After at most five questions, list the ambiguities I have not resolved and wait for me to revise the map.

Redact names, addresses, commercial details, and personal or crop information before sharing the description; use a constructed example if that is easier. Do not send credentials or other private data to an AI service.

Then verify each question:

- Does it point to a signal that is actually missing, mislabelled, or in the wrong units?
- Does it confuse the sensor measurement with the physical output?
- Does it place a disturbance in the plant and noise in the measurement path?
- Does it assume a feedforward action is correct without asking for the model or sign?
- Does it invent a controller, sensor, measurement, or constraint?

Mark each issue as confirmed, rejected, or needing the owner's answer. After the questions, redraw the greenhouse loop from the verified answers and compare the redrawing with the Chapter 1 sketch and the signal table in this chapter. If the assistant proposes a controller or a gain, put that proposal aside and ask which signal evidence is missing.

An AI cannot see the greenhouse, the motor, the cables, or the test records. It can only work from the description you provide. A confident statement about a tachometer's bias, a sensor's lag, or a heater's saturation is a claim to check against a measurement, a specification, or an independent reference. Ask for the evidence behind the claim.

> **Audit the AI (Part I).** This is a constructed AI-style explanation, not a live quotation: *“The tachometer reads 9 V, so subtract it from the 1000 rpm reference. The error is 991. The controller sends that error to the motor. The door sensor is a feedback sensor because it measures a disturbance. Feedforward can replace feedback because it acts earlier.”*

Test this explanation against the chapter. Which signals have been mixed? What is the error in rpm, and what is it in volts? Is the door sensor part of the feedback path? What can a feedforward path not know? Which statements are confident but unsupported?

No-AI route: use the signal-map checklist from the applied task. Check every arrow, unit, sign, fault entry, and feedforward statement. If another person is available, ask them to redraw the map from your written description without looking at your drawing. The differences will show what your description leaves ambiguous.

If an AI helps with the map, record what you asked, what it suggested, what you kept or changed, and how you checked it. The point is not to reject every suggestion; it is to keep responsibility for the signal definitions and the evidence.

## Summary

- A block diagram is a model of information paths, not a wiring diagram or a photograph of a plant.
- A signal has a source, a destination, a meaning, and a unit. The measurement is not the physical output.
- Reference and measurement must be compared in compatible units. Unity feedback has no scaling in the feedback path; non-unity feedback converts it. The controller's error signal and the physical tracking error can be different units of the same shortfall; they coincide when the comparison is in output units.
- Disturbances enter the plant; noise, bias, scaling, stuck, and lag enter the measurement path; actuator bias, scaling, and saturation occur after the controller; comparison-scaling errors occur at conversions. Feedback sees effects and cannot identify a cause from a measurement alone.
- Feedforward uses a measured disturbance or command and a model to act before the error. It cannot replace feedback for unmeasured effects or model error.
- The design cycle uses the signal map as a model: Frame sets the references and conditions, Design chooses the paths, Test checks the claims, and Learn revises the map.

Chapter 4 will add time: how a quantity changes, accumulates, and approaches a new steady condition. The diagram built here says what the signals are; the next step is to describe their rates of change.

## Exercises

Work through these before using [`answers.md`](answers.md).

1. **Name the signals.** A greenhouse controller is meant to hold the crop-zone air at 20 °C. The temperature transmitter reports 1.85 V for 18.5 °C when its scale is 0.10 V/°C. The heater command is 60%, and the heater delivers 2.4 kW. Name the reference, controlled variable, measurement, error after the reference is converted, control signal, actuator, actuator action (plant input), plant, and one disturbance. State the units.
2. **Convert the comparison.** A motor reference is 1000 rpm. Its tachometer produces 0.010 V per rpm. The actual speed is 900 rpm. Compute the reference and measurement in volts, the error in volts, and the physical shortfall in rpm. Repeat the comparison in rpm.
3. **Diagnose the diagram.** A sketch shows “error = 1000 rpm − 9.0 V = 991” and sends that number to a controller. It also sends the same 9.0 V directly to the motor as a drive command. Identify at least three problems, including one unit problem, one signal-role problem, and one feedback-sign or scaling problem.
4. **Classify the fault.** Label each event as a process disturbance, sensor noise, sensor bias, sensor scaling error, sensor stuck, actuator bias, actuator scaling error, actuator saturation, sensor lag, or comparison scaling error: (a) a door opens; (b) the thermistor cable picks up electrical interference; (c) the tachometer consistently reads 40 rpm high; (d) a heater valve is stuck at 70% when commanded elsewhere; (e) the heater cannot deliver more than 2.4 kW; (f) the temperature sensor responds slowly; (g) a reference is compared in rpm with a measurement in volts; (h) the tachometer reads 1.1 times the true speed; (i) the tachometer freezes at its last reading; (j) the drive amplifier delivers 1.2 times the commanded voltage.
5. **Predict the effect.** A thermostat is meant to hold 20 °C. A biased sensor reads 1 °C high, while a noisy sensor jumps around the true value. Describe what the controller sees and what the plant is likely to do in each case. What test would distinguish a sensor fault from a real room-temperature change? Then repeat for a heater that delivers 1.2 times its commanded heat and for a heater that saturates at its maximum: what does the controller see, and what can it not know?
6. **Design a feedforward path.** A greenhouse has a door-state switch and a temperature sensor. Add a feedforward path from the door switch to the heater command. State the direction and sign of the action, what the feedforward model must predict, one unmeasured disturbance it cannot handle, and one reason the sign or model could be wrong. Keep the feedback loop.
7. **Choose the scaling.** A motor controller accepts a voltage input and a drive-amplifier command. The tachometer produces 0.010 V/rpm. Would you compare the loop in rpm or in volts? State how the reference and measurement would be converted, the units of the error, one advantage of your choice, and one failure mode if the scaling is wrong.
8. **Applied signal map.** Complete the applied task above for the greenhouse and the conveyor motor. Produce two labelled signal maps with units, a disturbance, a measurement fault, one feedforward path, and two diagnostic tests. State which signals are assumptions. This is the signal-map component of the Part I project, *The first loop*.
9. **Explore.** Choose one everyday closed-loop device you can observe safely, such as a toilet cistern, a refrigerator, a car cruise-control display, or a room thermostat. Draw its signal map and mark the reference, measurement, error, actuator, plant, and one disturbance or fault. Observe or ask about its behaviour; do not dismantle, modify, or bypass a safety function.

## Sources

The chapter's general block-diagram conventions, input and output transducers, summing junctions, and disturbance and noise paths are informed by Nise, *Control Systems Engineering*, section 1.3; Ogata, *Modern Control Engineering*, sections 1.2–1.3; and Dorf and Bishop, *Modern Control Systems*, section 1.1. Dorf and Bishop section 1.3 supplied application examples; the greenhouse and conveyor cases here are original. The distinction between controller error and physical tracking error is informed by Dorf and Bishop section 4.2; that section assumes unity feedback. Non-unity feedback and the actuating-signal vocabulary were cross-checked against Nise section 1.3 and Burns, *Advanced Control Engineering*, sections 1.2.3 and 1.3.1. The entry points of process disturbances and measurement noise are informed by Dorf and Bishop section 4.4. The feedback and feedforward comparison is informed by Sundaram's ECE 380 notes, chapters 1 and 10. Burns sections 1.2–1.3 provided standard control-system vocabulary; the extracted text of the supplied copy is unreliable, so page images were used to verify the concepts. The greenhouse and conveyor examples, figures, activities, and exercises are original to this project. No source figure, table, wording, diagram, or exercise is copied.
