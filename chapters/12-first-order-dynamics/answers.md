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
   so about 95.0% of the change has occurred, not 100%. The output approaches the final value asymptotically and does not reach it exactly in any finite time. “Complete” is misleading because the remaining 5% still matters in many applications. A more precise statement is “approximately 95% complete at $3\tau$.”

4. **Design.** The final rise is 4 °C. A remaining error of 0.2 °C is
   $$0.2/4.0=0.05$$
   of the final change, so the requirement is the 95% point. A 15 min deadline is 900 s. Therefore
   $$2.996\tau_{\max}\le 900\ \text{s}
     \quad\Rightarrow\quad
     \tau_{\max}\le \frac{900}{2.996}\approx 300\ \text{s}.$$
   With $\tau=250$ s, the 95% time is
   $$250(2.996)\approx 749\ \text{s}\approx 12.5\ \text{min},$$
   so the proposed design passes with time to spare. The answer assumes the same final rise and a first-order response.

5. **Estimate from a test.** The final value is 8 V, so
   $$\frac{5.06}{8}=0.6325,$$
   which is very close to $1-e^{-1}=0.6321$. The reading 5.06 V is therefore approximately the 63.2% point at $t=6$ s, so
   $$\tau\approx 6\ \text{s}.$$
   A direct calculation from $1-e^{-6/\tau}=0.6325$ gives $\tau\approx 5.99$ s. The input step is assumed to start at $t=0$ with zero initial output.

6. **Ramp prediction.** For a first-order system following a ramp of slope $v$,
   $$y(t)\approx Kv(t-\tau)$$
   after the transient. Here $v=0.02$ m/s and $K=1.5$, so the final output slope is
   $$Kv=1.5(0.02)=0.03\ \text{m/s}.$$
   The output lags the command by
   $$\tau=20\ \text{s}.$$
   The corresponding distance behind the scaled command is $Kv\tau=0.6$ m.

7. **Explore with App 12.1.** With $K=2.0$, $u=1.5$, the final value is $Ku=3.0$, independent of $\tau$. Doubling $\tau$ from 4 s to 8 s leaves the final value unchanged, but doubles the times of the 63.2% and 95% landmarks. The 95% time changes from about 12.0 s to about 24.0 s. At the unchanged observation time $t=4$ s, the output falls from about 1.896 to
   $$3.0(1-e^{-4/8})\approx 1.182.$$
   In Practice variant V2, $K=1.5$, $\tau=2.0$ s, $u=2.0$, and the asked time is 6.0 s $=3\tau$. The expected output is about 2.851, which is 95.0% of the final value 3.0.

8. **Sensor-filter judgment.** A filter with $\tau_f=60$ s adds a lag that is one third of the 180 s plant time constant. The measured response is then the response of two first-order lags in series, not a single first-order response. Its 63.2% time will be longer than the tank’s 180 s, so reading that time as the tank constant would estimate too large a $\tau$. A better practical choice is a much faster filter—for example, $\tau_f\le 20$ s, comfortably below the one-fifth rule-of-thumb threshold of 36 s—and a check of the combined response. Alternatively, fit a two-time-constant model to the filtered data. Any quoted tank time constant must state whether it describes the plant alone or the plant plus measurement filter.
