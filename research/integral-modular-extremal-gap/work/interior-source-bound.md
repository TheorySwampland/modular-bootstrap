# Complete source bound at an interior cutoff

The modified source from [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md) satisfies a strict inverse-energy bound on the entire shaped domain with cutoff \(0.281a\). This includes every direction of the actual Hilbert space, every integer-spin row, the full arithmetic kernel, and its scalar rank term. Its root-energy rate is at most

$$
7.530966936497\ldots
<
4\pi\sqrt{.36}
=7.539822368615\ldots .
\tag{1}
$$

The proof uses the exact \(4\pi\) propagation estimate and the spin-dependent source envelope. It does not use completeness of a selected window family or replace the source by its radial part. The remaining full-cutoff obligation is precisely the screened boundary energy added between \(0.281a\) and \(0.36a\). No bound for that remaining contribution is proved here.

The [entry](../ENTRY.md) was read in full. The inputs are [critical response propagation](critical-response-propagation.md), the source envelope in [window transport](window-transport.md), the box estimate in [window block transport](window-block-transport.md), and the exact [shaped cutoff flow](shaped-cutoff-flow.md). The new deduction below awaits independent review.

## Source and actual norm

Keep

$$
\beta=.36,\qquad
\kappa=.15,\qquad
s=.23,\qquad
z=.28,\qquad
B=\beta a .
\tag{2}
$$

Let \(w_a\) be the modified actual compensator defined using \(D_{\rm new}\) and the integer \(M(a)\) in scalar multiplicity cancellation. The complete inverse-only source is

$$
\nu_a
=-\mu^{\rm MWK}_{0<E\le\kappa a}
+M(a)\delta_{(\kappa a,0)}
+w_a\,d\omega .
\tag{3}
$$

The continuous MWK measure includes its full arithmetic remainder. Its separately treated scalar threshold is not an origin atom in (3).

The accepted properties of this source are

$$
\begin{aligned}
\operatorname{supp}w_a
&\subset\{sa\le E\le za,\ |J|\le\kappa a\},\\
|w_{a,J}(E)|
&\le \operatorname{poly}(a)e^{-\eta a}H_{a,J}(E),\\
H_{a,J}(E)
&=\epsilon(a+E+1)^{-10}
\exp\!\left[
2\pi\bigl(\sqrt{a(E+J)}+\sqrt{a(E-J)}\bigr)
\right],\\
\lim_{a\to\infty}a^{-1}\log M(a)
&=4\pi\sqrt\kappa ,
\end{aligned}
\tag{4}
$$

where \(\eta>0\) is fixed. The finite denominator augmentation preserves these exponential estimates. The argument below discards the favorable factor \(e^{-\eta a}\).

For a cutoff \(C>0\), write

$$
\begin{aligned}
\Omega_C
&=\left\{(E,J):
E\ge|J|,\ E>0,\
\sqrt{E+J}+\sqrt{E-J}\le2\sqrt C
\right\},\\
P_C&=I+R_{\Omega_C},\\
Q_C(f)&=\langle f,P_Cf\rangle,\\
\mathcal F_C(\nu_a)
&=\left\|P_C^{-1/2}(R\nu_a)|_{\Omega_C}\right\|.
\end{aligned}
\tag{5}
$$

These are the full accepted operators. By their finite-measure mapping property and positive invertibility,

$$
\mathcal F_C(\nu_a)
=\sup_{Q_C(f)=1}
\left|\int (Rf)(E,J)\,d\nu_a(E,J)\right|.
\tag{6}
$$

In particular, no Hilbert norm is assigned to the atom in (3).

## Propagation on the source

Set \(C=ba\), where \(b\ge z\) is fixed. Every source point lies in \(\Omega_C\). On its rows, \(|J|\le\kappa a<C\), so critical response propagation applies uniformly. In scaled variables

$$
x=E/a,\qquad j=J/a,
$$

its real-axis estimate is

