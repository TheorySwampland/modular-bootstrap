# Full alternation and a signed thermal residual for the augmented scalar optimizer

Date: 2026-09-23. The actual reserve-weighted scalar optimizer in \(\mathcal P_L+\mathbb R\sqrt E\) has exactly \(L+1\) simple interior switches, positive leftmost sign, and a unique normalized dual test. This holds at every \(a\ge100\), \(0\le L\le21a/25\).

At the current degree \(L=\lfloor18a/25\rfloor\), its fixed thermal residual is eventually negative and has lower exponential rate at least the actual scalar source rate \(S>\pi\). A uniform estimate for the square-root interpolation term is needed for this second statement. Its proof preserves the exact distributed source and does not evaluate the optimizer roots.

The residual is only that of the scalar row of the current ordinary-plus-\(g_C\) construction. This note supplies no lower bound for the all-spin sum, for a residual after thermal corrections, or for the full inverse energy.

## Definition and result

Use
\[
\kappa=\frac1{10},\quad
\alpha=\frac{2001}{10000},\quad v_+=\frac{2499}{10000},\quad
b=\kappa a,\quad l=\alpha a,\quad u=v_+a,\quad C=\frac a4,
\quad g(E)=\sqrt E.
\tag{1}
\]
The actual source functional, reference measure and scalar reserve are those of [weighted rank cost](../output/weighted-rank-cost.md):
\[
\Lambda_a(f)=\int_0^b f(F)q^{\rm vac}_{a,0}(F)\,\frac{dF}{F},
\qquad d\omega_0=\frac{dE}{E},\qquad
\mathcal N_a(f)=\int_l^u H_{a,0}(E)|f(E)|\,\frac{dE}{E}.
\]
For \(\mathcal V_L=\mathcal P_L+\mathbb Rg\), let
\[
B_a^+=\max_{\mathcal N_a(f)=1}\Lambda_a(f),\qquad
r_a^+=B_a^+H_{a,0}\operatorname{sgn}f_a^*\mathbf1_{(l,u)}.
\tag{2}
\]
Attainment and exact matching \(\int f r_a^+d\omega_0=\Lambda_a(f)\) follow from the cited finite-dimensional duality, also for \(L=0\). The source functional is nonzero, since its value on the constant test is positive.

For all \(a\ge100\) and integers \(0\le L\le21a/25\), put \(N=L+1\). The optimizer has the form
\[
\boxed{
r_a^+(E)=B_a^+H_{a,0}(E)
\operatorname{sgn}\prod_{i=1}^{N}(t_i-E)\,\mathbf1_{(l,u)}(E),
\qquad l<t_1<\cdots<t_N<u.
}
\tag{3}
\]
The roots, amplitude, primal profile almost everywhere, and normalized dual test are unique.

Now set \(L=\lfloor18a/25\rfloor\), and let \(v_a=v_{32,a/4}\) be the normalized compact Bessel window. Define the scalar residual
\[
d_a^+=\int_l^u v_a r_a^+\,\frac{dE}{E}-\Lambda_a(v_a).
\]
Then
\[
\boxed{
d_a^+\le-[1-O(a^{-1})]\Lambda_a(v_a)<0,\qquad
\liminf_{a\to\infty}a^{-1}\log|d_a^+|\ge S,
\quad
S=\frac{4\pi}{\sqrt{10}}+\pi\left(\sqrt{\frac35}-1\right)>\pi.
}
\tag{4}
\]
This residual statement is eventual; no finite onset is evaluated. It does not assert equality of the residual rate.

## A square-root root cone for the actual source

