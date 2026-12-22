# Answers — Chapter 1 Why Control Matters

These are draft answers for the pilot. The final book may move them into the answer appendix.

## Applied work: the conveyor motor

The roles can be assigned as follows:

- **Goal:** run the conveyor at the required speed under the expected load.
- **Controlled variable:** motor shaft or conveyor speed.
- **Reference:** the desired speed, 1000 rpm.
- **Sensor:** tachometer or encoder.
- **Controller:** speed controller.
- **Actuator:** the drive amplifier that supplies power to the motor.
- **Plant:** the DC motor, conveyor, and load.
- **Disturbances:** changing load torque, supply-voltage changes, and friction or belt slip.

The plant/actuator boundary is a choice. Some treatments call the motor itself the actuator; this answer places the motor with the conveyor as the plant and treats the drive amplifier as the actuator. Either choice can be used if it is stated and the signal and power flow remain clear.

## Exercises

1. **Concept check.** No. A sensor, controller, and actuator can be present in an open-loop system. To show feedback, the sensor must measure the controlled variable, the controller must compare that measurement with a reference, and the control action must change because of the difference. A data logger with a controller and an actuator that ignores it is still open-loop.

2. **Classify.**

   - (a) **Feedback.** The thermostat measures the air temperature, compares it with its switching thresholds, and changes the heater.
   - (b) **Open-loop.** A fixed-time irrigation controller follows a schedule. It would become feedback only if, for example, a soil-moisture measurement changed the watering action.
   - (c) **Feedback.** The driver measures the car's position in the lane, compares it with the desired position, and changes the steering.
   - (d) **Open-loop.** The sign follows a clock. It does not measure whether the sign's light is correct or whether anyone needs it.

3. **Trace and decide.** The setpoint is 20 °C; the heater is on below 19 °C and off above 21 °C.

   - (a) 17.5 °C is below the setpoint. It is also below the 19 °C turn-on threshold, so the thermostat commands the heater on.
   - (b) 21.5 °C is above the setpoint and above the 21 °C turn-off threshold, so the thermostat commands the heater off.
   - (c) The reading of 20.5 °C is inside the gap between the two switching thresholds. Its last action was off, so it stays off. It cannot detect that the room is at 15 °C. The failure is dangerous because the reading looks plausible and the controller gives no indication that it is acting on false information; heating may not start, and crops or people may be exposed to cold. A correct system needs sensor checking or an independent safety limit.

4. **Diagnose.** The manager is not right. The thermometer is only logged or displayed; its reading does not change the fan action. The fan is switched by a timer, so the fan loop is open-loop. To close it, use the temperature measurement in a controller that compares it with a desired temperature or a threshold and switches the fan (the actuator) when the comparison calls for it. The measurement must be taken where the control objective is defined.

5. **Design.** A reasonable answer uses feedback because the greenhouse load is uncertain. Put the sensor in the crop zone, not next to the glass; use the heater as actuator; use a controller rule such as “heater on below 19 °C and off above 21 °C,” or another rule matched to the specified requirement; test with disturbances such as wind, an open door, and a cloudy period. A preplanned schedule could be preferable if conditions are highly predictable, energy forecasting is good, or the sensor is unavailable or unreliable. A schedule can also act in advance, which feedback cannot do without additional information. The answer must define the success measure before choosing.

6. **Predict failure.** If the sensor is next to a cold window, it reads a low local temperature even when the crop zone is warm. The controller calls for heat, so the crop zone may overheat and energy is wasted. Move the sensor into the crop zone, shield it from local draughts or direct sunlight, and check its calibration. If the heater is too small, a correctly placed sensor will still call for heat, but the actuator will reach its limit and the temperature will remain below target. Feedback does not create capacity.

7. **Explore.** A suitable answer names one feedback system and one open-loop system and labels the measurement, decision, and action. Examples of feedback include a room thermostat, a driver holding lane position, and speed control; examples of open-loop include a timed sprinkler, a fixed-time sign, and a toaster with a dial timer. Some devices contain both kinds of loop. Only observe or ask an adult; do not modify or bypass a device.

8. **Explain the job.** A greenhouse thermostat is a regulator: it holds a reference against disturbances such as wind and an open door. A motor speed drive following a changing speed command is a servo: it tracks the reference while load changes disturb it. Some systems do both: a conveyor drive can follow a changing speed command and reject changes in load torque.

## Activity check

**Audit the AI.** The timer can be called an open-loop controller because it decides when to switch the heater. It is not a feedback controller: it does not measure the controlled variable, it does not compare a measurement with a desired value, and its action does not change because of the greenhouse temperature. The AI-style explanation correctly notices that a controller is present, but it confuses any decision-making device with a feedback loop. A timer or sequencer is not evidence of closed-loop control.

A good check on a feedback example is to ask: **what is measured, what is compared, and what changes?** If one of those is missing, the example is not feedback.
