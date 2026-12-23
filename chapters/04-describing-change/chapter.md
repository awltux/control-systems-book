# 4. Describing Change

*Pilot draft — not yet independently reviewed or reader-tested.*

**Core · Prerequisites:** Chapters 1–3.

## The tank that rises, then slows

A greenhouse pump supplies a water tank. The tank has cross-sectional area
$A=2.0\ \text{m}^2$ and an initial level $h_0=0.10\ \text{m}$. The pump adds
$q_{in}=8\ \text{L/s}$. Water leaves through a leak whose flow rises with the
level. In the model used here,

$$
q_{out}=k h,
\qquad k=0.020\ \text{m}^2/\text{s}.
$$

At the opening instant $q_{out}=2\ \text{L/s}$. The net inflow is therefore
$6\ \text{L/s}$, and the level rises at $3\ \text{mm/s}$. If the pump keeps
running, the leak grows. At $h=0.40\ \text{m}$ the leak would be $8\ \text{L/s}$,
equal to the pump flow. The net inflow would then be zero and the level would no
longer rise.

The pump has not been switched off, yet the rate approaches zero. Why? How can a
rate be computed without already knowing calculus? What does “equilibrium” mean,
and how can a model be checked against a simulation before it is used for a
design?

[![Tank balance and default response: a tank with area A, level h, inflow q in, and leak q out equal to k h, beside a level-versus-time curve that rises at first and approaches 0.40 metres.](figures/tank-balance.svg)](../../../control-systems-lab/figure-labs/04.1-tank-balance/index.html)

*Figure 4.1. A tank with cross-section $A$, level $h$, inflow $q_{in}$, and linear
leak $q_{out}=k h$. The right panel is the illustrative default response for
$A=2.0\ \text{m}^2$, $q_{in}=8\ \text{L/s}$, $k=0.020\ \text{m}^2/\text{s}$, and
$h_0=0.10\ \text{m}$. The rate falls as the leak grows; the level approaches
$0.40\ \text{m}$. The dashed horizontal line is equilibrium and the dashed
tangent is at the marker at $t=0$. The curve is a model output, not a
measurement.*

**Experiment 4.1:** [Open the tank-balance experiment](../../../control-systems-lab/figure-labs/04.1-tank-balance/index.html) and vary the inflow, leak, tank area, and initial level. Watch the level curve and the rate at the time marker.

This chapter builds the model in the order a problem demands it: identify what is
stored, read a rate, accumulate a rate, write a balance, and test the balance with
a finite step. It does not yet solve the balance equation in closed form. Chapter
5 turns balances into transfer functions, and Chapter 12 later names the
first-order time constant. The task here is to describe change honestly before
using a shortcut.

## Variables, parameters, state, input, and output

A **variable** is a quantity that may change during a run. The tank level $h$,
the leak flow $q_{out}$, and the heater temperature $T$ are variables.

A **parameter** is a quantity held fixed during a particular run but changeable
between runs. The tank area $A$ and leak coefficient $k$ are parameters. So are
the heater's thermal mass $C$, loss coefficient $k$, and ambient temperature
$T_{amb}$. Changing a parameter is a modelling choice; it is not the same as
observing the system change.

The **state** is the stored quantity whose present value, together with future
inputs, determines the future. For the tank the state is $h$: the amount stored
is $A h$, and the leak depends on that level. For the heater it is a temperature;
it is convenient to write the state as the temperature difference
$\theta=T-T_{amb}$.

The **input** is a quantity supplied from outside the model boundary. The tank
input is $q_{in}$; the heater input is the electrical heater power $P$. The
**output** is the quantity we choose to report or measure. The tank output is
$h$; the heater output is the absolute temperature $T$.

These assignments are modelling choices. A real tank has spatial variations in
level, and a real greenhouse has spatial variations in temperature. The one-state
model treats each as well mixed or lumped. The parameter list is part of the
model's scope, not a claim that the real world has only these quantities.

