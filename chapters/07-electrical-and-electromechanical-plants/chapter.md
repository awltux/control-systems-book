# 7. Electrical and Electromechanical Plants

*Pilot draft — not yet independently reviewed or reader-tested.*

**Core · Prerequisites:** Chapters 4–5.

## The motor that slows as it speeds up

Apply a voltage to a DC motor at rest. Current begins to flow, and electromagnetic
torque accelerates the shaft. As the speed rises, the motor also acts as a
generator: it produces a **back emf** that opposes the applied voltage. The current
therefore falls, and the torque falls with it. A mechanical load adds a second
opposing effect.

The motor can still reach a steady speed. At that point the current is no longer
changing and the back emf balances part of the applied voltage. The resulting
torque balances the load and friction. How do the electrical and mechanical
equations combine, and how can an RLC network and a motor both be described by
transfer functions?

This chapter develops circuit equations, Laplace impedances, and the DC motor
model. It uses the transfer-function language of Chapter 5 and the finite-step
simulation habit of Chapter 4. It does not design a controller.

## Circuit laws and Laplace impedances

For a network, use **Kirchhoff's voltage law (KVL)**: the signed voltage drops
around a closed loop sum to zero. Use **Kirchhoff's current law (KCL)**: the signed
currents entering a node sum to zero. The sign convention must be chosen before
the equations are written.

A resistive network makes the two laws visible. A source drives a series resistor
and two parallel branches. The same current enters the shared node from the series
path and leaves through the two branches; each closed loop has matching voltage
drops. Figure 7.1 is a DC special case, but the same two laws hold after each
element is replaced by its Laplace impedance.

[![A DC source feeding a series resistor and two parallel branches, with current directions and KVL/KCL balance bars comparing the nonzero sides.](figures/kvl-kcl.svg)](../../../control-systems-lab/figure-labs/07.1-kvl-kcl/index.html)

*Figure 7.1. A two-branch resistive network. The source current divides at node
A; the cards compare the nonzero current and voltage sides, and the residuals are
zero. The default is
$V_s=12\ \text{V}$, $R_1=2\ \Omega$, $R_2=3\ \Omega$, and $R_3=5\ \Omega$; the node is at 5.806 V
and the currents are 3.097 A, 1.935 A, and 1.161 A. This is an illustrative circuit, not
a measurement.*

**Experiment 7.1:** [Open the KVL and KCL experiment](../../../control-systems-lab/figure-labs/07.1-kvl-kcl/index.html) and vary the source and three resistances. Watch the junction current balance and both loop-voltage balances remain zero.

Under zero initial conditions, the Laplace-domain element relations are

$$
Z_R=R,
\qquad
Z_L=Ls,
\qquad
Z_C=\frac{1}{Cs}.
$$

An **impedance** is a ratio of a voltage transform to a current transform:
$Z(s)=V(s)/I(s)$. It has the unit of ohms, but it is not a fixed physical
resistance; it is an algebraic element law in the complex-frequency variable $s$.
The reciprocal $Y(s)=1/Z(s)$ is the **admittance**. The value of an impedance may
depend on $s$, and it can be complex.

> **What is admittance?** Admittance is the reciprocal of impedance:
>
> $$ Y(s)=\frac{1}{Z(s)}=\frac{I(s)}{V(s)}. $$
>
> It measures how readily a branch carries current for a given voltage at the
> complex frequency $s$. Its unit is the siemens (S), with $1\ \text{S}=1/\Omega$.
> For the three elements,
>
> $$ Y_R=\frac{1}{R},\qquad Y_L=\frac{1}{Ls},\qquad Y_C=Cs. $$
>
> Parallel admittances add, while series impedances add; mixed networks use the
> same reciprocal rules as resistive networks. A larger admittance means a larger
> current for a given voltage. Admittance is a property of the element's
> $s$-domain relation, not a material property such as conductivity, and it may be
> complex. At $s=0$, the capacitor admittance is zero (open circuit) and the
> inductor admittance is infinite (short circuit).

The resistor is unchanged: $v_R=Ri_R$ becomes $V_R=RI_R$, so $Z_R=R$. The storage
elements are different because their time-domain laws contain a derivative. For
the inductor,

$$
v_L=L\frac{di_L}{dt}
\quad\Longrightarrow\quad
V_L(s)=LsI_L(s)
\quad\Longrightarrow\quad
Z_L=\frac{V_L(s)}{I_L(s)}=Ls.
$$

For the capacitor,

