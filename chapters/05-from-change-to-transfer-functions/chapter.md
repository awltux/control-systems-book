# 5. From Change to Transfer Functions

*Pilot draft — not yet independently reviewed or reader-tested.*

**Core · Prerequisite:** Chapter 4.

## Two systems with one shape

The tank from Chapter 4 obeys

$$
A\frac{dh}{dt}=q_{in}-kh.
$$

A series RC network with input voltage $v_{in}$ and output $v_C$ across the
capacitor obeys

$$
RC\frac{dv_C}{dt}+v_C=v_{in}.
$$

The two systems do not look alike. One stores water and one stores charge. Yet
each has one storage element, one path through which the stored quantity is lost
or returned, and one input. If both start from rest and receive a step, both
approach a new value along the same kind of curve: a fast initial change that
becomes slower as it approaches the final value.

Why do different physical systems produce the same response shape? Is there a
common language in which a balance becomes a transfer function, the response
speed is read from a pole, and an impulse or step response can be predicted
without solving a separate differential equation for every input?

This chapter builds that language. It introduces complex numbers for magnitude
and phase, the Laplace transform as a table-driven tool, and the transfer
function as the ratio of an output transform to an input transform for a linear
system starting from rest. It then uses the tank and RC network to connect the
algebra to a direct simulation.

[![A complex-plane formula map: a vector z = a + jb with dashed a and b projections, length |z|, phase phi, a right-angle square between z and the rotated jz, and reflected conjugate z-bar; a side key lists the rectangular, magnitude, phase, polar, rotation, conjugate, and product formulas.](figures/complex-plane.svg)](../../../control-systems-lab/figure-labs/05.1-complex-plane/index.html)

*Figure 5.1. A complex number as a vector. The horizontal axis is Re and the
vertical axis is Im. The dashed projections mark the real part $a$ and imaginary
part $b$; the vector length is $|z|$ and the arc is the phase $\phi$. The
formula map shows how the rectangular, magnitude, phase, polar, rotation, and
conjugate expressions use the same symbols. The example $z=3+2j$ has magnitude
$\sqrt{13}\approx3.61$ and phase about $33.7^\circ$. Multiplying by $j$ rotates
the vector by $90^\circ$ to $-2+3j$ without changing its magnitude; the small
square at the origin marks the right angle between $z$ and $jz$. The conjugate
is reflected across the real axis.*

**Experiment 5.1:** [Open the complex-plane experiment](../../../control-systems-lab/figure-labs/05.1-complex-plane/index.html) and vary the real and imaginary parts. Check the projections, magnitude, phase, quadrant, rotation by $j$, and conjugate reflection.

## Complex numbers and the complex plane

A **complex number** is a shorthand way to describe a point on a flat plane. The terminology used for the complex plane axis are real and imaginary:

$$
z=a+jb,
$$

where $a$ and $b$ are real numbers and $j$ (sometimes $i$ is used) satisfies

$$
j^2=-1.
$$

The number $a+jb$ is a point in a plane with real horizontal axis and imaginary
vertical axis. Its distance from the origin is the **magnitude**

$$
|z|=\sqrt{a^2+b^2},
$$

and the angle from the positive real axis is the **phase**

$$
\phi=\arg z.
$$

> Here **arg** is short for *argument*. The notation
> $\arg z$ means “the argument of $z$”: the angle from the positive Re axis to
> the vector, measured with counterclockwise as positive. It is a function
> value, not a product of the letters $a$, $r$, and $g$. For example,
> $\arg(3+2j)\approx33.7^\circ$.

The same number can be written in **polar form** as

$$
z=|z|(\cos\phi+j\sin\phi),
$$

or as the shorthand $z=|z|e^{j\phi}$. The two forms contain the same
information: rectangular form gives the horizontal and vertical components;
polar form gives the size and angle.

> **Why the shorthand works.** The polar form is
> $z=|z|(\cos\phi+j\sin\phi)$. For an angle $\phi$, Euler's formula gives
> $e^{j\phi}=\cos\phi+j\sin\phi$. The number $e^{j\phi}$ is the unit vector at
> angle $\phi$: magnitude 1 and phase $\phi$. Multiplying it by the positive
> real magnitude $|z|$ scales that vector to length $|z|$ without changing the
> angle. Hence $z=|z|(\cos\phi+j\sin\phi)=|z|e^{j\phi}$. The exponential form
> is compact notation for the same magnitude-and-phase pair, not an extra
> physical quantity in this chapter.

