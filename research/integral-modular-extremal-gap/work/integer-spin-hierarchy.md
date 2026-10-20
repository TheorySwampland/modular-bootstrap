# A growing polynomial hierarchy retaining integer spin

Date: 2026-10-20. Status: an exact finite certificate architecture, together with a completeness theorem for polynomial functionals whose leading angular form is strictly positive. Every successful level certifies the whole unbounded energy cone and the complete vacuum sign. Polynomial degree and the number of separately treated integer spins can grow with \(a=(c-1)/12\).

This note does not produce a feasible family improving the current upper bound \(0.11631756\). Its result is a concrete variational problem beyond the fixed-family obstructions: the integer-spin cone is represented by finitely many exact univariate positivity conditions and one compact two-variable tail certificate. It also records why one elementary growing angular candidate fails an exact unbounded-tail test.

The [entry](../ENTRY.md) was read in full. The accompanying [growing Gaussian jet note](growing-jet-variational.md) develops the radial moment problem, its exact crossing constraints, and a solved continuum equilibrium problem. No previous certificate was replayed.

## Exact polynomial crossing space

Use
\[
E=\frac{x_1^2+x_2^2}{2},
\qquad
J=\frac{x_1^2-x_2^2}{2},
\qquad
f_P(x_1,x_2)=e^{-2\pi E}P(E,J).
\tag{1}
\]
The primary cone is
\[
E\ge g,\qquad J\in\mathbb Z,\qquad |J|\le E.
\tag{2}
\]
The Fourier convention is
\[
\widehat f(\xi)=\int_{\mathbb R^2}f(x)e^{-2\pi i x\cdot\xi}\,dx.
\]
Fourier transformation preserves the Gaussian polynomial space. Its action on the polynomial is
\[
\mathcal T P
=\exp\!\left(-\frac{\Delta_x}{4\pi}\right)P(-E,-J),
\tag{3}
\]
where
\[
\Delta_x
=2\partial_E
+2E(\partial_E^2+\partial_J^2)
+4J\partial_E\partial_J.
\tag{4}
\]
The exponential in (3) is a finite sum on every polynomial. One way to derive (3) is to differentiate the exact Fourier transform of a shifted Gaussian; (4) then follows by the chain rule from (1). Thus the crossing condition is the finite system of linear coefficient equations
\[
\boxed{\mathcal T P=-P.}
\tag{5}
\]
Equivalently, \(f_P\) is Fourier odd. Every such Gaussian polynomial is a finite self-dual modular derivative functional: derivatives of the two independent Gaussian parameters generate the polynomial space, and antisymmetrization implements (5). All thermal sums and modular derivatives can be interchanged for these finite Gaussian families.

Spin reversal commutes with \(\mathcal T\). Averaging \(P(E,J)\) and \(P(E,-J)\) preserves (2), (5), and the vacuum action. We may therefore impose
\[
P(E,J)=P(E,-J).
\tag{6}
\]
This is an averaging of a functional, not a parity assumption on the spectrum.

The complete vacuum action is
\[
\mathcal V_a[P]=e^{2\pi a}\,\mathcal B_a[P],
\]
\[
\boxed{
\mathcal B_a[P]
=P(-a,0)
-2e^{-2\pi}P(1-a,1)
+e^{-4\pi}P(2-a,0).
}
\tag{7}
\]
The two level-one nulls and the level-two term are retained. Conditions (2), (5), and \(\mathcal B_a[P]>0\) give a valid modular exclusion. The sign of the Gaussian factor in (1) is positive throughout the real primary cone, so all primary sign work concerns \(P\) itself.

The leading homogeneous part of \(\mathcal T P\), in the variables \(E,J\), is \(P_D(-E,-J)\). Hence every nonzero Fourier-odd polynomial has odd total degree \(D\). The remaining coefficients obey nontrivial lower-degree equations; imposing only odd total degree is insufficient.

## Compact cone with the spin lattice intact

