# The scalar multiplicity cannot cancel the full derivative source

The large integer multiplicity chosen to cancel the scalar cut preserves the exact derivative exponent of the original Padé source. The scalar choice has size comparable to the leading scalar density at the gap. The derivative residual has one sign on every retained spin row, and the leading MWK source occupies order \(\sqrt a\) comparable rows. Consequently the gap atom is smaller than the full leading derivative contribution by \(O(a^{-1/2})\), even though both have the same exponential rate.

For the actual modified source \(\widetilde h\) in [the augmentation theorem](augmented-source-module.md), this proves

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log\frac{|\langle\dot G,\widetilde h\rangle|}
{\sqrt{Q_{\beta a}(\dot G)}}
=R_{\rm act},
\qquad
7.51716<R_{\rm act}<7.519653
<4\pi\sqrt\beta .
}
\tag{1}
$$

Thus the earlier upper estimate for this observable is an exact rate. The result supplies no upper bound on the full inverse norm.

The [entry](../ENTRY.md) was read in full. The inputs are the exact positive cut residual and multiplicity in [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md), the unchanged derivative module in [the augmentation theorem](augmented-source-module.md), the [actual coupled Padé exponent](pade-coupled-potential.md), and the full integer-spin density in [angular source bandwidth](angular-source-bandwidth.md). The argument below sharpens a scalar prefactor and uses the already established positive source formula. No certificate is rerun.

## Scalar multiplicity scale

Keep

$$
\kappa=.15,\quad \beta=.36,\quad
c=.255,\quad d=.025,\quad
\epsilon_0=.001,\quad g=\kappa a,\quad B=\beta a,
\quad \frac na\longrightarrow\nu=.2272.
\tag{2}
$$

Write \(r_a(E)>0\) for the exact scalar cut residual. Its selected real multiplicity and rounded integer are

$$
M_*=\frac{\int_{\epsilon_0a}^{g}
r_a(E)\rho^{\rm MWK}_{a,0}(E)\,dE}{r_a(g)},
\qquad
|M-M_*|\le\frac12.
\tag{3}
$$

Here \(\rho^{\rm MWK}_{a,0}\) is the ordinary energy density, rather than the numerator relative to \(dE/E\). On this fixed macroscopic interval it is positive for large \(a\). Set

$$
S(x)=4\pi\sqrt x,\qquad
f(x)=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),
\qquad h(x)=\operatorname{arcosh}\frac{c-x}{d}.
\tag{4}
$$

The exponential comparison for \(r_a\) can be sharpened to a constant prefactor:

$$
\frac{r_a(ax)}{r_a(g)}
\le C\exp\{a[f(x)-f(\kappa)]
+n[h(x)-h(\kappa)]\},
\qquad \epsilon_0\le x\le\kappa.
\tag{5}
$$

Every constant in this note is independent of large \(a\). To verify the sharpening, use the exact representation

$$
r_a(E)=\frac{\Pi_B(E)}{P_a(E)}
\int_0^\infty P_a(-u)\ell_n(E,u)\,d\mu_B(u),
\qquad P_a=F_aW_a.
\tag{6}
$$

The finite normalized factor \(F_a=\mathcal P_\Lambda^2\) is uniformly bounded above and below on the retained source interval. Every root of \(W_a\) is at least \(B\), so \(W_a(g)/W_a(E)\le1\) for \(E\le g\).

The Legendre expression for \(\ell_n\) has the form

$$
\ell_n(E,u)=\frac{n+1}{E+u}
P_n(v)Q_n(q)
\left[\frac{P_{n+1}(v)}{P_n(v)}
-\frac{Q_{n+1}(q)}{Q_n(q)}\right],
\quad
v=\frac{c-E/a}{d},\quad q=\frac{c+u/a}{d}.
\tag{7}
$$

The bracket has uniform positive lower and upper bounds for the indicated compact range of \(v\), uniformly for all \(u\ge0\), since \(0<Q_{n+1}(q)/Q_n(q)<1\). The uniform fixed-\(v\) Legendre expansion gives

$$
\frac{P_n(v)}{P_n(p_0)}
\le C e^{n[h(E/a)-h(\kappa)]},
\qquad p_0=4.2.
\tag{8}
$$

The factor \(n^{-1/2}\) cancels in this ratio. Also \((g+u)/(E+u)\le\kappa/\epsilon_0\). Thus the comparison of the positive integrands in (6) has a constant prefactor.