For arbitrary \(N\) shell nodes \(t_i\in[l,u]\), let \(\mathcal I_{\boldsymbol t}g\) denote their ordinary degree-\((N-1)\) interpolant, allowing confluent limits. Define
\[
H_{\boldsymbol t}(F)=\mathcal I_{\boldsymbol t}g(F)-g(F).
\]
The elementary Stieltjes representation
\[
\sqrt E=\frac1\pi\int_0^\infty\frac{E}{s+E}s^{-1/2}\,ds
\]
and its divided differences yield
\[
\boxed{
H_{\boldsymbol t}(F)=\frac{\prod_i(t_i-F)}{\pi}K_{\boldsymbol t}(F),
\qquad
K_{\boldsymbol t}(F)=\int_0^\infty
\frac{s^{1/2}\,ds}{(s+F)\prod_i(s+t_i)}.
}
\tag{5}
\]
This identity is valid for every \(F>0\), with continuous extension to \(F=0\). It follows by taking the order-\(N\) divided difference of \(E/(s+E)\), which equals \((-1)^{N-1}s/\prod(s+\text{node})\). In particular \(H_{\boldsymbol t}>0\) on the source and is decreasing there.

For \(0\le F\le b<l\),
\[
\boxed{K_{\boldsymbol t}(F)\le K_{\boldsymbol t}(0)
\le2N K_{\boldsymbol t}(b).}
\tag{6}
\]
To see the second inequality, normalize the positive integrable density
\[
s^{-1/2}\prod_i(s+t_i)^{-1}\,ds.
\]
Its likelihood ratio to the same density with all \(t_i=l\) is a positive constant times \(\prod_i(s+l)/(s+t_i)\), an increasing function of \(s\). Thus it increases the expectation of any increasing function; the claim follows directly by integrating the product of two increasing differences against the reference product measure. Consequently
\[
\frac{K_{\boldsymbol t}(b)}{K_{\boldsymbol t}(0)}
=\mathbb E\frac{s}{s+b}
\ge\mathbb E_{\rm ref}\frac{s}{s+l}=\frac1{2N}.
\]
Under the reference density \(s/(s+l)\) is Beta \((1/2,N-1/2)\); \(N\ge1\) suffices. The same argument with \(b=l\) will be used later.