$$
i_C=C\frac{dv_C}{dt}
\quad\Longrightarrow\quad
I_C(s)=CsV_C(s)
\quad\Longrightarrow\quad
Z_C=\frac{V_C(s)}{I_C(s)}=\frac{1}{Cs}.
$$

The factor $s$ is the derivative operator in the zero-initial-condition transform:

* Multiplying by $s$ represents **differentiation** in time
* Dividing by $s$ represents **integration** in time. 

The inductor voltage is proportional to the rate of change
of current, so its impedance contains $Ls$. The capacitor voltage is the
accumulated current, so its impedance contains $1/(Cs)$. In **admittance** form,
$Y_C=Cs$ and $Y_L=1/(Ls)$.

| Element | Time-domain law | Zero-initial $s$-domain law | Impedance |
|---|---|---|---|
| Resistor | $v_R=Ri_R$ | $V_R=RI_R$ | $R$ |
| Inductor | $v_L=L\,di_L/dt$ | $V_L=LsI_L$ | $Ls$ |
| Capacitor | $i_C=C\,dv_C/dt$ | $I_C=CsV_C$ | $1/(Cs)$ |

*Table 7.1 — Element laws and their Laplace impedances.*

These expressions give useful limiting checks. At $s=0$, the inductor impedance
$Ls$ is zero and the capacitor impedance $1/(Cs)$ becomes infinite; this is the
DC limit in which the inductor acts as a short and the capacitor as an open. For
large $|s|$, the inductor impedance grows and the capacitor impedance falls. The
limits describe the model, not every physical component at unlimited frequency.

The impedance relation assumes zero initial stored energy. If an inductor has a
nonzero initial current or a capacitor has a nonzero initial voltage, the
zero-initial element law is incomplete: the initial conditions contribute extra
source terms in the transformed network. This chapter derives transfer functions
under zero initial conditions and uses nonzero initial conditions only where
they are stated.

With those conditions, KVL and KCL apply to the transformed voltages and currents:
the signed loop voltages still sum to zero and the signed node currents still
sum to zero. Impedances combine like resistances—series impedances add, parallel
impedances combine by the reciprocal rule, and a voltage divider gives the
fraction of the input across one element. The circuit equations therefore become
algebraic equations in $s$, which is the preparation for the series-RLC transfer
function and the motor model. The resistive Figure 7.1 is the special case in
which every impedance is a real constant.

## A series RLC network

A resistor $R$, inductor $L$, and capacitor $C$ are in series. The input is
$v_{in}$; the output is the capacitor voltage $v_C$. KVL gives

$$
v_{in}=Ri+L\frac{di}{dt}+v_C.
$$

The capacitor current is

$$
i=C\frac{dv_C}{dt}.
$$

These two time-domain laws do not yet form a transfer function. Transform them
term by term under zero initial conditions. The input and capacitor voltage keep
their names, while the current becomes $I(s)$. The inductor term transforms by the
derivative rule:

$$
V_{in}(s)=R I(s)+L\left[sI(s)-i(0^{-})\right]+V_C(s).
$$

With $i(0^{-})=0$, this reduces to

$$
V_{in}(s)=R I(s)+LsI(s)+V_C(s).
$$

The capacitor law needs the same derivative rule. Since
$i=C\,dv_C/dt$,

$$
I(s)=C\left[sV_C(s)-v_C(0^{-})\right].
$$

With $v_C(0^{-})=0$,

$$
I(s)=CsV_C(s).
$$

Now substitute that current into the transformed KVL equation:

$$
\begin{aligned}
V_{in}(s)
&=R(CsV_C(s))+Ls(CsV_C(s))+V_C(s)\\
&=LCs^2V_C(s)+RCsV_C(s)+V_C(s)\\
&=(LCs^2+RCs+1)V_C(s).
\end{aligned}
$$

Dividing by the input transform gives the transfer function:

$$
\frac{V_C(s)}{V_{in}(s)}
=\frac{1}{LCs^2+RCs+1}.
$$

The impedance divider gives the same result through the element impedances. With
$Z_R=R$, $Z_L=Ls$, and $Z_C=1/(Cs)$,

$$
\frac{V_C(s)}{V_{in}(s)}
=\frac{Z_C}{Z_R+Z_L+Z_C}
=\frac{1/(Cs)}{R+Ls+1/(Cs)}
=\frac{1}{LCs^2+RCs+1}.
$$

Multiplying the last complex fraction by $Cs$ produces the denominator
$LCs^2+RCs+1$. In the time domain, eliminating the current first would give the
second-order equation

