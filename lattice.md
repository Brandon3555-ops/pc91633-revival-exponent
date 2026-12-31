# Lattice lemma for the revival exponent

Use the notation of [the main proof](proof.md). In particular $d$ is a degree budget, $P(1)=1$, the coefficients are nonnegative and $P'(1)\le d/w$ with $w>2$. For $0<b<h\le1$ set
$$
 M(b,h)=\frac12\int_b^h\sqrt{\frac{\cos b-\cos t}{\cos t-\cos h}}\,dt.
$$

**Lemma.** The supremum $A_w(h)$ of $-d^{-1}\ln\max_{S_h}|P|$ equals $M(b_*,h)$, where
$$
 \frac{\sin(b_*/2)}{\sin(h/2)}=1-\frac2w .
$$

## 1. A measure on two arcs

On the open unit disk consider
$$
 Q(z)=\sqrt{\frac{1-2z\cos b+z^2}{1-2z\cos h+z^2}},\qquad Q(0)=1.
$$
The ratio under the square root equals $1-2(\cos b-\cos h)z/(1-2z\cos h+z^2)$. Its imaginary part has sign opposite to $\operatorname{Im}z$ for nonreal $z$ in the disk, since
$$
 \operatorname{Im}\frac{z}{1-2z\cos h+z^2}
 =\frac{(1-|z|^2)\operatorname{Im}z}{|1-2z\cos h+z^2|^2}.
$$
The ratio is positive on the real diameter. Take the principal square root, so $\operatorname{Re}Q>0$ and $\operatorname{Im}Q<0$ in the upper half of the disk.

Let $\nu$ have density $\operatorname{Re}Q(e^{it})$ against $dt/(2\pi)$ on the unit circle, using radial values. This is a conjugation-symmetric probability measure with
$$
 Q(z)=\int\frac{\zeta+z}{\zeta-z}\,d\nu(\zeta),\qquad |z|<1. \tag{L1}
$$
Indeed $Q(re^{it})$ converges in $L^{3/2}$ as $r\uparrow1$. Near each denominator root the modulus is bounded uniformly by a constant times the inverse square root of the angular distance to that root, by factoring the denominator. Elsewhere it is bounded. The mean of the real part thus tends to one. Applying the Poisson formula on smaller disks and taking limits gives the real part of (L1). Both analytic sides take value one at zero.

On the circle the ratio under the root is $(\cos t-\cos b)/(\cos t-\cos h)$. On $b<t<h$ the boundary value of $Q$ is
$$
 -i\sqrt{\frac{\cos b-\cos t}{\cos t-\cos h}} .
$$
It is positive real on $0\le t<b$ and $h<t\le\pi$. Hence the support of $\nu$ consists of the central arc $|t|\le b$ and the outer arc $h\le |t|\le\pi$.

## 2. The potential and its radial slope

Write
$$
 U(z)=\int\ln|z-\zeta|\,d\nu(\zeta).
$$
It is continuous everywhere. For clarity, when $z=re^{i\theta}$ is near the circle, $|z-e^{it}|^2=(1-r)^2+4r\sin^2((t-\theta)/2)$. Thus the negative part of the logarithm on a small angular neighborhood is dominated by a constant plus the absolute logarithm of angular distance. Its $L^3$ norm there tends uniformly to zero with the neighborhood size. Hölder's inequality with the $L^{3/2}$ density controls that part, and the remaining integral is continuous by truncation.

For $z=re^{it}$ inside the disk, differentiate the logarithmic integral using (L1) to obtain
$$
 \partial_t U(re^{it})=\tfrac12\operatorname{Im}Q(re^{it}),\qquad
 r\partial_r U(re^{it})=\tfrac12(1-\operatorname{Re}Q(re^{it})).
$$
In fact the logarithmic derivative under the integral is $z/(z-\zeta)$, whose integral is $(1-Q(z))/2$. The angular sign proves $U(z)\le U(|z|)$ inside the disk. The identity
$$
 U(z)=\ln|z|+U(1/\overline z)\qquad(z\ne0)
$$
and continuity give this inequality everywhere.

Integrating the angular derivative and taking radial limits, justified by the same integrable bound as in §1, gives the two boundary levels
$$
 U(e^{it})-U(1)=
 \begin{cases}
 0 & (|t|\le b),\\
 -M(b,h) & (h\le |t|\le\pi).
 \end{cases} \tag{L2}
$$
On the positive radius the derivative formula gives
$$
 \lim_{r\uparrow1}\frac{U(r)-U(1)}{\ln r}
 =\alpha_b=\frac12\left(1-\frac{\sin(b/2)}{\sin(h/2)}\right). \tag{L3}
$$

## 3. Upper bound by comparison