Writing \(P(F)=\prod_i(t_i-F)\), equations (5)–(6) give
\[
H_{\boldsymbol t}(b)\le H_{\boldsymbol t}(F)
\le2N H_{\boldsymbol t}(b)\frac{P(F)}{P(b)}
\quad(0\le F\le b).
\tag{7}
\]
The actual scalar source decomposition from [weighted optimizer](../output/weighted-optimizer.md), (7), is
\[
q^{(1)}_{a,0}(F)=8\sinh^2(A_a\sqrt F)\sinh^2(A'_a\sqrt F)\ge0,
\qquad
|q^{\rm vac}_{a,0}-q^{(1)}_{a,0}|
\le512aF e^{2\pi\sqrt{aF}}.
\tag{8}
\]
Here \(A_a=\pi(\sqrt a+\sqrt{a-2})\) and \(A'_a=2\pi/(\sqrt a+\sqrt{a-2})\). The scalar remainder includes the origin.

For \(L\le21a/25\), \(a\ge100\), one has \(N/a\le17/20\). The derivative with respect to \(x=F/a>0\) of
\[
2\pi\sqrt x+\frac1a\log\frac{P(ax)}{P(b)}
\]
is greater than \(9-17/2=1/2\), using \(\pi>3\), \(\sqrt\kappa<1/3\), and \(\alpha-\kappa>1/10\). Hence (7) bounds the entire signed remainder contribution by
\[
\int_0^b H_{\boldsymbol t}(F)
|q^{\rm vac}_{a,0}-q^{(1)}_{a,0}|\,\frac{dF}{F}
\le1024\kappa a^2N H_{\boldsymbol t}(b)e^{21a/10}.
\tag{9}
\]
The source numerator \(F\) cancels the reference denominator first.

The finite denominator-one lower bound in the same canonical proof is
\(q^{(1)}_{a,0}(F)>e^{3a}/4\) on \(b-1\le F\le b\), for every \(a\ge100\). Therefore
\[
\boxed{
\Lambda_a(H_{\boldsymbol t})
\ge H_{\boldsymbol t}(b)
\left[\frac{e^{3a}}{4\kappa a}
-1024\kappa a^2N e^{21a/10}\right]>0.
}
\tag{10}
\]
Indeed \(N\le a\), so positivity follows from
\(e^{9a/10}>4096\kappa^2a^4\). The ratio of its two sides increases for \(a\ge100\); at \(a=100\), \(e^{90}>2^{90}>4,096,000,000\). This proves a finite actual-source root-cone inequality without asserting that the full vacuum measure is positive.

## Full alternation

A nonzero \(f=p+cg\in\mathcal V_L\) has at most \(N\) zeros counting multiplicity on the shell. If \(c\ne0\), its \(N\)-th derivative is \(cg^{(N)}\), which never vanishes there; repeated Rolle proves the claim. If \(c=0\), the polynomial bound is stronger.

As in [weighted optimizer](../output/weighted-optimizer.md), dual equality forces the attained primal profile to be unique almost everywhere. Let \(d\le N\) be its interior sign changes. If \(d\le L\), the reduced polynomial with those \(d\) roots and the same sign is also dual optimal: its integral against the already saturated feasible primal attains the dual bound. The ordinary actual scalar root cone then forces its leftmost sign to be positive and \(d\ge L\). This argument is valid also for \(L=0\).

If \(d=L\), form \(H_{\boldsymbol t}\) with nodes \(l\) and the \(L\) switching roots. It belongs to \(\mathcal V_L\), and (10) gives a positive source functional. But (5) shows that on the shell its sign is the negative of the primal sign:
\[
\prod_{i=1}^{N}(t_i-E)
=(l-E)\prod_{\text{switch}}(t_i-E).
\]
Its pairing with the primal is strictly negative, contradicting matching. Thus \(d=N\), and all roots are simple and interior.

With these \(N\) switching roots, (5) gives \(H_{\boldsymbol t}\) the positive leftmost sign. Equation (10) fixes the optimizer's orientation to that sign, proving (3). For dual uniqueness, any \(p+cg\) vanishing at the same roots satisfies
\[
p+cg+cH_{\boldsymbol t}=p+c\mathcal I_{\boldsymbol t}g.
\]
The right side is a degree-\(L\) polynomial with \(N=L+1\) zeros, so it vanishes identically. The augmented test is therefore proportional to \(H_{\boldsymbol t}\); normalization fixes the positive multiple.

## The exact augmented interpolant

From now on \(L=\lfloor18a/25\rfloor\), \(N=L+1\), and \(\theta=N/a\in[71/100,73/100]\). Use the \(N\) actual switching roots from (3), let \(\mathcal I\) be their ordinary degree-\((N-1)\) interpolant, and put
\[
R_v=v_a-\mathcal I v_a,\qquad H=\mathcal I g-g,\qquad
\gamma_a=\frac{R_v(l)}{H(l)}.
\]
The unique augmented interpolant of \(v_a\) at \(l,t_1,\ldots,t_N\) is
\[
\boxed{
p_{\rm aug}=\mathcal I v_a+\gamma_a H,\qquad
R_{\rm aug}:=v_a-p_{\rm aug}=R_v-\gamma_a H.
}
\tag{11}
\]
These are exact signs. Since the roots are strictly greater than \(l\), \(H(l)>0\). The eventually positive shell derivative \(S_N=(-1)^Nv_a^{(N)}\) makes \(R_v(l)>0\), so \(\gamma_a>0\). Source positivity of \(R_v\) alone is insufficient, because (11) subtracts another positive term. We next bound that term.

## A uniform bound for the square-root term

The exact derivative formula and uniform expansion in [weighted residual probe](weighted-residual-probe.md), (5)–(9), imply, eventually on the entire scalar shell,
\[
S_N>0,\qquad
7<\frac{S_{N+1}}{S_N}<14.
\tag{12}
\]
For the upper bound the limiting ratio is \(2\pi q_\theta(1-4E/a)\le\pi^2/\theta\le48400/3479<14\). For the lower bound one uses \(q>5/4\) and \(\pi>3\). The adjacent order \(N+1\) is covered by one extra fixed shift in the same uniform Bessel expansion, or by a slightly enlarged compact order range. Both inequalities have fixed margins.

Let \(Y\) be the Dirichlet barycenter of the \(N\) roots and \(s\), independently, have Beta \((N,1)\) density \(Ns^{N-1}\). Equations (5) and the normalized Hermite–Genocchi formula give
\[
\boxed{
\gamma_a H(F)=
\frac{\prod_i(t_i-F)}{N!}\frac{K(F)}{K(l)}
\mathbb E_{Y,s}S_N(l+s(Y-l)).
}
\tag{13}
\]
No small product \(\prod_i(t_i-l)\) remains in this identity.

Since \(S_N'=-S_{N+1}\), (12) yields
\[
S_N(l+s(Y-l))\le S_N(Y)e^{14(Y-l)(1-s)}.
\]
Use \(\log s\le s-1\) to conclude
\[
\mathbb E_s S_N(l+s(Y-l))
\le\frac{N}{N-1-14a(v_+-\alpha)}S_N(Y)
<261S_N(Y)
\tag{14}
\]
for \(a\ge100\), once (12) holds. The denominator is positive, since
\[
\frac{71}{100}-14(v_+-\alpha)=\frac8{625},
\qquad
\frac{(73/100)a}{(8/625)a-1}\le\frac{1825}{7}<261.
\]
Equation (6) with \(b=l\) gives \(K(F)/K(l)\le2N\) for every \(0\le F\le b\). The sharper bound \(K(F)/K(l)\le l/F\) is also valid for \(0<F\le b\), but is not needed.

Apply the exact Dirichlet identity
\(\prod_i(t_i-F)\mathbb E(Y-F)^{-N}=1\).
Equations (13)–(14) imply
\[
\boxed{
0<\gamma_a H(F)
\le522N\sup_{l\le Y\le u}
\frac{(Y-F)^NS_N(Y)}{N!}
\qquad(0\le F\le b).
}
\tag{15}
\]
The argument is uniform in every root location, including arbitrarily small distances to \(l\).

Write \(F=af\), \(Y=ay\). The phase of the right side after Stirling is
\[
\psi_{\theta,f}(y)+\theta\log(2\pi e/\theta),\qquad
\psi_{\theta,f}(x)=\theta\log(x-f)+F_\theta(1-4x)-\pi.
\]
The source saddle in the residual-probe theorem satisfies
\[
x_*=f+\frac{\theta\sqrt{1-4f}}{2\pi}
<\alpha-\frac1{200},\qquad
\psi''_{\theta,f}(x)\le-10\quad(x_*\le x\le v_+).
\]
The first bound follows from
\(1/10+(73/100)(31/40)/6<\alpha-1/200\);
the second follows from \(\theta/(x-f)^2\ge(71/100)/(1/4)^2>10\).
Since the maximum phase equals \(V(f)=\pi(\sqrt{1-4f}-1)\),
\[
\boxed{
0<\gamma_a H(af)
\le Ca^M\exp\{a[V(f)-1/8000]\}
\qquad(0\le f\le\kappa).
}
\tag{16}
\]
Here \(C,M\) are fixed and independent of roots and floor offsets. This is the strict source-side gain; it does not come from a separate norm estimate on \(\gamma_a\).

The node-uniform theorem in [weighted residual probe](weighted-residual-probe.md), (17)–(20), therefore applies to \(R_{\rm aug}\) as well:
\[
R_{\rm aug}(af)=v_a(af)[1+O(a^{-1})]\quad(9/100\le f\le1/10),
\quad
|R_{\rm aug}(af)|\le Ca^Me^{aV(f)}\quad(0\le f\le1/10),
\]
\[
\boxed{
\Lambda_a(R_{\rm aug})=[1+O(a^{-1})]\Lambda_a(v_a)>0,\qquad
\lim a^{-1}\log\Lambda_a(v_a)=S.
}
\tag{17}
\]
The actual source comparison retains the factor \(F\) in (8) until it cancels \(dF/F\). Its arithmetic remainder has rate at most \(S-2\pi\sqrt\kappa\), while (16) has an additional fixed source exponent gap. No pointwise positivity of the actual vacuum is used.

## Shell error sign

Let \(c_N=\Gamma(N-1/2)/(2\sqrt\pi)>0\). Then
\[
g^{(N)}=(-1)^{N-1}c_NE^{1/2-N},
\]
\[
\left(\frac{v_a^{(N)}}{g^{(N)}}\right)'
=\frac{E^{N-1/2}}{c_N}
\left[S_{N+1}-\frac{N-1/2}{E}S_N\right]>0
\tag{18}
\]
on the shell. Indeed (12) gives the first ratio \(>7\), while
\((N-1/2)/E\le(73/100)/\alpha<15/4\).

For completeness, the required determinant sign follows from Rolle alone. A nonzero \(p+Ag\) has at most \(N\) zeros counting multiplicity. For \(p+Ag+Bv_a\), division of its \(N\)-th derivative by \(g^{(N)}\) gives \(A+Bv_a^{(N)}/g^{(N)}\). By (18), this has at most one zero if \(B\ne0\). Thus the extended function has at most \(N+1\) zeros. The cases \(B=0\), or \(A=B=0\), reduce to the preceding bounds.

Both corresponding evaluation determinants are nonzero on their ordered-node simplices. Their signs are constant there and can be computed by coalescing nodes. The base Wronskian has sign \((-1)^{N-1}\), and the extended one is positive:
\[
W(1,E,\ldots,E^{N-1},g,v_a)
=\left(\prod_{j=0}^{N-1}j!\right)
(g^{(N)})^2\left(\frac{v_a^{(N)}}{g^{(N)}}\right)'>0.
\]
Take the augmented determinant with interpolation rows \(l,t_1,\ldots,t_N\) followed by the evaluation row \(E\). Dividing by the base determinant gives exactly \(R_{\rm aug}(E)\). Sorting the last row contributes the sign of \((E-l)\prod_i(E-t_i)\). Therefore
\[
\boxed{
\operatorname{sgn}R_{\rm aug}(E)
=-\operatorname{sgn}\left[(E-l)\prod_i(t_i-E)\right]
}
\tag{19}
\]
away from the interpolation nodes. In particular \(R_{\rm aug}r_a^+\le0\) throughout the shell.

Since \(p_{\rm aug}\in\mathcal V_L\), exact matching gives
\[
d_a^+
=\int_l^u R_{\rm aug}r_a^+\,\frac{dE}{E}
-\Lambda_a(R_{\rm aug})
\le-\Lambda_a(R_{\rm aug}).
\tag{20}
\]
Equation (17) proves (4).

## Scope

The full-alternation theorem is finite at \(a\ge100\) and includes the actual distributed scalar source. The thermal residual theorem concerns the current degree \(0.72a\), uses an eventual uniform derivative bound, and gives a lower rather than an exact residual rate.

The scalar profile here is precisely the augmented optimizer used by the current ordinary-plus-\(g_C\) construction. Its source-sized signed thermal residual may still be canceled by the other spin rows, or by a subsequently imposed thermal correction. Neither possibility is settled here. No old Legendre source-survival theorem, full-spin positivity assumption, or root-distribution model is used.

## Review

Two independent reviewers read equations (1)–(20) in full after separately deriving the square-root root cone, full alternation, Beta–Dirichlet source estimate, and Rolle determinant orientation. Both full reviews passed. They checked \(N=1\), the scalar source origin, all node-clustering limits, exact cancellation of the small product at \(l\), the adjacent-index shift, the factor \(261\), the strict source gap \(1/8000\), and the actual-source and shell signs. One optional \(l/F\) estimate was explicitly restricted to its intended source domain; no proof or conclusion changed.

The parent independently read the entire proof and checked the same finite-source, normalization, and determinant arguments. Exact rational checks of the finite root-cone threshold, derivative margins, Beta factor, saddle separation, curvature, and scalar rank ratio all passed. The earlier ordinary-scalar residual theorem also has two complete independent reviews. These arithmetic checks do not replace the uniform asymptotic proof. No source quadrature, optimizer root, numerical density, or inverse computation was performed. This note remains a work result with the scalar scope stated above.
