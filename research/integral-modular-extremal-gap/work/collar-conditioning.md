# Sharp collar conditioning and the actual source projection

The screened collar has a sharp exponential conditioning cost. If \(C=tB\), with fixed \(0<t<1\), and

$$
S_{C,B}=I+K_C\big|_{(\Omega_B\setminus\Omega_C)^2},
$$

then

$$
\boxed{
\lim_{B\to\infty}\frac1B\log\|S_{C,B}^{-1}\|
=8\pi\sqrt{1-t}.
}
\tag{1}
$$

This concerns the actual complete kernel, including its continued arithmetic and scalar rank term. Thus a generic polynomial conditioning estimate on the remaining macroscopic collar is impossible.

The expensive collar directions supplied by the existing genuine angular windows nevertheless retain their actual source cancellation after inner elimination. A uniform complete-source rate \(R_{\rm mod}\) for those global windows transfers to their energy-minimal collar lifts with rate at most \(\max(R_{\rm mod},R_{\rm in})\), where \(R_{\rm in}\) is the complete inner source rate. The explicit [modified-source module theorem](augmented-source-module.md) supplies \(R_{\rm mod}=R_{\rm Sz}<7.521824\) for the same large-multiplicity source. Taking \(C=.28a\) gives \(R_{\rm in}=7.513492655368\ldots<R_{\rm Sz}\), so its entire growing angular collar span retains the stronger rate \(R_{\rm Sz}<4\pi\sqrt{.36}\).

The [entry](../ENTRY.md) was read in full. The inputs are the exact [cutoff Schur complement](shaped-cutoff-flow.md), the actual [directional propagation bound](shaped-propagation.md), the [genuine radial window](correlated-energy.md), the growing family in [large angular Gram](large-angular-gram.md), and the new [interior source bound](interior-source-bound.md). Only the collar conditioning and projection deductions below are new.

## Exact block structure

Put \(I=\Omega_C\), \(X=\Omega_B\setminus\Omega_C\), and write

$$
P_B=
\begin{pmatrix}
P_C&A\\
A^*&D
\end{pmatrix},
\qquad
A=R_{I,X},\qquad
D=I_X+R_{X,X}.
\tag{2}
$$

The positive invertible Schur complement is

$$
S=S_{C,B}=D-A^*P_C^{-1}A.
\tag{3}
$$

For \(g\in L^2(X,d\omega)\), its energy-minimal extension is

$$
\mathcal Lg=(-P_C^{-1}Ag,g).
\tag{4}
$$

It satisfies

$$
Q_B(\mathcal Lg)=\langle g,Sg\rangle
=\min_{u\in L^2(I,d\omega)}Q_B(u,g).
\tag{5}
$$

In particular, it is orthogonal in the \(P_B\) energy to every vector supported in \(I\).

For a fixed finite signed physical source \(\nu\) supported in \(I\), define

$$
h=(R\nu)|_{\Omega_B},
\qquad
v_C=P_C^{-1}h_I,
\qquad
\widehat h_C=h_X-A^*v_C.
\tag{6}
$$

The last quantity is the actual screened source on \(X\). For every \(g\),

$$
\langle g,\widehat h_C\rangle
=\langle\mathcal Lg,h\rangle.
\tag{7}
$$

Thus the collar energy is the squared norm of this functional for the form in (5). The source is fixed during this elimination.

## Uniform upper conditioning bound

For a physical point \(x=(E,J)\), set

$$
b(x)=\frac{E+\sqrt{E^2-J^2}}2.
\tag{8}
$$

On \(X\), \(C\le b(x)\le B\), and

$$
E=b(x)+\frac{J^2}{4b(x)}.
$$

Consequently the actual propagation action obeys

$$
\begin{aligned}
B\bigl(\tau_J(B)-E\bigr)
&=(B-b(x))
\left(B-\frac{J^2}{4b(x)}\right)\\
&\le B(B-C).
\end{aligned}
\tag{9}
$$

For any fixed \(q>4\pi\), the accepted directional estimate on every physical output row gives