| Model | State | Input | Output | Parameters |
|---|---|---|---|---|
| Tank | level $h$ (m) | pump flow $q_{in}$ (m³/s) | level $h$ (m) | area $A$ (m²), leak $k$ (m²/s) |
| Heater | temperature difference $\theta$ (°C) | heater power $P$ (W) | temperature $T$ (°C) | thermal mass $C$ (J/°C), loss $k$ (W/°C), ambient $T_{amb}$ (°C) |

The heater output $T$ is not the same variable as the state $\theta$: the output
adds the ambient offset, $T=T_{amb}+\theta$. That distinction will matter for
linearity and superposition later in the chapter.

## A rate is a slope

The **rate of change** of a quantity is how fast it is changing at an instant. On
a graph of level against time, it is the slope of the curve. Its units are the
units of the quantity divided by time: metres per second for a level, degrees
Celsius per second for a temperature.

The word “rate” is not a synonym for “amount.” A tank can hold a large amount of
water and still have a small rate of change, or hold a small amount and have a
large rate. The pump's $8\ \text{L/s}$ is a flow—an amount per second—whereas the
level's $3\ \text{mm/s}$ is the rate at which the level rises. Both are rates of
some quantity, but they are not interchangeable.

Table 4.1 gives illustrative model values for the default tank. The last column
is the average rate over the preceding interval.

| Time $t$ (s) | Level $h$ (m) | Average rate over the interval (mm/s) |
|---:|---:|---:|
| 0 | 0.100 | — |
| 30 | 0.178 | 2.59 |
| 60 | 0.235 | 1.92 |
| 90 | 0.278 | 1.42 |
| 120 | 0.310 | 1.05 |
| 180 | 0.350 | 0.68 |
| 300 | 0.385 | 0.29 |

**Table 4.1.** Illustrative values from the tank model, rounded for display. The
average rate falls as the level rises and the leak grows.

The first average rate, from $t=0$ to $t=30\ \text{s}$, is

$$
\frac{0.178-0.100}{30}
=0.0026\ \text{m/s}
=2.6\ \text{mm/s}.
$$

It is lower than the initial $3.0\ \text{mm/s}$ because the rate is falling during
the interval. An average over an interval is not the slope at every instant.
The slope at an instant is the value the average approaches as the interval
becomes small. We use the notation

$$
\frac{dh}{dt}
$$

to mean that instantaneous rate. Here it is a label for a slope, not a new
arithmetic operation. You do not need a rule for differentiating functions to
read its sign or its units. A positive rate means the level is rising; a
negative rate means it is falling; zero means it is not changing at that instant.

![Two small h-versus-time graphs. The left graph rises, with a tangent at the marked point showing dh/dt greater than zero; the right graph falls, with a tangent at the marked point showing dh/dt less than zero.](figures/dhdt-sign-banner.svg)

*The sign of dh/dt.* At the marked instant the slope is positive on the left
(the level is rising) and negative on the right (the level is falling). The
dashed line is the tangent; its slope is the rate. The same sign reading applies
to temperature rate and to any state.

The same reading applies to the heater. Its initial rate is the slope of
$T$ against time at $t=0$. The hardware's power is $P$ in watts, while the
temperature rate is in degrees Celsius per second. A watt is a joule per second,
so the thermal mass is needed to connect them.

## Accumulation is the area under a net-rate graph

A rate tells us how fast something is happening; an area under a rate graph tells
us how much happened over an interval. For the tank, let

$$
q_{net}=q_{in}-q_{out}
$$

be the net flow into the tank in cubic metres per second. Over a small interval
$\Delta t$, the volume added is approximately

$$
\Delta V \approx q_{net}\Delta t.
$$

The product is the area of a rectangle whose height is the net flow and whose
width is the time interval. Over a longer interval, the total volume is
approximately the area under the graph of $q_{net}$ against time. Since the tank
has constant cross-section $A$, the level change is

$$
\Delta h \approx \frac{\Delta V}{A}.
$$