$$
|(Rf)(ax,aj)|
\le
\operatorname{poly}(a)
\exp\!\left[
4\pi a\sqrt{b^2-bx+j^2/4}
\right]
\sqrt{Q_{ba}(f)} .
\tag{7}
$$

Here \((ax,aj)\) denotes only physical integer-spin points. The row boundary is \(\tau_J(ba)=ba+J^2/(4ba)\), and the square root in (7) is exactly \(\sqrt{ba(\tau_J(ba)-ax)}/a\). The scalar version reconstructs the rank term before the estimate, so (7) includes that term.

Define the entropy and action

$$
A_j(x)=2\pi\left(\sqrt{x+j}+\sqrt{x-j}\right),
\qquad
\mathfrak a_b(x,j)=4\pi\sqrt{b^2-bx+j^2/4}.
\tag{8}
$$

The leading MWK numerator is at most a polynomial times \(e^{aA_j(x)}\). Its full remainder obeys

$$
|\rho^{\rm rem}_{a,J}(E)|
\le CaE e^{2\pi\sqrt{aE}},
\qquad
2\pi\sqrt x\le A_j(x).
\tag{9}
$$

Thus the remainder satisfies the same exponential envelope. On a nonzero source row,

$$
\int_{|J|}^{\kappa a}d\omega_J
=\operatorname{arcosh}(\kappa a/|J|)
\le \log(2\kappa a).
\tag{10}
$$

The number of rows is \(O(a)\). On the scalar row,

$$
|\rho^{\rm MWK}_{a,0}(E)|
\le CaE e^{4\pi\sqrt{aE}},
\tag{11}
$$

which cancels the reference factor \(dE/E\) at zero. Equations (7), (9)--(11) therefore control the complete continuous prefix, including its spin edges and its scalar origin, by a polynomial times the largest phase \(A_j(x)+\mathfrak a_b(x,j)\). The target interval is bounded away from every used spin edge because \(s>\kappa\), and (4) gives the same conclusion there.

## Joint spin and energy maximization

For \(0\le |j|\le x\le b\), put

$$
u=\frac{x+\sqrt{x^2-j^2}}2,\qquad
v=\frac{x-\sqrt{x^2-j^2}}2 .
\tag{12}
$$

Then \(u\ge v\ge0\), \(u+v=x\), and \(uv=j^2/4\). In these variables the complete phase is

$$
\frac{A_j(x)+\mathfrak a_b(x,j)}{4\pi}
=\sqrt u+\sqrt{(b-u)(b-v)}.
\tag{13}
$$

This retains the angular dependence of both terms.

For the prefix \(x\le\kappa\), lowering \(v\) to zero gives

$$
\sqrt u+\sqrt{(b-u)(b-v)}
\le F_b(u),
\qquad
F_b(t)=\sqrt t+\sqrt{b(b-t)}.
\tag{14}
$$

The derivative of \(F_b\) is nonnegative for \(t\le b/(1+b)\). Therefore, whenever

$$
\kappa\le\frac b{1+b},
\tag{15}
$$

the full prefix maximum occurs at \(x=\kappa,j=0\), and equals

$$
\max_{|j|\le x\le\kappa}
\bigl(A_j(x)+\mathfrak a_b(x,j)\bigr)
=4\pi F_b(\kappa).
\tag{16}
$$

For the target \(s\le x\le z\), suppose in addition that

$$
\frac b{1+b}\le s,
\qquad
b(b-s)\ge s^3.
\tag{17}
$$

If \(u\ge s\), (14) and the decrease of \(F_b\) on \([s,b]\) give an upper bound \(F_b(s)\). If \(u<s\), then \(v=x-u\ge s-u\), and \(u\ge s/2\). Consequently,

$$
\sqrt u+\sqrt{(b-u)(b-v)}
\le G_b(u)
:=\sqrt u+\sqrt{(b-u)(b-s+u)} .
\tag{18}
$$

On \([s/2,s]\), the quadratic inside the second square root is nonnegative and concave. Hence \(G_b\) is concave. Its left derivative at the right endpoint is