For \(g=\kappa a>0\), put
\[
z=\frac a{a+E},\qquad x=\frac J{a+E}.
\tag{8}
\]
Then
\[
0<z\le\frac1{1+\kappa},
\qquad
|x|\le1-z,
\qquad
\frac{ax}{z}\in\mathbb Z.
\tag{9}
\]
For a polynomial of degree at most \(D\), define the polynomial
\[
\widetilde P_a(z,x)
=\frac{z^D}{a^D}
P\left(\frac{a(1-z)}z,\frac{ax}z\right).
\tag{10}
\]
The formula extends polynomially to \(z=0\). On the original cone it has the same sign as \(P\), and
\[
\widetilde P_a(0,x)=P_D(1,x).
\tag{11}
\]

The closure of (9) contains the full boundary segment \(z=0,\ |x|\le1\). Indeed, every point of that segment is approached by energies tending to infinity and integer spins with \(J/E\) approaching the desired value. Dropping this boundary would omit possible high-energy sign failures.

An exact closed description of the compactified cone uses the adjacent-integer inequalities
\[
\left(x-\frac{k}{a}z\right)
\left(x-\frac{k+1}{a}z\right)\ge0,
\qquad k\in\mathbb Z,
\tag{12}
\]
together with the two geometric inequalities in (9) and \(z\ge0\). At \(z>0\), a real number \(ax/z\) satisfies every inequality in (12) exactly when it is an integer. At \(z=0\), each inequality reduces to \(x^2\ge0\), correctly preserving the full boundary segment.

Keeping only \(-N\le k<N\) in (12) enforces integrality for \(|J|<N\), while allowing all real spins with \(|J|\ge N\). This gives a useful finite hierarchy: exact integer-spin conditions in a bounded spin range, and an analytic continuous-spin condition for the entire remaining tail. No finite energy grid is involved.

## Finite exact certificate

Fix an odd degree bound
\[
D=2n-1
\]
and an integer cutoff \(N\ge0\). Because of (6), it suffices to treat spins \(0,\ldots,N\), followed by the continuous tail \(J\ge N\).

### Integer branch

For \(j=0,\ldots,N\), let
\[
b_j=\max(g,j),\qquad t=E-b_j.
\]
The exact condition
\[
P(E,j)\ge0\qquad(E\ge b_j)
\tag{13}
\]
is equivalent to
\[
P(b_j+t,j)
=v_{n-1}(t)^{\mathsf T}A_jv_{n-1}(t)
+t\,v_{n-1}(t)^{\mathsf T}B_jv_{n-1}(t),
\qquad A_j,B_j\succeq0,
\tag{14}
\]
where \(v_{n-1}(t)=(1,t,\ldots,t^{n-1})^{\mathsf T}\). Equation (14) is the univariate half-line sum-of-squares representation. It follows, for example, by factoring a real polynomial nonnegative on \([0,\infty)\), pairing its nonreal roots, and grouping its real roots; the resulting representation is a sum of squares plus \(t\) times a sum of squares. The degree bounds in (14) are exact for degree at most \(2n-1\).

Zeros of the primary action are allowed in (14). This part of the hierarchy loses no information relative to exact positivity at the selected integer spins.

### Continuous tail

In the variables (8), the tail is the compact polygon
\[
T_{a,g,N}=
\left\{
0\le z\le\frac a{a+g},\quad
\frac Na z\le x\le1-z
\right\}.
\tag{15}
\]
The positive-spin tail with finite energy corresponds to \(z>0\); the boundary \(z=0,\ 0\le x\le1\) controls every direction at infinity.

Write
\[
\begin{aligned}
h_1&=z,\\
h_2&=\frac a{a+g}-z,\\
h_3&=x-\frac Na z,\\
h_4&=1-z-x,\\
h_5&=2-z^2-x^2.
\end{aligned}
\tag{16}
\]
The last inequality is redundant on (15), and explicitly makes the generated quadratic module Archimedean. A finite sum-of-squares identity
\[
\boxed{
\widetilde P_a
=\sigma_0+\sum_{\ell=1}^5 h_\ell\sigma_\ell,
\qquad \sigma_\ell\text{ sums of squares},
}
\tag{17}
\]
certifies nonnegativity throughout the whole tail. At a fixed degree bound \(2R\) on the terms in (17), this is a finite semidefinite system of polynomial coefficient equations.

