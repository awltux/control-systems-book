# Answers — Chapter 7 Electrical and Electromechanical Plants

## 1. Circuit laws

KVL for the series resistor and capacitor gives

$$
v_{in}=Ri+v_C.
$$

The capacitor relation is `i = C dv_C/dt`. Under zero initial conditions,
`I(s)=CsV_C(s)`, so

$$
V_{in}(s)=R(CsV_C(s))+V_C(s)=(RCs+1)V_C(s).
$$

Therefore

$$
\frac{V_C(s)}{V_{in}(s)}=\frac{1}{RCs+1}.
$$

The resistor and capacitor are both in the series path; the output is the
capacitor voltage.

## 2. RLC transfer function

From `v_in = Ri + L di/dt + v_C` and `i = C dv_C/dt`:

$$
V_C(s)=\frac{1}{LCs^2+RCs+1}V_{in}(s).
$$

The two storage terms are `L` through the `s²` term and `C` through both `LC` and
`RC`. For a 1 V step, the final capacitor voltage is the DC value

$$
V_C(0)=\frac{1}{0+0+1}(1)=1\ \text{V}.
$$

For the default values, `G(s)=1/(0.005s²+0.02s+1)`.

## 3. Motor equations

With current entering the positive voltage terminal, positive speed in the
direction of positive torque, and positive load torque opposing that motion:

$$
L\frac{di}{dt}+Ri+K_e\omega=v,
$$

$$
J\frac{d\omega}{dt}+b\omega=K_t i-T_L.
$$

The back emf `K_eω` opposes the applied voltage. The electromagnetic torque
`K_t i` drives positive speed. The load torque `T_L` and viscous friction `bω`
oppose positive speed.

## 4. Motor transfer functions

With zero initial conditions,

$$
(Ls+R)I+K_e\Omega=V,
\qquad
(Js+b)\Omega=K_t I-T_L.
$$

Eliminating `I`:

$$
D(s)\Omega(s)=K_t V(s)-(Ls+R)T_L(s),
$$

where

$$
D(s)=(Ls+R)(Js+b)+K_tK_e.
$$

Thus

$$
\frac{\Omega(s)}{V(s)}=\frac{K_t}{D(s)},
\qquad
\frac{\Omega(s)}{T_L(s)}=-\frac{Ls+R}{D(s)}.
$$

The steady speed is

$$
\omega_{ss}=\frac{K_t v-RT_L}{Rb+K_tK_e}.
$$

## 5. Time constants

For `L = 0.5 H`, `R = 2 Ohm`, `J = 0.02 kg·m²`, and
`b = 0.02 N·m·s/rad`:

$$
\frac{L}{R}=0.25\ \text{s},
\qquad
\frac{J}{b}=1.0\ \text{s}.
$$

They are not interchangeable. `L/R` belongs to the electrical current path;
`J/b` belongs to the mechanical speed path. The coupled motor denominator combines
both paths through `K_t` and `K_e`, so neither scalar describes the full response.

## 6. Load torque

For the default motor, `K_t = K_e = 0.1`, `R = 2`, `b = 0.02`, and `v = 12 V`:

$$
\omega_{ss}(T_L=0)=\frac{(0.1)(12)}{(2)(0.02)+(0.1)(0.1)}
=24\ \text{rad/s},
$$

$$
\omega_{ss}(T_L=0.1)=\frac{(0.1)(12)-(2)(0.1)}{0.05}
=\frac{1.0}{0.05}=20\ \text{rad/s}.
$$

The positive load torque lowers the steady speed. Inductance does not appear in
the final value because at steady state `di/dt = 0`; it affects the current path
and the transient.

## 7. Measurement design

To map `24 rad/s` to `5 V`:

$$
K_s=\frac{5}{24}\approx0.2083\ \text{V·s/rad}.
$$

At `12 rad/s` the output would be `0.2083 × 12 = 2.5 V`. The gain changes the
measurement scaling, not the motor speed.

If a 10 A full-scale current should produce 1 V, a shunt of
`R_s = 1/10 = 0.1 Ohm` would be required. The shunt would dissipate
`I²R_s` and could change the circuit slightly; the chapter's measurement model
treats it as ideal.

## 8. Diagnose the claim

- **“At steady speed the back emf is zero.”** False. At steady speed
  `K_eω_ss` is generally nonzero; it balances part of the applied voltage.
- **“Inductance sets the final speed.”** False for the final value. At steady
  state `di/dt=0`, so `L` disappears from the steady balance. It affects the
  transient.
- **“A positive load torque raises the steady speed.”** False. The load term
  `−R T_L` appears in the numerator, so a positive load lowers speed.
- **“L/R and J/b are interchangeable.”** False. They belong to different paths and
  have opposite physical roles; the complete response is coupled.
- **“A tachometer reading needs no transfer relation.”** False. A tachometer has
  a scale, for example `v_tach = K_sω`; the gain and units must be known.

## 9. Applied dossier

**RLC.** The default `R=2`, `L=0.5`, `C=0.01` gives
`V_C/V_in = 1/(0.005s²+0.02s+1)`, final capacitor voltage `1 V`, and the
finite-step simulation approaches that final value. The transfer function assumes
zero initial current and voltage and a linear loop.

**Motor.** The default `R=2`, `L=0.5`, `J=0.02`, `b=0.02`, `K_t=K_e=0.1`, and
`v=12 V`, `T_L=0` gives `D(s)=0.01s²+0.05s+0.05`, steady speed `24 rad/s`, and
tachometer output `4.8 V` for `K_s=0.2`. The separate scales are `L/R=0.25 s`
and `J/b=1.0 s`. The simulation should approach the steady value; the transfer
function assumes zero initial current and speed. A finite-step curve is an
illustration, not a measurement.

A failure condition is magnetic saturation, thermal resistance change,
commutation effects, sensor noise, or an unmodelled load; the ideal equations
would miss them. An everyday safe observation could be a battery-powered fan or
small appliance: voltage and speed are related, and a load slows it; do not open
the equipment or defeat a guard.