![Two small q-net-versus-time graphs. On the left a positive net flow is a rectangle above zero, with height q-net and width delta t; on the right a negative net flow is a rectangle below zero, with the same height and width construction.](figures/accumulation-rectangle-banner.svg)

*Accumulation as area.* The net flow is the rectangle height and the time
interval is its width. The shaded area is labelled $\Delta V$ and is
approximately the volume added when $q_{net}$ is positive (left) or removed
when it is negative (right). The approximation treats the net flow as nearly
constant over the interval.

> **Integration aside.** This is also an integration formula: in calculus
> notation, $dV=q_{net}\,dt$ accumulates to
> $\Delta V=\int_{t_1}^{t_2}q_{net}\,dt$. For a small interval with nearly
> constant $q_{net}$, the integral is the rectangle $q_{net}\Delta t$ shown
> above. You do not need to evaluate an integral to use the rectangle, sign, or
> units in this chapter.

The sign matters. If $q_{in}>q_{out}$, the area is positive and the level rises.
If $q_{out}>q_{in}$, the area is negative and the level falls. At equilibrium,
$q_{net}=0$: the pump and leak may both be carrying water, but the level is not
changing.

For the default tank, the graph of $q_{net}$ starts at $6\ \text{L/s}$ and falls
to zero as the level approaches $0.40\ \text{m}$. The early area is large and the
later area is small. That is why the level rises quickly at first and then more
slowly. The same statement is true for the heater: the net power into the thermal
mass is the area under the net-power graph, divided by $C$, that produces the
temperature change.

## From a word balance to an equation

A **balance** states that what is stored is increased by what enters and decreased
by what leaves. In words, for the tank:

> rate of change of stored volume = inflow − leak flow.

The stored volume at a point in time is $Ah$. The rate of change of stored volume is $A\frac{dh}{dt}$
The inflow is $q_{in}$. 
The leak flow is $q_{out}=kh$.
Therefore

$$
A\frac{dh}{dt}=q_{in}-kh.
$$

This is a **first-order balance**: there is one stored quantity, one rate, and one
input. It is also called a differential equation because it relates a rate of
change to the present values. The chapter does not need a general method for
solving it. It needs the balance to state the correct quantities, signs, and units
so that a simulation or a design calculation can be checked.

Check the units by treating $dh/dt$ as a level divided by a time:

$$
\left[A\frac{dh}{dt}\right]
= \text{m}^2\cdot \frac{\text{m}}{\text{s}}
= \frac{\text{m}^3}{\text{s}},
$$

and

$$
[kh]=\frac{\text{m}^2}{\text{s}}\cdot\text{m}
=\frac{\text{m}^3}{\text{s}}.
$$

Both sides have units of volume per time. This check would have caught a missing
area, a leak coefficient with the wrong units, or a term added rather than
subtracted.

The sign of the leak term is negative because the leak removes stored volume. If
the leak were written with a plus sign, the model would say that a larger leak
increases the tank faster. That is not a convention to be chosen for convenience;
it follows from the word balance.

> ** Model Simplification ** The choice $q_{out}=kh$ is itself a model. A real hole 
> or valve often has a flow that grows roughly with the square root of level rather 
> than linearly with it. The linear relation is a local approximation over a limited
> range. It is useful for this first balance because it is simple, has honest units, and permits a
> checkable equilibrium. Its limited range is part of the model's scope, not a
> detail to forget.

## Equilibrium and initial condition

The **equilibrium** is the state at which the net rate $(A\frac{dh}{dt})$ would be zero. For the tank,

$$
q_{in}=k h^*,
\qquad
h^*=\frac{q_{in}}{k}.
$$

For $q_{in}=8\ \text{L/s}=0.008\ \text{m}^3/\text{s}$ and
$k=0.020\ \text{m}^2/\text{s}$,

$$
h^*=\frac{0.008}{0.020}=0.40\ \text{m}.
$$

At that level the pump supplies $8\ \text{L/s}$ and the leak removes $8\ \text{L/s}$.
The pump is still running and the leak is still flowing. Equilibrium means zero
**net** rate, not zero flow. This is one of the most common misreadings of a
balance equation.

