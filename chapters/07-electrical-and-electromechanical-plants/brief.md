# Chapter Brief — 7 Electrical and Electromechanical Plants

| Field | Value |
|---|---|
| Status | Pilot draft; internal consistency review recorded. Independent technical/learning review and target-reader testing not yet completed |
| Chapter type | Core |
| Prerequisites | Chapters 4–5 |
| Companion pages | Three optional figure experiments (Figures 7.1–7.3); no scored practice app and no new mentor pack |
| Source map | N 2.4, 2.7–2.8; O 3; D 2.2; B 2.5; S 6.1 |

## Reader and prerequisites

The reader has completed Chapters 4 and 5. They can write a balance equation,
read units and signs, use the Laplace table, form a transfer function under zero
initial conditions, and compare a finite-step simulation with a predicted
quantity.

The reader has not yet modelled a circuit or a DC motor. This chapter introduces
KVL, KCL, Laplace-domain impedances, back emf, torque constants, load torque,
and measurement gains. It does not depend on Chapter 6.

## Purpose and outcomes

The opening applies a voltage to a DC motor. The speed rises, but the current
does not stay at its starting value: as the motor turns, it generates a back emf
that opposes the applied voltage. A mechanical load slows it further. The chapter
asks how the electrical and mechanical equations combine, and how an RLC network
and a motor can both be described by transfer functions.

By the end, the reader can:

1. write KVL/KCL equations for a simple network and replace the storage elements
   by their Laplace impedances;
2. derive the series-RLC transfer function and explain its storage terms;
3. write the electrical and mechanical equations of a DC motor with resistance,
   inductance, inertia, friction, torque constant, back emf, and load torque;
4. derive the motor speed transfer functions from voltage and load torque, and
   distinguish the electrical time constant from the mechanical one; and
5. predict steady speed and measurement-output scaling, compare with a direct
   simulation, and state the assumptions and failure conditions of the model.

The central task is an **electromechanical dossier** for the series RLC and the
DC motor: schematic, KVL/KCL or electrical/mechanical balance, transfer
functions, time-scale values, steady-speed and measurement predictions,
finite-step simulation comparison, assumptions, and one failure condition.

## Teaching plan

- **Driving problem:** How does an applied voltage become torque and speed in a
  DC motor, and why does the current fall as the motor speeds up?
- **Opening:** a motor starts from rest under a voltage step; back emf and load
  torque shape the resulting speed.
- **Concept sequence:** KVL/KCL; Laplace impedances; series RLC; electrical-to-
  mechanical coupling; motor equations; voltage-to-speed and load-to-speed
  transfer functions; inductance, inertia, back emf, and friction; electrical and
  mechanical time constants; steady speed; tachometer and current-shunt
  measurement; energy and limits.
- **Mathematical on-ramp:** KVL and KCL; `Z_R = R`, `Z_L = Ls`, and
  `Z_C = 1/(Cs)`; algebra in `s`; the motor equations
  `L di/dt + Ri + K_e omega = v` and
  `J d omega/dt + b omega = K_t i - T_L`. No new calculus rule is required beyond
  the derivative property already used in Chapter 5.
- **Figure 7.1 — KVL and KCL:** an original two-branch resistive-network schematic
  with KVL/KCL balance cards. It links to optional Experiment 7.1.
- **Figure 7.2 — Series RLC network:** an original schematic and capacitor-voltage
  step response. It links to optional Experiment 7.2.
- **Figure 7.3 — DC motor:** an original electromechanical schematic and speed
  step response. It links to optional Experiment 7.3.
- **Figure experiments:** 07.1 varies a source and three resistances and shows the
  KCL and KVL residuals; 07.2 varies resistance, inductance, and capacitance and
  shows the capacitor-voltage response; 07.3 varies motor resistance, inductance,
  inertia, friction, voltage, and load torque and shows speed and measurement.
  Both are deterministic, offline, pinnable, accessible, and no-AI; neither is a
  scored practice surface.
- **Worked examples:** the RLC default `R = 2 Ohm`, `L = 0.5 H`, `C = 0.01 F`
  gives `V_C/V_in = 1/(0.005s^2 + 0.02s + 1)` and final capacitor voltage `1 V`
  for a `1 V` step. The motor default uses `R = 2 Ohm`, `L = 0.5 H`,
  `J = 0.02 kg m^2`, `b = 0.02 N m s/rad`, `K_t = 0.1 N m/A`,
  `K_e = 0.1 V s/rad`, and a `12 V` step; `D(s) = 0.01s^2 + 0.05s + 0.05`,
  `Omega/V = 0.1/D(s)`, and the steady speed is `24 rad/s`.
- **Time scales:** electrical `L/R = 0.25 s`; mechanical `J/b = 1.0 s`. The
  motor's full response is coupled and second order; the chapter introduces these
  as separate scales and does not develop 63.2% or 95% landmarks or classify the
  response.