Multiplying by $j$,

$$
j(a+jb)=-b+ja,
$$

swaps the components and changes a sign. Geometrically it rotates the vector by
$90^\circ$ counterclockwise and leaves the magnitude unchanged. Two rotations,
multiplying by $j^2=-1$, reverse the vector. This is why the imaginary unit is
useful for describing rotation and phase, not merely as an algebraic curiosity.

The **conjugate** of $a+jb$ is $a-jb$; it reflects the point across the real
axis. The product $z\bar z=(a+jb)(a-jb)=a^2+b^2=|z|^2$ is real and positive
unless $z=0$. Division by a complex number multiplies numerator and denominator
by the conjugate of the denominator. Complex addition adds the real and
imaginary parts separately.

The phase is not unique: adding $360^\circ$ gives the same direction. This
chapter reports phase in the range $-180^\circ<\phi\le180^\circ$. The origin has
no direction, so its phase is undefined; the magnitude is zero.

The next section uses the **complex frequency** $s$, the independent variable of
the Laplace transform. Like any complex number, it has a real part and an
imaginary part:

$$
s=\sigma+j\omega.
$$

The name “complex frequency” refers to what $s$ describes. A value of $s$ labels
an exponential mode $e^{st}$. Using Euler's formula,

$$
e^{st}=e^{\sigma t}(\cos\omega t+j\sin\omega t).
$$

The real part $\sigma$ sets the exponential growth or decay: negative values
give a decaying envelope, positive values a growing one, and $\sigma=0$ keeps the
envelope constant. The imaginary part $\omega$ sets the rotation or oscillation:
$\omega=0$ gives a non-oscillating exponential, while a nonzero value describes a
rotating complex mode. A real pole has $\omega=0$; a conjugate pair of poles with
nonzero $\omega$ would produce an oscillatory contribution, a topic for later
chapters. In this chapter the tank and RC examples have real poles, so their
responses are decaying exponentials.

The letter $s$ is a variable, not a physical quantity to be measured directly.
When time is in seconds, $\sigma$ and $\omega$ have units of reciprocal seconds.

![A complex-frequency map. The left s-plane shows the point s = -0.2 + j2.0 with its sigma and omega projections and decay and growth half-planes. The right time plot shows the real and imaginary parts of the mode e to the st, with the decaying envelope e to the sigma t. The formula below relates e to the st, e to the sigma t, cosine omega t, j sine omega t, and time t.](figures/complex-frequency-map.svg)

*Complex-frequency map.* The real part $\sigma$ of $s$ sets the envelope
$e^{\sigma t}$; the imaginary part $\omega$ sets the rotation in
$\cos\omega t$ and $j\sin\omega t$. The right panel shows the two parts for the
illustrative $s=-0.2+j2.0$.

## The Laplace transform as a table

In the time domain, a model is a differential equation: finding a response means
differentiating, integrating, and carrying the initial conditions through the
calculation. For the linear, time-invariant models in this book, the Laplace
transform offers a simpler route. It changes the model from the time domain into
the **complex-frequency domain**, often called the $s$-domain. There,
differentiation becomes multiplication by $s$, integration becomes division by
$s$, and the balance equations become algebraic. The transformed model can be
combined and rearranged with ordinary algebra; a second table lookup returns the
result to time.

This chapter uses a table of standard transform pairs for that work. The table
supplies the results of the defining integral, so the calculation becomes
lookup plus algebra rather than a new round of differentiation and integration.
You do not need to evaluate the integral or know integration rules to use the
method here.

The Laplace transform maps a function of time $f(t)$ to a function of the
complex variable $s$:

$$
F(s)=\mathcal{L}\{f(t)\}
=\int_{0}^{\infty} f(t)e^{-st}\,dt.
$$

The integral is the definition; the table supplies the working results. The
table and the rules for combining entries are the tools used below.

| Time-domain signal $f(t)$ | Transform $F(s)$ | Meaning |
|---|---|---|
| impulse $\delta(t)$ | $1$ | an idealized instantaneous unit-area pulse |
| unit step $u(t)$ | $1/s$ | a signal that switches from 0 to 1 at $t=0$ |
| $e^{-at}u(t)$ | $1/(s+a)$ | a decaying exponential that starts at 1 |
| constant $K$ for $t\ge0$ | $K/s$ | a constant input or output |

