# Complete boundary frame and the small spectral block

The shaped resolvent flow gives an exact triangular factorization of the full positive repair operator and a complete energy orthonormal basis obtained from ordinary boundary packets. Separately, the restrictions of all smooth Fourier-odd tests with zero origin value are dense in the actual band Hilbert space. These completeness statements do not supply uniform small exterior tails.

There is a quantitative global reduction. The spectral subspace of \(P_{\Omega_B}\) below any fixed \(\epsilon\le1/2\) has dimension \(O(B^2)\). For the current complete source, the complement of the smaller projection

$$
\Pi_a=\mathbf1_{(0,e^{-a}]}(P_{\Omega_{\beta a}})
\tag{1}
$$

already has inverse root-energy rate below \(7.15\), whereas the target is \(4\pi\sqrt\beta=7.53982236861\ldots\). Thus only an \(O(a^2)\)-dimensional low spectral block needs a new source estimate. This result does not control that block or improve the established primary gap.

The [entry](../ENTRY.md) was read in full. The inputs are the accepted full kernel and positive band inverse, the exact [shaped cutoff flow](shaped-cutoff-flow.md), the [Fourier null identity](angular-null-window.md), and the existing [complete source variation bound](threshold-source-reduction.md). All continued arithmetic, scalar rank, and integer-spin terms are retained. The new deductions below await independent review.

## Boundary coordinate

For a physical point \(x=(E,J)\), put

$$
\begin{aligned}
b(x)&=\frac{E+\sqrt{E^2-J^2}}2,\\
x_J(b)&=\left(b+\frac{J^2}{4b},J\right),\\
\mathcal A(b)&=\{J\in\mathbb Z:|J|<2b\}.
\end{aligned}
\tag{2}
$$

The shaped domain is \(\Omega_B=\{b(x)\le B\}\), up to its measure-zero boundary. With \(d\omega_J=dE/\sqrt{E^2-J^2}\), including \(d\omega_0=dE/E\),

$$
H_B=L^2(\Omega_B,d\omega),\qquad
\int_{\Omega_B}f\,d\omega
=\int_0^B\sum_{J\in\mathcal A(b)}
 f(x_J(b))\,\frac{db}{b}.
\tag{3}
$$

The scalar coordinate is a half-line in \(\log b\). Every nonzero row is a finite interval in that coordinate. There are finitely many rows at fixed \(B\), but \(H_B\) is infinite dimensional.

Write

$$
P_b=I+R_{\Omega_b},\qquad
K_b(x,y)=R(x,y)-
 \langle R(\cdot,x)|_{\Omega_b},
 P_b^{-1}R(\cdot,y)|_{\Omega_b}\rangle.
\tag{4}
$$

The full kernel is \(R=Q+12g\otimes g\), with \(g_J(E)=\mathbf1_{J=0}\sqrt E\). The accepted cutoff-flow identity is

$$
R(x,y)-K_b(x,y)
=\int_0^b\sum_{J\in\mathcal A(s)}
 K_s(x,x_J(s))K_s(x_J(s),y)\,\frac{ds}{s}.
\tag{5}
$$

For fixed \(B\), the compressed operators \(P_s\), \(0<s\le B\), have a common positive lower bound: extend their vectors by zero and use the coercivity of \(P_B\). The compact-band kernel bound consequently gives

$$
|K_s(x,y)|\le C_B\sqrt{E_xE_y}
\quad(x,y\in\Omega_B,\ 0<s\le B).
\tag{6}
$$

Indeed, both kernel columns have Hilbert norms bounded by \(C_B\sqrt{E_x}\) or \(C_B\sqrt{E_y}\). The finite moment needed here is

$$
\begin{aligned}
M_1(B)&=\int_{\Omega_B}E\,d\omega\\
&=B+2\sum_{1\le j<2B}
 \left(B-\frac{j^2}{4B}\right)
=\frac83B^2+O(1).
\end{aligned}
\tag{7}
$$

Thus every integral kernel below is Hilbert–Schmidt, despite the infinite scalar reference measure near zero.

## Exact triangular factorization

Define two lower triangular integral operators on \(H_B\):

$$
\begin{aligned}
(Lf)(x)&=\int_{b(y)<b(x)}
 K_{b(y)}(x,y)f(y)\,d\omega(y),\\
(Mf)(x)&=\int_{b(y)<b(x)}
 K_{b(x)}(x,y)f(y)\,d\omega(y).
