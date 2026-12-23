# 12. First-Order Dynamics

*Pilot draft — independent technical review confirmed; reader testing pending.*

**Core · Prerequisites:** Chapters 5 and 8.

## The tank that fills quickly, then creeps

A pump is switched to a new setting at $t = 0$. Before the switch, the tank is at steady state: the water level is 1.00 m and the old inflow balances the old outflow. At $t=0$ the pump setting steps up, and the new inflow then stays constant. The level rises quickly at first. Later it rises more and more slowly, as though it is approaching a ceiling near 1.80 m. The pump has not been switched off.

Why does the rate fall while the pump is still running? How could you predict the level at a particular time without solving a differential equation for every instant? And when is it honest to say the tank has “settled”?

This chapter answers those questions with two numbers: the **steady-state gain** $K$ and the **time constant** $\tau$. It also shows where those numbers come from physically, how to read them from a test, and when a measurement device adds a second lag that makes the simple picture incomplete.

By the end of the chapter, you will be able to:

- explain the shape of a first-order step response using the balance between drive and remaining gap;
- identify $K$, $\tau$, and the final change $Ku$, and use their units;
- predict the output at useful multiples of $\tau$, especially the 63.2% and 95% points;
- estimate $K$ and $\tau$ from step-response data, including mildly noisy data; and
- explain what the pole says about speed, what a ramp response lags by, and why a slow sensor must be treated carefully.

## A one-storage balance

Let $y(t)$ be the **change** in tank level from its starting value, so $y(0) = 0$. Let $u$ be the step change in inflow at $t=0$. The tank was in equilibrium at the old setting, so the old inflow and outflow cancel; the equation tracks only the changes from that steady state. For a tank that is well mixed, with a linearised outflow relation near the operating point, conservation of water gives

$$
A \frac{dy}{dt} = u - \frac{y}{R},
$$

where $A$ is the tank’s cross-sectional area and $R$ describes how strongly level drives outflow. Multiplying by $R$ gives

$$
AR \frac{dy}{dt} + y = R u.
$$

This has the standard first-order form

$$
\tau \frac{dy}{dt} + y = K u,
\qquad \tau = AR,
\qquad K = R.
$$

For this tank, $K$ tells you how much final level change follows a given inflow step, and $\tau$ is the product of storage and resistance. A larger tank area stores more water and slows the response. A larger resistance to outflow also slows it and changes the level needed to drive that outflow.

The physical picture behind the slowing curve is simple. At first $y$ is small, so the outflow $y/R$ is small compared with the new inflow. Most of the new inflow is accumulated, and the level rises quickly. As $y$ rises, the outflow grows. The difference between inflow and outflow—the amount left to fill the remaining gap—shrinks, so the rate falls. The change $y$ approaches $Ru$, where inflow and outflow balance. That is why the pump remains on while the level stops changing.

This is a **first-order** system: one stored quantity, one time constant, and one pole. The model assumes the tank is mixed, the outflow relation is approximately linear, and the sensor responds much faster than the water level. Those assumptions are part of the model, not decorations. If they fail, the real response can have a second time constant, a delay, or a different shape.

The same structure describes a thermal zone, where storage is thermal capacitance and resistance is thermal resistance, and an electrical RC circuit. In the transfer-function language of Chapter 5,

$$
G(s) = \frac{Y(s)}{U(s)} = \frac{K}{\tau s + 1}.
$$

The denominator is zero at

$$
s = -\frac{1}{\tau}.
$$

This is the **pole**. It is real and negative. A small $\tau$ puts the pole farther to the left and makes the response faster. A large $\tau$ puts the pole closer to zero and makes it slower. Changing $K$ does not move the pole; it changes the size of the response.

> **Math on-ramp.** The number $e \approx 2.718$ is the base of the natural exponential. The expression $e^{-t/\tau}$ starts at 1 when $t=0$ and decays toward 0 as $t$ grows. It is the fraction of the final change that is still to come, not the fraction already completed. The natural logarithm $\ln$ reverses the exponential: if $e^x=b$, then $x=\ln b$. For example, $-\ln(0.05)\approx 2.996$ is the factor used for the 95% time.

## The step response: two numbers and three landmarks

For a step of size $u$ applied at $t=0$ to a first-order system that starts at zero, the response is

$$
y(t) = Ku\left(1 - e^{-t/\tau}\right), \qquad t \ge 0.
$$

