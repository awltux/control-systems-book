# Using the tables

This appendix is a reference for the transform identities used in the book. It
collects the one-sided Laplace pairs and operational rules used by Chapters 4, 5,
and 7, then adds the z-transform pairs and rules needed by the later
discrete-time chapters. The tables are standard identities compiled for this
project; no source table is copied.

Use the tables with the conventions below. An entry is a model of a mathematical
operation, not a substitute for checking the algebra, the initial conditions, the
signs, or the units.

## B.1 Laplace conventions

The one-sided Laplace transform is

$$
F(s)=\mathcal{L}\{f(t)\}
=\int_{0^{-}}^{\infty} f(t)e^{-st}\,dt,
\qquad s=\sigma+j\omega.
$$

The signal $f(t)$ is zero for $t<0$. The lower limit $0^{-}$ means the value just
before $t=0$. Chapter 5 writes the lower limit as $0$ and the initial value as
$f(0)$; when there is no jump at the origin the two conventions agree. This
appendix uses $0^{-}$ so that the differentiation rule includes an origin
discontinuity correctly. For example, $u(t)$ jumps from 0 to 1 at $t=0$, and the
derivative property with $f(0^{-})=0$ gives the transform of $\delta(t)$.

The region of convergence (ROC) is to the right of the rightmost finite pole of
$F(s)$. The transform exists only in that region. The tables below list the
transform where it exists and do not repeat the ROC for each entry.

Unless a note says otherwise:

- $a$, $b$, and $\omega$ are real constants;
- $n=0,1,2,\ldots$;
- $\nu>-1$;
- $T>0$;
- $u(t)$ is the unit step and $\delta(t)$ is the unit impulse;
- $J_0$ and $I_0$ are Bessel functions of the first kind, order zero.

## B.2 Laplace transform pairs

**Table B.1 — Causal Laplace transform pairs.** Every time-domain entry is zero
for $t<0$. The conditions in B.1 apply.

| $f(t)$ | $F(s)$ |
|---|---|
| $\delta(t)$ | $1$ |
| $u(t)$ | $\dfrac{1}{s}$ |
| $t$ | $\dfrac{1}{s^{2}}$ |
| $t^{n}$ | $\dfrac{n!}{s^{n+1}}$ |
| $t^{\nu}$ | $\dfrac{\Gamma(\nu+1)}{s^{\nu+1}}$ |
| $\dfrac{1}{\sqrt{t}}$ | $\dfrac{\sqrt{\pi}}{\sqrt{s}}$ |
| $\dfrac{1}{\sqrt{\pi t}}$ | $\dfrac{1}{\sqrt{s}}$ |
| $e^{-at}$ | $\dfrac{1}{s+a}$ |
| $t e^{-at}$ | $\dfrac{1}{(s+a)^{2}}$ |
| $t^{n} e^{-at}$ | $\dfrac{n!}{(s+a)^{n+1}}$ |
| $\dfrac{e^{-at}}{\sqrt{\pi t}}$ | $\dfrac{1}{\sqrt{s+a}}$ |
| $1-e^{-at}$ | $\dfrac{a}{s(s+a)}$ |
| $e^{-at}-e^{-bt}$ | $\dfrac{b-a}{(s+a)(s+b)}$ |
| $\sin\omega t$ | $\dfrac{\omega}{s^{2}+\omega^{2}}$ |
| $\cos\omega t$ | $\dfrac{s}{s^{2}+\omega^{2}}$ |
| $e^{-at}\sin\omega t$ | $\dfrac{\omega}{(s+a)^{2}+\omega^{2}}$ |
| $e^{-at}\cos\omega t$ | $\dfrac{s+a}{(s+a)^{2}+\omega^{2}}$ |
| $t\sin\omega t$ | $\dfrac{2\omega s}{(s^{2}+\omega^{2})^{2}}$ |
| $t\cos\omega t$ | $\dfrac{s^{2}-\omega^{2}}{(s^{2}+\omega^{2})^{2}}$ |
| $\sinh at$ | $\dfrac{a}{s^{2}-a^{2}}$ |
| $\cosh at$ | $\dfrac{s}{s^{2}-a^{2}}$ |
| $e^{-at}\sinh bt$ | $\dfrac{b}{(s+a)^{2}-b^{2}}$ |
| $e^{-at}\cosh bt$ | $\dfrac{s+a}{(s+a)^{2}-b^{2}}$ |
| $\dfrac{1-\cos\omega t}{\omega^{2}}$ | $\dfrac{1}{s(s^{2}+\omega^{2})}$ |
| $\dfrac{\omega t-\sin\omega t}{\omega^{3}}$ | $\dfrac{1}{s^{2}(s^{2}+\omega^{2})}$ |
| $\dfrac{\sin\omega t-\omega t\cos\omega t}{2\omega^{3}}$ | $\dfrac{1}{(s^{2}+\omega^{2})^{2}}$ |
| $\dfrac{\sin\omega t+\omega t\cos\omega t}{2\omega}$ | $\dfrac{s^{2}}{(s^{2}+\omega^{2})^{2}}$ |
| $\dfrac{t\sin\omega t}{2\omega}$ | $\dfrac{s}{(s^{2}+\omega^{2})^{2}}$ |
| $\dfrac{\sin\omega t}{t}$ | $\arctan\left(\dfrac{\omega}{s}\right)$ |
| $J_0(at)$ | $\dfrac{1}{\sqrt{s^{2}+a^{2}}}$ |
| $I_0(at)$ | $\dfrac{1}{\sqrt{s^{2}-a^{2}}}$ |
| $\delta(t-T)$ | $e^{-sT}$ |
| $u(t-T)$ | $\dfrac{e^{-sT}}{s}$ |
| $e^{-a(t-T)}u(t-T)$ | $\dfrac{e^{-sT}}{s+a}$ |