$$
|(Rf)(x)|
\le \operatorname{poly}_q(B)
e^{q\sqrt{B(B-C)}}\sqrt{Q_B(f)}
\qquad(x\in X).
\tag{10}
$$

There is no scalar-origin singularity on this collar: \(E\ge C\). Its total reference measure is \(O(B)\) when \(C/B=t\) is fixed. Positivity and the polynomial bound for \(\|P_B\|\) give

$$
\|P_Bf\|\le\sqrt{\|P_B\|}\sqrt{Q_B(f)}.
$$

Apply \(f=P_Bf-Rf\), restrict to \(X\), and use (10):

$$
\|\mathbf1_Xf\|
\le \operatorname{poly}_{q,t}(B)
e^{q\sqrt{B(B-C)}}\sqrt{Q_B(f)}.
\tag{11}
$$

Substituting \(f=\mathcal Lg\) and using (5) proves

$$
\|S^{-1}\|
\le \operatorname{poly}_{q,t}(B)
e^{2q\sqrt{B(B-C)}}.
\tag{12}
$$

Take \(B\to\infty\), then \(q\downarrow4\pi\). This proves the upper half of (1). No inverse estimate for a surrogate kernel is used.

## Matching actual lower bound

Let \(V_B(E,J)=v_B(E)\) be the adjacent-order radial Fourier-odd window of correlated energy, with its value at the origin corrected to zero. Its compression \(F_B=\mathbf1_{\Omega_B}V_B\) satisfies

$$
(I+R)V_B=0,
\qquad
Q_B(F_B)\le\operatorname{poly}(B)e^{-8\pi B}.
\tag{13}
$$

The established fixed-order Bessel asymptotic gives a positive amplitude on every compact subinterval \(0<E/B<1\):

$$
v_B(E)
=\exp\!\left[
-4\pi B+4\pi\sqrt{B(B-E)}+O(\log B)
\right]
\tag{14}
$$

uniformly on a unit interval beginning at \(E=tB\). In particular, the scalar interval \(C<E<C+1\) is contained in \(X\) for sufficiently large \(B\), and

$$
\|\mathbf1_XF_B\|^2
\ge
\exp\!\left[
-8\pi B+8\pi\sqrt{B(B-C)}-O(\log B)
\right].
\tag{15}
$$

The factor \(dE/E\) has only polynomial cost there.

Set \(g_B=\mathbf1_XF_B\). Its minimal extension has no greater energy than \(F_B\), so (5), (13), and (15) imply

$$
\|S^{-1}\|
\ge
\frac{\|g_B\|^2}{\langle g_B,Sg_B\rangle}
\ge
\exp\!\left[
8\pi\sqrt{B(B-C)}-O(\log B)
\right].
\tag{16}
$$

Together with (12), this proves (1).

At the current cutoffs \(C=.281a\), \(B=.36a\), the generic root-energy amplification is therefore

$$
\boxed{
\|S^{-1/2}\|
=\exp\!\left[
(2.119213247097\ldots+o(1))a
\right].
}
\tag{17}
$$

This is a conditioning statement, not the cost paid by the actual signed source. Multiplying an absolute bound on \(\|\widehat h_C\|\) by (17) discards precisely the source correlation that still needs to be used.

## Exact transfer of a genuine window

Let \(V\) be any one of the admitted genuine null traces, put

$$
F=\mathbf1_{\Omega_B}V,\qquad
W=\mathbf1_{\Omega_B^c}V,\qquad
r=P_BF=-R W\big|_{\Omega_B},
\tag{18}
$$

and let \(g=F|_X\). From the inner block equation

$$
P_CF_I+Ag=r_I
$$

we obtain

$$
\boxed{
\mathcal Lg
=F-(P_C^{-1}r_I,0).
}
\tag{19}
$$

Combining (7) and (19) gives the actual screened source pairing

$$
\boxed{
\langle g,\widehat h_C\rangle
=\langle F,R\nu\rangle
-\langle r_I,P_C^{-1}(R\nu)_I\rangle.
}
\tag{20}
$$