$$
G_b'(s)
=\frac1{2\sqrt s}
-\frac{s}{2\sqrt{b(b-s)}}
\ge0
\tag{19}
$$

by the second condition in (17). Concavity implies \(G_b'(u)\ge G_b'(s)\ge0\) throughout that interval. Thus (18) is at most \(G_b(s)=F_b(s)\). Equality is attained at \(x=s,j=0\). We have proved

$$
\max_{\substack{s\le x\le z\\ |j|\le x}}
\bigl(A_j(x)+\mathfrak a_b(x,j)\bigr)
=4\pi F_b(s).
\tag{20}
$$

The actual restriction \(|j|\le\kappa\) only shrinks this set and still includes the maximizer. In particular, replacing the spin-dependent source envelope by its scalar upper bound before maximization is unnecessary.

## Complete interior estimate

Combining (6)--(20) gives the general bound

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\mathcal F_{ba}(\nu_a)
\le
4\pi\max\{F_b(\kappa),F_b(s)\},
}
\tag{21}
$$

provided \(b\ge z\) and (15), (17) hold. The integer atom in (3) is included: its multiplicity has rate \(4\pi\sqrt\kappa\), so its rate after (7) is exactly the first term on the right. There is no use of sign cancellation in this estimate.

At \(b=.281\), the two rates are

$$
\begin{aligned}
4\pi F_{.281}(\kappa)
&=7.277942524330\ldots,\\
4\pi F_{.281}(s)
&=7.530966936497\ldots .
\end{aligned}
\tag{22}
$$

All conditions hold:

$$
\kappa<\frac{.281}{1.281}<s,\qquad
.281(.281-s)-s^3=.002164>0.
\tag{23}
$$

This proves (1), with a margin \(0.008855432117\ldots\). At \(b=z=.28\), the target rate is \(7.513492655368\ldots\), with margin \(0.026329713247\ldots\).

More generally, the same argument gives a strict bound for every

$$
z\le b<
b_{\max}
:=
\frac{s+\sqrt{s^2+4(\sqrt\beta-\sqrt s)^2}}2
=.281508910279\ldots .
\tag{24}
$$

On this interval the target term dominates the prefix term and the hypotheses above hold. The favorable box margin in (4) could enlarge this interval slightly; it is not needed for (1).

## Exact remaining collar

Keep the source (3) fixed while the cutoff varies. Let

$$
\begin{aligned}
K_t(x,y)
&=R(x,y)
-\langle R(\,\cdot\,,x),
P_t^{-1}R(\,\cdot\,,y)\rangle_{\Omega_t},\\
h_t(x)&=\int K_t(x,y)\,d\nu_a(y),\\
x_J(t)&=\left(t+\frac{J^2}{4t},J\right).
\end{aligned}
\tag{25}
$$

The exact cutoff-flow identity gives

$$
\boxed{
\mathcal F_{\beta a}(\nu_a)^2
=\mathcal F_{.281a}(\nu_a)^2
+\int_{.281a}^{\beta a}\frac{dt}{t}
\sum_{|J|<2t}|h_t(x_J(t))|^2 .
}
\tag{26}
$$

Thus a strict root-energy bound below \(4\pi\sqrt\beta\) for the last integral is now equivalent to that bound for the complete final inverse norm. The first term is already controlled on the whole infinite-dimensional interior space by (21), rather than only on a collection of windows.

The screened source \(h_t\) is not the original density \(w_a\), and the box bound in (4) has not been proved for it. Positivity of the quadratic form also does not make the screened kernel entrywise positive. Neither fact permits applying the preceding absolute-envelope argument directly to the integral in (26).

This leaves a concrete all-mode obligation on a smaller interval of cutoff values. It does not settle the final inverse norm, its augmented threshold coordinate, a new positive initializer, or the sharp integral primary gap.

The later [actual collar obstruction](pade-collar-obstruction.md) combines this strict interior upper bound with the radial-window lower theorem. For this fixed source, the integral in (26) has square-root lower rate at least \(7.8814\), above the desired cap. The interior bound remains valid, and the failure is localized in the screened outer collar.