The final change is $Ku$. The response starts at 0, rises, and approaches $Ku$ without reaching it in any finite time. The three anchors in Figure 12.1 are worth committing to memory:

- at $t = \tau$, the output has covered $1 - e^{-1} \approx 63.2\%$ of the final change;
- at $t = 3\tau$, it has covered about 95.0%; and
- the initial slope is $Ku/\tau$, so the tangent at the origin meets the final-change line at $t = \tau$.

The companion app starts from zero output, so its **Final value K·u** readout is this final change. If an output starts at a non-zero level, the final absolute value is the initial value plus $Ku$. The worked tank example below makes that distinction: its final change is 0.80 m, while its final level is 1.80 m.

[![Normalised first-order step response showing the initial tangent, the 63.2% point at one time constant, and the 95% point at three time constants.](figures/first-order-step-response.svg)](../../../control-systems-lab/figure-labs/12.1-first-order-step-response/index.html)

*Figure 12.1. A normalised first-order step response. The output is shown as a fraction of the final change, so the curve has the same shape whatever the values of $K$ and $u$. The dashed initial tangent meets the final-change line at one time constant.*

**Experiment 12.1 (optional):** [Open the first-order response model](../../../control-systems-lab/figure-labs/12.1-first-order-step-response/index.html). Switch between Normalised and Absolute, change $K$, $u$, and $\tau$, and turn the initial tangent and landmarks on and off. Which changes move the height, and which change the speed? The experiment uses the same model as App 12.1 and is not scored.

The same information is tabulated for quick use:

| Time | Fraction of final change covered |
|---|---:|
| $0$ | 0% |
| $0.5\tau$ | 39.3% |
| $\tau$ | 63.2% |
| $2\tau$ | 86.5% |
| $3\tau$ | 95.0% |
| $4\tau$ | 98.2% |
| $5\tau$ | 99.3% |

“Settling time” depends on the threshold you choose. This book uses the **95% point** in this chapter because it is easy to read from the graph and because it matches the companion app. A 2% criterion would correspond to about $4\tau$. Always state the threshold when you quote a settling time.

The height and the speed are separate jobs. $K$ and $u$ set the final change $Ku$; $\tau$ sets the time scale. If you double $u$, the whole linear response doubles and the time landmarks stay where they were. If you double $\tau$, the final change is unchanged, but every landmark takes twice as long.

The initial slope gives a third way to see the time constant. The line with slope $Ku/\tau$ through the origin reaches the final change at $t=\tau$. For the same final change $Ku$, a steep initial rise therefore means a small time constant; if $Ku$ changes, compare the slopes only after accounting for that change. The output still has to approach its ceiling gradually.

> **Try it.** A first-order system has $\tau = 30$ s. How long does it need to cover 95% of its final change? *Answer: about $3 \times 30 = 90$ s.*

## Worked example: the tank at ten minutes

For the tank in the opening problem, suppose the model gives

$$
K = 0.4\ \text{m per flow unit}, \qquad
u = 2.0\ \text{flow units}, \qquad
\tau = 180\ \text{s}.
$$

The tank is at steady state at a level of 1.00 m before the step, which is applied at $t=0$. All times below are measured from that step.

1. **Final level.** The final change is

   $$
   Ku = (0.4)(2.0) = 0.8\ \text{m},
   $$

   so the final level is $1.00 + 0.80 = 1.80$ m.

2. **Level at one time constant.** At $t = \tau = 180$ s $=3$ min,

   $$
   y(180) = 0.8(1 - e^{-1}) \approx 0.506\ \text{m},
   $$

   giving a level of about 1.506 m.

3. **Level at three time constants.** At $t=3\tau=540$ s $=9$ min,

   $$
   y(540) = 0.8(1 - e^{-3}) \approx 0.760\ \text{m},
   $$

   giving about 1.760 m. This is the 95% point, not the final level.

4. **Initial slope.** The initial rate of rise is $Ku/\tau = 0.8/180 \approx 0.00444$ m/s, or about 4.44 mm/s. The initial tangent reaches the final-change line at $t=\tau$.

5. **What ten minutes buys.** At $t=600$ s,

   $$
   y(600) = 0.8(1 - e^{-600/180}) \approx 0.771\ \text{m},
   $$

   so the level is about 1.771 m. That is 0.029 m from the final level.

### Design check: is the deadline met?

