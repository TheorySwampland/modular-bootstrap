# Canonical range at a spin opening

The canonical kernel has no numerator branch of the form \(\sqrt{E-|J|}\) in a nonzero spin row. Its regular part is entire in each energy variable, including every physical spin opening. The only noninteger energy branch in its numerator is the single scalar direction \(g_C(E,J)=\mathbf1_{J=0}\sqrt E\), arising from the rank correction. This statement also holds for the actual symmetric Taylor compression space, including its adjoint coefficient functions.

The reference measure has a square-root singularity at each nonzero spin opening. Converting numerators to Lebesgue densities therefore introduces fractional powers in those rows. Those weights are not additional numerator directions. Removing the known scalar fractional-jet obstruction consequently removes that particular obstruction only: it does not identify the true Taylor range with an arbitrary polynomial envelope or estimate its overlap with the mixed null span.

## Exact kernel and regular part

Fix \(C\ge1\), put \(D=2C\), and use the shaped Hilbert space from [operator compression](operator-compression.md):

\[
\mathcal H_C=\bigoplus_{|J|<2C}
L^2\bigl((|J|,C+J^2/(4C)),d\omega_J\bigr),
\qquad
d\omega_J=\frac{dE}{\sqrt{E^2-J^2}},
\tag{1}
\]

where \(d\omega_0=dE/E\). Rows of zero length are omitted. A Hilbert vector is a numerator. When it also belongs to \(L^1(d\omega)\), its ordinary finite continuum measure is \(f_J(E)d\omega_J(E)\). The smoothing and Taylor rows below have this additional property; an arbitrary Hilbert vector need not, because the scalar reference mass is infinite.

Write the exact kernel from [concentration transfer, equation (5)](concentration-transfer.md) as

\[
R_{jJ}(e,E)=Q_{jJ}(e,E)
+12\mathbf1_{j=J=0}\sqrt{eE},
\qquad R_C=Q_C+12g_C\otimes g_C.
\tag{2}
\]

With the entire function

\[
\mathcal C(z)=\cos\sqrt z
=\sum_{r=0}^{\infty}\frac{(-1)^rz^r}{(2r)!},
\]

the regular kernel is exactly

\[
\begin{aligned}
Q_{jJ}(e,E)={}&2\mathbf1_{jJ\ne0}Z_{j,J}(1/2)\\
&+2\sum_{s\ge1}\frac{S(j,J;s)}s
\left[
\mathcal C\!\left(\frac{4\pi^2(E+J)(e+j)}{s^2}\right)
\mathcal C\!\left(\frac{4\pi^2(E-J)(e-j)}{s^2}\right)-1
\right].
\end{aligned}
\tag{3}
\]

The continued central coefficient is retained. On any compact set of complex \((e,E)\), the bracket in (3) is \(O(s^{-2})\), uniformly on that set. Since \(|S(j,J;s)|\le s\), the series converges locally normally. Thus \(Q_{jJ}\) is jointly entire in its two energy variables. The same argument is recorded for the uncorrected kernel in the [original continuum reference, equation (2)](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/common/gapped-continuous-reference.md). In particular,

\[
Q_{0J}(0,E)=0,\qquad Q_{j0}(e,0)=0.
\tag{4}
\]

These scalar zeros matter when integrating against the infinite scalar reference mass. For a compact complex output-energy set, the scalar-input kernel is \(O(E)\) uniformly as \(E\to0\). Consequently Cauchy–Schwarz with \(\int_0^C E^2\,dE/E<\infty\) permits integration against every \(f\in\mathcal H_C\), locally uniformly in the output variable. Each nonzero input row has finite reference mass. It follows that

\[
(R_Cf)_j(e)=A_j(e)\quad(j\ne0),
\qquad
(R_Cf)_0(e)=12\langle g_C,f\rangle\sqrt e+A_0(e),
\tag{5}
\]

