# Polynomial profile of the actual canonical deficit

The actual all-spin positive moment for the minimum-energy initializer can be compared, below the required cap, with a finite row-polynomial profile. The construction uses the full shaped inverse in three solves and retains every arithmetic coefficient. It truncates the canonical source and the physical output series with explicit remainder bounds; it does not truncate or replace the operator being inverted.

For \(\kappa=.15\), \(\beta=.36\), the resulting comparison satisfies
\[
\limsup_{a\to\infty}\frac1a
\log|\mathcal M_a^*-\mathcal P_a|
\le6.533300265459\ldots
<7.539822368615\ldots.
\]
Thus the requested strict cap is equivalent for the actual moment and the finite profile. The remaining coefficients are signed full-inverse moments. They have not been numerically evaluated or proved to give that cap.

The [entry](../ENTRY.md) was reread in full. The actual initializer, its complete minimum-energy anchor, and its compact realization are [minimum energy anchor](minimum-energy-anchor.md). The positive source truncation is [canonical source truncation](canonical-source-truncation.md). The accepted kernel and its continued arithmetic term are [canonical completion](../input/paper/sections/03-local-repair.tex). Only the new output reduction and its quantitative source-dependent remainder are proved here.

## Exact source polynomial

Set
\[
D=\kappa a,\qquad C=\beta a,\qquad I=\Omega_D,\qquad
g=(D,0),\qquad X=\Omega_C\setminus\Omega_D.
\]
For \(p\ge1\), define the strictly positive coefficient
\[
\gamma_p(a)=
\frac{(2\pi)^{2p}\bigl(a^p-(a-2)^p\bigr)}{(2p)!}.
\]
The exact canonical density and its positive truncation are

$$
\begin{aligned}
\rho_a^{(1)}(E,J)
&=2\sum_{p,q\ge1}\gamma_p(a)\gamma_q(a)
(E+J)^p(E-J)^q,\\
\Pi_N(E,J)
&=2\sum_{\substack{p,q\ge1\\p+q\le N}}
\gamma_p(a)\gamma_q(a)(E+J)^p(E-J)^q.
\end{aligned}
\tag{1}
$$

Every polynomial \(\Pi_N\) retains the factor \(E^2-J^2\), and \(0\le\Pi_N\le\rho_a^{(1)}\) on the physical cone. Use three separate orders:

$$
N=\lceil5a\rceil,\qquad
N_0=\lceil8a\rceil,\qquad
L=\lceil10a\rceil.
\tag{2}
$$

The first truncates the source on \(I\), the second truncates the explicit exterior density and floor, and the third truncates only the output kernel series.

## Three full-band solves

Let \(c(E,J)=c_J\), with \(c_0=-1\) and \(c_J=2d(|J|)\) for \(J\ne0\). Compute

$$
u_N=P_I^{-1}\Pi_N|_I,\qquad
u_c=c-P_I^{-1}R_Ic,\qquad
f_g=P_I^{-1}R_{Ig}.
\tag{3}
$$

The affine vector \(u_c\) is understood as in the minimum-anchor construction. Its constant scalar term is not Hilbert, but \(R_Ic\) is Hilbert and every occurrence of \(R_Ic\) is a convergent integral. The same identities give

$$
\zeta_D|_I=u_c,\qquad
\zeta_g=c_0-t(f_g\,d\omega),\qquad
\tau_N=t(u_N\,d\omega)
=\int_I u_c\,\Pi_N\,d\omega.
\tag{4}
$$

The integral in the last expression is finite: the scalar source polynomial vanishes to order two at zero.

The capacity can also be recovered from this same affine solve. Let \(U_1(E)=(1-4\pi E)e^{-2\pi E}\) on every row. Then
\[
\eta_1=U_1+\mathbf1_Iu_c
\]
is a threshold representer: its complete band response vanishes and its exterior response is \(-\zeta_D\). Hence

