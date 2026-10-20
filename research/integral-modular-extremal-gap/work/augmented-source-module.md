# The modified source retains its Padé module

The source with the large integer gap multiplicity and canceled scalar branch retains the improved Padé estimate. Its denominator differs from the original module denominator by a fixed-degree polynomial, and the increased projection degree still lies strictly within the same exact weighted orthogonality budget. The projection residual on every admitted module vector is unchanged.

Consequently the actual modified source has rate below \(7.521824\) on the genuine growing angular span, including its projection into the small spectral block. This puts the scalar branch cancellation and the stronger angular estimate on one source. It does not bound the complementary inverse modes or the full screened collar.

The subsequent [radial-window obstruction](radial-window-obstruction.md) proves that this fixed source nevertheless fails the complete inverse estimate: its actual inverse-norm lower rate is greater than \(7.88\), above the target cap. The controlled-direction results below remain valid; they do not extend to the full source norm.

The [entry](../ENTRY.md) was read in full. The inputs are the exact module in [window block transport](window-block-transport.md), the fixed augmentation and integer choice in [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md), the [sharper actual zero estimate](pade-szego-rate.md), and the source and Gram interfaces in [growing angular source](growing-angular-source.md) and [large angular Gram](large-angular-gram.md). No numerical certificate is rerun.

## Source and denominator

Keep

$$
\kappa=.15,\qquad \beta=.36,\qquad s=.23,\qquad z=.28,
\qquad c=.255,\qquad d=.025,\qquad \epsilon_0=.001,
\tag{1}
$$

with \(B=\beta a\), \(g=\kappa a\), \(\xi=(E/a-c)/d\), and \(t=E/B-1\). Write

$$
\begin{aligned}
m&=\lfloor .227a\rfloor,&K&=\lfloor .0001a\rfloor,&k_a&=\deg L_a\le68,\\
D&=L_a\mathcal P_\Lambda t^KQ_{m,a},
&n&=m+k_a+2K+68.
\end{aligned}
\tag{2}
$$

All factors use the affine arguments already fixed in the module construction. Set

$$
A_a(\xi)=(c+d\xi)\mathcal P_\Lambda(t(\xi)),
\qquad \widetilde D=A_aD,\qquad \widetilde n=n+140.
\tag{3}
$$

Multiplying \(A_a\) by \(a\) would give the physical factor \(E\mathcal P_\Lambda\); the nonzero constant has no effect on transport. Its degree is at most \(69\). On the retained source and target, its absolute value and its reciprocal are polynomially bounded in \(a\), after the accepted fixed normalization.

Let \(M(a)\) be precisely the nearest positive integer chosen from the scalar cut residual in [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md#choice-of-integer-multiplicity). Thus

$$
M(a)\le\operatorname{poly}(a)e^{4\pi\sqrt\kappa\,a},
\qquad
|s_B(\nu_>(M(a)))|\le\frac12r_a(g).
\tag{4}
$$

The first bound includes the rounding error. It follows from that note's positive residual comparison and increasing endpoint phase; the weaker logarithmic equality alone is not needed here.

Define

$$
\sigma_M=\mu^{\rm MWK}_{0<E\le g}-M(a)\delta_{(g,0)},
\qquad \sigma_{M,>}=\mathbf1_{E>\epsilon_0a}\sigma_M.
\tag{5}
$$

Use the actual dual column \(q_{\beta,J}\), not its raw interior approximation, in the transport:

$$
\widetilde w_J(E)=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{\widetilde D(\xi(E))}{q_{\beta,J}(E)}
\int K_{\widetilde n}(\xi(E),\xi(y))
\frac{q_{\beta,J}(y)}{\widetilde D(\xi(y))}
\,d\sigma_{M,>,J}(y)
\quad(sa<E<za).
\tag{6}
$$

It is zero elsewhere. Here \(\xi(E)\) denotes the scaled coordinate defined above, and \(K_{\widetilde n}\) is ordinary Legendre projection with Lebesgue measure on \([-1,1]\). The complete actual source and its band response are

$$
\widetilde\nu=-\sigma_M+\widetilde w\,d\omega,
\qquad \widetilde h=(R\widetilde\nu)|_{\Omega_B}.
\tag{7}
$$

The raw transport replaces \(q_{\beta,J}\) by \(v_B\). It is this raw counterpart that defines \(M(a)\) and the canceled scalar coordinate. The actual-to-raw difference remains part of the accepted complete error estimate. Both versions retain the whole low source block.

The box argument already proves that (6) stays exponentially inside the permitted target reserve. The fixed factor in (3), the fixed increase in projection degree, and (4) alter only polynomial endpoint factors. They do not change the actual Padé pair \(Q_{m,a},A_{m,a}\) or its positive spectral measure.

## Exact augmentation lemma

Use the original exact error

$$
\mathcal E_a(\xi)
=(q_a-\xi)
\left(F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}\right),
\qquad
\varpi_a(\xi)=L_a(\xi)(q_a-\xi).
\tag{8}
$$

