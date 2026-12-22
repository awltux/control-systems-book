# Answers — Chapter 12 First-Order Dynamics

These are draft worked answers for the pilot. The final book may move them into the answer appendix.

1. **Concept check.** The rate of change is proportional to the remaining gap between the current level and the final level. At the start the gap is large and the outflow is small, so the net inflow and the rate are largest. As the level rises, outflow increases and the gap shrinks, so the net inflow and the rate fall. The pump is still on; the balance changes.

2. **Calculate.** Here $Ku = (1.5)(2.0)=3.0$ °C and $\tau=120$ s.

   - (a) Final temperature: $18+3.0=21.0$ °C.
   - (b) At $t=2$ min $=120$ s $=\tau$:
     $$y(120)=3.0(1-e^{-1})\approx 1.896\ \text{°C},$$
     so the temperature is about $18+1.896=19.896$ °C.
   - (c) 95% time:
     $$t_{95}=-\tau\ln(0.05)\approx 120(2.996)=359.5\ \text{s}\approx 5.99\ \text{min}.$$
     The temperature at that time is about $18+0.95(3.0)=20.85$ °C.
   - (d) Initial rate: $Ku/\tau=3.0/120=0.025$ °C/s.

3. **Diagnose.** At $t=3\tau$,
   $$1-e^{-3}\approx 0.9502,$$
   so about 95.0% of the change has occurred, not 100%. The output approaches the final change asymptotically and does not reach it exactly in any finite time. “Complete” is misleading because the remaining 5% still matters in many applications. A more precise statement is “approximately 95% complete at $3\tau$.”

4. **Design.** The final rise is 4 °C. A remaining error of 0.2 °C is
   $$0.2/4.0=0.05$$
   of the final change, so the requirement is the 95% point. A 15 min deadline is 900 s. Therefore
   $$2.996\tau_{\max}\le 900\ \text{s}
     \quad\Rightarrow\quad
     \tau_{\max}\le \frac{900}{2.996}\approx 300.4\ \text{s}.$$
   With $\tau=250$ s, the 95% time is
   $$250(2.996)\approx 749\ \text{s}\approx 12.5\ \text{min},$$
   so the proposed design passes with time to spare. The answer assumes the same final rise and a first-order response.

5. **Estimate from a test.** The output approaches 8 V, and
   $$\frac{5.06}{8}=0.6325,$$
   which is very close to $1-e^{-1}=0.6321$. The reading 5.06 V is therefore approximately the 63.2% point at $t=6$ s, so
   $$\tau\approx 6\ \text{s}.$$
   A direct calculation from $1-e^{-6/\tau}=0.6325$ gives $\tau\approx 5.99$ s. The input step is assumed to start at $t=0$ with zero initial output.

6. **Ramp prediction.** For a first-order system following a ramp of slope $v$,
   $$y(t)\approx Kv(t-\tau)$$
   after the transient. Here $v=0.02$ m/s and $K=1.5$, so the asymptotic output slope is
   $$Kv=1.5(0.02)=0.03\ \text{m/s}.$$
   The output lags the gain-scaled command by
   $$\tau=20\ \text{s}.$$
   The corresponding distance behind the gain-scaled command is $Kv\tau=0.6$ m.

7. **Explore with App 12.1 v0.1.0.** Leave the observation time at its default $t=4.0$ s. With $K=2.0$ and $u=1.5$, the **Final value K·u** readout is $Ku=3.0$, independent of $\tau$. Doubling $\tau$ from 4 s to 8 s leaves that readout at 3.0, while:

   - the **Output at t = τ** readout remains 1.896, because it is always 63.2% of the final change;
   - the **Time to 95%** readout doubles from about 12.0 s to about 24.0 s;
   - at the unchanged current time $t=4$ s, the output falls from about 1.896 to
     $$3.0(1-e^{-4/8})\approx 1.180,$$
     and its fraction of the final change becomes 39.3%.

   In Practice variant V2, $K=1.5$, $\tau=2.0$ s, $u=2.0$, and the asked time is 6.0 s $=3\tau$. The expected output is about 2.851, which is 95.0% of the final change 3.0.

8. **Sensor-filter judgment.** A filter with $\tau_f=60$ s has $r=\tau_f/\tau=1/3$. The measured response is then the response of two first-order lags in series, not a single first-order response. Its 63.2% time is about $1.38(180)=249$ s, some 38% above the tank’s 180 s, so reading that time as the tank constant would overestimate $\tau$ by roughly 38%. Even a 20 s filter ($r\approx1/9$) gives an apparent 63.2% time of about 201 s, about 12% high. The rough check $\tau_f\le\tau/5$ (36 s here) is only a screening rule: it still allows about a 22% high 63.2% reading. A better choice for a direct 63.2% estimate is a filter with $\tau_f$ of about 9 s or less (roughly 5% bias), or a fit of the combined two-lag model. Any quoted tank time constant must state whether it describes the plant alone or the plant plus measurement filter.

9. **Simulate.** The analytic values are $y(180)=0.506$ m, $y(540)=0.760$ m, and $y(600)=0.771$ m. Using the stated Euler update:

   | $t$ (s) | Analytic $y$ | Euler, $\Delta t=30$ s | Euler, $\Delta t=15$ s |
   |---:|---:|---:|---:|
   | 0 | 0.000 | 0.000 | 0.000 |
   | 90 | 0.315 | 0.337 | 0.325 |
   | 180 | 0.506 | 0.532 | 0.518 |
   | 360 | 0.692 | 0.710 | 0.701 |
   | 540 | 0.760 | 0.770 | 0.765 |
   | 600 | 0.771 | 0.779 | 0.775 |

   The simulated 63.2% time is about 165 s with $\Delta t=30$ s and about 173 s with $\Delta t=15$ s, against the analytic 180 s. The coarser step makes the response look too fast; halving the step halves the error in the estimate. A coarse simulation can therefore bias an identified time constant. Refine the step, use a more accurate method, or fit the model before quoting $\tau$.

10. **Pole and physical cause.** (a) The pole is at $s=-1/\tau$. For $\tau=0.05$ s it is at $-20\ \text{s}^{-1}$. Increasing $\tau$ to 0.2 s moves the pole to $-5\ \text{s}^{-1}$, closer to the origin. The 95% time increases from about $3(0.05)=0.15$ s to about $3(0.2)=0.6$ s, a factor of four. (b) Since $\tau=AR$ and $K=R$, doubling $A$ while leaving $R$ unchanged leaves $K$ and the final change $Ku$ unchanged, doubles $\tau$, and doubles the 63.2% time. (c) With twice the cross-sectional area, the same net inflow raises the level half as quickly. More water must be stored to reach a given level, so the tank responds more slowly.