**Linearity of the transform.** The transform is **linear**: if $a$ and $b$ are
constants and $f(t)$ and $g(t)$ are two time-domain signals, then
$\mathcal{L}\{a f(t)+b g(t)\}=aF(s)+bG(s)$.
Here $F(s)=\mathcal{L}\{f(t)\}$ and $G(s)=\mathcal{L}\{g(t)\}$. The constants
$a$ and $b$ are ordinary numbers that do not depend on time or $s$; they scale
the signals. The signal $g(t)$ is a second time-domain signal with its own
transform $G(s)$; it need not be related to $f(t)$. The rule says that the
transform of a weighted sum is the same weighted sum of the individual
transforms, so known table entries can be added and scaled rather than
transforming a whole expression from scratch.

**Differentiation** has the operational property

$$
\mathcal{L}\left\{\frac{df}{dt}\right\}
=sF(s)-f(0).
$$

The $f(0)$ term is the initial condition. It is not optional. In this chapter,
transfer functions are derived under **zero initial conditions**, so the term is
zero. If a system starts away from rest, the transform has an extra initial-state
contribution; a transfer function alone omits that contribution.

The derivative rule is the reason a differential equation becomes an algebraic
equation. For example, if

$$
T\frac{dy}{dt}+y=Ku,
$$

transforming both sides gives

$$
T[sY(s)-y(0)]+Y(s)=KU(s).
$$

The initial condition is $y(0)=0$. Setting it to zero gives

$$
TsY(s)+Y(s)=KU(s),
$$

and collecting the $Y(s)$ terms gives

$$
(Ts+1)Y(s)=KU(s).
$$

No integration is required: the derivative became multiplication by $s$, and
the initial condition became zero. The price is that the result is a function of
$s$, not a function of time; the inverse transform returns to time.

## Simple inverse transforms

If

$$
G(s)=\frac{b}{s+a},
$$

> **What are poles and zeros?** A transfer function can be written as a ratio of
> polynomials,
>
> $$ G(s)=\frac{N(s)}{D(s)}. $$
>
> A **pole** is a value of $s$ where $D(s)=0$; it is a root of the denominator.
> A **zero** is a value of $s$ where $N(s)=0$; it is a root of the numerator. Both
> are locations in the complex-frequency plane, not physical points on the
> system. A pole's location sets the decay or oscillation rate of a natural mode.
> A zero changes how the modes are weighted in the response; it does not by
> itself create a new time-domain mode.
>
> For $G(s)=b/(s+a)$, the denominator vanishes at $s=-a$, so this system has one
> real pole, at $-a$. That pole corresponds to the time-domain mode $e^{-at}$.
> The numerator, $N(s)=b$, is a nonzero constant, so this transfer function has no
> finite zero. With no finite zero and only that one real pole, the step response
> has a single real decaying mode and no oscillation or overshoot.

the table gives

$$
g(t)=b e^{-at}
\qquad (t\ge0).
$$

This is the **impulse response**: the output when the input is the unit impulse
$\delta(t)$ and the system starts from rest. It is also the zero-input decay
that starts from the initial value $b$ under the same pole, but the two
interpretations answer different questions. The impulse response is a property
of the transfer function; the initial-value decay is a property of a particular
initial state.

The unit-step input has transform $1/s$, so

$$
Y(s)=\frac{b}{s(s+a)}
=\frac{b/a}{s}-\frac{b/a}{s+a}.
$$

> **Why the split is allowed: partial fractions and linearity.** The step from
> $b/[s(s+a)]$ to $(b/a)/s-(b/a)/(s+a)$ is not a new transform rule. It is algebra
> that writes one rational function as a sum of simpler fractions whose inverse
> transforms are in the table. Write
>
> $$ \frac{b}{s(s+a)}=\frac{A}{s}+\frac{B}{s+a}. $$
>
> Multiplying by $s(s+a)$ gives
>
> $$ b=A(s+a)+Bs=(A+B)s+Aa. $$
>
> Matching the constant and $s$ terms gives $Aa=b$ and $A+B=0$, so $A=b/a$ and
> $B=-b/a$. The inverse step uses linearity:
>
> $$ y(t)=\frac{b}{a}-\frac{b}{a}e^{-at}. $$