The notation \(A_{m,a}\) in (8) is the Padé numerator, distinct from the fixed multiplier \(A_a\) in (3). Weighted orthogonality states

$$
\int_{-1}^1p(\xi)\varpi_a(\xi)
[Q_{m,a}F_a-A_{m,a}](\xi)\,d\xi=0
\qquad(\deg p\le2m).
\tag{9}
$$

For any of the admitted module ratios \(\mathcal R=a_{\mathcal R}+b_{\mathcal R}r_1\), the original algebra gives

$$
D\mathcal R=p_{\mathcal R}
+\varpi_aS_{\mathcal R}(Q_{m,a}F_a-A_{m,a}),
\qquad
\deg p_{\mathcal R}\le n,\qquad
\deg S_{\mathcal R}\le2K+67,
\tag{10}
$$

where

$$
\frac{\varpi_aS_{\mathcal R}
(Q_{m,a}F_a-A_{m,a})}{D}
=\frac{b_{\mathcal R}}{4\pi a}\mathcal E_a.
\tag{11}
$$

Multiplication by \(A_a\) produces a polynomial part of degree at most \(n+69<\widetilde n\). Its remaining term is orthogonal to every polynomial through degree \(\widetilde n\), provided

$$
\widetilde n+\deg(A_aS_{\mathcal R})
\le m+k_a+4K+344\le2m.
\tag{12}
$$

The last inequality holds for all sufficiently large \(a\), since
\(m-4K=.2266a+O(1)\) and \(k_a\le68\). Therefore

$$
\boxed{
\mathcal R-
\frac{\Pi_{\widetilde n}(\widetilde D\mathcal R)}
{\widetilde D}
=\frac{b_{\mathcal R}}{4\pi a}\mathcal E_a .
}
\tag{13}
$$

No approximation appears in (13). It is the same residual as before augmentation. This applies to the Taylor ratios through order \(K\) and to every angular ratio satisfying the original degree criterion. In particular, the common order and normalization used for \(\sqrt B\le L\), \(L\log B=o(B)\), do not alter (12).

More generally, any fixed-degree polynomial augmentation admits the same argument after an adequate fixed increase in projection degree. The linear orthogonality slack, not the sign of the extra polynomial, is the reason the module survives. Its separation from the physical source and target is needed separately for the box and error bounds.

## The large atom fits the improved source estimate

Let

$$
g_{\rm Sz}=1.7627563765\ldots,\qquad
R_{\rm Sz}
=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
-2(.227)g_{\rm Sz}<7.521824.
\tag{14}
$$

The actual Padé endpoint error satisfies

$$
\varepsilon_a
=\left|F_a(-p_0)-\frac{A_{m,a}(-p_0)}{Q_{m,a}(-p_0)}\right|
\le\operatorname{poly}(a)e^{-2mg_{\rm Sz}},
\qquad p_0=4.2.
\tag{15}
$$

