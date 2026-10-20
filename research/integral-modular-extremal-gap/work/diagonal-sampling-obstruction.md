# Lower bound for the actual diagonal sample cost

The natural diagonal Bessel criterion cannot prove the required complete-energy bound for the present cut-cancelling scalar source. Its coefficient cost has lower exponential rate

$$
\boxed{
7.89759675383\ldots
>4\pi\sqrt\beta
=7.53982236861\ldots .
}
\tag{1}
$$

This is a lower bound for the explicit diagonal sample criterion, not for the actual inverse energy or the signed sample contraction. It uses the actual source coefficients and the complete actual positive-zero sequence. In particular, estimating their square sum through the positive Padé quadratic measure cannot evade this lower bound: a further improvement must retain correlations in the physical sample response, or change the transport/source.

The coefficients in this note are those of the exactly defined raw rational transport \(\mathcal T=\Pi_B P_a^{-1}\mathsf P_N(P_a\,\cdot\,/\Pi_B)\), paired with the full MWK source and its allowed gap multiplicity. They are also the scalar coefficients of the new directly defined shifted transport when its scalar denominator is retained. Their signs and lower bounds are not asserted for the older compensator weighted by the actual kernel window \(q_{\beta,0}\). A small actual-to-raw error in the complete energy norm would not by itself transfer a lower bound for this diagonal coefficient cost.

The [entry](../ENTRY.md) was read in full. The inputs are the exact coefficient and uniform scalar residual in [shifted response sampling](shifted-response-sampling.md), the [uniform derivative bound](window-derivative-bound.md), and the comparison of actual discrete rational norms with continuous ones in [resolvent sampling](resolvent-sampling.md). The proof below is new and awaits independent review.

## Actual coefficient and cost

Use the scalar row of the current retained raw transport, including the allowed integer gap multiplicity chosen to cancel its scalar cut. Keep

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad
c=.255,\quad d=.025,\quad
p_0=\frac{\beta-c}{d}=\frac{c-\kappa}{d}=4.2,\\
B=\beta a,\quad g=\kappa a,\quad
p_k=\frac{E_k(B)/a-c}{d}>p_0,\quad
N/a\longrightarrow\nu=.2272.
\end{gathered}
\tag{2}
$$

Here \(N\) is the actual Legendre projection degree. The scalar denominator \(P_a(E)\) is the one used in the multiplicity construction, with \(\deg P_a\le N\). Its normalization is irrelevant. Define

$$
\mathcal P_a(p)
=\frac{P_a(a(c+dp))}{P_a(g)},
\qquad
\mathcal P_a(-p_0)=1,\qquad
\deg\mathcal P_a\le N.
\tag{3}
$$

Let \(d_k\) be the exact scalar coefficient in the positive-zero interpolation of the source after transport. Fix any observation power \(q>3\), and put

$$
w_k^{(q)}
=\left(\frac B{E_k}\right)^q
\frac{E_{k+1}-E_k}{E_k},
\qquad
\mathcal C_a^2
=\sum_{k\ge1}\frac{|d_k|^2}{w_k^{(q)}}.
\tag{4}
$$

This is precisely the scalar part of the diagonal coefficient cost supplied by [the physical sample Bessel bound](physical-sample-bessel.md). A divergent sum already fails that criterion; the estimates below also cover this possibility.

The exact source formula is