$$
LC\frac{d^2v_C}{dt^2}+RC\frac{dv_C}{dt}+v_C=v_{in},
$$

and transforming that equation term by term gives the same transform. The
denominator has two storage terms: $L$ and $C$. The resistance $R$ appears
through the $s$ term. With a step input, the final capacitor voltage is the DC
value at $s=0$, which is 1 times the input; the full time response is a
second-order curve.

[![A series RLC circuit with input voltage, resistor, inductor, and capacitor, and the capacitor voltage response.](figures/series-rlc-network.svg)](../../../control-systems-lab/figure-labs/07.2-series-rlc-network/index.html)

*Figure 7.2. A series RLC network with the capacitor voltage as output. The
default is $R=2\ \Omega$, $L=0.5\ \text{H}$, $C=0.01\ \text{F}$, and a 1 V step;
the transfer function is $1/(0.005s^2+0.02s+1)$. The curve is a finite-step
illustration, not a measurement.*

**Experiment 7.2:** [Open the series-RLC experiment](../../../control-systems-lab/figure-labs/07.2-series-rlc-network/index.html) and vary resistance, inductance, and capacitance. Watch the capacitor voltage and compare the final value with the transfer function.

## From voltage to torque and speed

A DC motor has an electrical port and a mechanical port. The electrical port sees
the applied voltage, resistance, inductance, and back emf. The mechanical port
sees torque, inertia, friction, load torque, and speed. The two ports are coupled
by two constants:

- $K_t$: electromagnetic torque per unit current, in N·m/A;
- $K_e$: back emf per unit angular speed, in V·s/rad.

Their signs follow the chosen positive current and speed. With the current
entering the positive voltage terminal and positive speed in the direction of
positive torque, the back emf opposes the applied voltage and the electromagnetic
torque drives the positive mechanical motion.

The electrical equation is

$$
L\frac{di}{dt}+Ri+K_e\omega=v.
$$

The mechanical equation is

$$
J\frac{d\omega}{dt}+b\omega=K_t i-T_L,
$$

where $J$ is the shaft and load inertia, $b$ is viscous friction, and $T_L$ is an
opposing load torque. In SI units, $K_t$ and $K_e$ are numerically equal for an
ideal motor, but the chapter keeps both symbols because their units and roles
differ.

## Motor transfer functions

Take the Laplace transform under zero initial conditions:

$$
(Ls+R)I(s)+K_e\Omega(s)=V(s),
$$

$$
(Js+b)\Omega(s)=K_tI(s)-T_L(s).
$$

Eliminating $I(s)$ gives the common denominator

$$
D(s)=(Ls+R)(Js+b)+K_tK_e.
$$

The voltage-to-speed transfer function is

$$
\frac{\Omega(s)}{V(s)}=\frac{K_t}{D(s)},
$$

and the load-torque-to-speed transfer function is

$$
\frac{\Omega(s)}{T_L(s)}
=-\frac{Ls+R}{D(s)}.
$$

The load torque enters with a negative sign: a positive opposing load reduces the
speed. The inductance $L$ appears in the numerator of the load transfer function,
while it enters the voltage path through the denominator.

[![A DC motor schematic with applied voltage, resistance, inductance, back emf, current, torque, inertia, damping, load torque, speed, and a tachometer, beside the speed step response.](figures/dc-motor.svg)](../../../control-systems-lab/figure-labs/07.3-dc-motor/index.html)

*Figure 7.3. A DC motor with electrical and mechanical ports. The default is
$R=2\ \Omega$, $L=0.5\ \text{H}$, $J=0.02\ \text{kg·m}^2$,
$b=0.02\ \text{N·m·s/rad}$, $K_t=0.1\ \text{N·m/A}$,
$K_e=0.1\ \text{V·s/rad}$, and a 12 V step. The denominator is
$0.01s^2+0.05s+0.05$; the steady speed is 24 rad/s. The curve is a finite-step
illustration, not a measurement.*

**Experiment 7.3:** [Open the DC-motor experiment](../../../control-systems-lab/figure-labs/07.3-dc-motor/index.html) and vary resistance, inductance, inertia, friction, voltage, and load torque. Compare the speed response and the steady-speed prediction.

## Electrical and mechanical time constants

Two storage-and-loss pairs have separate scales:

$$
\tau_e=\frac{L}{R},
\qquad
\tau_m=\frac{J}{b}.
$$