\end{aligned}
\tag{8}
$$

Their different cutoff arguments are essential. Set \(A=I+L\). For \(b(x)>b(y)\), the integral kernel of \(L+L^*+LL^*\) is

$$
K_{b(y)}(x,y)
+\int_{b(z)<b(y)}
 K_{b(z)}(x,z)K_{b(z)}(z,y)\,d\omega(z)
=R(x,y)
\tag{9}
$$

by (5). The set \(b(x)=b(y)\) has product measure zero, and symmetry handles the other order. Therefore

$$
\boxed{P_B=AA^*.}
\tag{10}
$$

Since \(L\) is compact, \(A\) is Fredholm of index zero. Invertibility of \(AA^*=P_B\) makes \(A\) surjective and hence invertible.

The inverse is explicitly

$$
\boxed{T=A^{-1}=I-M.}
\tag{11}
$$

One way to verify the cutoff in (11) is to start with a dense class of functions supported away from the scalar origin. For such a \(g\), define its screened boundary value by

$$
h_b(x)=g(x)-
 \langle R(\cdot,x)|_{\Omega_b},
 P_b^{-1}g|_{\Omega_b}\rangle.
\tag{12}
$$

For \(y\in\Omega_b\), the kernel identity

$$
K_b(x,y)
=\bigl[R_{x,\Omega_b}P_b^{-1}\bigr](y)
\tag{13}
$$

follows from \(I-P_b^{-1}R_{\Omega_b}=P_b^{-1}\). Hence \(h_{b(x)}(x)=(I-M)g(x)\).

Finite-shell elimination, with the source \(g\) held fixed, gives

$$
h_b(x)=g(x)-
\int_0^b\sum_{J\in\mathcal A(s)}
 K_s(x,x_J(s))h_s(x_J(s))\,\frac{ds}{s}.
\tag{14}
$$

At \(b=b(x)\), this says \(A(I-M)g=g\). Boundedness extends the identity from the dense class to \(H_B\), proving (11).

Consequently,

$$
\boxed{
\begin{aligned}
Q_B(f)&=\langle f,P_Bf\rangle=\|A^*f\|_{H_B}^2,\\
\langle g,P_B^{-1}g\rangle&=\|Tg\|_{H_B}^2.
\end{aligned}}
\tag{15}
$$

For a finite-measure source \(g=(R\nu)|_{\Omega_B}\), the second line is exactly the full boundary-square formula in the cutoff-flow note. The factorization proves it for every \(g\in H_B\), without interpreting atoms as Hilbert vectors.

## Complete packet basis

Choose any orthonormal basis \((e_n)\) of \(H_B\) consisting of rowwise packets in the coordinate \(\log b\). For example, on each row take a countable partition into finite intervals and a Haar basis on each interval, including its constant function. Define

$$
f_n=T^*e_n.
\tag{16}
$$

Then

$$
\langle f_n,P_Bf_m\rangle=\delta_{nm},
\qquad
\overline{\operatorname{span}}\{f_n\}=H_B,
\tag{17}
$$

and the exact source Parseval formula is

$$
\langle g,P_B^{-1}g\rangle
=\sum_n|\langle g,f_n\rangle|^2
=\sum_n|\langle Tg,e_n\rangle|^2.
\tag{18}
$$

The packet itself has the concrete expression

$$
f_e(x)=e(x)-
\int_{b(y)>b(x)}K_{b(y)}(x,y)e(y)\,d\omega(y).
\tag{19}
$$

If \(e\) is supported below a cutoff \(c\), so is \(f_e\). If \(e\) is supported above \(c\), then \(f_e\) is \(Q_B\)-orthogonal to every vector supported in \(\Omega_c\). Indeed, \(A^*\) maps a vector supported below \(c\) to another vector supported below \(c\), and (15) applies.

This is a complete energy basis for the actual arithmetic operator. Its construction contains the full inverse through \(K_b\); it does not by itself yield a useful uniform estimate for the coefficients in (18). The threshold functional is also not an extra Hilbert coordinate: its scalar boundary coefficient tends to \(-1\) as \(b\downarrow0\), so its squared integral against \(db/b\) diverges. The separate threshold reduction remains necessary.

## Density of Fourier-odd traces

Let \(\mathcal V\) be the real, separately even Schwartz functions on \(\mathbb R^2\) satisfying

