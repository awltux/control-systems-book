# Answers — Chapter 3 Systems, Signals, and Feedback

Several answers have more than one defensible diagram layout. Judge a signal map by whether another person can follow every arrow, identify every unit, see the sign at each comparison, locate the faults, and explain the feedforward path. A different layout is acceptable when it preserves those claims.

## 1. Name the signals

- **Reference:** 20 °C (a nominal target inside the 18–22 °C requirement).
- **Controlled variable:** crop-zone air temperature.
- **Measurement:** the transmitter's 1.85 V signal, which represents 18.5 °C at 0.10 V/°C.
- **Reference converted to transmitter units:** 20 °C × 0.10 V/°C = 2.00 V.
- **Error:** 2.00 V − 1.85 V = 0.15 V, representing a 1.5 °C shortfall.
- **Control signal:** the 60% heater command issued by the controller.
- **Actuator:** the heater and its switch or relay.
- **Actuator action / plant input:** the 2.4 kW actually delivered by the heater.
- **Plant:** greenhouse air, crop, and structure.
- **Output:** actual crop-zone temperature, 18.5 °C in this snapshot.
- **Disturbance:** an open door, wind, or a change in outside temperature.

The measurement is not the controlled variable. The 1.85 V signal encodes it; the actual temperature is 18.5 °C only because the transmitter's scale is known.

## 2. Convert the comparison

In volts:

- reference: 1000 rpm × 0.010 V/rpm = 10.0 V;
- measurement: 900 rpm × 0.010 V/rpm = 9.0 V;
- error: 10.0 V − 9.0 V = 1.0 V;
- physical shortfall: 1000 rpm − 900 rpm = 100 rpm.

In rpm, with the tachometer signal converted to a speed-equivalent value:

- reference: 1000 rpm;
- measurement: 900 rpm;
- error: 1000 rpm − 900 rpm = 100 rpm.

Both comparisons are valid. The 1.0 V error and the 100 rpm error represent the same speed difference.

## 3. Diagnose the diagram

The exercise states that the subtraction and the controller are present, so do not invent a missing controller or a missing comparison. The defects shown are:

- **Unit mismatch:** 1000 rpm and 9.0 V cannot be subtracted. A scaling block or a conversion of one signal is missing. The result “991” has no usable unit; it is not a speed error or a voltage error.
- **Measurement mistaken for a command:** the 9.0 V tachometer signal is a measurement; it is not a drive command for the motor. Sending it directly to the motor bypasses the controller and confuses a measurement with an actuator command.
- **No defined controller-output relationship:** the sketch sends 991 to a controller and sends 9.0 V separately to the motor. The controller output is not specified as a function of its error input.
- **Missing comparison scaling:** the comparator needs a reference and a measurement in compatible units. The sketch uses rpm and volts.
- **Unlabelled actuator:** the diagram does not distinguish the controller's command from the drive amplifier's output, or the tachometer's scaling from the motor's speed.

## 4. Classify the fault

| Event | Classification | Reason |
|---|---|---|
| (a) A door opens | Process disturbance | It changes heat loss at the plant. |
| (b) The thermistor cable picks up interference | Sensor noise | The measurement is corrupted; the physical temperature is not directly changed. |
| (c) The tachometer consistently reads 40 rpm high | Sensor bias | There is a persistent additive offset between the reported and true speed. |
| (d) A heater valve is stuck at 70% when commanded elsewhere | Actuator bias | The command is not delivered as requested. |
| (e) The heater cannot deliver more than 2.4 kW | Actuator saturation | The requested action exceeds the available range. |
| (f) The temperature sensor responds slowly | Sensor lag | The measurement is late or smoothed. |
| (g) A reference in rpm is compared with a measurement in volts | Comparison scaling error | The comparison uses incompatible units. |
| (h) The tachometer reads 1.1 times the true speed | Sensor scaling error | The reported value is a consistently wrong proportion. |
| (i) The tachometer freezes at its last reading | Sensor stuck | The measurement no longer responds to the controlled variable. |
| (j) The drive amplifier delivers 1.2 times the commanded voltage | Actuator scaling error | The delivered action is a consistently wrong proportion of the command. |

## 5. Predict the effect