$$
d_k=(-1)^N
\frac{P_a(E_k)}{\Pi_B'(E_k)}
t_{E_k}(g)\,[M-M_{E_k}],
\tag{5}
$$

where

$$
t_{E_k}(g)
=\frac{\Pi_B(g)}{P_a(g)}
\frac{N+1}{E_k-g}
P_N(p_0)Q_N(p_k)
\left[
\frac{P_{N+1}(p_0)}{P_N(p_0)}
+\frac{Q_{N+1}(p_k)}{Q_N(p_k)}
\right].
\tag{6}
$$

The uniform result proved in the scalar source comparison is

$$
M-M_{E_k}
=\exp[(4\pi\sqrt\kappa+o(1))a]>0
\quad\text{uniformly for every }k\ge1.
\tag{7}
$$

Its proof uses a uniformly occupied fixed interval of the positive scalar cut measure; it is not merely a fixed-\(k\) estimate or a macroscopic truncation.

## Uniform lower envelope

Write \(h(p)=\operatorname{arcosh}p\). For \(p\ge p_0\), the positive integral

$$
Q_N(p)=
\int_0^\infty
\left(p+\sqrt{p^2-1}\cosh t\right)^{-N-1}dt
\tag{8}
$$

gives the uniform bound

$$
Q_N(p)\ge
\frac{c}{\sqrt{N+1}}e^{-(N+1)h(p)}.
\tag{9}
$$

Indeed, integrate over \(0\le t\le(N+1)^{-1/2}\); the denominator there is at most \(e^{h(p)}(1+Ct^2)\), with \(C\) independent of \(p\). The standard positive integral for \(P_N\), restricted to the analogous interval near its maximum, likewise gives

$$
P_N(p_0)\ge
\frac{c}{\sqrt{N+1}}e^{Nh(p_0)}.
\tag{10}
$$

The bracket in (6) is bounded below by one. The positive-zero product action and the new uniform zero-derivative estimate are

$$
\begin{aligned}
\Pi_B(g)
&=\exp\!\left[
4\pi a\bigl(\sqrt{\beta(\beta-\kappa)}-\beta\bigr)+O(1)
\right],\\
|\Pi_B'(E_k)|
&\le C(1+a)^D(1+p_k)^D e^{-4\pi\beta a},
\end{aligned}
\tag{11}
$$

for a fixed integer \(D\). These statements retain the normalization \(\Pi_B(0)=1\).

Combining (5)–(11), and absorbing \(E_k-g=ad(p_k+p_0)\) and \(e^{-h(p_k)}\) into a fixed polynomial weight, yields a fixed \(D_1\) and a sequence \(\epsilon_a\to0\) such that

$$
\boxed{
|d_k|
\ge
a^{-D_1}e^{(R_0-\epsilon_a)a}
|\mathcal P_a(p_k)|
e^{N[h(p_0)-h(p_k)]}
(1+p_k)^{-D_1},
}
\tag{12}
$$

simultaneously for all \(k\), where

$$
R_0
=4\pi\left[
\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}
\right]
=8.32211508423\ldots .
\tag{13}
$$

At a root of \(\mathcal P_a\), both sides of (12) vanish. No division by that root value occurs.

The actual zero count gives \(w_k^{(q)}\le C/B\). Also,

$$
e^{h(p)}=p+\sqrt{p^2-1}\le2(p+1).
\tag{14}
$$

Choose a fixed integer \(D_2\) large enough to absorb all fixed powers of \(1+p\) in the square of (12), and set

$$
L=N+D_2.
\tag{15}
$$

It follows that

$$
\mathcal C_a^2
\ge
a^{-D_3}e^{2(R_0-\epsilon_a)a}
e^{2N[h(p_0)-\log2]}
\sum_{k\ge1}
\frac{|\mathcal P_a(p_k)|^2}
{(p_k+1)^{2L+1}},
\tag{16}
$$

for another fixed \(D_3\). This inequality has not replaced the actual denominator by a trial denominator. It is a lower bound valid for the actual polynomial, and in fact for every polynomial satisfying (3).

## Actual discrete norm and an exact evaluation constraint

Since \(L/a\to.2272<\sqrt{p_0+1}/8\), the established actual-node sampling comparison applies to numerator degree at most \(L\). Its positive weights \(h_{k,a}\) are bounded above and below, so (16) has the lower bound

$$
\sum_{k\ge1}
\frac{|\mathcal P_a(p_k)|^2}{(p_k+1)^{2L+1}}
\ge
ca\int_{p_0}^\infty
\frac{|\mathcal P_a(p)|^2}
{(p+1)^{2L+1}\sqrt{p-p_0}}\,dp.
\tag{17}
$$