If \(\widetilde P_a\) is strictly positive on (15), some finite \(R\) gives (17). This is the Archimedean Positivstellensatz; the theorem and its quadratic-module formulation are stated by its author in [Putinar, 2009, p. 382](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.1016/j.crma.2009.02.010.pdf). The redundant ball polynomial in (16) supplies its additional hypothesis, rather than inferring that hypothesis from compactness alone.

### Certificate theorem

**Theorem.** Suppose a polynomial \(P\) satisfies the exact coefficient conditions (5), (6), the finitely many positive semidefinite identities (14), the tail identity (17), and
\[
\mathcal B_a[P]\ge1.
\tag{18}
\]
Then no admissible modular spectrum at that \(a\) can have primary energy gap at least \(g\).

**Proof.** If an allowed integer spin satisfies \(|J|\le N\), its entire energy ray is covered by (14) and spin reversal. If \(|J|\ge N\), its entire energy ray is covered by (15)–(17) and spin reversal. Thus every primary above the proposed gap has nonnegative functional action. Equation (5) makes the sum of the vacuum and primary actions vanish by modular crossing, whereas (7) and (18) make the vacuum action strictly positive. This is a contradiction. All energies are covered, including the unbounded tail. \(\square\)

The normalization \(1\) in (18) is arbitrary: any positive vacuum action can be rescaled to satisfy it. This theorem uses positivity of multiplicities and integral spin; it does not use integral multiplicities.

## Completeness within the polynomial class

The continuous tail does not permanently replace the integer-spin problem by a real-spin relaxation.

**Theorem.** Fix \(a>0\), \(g>0\), and a polynomial \(P\) obeying (5)–(6), of odd degree \(D\). Suppose
\[
P(E,J)\ge0
\quad(E\ge g,\ J\in\mathbb Z,\ |J|\le E),
\tag{19}
\]
and suppose its leading angular form is strictly positive:
\[
\min_{-1\le u\le1}P_D(1,u)>0.
\tag{20}
\]
Then some finite integer cutoff \(N\) and finite tail degree \(R\) give exact certificates (14) and (17). If also \(\mathcal B_a[P]>0\), a rescaling supplies (18).

**Proof.** Uniformly for \(|J|\le E\),
\[
E^{-D}P(E,J)
=P_D(1,J/E)+O(E^{-1}).
\tag{21}
\]
By (20), there is \(E_0\) such that \(P(E,J)>0\) whenever \(E\ge E_0\) and \(|J|\le E\), even for real \(J\). Choose an integer \(N>E_0\). Every point of the finite-energy continuous tail \(E\ge|J|\ge N\) is then strictly positive. Its compactified boundary is strictly positive by (11) and (20). Thus \(\widetilde P_a\) is strictly positive on the compact polygon (15), and the Positivstellensatz supplies (17) at some finite degree.

For each integer \(0\le j\le N\), hypothesis (19) gives (13); the exact univariate theorem supplies (14), including any zeros on that ray. There are finitely many such rays. \(\square\)

Condition (20) is a real scope restriction. The theorem does not assert completeness for functionals whose leading form vanishes in an angular direction, nor a uniform bound on \(N\) or \(R\) as \(a\) grows. In particular it must not be read as proving that \(D,N,R=O(a)\) always suffice.

It nevertheless gives a fully specified growing family:
\[
D(a)=2\lfloor\rho a\rfloor+1,\qquad
N(a)=\lfloor\eta a\rfloor,
\tag{22}
\]
with \(R(a)\) independently increased as needed. For each \(a\), equations (5), (6), (14), (17), and (18) are one finite semidefinite feasibility problem. This changes the function space with charge and is outside the fixed finite evaluation and fixed jet theorems.

To obtain a uniform asymptotic upper slope from (22), one must still construct feasible data for every sufficiently large \(a\), or prove a limiting variational theorem with quantitative feasibility recovery. Solving isolated finite-\(a\) instances or obtaining sampled signs is insufficient.

## Arithmetic content of the hierarchy