For the default motor, $\tau_e=0.5/2=0.25\ \text{s}$ and
$\tau_m=0.02/0.02=1.0\ \text{s}$. They are different quantities: $\tau_e$ belongs
to the electrical current path, while $\tau_m$ belongs to the mechanical speed
path.

The motor's actual transfer function is coupled, so neither time constant alone
describes the complete response. Back emf and electromagnetic torque join the two
paths, and the denominator $D(s)$ contains both. The separate time constants are
useful for comparing the electrical and mechanical scales; they are not
interchangeable and do not replace the full transfer function. The chapter does
not develop 63.2% or 95% landmarks; those belong to Chapter 12.

## Load torque and steady speed

At steady state, the derivatives are zero. The equations become

$$
Ri+K_e\omega=v,
\qquad
K_ti-T_L=b\omega.
$$

Solving for speed gives

$$
\omega_{ss}=\frac{K_t v-RT_L}{Rb+K_tK_e}.
$$

A positive load torque lowers the steady speed. Inductance and inertia do not
appear in this final expression because their derivatives are zero at steady
state, but they change how the speed gets there. With the default values and
$v=12\ \text{V}$, $T_L=0$,

$$
\omega_{ss}=\frac{(0.1)(12)}{(2)(0.02)+(0.1)(0.1)}
=\frac{1.2}{0.05}=24\ \text{rad/s}.
$$

## Measurement transfer functions

A measurement converts a physical quantity into a signal with its own gain and
units. A tachometer can give

$$
v_{tach}=K_s\omega,
$$

where $K_s$ is in V·s/rad. For the default motor and
$K_s=0.2\ \text{V·s/rad}$, the steady tachometer voltage is
$0.2(24)=4.8\ \text{V}$.

A current shunt gives

$$
v_{shunt}=R_si,
$$

where $R_s$ is the shunt resistance. The shunt relation is algebraic, but a real
shunt can change the circuit slightly through its resistance and power loss. The
chapter treats the measurement as ideal for the transfer function.

A **design decision** is to choose a measurement gain so a specified full-scale
speed or current maps to a chosen output range. For example, mapping the 24 rad/s
default speed to 5 V would require $K_s=5/24\approx0.208\ \text{V·s/rad}$.
Changing the gain changes the readout scaling, not the motor's physical speed.

## Energy and limits

The motor converts electrical power into mechanical power and heat. In an ideal
model, the electromagnetic coupling relates electrical and mechanical power; the
resistive, inductive, inertial, and frictional terms account for storage and loss.
The detailed energy balance is not needed to derive the transfer functions, but
it explains why the two ports must be treated together.

The model assumes a linear magnetic circuit, constant parameters, ideal torque
and back-emf constants, viscous friction, and a load torque applied as a step at
the chosen time. It does not include magnetic saturation, commutation ripple,
thermal drift, backlash, sensor noise, actuator limits, or a controller. A real
motor's final speed can also change as its windings heat and its resistance rises.

## Applied work: the electromechanical dossier

For both the RLC network and the DC motor, produce a dossier with:

1. the schematic and sign conventions;
2. the KVL/KCL or electrical/mechanical equations;
3. the zero-initial-condition transfer function or transfer functions;
4. the parameters, units, and denominator;
5. the electrical and mechanical time constants, where applicable;
6. the steady output prediction;
7. the measurement relation and its scaling;
8. a direct finite-step simulation using the same equations;
9. a comparison of the prediction and simulation; and
10. one condition under which the model would fail.

For the RLC default, the final capacitor voltage is 1 V. For the motor default,
the unloaded steady speed is 24 rad/s and the tachometer output is 4.8 V. Set the
load torque to a small positive value and compare the lower steady speed with
the simulation.

## Working with an AI mentor

The figure experiments run offline and need no AI. Try this prompt:

> **Mentor prompt (optional).** I will explain a DC motor model with resistance, inductance, inertia, friction, back emf, torque constant, and load torque. Ask me one question at a time about a missing term, a sign, a unit, or a time constant. Do not solve the equations for me or propose a controller. After at most five questions, list the assumptions I have not justified and wait for me to revise the model.

Redact personal, commercial, and site information before sharing anything.

Test the AI's questions and statements against the equations, the transfer
functions, the units, the steady-state calculation, and the simulation.

> **Audit the AI (Part II).** This is a constructed AI-style explanation, not a live quotation: *“At steady speed the back emf is zero. Inductance sets the final speed. A positive load torque raises the steady speed. The electrical and mechanical time constants, L/R and J/b, are interchangeable. A tachometer reading needs no transfer relation.”*

