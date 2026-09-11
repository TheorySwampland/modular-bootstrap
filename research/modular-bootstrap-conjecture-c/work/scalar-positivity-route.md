# Scalar positivity and a bounded gap functional

Date: 11 September 2026. Scope: a hypothetical family in the full torus class of the [authoritative statement](../input/source/notes/conjectures/conjectures.tex), with a fixed positive gap margin. This note uses scalar positivity beyond the unitary Eisenstein scattering relation. It constructs a bounded functional and proves a stronger necessary remainder rate. It does not establish the upper norm bound needed to prove Conjecture C.

## Result

Assume

$$
g\geq(1/12+\varepsilon)c,\qquad
\varepsilon>0,\qquad c\longrightarrow\infty.
$$

For the ordinary cutoff remainder and its constant-plus-Eisenstein rate from [the remainder note](remainder-rate-route.md), the new inequality is

$$
\boxed{\Gamma_{\mathrm{nc}}\geq\pi\sqrt{\varepsilon/3}.}
\tag{1}
$$

For \(0<\varepsilon<1/12\), this is strictly stronger than the preceding \(2\pi\varepsilon\) lower bound. The proof uses a finite shift inequality for a positive Laplace measure and the exact scalar norm identity. It applies without parity symmetry, a positive twist gap, or multiplicity integrality.

Equivalently, an upper estimate \(\Gamma_{\mathrm{nc}}\leq\gamma\) would require

$$
\varepsilon\leq\frac{3\gamma^2}{\pi^2}.
\tag{2}
$$

No sufficiently small upper estimate is proved here. A fixed odd-order product of the same gap shifts has also been tested analytically: its optimized exponential rate does not improve (1).

## Scalar mass and the cutoff completion

Put

$$
a=\frac{c-1}{12},\qquad
E=\Delta-a,\qquad
E_0=\varepsilon c+\frac1{12}.
$$

The actual nonvacuum scalar measure is positive and supported on \(E\geq E_0\). Define

$$
B_c(t)=\sqrt t\int_{E\geq E_0}e^{-2\pi Et}\,d\mu_{c,0}(E).
\tag{3}
$$

The scalar sector may be empty; none of the arguments assumes its existence in advance.

Let \(P_{c,\eta}\) be the locally finite cutoff vacuum completion, \(V_c\) the reduced vacuum, and \(R_{c,\eta}=F-P_{c,\eta}\). Write

$$
A_{c,\eta}(t)
=\int_{-1/2}^{1/2}
\bigl[P_{c,\eta}(x+it)-V_c(x+it)\bigr]\,dx.
$$

Then

$$
(R_{c,\eta})_0(t)=B_c(t)-A_{c,\eta}(t).
\tag{4}
$$

The completion saddle used in the angular note extends to every fixed compact interval \([Y,U]\subset(0,\infty)\), provided

$$
0<\eta<\min(Y,1/U).
\tag{5}
$$

Indeed, the identity cutoff equals one throughout the interval. Among the remaining cosets, \(S\) has the unique maximal image height \(1/t\), at \(x=0\). Denominators at least two have height at most \(1/(4t)\); denominator-one translates other than \(S\) have a uniformly smaller maximum on the compact interval. Only finitely many terms contribute. Condition (5) makes the \(S\) cutoff equal to one near its saddle, uniformly in \(t\). The same Gaussian calculation therefore gives

$$
A_{c,\eta}(t)=
\frac{t\,v_0(1/t)}{\sqrt{2a}}
e^{2\pi a/t}[1+O(a^{-1})],
\qquad
v_0(u)=(1-e^{-2\pi u})^2.
\tag{6}
$$

This extension concerns an angular average on a compact height interval. It does not require that the interval itself lie in the fundamental cusp.

## A finite shift with a definite gap sign

Fix \(Y,s,d>0\), and set

$$
I=[Y,Y+d],\qquad q_c=e^{-2\pi E_0s}.
$$

Define a linear functional on scalar functions by

$$
\mathcal L_c[f]
=\int_Y^{Y+d}
\left[
f(t+s)-q_c\sqrt{\frac{t+s}{t}}\,f(t)
\right]dt.
\tag{7}
$$

The gap and positivity imply

$$
\begin{aligned}
B_c(t+s)-q_c\sqrt{\frac{t+s}{t}}B_c(t)
={}&\sqrt{t+s}
\int e^{-2\pi Et}
\bigl(e^{-2\pi Es}-e^{-2\pi E_0s}\bigr)\,d\mu_{c,0}(E)\\
\leq{}&0.
\end{aligned}
$$