The existing positive error comparison controls the retained source by its right endpoint:

$$
\left|F_a(\xi(x))-\frac{A_{m,a}(\xi(x))}{Q_{m,a}(\xi(x))}\right|
\le C\varepsilon_a
\left(\frac{s-x}{s-\kappa}\right)^{2m+1},
\qquad \epsilon_0\le x\le\kappa.
\tag{16}
$$

The complete MWK integral of \(|v_B\mathcal E_a|\) has its maximal exponent at \(x=\kappa\). This is the original whole-source estimate, with (15) replacing its weaker constant. The new atom contributes at most

$$
\begin{aligned}
M(a)|v_B(g)\mathcal E_a(\xi(g))|
&\le
\exp\left\{
\left[
4\pi\sqrt\kappa
+4\pi\sqrt{\beta(\beta-\kappa)}
-4\pi\beta-2(.227)g_{\rm Sz}
+o(1)
\right]a
\right\}\\
&=\exp[(R_{\rm Sz}-4\pi\beta+o(1))a].
\end{aligned}
\tag{17}
$$

It is bounded with its full multiplicity. It is not treated as the old unit-atom error. Hence

$$
\boxed{
\sum_J\int
|v_B(E)\mathcal E_a(\xi(E))|
\,d|\sigma_{M,>,J}|(E)
\le\exp[(R_{\rm Sz}-4\pi\beta+o(1))a].
}
\tag{18}
$$

Every MWK spin row and its remainder are retained. Multiplying the integrand by a family \(b_{\mathcal R}\) bounded by \(e^{o(a)}\) preserves (18).

## Actual growing angular span

Let \(V_{B,j}\), \(F_{B,j}=\mathbf1_{\Omega_B}V_{B,j}\), \(1\le j\le L\), be the genuine angular family of [large angular Gram](large-angular-gram.md), with

$$
\sqrt B\le L,\qquad L\log B=o(B).
\tag{19}
$$

The functions and their actual Gram matrix are unchanged. Their rowwise ratios \(\mathcal R_{j,J}=V_{B,j,J}/v_B\) satisfy (10), with
\(\sup|b_{j,J}|\le e^{o(a)}\), uniformly on the retained source and target.

Apply the exact source identity from [growing angular source](growing-angular-source.md#complete-source-coordinate) using (6) and (13). Its leading term is bounded by (18). For the replacement of actual columns by interior functions, the full tail estimate remains

$$
|q_{j,J}-q_{\beta,J}\mathcal R_{j,J}|
\le\sqrt E\,e^{-4\pi B+o(a)}.
\tag{20}
$$

The complete source and target variation has upper rate \(4\pi\sqrt z\); (4) is smaller than this rate. Thus the normalized tail replacement in (20) has rate at most \(4\pi\sqrt z<6.65\). The unchanged low block has complete augmented rate below \(5\). These rates are strictly below \(R_{\rm Sz}\), so

$$
\sup_{1\le j\le L}
|\langle F_{B,j},\widetilde h\rangle|
\le\exp[(R_{\rm Sz}-4\pi\beta+o(1))a].
\tag{21}
$$

The actual Gram estimate is uniform in all coefficient vectors:

$$
e^{-8\pi B-o(a)}\|c\|_2^2
\le Q_B\left(\sum_jc_jF_{B,j}\right)
\le e^{-8\pi B+o(a)}\|c\|_2^2.
\tag{22}
$$

Cauchy–Schwarz in the coefficient index, with \(\sqrt L=e^{o(a)}\), therefore gives

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\substack{F\in\operatorname{span}\{F_{B,j}\}\\F\ne0}}
\frac{|\langle F,\widetilde h\rangle|}{\sqrt{Q_B(F)}}
\le R_{\rm Sz}<7.521824.
}
\tag{23}
$$