where every \(A_j\) is entire and \(A_0(0)=0\). The complex continuation of the rank term is understood on its chosen square-root branch; the regular part has no branch. The quantitative complex bounds needed for operator approximation remain those of [the global inverse input, (GI9)–(GI13)](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md).

## Expansion at a nonzero spin opening

Let \(j=\epsilon k\), with \(k=|j|>0\) and \(\epsilon\in\{-1,1\}\), and set \(e=k+\delta\). For each denominator s define

\[
A_s=\frac{4\pi^2(E+\epsilon J)}{s^2},
\qquad B_s=\frac{4\pi^2(E-\epsilon J)}{s^2}.
\]

The bracket in (3) becomes

\[
\mathcal C\bigl(A_s(2k+\delta)\bigr)
\mathcal C(B_s\delta)-1.
\tag{6}
\]

Its coefficient of \(\delta^r\) is

\[
c_{s,r}=
\sum_{p=0}^{r}
\frac{A_s^p}{p!}\mathcal C^{(p)}(2kA_s)
\frac{(-1)^{r-p}B_s^{r-p}}{(2r-2p)!}
-\mathbf1_{r=0}.
\tag{7}
\]

Normal convergence justifies coefficient extraction from the complete s-sum. The first two exact coefficients are

\[
\begin{aligned}
Q_{jJ}(k,E)
={}&2\mathbf1_{J\ne0}Z_{j,J}(1/2)
+2\sum_{s\ge1}\frac{S(j,J;s)}s
\bigl[\mathcal C(2kA_s)-1\bigr],\\
\partial_eQ_{jJ}(k,E)
={}&2\sum_{s\ge1}\frac{S(j,J;s)}s
\left[A_s\mathcal C'(2kA_s)
-\frac{B_s}{2}\mathcal C(2kA_s)\right].
\end{aligned}
\tag{8}
\]

There are only integer powers of \(\delta\). An edge value need not vanish; no vanishing or independent controllability of the edge coefficients is asserted. All edge coefficients are determined by the same kernel and input vector. In particular, assigning one arbitrary constant or one arbitrary square-root coefficient to every row does not describe the true operator range.

## Reference weight and physical density

For an analytic numerator \(u_j(k+\delta)=u_0+u_1\delta+O(\delta^2)\), its Lebesgue density is

\[
\frac{u_j(k+\delta)}{\sqrt{(k+\delta)^2-k^2}}
=\frac1{\sqrt{2k}}
\left[u_0\delta^{-1/2}
+\left(u_1-\frac{u_0}{4k}\right)\delta^{1/2}
+O(\delta^{3/2})\right].
\tag{9}
\]

This integrable singularity is compatible with \(u_j\in L^2(d\omega_j)\). Under the unitary map to \(L^2(dE)\), the vector is instead \((E^2-j^2)^{-1/4}u_j(E)\), whose leading behavior is \((2k)^{-1/4}u_0\delta^{-1/4}\). Neither fractional exponent is a new numerator branch.

The rapidity coordinate gives an equivalent intrinsic description:

\[
E=k\cosh t,\qquad t\ge0,\qquad d\omega_j=dt,\qquad
u_j(k\cosh t)\text{ is even analytic at }t=0.
\tag{10}
\]

A genuine numerator \(\sqrt{E-k}\) starts as \(\sqrt{k/2}\,t\) on \(t\ge0\), and does not have an even analytic extension through zero. It is absent from the canonical smoothing range. Such a vector is nevertheless allowed in the ambient Hilbert space. Equation (5) is a smoothing-range statement, not a regularity claim about every Hilbert vector or about the identity part of \(P_C=I+R_C\).

Nonzero-spin atoms at \(E=|J|\) are separate ordinary measures, not Hilbert numerator values. Kernel smoothing of such inputs is handled by the ordinary-measure extension; a continuum edge singularity in (9) is not an atom. Multiplication by the shaped cutoff, or by the low/shell indicators, can introduce jumps at cutoff boundaries. These also differ from intrinsic spin-opening branches.