If an allowed polynomial gave a value $a>M(b_*,h)$, choose $0<b<b_*$ close enough to $b_*$ that $a>M(b,h)$, using continuity of the integral (also immediate by the substitution in the main proof). Then
$$
 D(z)=d^{-1}\ln|P(z)|-U(z)+U(1)
$$
is nonpositive on the support of $\nu$, by (L2) and $|P|\le1$ on the unit circle. It is subharmonic off the support, including a removable extension at infinity since $U(z)=\ln|z|+o(1)$ there and $\deg P\le d$. The maximum principle on the sphere cut along the two arcs implies $D\le0$ throughout. Indeed, a positive maximum would be attained off the arcs, forcing constancy there, inconsistent with the boundary upper limits.

For $0<r<1$, Jensen's inequality for the probability coefficients of $P$ now gives
$$
 \tfrac1w\ln r\le \frac{P'(1)}d\ln r\le d^{-1}\ln P(r)\le U(r)-U(1).
$$
Division by $\ln r<0$ and (L3) imply $\alpha_b\le1/w$. This contradicts $b<b_*$. Thus $A_w(h)\le M(b_*,h)$.

## 4. Attainment in the limit with positive coefficients

Use $b=b_*$ from now on. By [Bergweiler and Eremenko, *Distribution of zeros of polynomials with positive coefficients*, Theorem 1](https://www.math.purdue.edu/~eremenko/dvi/saddle13.pdf), $\nu$ is a weak limit of empirical zero measures of polynomials $Q_n$ with positive coefficients. Indeed, it is a conjugation-symmetric probability on the unit circle, its potential with their normalization is exactly $U$, and we proved $U(z)\le U(|z|)$ everywhere. Write $D_n=\deg Q_n\to\infty$, taking powers if necessary. As the limit has full mass one, we also have weak convergence on the sphere.

We record the needed consequences of convergence to avoid assuming continuity of the logarithm at a root. For the empirical measures $\nu_n$ use
$$
 V_n(z)=\int\ln\frac{|z-\zeta|}{\max(1,|\zeta|)}\,d\nu_n(\zeta).
$$
This equals $D_n^{-1}\ln|Q_n(z)|$ plus a constant. Replace the numerator by $\max(s,|z-\zeta|)$ to define $V_{n,s}$ and likewise $U_s$ for the limit. The resulting kernel is continuous for fixed $s>0$ on compact $z$ sets times the sphere, with value zero at $\zeta=\infty$. Thus $V_{n,s}(z_n)\to U_s(z)$ if $z_n\to z$. Letting $s\downarrow0$ yields
$$
 \limsup_n V_n(z_n)\le U(z). \tag{L4}
$$
On each fixed positive radius $r$ we have actual convergence. The circle average of $V_n$ on $|z-r|=s$ equals $V_{n,s}(r)$ by the logarithmic mean identity. Positivity of the coefficients gives $|Q_n(z)|\le Q_n(r+s)\le(1+s/r)^{D_n}Q_n(r)$ on this circle. Therefore
$$
 V_{n,s}(r)-\ln(1+s/r)\le V_n(r)\le V_{n,s}(r).
$$
Let $n\to\infty$ and then $s\downarrow0$ to conclude $V_n(r)\to U(r)$.

It remains to enforce the mean constraint. Put $\epsilon_j=1/j$ and $r_j=e^{-\epsilon_j}$. Take strictly increasing $n=n(j)$ large enough that $V_n$ differs from $U$ at $1$ and $r_j$ by at most $\epsilon_j^2$. Tilt the polynomial by setting
$$
 P_j(z)=Q_n(r_jz)/Q_n(r_j).
$$
Convexity of $t\mapsto\ln Q_n(e^t)$ (its second derivative is a variance) bounds the derivative at $-\epsilon_j$ by the chord slope to zero. Hence
$$
 \frac{P_j'(1)}{D_n}\le \frac{V_n(1)-V_n(r_j)}{\epsilon_j}
 \le \frac{U(1)-U(r_j)}{\epsilon_j}+2\epsilon_j\longrightarrow \frac1w
$$
for the last expression by (L3). Use budget $d_j=\max(D_n,\lceil wP_j'(1)\rceil)$ so $P_j'(1)\le d_j/w$ exactly and $d_j/D_n\to1$.

For each $j$ take an arc maximizer of $|P_j|$. Along any subsequence on which the maximizers converge, apply (L4) at the maximizers multiplied by $r_j$ and use $V_n(r_j)\to U(1)$. By compactness and (L2),
$$
 \limsup_j \frac1{d_j}\ln\max_{S_h}|P_j|\le
 \max_{S_h}U-U(1)=-M(b_*,h).
$$
This proves the lower bound and completes the lattice lemma.