The **initial condition** is a separate fact: where the run starts. For the default
run, $h_0=0.10\ \text{m}$, below the equilibrium. Since $q_{in}>q_{out}$ at that
level, the initial rate is positive. If the tank started at $h_0=0.50\ \text{m}$,
above equilibrium, the leak would exceed the pump and the rate would be negative.
If it started at $h_0=0.40\ \text{m}$, the initial rate would be zero.

The level therefore approaches $0.40\ \text{m}$ from below in the default run. It
approaches that level rather than jumping to it, and no finite instant is promised
at which the rate becomes exactly zero. A model can tell us the direction and the
equilibrium without yet giving a closed-form time. Chapter 12 later provides the
time constant and the exponential response.

## The heater is a second storage

The same reasoning applies to a lumped thermal mass. Let $T$ be the temperature of
a zone, $T_{amb}$ the ambient temperature, $C$ its thermal capacity in
$\text{J}/^\circ\text{C}$, $P$ the heater power in watts, and $k$ the loss
coefficient in $\text{W}/^\circ\text{C}$. A word balance is

> rate of change of stored thermal energy = heater power − heat loss to ambient.

The heat loss is approximately $k(T-T_{amb})$. Thus

$$
C\frac{dT}{dt}=P-k(T-T_{amb}).
$$

Let the temperature difference above ambient be

$$
\theta=T-T_{amb}.
$$

Then $\theta$ has the same units as $T$, and $d\theta/dt=dT/dt$ because the
ambient temperature is a fixed parameter during the run. The balance becomes

$$
C\frac{d\theta}{dt}=P-k\theta.
$$

This is the same one-storage structure as the tank: a capacity multiplies the
rate, an input supplies the stored quantity, and a loss proportional to the state
removes it. The equilibrium is

$$
\theta^*=\frac{P}{k},
\qquad
T^*=T_{amb}+\frac{P}{k}.
$$

For the default example $C=20\,000\ \text{J}/^\circ\text{C}$, $P=2000\ \text{W}$,
$k=100\ \text{W}/^\circ\text{C}$, $T_{amb}=10\ ^\circ\text{C}$, and
$T_0=15\ ^\circ\text{C}$:

- $\theta_0=15-10=5\ ^\circ\text{C}$;
- initial loss $=100\times5=500\ \text{W}$;
- initial net power $=2000-500=1500\ \text{W}$;
- initial rate $=1500/20\,000=0.075\ ^\circ\text{C}/\text{s}$;
- $\theta^*=2000/100=20\ ^\circ\text{C}$;
- $T^*=10+20=30\ ^\circ\text{C}$.

[![Heater balance and default response: a thermal mass with heater power P and loss to ambient, beside a temperature-versus-time curve rising toward 30 degrees Celsius above a 10 degree ambient.](figures/heater-balance.svg)](../../../control-systems-lab/figure-labs/04.2-heater-balance/index.html)

*Figure 4.2. A lumped thermal mass $C$ with heater power $P$, ambient
$T_{amb}$, and loss $k(T-T_{amb})$. The right panel is the illustrative default
response for $C=20\,000\ \text{J}/^\circ\text{C}$, $P=2000\ \text{W}$,
$k=100\ \text{W}/^\circ\text{C}$, $T_{amb}=10\ ^\circ\text{C}$, and
$T_0=15\ ^\circ\text{C}$. The heater is on, but the temperature approaches
$30\ ^\circ\text{C}$ because the loss grows. The dashed horizontal lines mark
ambient and equilibrium; the dashed tangent is at the marker at $t=0$.*

**Experiment 4.2:** [Open the heater-balance experiment](../../../control-systems-lab/figure-labs/04.2-heater-balance/index.html) and vary the heater power, loss coefficient, thermal mass, and initial temperature. The temperature panel has an ambient line and a time marker.