For the remaining product, put \(u_j=4\sqrt B\sqrt{E_j(B)-B}\). Its accepted zero count is \(u_j=j+O(1)\), uniformly in \(j,B\). Stieltjes integration against this bounded counting discrepancy gives, uniformly on the retained source,

$$
-\frac{\Pi_B'(E)}{\Pi_B(E)}
=\sum_{j\ge1}\frac1{E_j(B)-E}
=\frac{2\pi\sqrt B}{\sqrt{B-E}}+O(a^{-1}).
\tag{9}
$$

Indeed the comparison integral is
\(\int_0^\infty(B-E+u^2/(16B))^{-1}\,du\), while the discrepancy error is bounded by a constant times \((B-E)^{-1}\). Integrating (9) between \(ax\) and \(g\) proves

$$
\frac{\Pi_B(ax)}{\Pi_B(g)}
=\exp\{a[f(x)-f(\kappa)]+O(1)\}.
\tag{10}
$$

Equations (6)–(10) prove (5). They also give a two-sided constant comparison \(r_a(E)/r_a(g)\asymp1\) on \(g-1\le E\le g\). For the only growing factor not already compared in both directions, use
\[
0\le\log\frac{W_a(E)}{W_a(g)}
\le\frac{m+K}{B-g-1}=O(1).
\]

The exact leading scalar MWK density is

$$
\rho^{(1)}_{a,0}(ax)
=\frac{e^{S(x)a}}a
\frac{(1-e^{-2\pi\sqrt x})^2}{2x}
[1+O(a^{-1})].
\tag{11}
$$

The error is uniform on \([\epsilon_0,\kappa]\); the full MWK remainder has a uniform exponential deficit there. Consequently

$$
\frac{\rho^{\rm MWK}_{a,0}(ax)}
{\rho^{(1)}_{a,0}(g)}
\le C e^{a[S(x)-S(\kappa)]}.
\tag{12}
$$

The source phase used in the scalar multiplicity proof has derivative

$$
S'(x)+f'(x)+\frac na h'(x)
=\frac{2\pi}{\sqrt x}
-\frac{2\pi\sqrt\beta}{\sqrt{\beta-x}}
-\frac{n/a}{\sqrt{(c-x)^2-d^2}}>5
\tag{13}
$$

throughout the interval for all sufficiently large \(a\). The previously established limiting lower bound is \(5.76\); the fixed degree additions and rounding preserve the weaker displayed bound. Integrating (5) and (12) now gives \(M_*\le C\rho^{(1)}_{a,0}(g)\), since the physical endpoint integral is bounded by \(\int_0^\infty e^{-5t}\,dt\). Restricting to \(g-1<E<g\) gives the opposite inequality. Since this density diverges exponentially, rounding preserves both bounds:

$$
\boxed{
M\asymp M_*\asymp \rho^{(1)}_{a,0}(g)
\asymp a^{-1}e^{4\pi\sqrt\kappa\,a}.
}
\tag{14}
$$

This is stronger than knowing the logarithmic multiplicity rate alone.

## Full spin contribution

Let

$$
\mathcal E_a(\xi)
=(q_a-\xi)
\left(F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}\right),
\qquad
Z_a(E)=-v_B(E)\mathcal E_a(\xi(E)).
\tag{15}
$$

In (15), \(F_a\) denotes the positive Stieltjes function, distinct from the finite factor in (6). The exact Padé square has \(\mathcal E_a<0\) on the retained source, while \(v_B>0\) there for large \(a\). Hence \(Z_a(E)>0\). Its dependence is only on energy, including when it is integrated over nonzero spin rows.

On \(g-1\le E\le g\),

$$
C^{-1}\le\frac{Z_a(E)}{Z_a(g)}\le C.
\tag{16}
$$

For the Padé factor this follows directly from its positive square formula. The logarithmic derivatives of its target-zero product and denominator are \(O(a)\) in the scaled coordinate \(\xi\), since the source remains separated from both root supports. The positive integral has bounded logarithmic derivative in that coordinate. Conversion to physical \(E\) divides by \(ad\), giving an \(O(1)\) bound. The same bound for \(v_B\) follows from its fixed-order interior Bessel formula.

The complete leading spin sum, including both signs of the integer spin, satisfies

