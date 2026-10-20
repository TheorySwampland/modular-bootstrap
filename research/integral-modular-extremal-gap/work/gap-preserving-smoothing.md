# Exact edge completion and gap-preserving smoothing

The high-spin edge redistribution can be completed exactly, without an all-order Newton step. Its zero mass and zero first energy moment make the infinite induced canonical density converge to a polynomially bounded function. The new positive edge density absorbs this induced function at sufficiently high energy. A subsequent fixed-band modular repair clears the desired gap, with a complete response controlled by the variance of the compact boost and by an arbitrarily small edge-tail error.

The result can retain the actual positive boosted input on any prescribed finite band, preserve the original canonical vacuum, and have an eventually positive density on every spin row. The input cancels exactly from the finite initialization source, leaving only a canonical $O(m_2(w_T))$ term and the small edge response. Any remaining negative density lies in a finite band above that initialized prefix. Positivity in this intermediate band is not proved. Thus this construction does not yet give a positive admissible spectrum or a new bound on $\gamma_{\mathbb Z}$.

The [entry](../ENTRY.md) was reread in full. The exact same-charge background is supplied by [Gevrey boost](gevrey-boost.md) and [cusp localization, equation (31)](cusp-localization.md). The edge replacement and its moment estimates are from [canonical background](canonical-background.md), with the $N=1$ specialization in [canonical initialization](canonical-initialization.md). The complete bounded-band repair, including the direct threshold anchor, is the accepted [local repair theorem](../input/paper/sections/03-local-repair.tex). The `physical_cell` helper derived the local boost generator and the strict sign of the leading same-charge restoration. The infinite completion and its combination with gap repair are new deductions here, not independently reviewed.

## An infinite completion with two vanishing moments

Write $Q_{J,J'}(E,E')$ for the accepted canonical induced kernel, with output variables first. For every fixed integer $k\ge1$,