- **Measurement:** a tachometer gives `v_tach = K_s omega`; a current shunt gives
  `v_shunt = R_s i`. A design item chooses a measurement gain for a stated full-
  scale output. This is a measurement decision, not a controller design.
- **Applied work:** derive the RLC and motor transfer functions, compute the
  steady and measurement predictions, and compare them with a finite-step
  simulation.
- **Part II Project — Plant dossier:** Chapter 7 supplies the DC-motor dossier:
  electrical and mechanical balance equations, transfer functions, time scales,
  measurement relation, validation data, and limits. Chapter 8's tank and
  thermal models are separate.
- **Companion pages:** three optional figure experiments in
  `control-systems-lab/figure-labs/`. No scored practice app and no new mentor
  pack.
- **Mentor use:** ask an AI assistant to critique a motor model that omits back
  emf, inductance, friction, or load torque. Test every suggested term against
  the equations and a simulation. A constructed Audit the AI item tests claims
  about back emf, inductance, load torque, and time-constant interchangeability.
  No live mentor service is required.

## Practice and evidence

- **Exercise ladder:** KVL/KCL and impedance; RLC transfer function; motor
  electrical and mechanical equations; back-emf and torque signs; motor transfer
  functions; electrical versus mechanical time constants; load torque and steady
  speed; measurement-gain design; and the applied motor/RLC dossier with a safe
  observation activity. The chapter has nine exercises spanning concept,
  calculate, diagnose, design, and applied/explore work.
- **Answers:** in [`answers.md`](answers.md), with circuit equations, transfer
  functions, units, time-scale values, steady-speed calculations, measurement
  scaling, and the simulated checks.
- **Success evidence:** readers move from KVL or motor balances to transfer
  functions, distinguish the electrical and mechanical time scales, predict
  steady speed and measurement output, and compare with simulation. The central
  dossier must be completed unaided for GOAL's 80% pilot criterion. The target-
  reader protocol is in [`reader-test.md`](reader-test.md). No reader test has
  been run.
- **Likely misconceptions:** back emf is zero at steady speed; inductance changes
  the final speed; a positive load torque raises speed; electrical and mechanical
  time constants are interchangeable; a tachometer adds no transfer relation;
  current is independent of back emf.
- **Accessibility:** schematics and response figures use text labels and colour
  plus distinct styles; the labs use keyboard controls, visible readouts,
  accessible descriptions, and pin controls. Equations have unit checks.

## Sources and risks

- **Primary sources:** Nise, *Control Systems Engineering*, sections 2.4 and
  2.7–2.8; Ogata, *Modern Control Engineering*, chapter 3; Dorf and Bishop,
  *Modern Control Systems*, section 2.2; Burns, *Advanced Control Engineering*,
  section 2.5; Sundaram's ECE 380 notes, section 6.1.
- **Supplementary sources:** none needed for this draft.
- **Originality:** the RLC and motor examples, figures, labs, exercises, AI audit,
  and explanations are original. No source figure, table, wording, or exercise is
  copied.
- **Technical risk:** the motor is an ideal linear electromechanical model with
  constant parameters and viscous friction. It omits magnetic saturation,
  commutation, thermal drift, backlash, sensor noise, and controller action. The
  chapter states these limits.
- **Pedagogical risk:** the RLC and motor transfer functions are second order; the
  chapter must derive and simulate them without turning into Chapter 13's
  damping-ratio, natural-frequency, settling, or overshoot treatment. It must
  also distinguish the separate `L/R` and `J/b` scales without claiming they
  describe the entire coupled response.
- **Rights:** no permissions are needed for the original material.
- **Safety and privacy:** no hardware is required. The optional observation asks
  the reader to observe a safe motor or appliance, not to open it or defeat a
  guard. AI prompts require redaction of personal and site information.

| Asset | Origin and rights |
|---|---|
| Figure 7.1 — KVL and KCL | Original drawing for this project; no source tracing, crop, or restyling. |
| Figure 7.2 — series RLC network | Original drawing for this project; no source tracing, crop, or restyling. |
| Figure 7.3 — DC motor | Original drawing for this project; no source tracing, crop, or restyling. |
| Table 7.1 — element laws and impedances | Original table compiled for this project from standard element laws; no source table copied. |
| RLC and motor derivations, exercises, and constructed AI audit | Original wording and organization; source concepts cited in the chapter. |
| Labs 07.1, 07.2, and 07.3 | Original deterministic models, SVG diagrams, interfaces, and tests. |

## Boundaries

This chapter does not design a controller or choose a gain. It does not develop
second-order performance metrics, damping ratio, natural frequency, settling,
overshoot, stability, frequency response, state-space methods, or linearization.
It does not include gears, sensor noise, sensor dynamics, commutation, magnetic
saturation, thermal drift, or Chapter 12's time-constant landmarks. The chapter has
no scored practice app and no new mentor pack; the existing App 12.1 belongs to
Chapter 12.