The inverse transform is

$$
y(t)=\frac{b}{a}\left(1-e^{-at}\right)
\qquad (t\ge0).
$$

The final value is $b/a$, the **DC gain** multiplied by a unit step. The
initial rate is $b$, and the response has no overshoot or oscillation because
the pole is real and there is only one. The chapter does not name a time
constant or derive 63.2% and 95% landmarks; those are Chapter 12's subject.
Here the point is the relationship between the pole at $-a$, the exponential
$e^{-at}$, and the speed of the response.

## From a balance equation to a transfer function

For the tank, start from

$$
A\frac{dh}{dt}+kh=q_{in}.
$$

Take the Laplace transform with $h(0)=0$:

$$
(As+k)H(s)=Q_{in}(s).
$$

The **transfer function** from inflow to level is

$$
G_{tank}(s)=\frac{H(s)}{Q_{in}(s)}
=\frac{1}{As+k}.
$$

For the RC network, start from

$$
RC\frac{dv_C}{dt}+v_C=v_{in}.
$$

With $v_C(0)=0$,

$$
(RCs+1)V_C(s)=V_{in}(s),
$$

so

$$
G_{RC}(s)=\frac{V_C(s)}{V_{in}(s)}
=\frac{1}{RCs+1}.
$$

Both have the form

$$
G(s)=\frac{b}{s+a}.
$$

For the tank, $a=k/A$ and $b=1/A$; for the RC network, $a=1/(RC)$ and
$b=1/(RC)$. As introduced above, the **pole** is the value of $s$ that makes the
denominator zero:

$$
s=-a.
$$

The pole has units of reciprocal seconds. A pole at $-2\ \text{s}^{-1}$ decays
faster than a pole at $-0.2\ \text{s}^{-1}$ because $e^{-2t}$ falls faster than
$e^{-0.2t}$. A pole farther to the left is faster; a pole closer to the origin
is slower. The sign matters: a pole in the right half-plane would grow rather
than decay. That statement is about the model; it is not a controller design.

Neither transfer function has a finite **zero** because the numerator is a
nonzero constant. A zero is a root of the numerator; a pole is a root of the
denominator. They are not interchangeable. If a numerator polynomial has a root
that cancels a denominator root, the simplified transfer function can remove
that pole-zero pair, but the cancellation must be justified by the model, not by
algebra alone.

The **DC gain** is $G(0)$, provided there is no pole at the origin. For the tank
it is $1/k$, with units of level per unit flow; for the RC network it is 1, a
dimensionless voltage ratio. The DC gain is a property of the transfer function,
not automatically the final value for every input. For a unit step it is the
final output when the pole is stable. For an impulse, the final output is zero
for this decaying first-order model.

## Proper, strictly proper, and improper systems

A transfer function is **proper** when the degree of its numerator is no greater
than the degree of its denominator. It is **strictly proper** when the numerator
degree is smaller. It is **improper** when the numerator degree is larger.

Examples make the degree comparison concrete:

| Class | Example transfer function | Degree check |
|---|---|---|
| Proper but not strictly proper | $G(s)=\dfrac{s+3}{s+2}$ | $\deg(N)=1$, $\deg(D)=1$ |
| Strictly proper | $G(s)=\dfrac{1}{s+1}$ | $\deg(N)=0$, $\deg(D)=1$ |
| Improper | $G(s)=\dfrac{s^{2}+2}{s+1}$ | $\deg(N)=2$, $\deg(D)=1$ |

The first example is proper because the numerator degree is not greater than the
denominator degree, but it is not strictly proper because the degrees are equal.
The second is strictly proper because its numerator degree is smaller. The third
is improper because its numerator degree is larger. An improper example can also
be a polynomial such as $G(s)=s+1$, which is a differentiator plus a gain; the
table uses a ratio with unequal degrees to make the comparison visible.

The tank and RC transfer functions are strictly proper because their numerators
are constants and their denominators are linear in $s$. An improper transfer
function can describe a differentiator or an algebraic feedthrough, but it is
not automatically unstable. Properness is about the relative degrees at high
frequency; stability is about pole locations and the input/output setting. A
proper stable first-order filter such as $1/(s+1)$ and an improper pure
differentiator $s$ are different kinds of objects. The impulse response of a
strictly proper system contains no impulse at $t=0$ (other than the idealized
input itself); an improper one can include derivatives of the input.

