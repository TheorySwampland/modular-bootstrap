# Signed jet resolution of an integer cutoff collar

A signed physical jet cannot uniformly recover a sharp count across an arbitrarily narrow empty collar at fixed derivative order. The degree required below is proportional to the inverse collar width times the logarithm of the requested accuracy. The statement allows arbitrary signed coefficients and unrestricted overshoot inside the collar. It identifies a missing step in using the [stable integer cutoff](integer-cutoff-collar.md) for arithmetic exclusion; it does not supply such an exclusion or alter the gap bracket.

The [entry](../ENTRY.md) was reread in full. The new argument is an elementary polynomial approximation bound. The [moving-temperature tail estimate](moving-temperature-laguerre-truncation.md) and the integer cutoff collar supply its application scales. No old certificate was replayed.

## Physical response

Let \(A\) be any real linear combination of real and imaginary parts of the mixed crossing derivatives at \((x,y)=(0,1)\), through total order \(N\). For a fixed integer spin \(J\), its primary response has the exact form

$$
q_J(E)=A[K_{E,J}]=e^{-2\pi E}p_J(E),
\qquad \deg p_J\le N.
\tag{SCR-1}
$$

Each differentiation adds at most one spectral factor; the direct and reflected exponentials both equal \(e^{-2\pi E}\) at the self-dual point. This includes the nonlinear coordinate derivatives in the reflected term. No factorial or charge normalization is absorbed into the degree statement. Coefficients may depend arbitrarily on charge and on the chosen functional.

Thus, in \(u=4\pi E\), the response on each row is

$$
q(u)=e^{-u/2}P(u),\qquad \deg P\le N.
\tag{SCR-2}
$$

The theorem below applies to this entire polynomial class, hence also to its genuine odd-Laguerre subspace. Mixed angular derivatives cannot evade a necessary approximation bound on one fixed spin row. The local interval used below must lie in that row's allowed energy domain.

The complete source remains

$$
A[C_a]=q_0(-a)-q_1(1-a)-q_{-1}(1-a)+q_0(2-a),
\tag{SCR-3}
$$

with the responses in the \(E\) convention of (SCR-1). Exact crossing fixes \(\int q_J\,d\mu_J\), summed over rows, to the negative of (SCR-3). The approximation argument does not assume that this source has any fractional separation from an integer.

## Resolution theorem

Suppose \(P\) is real, \(\deg P\le n\), and \(q(u)=e^{-u/2}P(u)\). Let \(0<\delta\le1/2\) and \(0<\epsilon\le1/16\). Assume

$$
\begin{aligned}
|q(u)-1|&\le\epsilon,
&&R-1\le u\le R-\delta,\\
|q(u)|&\le\epsilon,
&&R+\delta\le u\le R+1.
\end{aligned}
\tag{SCR-4}
$$

No bound on \(q\) is imposed inside \((R-\delta,R+\delta)\). Put

$$
d=\left\lceil\log_2\frac8\epsilon\right\rceil.
\tag{SCR-5}
$$

Then

$$
\boxed{
n+d\ge
\frac{\operatorname{arcosh}(1/(6\epsilon))}
     {2\operatorname{arctanh}\delta}
\ge
\frac{\log(1/(6\epsilon))}
     {2\operatorname{arctanh}\delta}.}
\tag{SCR-6}
$$

In particular, the necessary degree has scale

$$
n=\Omega\!\left(\delta^{-1}\log(1/\epsilon)\right)
-O\!\left(\log(1/\epsilon)\right).
\tag{SCR-7}
$$

Here \(\delta\) is measured in \(u\); a physical energy collar of radius \(\delta_E\) has \(\delta=4\pi\delta_E\).

## Proof

Set \(x=u-R\) and \(\widetilde P(x)=e^{-R/2}P(R+x)\). Outside the gap in \([-1,1]\), (SCR-4) gives

$$
|\widetilde P(x)|\le e^{1/2}(1+\epsilon)<2.
\tag{SCR-8}
$$

Let \(T_d(x)=\sum_{k=0}^d(-x/2)^k/k!\). Its Taylor remainder on \([-1,1]\) is bounded by

$$
\|T_d-e^{-x/2}\|_\infty
\le\frac{e^{1/2}2^{-d-1}}{(d+1)!}
<2^{-d}\le\epsilon/8.
\tag{SCR-9}
$$

