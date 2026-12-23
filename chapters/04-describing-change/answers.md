# Answers — Chapter 4 Describing Change

The central balance sheet has more than one acceptable layout. Judge it by
whether another person can find the state, input, output, parameters, units,
balance, signs, equilibrium, initial rate, finite-step prediction, assumptions,
and comparison with the experiment. A different layout is acceptable when it
preserves those claims.

## 1. Classify the quantities

**Tank**

- State: level $h$ (m).
- Input: pump flow $q_{in}$ (m³/s).
- Output: level $h$ (m).
- Parameters: cross-sectional area $A$ (m²) and leak coefficient $k$
  (m²/s).

The area is a parameter because it is a fixed property of the tank during a run.
It is not the stored quantity that changes; the stored quantity is the volume
$Ah$, and the state that determines the leak is the level $h$. Changing $A$
between runs changes how quickly a net volume changes the level, but it does not
change the level at which leak and inflow balance.

**Heater**

- State: temperature difference above ambient $\theta=T-T_{amb}$ (°C), or the
  absolute temperature $T$ if the ambient offset is carried explicitly.
- Input: heater power $P$ (W).
- Output: absolute temperature $T$ (°C).
- Parameters: thermal mass $C$ (J/°C), loss coefficient $k$ (W/°C), and ambient
  temperature $T_{amb}$ (°C).

The output differs from the chosen deviation state by $T=T_{amb}+\theta$. A
temperature rise of 20 °C is not an absolute temperature of 20 °C; the ambient
temperature must be supplied.

## 2. Read a rate

**(a)** From Table 4.1,

$$
\frac{0.235-0.178}{30}
=0.0019\ \text{m/s}
=1.9\ \text{mm/s}.
$$

This is an average over 30 s. The instantaneous slope at the start of that
interval is slightly higher than the interval average, and the slope at the end
is slightly lower. The rounded table values support a result of about
$1.9\ \text{mm/s}$.

**(b)** The net flow falls from $6\ \text{L/s}$ to $2\ \text{L/s}$ over 10 s. The
area of the trapezoid is

$$
\frac{6+2}{2}\ \text{L/s}\times10\ \text{s}
=40\ \text{L}
=0.040\ \text{m}^3.
$$

For $A=2.0\ \text{m}^2$,

$$
\Delta h=\frac{0.040}{2.0}=0.020\ \text{m}=20\ \text{mm}.
$$

The units check: $(\text{m}^3/\text{s})(\text{s})=\text{m}^3$, and
$\text{m}^3/\text{m}^2=\text{m}$.

## 3. Diagnose a balance

The tank equation $A dh/dt=q_{in}+kh$ has the leak sign wrong. A leak removes
stored volume, so it must be subtracted:

$$
A\frac{dh}{dt}=q_{in}-kh.
$$

The heater equation $C dT/dt=P-kT$ omits the ambient temperature. The loss must
be proportional to the temperature difference above ambient:

$$
C\frac{dT}{dt}=P-k(T-T_{amb}),
$$

or, with $\theta=T-T_{amb}$,

$$
C\frac{d\theta}{dt}=P-k\theta.
$$

Units: $A dh/dt$ and $kh$ are m³/s; $C dT/dt$ is J/s = W; $k(T-T_{amb})$ is
(W/°C)(°C) = W. A plus sign on the leak would predict that a larger leak raises
the tank; the missing ambient would make the zone try to settle at $T=0$ even
when the heater is off.

## 4. Write two balances

**(a) Two-inflow tank.** In words: rate of change of stored volume = first inflow
+ second inflow − leak flow. With constant area,

$$
A\frac{dh}{dt}=q_A+q_B-kh.
$$

Units: $A dh/dt$, $q_A$, $q_B$, and $kh$ all have units of m³/s. The two inflows
are positive; the leak is negative. If the inflows are specified in L/s, convert
to m³/s before substituting.

**(b) Heater with two power inputs.** In absolute temperature,

$$
C\frac{dT}{dt}=P_1+P_2-k(T-T_{amb}).
$$

In the deviation $\theta=T-T_{amb}$,