The ideal impulse is a mathematical idealization, not a switch that can deliver
infinite power. A real pulse has finite width and finite energy. The transform
table is useful because it makes the idealized response easy to calculate, and
that response is a limit of narrow-pulse tests; it is not a claim that a real
hardware input can be impulsive.

## Impulse and step responses

For the first-order transfer function $G(s)=b/(s+a)$, the impulse response is

$$
g(t)=b e^{-at}u(t).
$$

The step response to an input of size $U$ is

$$
y_{step}(t)=\frac{bU}{a}\left(1-e^{-at}\right)u(t).
$$

The initial slope is $bU$. The final value is $bU/a$. The response approaches
the final value without overshoot. A larger $a$ makes both curves move faster;
$b$ changes their vertical scale for a given input. For the RC network with
$R=10\ \text{k}\Omega$ and $C=100\ \mu\text{F}$, $a=1\ \text{s}^{-1}$ and $b=1$:
$G(s)=1/(s+1)$, the step response is $1-e^{-t}$, and the impulse response is
$e^{-t}$.

For the tank with $A=2.0\ \text{m}^2$ and $k=0.020\ \text{m}^2/\text{s}$,
$G(s)=1/(2s+0.02)=0.5/(s+0.01)$; the pole is $-0.01\ \text{s}^{-1}$. With a
step $q_{in}=0.01\ \text{m}^3/\text{s}$, the final level is
$(b/a)U=(0.5/0.01)(0.01)=0.50\ \text{m}$. The initial slope is $bU=0.005\ \text{m/s}$.
The direct simulation and the inverse-Laplace expression should agree to the
accuracy of the chosen numerical step.

[![A first-order pole-zero map with a single pole at minus one and no zero, beside the unit-step response of the RC network.](figures/first-order-transfer-function.svg)](../../../control-systems-lab/figure-labs/05.2-first-order-transfer-function/index.html)

*Figure 5.2. The first-order transfer function $G(s)=1/(s+1)$ has one pole at
$-1\ \text{s}^{-1}$ and no finite zero. The step response is
$1-e^{-t}$ and approaches 1 V. The light dashed curve is the direct finite-step
simulation; it converges to the inverse-Laplace prediction as the step is
reduced. The plot is a model, not a measurement.*

**Experiment 5.2:** [Open the first-order transfer-function experiment](../../../control-systems-lab/figure-labs/05.2-first-order-transfer-function/index.html) and switch between the RC and tank models and between step and impulse views. Compare the inverse-Laplace curve with the direct simulation.

## Direct simulation as a check

The transfer-function prediction can be checked without a real circuit or tank.
For $G(s)=b/(s+a)$, the equivalent differential equation is

$$
\frac{dy}{dt}=-ay+bu.
$$

A finite-step simulation is

$$
y_{next}\approx y+\Delta t\left(-a y+b u\right).
$$

The analytic step response is calculated from the inverse transform; the direct
simulation uses only the ODE and a small time step. Comparing them tests the
table entry, the transfer-function derivation, the units, and the sign of the
loss term. The two curves should agree within the numerical step's error.

For an impulse, the direct check starts at the impulse-response amplitude $b$
and lets the state decay with zero input:

$$
y(0)=b,
\qquad
y_{next}\approx y+\Delta t(-ay).
$$

This is a direct check of the impulse-response formula. It is not a claim that a
physical switch can create an ideal impulse. The direct simulation of a step
starts at zero output and applies the constant input; the step and impulse
checks use different initial states and input histories.

The RC and tank transfer functions have the same mathematical form, so the same
check applies. The units of $a$, $b$, $y$, and $u$ determine the physical meaning
of each coefficient. A simulation that does not check those units can be
numerically correct and still represent the wrong physical system.

## Worked examples: the tank and the RC network

**RC network.** A resistor $R=10\ \text{k}\Omega$ is in series with a capacitor
$C=100\ \mu\text{F}$; the input is $v_{in}$ and the output is the capacitor
voltage $v_C$.