Consequently \(S=\widetilde P T_d\) approximates the left step by at most \(5\epsilon/4\) outside the gap. The polynomial \(h=1-2S\) approximates \(\operatorname{sign}x\) there by at most \(5\epsilon/2\). Its odd part

$$
r(x)=\frac{h(x)-h(-x)}2=xQ(x^2)
\tag{SCR-10}
$$

has degree at most \(n+d\), and satisfies \(|r(x)-1|\le5\epsilon/2\) on \([\delta,1]\). Therefore

$$
B(s)=1-sQ(s)^2,
\qquad B(0)=1,\qquad \deg B\le n+d,
\qquad
\sup_{\delta^2\le s\le1}|B(s)|\le6\epsilon.
\tag{SCR-11}
$$

The last bound uses \(2(5\epsilon/2)+(5\epsilon/2)^2<6\epsilon\). Chebyshev extrapolation from \([\delta^2,1]\) to zero now yields

$$
1\le6\epsilon
\left|T_{n+d}\!\left(-\frac{1+\delta^2}{1-\delta^2}\right)\right|
=6\epsilon\cosh\!\left(2(n+d)\operatorname{arctanh}\delta\right).
\tag{SCR-12}
$$

For completeness, the extrapolation inequality follows by comparing a polynomial with the Chebyshev polynomial at its consecutive extrema. An exterior value exceeding the displayed bound would give a difference with a zero between every adjacent pair of extrema and another zero at the exterior comparison point, exceeding its degree. Since \(6\epsilon<1\), inversion of the hyperbolic cosine proves (SCR-6).

## Absolute count budget

Suppose a proposed sharp count has no atoms in the collar, the response error is at most \(\epsilon\) on the rest of a controlled spectral band, and that band's total count is at most \(\overline M\). Let \(\tau\) bound the absolute response error outside that band. Then

$$
\left|\int q\,d\mu-\text{sharp count}\right|
\le\epsilon\overline M+\tau.
\tag{SCR-13}
$$

This applies to one row, or to all rows when the pointwise bound is established on each selected row. If the modular prediction for \(\int q\,d\mu\) itself has error at most \(\sigma\), the resulting count interval has radius at most \(\sigma+\epsilon\overline M+\tau\). To certify a radius below \(1/4\) using these bounds, one needs

$$
\epsilon<\frac{1/4-\sigma-\tau}{\overline M},
\qquad \sigma+\tau<1/4.
\tag{SCR-14}
$$

This is an absolute error requirement. A small relative error in a Cardy-size count is insufficient. Better cancellation or information about actual occupied nodes can replace this mass-only estimate; neither is assumed here.

## Consequence for the guaranteed collar

At \(N/a\to C>\pi\), the integer cutoff theorem supplies an empty physical collar of radius at least

$$
\underline\delta_E
=c_C a\exp[-q(C)a],
\qquad q(C)=4\sqrt{\pi C}+2\pi\ell,
\tag{SCR-15}
$$

near \(E=N/\pi\). The displayed count caps on a fixed proportional energy band have logarithm \(\Theta_C(a)\). Using those caps in (SCR-14), with a fixed positive error allowance, requires \(\log(1/\epsilon)\) to grow at least linearly in \(a\). Taking \(\epsilon\) proportional to the reciprocal cap gives \(\log(1/\epsilon)=\Theta_C(a)\); a smaller error only strengthens (SCR-6).

If one asks for a response guaranteed to resolve the collar using only the guaranteed radius \(\underline\delta=4\pi\underline\delta_E\), (SCR-6) requires degree exponential in \(a\), up to polynomial factors. The supplied degree \(N=Ca+o(a)\) is insufficient. This holds despite the ICC statement that, for each prescribed \(p\), a sufficiently large fixed \(C\) gives compact crossing error \(o(\delta_E^p)\). That small defect does not create the missing spectral resolution in the same finite jet space.

The logical scope matters: (SCR-15) is a **lower guarantee**, not an upper bound on an actual collar. No claim is made that every witness has such a narrow largest gap, or that a particular spectrum fails a count test. A wider actual collar, interpolation only at known occupied nodes, or an exposing estimate controlling the approximation error on the spectrum can avoid this uniform two-plateau requirement. The result identifies the additional information needed before the MTL/ICC bounds can be turned into a sharp signed count certificate; it does not reformulate or complete the existing counting hierarchy.