Suppose the requirement is to be within **0.04 m of the final level by ten minutes**. Since the final change is 0.80 m, a remaining tolerance of 0.04 m is $0.04/0.80=5\%$ of the change. The requirement is therefore the 95% point. The 95% time is

$$
t_{95} = -\tau\ln(0.05) \approx 2.996\tau.
$$

With $\tau=180$ s, $t_{95}\approx 539$ s $=8.99$ min, so the current model passes. The largest time constant that would still meet a ten-minute deadline is

$$
\tau_{\max}=\frac{600}{2.996}\approx 200.3\ \text{s}.
$$

> **Design cycle check.** *Frame:* be within 0.04 m of the final level at ten minutes. *Model:* the first-order balance and $y(t)=Ku(1-e^{-t/\tau})$. *Design:* keep $\tau\le200.3$ s. *Test:* at $\tau=180$ s, $y(600)=0.771$ m, an error of 0.029 m, so the present design meets the requirement. *Learn:* the pass depends on the model assumptions and on an ideal sensor; if $K$, $\tau$, or the measurement lag changes, repeat the test rather than reusing this margin.

This design check assumes an ideal sensor. A sensor or filter adds its own lag; see “A sensor or filter adds its own lag” below.

## The pole view of speed

The transfer function $K/(\tau s+1)$ has a pole at $s=-1/\tau$. If $\tau=180$ s, the pole is at about $-0.0056\ \text{s}^{-1}$. Reducing $\tau$ to 60 s moves it to about $-0.0167\ \text{s}^{-1}$, farther left. The decay is faster because the exponential $e^{-t/\tau}$ loses its remaining fraction more quickly.

This is the same statement as the time-domain landmarks, seen from a different seat. A pole close to the origin corresponds to a slow mode. A pole farther left corresponds to a fast mode. The gain $K$ changes the magnitude of the response but not its speed. That separation—magnitude and timing controlled by different parameters—will recur when you design controllers.

## Ramp response: a moving target

A step is not the only useful test input. Suppose the requested input is a ramp that rises at a constant rate $v$:

$$
r(t)=vt.
$$

For a first-order system starting at zero, the full response is

$$
y(t)=Kv\left[t-\tau\left(1-e^{-t/\tau}\right)\right].
$$

After the initial transient, the exponential term becomes small and

$$
y(t)\approx Kv(t-\tau).
$$

The asymptotic output slope is $Kv$, but the output lags the gain-scaled command $Kr(t)$ by about $\tau$ seconds. A first-order system can follow a ramp, but it cannot follow it with zero lag in this simple configuration. Slowing the response by increasing $\tau$ increases the lag.

That result will matter in Chapter 17, where tracking error is treated systematically. For now, the important point is that the same two numbers also predict the response to a changing command: $K$ converts input rate to output rate, and $\tau$ sets the delay.

## Reading $K$ and $\tau$ from a test

A step test is a practical way to identify the two numbers. Start near a steady operating point, apply a known step $u$, and let the response approach its final change.

1. **Estimate the final change.** Let the system settle, or fit the long-time data. Then $K \approx (y_{\mathrm{final}} - y_{\mathrm{initial}})/u$.
2. **Find the 63.2% point.** Locate the time when the response has covered 63.2% of its final change. That elapsed time is $\tau$.
3. **Cross-check.** The 95% point should occur near $3\tau$, and the initial tangent should meet the final-change line near $\tau$. If the checks disagree, suspect noise, a disturbance, a changing operating point, or a second dynamic effect.
4. **Use the model, not a single sample.** With noise, average or fit a smooth curve. A single reading can move the apparent 63.2% point by more than the measurement error.

The following is a separate synthetic test, not the tank of the worked example: it has a different steady operating point and a different gain. The level starts at 2.00 m; the step is applied at $t=0$; the readings have small random errors.

| $t$ (s) | 0 | 20 | 40 | 60 | 80 | 120 | 160 | 200 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Level (m) | 2.00 | 2.41 | 2.62 | 2.80 | 2.84 | 2.96 | 2.97 | 3.01 |

The readings approach about 3.00 m, so the final change is about 1.00 m. The 63.2% level is about $2.00+0.632(1.00)=2.632$ m. The readings cross that level between 40 s and 60 s. A smooth fit puts the time constant near 40 s, and the 95% level (about 2.95 m) is reached near 120 s, which is consistent with $3\tau$. If the input step is $u=2.0$ flow units, then $K \approx (1.00\ \text{m})/(2.0\ \text{units})=0.50$ m per flow unit.

