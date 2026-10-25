# Source-sensitive repair on a bounded contact region

The full obstacle operator becomes explicitly invertible when its test source is confined to an intermediate annulus. Its inverse is the smaller-annulus Schur inverse plus one rank-one term with denominator $\mathfrak c_B-\mathfrak c_C$. For the actual initialized source, the inverse quadratic form is exactly an energy increment between two nested minimum initializers. This gives a source-dependent repair estimate, without any sign assumption on the threshold price.

At $D=.15a$, $C=.36a$, positivity can therefore be enforced on every fixed intermediate annulus $\Omega_{ba}\setminus\Omega_D$ with correction root-energy rate at most $4\pi\sqrt{b(1+b)}$. That rate is below the exterior reserve whenever $b<.2810249675\ldots$. The same bound holds with any fixed canonical floor. The construction does not control the sign of its response on the remaining annulus. The stronger [nonnegative-annulus integer transfer](nonnegative-annulus-integer-transfer.md) shows that an admitted compact density repair attaining full-annulus nonnegativity with this strict energy margin would suffice; neither a positive canonical floor nor a separate source-variation cap is required. The restricted floor theorems below retain their original hypotheses and conclusions.

The [entry](../ENTRY.md) was read in full. The inputs are the exact nested capacity and minimum initializer in [intrinsic initialization](intrinsic-initialization.md), the Schur lift and obstacle theorem in [positive annulus completion](annulus-positive-completion.md), the source estimates in [compact signed initialization](threshold-dual-control.md), and the directional inverse estimate in [shaped inversion](shaped-inverse.md). The result refines the source-insensitive obstruction in [positive-cone coercivity](positive-cone-coercivity.md). The new deductions await independent review.

## Restricted obstacle inverse

Fix $D<B<C$, and put

$$
I=\Omega_D,\qquad A=\Omega_B\setminus\Omega_D,
\qquad X=\Omega_C\setminus\Omega_D.
\tag{SCB-1}
$$

Let $S_{D,C}$ be the Schur operator obtained after clearing $I$, and let $S_{D,B}$ be its compression to $A$. Use

$$
\Gamma_{D,L}=\mathfrak c_D-\mathfrak c_L,
\qquad
T=S_{D,C}-\frac{\zeta_D\otimes\zeta_D}{\Gamma_{D,C}}.
\tag{SCB-2}
$$

The compressed obstacle operator is

$$
T_A=S_{D,B}
-\frac{(\zeta_D|_A)\otimes(\zeta_D|_A)}{\Gamma_{D,C}}.
\tag{SCB-3}
$$

The smaller-annulus capacity identity gives
$\langle\zeta_D,S_{D,B}^{-1}\zeta_D\rangle_A=\Gamma_{D,B}$ and $S_{D,B}^{-1}\zeta_D=\zeta_B|_A$. Since $\Gamma_{D,B}<\Gamma_{D,C}$, rank-one inversion is legitimate and yields

$$
\boxed{
T_A^{-1}=S_{D,B}^{-1}
+\frac{(\zeta_B|_A)\otimes(\zeta_B|_A)}
{\mathfrak c_B-\mathfrak c_C}.}
\tag{SCB-4}
$$

In particular $T_A$ is bounded, positive and invertible at every finite charge, even when the full inverse mode $\zeta_C|_X$ has only one sign. An explicit lower comparison is

$$
T_A\ge
\frac{\mathfrak c_B-\mathfrak c_C}
{\mathfrak c_D-\mathfrak c_C}S_{D,B}>0.
\tag{SCB-5}
$$

The quadratic form of the actual data is more useful than this worst-case operator comparison.

## Exact energy increment for the actual source

Keep the prescribed unit atom $\nu=\delta_{(D,0)}$ fixed. For each $L\in\{D,B\}$, let $q_{L,C}$ be the unique minimum-energy density supported in $\Omega_C$ whose complete vacuum-plus-source continuum is zero on $\Omega_L$, apart from that separately retained atom, and whose total source threshold is $6$. The atom remains at $D$ when $L=B$; it is not moved to the new cutoff. Let $r_{D,C}$ be the actual annulus continuum of $q_{D,C}$.

Write $\mathcal L_{D,C}$ for the full annulus lift. For $w$ supported on $A$ and extended by zero to $X$, the threshold-free seed

