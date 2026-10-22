# Variation of the complete contact capacity

The mass-calibrated arc is the unique maximizer of the complete primary capacity within the positive contact family. Its capacity loss under an arc-parameter displacement is quadratic, with explicit uniform constants. This gives a quantitative reason to use a fixed nearby arc in a directed physical certificate, without a parameter scan.

The [entry](../ENTRY.md) was reread in full. This note uses the complete-background Fredholm construction, its continuous adjoint and the calibration theorem. It does not repeat their numerical or analytic checks. The conclusion concerns the exact complete primary problem; the vacuum and real-phase conditions remain separate.

## Parameter and measure

Fix the calibration rectangle

\[
\frac{67}{10000}\le r=\sqrt t\le\frac{69}{10000},\qquad
\frac{419}{500}\le\kappa\le\frac{839}{1000},\qquad
\frac3{10}\le m\le\frac8{25},\qquad
A=\frac r{(1+r)^2}.
\tag{1}
\]

Let \(\nu_m\) be the positive-half line measure of [complete-theta-contact.md](complete-theta-contact.md),

\[
d\nu_m(x)=\frac{\sqrt{m-x^2}}\pi f_m(x^2)\,dx,
\qquad 0<x<\sqrt m,
\]

and let \(n_m=\nu_m([0,1])\). The angular measure is its established pushforward. All derivatives below hold \(t,\kappa\) fixed. The accepted bounds are

\[
f_m(u)>\frac{37}{40}A,\qquad
\|f_m\|_{1/2}<\frac{41}{10}A<\frac{41}{1400},
\qquad 1-48n_m>\frac78.
\tag{2}
\]

The last inequality follows directly from
\(n_m\le m\|f_m\|_{1/2}/4\), rather than from a numerical mass evaluation.

## Endpoint derivative

For an analytic line field \(V(u)\), write \(f=\mathcal E_mV\), using the contact theorem's exact equilibrium map. At fixed \(x\), differentiation of the equilibrium density gives

\[
\partial_m\left[\frac{\sqrt{m-x^2}}\pi
(\mathcal E_mV)(x^2)\right]
=\frac{f(m)}{2\pi\sqrt{m-x^2}}.
\tag{3}
\]

One direct proof applies the coefficient formula for \(\mathcal E_m\) to each monomial of \(V\). Consecutive central-binomial coefficients cancel after differentiation, leaving the endpoint value in (3). The analytic series converges in a fixed neighborhood of the whole parameter interval, so termwise differentiation is valid. Equivalently, the differentiated Cauchy transform is the arcsine conductor transform with coefficient \(f(m)/2\).

This is also differentiation in total variation when the measures are extended by zero to \([0,1]\). The moving endpoint contributes mass \(O(|dm|^{3/2})\), and the displayed interior derivative has the integrable singularity \((m-x^2)^{-1/2}\).

The effective field in the complete problem varies with the measure itself. Put

\[
\sigma_m=\partial_m\nu_m,
\qquad
d\omega_m(x)=\frac{2\,dx}{\pi\sqrt{m-x^2}},
\quad 0<x<\sqrt m.
\]

Here \(\omega_m\) is a probability measure. For a finite signed measure \(\sigma\), define

\[
M_l(\sigma)=\int T_l(1-2x^2)\,d\sigma(x),
\]

\[
\mathcal H_m\sigma
=\frac{\sqrt{m-x^2}}\pi\,
\mathcal E_m\left[
2\sum_{k,l\ge1}b_{kl}t^{k+l}M_l(\sigma)D_k
\right](x^2)\,dx.
\tag{4}
\]

The differentiated self-consistency equation is exactly

\[
\boxed{
(I+\mathcal H_m)\sigma_m
=\frac{f_m(m)}4\,\omega_m .
}
\tag{5}
\]

In particular, differentiating the total mass is not accomplished by holding the root-map feedback fixed. Equation (5) retains that feedback.

The same complete coefficient bounds used for the primal contraction apply in total variation. Indeed, \(|M_l(\sigma)|\le\|\sigma\|_{\rm TV}\), and

\[
\left\|\frac{\sqrt{m-x^2}}\pi g(x^2)\,dx\right\|_{\rm TV}
\le\frac m4\|g\|_{1/2}.
\]

With \(U=1/2\), \(\zeta=2+\sqrt3\), they give

\[
\boxed{
\|\mathcal H_m\|_{{\rm TV}\to{\rm TV}}
\le\frac{2m}{(1-m/U)\zeta}
L_{20}(\zeta t,t)<\frac1{180}.
}
\tag{6}
\]