$$
\boxed{
\mathfrak c_D=-t\bigl((U_1+\mathbf1_Iu_c)\,d\omega\bigr).
}
\tag{5}
$$

Combine the two scalar terms on \(I\) before integrating; their constants cancel at zero. The exterior Gaussian tail is absolutely summable over all spins. Equation (5) is an exact recipe, not a claim of numerical stability when the exponentially small capacity is obtained by subtraction.

For the prescribed integer \(M_a\), put

$$
d_a=\frac{\tau_N-M_a\zeta_g}{\mathfrak c_D},
\qquad
v_a=-u_N-M_af_g-d_au_c.
\tag{6}
$$

It is useful to write
\[
\Sigma_a=M_a\delta_g+v_a\,d\omega
\]
as a weighted input functional. Its scalar density can have a nonzero constant at zero, so \(\Sigma_a\) is not being claimed to be an ordinary finite measure. The action \(R\Sigma_a\) is nevertheless absolutely defined because the scalar input column vanishes as \(O(\sqrt E)\). Nonzero-spin row masses and all positive energy moments are finite.

Using \(\zeta_D(x)=c_{J_x}-R_{xI}u_c\), the companion's source-truncated comparison density becomes exactly

$$
\boxed{
r_N(x)=\rho_a^{(1)}(x)+d_a c_{J_x}+(R\Sigma_a)(x).
}
\tag{7}
$$

Before the output series is truncated, this retains the full minimum-energy anchor and the exact exterior protected column. The actual protected atom is unchanged throughout; the profile constructed below is only a comparison of continuous densities.

## Explicit row coefficients

For \(p+q\ge1\), define

