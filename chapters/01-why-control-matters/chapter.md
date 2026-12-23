# 1. Why Control Matters

*Pilot draft — not yet independently reviewed or reader-tested.*

**Core · Prerequisites:** none.

## The thermostat that beat the timetable

Two small greenhouses stand side by side. Both have the same heater, the same crop, and the same requirement: keep the air around the plants between 18 °C and 22 °C during the working day.

Greenhouse A has a carefully planned heating timetable. An engineer studied the building, used the weather forecast, and timed the heater to run in blocks that should keep the crop warm. A thermometer records the air temperature, but its readings are only logged; the heater follows the timetable.

Greenhouse B has a thermostat. It measures the air temperature near the plants. When the reading falls below 19 °C it switches the heater on; when the reading rises above 21 °C it switches the heater off.

On the test day the forecast is mild. At 14:00 a gusty wind starts, and a ventilation door is left open for an hour. Greenhouse A follows its timetable. Its temperature falls below 18 °C and stays there until the next planned heating block. Greenhouse B's heater runs longer. Assuming the heater is powerful enough, its temperature stays inside a narrow band around the target.

The timetable was made with care. Why did the simpler, inexpensive device do better? The thermostat had no weather forecast and no clever prediction. It had information the timetable did not use: a measurement of the thing being controlled.

[![Constructed comparison of a fixed heating schedule and a thermostat. The fixed schedule falls below the 18–22 °C target band after a door is left open; the thermostat stays near the band.](figures/schedule-vs-thermostat.svg)](../../../control-systems-lab/figure-labs/01.1-schedule-vs-thermostat/index.html)

*Figure 1.1. A constructed illustration, not measured data. It was produced with a simple heat-loss model for this example. The fixed schedule does not use the temperature reading; the thermostat uses the measured temperature. Both greenhouses use the same heater.*

**Experiment 1.1:** [Open the schedule-versus-thermostat model](../../../control-systems-lab/figure-labs/01.1-schedule-vs-thermostat/index.html) and try the “Door stays closed”, “Heater too small”, and “Severe door loss” presets.

This chapter is not an argument that feedback always wins. A carefully planned schedule may use less energy when conditions are stable, and a feedback loop can fail if its sensor is poor or its heater too small. What matters is finding the right relationship between measurement, action, and the thing being controlled.

By the end of the chapter, you will be able to:

- identify the goal and the main parts of a control loop;
- distinguish open-loop operation from feedback;
- describe a regulator and a servo by the job they do;
- trace the path of a measurement and an action, and spot a missing measurement; and
- explain when feedback can correct a disturbance and when it cannot.

## What is a control system?

A **system** is a collection of connected parts that we treat as a whole. A **control system** chooses actions so that a chosen part of the world behaves in a desired way. The part whose output we want to influence is the **plant**. It may be a greenhouse, a motor and its load, a tank, or a person's body.

Here is the vocabulary. The names describe **roles**. One physical device can play more than one role, and different engineers may place a boundary in slightly different places.

| Term | Meaning in this chapter |
|---|---|
| **Control goal** | What you want the output to do, such as “keep the crop-zone temperature between 18 °C and 22 °C during occupied hours.” |
| **Controlled variable** | The quantity being controlled: temperature, speed, position, or level. Its measured value is the system's output. |
| **Reference or setpoint** | The desired value for the controlled variable. It may be a single value or the centre of an acceptable band. |
| **Sensor** | A device that measures the controlled variable and produces a measurement signal. |
| **Controller** | The part that decides what action to take. In a feedback loop it compares the measurement with the reference. |
| **Actuator** | The device that turns the controller's command into an action on the plant, such as a heater, a valve, or a motor drive. |
| **Plant** | The process or object whose output is being controlled. |
| **Disturbance** | An unwanted change that pushes the output away from the reference, such as wind, an open door, or a changing load. |

The measurement and the reference are sometimes confused. A temperature of 17 °C is a **measurement**. The desired value, 20 °C, is the **reference**. The controller uses the difference, not the measurement alone.

Two cautions will save trouble later.

First, the roles are functions, not a shopping list. A thermostat may contain the sensor, the comparison, and a switching device in one housing. A person can be the sensor, controller, and actuator at once. We separate the boxes to see the logic, not because every system has eight separate pieces of hardware.

Second, where you draw the boundary is a **modelling choice**. For a conveyor motor, we will treat the motor and conveyor as the plant and the drive amplifier as the actuator. Another engineer might put the boundary elsewhere. The useful question is: what information arrives, what is compared, and what changes? A clearly stated boundary is better than a hidden one.