> **Companion App 12.1 v0.1.0 (optional).** The app uses a shorter, convenient time scale and arbitrary output units, but the model is the same. In **Explore**, set $K=2.0$, $\tau=4.0$ s, $u=1.5$, and observe that its **Final value K·u** readout is 3.0 and the output at $t=\tau$ is about 1.896. Because the app starts from zero, that readout is the final change $Ku$. Move $\tau$ and watch this readout stay fixed while the landmarks move. In **Practice**, use the frozen variants to test a prediction before revealing the curve. The chapter can be completed without the app, and the app itself needs no AI.

### A sensor or filter adds its own lag

A sensor or a smoothing filter is another first-order lag. If its time constant is $\tau_f=r\tau$, the measured response is the step response of two first-order lags in series, not of one. The combined response has a second time constant, and its 63.2% point is later than $\tau$. Solving the two-lag model gives:

| Filter ratio $r=\tau_f/\tau$ | Apparent 63.2% time / $\tau$ |
|---|---:|
| 0 (no filter) | 1.00 |
| 1/20 | 1.05 |
| 1/9 | 1.12 |
| 1/5 | 1.22 |
| 1/3 | 1.38 |

The common rough check $\tau_f\le\tau/5$ is only a screening rule. At $r=0.2$, the filtered 63.2% point is already about 22% late, so it is not a roughly 5%-accurate way to quote the plant's $\tau$. For the 180 s tank, a 20 s filter ($r\approx1/9$) would give an apparent 63.2% time of about 201 s, about 12% high; a 60 s filter ($r=1/3$) would give about 249 s, about 38% high. If the measurement is to estimate the plant time constant directly, use a filter with $\tau_f$ of about 9 s or less for roughly 5% bias, or fit the combined two-lag model. State whether a quoted value describes the plant or the plant plus filter. A slow filter may still be fine for rough monitoring; it is not fine as an uncorrected way to quote a plant time constant.

## Common mistakes to catch

- **“$\tau$ is the time to settle.”** No: it is the time to cover 63.2%. The output keeps approaching the final change; 95% is reached at about $3\tau$.
- **“At $3\tau$ the response is 100%.”** No: it is about 95.0%. The exponential approaches its limit asymptotically.
- **“$K$ controls the speed.”** No: $K$ and $u$ set the height of the final change; $\tau$ sets the timing.
- **“The height of the response is $K$.”** For a step of size $u$, the final change is $Ku$, not $K$. The app's zero-initial **Final value K·u** readout shows this final change.
- **“The initial slope stays constant.”** Only the tangent at the origin has slope $Ku/\tau$; the slope falls as the remaining gap falls.
- **“Changing $u$ changes $\tau$.”** In this linear model, $u$ scales the output but leaves the landmarks unchanged. A real system may saturate or leave its linear range.
- **“The measurement shows the plant directly.”** A slow sensor or filter adds its own lag to what you observe.

## Working with a mentor

The companion app has a mentor pack for this chapter. Use it if you have an AI mentor available; the chapter is designed to work without one.

> **Mentor prompt (optional).** Ask your AI mentor for three everyday systems that might be modelled as first-order. For each, name one feature a real measurement might show that the simple first-order model would miss. Then use App 12.1 v0.1.0 and its mentor pack to show what the single-time-constant prediction looks like. If the pack does not document a feature you want to use, say so rather than inventing it. Mark which real system is least plausible as a first-order model and why.

No-AI alternative: list the three systems yourself, check each against the assumptions of the model, and use the app (or a table of fractions) to draw the predicted curve.

> **Audit the AI.** This is a constructed AI-style explanation, not a live quotation: *“A first-order response reaches its final change at $t=3\tau$, so the output at $3\tau$ is 100% of $Ku$.”* Use the formula and the figure to test it. What fraction is actually covered at $3\tau$? What part of the claim is approximately right, and what part is wrong?

No-AI alternative: evaluate $1-e^{-3}$ and compare it with 100%.

## Summary

A first-order system has one stored quantity and one time constant. For a step of size $u$ starting from zero,

$$
y(t)=Ku\left(1-e^{-t/\tau}\right).
$$