$$
m_{J',p,q}
=\int_{I_{J'}}(E'+J')^p(E'-J')^q
v_{a,J'}(E')\,d\omega_{J'}(E')
+M_aD^{p+q}\mathbf1_{J'=0}.
\tag{8}
$$

The zeroth moment \(m_{J',0,0}\) is used only for \(J'\ne0\), where it is finite. The scalar zeroth moment is neither required nor assigned a value. Retain also

$$
m_g=M_a\sqrt D+
\int_{I_0}\sqrt{E'}\,v_{a,0}(E')\,\frac{dE'}{E'}.
\tag{9}
$$

Let \(\mathcal Z_{j,J'}(s)\) be the actual Kloosterman zeta function in the accepted kernel. For \(n\ge1\), its series at \(n+1/2\) converges absolutely. The value at \(1/2\) in the following constant term is the original continued coefficient, retained exactly.

Define the finite output expression

$$
\begin{aligned}
\mathcal R_{L,j}(E)
={}&12\mathbf1_{j=0}\sqrt E\,m_g
+2\mathbf1_{j\ne0}
 \sum_{J'\ne0}\mathcal Z_{j,J'}(1/2)m_{J',0,0}\\
&+2\sum_{n=1}^{L}(-1)^n(2\pi)^{2n}
 \sum_{J'}\mathcal Z_{j,J'}(n+1/2)
 \sum_{p+q=n}
 \frac{(E+j)^p(E-j)^q}{(2p)!(2q)!}\,
 m_{J',p,q}.
\end{aligned}
\tag{10}
$$

The input rows in these sums satisfy \(|J'|\le2D\). Formula (10) is obtained by Taylor expansion of the two cosines after keeping their subtraction of one inside the absolutely convergent arithmetic sum. Neither the continued constant nor the scalar rank term is part of the truncation remainder.

All moments in (8) can be formed from the ordinary energy moments on each input row, since the chiral products are polynomials in \(E'\) for fixed \(J'\). Thus \(O(a^2)\) row moments suffice. Their signs are not inferred from positivity of the operator.

## Source-dependent coefficient bound

Write

$$
R_0=4\pi\sqrt{\kappa(1+\kappa)},\qquad
B_0=R_0+4\pi\kappa
=7.104161292929\ldots .
\tag{11}
$$

The coefficient functional obeys

$$
\limsup_{a\to\infty}\frac1a
\log\left(
|d_a|+M_a\sqrt D+
\sum_{J'}\int_{I_{J'}}\sqrt{E'}\,|v_{a,J'}|\,d\omega_{J'}
\right)\le B_0.
\tag{12}
$$

Here is the full-inverse justification. The source polynomial is nonnegative and bounded by \(\rho_a^{(1)}\). Integrating the actual inverse-column estimates against it gives
\[
\sqrt{Q(u_N)}\le e^{R_0a+o(a)}.
\]
This is an absolute column estimate, not an order-preserving property of \(P_I^{-1}\). The identity \(u_N=\Pi_N-R_Iu_N\), followed by directional propagation on \(I\), gives \(\sup_I|u_N|\le e^{B_0a+o(a)}\).

The same propagation bound gives \(\sup_I|f_g|\le e^{4\pi\kappa a+o(a)}\), since its input lies at the scalar band endpoint and its energy has zero exponential rate. The normalized threshold estimate and \(\mathfrak c_D=e^{-8\pi D+o(D)}\) give
\[
\sup_I|u_c|=e^{o(a)},\qquad
|\zeta_g|\le e^{-4\pi\kappa a+o(a)},\qquad
|\tau_N|\le e^{(R_0-4\pi\kappa)a+o(a)}.
\]
For the uniform bound on \(u_c\), use \(R_D(z)\le D\), apply every fixed estimating \(q>4\pi\), and then take \(q\downarrow4\pi\). These inequalities imply the bound for \(d_a\) in (12). The input integral of \(\sqrt{E'}\) is polynomial in \(a\), including the scalar origin and all spin edges, proving the remaining part of (12).

## Output remainder on the whole annulus

For an output \(x=(E,j)\in X\) and an input \(z=(E',J')\in I\), put
\[
A=2\pi\sqrt{(E+j)(E'+J')},\qquad
B=2\pi\sqrt{(E-j)(E'-J')}.
\]
The two shaped support conditions give

$$
A+B\le8\pi\sqrt{CD}=\chi a,
\qquad \chi=8\pi\sqrt{\kappa\beta}
=5.840321293402\ldots .
\tag{13}
$$

More precisely, if \(b'=(E'+\sqrt{E'^2-J'^2})/2\), then
\[
A+B\le8\pi\sqrt{Cb'},\qquad b'\le D.
\]
For every Taylor order \(n\ge1\),
\[
(A+B)^{2n}
\le(\chi a)^{2n}\sqrt{E'/D}.
\]
This last factor is essential: it makes the tail bound integrable against the affine scalar input in (6).

The absolute coefficient of total cosine order \(n\) is at most \((A+B)^{2n}/(2n)!\). Summing the arithmetic denominators uses
\[
|S(j,J';m)|/m\le1,\qquad
\sum_{m\ge1}m^{-2n}\le\zeta(2)<2.
\]
Consequently

$$
\sup_{x\in X}
|(R\Sigma_a)(x)-\mathcal R_{L,j}(E)|
\le
\operatorname{poly}(a)
e^{B_0a+o(a)}
\sum_{n>L}\frac{(\chi a)^{2n}}{(2n)!}.
\tag{14}
$$

For \(L=\lceil10a\rceil\), the ratio of successive terms is eventually below \(1/10\). Stirling's bound therefore proves the rate
\[
\limsup a^{-1}\log
\sum_{n>L}\frac{(\chi a)^{2n}}{(2n)!}
\le20\left(1+\log\frac{\chi}{20}\right).
\]
On \(X\),
\[
R_C(E,J)\le a\sqrt{\beta(\beta-\kappa)},
\]
and its reference volume is \(O(a)\), including the arbitrarily thin physical-edge regions. The weighted output error thus has rate at most

$$
B_0+4\pi\sqrt{\beta(\beta-\kappa)}
+20\left(1+\log\frac{\chi}{20}\right)
=5.940412721326\ldots .
\tag{15}
$$

This bound includes the protected column's continuous output. The direct atom itself is not part of either positive moment.

## Direct density and finite signed-deficit profile

The positive series in (1) and a Chernoff factor \(4^{p+q}\) give
\[
0\le\rho_a^{(1)}-\Pi_{N_0}
\le\operatorname{poly}(a)
\exp\!\left[8\pi\sqrt{ab}-N_0\log4\right],
\qquad b=\frac{E+\sqrt{E^2-J^2}}2.
\]
The weighted action on \(X\) is at most
\[
8\pi\sqrt{b/a}
+4\pi\sqrt{\beta(\beta-b/a)}
-8\log4
\le4\pi\sqrt{\beta(4+\beta)}-8\log4.
\]
Hence the direct density and floor replacement costs at most

$$
4\pi\sqrt{\beta(4+\beta)}-8\log4
=4.653256421258\ldots
\tag{16}
$$

in weighted exponential rate. Its exact vacuum null factors remain in \(\Pi_{N_0}\).

For the fixed floor fraction \(0\le\varepsilon<1\), define

$$
\boxed{
\mathscr D_{a,j}(E)
=(\varepsilon-1)\Pi_{N_0}(E,j)
-d_a c_j-\mathcal R_{L,j}(E).
}
\tag{17}
$$

For every nonzero output spin, this is a polynomial in \(E\) of degree at most \(L\). On the scalar row it is a polynomial plus the explicitly retained \(\sqrt E\) term; the substitution \(E=s^2\) makes it a polynomial of degree at most \(2L\).

Let

$$
\mathcal P_a
=\sum_j\int_{X_j}
e^{4\pi R_C(E,j)}
\bigl(\mathscr D_{a,j}(E)\bigr)_+
\,d\omega_j(E).
\tag{18}
$$

Once the coefficients in (17) are enclosed, the sign intervals in each row are determined by one finite polynomial. There are \(O(a)\) rows and at most \(O(a)\) roots per row. The scalar substitution and the usual \(E=|j|\cosh u\) or \(E=|j|+u^2\) substitution handle the reference measure. This is a finite sign-and-integration target, not a numerical certificate already obtained.

## Comparison with the actual initializer

The source-truncation companion bounds the difference between the exact canonical minimum-anchor response and (7), in the weighted positive moment, by rate
\[
4\pi\sqrt{\kappa(4+\kappa)}-5\log4
+4\pi\sqrt{\beta(\beta-\kappa)}
=6.438408047721\ldots .
\]
The same minimum anchor is used on both sides; the direct exterior \(\rho_a^{(1)}\) is still exact at that step.

Equations (15)–(17) compare (7) with the finite profile. The coefficient of the direct tail in the signed deficit is \(\varepsilon-1\), of absolute value at most one. Thus the 1-Lipschitz property of positive part controls this replacement by (15) and (16).

Finally, the full-MWK source and its explicit six-anchor correction differ from the exact canonical comparison by weighted rate at most \(6.533300265459\ldots\), for this same minimum-energy anchor. Combining these bounds proves

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log|\mathcal M_a^*-\mathcal P_a|
\le6.533300265459\ldots<T_\beta.
}
\tag{19}
$$

In particular,

$$
\boxed{
\limsup a^{-1}\log\mathcal M_a^*<T_\beta
\quad\Longleftrightarrow\quad
\limsup a^{-1}\log\mathcal P_a<T_\beta.
}
\tag{20}
$$

The compact approximation in the minimum-anchor note has the same strict-cap question. No operator arithmetic has been discarded: the three solves use the full \(P_I\), (10) retains the continued constant and scalar rank, and the later arithmetic sums are absolutely convergent exact coefficients.

The finite coefficients in (8), including the capacity normalization, still require accurate full-inverse information. Their signs and the attained growth of (18) remain uncomputed. Equation (19) isolates the actual canonical positive-part question at a precision finer than the required cap; it does not establish a new gap bound.