$$
\eta_w=\mathcal L_{D,C}w
-\frac{\langle\zeta_D,w\rangle_X}{\Gamma_{D,C}}
\mathcal L_{D,C}(\zeta_C|_X)
\tag{SCB-6}
$$

has response $Tw$ on $X$ and energy $\langle w,T_Aw\rangle_A$. Taking $w=-T_A^{-1}(r_{D,C}|_A)$ clears the continuum on $A$.

The resulting correction is precisely the difference between the two compact minimum initializers:

$$
\boxed{
\eta_{-T_A^{-1}r_{D,C}}
=q_{B,C}-q_{D,C},
\qquad
\langle r_{D,C},T_A^{-1}r_{D,C}\rangle_A
=Q(q_{B,C})-Q(q_{D,C}).}
\tag{SCB-7}
$$

To prove this, any feasible difference $v$ has zero complete response on $I$ and threshold zero. For every such $v$, $Q(\eta_w,v)=\langle w,(Pv)|_A\rangle$. Hence $\eta_w$ is orthogonal to every feasible difference with zero response also on $A$, so it is the minimum-energy correction for the added constraints. The original compact minimum is orthogonal to every band-preserving threshold-free difference. Its Pythagorean identity then proves both the identification and the energy difference in (SCB-7).

This identity uses the actual signed initialized profile, including the complete direct anchor response. It is not a bound obtained by replacing that profile with its negative part.

## Actual large-charge bound

Set $D=\kappa a$, $B=ba$, $C=\beta a$, with $\kappa=.15$ and $\kappa<b<\beta=.36$. The source-dependent vacuum estimate at cutoff $B$ gives

$$
\limsup a^{-1}\log\sqrt{Q(q_{B,C})}
\le R_b,
\qquad R_b=4\pi\sqrt{b(1+b)}.
\tag{SCB-8}
$$

Here the same full-vacuum proof applies with $\kappa$ replaced by $b$. The leading canonical inverse has rate at most $R_b$. The complete remainder has inverse-energy rate at most $2\pi\sqrt b+4\pi b<R_b$ for $b<9/16$, which includes the whole stated interval.

The retained atom at $D$ also fits strictly below that rate. Its inverse-column root-energy is bounded by exponent $4\pi\sqrt{b(b-\kappa)}<R_b$. Its threshold price is $\zeta_B(D,0)$, with upper rate $-4\pi b+4\pi\sqrt{b(b-\kappa)}<0$. Thus the threshold coefficient still has upper rate $R_b-4\pi b$. The compact minimum anchor has root-energy rate $4\pi b$, by $\Gamma_{B,C}=\mathfrak c_B-\mathfrak c_C$. These estimates give (SCB-8), while keeping the protected atom out of all Hilbert norms.

Combining (SCB-7)--(SCB-8) proves the source-sensitive inverse bound

$$
\boxed{
\limsup a^{-1}\log
\sqrt{\langle r_{D,C},T_A^{-1}r_{D,C}\rangle_A}
\le R_b.}
\tag{SCB-9}
$$

The bound is available despite the exponentially bad positive-cone coercivity on the full annulus. It concerns the actual coherent source and its restricted inverse quadratic form.

## Constructive restricted obstacle

Because $T_A$ is strictly positive, the finite problem

$$
\min_{w\in L^2(A),\ w\ge0}
\left\{\frac12\langle w,T_Aw\rangle
+\langle f,w\rangle\right\}
\tag{SCB-10}
$$

has a unique minimizer for every $f\in L^2(A)$. Extend that minimizer by zero to $X$ and use the actual seed (SCB-6). Its response makes $f+T_Aw\ge0$ on $A$. Complementarity and Cauchy--Schwarz in the $T_A$ inner product give

$$
Q(\eta_w)=\langle w,T_Aw\rangle
=-\langle f,w\rangle
\le
\sqrt{\langle f,T_A^{-1}f\rangle}
\sqrt{Q(\eta_w)}.
\tag{SCB-11}
$$

For zero floor take $f=r_{D,C}|_A$. Equations (SCB-9)--(SCB-11) construct a compact, threshold-free correction preserving the inner band and satisfying