$$
C\frac{d\theta}{dt}=P_1+P_2-k\theta.
$$

The two heater powers add; the loss depends on $\theta$, not on the absolute
temperature. The units are W on both sides.

## 5. Find equilibrium and direction

**(a) Tank.** Convert $10\ \text{L/s}=0.010\ \text{m}^3/\text{s}$.

$$
h^*=\frac{q_{in}}{k}=\frac{0.010}{0.025}=0.40\ \text{m}.
$$

At $h_0=0.10\ \text{m}$, $q_{out}=0.025(0.10)=0.0025\ \text{m}^3/\text{s}$, which
is less than $0.010\ \text{m}^3/\text{s}$. The net flow is positive, so the level
rises toward $0.40\ \text{m}$.

**(b) Heater.** With $P=1500\ \text{W}$ and $k=75\ \text{W}/^\circ\text{C}$,

$$
\theta^*=\frac{P}{k}=\frac{1500}{75}=20\ ^\circ\text{C},
\qquad
T^*=T_{amb}+\theta^*=10+20=30\ ^\circ\text{C}.
$$

At $T_0=20\ ^\circ\text{C}$, $\theta_0=10\ ^\circ\text{C}$ and the loss is
$750\ \text{W}$, less than the 1500 W input. The net power is positive, so the
temperature rises toward $30\ ^\circ\text{C}$.

## 6. Test linearity and superposition

**(a) Heater.** With $T_{amb}=10\ ^\circ\text{C}$ and
$k=100\ \text{W}/^\circ\text{C}$:

- at $P=2000\ \text{W}$, $T^*=10+2000/100=30\ ^\circ\text{C}$;
- at $P=4000\ \text{W}$, $T^*=10+4000/100=50\ ^\circ\text{C}$.

The absolute temperature does not double; $30\ ^\circ\text{C}$ doubled would be
$60\ ^\circ\text{C}$, which is not the model's result. The rise above ambient
does double: 20 °C becomes 40 °C. The heater equation is linear in $\theta$ and
$P$, not in absolute $T$. Superposition is applied to changes from the same
equilibrium, not to the ambient offset.

**(b) Nonlinear tank.** With $q_{out}=c\sqrt{h}$ and
$q_{in}=c\sqrt{h^*}$, the equilibrium is

$$
h^*=\left(\frac{q_{in}}{c}\right)^2.
$$

Doubling $q_{in}$ quadruples $h^*$, so the model is not linear. It does not
support ordinary superposition: the sum of two input changes does not produce
the sum of their separate equilibrium changes. The word “equilibrium” still
applies; linearity is a separate property.

## 7. Choose a design value

The equilibrium condition is $q_{in}=k h^*$, so

$$
k=\frac{q_{in}}{h^*}
=\frac{0.006\ \text{m}^3/\text{s}}{0.30\ \text{m}}
=0.020\ \text{m}^2/\text{s}.
$$

Units: $(\text{m}^3/\text{s})/\text{m}=\text{m}^2/\text{s}$.

Changing $A$ changes the rate at which a given net volume changes the level; it
does not change $h^*=q_{in}/k$ for this model. A larger tank takes longer to
approach the same equilibrium. It may be a poor design choice if speed matters,
but area alone cannot move the equilibrium.

The real tank may not settle at exactly $0.30\ \text{m}$ because the leak may not
be linear, the area may vary with level, there may be evaporation or an
unmodelled outlet, or the pump flow may vary. A capacity limit could also cause
overflow before the predicted equilibrium. The calculation is a design starting
point with stated assumptions, not a guarantee.

## 8. Applied balance sheet

One acceptable sheet is below. A different layout is acceptable if it contains
the same information and checks.

**Tank**

- Boundary: the tank, inlet pipe, and leak; stored quantity is water volume.
- State: $h$ (m). Input: $q_{in}$ (m³/s). Output: $h$ (m). Parameters: $A$
  (m²), $k$ (m²/s).
- Word balance: rate of change of stored volume = inflow − leak.
- Symbol balance: $A dh/dt=q_{in}-kh$, or
  $dh/dt=(q_{in}-kh)/A$.