This is a bound for the complete infinite root map. Consequently, writing \(a_m=f_m(m)/4>0\),

\[
\|\sigma_m-a_m\omega_m\|_{\rm TV}<\frac{a_m}{179},
\qquad
\|\sigma_m\|_{\rm TV}<\frac{180}{179}a_m.
\tag{7}
\]

Integrating the signed measure in (7) proves the uniform strict mass monotonicity

\[
\boxed{
\frac9{40}A<n_m'<\frac{21}{20}A.
}
\tag{8}
\]

For the lower bound, use \(n_m'>(178/179)(37/160)A>9A/40\). The upper bound follows from \((180/179)(41/40)A<21A/20\). Positivity of the entire differentiated measure is neither assumed nor needed.

## Capacity derivative

Use the exact adjoint quantities \(M_m,c_m\), and define

\[
q_m=\kappa-M_m-48c_m,
\qquad
R_m=c_m+(M_m-\kappa)n_m,
\qquad
\mathcal C_m=\frac{2R_m}{1-48n_m}.
\tag{9}
\]

The reward \(R_m\) is the integrated one-sided stationary reward of the contact measure; it includes the central Poisson contribution. Whenever the scale is \(Q=\kappa b/R_m\), the strict complete primary condition is \(\kappa b<\mathcal C_m\). The [whole-radius theorem](complete-theta-radius.md) shows that this condition controls every required primary radius and reflected angle for the limiting measure.

The [calibration theorem](full-modular-calibration.md) proves

\[
c_m'=-M_m'n_m,\qquad
q_m'=-M_m'(1-48n_m)>1,
\]

and a unique \(m_*\in(.305,.315)\) for which \(q_{m_*}=0\). Its derivative estimates also give the convenient upper bound

\[
q_m'<|M_m'|
\le\frac1{2m^{3/2}}+\frac1{20}<\frac{31}{10}.
\tag{10}
\]

Rewrite (9) as

\[
\mathcal C_m=2c_m-\frac{2q_mn_m}{1-48n_m}.
\]

Differentiation cancels the two terms containing \(M_m'n_m\), leaving

\[
\boxed{
\mathcal C_m'
=-\frac{2q_m n_m'}{(1-48n_m)^2}.
}
\tag{11}
\]

By (8) and (10), the capacity strictly increases up to \(m_*\) and strictly decreases after it. Thus

\[
\boxed{
\max_{3/10\le m\le8/25}\mathcal C_m
=\mathcal C_{m_*}=2c_{m_*},
}
\tag{12}
\]

and the maximizer is unique. The calibrated mass equation is therefore an exact variational condition for the complete contact family.

## Quantitative loss

Equations (8), (10), and (2) imply

\[
\frac9{20}A|m-m_*|
<|\mathcal C_m'|
<9A|m-m_*|\qquad(m\ne m_*).
\]

Integrating from \(m_*\) gives

\[
\boxed{
\frac9{40}A(m-m_*)^2
\le 2c_{m_*}-\mathcal C_m
\le\frac92A(m-m_*)^2.
}
\tag{13}
\]

The weak inequalities include \(m=m_*\). In particular a fixed approximate arc loses only quadratic capacity; an exact numerical solution of the calibration equation is unnecessary when the primary budget has more slack than the upper bound in (13).

The reward is positive throughout the rectangle. The established price lower bound gives
\(2c_{m_*}\ge(12/25)A\sqrt{m_*}>6A/25\).
Since \(|m-m_*|<1/50\), equation (13) implies

\[
\mathcal C_m>\frac A5,
\qquad
R_m=\frac{1-48n_m}{2}\mathcal C_m>\frac7{80}A>0.
\tag{14}
\]

Thus every contact arc in the rectangle has a well-defined positive stationary normalization; calibration uniquely maximizes its available primary budget.

## Dual interpretation

At \(m_*\), the calibrated continuous adjoint bounds every positive mixture of nonreal roots in \(|w|\le1/2000\) satisfying the stationary equation and the reference-circle primary inequality by \(\kappa b\le2c_{m_*}\). The limiting contact construction achieves the same primary threshold and obeys the complete radial inequality. Equation (12) identifies the best arc in that construction; the dual inequality already covers mixtures with different radii.

The stationary reward at the limiting contact measure must be interpreted by integration before the radial limit. Replacing it by the pointwise reward of boundary roots would lose the central Poisson term and invalidate this comparison. Establishing an admissible finite positive-width realization with the other physical contour conditions remains a separate step. This note does not identify the sharp spectral constant or improve the achieved coefficient by itself.