## Open loop and closed loop

An **open-loop** system chooses its action from a plan, a clock, or a model. It does not use a measurement of the controlled variable to correct the action. The timer in Greenhouse A is an open-loop controller: it decides when to switch the heater, but it does not compare the greenhouse temperature with the target.

A **closed-loop** system, also called a **feedback** system, measures the controlled variable, compares it with a reference, and changes its action because of the difference. The return path from measurement to controller is the **feedback path**. If the room is too cool, the controller calls for heat; if it is too warm, it reduces or stops the heat. Because the action opposes the difference, this is **negative feedback**.

[![Block diagrams comparing an open-loop timer-heater-greenhouse loop with a feedback loop that compares a setpoint with a measured temperature.](figures/open-vs-feedback.svg)](../../../control-systems-lab/figure-labs/01.2-open-vs-feedback/index.html)

*Figure 1.2. Open-loop and feedback block diagrams. The upper loop has no connection from the measured temperature to the controller. The lower loop returns the measurement to the comparison. A physical thermostat may combine the sensor and controller blocks, and a physical heater may include its own switching components.*

**Experiment 1.2:** [Open the open-loop/feedback model](../../../control-systems-lab/figure-labs/01.2-open-vs-feedback/index.html), switch the lower controller to “Timer”, and remove the thermometer. Check the three-question list each time.

The diagrams show information and action, not necessarily electrical wiring. A controller can be a person, a mechanical linkage, or an electronic unit. A sensor can be a thermometer, a tachometer, an encoder, or a human eye. A manual action is still feedback if a person measures the result and corrects it.

Three phrases are easy to mix up:

- **A sensor alone does not create feedback.** A thermometer that records data for a report does not close a loop unless its reading changes the action.
- **A controller alone does not create feedback.** A timer or a programmed sequence contains decisions, but those decisions may ignore the measured output. It is an open-loop controller.
- **Automation alone does not create feedback.** The programme in a washing machine can step through fill, wash, rinse, and drain in a fixed sequence. The progress through that sequence is open-loop. Some washing machines also contain feedback loops for water level or temperature; those are separate loops inside the same machine. The sequence itself is not one.

A system can be a hybrid. A heater can follow a schedule and have a thermostat override. A controller can use feedback for temperature and a clock for an evening set-back. To classify it, ask **whether a measurement of the controlled variable changes the action in the loop you are studying**.

## Holding or following

Control loops are often described by the job they do.

A **regulator** holds a chosen variable near a fixed reference while disturbances push it around. The greenhouse thermostat is a regulator: its job is to reject cold wind, door openings, and changes in sunlight.

A **servo** follows a changing reference. A motor that must move a robot arm through a planned sequence of positions, or a speed drive that follows a changing speed command, has a tracking task. The important question is whether the output can follow the reference quickly and accurately, while rejecting disturbances such as load changes.

These are jobs, not permanently separate kinds of hardware. A conveyor running at a fixed 1000 rpm against a varying load is regulating speed. If its speed command changes, the same loop is tracking. A greenhouse whose setpoint is raised for the growing day and lowered at night does both. Later chapters will make the distinctions between speed of response, final accuracy, and disturbance rejection more precise.

## Worked example: the greenhouse

Return to Greenhouse B. Its measured variable is the air temperature in the crop zone. The thermostat switches the heater on when the sensor reads below 19 °C and off when it reads above 21 °C. The crop requirement is 18–22 °C, with a nominal target of 20 °C.

| Role | In Greenhouse B |
|---|---|
| Goal | Keep the crop-zone air inside the required band during occupied hours |
| Controlled variable | Crop-zone air temperature |
| Reference | A 20 °C nominal target, with the controller's own 19–21 °C switching band |
| Sensor | Temperature sensor in the crop zone |
| Controller | Thermostat logic |
| Actuator | Heater and its switch or relay |
| Plant | Greenhouse air, crop, and structure |
| Disturbance | Wind, open door, solar gain, outside temperature |

Now trace the loop when the door is left open.

1. More warm air escapes. The crop-zone air begins to cool. This change is caused by a disturbance; the thermostat does not measure the door.
2. The sensor measures the falling temperature.
3. The controller compares this measurement with its thresholds. When the reading is below 19 °C, it calls for heat.
4. The actuator switches the heater on and supplies energy to the plant.
5. The air warms. When the sensor reads above 21 °C, the controller switches the heater off.
6. The cycle continues while the door is open and the heater can keep up.

