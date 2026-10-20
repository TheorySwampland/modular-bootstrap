# Growing thermal degree

Scalar self-dual thermal derivatives of sublinear order cannot improve the cold density exponent, even with arbitrary signed, charge-dependent coefficients. This covers exact coalescing derivatives whose order tends to infinity; no separation between temperatures is assumed.

There is also a quantitative linear-degree obstruction. At \(g=0.15a\), a positive scalar thermal test whose vacuum-cost ratio reaches the canonical reserve exponent must have polynomial degree at least

$$
N\ge(1.907331182970161\ldots-o(1))a.
\tag{1}
$$

The constant in (1) comes from the explicit interval \(E/a\in[0.36,1.96]\). It is a necessary threshold supplied by that interval estimate, not the sharp required degree. The result neither constructs a better test above this threshold nor proves positivity of the coherent initializer.

The [entry](../ENTRY.md) was read in full. The exact canonical vacuum and zero-threshold convention are those of [complete-density cap](complete-density-cap.md). The [separated-family obstruction](thermal-test-cancellation.md) is not used in the proof. The new input is an exact positive integral representation of the scalar thermal vacuum cost, followed by polynomial extrapolation that retains possible negative test values below the gap.

## Exact jet and vacuum cost

Let \(D=y\partial_y\). A scalar self-dual odd thermal jet has the form

$$
\mathcal L_a
=\sum_{\substack{1\le n\le M_a\\ n\ {\rm odd}}}
\alpha_{a,n}\,D^n\big|_{y=1},
\qquad
h_a(E)=\mathcal L_a[\sqrt y\,e^{-2\pi yE}]
=e^{-2\pi E}p_a(E).
\tag{2}
$$

The real coefficients may depend arbitrarily on \(a\). The actual polynomial degree \(N_a=\deg p_a\) is at most the highest derivative order \(M_a\); cancellations in the leading coefficient are allowed.

For an exactly modular candidate with canonical vacuum

$$
V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2
\tag{3}
$$

and zero scalar threshold, the complete primary measure satisfies

$$
\int h_a(E)\,d\mu_a(E,J)=\mathcal B_a,
\qquad
\mathcal B_a=-\mathcal L_a[\sqrt y\,V_a(y)].
\tag{4}
$$

Equation (4) includes the full canonical null-descendant subtraction. If it is applied to a coherent repaired candidate, the measure on its left includes the inverse response and the direct anchor. No raw or partially completed field is substituted.

Assume that

$$
p_a(E)\ge0\quad(E\ge g=\kappa a),
\qquad
0<\kappa<1,
\qquad
p_a(g)>0.
\tag{5}
$$

These are the conditions needed to use \(h_a\) as a positive density detector at the cold boundary. The ratio of its vacuum budget to its target value is \(\mathcal B_a/h_a(g)\).

## Positive representation of the polar cost

For \(a>2\), define the continuous scalar kernel

$$
R_a(E)=2\pi\left[
I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})
+I_0(4\pi\sqrt{(a-2)E})
\right],
\qquad E\ge0.
\tag{6}
$$

Its power series and elementary Laplace transform give

$$
R_a(E)>0\quad(E>0),
\qquad
\int_0^\infty e^{-2\pi yE}R_a(E)\,dE
=y^{-1}V_a(1/y).
\tag{7}
$$

Indeed,
\(I_0(4\pi\sqrt{bE})=\sum_{n\ge0}(4\pi^2bE)^n/(n!)^2\).
The second difference in \(b\) vanishes for \(n=0,1\) and is positive for every \(n\ge2\). Termwise integration gives
\(\int_0^\infty2\pi e^{-2\pi yE}I_0(4\pi\sqrt{bE})\,dE
=y^{-1}e^{2\pi b/y}\).
There is no threshold atom in (6).

Every odd \(D\)-jet changes sign under \(y\mapsto1/y\). Hence (7) implies the exact identity

$$
\boxed{
\mathcal B_a
=\int_0^\infty h_a(E)R_a(E)\,dE
=\int_0^\infty p_a(E)W_a(E)\,dE,
\qquad
W_a(E)=e^{-2\pi E}R_a(E)>0.
}
\tag{8}
$$