**Table notes.** For $J_0(at)$ the ROC is $\operatorname{Re}(s)>0$; for
$I_0(at)$ it is $\operatorname{Re}(s)>|a|$. The pair $\sin(\omega t)/t$ uses the
limited form $\lim_{t\to0}\sin(\omega t)/t=\omega$ and the ROC
$\operatorname{Re}(s)>0$. The delayed entries use $T>0$ and zero output before
$t=T$. The Bessel entries are included for later work; Chapters 4, 5, and 7 do not
require them.

## B.3 Operational properties

Let $f(t)$ and $g(t)$ be causal, with transforms $F(s)$ and $G(s)$. The
differentiation entries use $f(0^{-})$ and the values just before the origin.

**Table B.2 — Laplace operational properties.**

| Time-domain operation | Transform |
|---|---|
| $a f(t)+b g(t)$ | $aF(s)+bG(s)$ |
| $f'(t)$ | $sF(s)-f(0^{-})$ |
| $f''(t)$ | $s^{2}F(s)-s f(0^{-})-f'(0^{-})$ |
| $f^{(n)}(t)$ | $s^{n}F(s)-\displaystyle\sum_{k=0}^{n-1}s^{n-1-k}f^{(k)}(0^{-})$ |
| $\displaystyle\int_{0}^{t}f(\tau)\,d\tau$ | $\dfrac{F(s)}{s}$ |
| $f(t-T)u(t-T)$ | $e^{-sT}F(s)$ |
| $e^{-at}f(t)$ | $F(s+a)$ |
| $f(at)$, with $a>0$ | $\dfrac{1}{a}F\left(\dfrac{s}{a}\right)$ |
| $t f(t)$ | $-F'(s)$ |
| $t^{n}f(t)$ | $(-1)^{n}F^{(n)}(s)$ |
| $\dfrac{f(t)}{t}$ | $\displaystyle\int_{s}^{\infty}F(\sigma)\,d\sigma$ |
| $(f*g)(t)=\displaystyle\int_{0}^{t}f(\tau)g(t-\tau)\,d\tau$ | $F(s)G(s)$ |
| $f(t)$ periodic with period $T$ | $\dfrac{1}{1-e^{-sT}}\displaystyle\int_{0}^{T}f(t)e^{-st}\,dt$ |
| Initial value $f(0^{+})$ | $\displaystyle\lim_{s\to\infty}sF(s)$ |
| Final value $f(\infty)$ | $\displaystyle\lim_{s\to0}sF(s)$ |