The thermostat responds to the **effect** of the disturbance—the temperature change—not to the disturbance itself. That is why a feedback loop can work without a wind sensor or a door sensor. It is also why it cannot act before the temperature begins to fall unless it has additional information.

Sensor placement is part of the design. Suppose the sensor is beside a cold window instead of in the crop zone. It may read a low temperature while the crop-zone air is already warm. The controller then adds heat unnecessarily. The controller is following its rule correctly, but it is measuring the wrong place. Moving the sensor, or using an appropriately averaged measurement, changes what the loop actually controls.

The actuator must also have **authority**: enough capacity to change the controlled variable in the required direction. If the door stays open for hours and the heater is too small, the temperature will fall even though the thermostat is working correctly. Feedback cannot supply energy the heater does not have.

## Applied work: the conveyor motor

A DC motor drives a conveyor at a required speed of 1000 rpm. A tachometer measures the shaft speed. A speed controller compares the measured speed with the desired speed and sends a command to a drive amplifier. The amplifier changes the voltage applied to the motor. The motor drives the conveyor, and the conveyor's load changes as boxes are added.

Label the loop using the roles above: goal, controlled variable, reference, sensor, controller, actuator, plant, and two possible disturbances. Use the answer appendix (for this pilot, [`answers.md`](answers.md)) to check the plant/actuator boundary after you have made your choice.

## When feedback is worth it—and when it is not

Feedback is valuable because it uses information about the actual result. An open-loop schedule must rely on a prediction; a feedback loop can correct a predicted or unpredicted disturbance once the output shows its effect. That is why the inexpensive thermostat can outperform a careful timetable on a day the timetable did not anticipate.

A preplanned schedule is not useless. It can act **before** a disturbance arrives, whereas feedback acts after an error has developed. If a greenhouse is too cold in the morning, a schedule can start heating before opening time; a thermostat waits until the sensor reads low. A good schedule can also be more efficient when the weather and the building match the forecast.

The choice depends on the goal. A control system may be asked to keep a crop within a band, minimize energy, avoid rapid switching, protect equipment, or respond quickly to a changing command. “Better” has no meaning until the success measure and the constraints are stated.

Feedback also introduces new costs and failure modes:

- **Sensing:** a failed, drifted, slow, or badly placed sensor can make a correct controller act on the wrong picture.
- **Actuation:** a heater that is too small, a valve that sticks, or a drive that is already at its limit prevents correction.
- **Tuning:** how strongly and quickly the controller reacts. A controller that reacts too aggressively can overshoot or oscillate. A controller that reacts too slowly can allow large errors. This book later develops tools for judging such behaviour.
- **Timing:** a delay between measuring, deciding, and acting can turn a corrective loop into an unstable one, with growing oscillations or loss of control.
- **Complexity:** feedback adds sensors, maintenance, and the possibility of unstable interaction with other parts of a system.

There is a practical consequence for safety. A thermostat that keeps a room comfortable is not necessarily a safety device. Safety limits, independent cut-outs, and protective interlocks have their own requirements, and a control loop must not be the only thing standing between a person and a hazard.

> **Safety and scale.** The greenhouses in this chapter are constructed examples. Do not modify mains-powered heaters, bypass a thermostat, or defeat a safety device for an experiment. The Part I project can use a simulation or a safely instrumented setup under supervision.

## The design cycle in miniature

The book's recurring design cycle is **Frame → Model → Design → Test → Learn**. Chapter 2 develops it as a working method. The greenhouse comparison already uses it:

- **Frame:** keep the crop-zone temperature inside 18–22 °C during occupied hours, with the same heater and crop in both greenhouses. Define the success measure before comparing.
- **Model:** the greenhouse gains heat from the heater and loses heat through its structure and ventilation. The schedule assumes a forecast; the thermostat uses a measurement.
- **Design:** choose the information path, the sensor location, the controller rule, and the actuator. A schedule and a thermostat are different architectures, not different settings of one knob.
- **Test:** compare them on a normal day and on a disturbed day. The constructed Figure 1.1 is an illustration; a real test needs records of temperature, heater state, and outside conditions.
- **Learn:** feedback corrected the unpredicted loss of heat in this example, but it added a sensor and could still fail if the heater were undersized. The result suggests what to test next, not a universal verdict.

The Part I project, **The first loop**, asks you to compare a timed open-loop schedule with a feedback control scheme and record the evidence. This chapter has supplied the vocabulary and the two architecture questions: what is measured, and how does the measurement change the action?

## Working with an AI mentor

The core chapter needs no companion app. The two optional experiments linked from Figures 1.1 and 1.2 run offline and need no AI. The activities below can be done on paper or with any AI assistant you are using under the book's AI rules.