## Actual forward and adjoint Taylor range

Let \(F_d\) be exactly the approximation in [operator compression, equation (4)](operator-compression.md): Taylor truncate \((R_Cf)_j(Dz^2)\) for \(j\ne0\), and \((R_Cf)_0(Dz^2)/z\) for \(j=0\), at degree d, then restore the scalar factor z. From (5), the nonzero rows are even in z. The scalar quotient has one constant term and otherwise only odd powers of z. Consequently

\[
\begin{aligned}
(F_df)_j(e)
&\in\operatorname{span}\{1,e,\ldots,e^{\lfloor d/2\rfloor}\}
&& (j\ne0),\\
(F_df)_0(e)
&\in\operatorname{span}\{\sqrt e,e,\ldots,
e^{\lfloor(d+1)/2\rfloor}\}.
\end{aligned}
\tag{11}
\]

When the displayed integer degree is zero, the scalar list after \(\sqrt e\) is empty. There is no scalar constant. Equation (11) is an upper envelope: the coefficients in different rows and degrees are linear functionals of one input f and need not be independently attainable. At a nonzero spin opening these polynomials have ordinary integer Taylor expansions in \(e-|j|\), including all the usual translations of their integer powers.

The actual symmetric compression uses

\[
\mathcal U_d=\operatorname{ran}F_d+\operatorname{ran}F_d^*.
\tag{12}
\]

It is generally incorrect to place all of \(\mathcal U_d\) inside the forward polynomial envelope (11). To see the precise adjoint structure, put

\[
a_{j,r}(E,J)=[e^r]Q_{jJ}(e,E).
\tag{13}
\]

These are exactly the coefficient representers for the regular part of \(F_d\): the D factors cancel after restoring the physical energy. Define \(\psi_{j,r}(E,J)=\mathbf1_{J=j}E^r\), restricted to the shaped row. Retained indices are \(0\le r\le\lfloor d/2\rfloor\) when \(j\ne0\), and \(1\le r\le\lfloor(d+1)/2\rfloor\) when \(j=0\). Then

\[
F_d=12g_C\otimes g_C+
\sum_{(j,r)\text{ retained}}\psi_{j,r}\otimes a_{j,r}.
\tag{14a}
\]

All representers are Hilbert vectors, either by the complex row estimate and Cauchy's coefficient bound or directly by the scalar zero in (4). For nonzero j, the Taylor center \(e=0\) lies outside the physical row: this is legitimate for the entire numerator, and does not Taylor expand the reference measure at that point. In particular,

\[
\operatorname{ran}F_d^*
\subset\operatorname{span}\bigl(\{g_C\}\cup
\{a_{j,r}:\text{retained indices}\}\bigr).
\tag{14}
\]

Every \(a_{j,r}(E,J)\) is entire in the input energy E and vanishes at \(E=0\) when \(J=0\), by (3)–(4). Such coefficient functions can be nonpolynomial: expansion in the output variable around zero leaves nontrivial entire input dependence when the output spin is nonzero. The central coefficient is part of \(a_{j,0}\). It supplies no energy branch.

There is an explicit nonpolynomial function in the actual adjoint range at every \(d\ge0\). The spin-one row has positive length when \(C\ge1\). A polynomial-dual test supported on that row, with pairing one against its constant and zero against its retained positive powers, extracts \(a_{1,0}\) through \(F_d^*\). On scalar input its exact value is

\[
\boxed{
a_{1,0}(E,0)=Q_{1,0}(0,E)
=2\sum_{r\ge1}
\frac{(-4)^r(2\pi)^{4r}}{(4r)!\,\zeta(4r+1)}E^{2r}.}
\tag{14b}
\]