1. The time equation is $RC\,dv_C/dt+v_C=v_{in}$.
2. With zero initial condition, $(RCs+1)V_C=V_{in}$.
3. Therefore $G(s)=1/(RCs+1)=1/(s+1)$.
4. The pole is $s=-1\ \text{s}^{-1}$; there is no finite zero.
5. The impulse response is $e^{-t}$, and the unit-step response is $1-e^{-t}$.
6. The DC gain is $G(0)=1$, a dimensionless voltage ratio.

**Tank.** The Chapter 4 tank has $A=2.0\ \text{m}^2$ and
$k=0.020\ \text{m}^2/\text{s}$.

1. The time equation is $A\,dh/dt+kh=q_{in}$.
2. With zero initial level, $(As+k)H=Q_{in}$.
3. Therefore $G(s)=1/(As+k)=1/(2s+0.02)$.
4. The pole is $s=-k/A=-0.01\ \text{s}^{-1}$; there is no finite zero.
5. For a unit step in $q_{in}$, the final level is $1/k=50\ \text{m}$ per
   unit flow; for $q_{in}=0.01\ \text{m}^3/\text{s}$, it is $0.50\ \text{m}$.
6. The impulse response is $(1/A)e^{-(k/A)t}=0.5e^{-0.01t}$.

The first-order equation is the same in both cases; the physical meanings of $a$
and $b$ are not. The tank's DC gain has units of seconds per square metre; the
RC network's DC gain is dimensionless. Always carry the units through the
transfer function, not only the numerical magnitude.

## Applied work: the transfer-function dossier

For both the tank and the RC network, produce a dossier with:

1. the time-domain balance equation and its assumptions;
2. the zero-initial-condition transfer function $G(s)$;
3. the pole and any finite zero, with units;
4. properness (proper, strictly proper, or improper) and the reason;
5. the DC gain and its units;
6. the impulse and unit-step responses from the table;
7. a direct finite-step simulation using the same $a$ and $b$;
8. a comparison of the predicted and simulated responses; and
9. one condition under which the model would fail.

A design question uses the same model: choose an RC pair that places the pole at
$a=2\ \text{s}^{-1}$ using available resistor and capacitor values. Since
$a=1/(RC)$, the required product is $RC=0.5\ \text{s}$. For example,
$R=10\ \text{k}\Omega$ and $C=50\ \mu\text{F}$ give that product. State the
available ranges, round to standard values, compute the resulting pole, and
explain the trade-off. A larger capacitor for the same resistor moves the pole
closer to the origin and slows the response; a larger resistor has the same
effect. The calculation is a model-based design check, not a controller design.

## Working with an AI mentor

The figure experiments run offline and need no AI. Try this prompt with an AI
assistant:

> **Mentor prompt (optional).** I will explain complex frequency and a first-order transfer function. Ask me one question at a time about the meaning of $s$, magnitude and phase, the Laplace table, units, the pole, the zero, properness, or the difference between an impulse and a step response. Do not solve the equations for me and do not propose a controller. After at most five questions, list the unresolved assumptions and wait for me to revise my explanation.

Redact personal, commercial, and site information before sharing anything; use a
constructed example when needed. Do not send credentials or private data.

Then verify the questions against:

- the definition of magnitude and phase on the complex plane;
- the table entry and any initial-condition term;
- the degree of the numerator and denominator;
- the units of the transfer function and its coefficients; and
- the pole's effect on the decay speed and the direct simulation.

> **Audit the AI (Part I).** This is a constructed AI-style explanation, not a live quotation: *“A first-order system with a pole at −0.2 is faster than one at −2 because 0.2 is a smaller number. A zero is a root of the denominator. A transfer function is improper when its numerator has a lower degree. An improper system with all poles in the left half-plane is unstable. The DC gain is the final output for any input.”*

Test each claim. Which pole is farther left and therefore faster? Is a zero a
root of the numerator or the denominator? What does proper mean? Does
improperness by itself imply instability? For which inputs is the DC gain the
final value? Which claims are confident but unsupported?

No-AI route: use the Laplace table, the transfer-function dossier, and a direct
simulation. Check the degree count, pole sign, units, and initial conditions by
hand. For a complex number, draw it and check magnitude and phase independently.

If an AI helps, record what you asked, what it suggested, what you kept or
changed, and how you checked it. The reader remains responsible for the equations,
units, and evidence.

## Summary