Test each claim. What is the back emf at steady speed? Does inductance affect the
steady speed or the transient? What sign does load torque have? Do the two time
constants describe the same path? What is the tachometer's input-output relation?
Which claims are confident but unsupported?

No-AI route: derive the equations, calculate the steady speed, check the units,
and compare with the simulation. Record any AI assistance and what you verified.

## Summary

- KVL and KCL give circuit equations; under zero initial conditions,
  $Z_R=R$, $Z_L=Ls$, and $Z_C=1/(Cs)$ turn them into algebraic relations.
- The series RLC network has
  $V_C/V_{in}=1/(LCs^2+RCs+1)$; it has two storage elements and no finite zero.
- A DC motor couples an electrical current path to a mechanical speed path through
  $K_t$ and $K_e$. Its equations are
  $L\,di/dt+Ri+K_e\omega=v$ and
  $J\,d\omega/dt+b\omega=K_ti-T_L$.
- The motor denominator is $D(s)=(Ls+R)(Js+b)+K_tK_e$. The voltage-to-speed
  transfer function is $K_t/D(s)$; the load-to-speed transfer function is
  $-(Ls+R)/D(s)$.
- The separate time constants are $\tau_e=L/R$ and $\tau_m=J/b$. They describe
  different paths; the coupled response requires the full model.
- Steady speed is $(K_tv-RT_L)/(Rb+K_tK_e)$. Load torque lowers it; inductance and
  inertia affect the approach, not the final value at zero derivatives.
- Measurement gains, such as tachometer and shunt relations, have their own units
  and scaling. The model is an ideal lumped LTI approximation; real motors add
  thermal, magnetic, commutation, and sensor effects.

## Exercises

Work through these before using [`answers.md`](answers.md).

1. **Circuit laws.** A resistor $R$ and capacitor $C$ are in series with input
   voltage $v_{in}$ and output across the capacitor. Use KVL and the capacitor
   relation to derive $V_C/V_{in}$.
2. **RLC transfer function.** From $v_{in}=Ri+L\,di/dt+v_C$ and
   $i=C\,dv_C/dt$, derive $V_C/V_{in}$. Identify the two storage terms and the
   final voltage for a 1 V step.
3. **Motor equations.** Write the electrical and mechanical equations of a DC
   motor. State the direction of back emf, electromagnetic torque, speed, and load
   torque under the sign convention used in the chapter.
4. **Motor transfer functions.** Eliminate current to obtain $\Omega/V$ and
   $\Omega/T_L$. Give the denominator and the steady-speed expression.
5. **Time constants.** For $L=0.5\ \text{H}$, $R=2\ \Omega$, $J=0.02\ \text{kg·m}^2$,
   and $b=0.02\ \text{N·m·s/rad}$, compute $L/R$ and $J/b$. Explain why they are
   not interchangeable.
6. **Load torque.** For the default motor, compute the steady speed for
   $v=12\ \text{V}$ and $T_L=0$ and for $T_L=0.1\ \text{N·m}$. Which speed is
   lower, and why? Does inductance appear in either final value?
7. **Measurement design.** Choose a tachometer gain so the 24 rad/s default speed
   produces 5 V. State the units and check the voltage at 12 rad/s. Choose a shunt
   resistance for a current range if a 1 V full-scale current signal is required.
8. **Diagnose the claim.** Use the constructed Audit the AI statement. Correct
   the back-emf, inductance, load-torque, time-constant, and tachometer claims.
   Which errors would produce the wrong steady speed?
9. **Applied dossier.** Complete the RLC and motor dossiers from the applied task.
   Compare the steady predictions with simulation, state one assumption and one
   failure condition, and choose one safe everyday electrical or motor system to
   observe. Identify its input, output, and a measurement relation; do not open
   the equipment or defeat a guard.

## Sources

The circuit laws, Laplace impedance, RLC, DC-motor, back-emf, torque-constant, and
measurement notation are informed by Nise, *Control Systems Engineering*, sections
2.4 and 2.7–2.8; Ogata, *Modern Control Engineering*, chapter 3; Dorf and Bishop,
*Modern Control Systems*, section 2.2; Burns, *Advanced Control Engineering*,
section 2.5; and Sundaram's ECE 380 notes, section 6.1. The RLC and motor examples,
figures, labs, exercises, and constructed AI audit are original. No source figure,
table, wording, or exercise is copied.