Indeed \(S(1,0;s)=\mu(s)\), \(\cos z\cosh z=\sum_{r\ge0}(-4)^rz^{4r}/(4r)!\), and the absolutely convergent denominator sum is \(\sum_s\mu(s)s^{-4r-1}=1/\zeta(4r+1)\). Every displayed coefficient is nonzero. In the spin-even sector, symmetrizing the extracting test over \(j=\pm1\) gives the same nonpolynomial scalar profile up to a nonzero constant. Thus the failure of a polynomial description of the full symmetric range is witnessed by a genuine adjoint direction, not merely by an upper envelope.

Thus every \(u\in\mathcal U_d\) has the form

\[
\boxed{
u_J(E)\text{ entire in }E\quad(J\ne0),\qquad
u_0(E)=b(u)\sqrt E+A_u(E),\quad
A_u\text{ entire},\ A_u(0)=0.}
\tag{15}
\]

Here “entire” describes the continuation of the row numerator from its shaped interval, not the function obtained by extending that interval by zero. This is a structural containment, not an assertion that all choices of the entire functions occur. The scalar branch coefficient is one scalar. The actual inclusion \(g_C\in\operatorname{ran}F_d^*\), proved by scalar coefficient extraction in [mixed energy transfer](mixed-energy-transfer.md), confirms that this is a genuine range direction rather than an artifact of an oversized envelope.

## Consequence for mixed energy transfer

The mixed rows \(\mathsf D_J^k v_{n,C}(E)\) from [the two-variable moment theorem](two-variable-moment.md) have analytic traces at the ordinary spin openings below their compact-window cutoff. Their finite-order cutoff regularity is a separate issue already handled by the growing starting order in that theorem. There is no additional family of nonzero-spin fractional numerator jets to append merely because the reference weights are singular.

Let \(\mathcal M\) be the mixed span and augment it by the actual scalar range direction,

\[
\mathcal M^+=\mathcal M+\operatorname{span}\{g_C\},
\qquad Q^+=P_{\mathcal M^+}.
\tag{16}
\]

Then \((I-Q^+)g_C=0\), so the scalar fractional-jet lower bound for \(\|(I-Q)P_{\mathcal U_d}\|\) does not extend by the same argument to \(Q^+\). This removes the known obstruction as a proof mechanism. It does not bound \(\|(I-Q^+)P_{\mathcal U_d}\|\): one must still control the coupled integer-energy profiles in the forward range and the actual nonpolynomial adjoint representers (13), with the scale-dependent Hilbert norm and inverse amplification.

For example, the finite certificate in [mixed energy transfer](mixed-energy-transfer.md) continues to require the actual inverse-weighted cross-Gram quantity. With U an isometry onto \(\mathcal U_d\) and \(I+UM_dU^*\) the approximate inverse, the relevant replacement is

\[
C_d^+=U^*(I-Q^+)U,\qquad
\nu_d^+=1+\max\left(0,
\lambda_{\max}\bigl((C_d^+)^{1/2}M_d(C_d^+)^{1/2}\bigr)\right).
\tag{17}
\]

The matrix \(M_d\) may be indefinite. Using (17) in the exact-moment energy certificate requires \(f\perp\mathcal M^+\), including the additional equality \(\langle g_C,f\rangle=0\). Existing mixed matching \(Qf=0\) alone does not give this equality. Its construction and reserve cost require a separate argument; without the extra match, the imperfect-moment term for \(Q^+f\) in the transfer theorem must be retained. In particular, \(g_C\) is not asserted to be a modular null row.

No bound on (17) follows from (15), from a dimension count, or from the absence of further fractional branches. The present conclusion is exact at fixed C and d; it introduces no asymptotic energy estimate or new feasible κ.

## Verification

Two independent read-only audits checked the exact kernel, opening coefficients, ordinary-measure and Hilbert domains, forward and adjoint range, the actual nonpolynomial example, and the conditional augmented certificate. They identified the scalar \(L^1\) qualification, the one-sided rapidity convention, and the need to impose the added scalar moment before applying the augmented energy bound; these points are explicit above. The derivation uses no numerical matrix evaluation or external asymptotic approximation.
