# Answers — Chapter 5 From Change to Transfer Functions

## 1. Complex numbers

For $z=3+2j$:

$$
|z|=\sqrt{3^2+2^2}=\sqrt{13}\approx3.61,
\qquad
\phi=\tan^{-1}(2/3)\approx33.69^\circ.
$$

The rectangular form is $3+2j$; the polar form is
$3.61\,e^{j33.69^\circ}$ (or $3.61\angle33.69^\circ$).

Multiplying by $j$:

$$
jz=j(3+2j)=3j+2j^2=-2+3j.
$$

The magnitude is unchanged. The vector is rotated $90^\circ$
counterclockwise. $z$ is in quadrant I; $jz$ is in quadrant II.

For $z=-2+0j$:

$$
|z|=2,\qquad \arg z=180^\circ.
$$

It lies on the negative real axis, so its phase is $180^\circ$ in the
convention used here. Adding $360^\circ$ would describe the same direction.

## 2. Laplace table

- $\mathcal{L}\{3u(t)\}=3/s$.
- $\mathcal{L}\{e^{-2t}u(t)\}=1/(s+2)$.
- $\mathcal{L}\{3u(t)-e^{-2t}u(t)\}=3/s-1/(s+2)$ by linearity.
- The transform of the unit impulse is $1$.

## 3. Operational property and initial condition

Starting with

$$
T\frac{dy}{dt}+y=Ku,
$$

the derivative property gives

$$
T(sY(s)-y_0)+Y(s)=KU(s).
$$

Thus

$$
(Ts+1)Y(s)=KU(s)+Ty_0,
$$

or

$$
Y(s)=\frac{KU(s)}{Ts+1}+\frac{Ty_0}{Ts+1}.
$$

The first term is the response to the input $u$; the second is the initial-state
term. The inverse of $Ty_0/(Ts+1)$ is $y_0e^{-t/T}$, so the initial condition
decays toward zero. When $y_0=0$ the initial-state term vanishes and the usual
transfer function $G(s)=K/(Ts+1)$ applies.

## 4. Tank transfer function

From

$$
A\frac{dh}{dt}+kh=q_{in}
$$

with zero initial level,

$$
(As+k)H(s)=Q_{in}(s),
\qquad
G_{tank}(s)=\frac{1}{As+k}.
$$

The pole is the denominator root

$$
s=-\frac{k}{A},
$$

with units of reciprocal seconds. The numerator is a nonzero constant, so there
is no finite zero. The numerator degree is 0 and the denominator degree is 1;
the system is strictly proper.

The DC gain is

$$
G_{tank}(0)=\frac{1}{k},
$$

with units of $(m^3/s)^{-1}m=s/m^2$. For $A=2.0\ \text{m}^2$ and
$k=0.020\ \text{m}^2/\text{s}$, the pole is $-0.01\ \text{s}^{-1}$ and the DC
gain is $50\ \text{s}/\text{m}^2$.

## 5. RC transfer function

From

$$
RC\frac{dv_C}{dt}+v_C=v_{in}
$$

with zero initial capacitor voltage,

$$
(RCs+1)V_C(s)=V_{in}(s),
\qquad
G_{RC}(s)=\frac{1}{RCs+1}.
$$

The pole is

$$
s=-\frac{1}{RC},
$$

with units of reciprocal seconds. There is no finite zero. The transfer function
is strictly proper because the numerator degree is 0 and the denominator degree
is 1. The DC gain is 1, a dimensionless voltage ratio. For a stable first-order
RC network with the input fixed at 1 V, the final capacitor voltage is
$1\times1=1\ \text{V}$.

## 6. Inverse responses

For

$$
G(s)=\frac{2}{s+3},
$$

the impulse response is

$$
g(t)=2e^{-3t}u(t).
$$

The initial impulse amplitude is 2. The unit-step response is

$$
y_{step}(t)=\frac{2}{3}\left(1-e^{-3t}\right)u(t).
$$

The final step value is $2/3$; the initial slope of the step is 2. The response
has no overshoot because the pole is real and first order.

## 7. Diagnose the claim

The note contains five errors:

- A pole at $-2$ is faster than a pole at $-0.2$; the larger magnitude farther
  to the left decays faster. The claim calls $-0.2$ faster because 0.2 is
  numerically smaller; that confuses size with distance from the origin and sign.
- A zero is a root of the numerator, not the denominator. A denominator root is
  a pole.
- A transfer function is improper when the numerator degree is **higher** than
  the denominator degree, not lower. A lower-degree numerator is proper or
  strictly proper.
- Improperness alone does not imply instability. Properness is about relative
  degree; stability depends on pole locations and the input/output setting.
- The DC gain $G(0)$ is the final output for a step input in a stable model, not
  the final output for every input. An impulse response, for example, decays to
  zero in this first-order model.

## 8. Design a pole

The required pole is

$$
a=\frac{1}{RC}=2\ \text{s}^{-1},
\qquad
RC=0.5\ \text{s}.
$$

One valid pair is

$$
R=10\ \text{k}\Omega,\qquad C=50\ \mu\text{F},
$$

because

$$
RC=(10^4\ \Omega)(50\times10^{-6}\ \text{F})=0.5\ \text{s}.
$$

This is inside the ranges $R=1$–$10\ \text{k}\Omega$ and
$C=10$–$100\ \mu\text{F}$. Rounding to standard component values would change
$RC$; the designer should recompute the resulting pole. For fixed $R$, increasing
$C$ increases $RC$, so $a=1/(RC)$ decreases and the response becomes slower. The
choice is a component-design decision, not a controller design.

## 9. Applied dossier

A complete answer should contain the following comparisons. Accept any correct
equivalent derivation and presentation.

**Tank** ($A=2.0\ \text{m}^2$, $k=0.020\ \text{m}^2/\text{s}$):

- ODE: $A dh/dt+kh=q_{in}$.
- Transfer function: $G(s)=1/(2s+0.02)=0.5/(s+0.01)$.
- Pole: $-0.01\ \text{s}^{-1}$; no finite zero; strictly proper.
- DC gain: $50\ \text{s}/\text{m}^2$.
- Impulse response: $0.5e^{-0.01t}$.
- Unit-step response: $0.5(1-e^{-0.01t})$.
- With $q_{in}=0.01\ \text{m}^3/\text{s}$, final level $0.50\ \text{m}$.

**RC** ($R=10\ \text{k}\Omega$, $C=100\ \mu\text{F}$):

- ODE: $RC\,dv_C/dt+v_C=v_{in}$.
- Transfer function: $G(s)=1/(s+1)$.
- Pole: $-1\ \text{s}^{-1}$; no finite zero; strictly proper.
- DC gain: 1; unit-step response $1-e^{-t}$; impulse response $e^{-t}$.
- Final voltage for a 1 V step: 1 V.

In both cases the direct finite-step simulation of the first-order ODE should
approach the inverse-Laplace prediction as the step is reduced. The comparison
is a check on the algebra, signs, and units, not evidence that a real component
or plant has been measured.

Assumptions include linear, time-invariant behavior, constant parameters, zero
initial conditions, and a valid ideal input. A failure condition is a nonlinear
loss, a time-varying parameter, a significant delay, saturation, or an initial
condition away from rest; those require a different model or an extra state
term. An everyday first-order observation could be a room or water tank: the
input is the heater or inflow, the output is temperature or level, and the pole
describes how quickly a change decays or is approached. Observe safely; do not
modify a safety function.