If $P=0$, the equilibrium is $\theta^*=0$ and $T^*=T_{amb}$. The heater can be
off and the zone can still approach the ambient temperature. The balance does not
say that the zone is “at rest” in the sense of having no heat flow; it says that
the net power is zero.

## Units, signs, and a one-step check

A model that is dimensionally consistent can still have a sign error. Check both:
units first, then the direction of each term. For the heater, the energy balance
has units

$$
\left[C\frac{dT}{dt}\right]
= \frac{\text{J}}{^\circ\text{C}}\cdot\frac{^\circ\text{C}}{\text{s}}
= \frac{\text{J}}{\text{s}}
= \text{W},
$$

while $P$ is in watts and $k(T-T_{amb})$ is
$(\text{W}/^\circ\text{C})(^\circ\text{C})=\text{W}$. The sign of the loss is
negative because the zone loses energy when it is warmer than ambient.

A finite step is a direct numerical test. Replace the instantaneous rate by a
short interval:

$$
h_{next}\approx h+\Delta t\,\frac{q_{in}-kh}{A},
$$

and

$$
\theta_{next}\approx\theta+\Delta t\,\frac{P-k\theta}{C}.
$$

These are **finite-step** predictions. They are not the exact solution; the
shorter the step, the smaller the local error, but no finite step is exact. The
two figure experiments use a fixed $0.5\ \text{s}$ step and a fixed time window so
that the visual comparison is stable. The step is shown in the labs' methods, not
hidden as a claim of exactness.

For the default tank, the first one-second step predicts

$$
h(1)\approx0.10+1\cdot\frac{0.008-0.020(0.10)}{2.0}
=0.103\ \text{m}.
$$

The leak at $0.103\ \text{m}$ is $0.00206\ \text{m}^3/\text{s}$, so the next rate
is slightly smaller than $3\ \text{mm/s}$. For the default heater,

$$
\theta(1)\approx5+1\cdot\frac{2000-100(5)}{20\,000}
=5.075\ ^\circ\text{C}.
$$

The temperature at one second is therefore about $15.075\ ^\circ\text{C}$. These
checks use the same signs and units as the equations; a sign error would make the
prediction move in the wrong direction.

## Linear models and superposition

A model is **linear** when the change it predicts scales with the size of the
input change and when the response to two summed input changes is the sum of the
two responses. Equivalently, doubling every input change doubles every output
change. This is a property of the model, not a fact about the real tank or
greenhouse.

The tank equation

$$
A\frac{dh}{dt}=q_{in}-kh
$$

is linear in $h$ and $q_{in}$: there is no constant term and no product such as
$h^2$. If the pump flow is doubled, the equilibrium level doubles for this model.
If two inflow changes are applied, their equilibrium changes add.

The heater equation is linear in the **deviation** $\theta$ and in $P$:

$$
C\frac{d\theta}{dt}=P-k\theta.
$$

It is not linear in the absolute temperature $T$ when the ambient temperature is a
fixed nonzero offset. The relation is

$$
T=T_{amb}+\theta.
$$

Doubling the heater power doubles the equilibrium rise above ambient,
$\theta^*=P/k$, but it does not double the absolute temperature. With
$T_{amb}=10\ ^\circ\text{C}$ and $P=2000\ \text{W}$, $T^*=30\ ^\circ\text{C}$;
doubling the power to $4000\ \text{W}$ gives $T^*=50\ ^\circ\text{C}$, not
$60\ ^\circ\text{C}$. Superposition applies to changes measured from the same
equilibrium, not to the absolute offsets.

A real leak with a square-root relation,

$$
q_{out}=c\sqrt{h},
$$

is nonlinear. Its equilibrium is

$$
h^*=\left(\frac{q_{in}}{c}\right)^2.
$$

Doubling the inflow quadruples the equilibrium level, so the response is not
proportional. The linear tank model is an approximation around an operating range;
the remainder of the book treats nonlinear models and linearisation deliberately.
Do not use superposition on the square-root model merely because the word
“equilibrium” still applies.