The second term has the energy bound

$$
\left|\langle r_I,P_C^{-1}(R\nu)_I\rangle\right|
\le
\|P_C^{-1/2}r_I\|\,
\mathcal F_C(\nu).
\tag{21}
$$

For the Bessel tails under consideration,

$$
\|P_C^{-1/2}r_I\|
\le e^{-4\pi B+o(B)}
\tag{22}
$$

with the appropriate uniform coefficient factor for a growing span. Indeed, for \(f\) supported in \(I\), extend \(f\) by zero to \(\Omega_B\). Positivity on successive exterior energy shells gives the accepted polynomial bound for \(Rf\) in terms of \(\sqrt{Q_C(f)}\). Pair it with \(W\), whose weighted exterior norms are \(e^{-4\pi B+o(B)}\), and take the supremum over \(Q_C(f)=1\). This proves (22) directly in actual energy.

Thus screening does not create the generic factor (17) in this error. It costs the already controlled inner source norm multiplied by the small discarded exterior tail.

## Uniform collar Gram for the growing angular span

Use exactly the family from large angular Gram:

$$
M=\lfloor B^{2/3}\rfloor,\qquad
\nu=8M+32,\qquad
R_*=M\log B,
\tag{23}
$$

and its vectors \(F_{B,m}\), \(1\le m\le M\). For a coefficient vector \(c\), write

$$
F_c=\sum_{m=1}^M c_mF_{B,m},
\qquad
g_c=\mathbf1_XF_c.
\tag{24}
$$

The existing global estimate and exterior bound give, uniformly in \(c\),

$$
Q_B(F_c)\le e^{-8\pi B+o(B)}\|c\|_2^2,
\qquad
\|P_C^{-1/2}r_{c,I}\|
\le e^{-4\pi B+o(B)}\|c\|_2.
\tag{25}
$$

The needed new point is that their collar restrictions do not lose linear independence at exponential scale.

Set

$$
E_0=C+\frac{M^2}{C}.
\tag{26}
$$

For \(E_0\le E\le E_0+1\), all rows \(J=-M,\ldots,M\) lie in \(X\), because \(E>\tau_J(C)\), and lie inside \(\Omega_B\) for sufficiently large \(B\). Moreover, \(E_0=C+o(B)\).

The exact harmonic trace on this shell is

$$
F_{B,m}(E,J)
=\left(\frac E{R_*}\right)^{2m}
a_{4m}(E)\,T_{2m}(J/E),
\tag{27}
$$

where \(T_k\) is a Chebyshev polynomial and

$$
a_L(E)=\frac{2^{-L}}{d_\nu}
\sum_{k=0}^L\binom Lk
\left[f_{\nu-k,B}(E)-T_{\nu+k,B}(E)\right].
\tag{28}
$$

Here the second \(T_{n,B}\) denotes the radial Bessel transform, as in large angular Gram.

Let \(s_E=1-E/B\). It stays in a compact subinterval of \((0,1)\). The positive growing-order Bessel bounds from that note imply, uniformly for \(k\le4M\),

$$
\frac{f_{\nu-k,B}(E)}{T_{\nu+k,B}(E)}
\le
\exp[-c_tM+O(M^2/B)]
\longrightarrow0 .
\tag{29}
$$

Every summand in (28) therefore has the same negative sign. The same positive integral bounds give

$$
\left|\left(\frac E{R_*}\right)^{2m}a_{4m}(E)\right|
\ge
\exp\!\left[
-4\pi B+4\pi\sqrt{B(B-C)}-o(B)
\right]
\tag{30}
$$

uniformly in \(m\) and \(E\) on this shell. All losses from the growing order, the normalization, and the displacement \(E_0-C\) are bounded by

$$
O_t(M\log B+M^2/B+\log B)=o(B).
$$

To control cancellation across \(m\), take any polynomial \(p\) of degree \(d=2M\), sampled at the actual row nodes \(t_j=j/E\), \(-M\le j\le M\). Their separation is \(1/E\). Lagrange interpolation on these nodes gives