Thus the entire actual discrete sequence is retained. Weak convergence of its measure would not suffice for (17), since the degree grows linearly in \(a\).

Put

$$
\ell=\frac1{p_0+1},\qquad
y=\frac1{p+1},\qquad
q_a(y)=y^L\mathcal P_a(1/y-1).
\tag{18}
$$

This is a polynomial of degree at most \(L\). The continuous integral in (17) becomes exactly

$$
\sqrt\ell\int_0^\ell
\frac{|q_a(y)|^2}{\sqrt{y(\ell-y)}}\,dy.
\tag{19}
$$

The source normalization (3) gives a value outside this interval:

$$
y_*=-\frac1{p_0-1},\qquad
q_a(y_*)=y_*^L.
\tag{20}
$$

The orthogonal basis of the arcsine norm in (19) consists of
\(1/\sqrt\pi\) and \(\sqrt{2/\pi}\,T_j(2y/\ell-1)\), \(1\le j\le L\). At \(y_*\), define

$$
x_*=\frac{2y_*}{\ell}-1
=-\frac{3p_0+1}{p_0-1},
\qquad
G_*=\operatorname{arcosh}|x_*|.
\tag{21}
$$

Its evaluation kernel satisfies

$$
K_L(y_*,y_*)\le C e^{2LG_*},
\tag{22}
$$

because \(|T_j(x_*)|=\cosh(jG_*)\) and their squared sum is geometric. Cauchy–Schwarz for this exact polynomial basis and (20) prove

$$
\left(
\int_0^\ell
\frac{|q_a(y)|^2}{\sqrt{y(\ell-y)}}\,dy
\right)^{1/2}
\ge c|y_*|^L e^{-LG_*}.
\tag{23}
$$

This estimate is independent of the Padé zero distribution. Orthogonality may make the actual norm larger, but cannot violate its prescribed value at \(y_*\).

## Explicit lower rate

Take square roots in (16), then use (17)–(23). Since \(L=N+O(1)\), all fixed-degree and polynomial factors have zero exponential rate. Therefore

$$
\begin{aligned}
\liminf_{a\to\infty}\frac1a\log\mathcal C_a
&\ge R_0-\nu\Gamma,\\
\Gamma
&=G_*-h(p_0)+\log2-\log|y_*|\\
&=
\operatorname{arcosh}\frac{3p_0+1}{p_0-1}
-\operatorname{arcosh}p_0
+\log\!\bigl(2(p_0-1)\bigr).
\end{aligned}
\tag{24}
$$

At the current parameters,

$$
\begin{aligned}
\Gamma&=1.868478566901\ldots,\\
R_0-.2272\Gamma&=7.897596753838\ldots,\\
R_0-.2272\Gamma-4\pi\sqrt\beta
&=0.357774385223\ldots>0.
\end{aligned}
\tag{25}
$$

The comparison has a wide margin; the coarse elementary bounds
\(R_0>8.3\), \(\Gamma<2\), and \(4\pi\sqrt\beta<7.54\) already give a positive gap larger than \(0.3\). For the middle bound, use
\(\operatorname{arcosh}(4.25)-\operatorname{arcosh}(4.2)<.0125\) and \(\log(6.4)<1.9\). Thus the strict conclusion does not depend on the displayed decimal precision.

The polynomial prefactor \(B^{5/2}\) in the Bessel criterion does not change (24). The scalar contribution alone therefore prevents that particular coefficient criterion from falling below the initialization cap. This conclusion uses the actual coefficients after the scalar-cut multiplicity adjustment, not independent arbitrary samples or a generic entire-function counterexample.

The physical response samples need not independently saturate this diagonal estimate. Their signs and correlations can lower the norm of their actual contraction, and the complete positive form may exploit precisely those relations. No lower bound for that contraction follows from (24). The conclusion identifies the additional mechanism that is required: a bound using the signed sample covariance, rather than only the natural diagonal square sum.