## Simulation as a test and the model's limits

The finite-step equations above can be repeated to generate the curves in
Figures 4.1 and 4.2. This is a **simulation**: a set of arithmetic steps based on
a model. It is not a measurement. Its value is that it makes the model's
predictions explicit enough to compare with the laws of the model, a lab, or later
measurements.

The simulations make these assumptions:

- the tank is well mixed and has constant cross-section;
- the leak is linear in level over the operating range;
- the tank does not overflow, evaporate, or exchange water through an unmodelled
  path;
- the heater and its load have one lumped thermal mass and uniform temperature;
- the loss is linear in the temperature difference from a constant ambient;
- the heater has no transport delay, saturation, or rate limit, and the sensor
  has no lag; and
- there is no noise, no unmodelled disturbance, and no closed-loop controller.

A real tank's leak and a real zone's heat loss are often nonlinear. A real heater
has finite power and a real sensor responds after a delay. A model can be useful
while those effects are small; it is not a licence to ignore them. Later chapters
add plant detail, linearisation, delay, saturation, noise, and feedback. For this
chapter, stating the assumptions is part of the result, not a disclaimer appended
after it.

## Worked examples: the tank and the heater

**Tank.** Use $A=2.0\ \text{m}^2$, $q_{in}=0.008\ \text{m}^3/\text{s}$,
$k=0.020\ \text{m}^2/\text{s}$, and $h_0=0.10\ \text{m}$.

1. The initial leak is $q_{out}=kh=0.020(0.10)=0.002\ \text{m}^3/\text{s}=2\ \text{L/s}$.
2. The initial net flow is $0.008-0.002=0.006\ \text{m}^3/\text{s}=6\ \text{L/s}$.
3. The initial rate is $0.006/2.0=0.003\ \text{m/s}=3\ \text{mm/s}$.
4. The equilibrium is $h^*=q_{in}/k=0.008/0.020=0.40\ \text{m}$.
5. Since $h_0<h^*$ and the leak is smaller than the pump at $h_0$, the level rises
   toward $0.40\ \text{m}$.
6. A one-second finite step from $h_0$ gives $h\approx0.103\ \text{m}$.

**Heater.** Use $C=20\,000\ \text{J}/^\circ\text{C}$, $P=2000\ \text{W}$,
$k=100\ \text{W}/^\circ\text{C}$, $T_{amb}=10\ ^\circ\text{C}$, and
$T_0=15\ ^\circ\text{C}$.

1. $\theta_0=T_0-T_{amb}=5\ ^\circ\text{C}$.
2. Initial loss $=k\theta_0=500\ \text{W}$; net power $=1500\ \text{W}$.
3. Initial rate $=1500/20\,000=0.075\ ^\circ\text{C}/\text{s}$.
4. $\theta^*=P/k=20\ ^\circ\text{C}$; $T^*=T_{amb}+\theta^*=30\ ^\circ\text{C}$.
5. Since $\theta_0<\theta^*$, the temperature rises toward $30\ ^\circ\text{C}$.
6. A one-second finite step from $\theta_0$ gives $\theta\approx5.075\ ^\circ\text{C}$.

In both examples the rate is positive at the start and approaches zero as the
stored quantity approaches equilibrium. The signs follow from comparing the
input with the loss at the initial state. The equilibrium is a property of the
parameters and input; the initial condition determines the starting direction and
how far the run is from equilibrium.

## Applied work: two balance sheets

Produce a balance sheet for the tank and a second for the heater. Use the
following fields for each:

1. System boundary and what is stored.
2. State, input, output, and parameters, with units.
3. Word balance and symbol balance.
4. Sign convention for each stored and removed quantity.
5. Equilibrium expression and value for the chosen parameters.
6. Initial condition, initial rate, and direction of change.
7. One finite-step prediction, with the step size stated.
8. Assumptions and one condition under which the model would fail.
9. A comparison with the corresponding experiment, including whether the curve
   moves in the predicted direction and approaches the predicted equilibrium.