$$
\|p\|_{[-1,1]}
\le
\left(\frac{4eE}{d}\right)^d
\max_{-M\le j\le M}|p(t_j)|.
\tag{31}
$$

Indeed, the denominator of the \(\ell\)-th Lagrange basis polynomial has absolute value \(E^{-d}\ell!(d-\ell)!\); its numerator is at most \(2^d\) on \([-1,1]\). Summing and using \(d!\ge(d/e)^d\) proves (31).

For \(p=\sum_{m=1}^M b_mT_{2m}\), the Chebyshev coefficient formula gives \(\sum_m|b_m|^2\le4M\|p\|_{[-1,1]}^2\). Hence the sampling loss in its squared norm is at most

$$
\exp[O_t(M\log(B/M))]=e^{o(B)}.
\tag{32}
$$

Apply this pointwise to (27), use (30), multiply by the reference weight \(1/\sqrt{E^2-J^2}\ge1/E\), and integrate over the unit shell. This proves

$$
\boxed{
\|g_c\|^2
\ge
\exp\!\left[
-8\pi B+8\pi\sqrt{B(B-C)}-o(B)
\right]\|c\|_2^2.
}
\tag{33}
$$

The conditioning bound (12), followed by \(q\downarrow4\pi\), and the minimizing property (5), now give

$$
\boxed{
e^{-8\pi B-o(B)}\|c\|_2^2
\le\langle g_c,Sg_c\rangle
\le e^{-8\pi B+o(B)}\|c\|_2^2.
}
\tag{34}
$$

Thus every eigenvalue of the actual collar energy Gram has rate \(-8\pi B\). The energy-minimal lifts remain an \(M\)-dimensional family of genuine dangerous collar directions.

## Actual modified-source consequence

Let \(\nu_a\) be precisely the modified large-multiplicity source from scalar multiplicity cancellation, with \(B=.36a\). For this application choose \(C=.28a\). The source remains fixed: its target has \(E<.28a\), its other terms have \(E\le.15a\), and its whole support lies in \(\Omega_C\). The interior-source theorem at \(b=z=.28\) gives

$$
\limsup_{a\to\infty}a^{-1}\log\mathcal F_C(\nu_a)
\le R_{\rm in}
=7.513492655368\ldots .
\tag{35}
$$

Write the actual modified-source module estimate in uniform coefficient form:

$$
|\langle F_c,R\nu_a\rangle|
\le
\exp[(R_{\rm mod}a-4\pi B)+o(a)]\|c\|_2.
\tag{36}
$$

The [augmented-source module theorem](augmented-source-module.md) proves (36) with \(R_{\rm mod}=R_{\rm Sz}<7.521824\). It includes precisely this multiplicity \(M(a)\), the denominator \(D_{\rm new}=E\mathcal P_\Lambda D_{\rm old}\), the degree increase by \(140\), and the actual dual-column compensator. Its coefficient estimate is uniform on the family used in (23)--(24), so no result for a different source is substituted here.

Equations (20), (25), (34)--(36) prove

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log
\sup_{c\ne0}
\frac{|\langle g_c,\widehat h_C\rangle|}
{\sqrt{\langle g_c,Sg_c\rangle}}
\le
\max\{R_{\rm mod},R_{\rm in}\}.
}
\tag{37}
$$

Since \(R_{\rm in}<R_{\rm mod}=R_{\rm Sz}\), the actual consequence is

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log
\sup_{c\ne0}
\frac{|\langle g_c,\widehat h_C\rangle|}
{\sqrt{\langle g_c,Sg_c\rangle}}
\le
R_{\rm Sz}
<
7.521824
<
7.539822368615\ldots .
}
\tag{38}
$$

The scalar rank, inner inverse, actual MWK remainder, and large integer multiplicity are all retained in the identity leading to this estimate.

The sharp generic conditioning in (1) therefore does not force the current source to pay its cost on these directions. The remaining problem is the energy-orthogonal complement of their minimal lifts in the collar. Neither (1) nor (37) bounds that complete source projection.