$$
\mathcal FV=-V,\qquad V(0)=0.
\tag{20}
$$

Their physical traces, restricted to \(\Omega_B\), belong to \(H_B\). At the scalar origin, separate evenness and \(V(0)=0\) give \(V_0(E)=O(E)\). At other row endpoints the reference singularity is integrable.

These traces are dense in \(H_B\). Here is a distribution proof that accounts for the scalar endpoint. Suppose \(u\in H_B\) is orthogonal to every such trace. For a Schwartz test \(\phi\), let \(\phi^{\rm ev}\) be its average over the independent signs of the two momentum coordinates. On nonzero rows, form the compact distribution

$$
\sum_{0<|J|<2B}\int
 u_J(E)\,
 \phi^{\rm ev}(\sqrt{E+J},\sqrt{E-J})\,d\omega_J(E).
\tag{21}
$$

For the scalar row, choose a smooth \(\chi\) equal to one near zero and use instead

$$
\int_0^B u_0(E)
\left[
\phi^{\rm ev}(\sqrt E,\sqrt E)-\chi(E)\phi(0)
\right]\frac{dE}{E}.
\tag{22}
$$

The bracket is \(O(E)\), so Cauchy–Schwarz makes (22) a continuous finite-order distribution. Denote the sum by \(D_u\); its support lies in a compact momentum set together with the origin. On \(\mathcal V\), its pairing is the original Hilbert pairing.

Within the separately even Schwartz space, \(\mathcal F^2=I\). The odd projection is \((I-\mathcal F)/2\). The annihilator assumption therefore implies that the restriction of \(D_u\) to the Fourier-odd subspace is a multiple of evaluation at the origin. Evaluation is not identically zero there; for example, a suitable difference of a Gaussian and its Fourier transform has nonzero origin value. Thus, for some real \(c\),

$$
D_u-\mathcal FD_u=c(\delta_0-\mathbf1).
\tag{23}
$$

Here \(\mathbf1\) is the constant distribution, the Fourier transform of \(\delta_0\). It follows that \(D_u-c\delta_0\) is both compactly supported and Fourier fixed. The Fourier transform of a compactly supported distribution is an entire function; hence this Fourier-fixed distribution is real analytic and compactly supported. It is zero. Therefore

$$
D_u=c\delta_0.
\tag{24}
$$

Away from the origin the finitely many physical spin curves are disjoint. Local tests on each curve now give \(u_J=0\) almost everywhere, including the scalar curve away from zero. A point at zero has no Hilbert mass, so \(u=0\), proving density.

Each \(V\in\mathcal V\) obeys the full convergent column identity \((I+R)V=0\) from the accepted corrected modular completion. If \(f=\mathbf1_{\Omega_B}V\), \(w=\mathbf1_{\Omega_B^c}V\), symmetry gives

$$
Q_B(f)=Q(w)
\tag{25}
$$

whenever the exterior form is defined by its absolutely convergent integrals, as it is for these Schwartz traces. Thus Fourier-odd tests provide a dense source of exact null completions. Density asserts neither a bounded extension map \(f\mapsto V\) nor a uniform upper bound for the exterior form in (25).

## Finite-rank approximation of the full kernel

The accepted kernel formula splits exactly as