The additional integer-spin cone is nontrivial even among polynomials with a strictly positive leading form. For example,
\[
P_*(E,J)=\frac1{16}E^5+EJ^2(J^2-1)
\tag{23}
\]
is positive for every \(E>0\) and every integer \(J\), and
\[
(P_*)_5(1,u)=\frac1{16}+u^4>0.
\]
At \(E=1,J=1/2\), however,
\[
P_*(1,1/2)=-\frac18.
\]
Thus a continuous-spin positivity constraint would discard this cone direction. The hierarchy accepts its primary sign using the integer branches \(J=0,1\) and the tail \(|J|\ge1\). Polynomial (23) is only a cone example; it is not claimed to obey Fourier crossing or a useful vacuum sign.

More generally the central factorials
\[
C_m(J)=\prod_{k=0}^{m-1}(J^2-k^2)
\tag{24}
\]
are nonnegative for every integer \(J\): they vanish for \(|J|<m\) and are positive for \(|J|\ge m\). Their sign between integers can be different. Families involving \(C_m\) with \(m\) growing with charge therefore expose arithmetic directions unavailable at fixed angular degree. Crossing must still be enforced jointly with positivity; projecting a positive cone direction after the fact is not safe.

## A failed growing angular candidate

A single new symbolic pilot examined
\[
Q_m(E,J)=(2\pi E)C_m(J),
\qquad
P_m=Q_m-\mathcal TQ_m.
\tag{25}
\]
For \(m\ge2\), \(Q_m\) vanishes at all vacuum spin arguments \(0,\pm1\), which initially makes (25) attractive. It also has nonnegative integer-spin primary values before projection. These two properties do not imply a useful projected functional.

Already \(m=2\) fails an exact unbounded-tail test. Put \(u=2\pi E\) and \(c_0=1/(4\pi^2)\). In these coordinates,
\[
\mathcal TQ
=e^{-\mathscr D}Q(-u,-J),
\qquad
\mathscr D=\partial_u+u\partial_u^2
+c_0u\partial_J^2+2J\partial_u\partial_J.
\tag{26}
\]
For \(J=\sqrt u\,x\) and \(u\to\infty\), terms other than \(c_0u\partial_J^2\) lower the leading weighted degree. Since \(Q_2=u(J^4-J^2)\), one obtains exactly at leading order
\[
u^{-3}P_2(u,\sqrt u\,x)
\longrightarrow
2x^4-12c_0x^2+12c_0^2.
\tag{27}
\]
At \(x^2=3c_0\), this is \(-6c_0^2<0\). Taking actual integer spins \(J_n=n\) and energies
\[
E_n=\frac{2\pi}{3}n^2
\tag{28}
\]
preserves that scaling and obeys \(E_n\ge|J_n|\) for large \(n\). Thus \(P_2(E_n,J_n)<0\) eventually, beyond every finite gap.

The pilot source [angular-factorial-probe.py](angular-factorial-probe.py) and [record](angular-factorial-probe.json) retain the exact symbolic Fourier checks and exploratory coefficient roots at a few orders. No root table there is a primary-cone certificate; the negative leading coefficient flags are explicit. No further numerical search was run on this candidate.

The failure selects the joint constrained construction (5), (14), (17), rather than antisymmetrizing a lattice-positive polynomial after its construction.

## Relation to the numerical benchmark

The often quoted \(c/9.08\) behavior is a conjectured extrapolation of the relaxed spinless Virasoro bootstrap, not a proved sharp constant for the discrete integral class. This status is explicit in [Hartman–Mazáč–Rastelli, §2.1 and introduction](https://arxiv.org/html/1905.01319v2#S2.SS1). In the present energy normalization it corresponds approximately to
\[
\kappa_{\rm num}=\frac{12}{9.08}-1\simeq0.321586.
\tag{29}
\]
A successful family in the hierarchy would be a genuine full-spin upper certificate and would apply to both positive-real and integral multiplicities. It would not supply matching integral spectra. Conversely, a dual witness for a finite hierarchy level would only concern those tested functionals.

The companion radial variational problem is useful for deciding how derivative degree must grow and for organizing an analytic limit, but its relaxed Gaussian-quadrature endpoint is not itself a crossing certificate. The unresolved constructive step is to satisfy the exact Fourier equations and the vacuum sign simultaneously with the global cone at a useful \(\kappa\). The current actual upper bound and the sharp-constant problem remain unchanged.
