# The sharp revival exponent under a spectral width constraint

**Yaolong Shen · East China Normal University**  
Proposed solution of [Physics Commons PC-91633](https://github.com/OpenRSI-Foundation/physics-commons/issues/15977). Developed with OpenAI GPT-6 via Codex and parallel research agents.

## 1. Answer

For a probability law $\mu$ on $[0,\infty)$ of mean $x$, put $G_\mu(t)=\int e^{-ity}\,d\mu(y)$. Impose $G_\mu(1)=0$ and a support diameter at most $wx$. Write $P_w(x)$ for the infimum of $\sup_{t\ge1}|G_\mu(t)|^2$ under these restrictions. All logarithms are natural.

**Theorem.** For every fixed $w>2$, writing $\delta=1-2/w$,
$$
 \lim_{x\to\infty}\frac{-\ln P_w(x)}{x}
 = w\int_\delta^1\sqrt{\frac{u^2-\delta^2}{1-u^2}}\,du. \tag{1}
$$
The answer for $w=3$ is therefore
$$
 3\int_{1/3}^1\sqrt{\frac{u^2-1/9}{1-u^2}}\,du
 =2.498348127732516\ldots .
$$
Section 5 gives a rational certificate to arbitrary precision for this value.

The main step is the exact solution of a polynomial extremal problem with a mean constraint. A logarithmic potential is constant on two separate arcs of the unit circle. Comparing with it proves a converse. A theorem on zeros of polynomials with positive coefficients realizes the same potential asymptotically. We transfer both inequalities between the circle and continuous time without imposing a finite observation horizon.

## 2. The lattice extremum

For $0<h\le 1$ put $S_h=\{e^{it}:h\le|t|\le\pi\}$ and $L_h=\ln((2\pi-h)/h)$. Define
$$
 A_w(h)=\sup_{d,P} \left(-\frac1d\ln\max_{z\in S_h}|P(z)|\right)
$$
over positive integer budgets $d$ and polynomials $P$ of degree at most $d$ with nonnegative coefficients, $P(1)=1$ and $P'(1)\le d/w$. The [lattice lemma and its proof](lattice.md) give
$$
 A_w(h)=\frac12\int_b^h
 \sqrt{\frac{\cos b-\cos t}{\cos t-\cos h}}\,dt,\qquad
 \sin(b/2)=\delta\sin(h/2),\quad 0<b<h. \tag{2}
$$
Set $s=\sin(h/2)$. Substituting $u=\sin(t/2)/s$ gives
$$
 A_w(h)=s\int_\delta^1 \sqrt{\frac{u^2-\delta^2}{1-u^2}}\,
 \frac{du}{\sqrt{1-s^2u^2}}. \tag{3}
$$

## 3. A converse by randomized rounding

Fix a feasible $\mu$. Translate its support down by its infimum, obtaining a law of $Y\in[0,wx]$ with $\mathbb E Y\le x$. This changes no Fourier moduli. Conditionally on $Y$, round $Y/h$ to an integer $J$ by linear interpolation between its two adjacent integers, preserving its conditional mean. Then the probability generating function $P$ of $J$ is allowed at budget $d=\lceil wx/h\rceil$.

To see the effect at all frequencies, put $\Lambda(u)=(1-|u|)_+$ and $\operatorname{sinc}(v)=\sin(v)/v$ with value one at zero. We have
$$
 \sum_{j\in\mathbb Z}\Lambda(u-j)e^{-ij\theta}
 =\sum_{k\in\mathbb Z}
 \operatorname{sinc}^2((\theta+2\pi k)/2)\ e^{-iu(\theta+2\pi k)}. \tag{4}
$$
Indeed, after multiplication by $e^{iu\theta}$ the left side is periodic in $u$ with period one. Unfold the coefficient of $e^{-2\pi iku}$ to obtain the Fourier integral of the triangular function at $\theta+2\pi k$. The triangle is the convolution of two unit interval indicators centered at zero. The coefficients are absolutely summable. Setting $u=0$ shows their sum is one.

Average (4) at $u=Y/h$. If $h\le|\theta|\le\pi$, every frequency $(\theta+2\pi k)/h$ has absolute value at least one. Reality of the measure gives equal moduli at opposite frequencies. Since the coefficients on the right are nonnegative and sum to one,
$$
 e^{-dA_w(h)}\le\max_{S_h}|P|\le\sup_{t\ge1}|G_\mu(t)|.
$$
In particular $P_w(x)>0$ whenever feasible. Feasibility for $x\ge\pi/2$ follows by shifting an equal mixture at $0,\pi$. Taking infima and passing to the limit superior gives
$$
 \limsup_{x\to\infty}\frac{-\ln P_w(x)}{x}\le\frac{2w A_w(h)}h. \tag{5}
$$

## 4. A construction that suppresses the recurrences

Conversely fix an allowed polynomial and budget, and set $a=-\ln(\max_{S_h}|P|)/d$. For each positive integer $k$ use the following independent energies.

* Add $k$ copies of $hJ$, where $J$ has generating polynomial $P$.
* Add $m=\lceil kda/L_h\rceil$ uniform variables on $[0,h]$.
* Add an equal mixture at $0,\pi$ to enforce exact orthogonality at time one, as in [Chen and Wong, §III.B](https://arxiv.org/abs/2612.33926).

The total mean is at most $x_k=kdh/w+mh/2+\pi/2$ and the width is at most $kdh+mh+\pi\le wx_k$. Thus for every $x\ge x_k$ translation upward gives an admissible law with mean exactly $x$.

For $t\ge1$ set $\theta=ht$. If the angular distance to $2\pi\mathbb Z$ is at least $h$, the first group gives amplitude at most $e^{-kda}$. Otherwise $\theta$ must be within $h$ of a **positive** multiple of $2\pi$. Then
$$
 |\operatorname{sinc}(\theta/2)|\le h/(2\pi-h)=e^{-L_h}
$$
and the second group gives amplitude at most $e^{-kda}$. In both cases this bound holds for the full amplitude at every later time, however large.

For large $x$ use the largest $k$ with $x_k\le x$. Since $x_k=kdh(1/w+a/(2L_h))+O(1)$, we obtain
$$
 \liminf_{x\to\infty}\frac{-\ln P_w(x)}x\ge
 \frac{2wa}{h(1+wa/(2L_h))}.
$$
The right side increases with $a$, so we can replace $a$ there by $A_w(h)$. Now let $h\downarrow0$. By (3) and dominated convergence $A_w(h)=O(h)$ and $2w A_w(h)/h$ tends to the right side of (1). The extra denominator tends to one. This and (5) prove the theorem.

## 5. Computing the constant for width three

Let $m=8/9$ in this section. Substitute $u^2=1-m\sin^2\theta$ in (1). The answer becomes
$$
 3m\int_0^{\pi/2}\frac{\cos^2\theta}{\sqrt{1-m\sin^2\theta}}\,d\theta
 =\frac{2\pi}{3}\sum_{n\ge0}\frac{c_n^2 m^n}{n+1},
 \qquad c_n=\frac{\binom{2n}n}{4^n}.
$$
Indeed the binomial expansion has coefficients $c_n$ and integration by parts gives $\int_0^{\pi/2}\sin^{2n}\theta\cos^2\theta\,d\theta=\pi c_n/(4(n+1))$. Successive summands have ratio below $m$. Bound the remainder by the first omitted term divided by $1-m$. To enclose $\pi$ use the alternating series in the identity $\pi=16\arctan(1/5)-4\arctan(1/239)$, which follows from the tangent addition law and the ranges of these angles. The [short program](rate.py) uses only exact fractions and prints outward-rounded endpoints. Increasing both truncation lengths drives the error to zero.