- Signs: inflow positive; leak negative; a negative rate means the level falls.
- Equilibrium: $h^*=q_{in}/k=0.40\ \text{m}$ for the default values.
- Initial condition: $h_0=0.10\ \text{m}$; initial leak $2\ \text{L/s}$, net
  $6\ \text{L/s}$, rate $3\ \text{mm/s}$, level rising.
- One-second step: $h\approx0.103\ \text{m}$.
- Assumptions: constant cross-section, well-mixed tank, linear leak, no overflow
  or evaporation, no other outlet, constant parameters.
- Failure condition: a nonlinear leak or an unmodelled leak changes the
  equilibrium; a capacity limit prevents the predicted level.
- Comparison: Experiment 4.1 moves in the predicted direction and approaches
  $0.40\ \text{m}$ for the default setting. The curve is a model output, not a
  measurement.

**Heater**

- Boundary: the lumped thermal mass and its heater; stored quantity is thermal
  energy.
- State: $\theta=T-T_{amb}$ (°C). Input: $P$ (W). Output: $T$ (°C). Parameters:
  $C$ (J/°C), $k$ (W/°C), $T_{amb}$ (°C).
- Word balance: rate of change of stored thermal energy = heater power − loss to
  ambient.
- Symbol balance: $C dT/dt=P-k(T-T_{amb})$, or
  $C d\theta/dt=P-k\theta$.
- Signs: heater power positive; loss negative when $T>T_{amb}$.
- Equilibrium: $\theta^*=P/k=20\ ^\circ\text{C}$; $T^*=30\ ^\circ\text{C}$.
- Initial condition: $T_0=15\ ^\circ\text{C}$, $\theta_0=5\ ^\circ\text{C}$;
  initial loss $500\ \text{W}$, net $1500\ \text{W}$, rate
  $0.075\ ^\circ\text{C}/\text{s}$, temperature rising.
- One-second step: $\theta\approx5.075\ ^\circ\text{C}$;
  $T\approx15.075\ ^\circ\text{C}$.
- Assumptions: one lumped thermal mass, constant $C$ and $k$, linear loss,
  constant ambient, no delay or saturation, no sensor, no other heat input.
- Failure condition: a nonlinear or distributed loss, a changing ambient, or a
  heater limit changes the prediction.
- Comparison: Experiment 4.2 moves in the predicted direction and approaches
  $30\ ^\circ\text{C}$ for the default setting. The curve is a model output, not a
  measured greenhouse.

## 9. Audit and explore

**(a)** The constructed AI quotation has three main errors.

- At the default tank equilibrium, the pump and leak are not off. The pump
  supplies $8\ \text{L/s}$ and the leak removes $8\ \text{L/s}$; the **net** flow
  is zero. Turning the pump off would make the level fall.
- The heater equation is linear in the temperature difference $\theta$ and in
  heater power $P$, but absolute temperature includes the ambient offset. With
  $T_{amb}=10\ ^\circ\text{C}$ and $k=100\ \text{W}/^\circ\text{C}$, $2\ \text{kW}$
  gives $T^*=10+2000/100=30\ ^\circ\text{C}$, not $60\ ^\circ\text{C}$.
- Doubling power from 2 kW to 4 kW doubles the rise above ambient from 20 °C to
  40 °C, giving $T^*=50\ ^\circ\text{C}$. It does not double the absolute
  temperature.

The quoted $60\ ^\circ\text{C}$ is not even a correct doubling of the stated
30 °C; it is a compound error. The explanation applies a linearity claim to the
wrong variable and treats an equilibrium as no flow.

**(b)** A sample Explore observation: a bath with the tap running and the plug
out stores water. The state is the water level; the input is the tap flow; the
loss is the drain flow; the parameters are the bath area and the drain
coefficient. A rate is the slope of level against time. If the tap flow and drain
flow are equal, the level is at equilibrium even though water is moving. The
actual drain rate may depend nonlinearly on level, so the simple linear model is a
starting point, not a measurement. Do not modify or bypass a safety function;
observe or ask an adult where needed.