- Final change: $Ku$.
- Value at one time constant: 63.2% of the final change.
- Value at three time constants: about 95.0%.
- Initial slope: $Ku/\tau$.
- Pole: $s=-1/\tau$.
- Ramp response: after the transient, slope $Kv$, lagging the gain-scaled command by about $\tau$.

The model is useful because those statements are compact, checkable, and practical. It is honest only within its assumptions. If a second storage, a delay, or a slow sensor is significant, the missing dynamics need to be modelled rather than ignored.

This chapter supplies the performance vocabulary and the first-order model used in the Part III project and in the later study of stability and design.

## Exercises

Work through these before looking at [`answers.md`](answers.md). In every numerical exercise, state the units and show the substitution.

1. **Concept check.** Explain, using the idea of remaining gap, why the tank level rises fastest at the beginning and slowest near the end.
2. **Calculate.** A thermal zone has steady-state gain $K=1.5$ °C per control unit, time constant $\tau=120$ s, and a step input $u=2.0$ control units. It starts at 18 °C. Find (a) the final temperature, (b) the temperature at $t=2$ min, (c) the time to 95% of the final change, and (d) the initial rate of temperature rise.
3. **Diagnose.** A classmate says, “After three time constants a first-order response is complete, so the output equals the final change.” Identify the error and the correct value. Then explain why the phrase “complete” is better avoided here.
4. **Design.** A room has a final temperature rise of 4 °C. The requirement is to be within 0.2 °C of the final temperature within 15 min. What is the largest time constant that can still meet the requirement? A proposed design has $\tau=250$ s. Does it pass?
5. **Estimate from a test.** A first-order output starts at 0 V and settles toward 8 V. At $t=6$ s its value is 5.06 V. Estimate $\tau$ and explain your reasoning.
6. **Ramp prediction.** A first-order subsystem has $K=1.5$ and $\tau=20$ s. Its input is a ramp rising at 0.02 m/s. After the transient, what is the output slope, and by how many seconds does the output lag the gain-scaled command?
7. **Explore with App 12.1 v0.1.0 (optional).** Start with $K=2.0$, $\tau=4.0$ s, $u=1.5$, and leave the observation time at its default $t=4.0$ s. Predict what changes when $\tau$ is doubled to 8 s: which readouts stay the same, and which change? Test your prediction. Then use Practice variant V2 to check a prediction at $3\tau$. If you do not have the app, compute the outputs at $t=4$ s and $t=8$ s directly from the formula and use the $3\tau$ landmark to check variant V2.
8. **Sensor-filter judgment.** The tank of the worked example has $\tau=180$ s. A colleague proposes a first-order filter with $\tau_f=60$ s, then plans to estimate the tank time constant from the filtered 63.2% point. Explain why this is risky. Propose a better filter choice or a better way to analyse the data.
9. **Simulate.** Use a spreadsheet or a short script to integrate the tank balance with $K=0.4$, $u=2.0$, $\tau=180$ s, and $y(0)=0$. Use the simple update
   $$y_{n+1}=y_n+\frac{\Delta t}{\tau}(Ku-y_n)$$
   with $\Delta t=30$ s. Record the simulated $y$ at $t=0,90,180,360,540,$ and $600$ s, and compare with the analytic values. Estimate the 63.2% time from the simulated points. Then repeat with $\Delta t=15$ s. What happens to the comparison and to the estimated $\tau$? What does this tell you about identifying a time constant from a coarse simulation?
10. **Pole and physical cause.** (a) A first-order system has $\tau=0.05$ s. Where is its pole? If $\tau$ increases to 0.2 s, where is the pole, and how does the 95% time change? (b) For the tank model $\tau=AR$ and $K=R$, what happens to $K$, $\tau$, and the 63.2% time if the tank area $A$ doubles while $R$ is unchanged? (c) Explain why a tank with twice the cross-sectional area, at the same outflow resistance, would take longer to respond under the same pump step.

## Sources

The treatment follows the first-order material in Nise, *Control Systems Engineering*, chapter 4 section 3; Ogata, *Modern Control Engineering*, chapter 5 section 2; Dorf and Bishop, *Modern Control Systems*, chapter 5 sections 2–3; Burns, *Advanced Control Engineering*, chapter 3 section 5; and Sundaram’s ECE 380 notes, chapter 7 section 1. The tank example, synthetic data, figure, exercises, and solutions are original to this project. No figure or exercise is copied from those sources.