The experiments are illustrative and do not supply measured tank or greenhouse
data. Use them to test the model's arithmetic and signs, not to claim that a real
installation has been validated. Do not choose a controller or a gain. This task
supplies the model-language component of the Part I project *The first loop*: it
explains how a recorded quantity changes between two records. The project itself
remains qualitative.

## Working with an AI mentor

The two figure experiments run offline and need no AI. The activity below can be
done on paper or with an AI assistant under the book's rules.

A useful use of an AI here is to ask for a physical explanation of each term, not
to ask for a finished solution. Try this prompt:

> **Mentor prompt (optional).** I will explain the terms in `A dh/dt = qin − k h` and `C dT/dt = P − k(T − Tamb)`. Ask me one question at a time about the physical meaning, state, input, output, signs, units, equilibrium, or linearity. Do not solve the equations for me and do not propose a controller. After at most five questions, list the unresolved assumptions and wait for me to revise my explanation.

Redact names, addresses, commercial details, and personal or site information
before sharing a description; use a constructed example if that is easier. Do not
send credentials or private data to an AI service.

Then verify each question against:

- the word balance and the signs of the input and loss;
- the units of each term and of the equilibrium expression;
- whether equilibrium means zero net flow or zero total flow;
- whether temperature is absolute or measured above ambient; and
- a prediction from the lab or a direct finite step.

An AI cannot see the tank, the heater, the installation, or the simulation. It can
only work from the description you provide. A confident statement about a leak's
linearity, a thermal mass, an ambient temperature, or a prediction is a claim to
check against the balance, a lab, or a measurement.

> **Audit the AI (Part I).** This is a constructed AI-style explanation, not a live quotation: *“The tank is at equilibrium, so both the pump and the leak must be off. The heater is linear, so doubling its power doubles the temperature. With a 10 °C ambient and 2 kW, it will settle at 60 °C.”*

Test this explanation against the chapter. At the default tank equilibrium, what
are the pump and leak doing? Is the heater linear in absolute temperature or only
in a temperature difference from ambient? What are the correct equilibrium
temperatures at 2 kW and 4 kW, and why is 60 °C wrong? Which statements are
confident but unsupported?

No-AI route: use the two-balance sheet and the equation checks from this chapter.
Check every quantity, unit, sign, equilibrium, and assumption. If another person
is available, ask them to predict the direction of change from your written
balance without looking at your conclusions. The differences will show which
assumptions your description leaves implicit.

If an AI helps, record what you asked, what it suggested, what you kept or
changed, and how you checked it. The point is not to reject every suggestion; it
is to keep responsibility for the equations and the evidence.

## Summary

- A variable changes during a run; a parameter is held fixed within a run. The
  state is the stored quantity that, with future inputs, determines the future.
- A rate is a slope with units of quantity per time. It is not an amount, and an
  average rate is not the same as an instantaneous rate.
- An accumulation is the area under a net-rate graph. For a constant cross-section
  or thermal mass, the level or temperature change is that area divided by the
  capacity.
- A balance translates “rate of stored quantity = input − loss” into an equation.
  Units and signs are part of the model and can be checked.
- Equilibrium means zero net rate. The tank still has an inflow and a leak; the
  heater can still be on. The initial condition is separate and determines the
  starting direction.
- The tank is linear in level and inflow for a linear leak. The heater is linear in
  temperature above ambient and heater power; absolute temperature has an ambient
  offset. Superposition applies to changes from equilibrium.
- A finite-step simulation is a numerical test of a model, not a measurement. Its
  assumptions—uniform storage, a linear loss, constant parameters, no delay or
  saturation, and no unmodelled paths—limit what it can claim.

Chapter 5 will turn these balance equations into transfer functions, and Chapter
12 will name the time constant and the exponential response. The modelling habit
established here is to write the balance, check its units and signs, find its
equilibrium, and test its predictions before trusting any formula.

## Exercises

Work through these before using [`answers.md`](answers.md).