$$
\sum_J\rho^{(1)}_{a,J}(ax)
=e^{S(x)a}a^{-1/2}
\frac{(1-e^{-2\pi\sqrt x})^2}
{\sqrt2\,x^{1/4}}
[1+O(a^{-1})].
\tag{17}
$$

This is the uniform Gaussian sum proved in the bandwidth note. In particular it retains the canonical null factors and integrable spin edges. Combining (11), (16), and (17) on a fixed physical endpoint interval yields

$$
L_a:=\sum_J\int_{\epsilon_0a}^{g}
Z_a(E)\rho^{(1)}_{a,J}(E)\,dE
\ge c\sqrt a\,\rho^{(1)}_{a,0}(g)Z_a(g).
\tag{18}
$$

There is no cancellation in \(L_a\). Equations (14) and (18) prove the quantitative atom estimate

$$
\boxed{
\frac{MZ_a(g)}{L_a}\le\frac C{\sqrt a}\longrightarrow0.
}
\tag{19}
$$

The full signed MWK remainder is also negligible relative to \(L_a\). Partition the retained interval into physical intervals of lengths between one and two. The accepted all-spin remainder envelope, integrated over any such interval with left endpoint \(ax\), is at most \(\operatorname{poly}(a)e^{2\pi a\sqrt x}\), uniformly in the retained compact range. This integrated estimate includes the integrable singularities at nonzero spin edges; a pointwise density comparison at those edges is unnecessary. The logarithmic derivative argument for (16) applies uniformly on the whole retained interval, so the supremum and infimum of \(Z_a\) on each partition element have bounded ratio. Equation (17), integrated over the same element, has exponent \(4\pi a\sqrt x\), with uniform polynomial prefactors. Comparing on each element and then summing bounds the absolute remainder contribution by
\[
\operatorname{poly}(a)e^{-2\pi\sqrt{\epsilon_0}\,a}L_a=o(L_a).
\]
Thus no signed remainder or spin edge is omitted.

The exact raw derivative source for
\(\sigma_M=\mu^{\rm MWK}_{0<E\le g}-M\delta_{(g,0)}\)
therefore obeys

$$
\boxed{
\sum_J\int_{E>\epsilon_0a}
v_B(E)\mathcal E_a(\xi(E))\,d\sigma_{M,J}(E)
=-L_a[1+O(a^{-1/2})+o(1)].
}
\tag{20}
$$

In particular its eventual sign is negative.

## Exact derivative exponent

Set

$$
\varepsilon_a=
\left|F_a(-p_0)-\frac{A_{m,a}(-p_0)}{Q_{m,a}(-p_0)}\right|.
\tag{21}
$$

The unchanged positive endpoint comparison and increasing source phase from [positive-resolvent transport](frobenius-transport.md), at the admitted degree \(m=\lfloor .227a\rfloor\), give the upper bound

$$
L_a\le
\varepsilon_a
\exp\{[S(\kappa)+f(\kappa)]a+o(a)\}.
\tag{22}
$$

The endpoint interval in (18), the fixed-order asymptotic of \(v_B(g)\), and \(q_a+p_0\asymp1\) give the matching lower rate. Hence

$$
L_a=
\varepsilon_a
\exp\{[S(\kappa)+f(\kappa)]a+o(a)\}.
\tag{23}
$$

The derivative module is unchanged by the finite augmentation. Its exact residual is \(\mathcal E_a/(4\pi a)\); the harmless normalization has zero exponential rate. The replacement of the actual dual columns by \(v_B\), the retained low block, and the full actual transport error have normalized rates strictly below \(7.51716\), as recorded in the augmentation theorem. The matching actual derivative energy has exponent \(-8\pi\beta a\). Applying these interfaces to (20)–(23) gives

$$
\frac{|\langle\dot G,\widetilde h\rangle|}
{\sqrt{Q_{\beta a}(\dot G)}}
=\varepsilon_a
\exp\left\{
4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]a+o(a)
\right\}.
\tag{24}
$$

The coupled-potential theorem proves
\[
\lim_{a\to\infty}a^{-1}\log\varepsilon_a
=-2(.227)g_{\rm act}.
\]
Substitution into (24) proves (1).

The scalar cut cancellation therefore coexists with the original exact derivative rate. Its effect is substantial on the scalar branch coordinate, while its contribution to this full-spin observable has a vanishing relative size. The signed middle radial interval, complementary collar modes, and full inverse energy still require their own estimates.