**Table notes.** The division-by-$t$ entry requires $f(t)/t$ to have a finite
limit at the origin and requires the integral in the right-hand column to
converge. The initial-value theorem assumes the limit exists and is used with a
causal signal. The final-value theorem requires every pole of $sF(s)$ to lie in
the open left half-plane; if $F(s)$ has a pole on the imaginary axis, the final
value theorem does not apply. The periodic-function entry uses the same period
$T$ in the time and transform expressions.

## B.4 Common inverse transforms and partial fractions

**Table B.3 — Common causal inverse transforms.** Here $\omega>0$,
$\omega_d=\omega_n\sqrt{1-\zeta^{2}}$ for the underdamped entry, and $n\ge1$.

| $F(s)$ | $f(t)$ for $t\ge0$ |
|---|---|
| $\dfrac{1}{s}$ | $1$ |
| $\dfrac{1}{s^{n}}$ | $\dfrac{t^{n-1}}{(n-1)!}$ |
| $\dfrac{1}{s+a}$ | $e^{-at}$ |
| $\dfrac{1}{(s+a)^{n}}$ | $\dfrac{t^{n-1}e^{-at}}{(n-1)!}$ |
| $\dfrac{1}{s(s+a)}$ | $\dfrac{1}{a}(1-e^{-at})$ |
| $\dfrac{s}{(s+a)^{2}}$ | $e^{-at}(1-at)$ |
| $\dfrac{1}{s^{2}+\omega^{2}}$ | $\dfrac{\sin\omega t}{\omega}$ |
| $\dfrac{s}{s^{2}+\omega^{2}}$ | $\cos\omega t$ |
| $\dfrac{1}{s(s^{2}+\omega^{2})}$ | $\dfrac{1-\cos\omega t}{\omega^{2}}$ |
| $\dfrac{1}{s^{2}(s^{2}+\omega^{2})}$ | $\dfrac{\omega t-\sin\omega t}{\omega^{3}}$ |
| $\dfrac{1}{(s^{2}+\omega^{2})^{2}}$ | $\dfrac{\sin\omega t-\omega t\cos\omega t}{2\omega^{3}}$ |
| $\dfrac{s}{(s^{2}+\omega^{2})^{2}}$ | $\dfrac{t\sin\omega t}{2\omega}$ |
| $\dfrac{s^{2}}{(s^{2}+\omega^{2})^{2}}$ | $\dfrac{\sin\omega t+\omega t\cos\omega t}{2\omega}$ |
| $\dfrac{1}{(s+a)^{2}+\omega^{2}}$ | $\dfrac{e^{-at}\sin\omega t}{\omega}$ |
| $\dfrac{s+a}{(s+a)^{2}+\omega^{2}}$ | $e^{-at}\cos\omega t$ |
| $\dfrac{1}{s^{2}-a^{2}}$ | $\dfrac{\sinh at}{a}$ |
| $\dfrac{s}{s^{2}-a^{2}}$ | $\cosh at$ |
| $\dfrac{1}{s(s^{2}-a^{2})}$ | $\dfrac{\cosh at-1}{a^{2}}$ |
| $\dfrac{1}{(s+a)^{2}-b^{2}}$ | $\dfrac{e^{-at}\sinh bt}{b}$ |
| $\dfrac{1}{s^{2}+2\zeta\omega_n s+\omega_n^{2}}$, $0<\zeta<1$ | $\dfrac{e^{-\zeta\omega_n t}\sin\omega_d t}{\omega_d}$ |
| $\dfrac{s+\zeta\omega_n}{s^{2}+2\zeta\omega_n s+\omega_n^{2}}$, $0<\zeta<1$ | $e^{-\zeta\omega_n t}\cos\omega_d t$ |
| $\dfrac{1}{(s+\omega_n)^{2}}$ | $t e^{-\omega_n t}$ |