$$
\boxed{
\left|\partial_{E'}^kQ_{J,J'}(E,E')\right|
\le C_k E^k
}
\tag{1}
$$

uniformly in both integer spins and in $E\ge|J|$, $E'\ge|J'|$. No input-energy cutoff occurs in this bound.

To verify (1), use

$$
\frac{d^k}{dx^k}\cos(A\sqrt x)
=\frac{(-1)^k k! A^{2k}}{(2k)!}
\int_0^1\cos(tA\sqrt x)\,d\lambda_k(t),
\qquad x\ge0,
\tag{2}
$$

where $\lambda_k$ is the probability measure proportional to $(1-t^2)^{k-1}dt$. This identity follows from the even power series, or by differentiating and comparing its value at zero. Each derivative of the two cosine factors therefore costs at most a constant times $E/m^2$. The continued arithmetic constant disappears after differentiation. Since $|S(J,J';m)|/m\le1$ and $\sum_m m^{-2k}<\infty$, the differentiated kernel series converges absolutely and proves (1).

Let $\delta_{J'}$ be finite signed measures in nonzero input rows, supported in

$$
[j,j+h_{J'}]\times\{J'\},
\qquad j=|J'|,\quad 0<h_{J'}\le1.
\tag{3}
$$

Assume

$$
\int d\delta_{J'}=0,\qquad
\int E'\,d\delta_{J'}(E')=0,
\tag{4}
$$

and define

$$
\varepsilon=
\sum_{J'\ne0}\int(E'-|J'|)^2\,d|\delta_{J'}|(E')
<\infty.
\tag{5}
$$

Assume also that $\delta=\sum_{J'\ne0}\delta_{J'}$ has finite thermal variation at every positive temperature.

Taylor expansion in $E'$ at $j=|J'|$, using (4), gives

$$
\begin{aligned}
q_J(E)
&:=\sum_{J'\ne0}\int Q_{J,J'}(E,E')\,d\delta_{J'}(E'),\\
|q_J(E)|
&\le \frac{C_2}{2}\,\varepsilon E^2.
\end{aligned}
\tag{6}
$$

The series for $q_J$ converges absolutely and locally uniformly in the output energy. In particular, at scalar output,

$$
q_0(E)=O(\varepsilon E^2)
\qquad(E\downarrow0).
\tag{7}
$$

Thus $q_0(E)dE/E$ is integrable at the origin. On nonzero rows, the ordinary density $q_J(E)/\sqrt{E^2-J^2}$ has the usual integrable edge singularity.

The signed spectrum

$$
\boxed{
\mathscr C_\infty[\delta]
=\delta+q\,d\omega
}
\tag{8}
$$

is exactly modular and has no vacuum or scalar threshold atom.

Indeed, each finite partial sum is the canonical completion of its finite signed seed. Its threshold coefficient is

$$
\sum_{J'}c_{J'}\int d\delta_{J'}=0
\tag{9}
$$

row by row. There is no scalar input, so no scalar rank correction is needed. The direct parts converge in every thermal norm by hypothesis. The induced parts converge in those norms by (6), because

$$
\sum_J\int_{|J|}^{\infty}
e^{-\lambda E}E^2\,d\omega_J(E)<\infty
\qquad(\lambda>0).
\tag{10}
$$

For $J=0$, this is $\int_0^\infty Ee^{-\lambda E}\,dE$. For $j\ge1$, writing $E=j+t$ bounds the integral by a polynomial in $j$ times $e^{-\lambda j}$, with an integrable $t^{-1/2}$ endpoint. The remaining spin sum is geometric. Consequently the modular functions converge locally uniformly on the upper half-plane, and their modular identity passes to the limit.

This is an extension by moment convergence of the finite canonical completion. It does not apply the finite-total-variation completion formula directly to an infinite seed of divergent total variation.

## Exact completion of the thin edge replacement

Fix an admissible positive real input $\nu$ at $a\ge100$, with shifted gap $g>0$, and an even compact smoothing kernel $w_T$ supported on $[-T,T]$. Let

$$
\zeta_T=R_a+\mathcal L_{w_T}(\nu-R_a)
\tag{11}
$$

be the exactly modular signed primary background with canonical vacuum $v_a$. Here $R_a$ denotes the canonical MWK primary measure.

The actual inverse-measure theorem in [cusp localization](cusp-localization.md) gives the original-charge MWK density plus a polynomial residual, uniformly in spin. Set

$$
\gamma=2\pi\sqrt a,\qquad
\frac{\gamma}{\sqrt2}<\beta<\frac{5\gamma}{7},
\qquad
\Delta=\gamma-\beta,
\qquad
\kappa_1=\frac{5\gamma-7\beta}{2}>0.
\tag{12}
$$

For all sufficiently large $j=|J|$, the $N=1$ edge construction replaces $\zeta_{T,J}$ on

$$
I_J=[j,j+h_j],\qquad
h_j=H e^{-\Delta\sqrt{2j}},
\tag{13}
$$

by a positive ordinary measure, with the same mass and first energy moment. Denote the discrepancy by $\delta_J$. The earlier edge estimates give

$$
\|\delta_J\|_{\mathrm{TV}}
\le C j^{-1/2}
\exp\!\left[
\left(\beta-\frac{\Delta}{2}\right)\sqrt{2j}
\right].
\tag{14}
$$

Constants here depend on the fixed input, $a,T,\beta$, and the chosen edge construction. Combining (13) and (14),

$$
\int(E-j)^2\,d|\delta_J|(E)
\le C j^{-1/2}e^{-\kappa_1\sqrt{2j}}.
\tag{15}
$$

Thus, starting the replacement at $|J|\ge J_0$,

$$
\varepsilon(J_0)
\le C\sum_{j\ge J_0}j^{-1/2}e^{-\kappa_1\sqrt{2j}}
\longrightarrow0.
\tag{16}
$$

Its direct thermal variation is finite, as already proved for the edge replacement. Equations (3)–(5) therefore hold. Define the **exactly completed** edge background

$$
\widehat\zeta_T
=\zeta_T+\mathscr C_\infty[\delta]
=\zeta_T+\delta+q\,d\omega.
\tag{17}
$$

It remains exactly modular with the same canonical vacuum. Unlike the earlier approximate replacement, it has no residual crossing defect from the infinitely many edge bands.

The induced term is absorbed by the positive tail. To make this point precise, let $\rho_J^{\mathrm{rep}}$ be the density of $\zeta_T+\delta$ relative to $d\omega_J$. On a replaced edge band, the earlier lower bound in $\xi=\sqrt{E-j}$ gives

$$
\rho_J^{\mathrm{rep}}(E)
\ge c h_j e^{\gamma\sqrt{2j}}
=cH e^{\beta\sqrt{2j}}.
\tag{18}
$$

For $h_j\le E-j\le1$, the retained leading density gives the same lower exponent. For $E-j\ge1$, the canonical leading term dominates the canonical remainder and the polynomial residual. Hence, for every fixed $0<\sigma<\sqrt2\,\beta$, there is a finite onset beyond which

$$
\rho_J^{\mathrm{rep}}(E)\ge c_\sigma e^{\sigma\sqrt E}
\tag{19}
$$

uniformly in integer $J$ and $E\ge|J|$. Finitely many unreplaced edge rows are absorbed into the onset. The scalar row is covered by its ordinary canonical large-energy estimate.

The bound $|q_J(E)|\le C\varepsilon E^2$ is negligible compared with (19). Therefore $\widehat\zeta_T$ is positive on every row at all sufficiently high energies. It has the same exponential ordinary-density reserve there, after reducing its constant.

The two vanishing moments are essential to this estimate. Mass cancellation alone would give a bound proportional to $E\sum_Jh_j\|\delta_J\|_{\mathrm{TV}}$, whose sum need not converge for the available edge exponents. The first energy moment supplies the additional factor $h_j$ that makes (15) summable.

## The gap leakage depends on the boost variance

Let

$$
m_2(w_T)=\int t^2w_T(t)\,dt,
\qquad
m_4(w_T)=\int t^4w_T(t)\,dt.
\tag{20}
$$

For a nonzero row, write $E=j\cosh u$ and extend the reference density $r_{a,J}(u)$ evenly to all real $u$. The Lorentz operation is ordinary even translation averaging:

$$
(\mathcal L_{w_T}r)(u)
=\int\frac{r(u+2t)+r(u-2t)}2\,w_T(t)\,dt.
\tag{21}
$$

For the scalar row use $u=\log E$, again with $d\omega_0=du$. Taylor's formula gives

$$
\begin{aligned}
r-\mathcal L_{w_T}r
&=-2m_2(w_T)\,\partial_u^2r+\mathcal R_T,\\
|\mathcal R_T(u)|
&\le\frac23m_4(w_T)
\sup_{|v-u|\le2T}|r^{(4)}(v)|.
\end{aligned}
\tag{22}
$$

The energy-coordinate generator is

$$
\partial_u^2
=(E^2-j^2)\partial_E^2+E\partial_E.
\tag{23}
$$

For ordinary energy density it becomes
$(E^2-j^2)\partial_E^2+3E\partial_E+1$. The expansion is local in energy; its constants are not uniform over the entire physical cone.

Choose

$$
0<b<e^{-2T}g.
\tag{24}
$$

The positive boosted input has no mass below $b$. Therefore the low spectrum of (11) is exactly

$$
[\zeta_T]_{\le b}
=[R_a-\mathcal L_{w_T}R_a]_{\le b}.
\tag{25}
$$

The scalar threshold atom of $R_a$ is fixed by the boost and cancels in (25). For any fixed $T_0$ with $b<e^{-2T_0}g$,

$$
\boxed{
\|[\zeta_T]_{\le b}\|_{\mathrm{TV}}
\le C_{a,b,T_0}m_2(w_T),
\qquad 0<T\le T_0.
}
\tag{26}
$$

For nonzero rows there are only finitely many $j\le b$, their rapidity intervals have finite length, and the canonical density is even analytic at $u=0$. The second-order translation remainder is therefore integrable uniformly on the enlarged compact intervals. In the scalar row, after removing its threshold atom, the canonical numerator and its first finitely many logarithmic derivatives are $O_a(E)$ near zero. Their absolute integrals against $dE/E$ are finite. These facts prove (26), including every physical edge and the scalar origin.

The bound uses the actual variance $m_2$, rather than the larger support bound $T^2$. For the charge-adapted compact convolution kernel in [onset comparison, equations (13)–(14)](onset-comparison.md), its widths give $m_2=O(T^3/a)$; whenever that kernel is used, (26) has that improved factor. The coefficient $C_{a,b,T_0}$ is still present.

## Exact clearance of the gap

Start the edge modification above $b$. Its direct part then has no support in the gap, and (6) gives

$$
\|[q\,d\omega]_{\le b}\|_{\mathrm{TV}}
\le C_b'\varepsilon.
\tag{27}
$$

Set

$$
\lambda_b=-[\widehat\zeta_T]_{\le b},
\qquad
\Xi_{T,b}
=\widehat\zeta_T+\operatorname{Repair}_b[\lambda_b].
\tag{28}
$$

The complete local repair has zero scalar threshold and exactly the prescribed positive-energy band change. Consequently:

* $v_a+\Xi_{T,b}$ is exactly modular.
* $\Xi_{T,b}$ has no mass on $0\le E\le b$.
* It is supported in the physical cone and has absolute thermal convergence at every positive temperature.
* Above $b$ it has ordinary densities on the open spin rows.

The full repair includes its direct scalar anchor. Its exterior reference numerator satisfies

$$
|r_{b,J}[\lambda_b](E)|
\le C_b
\left(C_{a,b,T_0}m_2(w_T)+C_b'\varepsilon\right)\sqrt E,
\qquad E>b.
\tag{29}
$$

Combining this with (6), the total extra exterior numerator beyond the directly replaced positive tail is bounded by

$$
\boxed{
C\varepsilon E^2
+C_b\left(C_{a,b,T_0}m_2(w_T)+C_b'\varepsilon\right)\sqrt E.
}
\tag{30}
$$

This polynomial is eventually smaller than the exponential reserve in (19). Thus $\Xi_{T,b}$ has a positive all-row tail, and every possible remaining negative part is contained in a finite band

$$
b<E<E_*(a,\nu,T,b,J_0).
\tag{31}
$$

The original charge is unchanged. For every desired strict loss $0<b<g$, choose $T$ sufficiently small to satisfy (24), and then choose $J_0$ to make $\varepsilon$ as small as desired. This gives an exact signed smoothing with that gap and an eventually positive tail. It does not prove positivity throughout (31).

For proportional cutoffs $b=\kappa a\ge2$, the accepted complete local-repair constant obeys $C_b\le e^{Cb}$. Canonical derivatives on $E\le e^{2T_0}b$ have bounds of the form $\operatorname{poly}(a)e^{C_{\kappa,T_0}a}$, by their convergent cosine or hyperbolic-cosine expansions. Hence (29) costs at most a polynomial times an exponential linear in $a$, multiplied by $m_2+\varepsilon$. The companion [onset comparison, equations (27)–(39)](onset-comparison.md) combines these complete-response estimates with its charge-adapted residual bound. For actual gap $g\ge\kappa_0a$ and $\kappa<\kappa_0e^{-2T_0}$, it confines the remaining negative part uniformly to $b<E<O_{\kappa,\kappa_0,T_0}(a/T^2)$. That uniform onset theorem still does not supply positivity in the intermediate band.

## Exact initialization by the actual positive boost

The same argument can initialize an arbitrary fixed finite band containing the original gap positively, rather than merely clear its gap. Fix $B\ge g$ and start every direct edge replacement above $B$. Prescribe the low-band target to be the actual positive measure

$$
\nu_T=\mathcal L_{w_T}\nu.
\tag{31a}
$$

The required band change has the exact cancellation

$$
\begin{aligned}
\Lambda_B
&=[\nu_T-\widehat\zeta_T]_{\le B}\\
&=[\mathcal L_{w_T}R_a-R_a-q\,d\omega]_{\le B}.
\end{aligned}
\tag{31b}
$$

In particular, it does not contain the total variation of the difference between the atomic input and its smoothing. The complete spectrum

$$
\boxed{
\Xi_{T,B}^{\mathrm{init}}
=\widehat\zeta_T+\operatorname{Repair}_B[\Lambda_B]
}
\tag{31c}
$$

is exactly modular with vacuum $v_a$ and satisfies

$$
[\Xi_{T,B}^{\mathrm{init}}]_{\le B}
=[\nu_T]_{\le B}\ge0.
\tag{31d}
$$

It therefore has no mass below $e^{-2T}g$, up to any harmless choice of whether the gap endpoint is included. It preserves the actual input's positive finite-band moment reserve wherever that reserve is available for the boost.

The canonical bound proving (26) applies on every fixed band, without requiring that the band lie below the input gap. Thus

$$
\|\Lambda_B\|_{\mathrm{TV}}
\le C_{a,B,T_0}m_2(w_T)+C_B'\varepsilon,
\tag{31e}
$$

and the **complete** added exterior numerator is bounded by

$$
C\varepsilon E^2
+C_B\left(C_{a,B,T_0}m_2(w_T)+C_B'\varepsilon\right)\sqrt E.
\tag{31f}
$$

The input dependence has canceled from (31e), except through the already isolated edge correction. Consequently the finite-prefix repair is small at fixed $a,B$ even if the actual prefix has very large atomic masses. This is a complete-response cancellation, not a moment-truncation estimate.

By (19), the final tail is again positive at sufficiently high energy. Every possible negative part is now confined to a finite band $B<E<E_*$. The missing uniform comparison remains: taking $B$ beyond the uncorrected positivity onset also increases the inverse and the canonical compact-band constants in (31f). The present proof does not show that the repaired tail is already positive immediately above that same $B$.

There is a definite obstruction to keeping this prefix unchanged. The [boosted-prefix ceiling](boost-prefix.md) proves that, for actual input gap $g\ge\kappa_0a$, $T(a)\to0$, and $m_2(w_T)=e^{-o(a)}$, no positive canonical completion can agree with the actual boost throughout $E\le\lambda a$ for any fixed $\lambda>1$ at all sufficiently large $a$. Its proof uses the exact first physical derivative and the actual input's thermal cap. Thus extending the unchanged prefix to the $O(a/T^2)$ positivity onset cannot close the construction in this regime; a successful positive initialization must alter the earlier boosted prefix.

## Why the finite positivity problem remains

There is no positive leading reserve in the raw same-charge restoration. Let

$$
W_a(z)=\cosh(2\pi\sqrt a\,z)
-\cosh(2\pi\sqrt{a-2}\,z),
\tag{32}
$$

and write the leading canonical reference density as

$$
r_a^{(1)}(E,J)=2W_a(p)W_a(q),
\qquad p=\sqrt{E+j},\quad q=\sqrt{E-j}.
\tag{33}
$$

For $j>0$,

$$
\begin{aligned}
\partial_u^2r_a^{(1)}
=\frac12\bigl[
&q^2W_a''(p)W_a(q)+pW_a'(p)W_a(q)
+2pqW_a'(p)W_a'(q)\\
&+p^2W_a(p)W_a''(q)+qW_a(p)W_a'(q)
\bigr]>0.
\end{aligned}
\tag{34}
$$

Every term is nonnegative because $W_a$ has positive even-power coefficients, and the expression is strictly positive, including at the edge. In particular,

$$
\partial_u^2r_a^{(1)}(0)
=8\pi^2jW_a(\sqrt{2j}).
\tag{35}
$$

For $J=0$, the same strict convexity follows by expanding $r_a^{(1)}(e^u)$ as a positive sum of exponentials. Jensen's inequality therefore gives

$$
\boxed{
r_a^{(1)}-\mathcal L_{w_T}r_a^{(1)}<0
}
\tag{36}
$$

for every nontrivial positive compact boost, throughout the physical cone at positive energy.

The full restoration is also negative at sufficiently high energy before the actual boosted input is added. If $T_*>0$ is the essential support radius of the boost, choose

$$
\max(0,T_*-\tfrac12\log2)<t_0<T_*.
\tag{37}
$$

Positive boost mass above $t_0$ gives a leading contribution with exponent
$2\pi\sqrt a\,e^{t_0}(p+q)$. The canonical remainder and its boost have at most a polynomial times exponent $2\pi\sqrt a\,e^{T_*}\sqrt E$. Since $p+q\ge\sqrt{2E}$ and $\sqrt2e^{t_0}>e^{T_*}$, the latter is strictly smaller. The unboosted leading term is likewise smaller. Thus, uniformly in spin, there are fixed constants $c,\lambda,E_0>0$ such that

$$
r_{a,J}(E)-(\mathcal L_{w_T}r_a)_J(E)
\le-c e^{\lambda\sqrt E}
\qquad(E\ge\max(E_0,|J|)).
\tag{38}
$$

If one ignored actual modular input and allowed unbounded holes in the positive boosted measure, no finite collection of compact repairs could cure (38), because their exterior numerators have polynomial growth. For the actual input considered here, the same-charge residual theorem supplies the required cancellation at sufficiently high energy, so this hypothetical unbounded-hole configuration does not occur. The remaining question is quantitative control before that onset.

Equations (26) and (30) make the true low-gap defect small without a divergent positivity cutoff. Equations (8) and (17) remove the infinite edge defect exactly, and (31b)–(31f) positively initialize any fixed finite band while retaining the actual input and its complete-source cancellation. They do not make the remaining middle-band signed density positive. A further argument must use the actual input's reserve, or another positive construction, to bridge the initialized band and the eventual positive tail while preserving the gap and the canonical vacuum.