The same conclusion holds after projecting the span into
\(\Pi_a=\mathbf1_{(0,e^{-a}]}(P_B)\). Indeed, the source variation bound gives the unchanged complementary inverse rate

$$
4\pi\sqrt z+\frac12<7.15<R_{\rm Sz}.
\tag{24}
$$

The spectral projection argument in the Gram note then transfers (21)–(23), with no new conditioning assumption.

## Radial consequence and limitation

The first genuine radial derivative also obeys (13), with \(b_1=1\), and retains its matching actual energy rate. Its quotient for \(\widetilde h\) is therefore bounded by \(R_{\rm Sz}\). For a shrinking neighborhood \(\delta_a\to0\), the original Taylor sum has subexponential coefficient size and superexponential remainder. The fixed augmentation and (4) leave those conclusions unchanged. Consequently

$$
\limsup_{a\to\infty}\frac1a
\log\sup_{\beta-\delta_a\le\gamma\le\beta}
\frac{|\langle G_\gamma,\widetilde h\rangle|}
{\sqrt{Q_B(G_\gamma)}}
\le R_{\rm Sz}.
\tag{25}
$$

This is an individual-window estimate; it does not cover arbitrary combinations of coalescing radial parameters. No rate on a fixed radial interval is asserted here without retaining and re-estimating its Taylor remainder.

The modified source simultaneously retains its previously proved finite-coordinate reproduction, small scalar-cut rounding cost and actual-to-raw bound. Equations (23)–(25) now place its controlled angular and radial directions below the stronger cap margin. They do not estimate the full inverse norm. In particular, the actual small spectral block has additional radial and angular directions, and the screened outer collar in [interior source bound](interior-source-bound.md) still requires a complete source estimate.

## Coupled-potential improvement

The subsequent [actual coupled potential](pade-coupled-potential.md) identifies the endpoint error more precisely:

$$
\lim_{a\to\infty}a^{-1}\log\varepsilon_a
=-2(.227)g_{\rm act},
\qquad
R_{\rm act}
=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
-2(.227)g_{\rm act},
\qquad
7.51716<R_{\rm act}<7.519653.
\tag{26}
$$

This is the same \(Q_{m,a}\), error, and endpoint as in (15)–(16). Substitute (26) for (15). The positive endpoint comparison (16) is unchanged, and the full multiplicity bound (4) still gives (17) with \(R_{\rm act}\) replacing \(R_{\rm Sz}\). Therefore (18), (21), (23), and (25) all hold with that replacement. The column replacement, low block, and complementary spectral rates in (20) and (24) are strictly smaller than the lower bound \(7.51716\), so none becomes the leading bound.

In particular, the modified large-atom source has upper rate \(R_{\rm act}<7.519653\) on its growing angular span, its stated small-spectral projection and every shrinking radial neighborhood. This argument alone gives an upper estimate: its absolute multiplicity bound does not exclude cancellation in the signed derivative contribution. The subsequent comparison below settles that question.

The [actual collar theorem](collar-conditioning.md) at \(C=.28a\) also inherits this improvement. Its interior subtraction has rate at most \(7.513492655368<7.51716\), and its genuine angular collar Gram is unchanged. Thus the entire stated growing angular collar span has modified-source quotient rate at most \(R_{\rm act}\). The uncontrolled collar complement and fixed radial intervals remain outside this corollary.

The subsequent [full-spin multiplicity comparison](large-multiplicity-derivative.md) resolves the possible derivative cancellation left open by this corollary. It proves \(M\asymp a^{-1}e^{4\pi\sqrt\kappa a}\), while the full leading derivative source has order \(\sqrt a\) comparable spin rows. The scalar gap atom is only \(O(a^{-1/2})\) of that leading contribution. Hence the modified source's first derivative quotient has exact rate \(R_{\rm act}\), with the same eventual raw sign as the original source. The span and collar statements above remain upper bounds.