This is a representation of the scalar thermal functional. It does not assert that \(R_a(E)dE\), placed on an arbitrary spin row, is a full integer-spin modular spectrum.

Put

$$
F(\lambda)=4\pi\sqrt\lambda-2\pi\lambda
=2\pi-2\pi(\sqrt\lambda-1)^2.
\tag{9}
$$

On every fixed compact interval \(0<A\le\lambda\le B<\infty\), the Bessel integral asymptotic gives, uniformly,

$$
W_a(\lambda a)
=a^{-1/2}
\frac{(1-e^{-2\pi\sqrt\lambda})^2}
 {\sqrt{2\sqrt\lambda}}\,
e^{aF(\lambda)}[1+O(a^{-1})].
\tag{10}
$$

For example, this follows directly by applying Laplace's method to
\(I_0(z)=\pi^{-1}\int_0^\pi e^{z\cos t}\,dt\).
On the entire interval \(E\ge0\), the simpler bound

$$
0\le W_a(E)\le2\pi e^{4\pi\sqrt{aE}-2\pi E}
\tag{11}
$$

is sufficient. Equations (10)–(11) retain the exact null-descendant combination in (6); replacing it by a single unnormalized polar term is unnecessary.

## An explicit degree estimate

Choose a fixed interval

$$
\kappa<A<1<B,
\qquad
m:=\min\{F(A),F(B)\}>F(\kappa).
\tag{12}
$$

Set

$$
\begin{aligned}
c&=\frac{A+B}{2},
&d&=\frac{B-A}{2},\\
\ell_\kappa
&=\operatorname{arcosh}\frac{c-\kappa}{d},
&
D_\kappa
&=2\pi(\kappa^{-1/2}-1)
  \sqrt{(A-\kappa)(B-\kappa)}.
\end{aligned}
\tag{13}
$$

Let \(p=p_a\), \(N=N_a\), and \(M=\max_{Aa\le E\le Ba}p(E)\). The positivity assumption makes \(M>0\).

Markov's polynomial inequality provides an interval of length at least
\((B-A)a/[4(N+1)^2]\) on which \(p\ge M/2\), contained in \([Aa,Ba]\). With (10), this gives a positive contribution

$$
\mathcal P_a^{\rm loc}
:=\int_{Aa}^{Ba}p(E)W_a(E)\,dE
\ge
\frac{c_1a^{1/2}}{(N+1)^2}\,M e^{am}.
\tag{14}
$$

For \(0\le\lambda\le\kappa\), Chebyshev extrapolation from the same interval gives

$$
|p(\lambda a)|
\le M e^{N\ell(\lambda)},
\qquad
\ell(\lambda)
=\operatorname{arcosh}\frac{c-\lambda}{d}.
\tag{15}
$$

The exponent in the possible negative low-energy contribution is therefore
\(F(\lambda)+(N/a)\ell(\lambda)\).
If

$$
\frac Na\le D_\kappa,
\tag{16}
$$

this exponent increases on \([0,\kappa]\). In fact,

$$
\frac{d}{d\lambda}
\left[F(\lambda)+\frac Na\ell(\lambda)\right]
=2\pi(\lambda^{-1/2}-1)
-\frac{N/a}{\sqrt{(A-\lambda)(B-\lambda)}}\ge0.
\tag{17}
$$

The product of the first positive factor with the square root decreases as \(\lambda\) increases to \(\kappa\), so (16) proves the final inequality. Combining (11) and (15) now bounds the entire adverse low interval:

$$
\mathcal N_a^{\rm low}
:=\int_0^{\kappa a}|p(E)|W_a(E)\,dE
\le C_1a\,M e^{aF(\kappa)+N\ell_\kappa}.
\tag{18}
$$

Define

$$
\Delta_a
=m-F(\kappa)-\frac Na\ell_\kappa.
\tag{19}
$$

Equations (14) and (18) imply

$$
\frac{\mathcal N_a^{\rm low}}
 {\mathcal P_a^{\rm loc}}