$$
r_{D,C}+(P\eta_w)|_A\ge0,
\qquad
\limsup a^{-1}\log\sqrt{Q(\eta_w)}\le R_b.
\tag{SCB-12}
$$

No sign mixing of $\zeta_C$, pointwise inverse positivity, or full-cone lower bound is required for this restricted construction.

## Fixed canonical floor

Let $g=\rho_a^{(1)}|_A$. Formula (SCB-4) gives

$$
\langle g,T_A^{-1}g\rangle
=\langle g,S_{D,B}^{-1}g\rangle
+\frac{\langle\zeta_B,g\rangle_A^2}
{\mathfrak c_B-\mathfrak c_C}.
\tag{SCB-13}
$$

Both square-root terms have upper rate $R_b$. For the first, block inversion identifies it with the $P_B^{-1}$ quadratic form of the density equal to $g$ on $A$ and zero on $I$. Apply the complete directional column bound to $P_B^{-1/2}g$: its direct term has canonical rate at most $4\pi\sqrt b$, and its kernel term has action bounded by

$$
4\pi\sqrt r+4\pi\sqrt{b(\tau_j(b)-x)},
\qquad
r=\frac{x+\sqrt{x^2-j^2}}2,\quad
\tau_j(b)=b+\frac{j^2}{4b}.
\tag{SCB-14}
$$

Using $x=r+j^2/(4r)$ and $r\le b$ gives
$b(\tau_j(b)-x)=(b-r)(b-j^2/(4r))\le b(b-r)$.
The action is therefore at most $R_b$, attained by the scalar optimization over $0\le r\le b$. Restricting the source to $A$ can only reduce this absolute integral estimate. The physical row volume contributes polynomial factors.

For the second term, the normalized price propagation bound has the same action with an additional $-4\pi b$. Thus $|\langle\zeta_B,g\rangle_A|$ has upper rate $R_b-4\pi b$; dividing by $\sqrt{\mathfrak c_B-\mathfrak c_C}$ restores rate $R_b$.

For every fixed $0\le\varepsilon<1$, take $f=r_{D,C}-\varepsilon g$ in (SCB-10). The triangle inequality in the $T_A^{-1}$ norm, (SCB-9), and (SCB-13) now prove

$$
\boxed{
r_{D,C}+(P\eta_w)|_A\ge\varepsilon\rho_a^{(1)},
\qquad
\limsup a^{-1}\log\sqrt{Q(\eta_w)}\le R_b.}
\tag{SCB-15}
$$

This is an attained finite-annulus correction on the stated intermediate region, defined by a coercive problem with the full kernel.

## Reserve and remaining limitation

Its energy fits the stated exterior reserve whenever

$$
R_b<4\pi\sqrt\beta
\quad\Longleftrightarrow\quad
b<\frac{\sqrt{1+4\beta}-1}{2}
=.2810249675\ldots
\quad(\beta=.36).
\tag{SCB-16}
$$

The existing energy-to-exterior estimate then controls the added response outside $\Omega_C$. The initial source already has a strict exterior margin there. The correction may nevertheless lower the continuum on $\Omega_C\setminus\Omega_B$; neither (SCB-10) nor its energy bound imposes a sign there. The initial profile's warm positivity does not settle this issue because the new correction has the larger rate $R_b$.

There is also a genuine difference between root-energy and ordinary variation. For the explicit full-clearing competitor $q_{B,C}-q_{D,C}$, the existing source estimates give variation rate at most $R_b+4\pi b$. This comparison does not bound the variation of the obstacle minimizer, which minimizes energy only. No below-cap variation estimate is claimed for (SCB-15).

Equivalently, if a minimizer of the full-annulus obstacle problem can be shown to have its contact source supported in $\Omega_B\setminus\Omega_D$, then the corresponding restricted bound gives its actual energy at most $R_b$ in exponential rate. With the strict margin in (SCB-16), the [nonnegative-annulus transfer](nonnegative-annulus-integer-transfer.md) then gives an exact integral spectrum, provided the minimizer has its admitted ordinary compact density realization. Full-annulus nonnegativity suffices, including for a zero-floor minimizer; a positive canonical floor and a separate source-variation cap are unnecessary. Proving that contact localization, or otherwise controlling the warm contact component with the actual vacuum pairing, remains the missing source-sensitive step.