$$
R=Z+H+12g\otimes g,
\qquad
Z_{J,J'}=2\mathbf1_{JJ'\ne0}\mathcal Z_{J,J'}(1/2),
\tag{26}
$$

where

$$
\begin{aligned}
H_{J,J'}(E,E')
=2\sum_{m\ge1}\frac{S(J,J';m)}m
\bigg[
&\cos\left(\frac{2\pi}{m}
 \sqrt{(E'+J')(E+J)}\right)\\
{}\times&
\cos\left(\frac{2\pi}{m}
 \sqrt{(E'-J')(E-J)}\right)-1
\bigg].
\end{aligned}
\tag{27}
$$

The continued arithmetic matrix \(Z\) is kept exactly. It has a constant output on each nonzero row, and no scalar output. The rank term is also kept exactly.

For \(B\ge2\), every point of \(\Omega_B\) has \(E\le2B\) and \(|J|<2B\). The cosine-minus-one sum is entire in the output energy. For \(|z|\le4B\), physical input \(E'\le2B\), and the physical spins, the elementary estimates

$$
|\cos\sqrt w|\le e^{\sqrt{|w|}},
\qquad
|\cos\sqrt w-1|
\le \frac{|w|}{2}e^{\sqrt{|w|}}
\tag{28}
$$

and \(|S(J,J';m)|\le m\) imply

$$
|H_{J,J'}(z,E')|
\le CBE'e^{C_0B}.
\tag{29}
$$

One may take \(C_0=16\pi\). More explicitly, the two cosine arguments \(u,v\) satisfy

$$
|\cos u\cos v-1|
\le\frac12(|u|^2+|v|^2)e^{|u|+|v|}
\le\frac{24\pi^2BE'}{m^2}
 e^{4\pi\sqrt{12}\,B/m}.
\tag{29a}
$$

Summation of \(m^{-2}\) proves (29). This growth constant will only determine the constant in the polynomial rank bound; it does not enter an exponential source estimate. In the scalar output row \(H_{0,J'}(0,E')=0\).

Taylor truncate (27) in \(z\) at degree \(N\). Cauchy's bound on \(|z|=4B\), evaluated at physical \(E\le2B\), gives a remainder bounded by

$$
|H-H^{[N]}|_{J,J'}(E,E')
\le CBE'e^{C_0B}2^{-N}a_J(E),
\quad
a_J(E)=
\begin{cases}
E/B,&J=0,\\
1,&J\ne0.
\end{cases}
\tag{30}
$$

For the scalar row, retain the missing constant term and factor \(E/(4B)\) from the tail; this gives its displayed origin factor. It is needed for Hilbert–Schmidt integrability.

Let

$$
\mathcal A_N=Z+H^{[N]}+12g\otimes g.
\tag{31}
$$

If \(n_B=\#\{J:|J|<2B\}\le4B+1\), the output range of \(\mathcal A_N\) is contained in degree-\(N\) polynomials on each nonzero row and

$$
\operatorname{span}\{E,E^2,\ldots,E^N,\sqrt E\}
\tag{32}
$$

on the scalar row. Consequently,

$$
\operatorname{rank}\mathcal A_N\le n_B(N+1).
\tag{33}
$$

All these functions are actual Hilbert vectors. In particular, no scalar constant has entered the approximation.

The elementary measure bounds are

$$
\int_{\Omega_B}a_J(E)^2\,d\omega
\le4B+\frac12,\qquad
\int_{\Omega_B}E^2\,d\omega
\le2B M_1(B)=O(B^3).
\tag{34}
$$

For the first, the nonzero-row integral is
\(2\sum_{1\le j<2B}\log(2B/j)\le4B\), and the scalar integral is \(1/2\). Equations (30) and (34) imply

$$
\|R_{\Omega_B}-\mathcal A_N\|_{\rm HS}
\le CB^3e^{C_0B}2^{-N}.
\tag{35}
$$

Choosing \(N=C_1B+O(\log B)\), with a sufficiently large fixed \(C_1\), gives

$$
\boxed{
\|R_{\Omega_B}-\mathcal A_N\|<\frac14,\qquad
\operatorname{rank}\mathcal A_N=O(B^2).
}
\tag{36}
$$

No continuation estimate for \(Z\) beyond its accepted existence is needed in this step, because the entire arithmetic matrix is included exactly in \(\mathcal A_N\).

## Small spectral dimension and frame obstruction

Let

$$
\Pi_\epsilon=\mathbf1_{(0,\epsilon]}(P_B),
\qquad 0<\epsilon\le\frac12.
\tag{37}
$$

If its range had dimension greater than \(\operatorname{rank}\mathcal A_N\), it would contain a nonzero \(f\) with \(\mathcal A_Nf=0\). On that range,

$$
\|Rf\|=\|(P_B-I)f\|
\ge(1-\epsilon)\|f\|\ge\frac12\|f\|.
\tag{38}
$$

This contradicts (36). Therefore, uniformly in the small threshold,

$$
\boxed{\dim\operatorname{ran}\Pi_\epsilon=O(B^2).}
\tag{39}
$$

This also identifies a limitation of a putative complete stable family of near-null windows. Suppose \((f_n)\) is a Bessel family in \(H_B\), with bound \(C_{\rm Bes}\), and

$$
Q_B(f_n)\le\epsilon\|f_n\|^2,\qquad \epsilon<\frac12.
\tag{40}
$$

Positivity of \(P_B\) gives

$$
\|\Pi_{1/2}f_n\|^2\ge(1-2\epsilon)\|f_n\|^2.
\tag{41}
$$

Summing the Bessel inequality over an orthonormal basis of this finite-dimensional projection yields

$$
\boxed{
(1-2\epsilon)\sum_n\|f_n\|^2
\le C_{\rm Bes}\operatorname{rank}\Pi_{1/2}
=O(C_{\rm Bes}B^2).
}
\tag{42}
$$

In particular there cannot be an infinite Bessel family with norms bounded below and a uniform small relative energy. A frame for a subspace with lower frame bound \(c_{\rm fr}>0\) and upper bound \(C_{\rm Bes}\) obeys

$$
\dim(\text{subspace})
\le \frac{O(C_{\rm Bes}B^2)}
 {c_{\rm fr}(1-2\epsilon)}.
\tag{43}
$$

For a Fourier-null completion, (40) is exactly a relative exterior-energy condition by (25). This does not contradict density of Fourier-odd traces: their exterior energy or their Hilbert conditioning must deteriorate in a complete family. Nor does it contradict the complete energy basis (16), which has no asserted uniform small ratio \(Q_B(f_n)/\|f_n\|^2\).

## Actual source reduction

Retain the unchanged parameters and complete signed source:

$$
\begin{gathered}
\beta=\frac9{25},\quad z=\frac7{25},\quad
\kappa=\frac3{20},\quad B=\beta a,\\
\nu_a=-\mu^{\rm MWK}_{0<E\le\kappa a}
+\delta_{(\kappa a,0)}+w^{\rm B}\,d\omega,\qquad
h_a=(R\nu_a)|_{\Omega_B}.
\end{gathered}
\tag{44}
$$

The established target box and complete source bound give

$$
\limsup_{a\to\infty}\frac1a\log\|\nu_a\|_{\rm TV}
\le4\pi\sqrt z.
\tag{45}
$$

Every input point lies in a band of energy \(O(a)\). The accepted physical kernel estimate, (7), and Minkowski's inequality therefore give

$$
\|h_a\|_{H_B}\le\operatorname{poly}(a)\|\nu_a\|_{\rm TV},
\qquad
\limsup_{a\to\infty}\frac1a\log\|h_a\|
\le4\pi\sqrt z.
\tag{46}
$$

The scalar origin and the actual source atom are allowed by this column estimate. No \(L^2\) norm of the source measure is used.

For a fixed \(\sigma>0\), let

$$
\Pi_{a,\sigma}
=\mathbf1_{(0,e^{-\sigma a}]}(P_B).
\tag{47}
$$

The full inverse energy splits orthogonally:

$$
\begin{aligned}
\langle h_a,P_B^{-1}h_a\rangle
={}&\|P_B^{-1/2}\Pi_{a,\sigma}h_a\|^2\\
&+\|P_B^{-1/2}(I-\Pi_{a,\sigma})h_a\|^2.
\end{aligned}
\tag{48}
$$

The second term has the immediate bound

$$
\|P_B^{-1/2}(I-\Pi_{a,\sigma})h_a\|
\le e^{\sigma a/2}\|h_a\|,
\tag{49}
$$

and hence root-energy rate at most

$$
4\pi\sqrt z+\frac{\sigma}{2}.
\tag{50}
$$

This is strictly below \(4\pi\sqrt\beta\) whenever

$$
0<\sigma<8\pi(\sqrt\beta-\sqrt z).
\tag{51}
$$

In particular \(\sigma=1\) is allowed, since

$$
4\pi\sqrt{.28}+\frac12<7.15
<4\pi\sqrt{.36}.
\tag{52}
$$

By (39), \(\operatorname{rank}\Pi_{a,1}=O(a^2)\). Therefore the desired strict full inverse margin is equivalent to

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|P_B^{-1/2}\Pi_{a,1}h_a\|
<4\pi\sqrt\beta.
}
\tag{53}
$$

Equivalence here means that the complement in (48) already has a fixed strict margin. The low block still contains the directions most strongly amplified by inversion. Its dimension estimate is not an estimate of the actual source projection, and a relative approximation error in those directions must still account for their small eigenvalues.

The [threshold reduction](threshold-source-reduction.md) then converts any strict margin in (53) into a strict complete inverse-plus-anchor margin after the permitted fixed-anchor choice. The structural factorization, trace density, and spectral rank theorem identify the remaining task; they do not establish its required source bound.