**Partial fractions.** For a proper rational function $F(s)=N(s)/D(s)$, first
factor $D(s)$ into real linear factors and irreducible real quadratics. If
$\deg N\ge\deg D$, divide first; the polynomial quotient produces impulse
derivatives and is not part of the proper remainder. Then use the following
forms.

**Table B.4 — Partial-fraction terms.**

| Factor in $D(s)$ | Term in the expansion | Inverse of the term |
|---|---|---|
| $s+a$ | $\dfrac{A}{s+a}$ | $Ae^{-at}$ |
| $(s+a)^{k}$ | $\displaystyle\sum_{j=1}^{k}\dfrac{A_j}{(s+a)^{j}}$ | $\displaystyle\sum_{j=1}^{k}A_j\dfrac{t^{j-1}e^{-at}}{(j-1)!}$ |
| $(s+a)^{2}+\omega^{2}$ | $\dfrac{B(s+a)+C}{(s+a)^{2}+\omega^{2}}$ | $e^{-at}\left(B\cos\omega t+\dfrac{C}{\omega}\sin\omega t\right)$ |

For a simple real pole at $s=-a$, the coefficient is

$$
A=\left.(s+a)F(s)\right|_{s=-a}.
$$

For a repeated pole, differentiate the regular part; for an irreducible
quadratic, complete the square and use Table B.3. For example,

$$
\frac{s+3}{(s+1)(s+2)}
=\frac{2}{s+1}-\frac{1}{s+2},
$$

so the inverse is $2e^{-t}-e^{-2t}$ for $t\ge0$.

A quadratic with complex roots can be written as

$$
s^{2}+2\zeta\omega_n s+\omega_n^{2}
=(s+\zeta\omega_n)^{2}+\omega_d^{2},
\qquad
\omega_d=\omega_n\sqrt{1-\zeta^{2}}
$$

when $0<\zeta<1$. The two entries in Table B.3 then give the damped
oscillation and its cosine companion. These forms are a reference for later
second-order work; the pilot chapters do not use damping-ratio terminology.

## B.5 z-transform conventions and pairs

The one-sided z-transform is

$$
X(z)=\mathcal{Z}\{x[n]\}
=\sum_{n=0}^{\infty}x[n]z^{-n},
\qquad z\in\mathbb{C}.
$$

The sequence is zero for $n<0$. The region of convergence is the exterior of a
circle in the $z$-plane. In the table, $u[n]=1$ for $n\ge0$ and 0 otherwise;
$\delta[n]=1$ at $n=0$ and 0 otherwise. Unless a note says otherwise, the ROC is
$|z|>1$ for sequences without an exponential factor and $|z|>|a|$ for sequences
containing $a^{n}$. The z-transform is included here because Appendix B in the
outline covers both transforms; the current pilot chapters do not use these
entries.

**Table B.5 — Causal z-transform pairs.**