**Biased sensor:** if the sensor reads 1 °C high, the controller thinks the room is 1 °C warmer than it is. In a heating loop it may reduce heat too soon; the actual temperature may settle about 1 °C below the intended target. A persistent offset will not necessarily be visible from one reading.

**Noisy sensor:** the reading fluctuates around the actual value. The controller may make frequent, unnecessary corrections, especially if it responds strongly, while the actual temperature may be near the right value. Noise does not establish a persistent offset, although it makes the control action less smooth.

**Actuator scaling or saturation:** if the heater delivers 1.2 times its commanded heat, the room responds more strongly than the controller expects and it may reduce its command sooner. If the heater saturates, the controller may keep increasing its command while the plant receives no more heat; the error persists and the controller cannot tell that its request has hit a limit. Measure delivered heat at known commands and compare the response across the operating range to separate these from a plant disturbance.

To distinguish a sensor fault from a real room-temperature change, compare the sensor with an independent calibrated reference, check the sensor in a known condition, and inspect a time record of the measurement and the heater action. A bias persists; noise fluctuates; a real temperature change is usually visible to the independent reference and follows changes in heat input, door state, or outside conditions.

## 6. Design a feedforward path

One acceptable design:

- use a door-state switch as the measured disturbance;
- pass its signal through a feedforward block that predicts the extra heat loss and the required heater correction;
- add the feedforward correction to the heater command at a plus summing junction before the actuator;
- keep the temperature feedback loop.

The sign of the correction must oppose the door opening. The model must predict the direction and approximate size of the loss. The path cannot handle a door that is not measured, another unmeasured heat loss, a faulty door switch, or an error in the door-loss model. If the sign or model is wrong, the feedforward action can worsen the disturbance. A feedback temperature sensor is still needed to correct the remaining error.

## 7. Choose the scaling

The exercise states that the controller accepts a voltage input, so the comparison should be made in volts: convert the 1000 rpm reference to 10.0 V and compare it with the 9.0 V tachometer measurement. The controller error is 1.0 V, representing the 100 rpm shortfall. Convert the rpm error to a voltage before the controller if an rpm comparison is preferred; with the stated voltage-input interface, sending a raw rpm error would be a unit error.

The choice must be stated in the controller interface. An advantage of the volt comparison is that it uses the tachometer's native output after an explicit reference scaling. A failure mode is a changed or misunderstood tachometer scale: the controller then interprets a wrong voltage as the speed error. A different choice is acceptable if the units, scaling, and sign are explicit.

## 8. Applied signal map

The following are two acceptable signal maps in structured text. A drawing may use a different arrangement if every path and unit is clear.

### Greenhouse

- Reference: 20 °C.
- Reference scaling: 0.10 V/°C, giving 2.00 V.
- Measurement: temperature-transmitter output, 1.85 V for 18.5 °C.
- Summing junction: reference +, measurement −, giving 0.15 V (a 1.5 °C shortfall).
- Controller: input 0.15 V; its rule is not chosen here; output is a heater command.
- Actuator: heater and switch.
- Plant: greenhouse air and crop.
- Output: actual crop-zone temperature.
- Feedback: temperature sensor and transmitter → measurement signal → minus input.
- Disturbance: door opening → plant.
- Measurement noise: electrical pickup → sensor/transmitter signal.
- Fault to test: sensor bias, for example a persistent +0.5 °C error.
- Feedforward: door-state switch → door sensor → feedforward model → plus input at the heater command.
- Tests: compare the temperature sensor with an independent calibrated reference; command the heater while recording delivered power to distinguish a weak actuator from a plant disturbance.

A compact path is:

`20 °C → 0.10 V/°C → 2.00 V → (+) → 0.15 V → controller → heater → greenhouse → 18.5 °C`

`18.5 °C → temperature sensor (0.10 V/°C) → 1.85 V → (−)`

`door state → door sensor → feedforward → (+) heater command`

### Conveyor motor