\le
C_2a^{1/2}(N+1)^2e^{-a\Delta_a}.
\tag{20}
$$

Thus, if (16) holds and \(\Delta_a\) stays above a fixed positive number, the negative values of the test below the gap cannot cancel its positive canonical-saddle contribution. All remaining values above the gap contribute nonnegatively to (8), so

$$
\mathcal B_a
\ge(1-o(1))\mathcal P_a^{\rm loc}>0.
\tag{21}
$$

Finally, \(p(\kappa a)\le M e^{N\ell_\kappa}\). Therefore

$$
\boxed{
\frac{\mathcal B_a}{h_a(\kappa a)}
\ge
\frac{c_2a^{1/2}}{(N+1)^2}
\exp\left\{
a\left[4\pi\sqrt\kappa+\Delta_a\right]
\right\}
}
\tag{22}
$$

for all sufficiently large \(a\) under those hypotheses.

The constants depend on the chosen interval and \(\kappa\), but not on polynomial coefficients or their signs. This estimate bounds the actual signed vacuum budget: it is not an absolute-coefficient majorant.

## Sublinear order

Suppose \(N_a=o(a)\). Choose fixed \(A<1<B\) as close to \(1\) as desired. Conditions (16) and (19) hold eventually, because \(m>F(\kappa)\). Equation (22) then gives

$$
\liminf_{a\to\infty}
\frac1a\log\frac{\mathcal B_a}{h_a(\kappa a)}
\ge m+2\pi\kappa.
\tag{23}
$$

Letting the fixed interval approach the canonical saddle yields

$$
\boxed{
N_a=o(a)
\quad\Longrightarrow\quad
\liminf_{a\to\infty}
\frac1a\log\frac{\mathcal B_a}{h_a(\kappa a)}
\ge2\pi(1+\kappa).
}
\tag{24}
$$

The first derivative \(h(E)=(4\pi E-1)e^{-2\pi E}\) attains this exponent. Thus the obstruction is sharp for the entire class of scalar self-dual odd jets of sublinear order.

In particular, increasing the derivative order to \(a/\log a\), \(a^{0.99}\), or any other \(o(a)\) scale cannot supply a fixed exponential improvement. There is no restriction on coefficient conditioning or on the extent of cancellation in the jet representation.

## A linear threshold at \(\kappa=0.15\)

Take the explicit balanced interval

$$
A=0.36,\qquad B=1.96.
\tag{25}
$$

Here

$$
\begin{aligned}
m&=F(0.36)=F(1.96)
 =5.277875658030853\ldots,\\
F(0.15)&=3.924456615091397\ldots,\\
\ell_{0.15}
&=\operatorname{arcosh}(1.2625)
 =0.709587855021521\ldots,\\
D_{0.15}&=6.128190177864761\ldots.
\end{aligned}
\tag{26}
$$

Consequently,

$$
s_*=
\frac{m-F(0.15)}{\ell_{0.15}}
=1.907331182970161\ldots
<D_{0.15}.
\tag{27}
$$

If \(\limsup N_a/a<s_*\), then \(\Delta_a\) stays positive and (22) has an exponent strictly larger than the canonical reserve \(4\pi\sqrt{0.15}\). Therefore any sequence in this jet class satisfying

$$
\frac{\mathcal B_a}{h_a(0.15a)}
\le
\exp[4\pi a\sqrt{0.15}+o(a)]
\tag{28}
$$

must obey the necessary degree condition (1). A different interval or sharper weighted-polynomial estimate may strengthen that numerical threshold.

The same leading conclusions apply to a target displaced by \(O(1)\) from the boundary, or to a detector normalized on a bounded-length boundary cell: the extrapolation exponent changes by \(o(a)\).

This result treats exact scalar self-dual derivative families. A finite family of nearby temperatures is covered only when its replacement by such a jet has a controlled error in the relevant full crossing functional. General angular jets, simultaneous coalescing tilted families, and orders comparable to or larger than \(a\) remain outside the sublinear theorem. The estimate identifies the scale where new signed localization could begin; it does not establish that such localization succeeds.