| $x[n]$ | $X(z)$ |
|---|---|
| $\delta[n]$ | $1$ |
| $\delta[n-k]$, $k\ge0$ | $z^{-k}$ |
| $u[n]$ | $\dfrac{1}{1-z^{-1}}$ |
| $n u[n]$ | $\dfrac{z^{-1}}{(1-z^{-1})^{2}}$ |
| $n^{2} u[n]$ | $\dfrac{z^{-1}(1+z^{-1})}{(1-z^{-1})^{3}}$ |
| $a^{n}u[n]$ | $\dfrac{1}{1-a z^{-1}}$ |
| $n a^{n}u[n]$ | $\dfrac{a z^{-1}}{(1-a z^{-1})^{2}}$ |
| $(n+1)u[n]$ | $\dfrac{1}{(1-z^{-1})^{2}}$ |
| $(n+1)a^{n}u[n]$ | $\dfrac{1}{(1-a z^{-1})^{2}}$ |
| $\cos(\omega n)u[n]$ | $\dfrac{1-z^{-1}\cos\omega}{1-2z^{-1}\cos\omega+z^{-2}}$ |
| $\sin(\omega n)u[n]$ | $\dfrac{z^{-1}\sin\omega}{1-2z^{-1}\cos\omega+z^{-2}}$ |
| $a^{n}\cos(\omega n)u[n]$ | $\dfrac{1-a z^{-1}\cos\omega}{1-2a z^{-1}\cos\omega+a^{2}z^{-2}}$ |
| $a^{n}\sin(\omega n)u[n]$ | $\dfrac{a z^{-1}\sin\omega}{1-2a z^{-1}\cos\omega+a^{2}z^{-2}}$ |

**Table notes.** The sequences are causal. The ROC for the unit-step and
unexponentially scaled trigonometric rows is $|z|>1$; for the rows containing
$a^{n}$ it is $|z|>|a|$. The delayed impulse $\delta[n-k]$ is zero before
$n=k$; for $k>0$ its transform has a pole at the origin.

## B.6 z-transform operational properties

Let $x[n]$ and $y[n]$ be causal sequences with transforms $X(z)$ and $Y(z)$.

**Table B.6 — z-transform operational properties.**

| Time-domain operation | Transform |
|---|---|
| $a x[n]+b y[n]$ | $aX(z)+bY(z)$ |
| $x[n-k]u[n-k]$, $k\ge0$ | $z^{-k}X(z)$ |
| $x[n+k]$ | $z^{k}\left[X(z)-\displaystyle\sum_{m=0}^{k-1}x[m]z^{-m}\right]$ |
| $a^{n}x[n]$ | $X\left(\dfrac{z}{a}\right)$ |
| $n x[n]$ | $-z\dfrac{dX(z)}{dz}$ |
| $\displaystyle\sum_{k=0}^{n}x[k]$ | $\dfrac{X(z)}{1-z^{-1}}$ |
| $(x*y)[n]=\displaystyle\sum_{k=0}^{n}x[k]y[n-k]$ | $X(z)Y(z)$ |
| $x[n]-x[n-1]$ | $(1-z^{-1})X(z)$ |
| Initial value $x[0]$ | $\displaystyle\lim_{z\to\infty}X(z)$ |
| Final value $x[\infty]$ | $\displaystyle\lim_{z\to1}(1-z^{-1})X(z)$ |

**Table notes.** The shift and difference rows assume zero initial history
$x[-1]=x[-2]=\cdots=0$; otherwise the missing initial values add terms. The
final-value theorem requires every pole of $(1-z^{-1})X(z)$ to lie inside the unit
circle except for a possible simple pole at $z=1$, and the final limit must
exist. The advance row is the inverse of the delay row with the same missing
history restored.

## B.7 Sources and scope

The tables were compiled from standard Laplace- and z-transform identities and
checked against the notation in Nise, *Control Systems Engineering*; Ogata,
*Modern Control Engineering*; Dorf and Bishop, *Modern Control Systems*; and
Sundaram's ECE 380 notes. The selection, ordering, table wording, and examples
are original to this project. No source table, figure, or exercise was copied.

The appendix does not replace the derivations in Chapters 4 and 5 or the model
assumptions in Chapter 7. The Laplace entries for damped oscillations and the
second-order denominator are included for later chapters; the pilot chapters do
not use damping-ratio or natural-frequency classifications. The z-transform
section is a reference for the later discrete-time work and is not used in the
current pilot.