- Reference: 1000 rpm.
- Reference scaling: 0.010 V/rpm, giving 10.0 V.
- Output: actual shaft speed, 900 rpm.
- Measurement: tachometer signal, 9.0 V.
- Summing junction: reference +, measurement −, giving 1.0 V (a 100 rpm shortfall).
- Controller: input 1.0 V; its rule is not chosen here; output is a drive command.
- Actuator: drive amplifier.
- Plant: motor and conveyor.
- Feedback: tachometer → measurement signal → minus input.
- Disturbance: load torque from added boxes → plant.
- Measurement noise: tachometer noise → measurement signal.
- Fault to test: tachometer bias, for example a persistent +0.5 V offset.
- Feedforward: a load sensor on the conveyor → feedforward model → plus input at the drive command. This is a proposal; it must be justified by its sensor, model, and sign.
- Tests: compare the tachometer with an independent shaft-speed measurement; compare the drive command with measured motor voltage or current under a known load to detect actuator bias or saturation.

A compact path is:

`1000 rpm → 0.010 V/rpm → 10.0 V → (+) → 1.0 V → controller → drive → motor → 900 rpm`

`900 rpm → tachometer (0.010 V/rpm) → 9.0 V → (−)`

`load sensor → feedforward → (+) drive command`

The supplied greenhouse map uses a non-unity comparison in volts (reference 2.00 V, measurement 1.85 V, error 0.15 V). It could instead be drawn with a conditioned temperature measurement in °C and a 1.5 °C error, but that would be a different comparison choice. The motor map uses a non-unity tachometer. Both must state which representation is being compared.

The assumptions to check include: the sensor scale and calibration, the tachometer scale, the actuator's delivered action, the door switch's reliability, the load sensor's reliability, the model of the disturbance, and whether the plant boundary has included the right parts.

## 9. Explore

There is no single answer. A useful observation names the controlled variable, reference, measurement, controller, actuator, plant, and one disturbance or failure. The safety rule is important: observe or ask about the device; do not dismantle, modify, or bypass a safety function.

## Activity check: the constructed AI explanation

The quoted explanation fails in several ways:

- **Mixed units:** the tachometer output is 9.0 V, not 9 rpm. Subtracting it from 1000 rpm is invalid. With a 0.010 V/rpm tachometer and a 1000 rpm reference, the comparison is either 10.0 V − 9.0 V = 1.0 V or 1000 rpm − 900 rpm = 100 rpm.
- **Meaningless arithmetic result:** 991 is the arithmetic result of subtracting 9.0 V from 1000 rpm, but it is not a meaningful speed error or voltage error. The correct controller-input error depends on the chosen scaling.
- **Measurement and command confused:** the tachometer voltage is a measurement, not a motor drive command. The controller and actuator path, if present, must be shown separately.
- **Door sensor misclassified:** a door-state sensor measures a disturbance; using it to add corrective action is a feedforward path, not the temperature feedback path. The temperature sensor is the feedback sensor.
- **Feedforward overstated:** a feedforward path cannot replace feedback. It cannot correct an unmeasured disturbance or an error in its own model, and it cannot observe whether the output actually changed.
- **No evidence:** the explanation gives no sign, unit, sensor scale, model, or test evidence for its claims.

A stronger response would mark the missing units, redraw the motor loop with a scaling block, identify the tachometer as feedback and the door sensor as a feedforward measurement, and state what each path can and cannot observe. The point is not that an AI can never help; it is that a fluent statement about a loop is not evidence that the signal map is correct.

## Review checklist

Use this checklist for the applied maps and for a peer review:

- Every arrow has a source, destination, label, and unit.
- The reference and measurement entering a comparison have compatible units.
- The sign at each summing junction matches the intended negative or positive feedback.
- The measurement is distinguished from the physical output.
- Disturbance, noise, sensor bias/scaling/stuck, actuator bias/scaling/saturation, lag, and comparison-scaling faults are placed at their actual entry points.
- A feedforward path has a measured disturbance or command, a model, a sign, and a stated limitation.
- The controller block has a defined input and output but no unstated rule or gain.
- The diagram is identified as a snapshot or model, not a time response.

If AI assistance was used, a short disclosure can be:

> **AI use note.** I asked an AI assistant to question a signal-map description for missing labels and unit inconsistencies. It suggested a tachometer scaling; I checked it against the sensor specification and changed the reference scaling. It proposed a controller rule, which I rejected because the task did not ask for one. I redrew the map and verified the units and feedback sign.