- A complex number has real and imaginary parts, with $j^2=-1$. Magnitude and
  phase describe the same point in polar form. Multiplying by $j$ rotates by
  $90^\circ$ without changing magnitude.
- The Laplace transform converts a time function to a function of $s$. Its table
  and the linearity and derivative properties turn a linear ODE into an
  algebraic equation under stated initial conditions.
- A transfer function is the output-to-input transform ratio for an LTI system
  starting from rest. It is a model, not a property of every possible input.
- A proper transfer function has numerator degree no greater than denominator
  degree; strictly proper means strictly less. A pole is a denominator root; a
  zero is a numerator root. Properness is separate from stability.
- For $G(s)=b/(s+a)$, the impulse response is $b e^{-at}$ and the unit-step
  response is $(b/a)(1-e^{-at})$. The pole at $-a$ sets the decay speed; $b$ and
  $a$ set the DC gain $b/a$.
- The transfer-function approach assumes a linear, time-invariant model with
  constant parameters, zero initial conditions, and a valid transform pair.
  Nonlinear, time-varying, distributed, noisy, or saturating systems require
  more than this chapter's shortcut. Chapter 12 will use the first-order
  time-constant landmarks; Chapter 10 will use complex response for frequency
  methods.

## Exercises

Work through these before using [`answers.md`](answers.md).

1. **Complex numbers.** For $z=3+2j$, compute $|z|$, phase in degrees, the
   rectangular form of $jz$, and the polar form. Plot $z$ and $jz$ and state the
   quadrant of each. Repeat for $z=-2+0j$ and explain why its phase is
   $180^\circ$.
2. **Laplace table.** Use the table to find the transforms of (a) $3u(t)$,
   (b) $e^{-2t}u(t)$, and (c) $3u(t)-e^{-2t}u(t)$. State the transform of the
   unit impulse.
3. **Operational property.** An equation is
   $T\,dy/dt+y=Ku$ with $y(0)=y_0$. Transform it, solve algebraically for $Y(s)$,
   and separate the term caused by $y_0$. What happens to that term when
   $y_0=0$?
4. **Tank transfer function.** From $A\,dh/dt+kh=q_{in}$, derive $G(s)$, the
   pole, the zero status, properness, and the DC gain. Give the units of the DC
   gain and pole.
5. **RC transfer function.** From $RC\,dv_C/dt+v_C=v_{in}$, derive $G(s)$.
   Identify pole, zero, properness, and DC gain. What is the final capacitor
   voltage after a 1 V step if the model is stable?
6. **Inverse responses.** For $G(s)=2/(s+3)$, use the table to find the impulse
   and unit-step responses, the initial impulse value, the final step value, and
   the initial slope of the step.
7. **Diagnose the claim.** A note says: “The pole is at $-0.2$, so the response
   is fast; the zero is at the denominator root; the system is improper because
   the denominator has higher degree; an improper system is unstable; the DC gain
   is the final value for every input.” Identify each error and write the
   corrected statement.
8. **Design a pole.** An RC network must have the pole $a=2\ \text{s}^{-1}$.
   Using available values $R=1$–$10\ \text{k}\Omega$ and
   $C=10$–$100\ \mu\text{F}$, choose one pair. Compute the resulting pole,
   state the component ranges and rounding, and explain what happens if $C$ is
   increased at the same $R$.
9. **Applied dossier.** Complete the tank-and-RC dossier from the applied task.
   Compare each inverse-Laplace step response with its direct simulation, and
   state one assumption and one failure condition. Then choose one everyday
   first-order system you can observe safely, identify its input and output, and
   describe what a pole would mean for its response; do not dismantle or modify a
   safety function.

## Sources

The complex-number conventions, Laplace table, operational properties, and
transfer-function definitions are informed by Nise, *Control Systems
Engineering*, sections 2.2–2.3; Ogata, *Modern Control Engineering*, section 2.2;
Dorf and Bishop, *Modern Control Systems*, sections 2.4–2.5; and Burns, *Advanced
Control Engineering*, sections 3.2–3.3. Sundaram's ECE 380 notes, chapters 2–4,
provided the complex-number, Laplace-transform, and linear-time-invariant
framing. The tank, RC example, figures, labs, exercises, and constructed AI
audit are original to this project. No source figure, table, wording, or
exercise is copied.