Consequently,

$$
\mathcal L_c[B_c]\leq0.
\tag{8}
$$

This is an integrated gap-shift inequality for a completely monotone Laplace transform. It does not differentiate the measure or assume a smooth density.

## Boundedness in the ordinary scalar norm

The functional (7) is bounded in the noncuspidal norm, including its constant component. Define

$$
h_c(u)=
\mathbf1_{[Y+s,Y+d+s]}(u)
-q_c\sqrt{1+s/u}\,\mathbf1_{[Y,Y+d]}(u).
$$

For \(R\in L^2(\mathcal F)\), let

$$
m=\frac3\pi\int_{\mathcal F}R\,d\mu_{\mathrm{hyp}},
\qquad f=R_0-m.
$$

The [exact scalar identity](remainder-rate-route.md#exact-scalar-norm-identity) states

$$
\|\Pi_{\mathrm{nc}}R\|_2^2
=\frac{\pi}{3}|m|^2
+\frac12\int_0^\infty|f(u)|^2\,\frac{du}{u^2}.
$$

Cauchy–Schwarz on these two components gives

$$
|\mathcal L_c[R_0]|
\leq C_c\|\Pi_{\mathrm{nc}}R\|_2,
\tag{9}
$$

where

$$
C_c^2=
\frac3\pi|\mathcal L_c[1]|^2
+2\int_0^\infty u^2|h_c(u)|^2\,du.
\tag{10}
$$

This constant is uniformly bounded in \(c\): the support is a fixed compact positive-height interval and \(0<q_c\leq1\). For example,

$$
\begin{aligned}
|\mathcal L_c[1]|
&\leq d\bigl(1+\sqrt{1+s/Y}\bigr),\\
\int u^2|h_c(u)|^2\,du
&\leq
\int_{Y+s}^{Y+d+s}u^2\,du
+\int_Y^{Y+d}(u^2+su)\,du.
\end{aligned}
$$

The overlap cross term in the last square is nonpositive. The term involving \(m\) in (10) is essential: (7) does not annihilate a constant, so one cannot replace \(\Pi_{\mathrm{nc}}\) by the Eisenstein-only projection in this argument.

## Completion response and exponential rate

Choose

$$
Y>(12\varepsilon)^{-1/2},
\qquad
0<\eta<\min\!\left(Y,\frac1{Y+s+d}\right).
\tag{11}
$$

By (6), uniformly for \(t\in I\),

$$
\begin{aligned}
\frac{
q_c\sqrt{(t+s)/t}\,A_{c,\eta}(t)
}{A_{c,\eta}(t+s)}
={}&
\sqrt{\frac{t}{t+s}}\,
\frac{v_0(1/t)}{v_0(1/(t+s))}\\
&\times
\exp\!\left[
-2\pi s\left(E_0-\frac{a}{t(t+s)}\right)
\right][1+O(a^{-1})].
\end{aligned}
\tag{12}
$$

The exponent is uniformly negative with a fixed margin proportional to \(c\), since

$$
E_0-\frac{a}{t(t+s)}
\geq
c\left(\varepsilon-\frac1{12Y(Y+s)}\right)+O(1).
$$

Thus the subtracted term in (7) is exponentially smaller than the positive term when applied to \(A_{c,\eta}\). The endpoint Laplace estimate gives the explicit response

$$
\boxed{
\mathcal L_c[A_{c,\eta}]
\sim
\frac{(Y+s)^3v_0(1/(Y+s))}
{2\pi\sqrt2\,a^{3/2}}
\exp\!\left(\frac{2\pi a}{Y+s}\right)>0.
}
\tag{13}
$$

The prefactor follows by integrating (6) from \(Y+s\) to \(Y+s+d\): the endpoint width is \((Y+s)^2/(2\pi a)\).

Equations (4) and (8) now imply

$$
\mathcal L_c[(R_{c,\eta})_0]
\leq-\mathcal L_c[A_{c,\eta}].
$$

Together with (9), this is a finite, explicit norm inequality:

$$
\boxed{
\|\Pi_{\mathrm{nc}}R_{c,\eta}\|_2
\geq\frac{\mathcal L_c[A_{c,\eta}]}{C_c}.
}
\tag{14}
$$

For fixed \(Y,s,d,\eta\) satisfying (11), it yields

$$
\liminf_{c\to\infty}\frac1c
\log\!\left(1+\|\Pi_{\mathrm{nc}}R_{c,\eta}\|_2\right)
\geq\frac{\pi}{6(Y+s)}.
\tag{15}
$$

First take the central-charge limit, then \(\eta\downarrow0\) in the definition of \(\Gamma_{\mathrm{nc}}\). Finally let \(Y\downarrow(12\varepsilon)^{-1/2}\) and \(s\downarrow0\), keeping each choice fixed during the earlier limits. This proves (1). No central-charge-dependent height or interchange of those limits is used.

The proof works for every fixed \(\varepsilon>0\). Restricting to \(0<\varepsilon<1/12\) gives precisely the range needed for comparison with the preceding norm criterion and for the conjecture's small-margin question.

## Fixed iterated shifts

There is a limited but exact test of whether repeating this construction improves its rate. Fix an odd integer \(n\geq1\) and fixed \(Y,s,d>0\). Apply the \(n\)-fold shifted difference to the Laplace transform:

$$
\mathcal L_{c,n}[f]
=\int_Y^{Y+d}
\sum_{j=0}^n
\binom nj(-q_c)^{n-j}
\frac{f(t+js)}{\sqrt{t+js}}\,dt.
\tag{16}
$$

For \(B_c\), the spectral kernel contains

$$
e^{-2\pi Et}
\bigl(e^{-2\pi Es}-e^{-2\pi E_0s}\bigr)^n.
$$

It is nonpositive, so \(\mathcal L_{c,n}[B_c]\leq0\). For fixed \(n\), the functional is bounded in the scalar norm by the same argument as (9). Use the cutoff condition

$$
\eta<\min\!\left(Y,\frac1{Y+d+ns}\right).
$$

For the completion, the \(j\)-th integrated term has exponential rate

$$
\lambda_j=
\frac{\pi}{6(Y+js)}
-2\pi\varepsilon s(n-j).
\tag{17}
$$

This is a strictly convex function of \(j\) between the endpoints. Its maximum is therefore attained only at \(j=0\) or \(j=n\). The first endpoint has a negative coefficient because \(n\) is odd. A positive leading completion response can occur only if

$$
\lambda_n\geq\lambda_0
\quad\Longleftrightarrow\quad
Y(Y+ns)\geq\frac1{12\varepsilon}.
$$

But this forces

$$
\lambda_n=\frac{\pi}{6(Y+ns)}
\leq\pi\sqrt{\varepsilon/3}.
\tag{18}
$$

At an endpoint tie, cancellation can lower the rate but cannot raise it. If the negative endpoint dominates, this functional gives no gap violation on the completion at leading exponential order. Thus the optimized bound from this particular fixed odd-order product family is no stronger than (1).

This result does not cover arbitrary linear combinations of bounded scalar functionals, order increasing with \(c\), or moving heights and shifts. There is no claim that all higher-order scalar positivity information has been exhausted.

## Comparison with the available upper bound

The direct thermal estimate in the remainder note gives

$$
\Gamma_{\mathrm{nc}}\leq\Gamma\leq\frac{\pi}{6y_0},
\qquad y_0=\frac{\sqrt3}{2}.
$$

Its upper-bound argument works under every fixed positive margin. Combining it with (1) only gives

$$
\varepsilon\leq\frac1{12y_0^2}=\frac19,
\qquad
\frac1{12}+\varepsilon\leq\frac7{36}.
$$

This is compatible with the small positive margins relevant to C, and is much weaker than the existing published universal all-spin bound. It also matches the scale already reached by conditional scalar localization. The new functional strengthens the necessary norm rate; the available upper estimate remains insufficient.

No inverse-Laplace density exponent is used as a norm exponent. The positive measure enters through the exact shift sign (8), and the norm lower bound follows from the bounded functional (9). This is the additional step absent from an inference based only on the large signed density cancellation in [the scalar-crossing audit](scalar-crossing-route.md).

## Verification and remaining question

An independent reviewer, with a separate check of the norm inequality, accepted the gap sign, completion ratio, endpoint coefficient, all-height cutoff conditions, and successive limits. The fixed odd-order calculation was also checked, including the convexity argument and endpoint signs.

The remaining question is whether more general bounded scalar functionals, or the coupling to all spin sectors and exact multiplicities, can force a norm upper bound or a direct gap contradiction. No such conclusion is established here. The finite shift construction is a concrete necessary inequality within the full problem, not a proof of Conjecture C or an ambient positive-scalar counterexample.