1. **Classify the quantities.** For the tank and heater in this chapter, identify
   the state, the input, the output, and two parameters. Give each a unit. Explain
   why the tank area is a parameter rather than a state, and why the heater’s
   output differs from its temperature-difference state.
2. **Read a rate.** (a) Use Table 4.1 to estimate the average rate from
   $t=30\ \text{s}$ to $t=60\ \text{s}$, with units. (b) A net flow falls from
   $6\ \text{L/s}$ to $2\ \text{L/s}$ over $10\ \text{s}$. Estimate the volume
   added as the area of a trapezoid. For $A=2.0\ \text{m}^2$, what level change
   would that area produce? Check the units.
3. **Diagnose a balance.** A tank balance is written
   $A dh/dt = q_{in} + k h$. A heater balance is written
   $C dT/dt = P - kT$, with no ambient. Find the sign error and the missing offset.
   Write the corrected forms and check the units of each term.
4. **Write two balances.** (a) A tank has two inflows $q_A$ and $q_B$, one leak
   $q_{out}=kh$, and cross-section $A$. Write the word balance and symbol balance.
   (b) A heater supplies $P_1+P_2$ to a zone with loss $k(T-T_{amb})$. Write the
   balance in absolute temperature and in $\theta=T-T_{amb}$. State the units.
5. **Find equilibrium and direction.** (a) A tank has $q_{in}=10\ \text{L/s}$ and
   $k=0.025\ \text{m}^2/\text{s}$. Find $h^*$. If $h_0=0.10\ \text{m}$, which way
   does the level move? (b) A heater has $P=1500\ \text{W}$,
   $k=75\ \text{W}/^\circ\text{C}$, and $T_{amb}=10\ ^\circ\text{C}$. Find
   $T^*$. If $T_0=20\ ^\circ\text{C}$, which way does it move?
6. **Test linearity and superposition.** (a) For the default heater, find the
   equilibrium at $P=2000\ \text{W}$ and $P=4000\ \text{W}$ with
   $T_{amb}=10\ ^\circ\text{C}$ and $k=100\ \text{W}/^\circ\text{C}$. Is the
   absolute temperature doubled? Is the rise above ambient doubled? (b) A tank
   leak is $q_{out}=c\sqrt{h}$. If $q_{in}$ is doubled, what happens to $h^*$?
   Does this model support superposition?
7. **Choose a design value.** A tank has $A=2.0\ \text{m}^2$ and $q_{in}=6\ \text{L/s}$.
   Choose the leak coefficient $k$ so that the equilibrium level is
   $h^*=0.30\ \text{m}$. Check the units. State one thing that changing $A$ would
   affect and one thing it would not. Give one reason your real tank may not
   settle at exactly that level.
8. **Applied balance sheet.** Complete the two-balance sheet from the applied task
   for the tank and heater. Include the state, input, output, parameters, word and
   symbol balances, units, signs, equilibrium, initial rate and direction, one
   finite-step prediction, assumptions, and a comparison with the corresponding
   experiment. State which parts are model predictions, not measurements.
9. **Audit and explore.** (a) Correct each claim in the constructed Audit the AI
   quotation. (b) Choose one everyday storage or heating system you can observe
   safely—for example a bath, a battery charger, a refrigerator, or a room
   thermostat. Identify its stored quantity, input, loss, state, and one rate you
   could observe or estimate. Do not dismantle, modify, or bypass a safety
   function; observe or ask an adult if needed.

## Sources

The treatment of variables, parameters, state, input, output, equilibrium, and
linear systems is informed by Ogata, *Modern Control Engineering*, chapter 2.
The balance-equation framing and the first-order tank and thermal examples are
informed by Dorf and Bishop, *Modern Control Systems*, section 2.2; Burns,
*Advanced Control Engineering*, sections 2.2–2.3; and Sundaram’s ECE 380 notes,
chapter 1. The linear leak, lumped thermal mass, finite-step simulation, figures,
exercises, and constructed AI audit are original to this project. No source
figure, table, wording, or exercise is copied.