A useful example of feedback must have all three of these features:

1. a measurement of the controlled variable;
2. a comparison with a desired value; and
3. an action that changes because of that comparison.

A fixed sequence can contain many decisions and still fail the test.

> **Mentor prompt (optional).** Ask an AI assistant for three everyday systems that people call “feedback.” For each, ask the assistant to identify the measured variable, the desired value, and the action that changes. Test the answer against the three conditions above. If the assistant offers only a sequence of timed steps, reject it and explain why. If the assistant uses a sensor only for display, identify what is missing.

No-AI alternative: make the list yourself, check each example against the three conditions, and write a short correction for any example that is really open-loop.

> **Audit the AI (Part I).** This is a constructed AI-style explanation, not a live quotation: *“Greenhouse A is a closed-loop system because its timer is a controller that decides when to switch the heater.”* Test the claim. Which of the three conditions are present? Which are missing? What part of the explanation is correct, and what terminology has been confused?

No-AI route: the claim is printed above; test it with the three conditions. No live AI account is needed.

The point of the Audit is not that AI is always wrong. It is that plausible words can hide a missing measurement, and a control claim must be checked against the actual loop.

## Summary

- A control system uses sensing and action to make a chosen output behave as desired.
- The key parts are the goal, controlled variable, reference, sensor, controller, actuator, plant, and disturbance.
- An open-loop system does not use a measurement of the controlled variable to correct its action. A feedback system does.
- A sensor, a controller, or automation alone does not create feedback.
- A regulator holds a reference against disturbances. A servo follows a changing reference. Real loops often do both.
- Feedback can correct an unpredicted disturbance by acting on its measured effect. It cannot overcome a missing sensor, a weak actuator, or an unattainable target.
- A timed schedule can be efficient when conditions are predictable; feedback adds correction, cost, and new failure modes.
- The design cycle will turn these ideas into a repeatable engineering method in Chapter 2.

## Exercises

Work through these before using [`answers.md`](answers.md). For each classification, give a reason based on measurement, comparison, and action.

1. **Concept check.** A system contains a sensor, a controller, and an actuator. Does that guarantee that it uses feedback? Explain what else you need to know.
2. **Classify.** Say whether each system is open-loop or feedback, and justify your answer:
   - (a) a room thermostat;
   - (b) a fixed-time garden irrigation controller;
   - (c) a driver steering to keep a car centred in its lane;
   - (d) a sign that switches on at 08:00 and off at 22:00.
3. **Trace and decide.** A thermostat has a setpoint of 20 °C and switches a heater on below 19 °C and off above 21 °C.
   - (a) The measured temperature is 17.5 °C. Is the room above or below the setpoint? What does the thermostat command?
   - (b) The measured temperature is 21.5 °C. What does it command?
   - (c) A faulty sensor is stuck at 20.5 °C while the room is actually 15 °C. The thermostat's last action was off. What does it do? Why is this failure dangerous?
4. **Diagnose.** A greenhouse has a thermometer and a fan, but the fan is switched by a timer. The manager says, “We have feedback because we measure the temperature.” Is the manager right? What one change would make the temperature measurement part of the fan control?
5. **Design.** A small greenhouse must keep its crop zone between 18 °C and 22 °C during occupied hours. Choose an open-loop schedule or a feedback loop for this task. State the sensor location, actuator, controller rule, and two disturbances you would test. Give one condition under which the other architecture would be preferable.
6. **Predict failure.** A thermostat's sensor is mounted next to a cold window, while the crop zone is kept warm. Describe what the sensor reads, what the controller does, and the likely result. Then propose a fix. What would happen with a correctly placed sensor if the heater were too small?
7. **Explore.** Find one feedback system and one open-loop system at home, school, or work. Draw a simple block diagram for each. Label the source of measurement, the decision, and the action. Do not dismantle, modify, or bypass any device; observe or ask an adult instead.
8. **Explain the job.** Give one example of a regulator and one example of a servo. For each, say what is held fixed, what changes, and what the feedback corrects.

## Sources

The introduction follows the opening orientation of Nise, *Control Systems Engineering*, chapter 1; Ogata, *Modern Control Engineering*, chapter 1; Dorf and Bishop, *Modern Control Systems*, chapter 1, sections 1.1–1.3; Burns, *Advanced Control Engineering*, chapter 1; and Sundaram's ECE 380 notes, chapter 1. The two-greenhouse comparison, figures, experiments, conveyor example, exercises, and explanations are original to this project. No source figure or exercise is copied.
