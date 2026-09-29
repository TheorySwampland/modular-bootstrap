# Independent review

The pure thermal representation gives all exponential Maass coefficient bounds strictly below the critical exponent \(\pi\). Holomorphy on the open complex crown does not give the critical bound. The missing statement is a quantitative bound at the crown boundary, and it can be formulated exactly as a logarithmic orbital norm bound. A non-atomic cuspidal example below separates open-crown analyticity from critical summability; it does not settle the unrestricted atomic problem.

## Complexification

Use the hypotheses and norm one Maass basis of the [cuspidal discreteness review](../cuspidal-discreteness/review.md). Write

\[
p_\alpha=(E_\alpha+J_\alpha)/2,\qquad
q_\alpha=(E_\alpha-J_\alpha)/2.
\]

Purity gives \(p_\alpha,q_\alpha\ge0\), and \(p_\alpha+q_\alpha=E_\alpha\ge b>0\). The reduced homogeneous function extends holomorphically to

\[
\mathcal F(z,w)=
\sqrt{\frac{z+w}{2i}}\,
\sum_\alpha d_\alpha e^{2\pi i(p_\alpha z+q_\alpha w)},
\qquad z,w\in\mathbb H.
\]

The square root is its analytic branch on the right half-plane. Absolute thermal summability gives normal convergence on compact subsets. On \(w=-\bar z\), this equals the physical \(F(z)\).

For \(g=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\in G=\mathrm{PSL}_2(\mathbb R)\), put
\(g^\#=\left(\begin{smallmatrix}A&-B\\-C&D\end{smallmatrix}\right)\). The complexified real action is \((z,w)\mapsto(gz,g^\#w)\). For \(\gamma\in\Gamma=\mathrm{PSL}_2(\mathbb Z)\), modular invariance extends by holomorphic uniqueness to this action.

The crown is \(\mathbb H\times\mathbb H\) in these coordinates. Its real group orbits have representatives

\[
(\zeta_\phi,\zeta_\phi),\qquad
\zeta_\phi=ie^{i\phi},\qquad 0\le\phi<\pi/2.
\]

One way to see that all pairs occur is to consider the two upper half-plane points \(z\) and \(-\bar w\): simultaneous real Möbius transformations preserve their hyperbolic distance, and the displayed representative has distance \(2\operatorname{artanh}(\sin\phi)\), which covers all nonnegative distances. Compact subsets stay below some \(\phi_0<\pi/2\). This agrees with the standard crown geometry in [Krötz–Opdam, Section 2](https://archive.mpim-bonn.mpg.de/2434/1/preprint_2006_71.pdf).

## Orbital norm

Define

\[
F_\phi(g)=\mathcal F(g\zeta_\phi,g^\#\zeta_\phi),
\qquad
\mathcal N_F(\phi)=\int_{\Gamma\backslash G}|F_\phi(g)|^2\,dg,
\]

with Haar measure normalized so that the compact subgroup has volume one. The orbital norm is finite for every fixed \(|\phi|<\pi/2\); this requires a cusp estimate and does not follow just from pointwise holomorphy on a noncompact quotient.

Write \(g=n_xa_yk_\theta\), with

\[
k_\theta=
\begin{pmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{pmatrix},
\qquad
\delta=\cos\phi,\qquad
m=\frac{\delta}{1+|\sin\phi|}>0.
\]

Direct calculation gives

\[
\Im(k_\theta\zeta_\phi)=
\frac{\delta}{1+\sin(2\theta)\sin\phi},
\qquad
\Im(k_\theta^\#\zeta_\phi)=
\frac{\delta}{1-\sin(2\theta)\sin\phi}.
\]

Both imaginary parts are at least \(m\). Translations cancel in the sum of the two chiral coordinates, and

\[
\left|\frac{g\zeta_\phi+g^\#\zeta_\phi}{2i}\right|
\le \frac y\delta.
\]

Set \(P_{\mathrm{abs}}(s)=\sum_\alpha|d_\alpha|e^{-2\pi sE_\alpha}\). Therefore

\[
|F_\phi(n_xa_yk_\theta)|^2
\le \frac y\delta P_{\mathrm{abs}}(my)^2
\le \frac y\delta P_{\mathrm{abs}}(m/2)^2e^{-2\pi mby}
\qquad(y\ge1).
\]

The last expression is integrable against the Haar cusp measure \(dx\,dy\,d\theta/y^2\). The remaining part of the fundamental domain is compact, where the same thermal bounds apply. These estimates are locally uniform for \(\phi\) in the open interval, and apply also to small complex perturbations of the geodesic parameter. Thus the imaginary geodesic orbit is an \(L^2\)-valued holomorphic continuation of the real right geodesic orbit.

As \(\phi\uparrow\pi/2\), \(m\) tends to zero. The bound contains \(P_{\mathrm{abs}}(m/2)\), for which all-temperature summability supplies no uniform small-temperature estimate. It gives no logarithmic boundary norm cap.

## Spectral identity

Write \(F=\sum_j c_j u_j\) in the norm one spherical cuspidal basis, with Laplace eigenvalues \(1/4+r_j^2\). For real parameters \(r_j\ge0\), the orbital Parseval identity is

\[
\boxed{
\mathcal N_F(\phi)=\sum_j|c_j|^2W_{r_j}(\phi),
\qquad
W_r(\phi)=
\mathsf P_{-1/2+ir}(\cos2\phi)
={}_2F_1\!\left(\tfrac12-ir,\tfrac12+ir;1;\sin^2\phi\right).
}
\]

Finite exceptional parameters may be included by the same formula with \(r=i\sigma\), \(0<\sigma<1/2\). Here \(\mathsf P\) is the Ferrers function, equivalently the specified hypergeometric branch on \((-1,1)\).

For clarity, the representation argument behind this identity is as follows. The lift of a norm one Maass function is a norm one compact-subgroup-fixed vector in a spherical unitary representation. Its real geodesic matrix coefficient is \(\mathsf P_{-1/2+ir}(\cosh t)\). Continuing the two entries in its inner product to the imaginary geodesic point gives the squared norm \(\mathsf P_{-1/2+ir}(\cos2\phi)\). Distinct orthogonal spherical vectors generate orthogonal copies; this also holds at degenerate eigenvalues, so no simplicity assumption is needed. The identity follows for finite spectral sums. For the general \(F\) above, its \(L^2\)-valued holomorphic orbit agrees with the analytic continuation of the unitary right geodesic group: truncate the selfadjoint geodesic generator and use holomorphic uniqueness, then remove the truncation. Orthogonal projection onto the cuspidal summands and Hilbert space Parseval give the displayed formula.

The [Mehler–Dirichlet formula, DLMF 14.12.1](https://dlmf.nist.gov/14.12.E1), specializes to

\[
W_r(\phi)=\frac{\sqrt2}{\pi}
\int_0^{2\phi}
\frac{\cosh(rt)}{\sqrt{\cos t-\cos2\phi}}\,dt
\qquad(0<\phi<\pi/2).
\]

At a fixed positive \(\phi<\pi/2\), an endpoint Laplace estimate gives

\[
W_r(\phi)\sim
\frac{e^{2\phi r}}{\sqrt{2\pi r\sin2\phi}}
\qquad(r\to\infty).
\]

Since \(\mathcal N_F(\phi)<\infty\) for every such \(\phi\), choosing an angle with \(2\phi>\pi-\epsilon\) proves, for every \(\epsilon>0\) and every fixed polynomial power \(M\),

\[
\boxed{
\sum_{j:\,r_j\in\mathbb R}|c_j|^2
e^{(\pi-\epsilon)r_j}(1+r_j)^M<\infty.
}
\]

The positive exponential margin absorbs both the polynomial factor and the \(r^{-1/2}\) in the spherical asymptotic.

## Boundary characterization

For each fixed real \(r\), the zero-balanced hypergeometric limit, together with
\(\Gamma(\frac12+ir)\Gamma(\frac12-ir)=\pi/\cosh(\pi r)\), gives

\[
\frac{W_r(\phi)}{\log(1/\cos\phi)}
\longrightarrow\frac2\pi\cosh(\pi r)
\qquad(\phi\uparrow\pi/2).
\]

The logarithmic hypergeometric limit is recorded in [DLMF 15.4.21](https://dlmf.nist.gov/15.4.E21). The Mehler formula supplies the useful uniform majorant

\[
0<W_r(\phi)\le\cosh(\pi r)\,W_0(\phi).
\]

Consequently, with the value \(+\infty\) allowed,

\[
\boxed{
\lim_{\phi\uparrow\pi/2}
\frac{\mathcal N_F(\phi)}
{\log(1/\cos\phi)}
=\frac2\pi\sum_{j:\,r_j\in\mathbb R}|c_j|^2\cosh(\pi r_j)
+\frac2\pi\sum_{j:\,r_j=i\sigma_j}|c_j|^2\cos(\pi\sigma_j).
}
\]

For a finite right side, dominated convergence proves this using the majorant and \(W_0(\phi)/\log(1/\cos\phi)\to2/\pi\). For an infinite real-spectrum sum, Fatou's lemma, or simply each finite partial sum, forces the lower limit to be infinite. The exceptional sum is finite.

Thus the unweighted critical condition \(\sum|c_j|^2e^{\pi r_j}<\infty\) is equivalent to a logarithmic bound on the imaginary geodesic orbital norm. It is not equivalent to having finite orbital norm at every interior angle. The stronger condition with the factor \((1+r_j)^{3+\epsilon}\) in the atomic obstruction similarly requires a logarithmic boundary norm cap after applying the corresponding spectral power of \(1+\Delta\).

## Analytic counterexample

There are infinitely many real-parameter Maass cusp forms. On any complete norm one real-parameter cuspidal basis, take

\[
c_j=e^{-\pi r_j/2},
\qquad
F_*=\sum_jc_j u_j,
\]

and put the finitely many exceptional coefficients to zero. Weyl's law makes this an \(L^2\) function, indeed one with every polynomial spectral Sobolev norm finite. At every \(\phi<\pi/2\),

\[
\sum_j|c_j|^2W_{r_j}(\phi)<\infty,
\]

whereas

\[
\sum_j|c_j|^2e^{\pi r_j}=\sum_j1=\infty.
\]

This function has a holomorphic extension to the whole crown, not merely a collection of finite formal orbital norms. To verify this directly, each individual Maass form extends there, and the finite spectral sums obey the orbital identity. Given a compact subset of the crown, choose a relatively compact neighborhood whose orbit angles are bounded by \(\phi_0<\pi/2\). The local holomorphic mean value estimate bounds the squared supremum on the smaller compact set by the \(L^2\) norm on that neighborhood. Crown polar coordinates bound this neighborhood integral by a constant times the integral of the orbital norms for \(0\le\phi\le\phi_0\). The weights \(W_r(\phi)\) are increasing in \(\phi\), as is evident from their hypergeometric series with positive coefficients. Thus the squared supremum of any finite spectral tail is bounded by

\[
C\sum_{\text{tail}}e^{-\pi r_j}W_{r_j}(\phi_0),
\]

which tends to zero. The partial sums therefore converge normally on every compact crown subset and define the asserted holomorphic extension.

The individual Maass extension used here can also be seen from its Bessel Fourier expansion: the inverse \(K\) representation gives continuous densities supported on \(E\ge|J|\). For a fixed form, \(|\rho(n)|\le C\sqrt{|n|}\): bound its Fourier coefficient by its global supremum at height \(z_0/(2\pi|n|)\), choosing \(z_0>0\) where \(K_{ir}(z_0)\ne0\). These coefficient bounds make the continuous inverse representation normally convergent for both chiral imaginary parts positive. This supplies the needed individual holomorphic extension without a convergence assumption on the infinite spectral sum.

The example is scalar-free and cuspidal, but no atomic inverse spectrum or integer multiplicity is asserted. It disproves the inference from open-crown analyticity, even with all subcritical orbital bounds, to critical exponential summability. Whether the additional atomic hypotheses force a boundary estimate strong enough to finish the unrestricted cuspidal obstruction remains unresolved.

## Continuous pure counterexample

The [continuous cusp construction](counterexample.md) also passes independent review. It gives a nonzero signed, atomless homogeneous spectrum satisfying purity, a positive gap, integer spins, a zero scalar component, and absolute thermal summability at every positive temperature, while failing the sufficient weighted condition in the atomic obstruction. The following points check the essential convergence and normalization.

Choose norm one simultaneous Maass, Hecke, and parity eigenforms with \(r_j\ge2^j\) and \(r_{j+1}-r_j\ge1\), adjusting their phases so that \(\rho_j(1)>0\). Both parameter requirements matter: the first alone does not imply separation. The normalized Hecke operator and the bounded global supremum of a cusp form give, uniformly in the form,

\[
|\lambda_j(n)|\le H_{|n|}:=\sigma_1(|n|)/\sqrt{|n|}
\le d(|n|)\sqrt{|n|}.
\]

The Gaussian Gram matrix for the separated frequencies \(\{\pm r_j\}\) has uniformly bounded absolute row sums. Schur's test therefore proves that, for \(b_j=1/j\),

\[
A_n(u)=\sum_jb_j\lambda_j(n)\cos(r_ju)
\]

converges in \(L^2\) on every bounded interval, with
\(\sup_v\|A_n\|_{L^2([v,v+1])}\le C H_{|n|}\|b\|_{\ell^2}\).
The identical estimate for coefficient tails is the key point: no absolute sum over \(j\), pointwise convergence at every \(u\), or boundedness of \(A_n\) is needed.

Pushing \(A_n(u)\,du\) forward by \(E=|n|\cosh u\) gives the stated locally integrable energy density supported on \(E\ge|n|\ge1\). It has no threshold atom, since the preimage of the threshold is a Lebesgue null singleton. Cauchy–Schwarz on unit intervals gives

\[
\sum_{n\ne0}\int e^{-2\pi tE}\,d|\mu_n|(E)
\le C\|b\|_2\sum_{n\ne0}H_{|n|}
\sum_{m\ge0}e^{-2\pi t|n|\cosh m}<\infty.
\]

The same bound tends to zero for every tail. It proves convergence in every thermal total variation norm, hence normal convergence of the transform on compact subsets of the full chiral domain. The common exponentially decaying cusp bound also proves \(L^2\) convergence of the finite modular sums. Therefore modularity passes to the limit, and its actual norm one Maass coefficients are \(c_j=b_j/\rho_j(1)\). Their nonvanishing proves that the limit is nonzero; no uniqueness theorem for nonharmonic cosine series is required.

The auxiliary lower bound \(\rho_j(1)\ge C_\alpha e^{\alpha r_j}\), \(0<\alpha<\pi/2\), is correct. Shift the full-line Bessel integral by \(i\alpha\) to obtain
\(|K_{ir}(z)|\le e^{-\alpha r}K_0(z\cos\alpha)\). The vertical sides vanish by double exponential decay. Insert the uniform \(H_n\) estimate into the Fourier expansion and integrate its squared majorant over \(y\ge\sqrt3/2\). That majorant has finite norm independent of \(j\), and the unit normalization of \(u_j\) gives the bound. It is not needed to establish existence, because the thermal tail estimate already gives the \(L^2\) limit, but it verifies all subcritical exponential norms directly.

Finally, the independently established upper bound
\(|\rho_j(1)|^2\le C(1+r_j)e^{\pi r_j}\) implies, for every \(q>1\),

\[
|c_j|^2e^{\pi r_j}(1+r_j)^q
\ge C^{-1}j^{-2}(1+r_j)^{q-1}.
\]

These terms do not tend to zero on the selected subsequence. Also
\(\sum_j|c_j\rho_j(1)|=\sum_j1/j=\infty\).
Thus the sufficient critical weight \(q=3+\epsilon\) and the direct spin-one absolute summability both fail. This argument does not assert divergence of the unweighted critical sum \(\sum|c_j|^2e^{\pi r_j}\); that distinct conclusion belongs to the preceding general analytic example. The continuous example leaves atomicity and integer multiplicity as the missing target properties.

The later polynomial thermal strengthening in the counterexample and main report also passes review. Before introducing a temperature-dependent constant, the Gaussian estimate gives
\[
P_{\mathrm{abs}}(t)\le
4C\|b\|_2\sum_{k\ge0}\sum_{n\ge1}n\,e^{-2\pi tn\cosh k},
\]
because \(H_n\le d(n)\sqrt n\le2n\). Summing over \(n\) with
\(\sum_{n\ge1}ne^{-sn}=[4\sinh^2(s/2)]^{-1}\le s^{-2}\), then summing \(\operatorname{sech}^2k\), proves \(P_{\mathrm{abs}}(t)\le Dt^{-2}\) globally. For every fixed \(a>0\),
\[
t^{-2}\le(2\pi ae)^{-1}t^{-1}e^{2\pi a/t}.
\]
Thus even the thermal upper bound available for an actual positive pair does not force the missing regularity. A nonzero scalar rescaling can fit any prescribed positive prefactor at fixed \(a\), while retaining both failures. This does not realize the measure as a difference of positive target partitions and does not assert a uniform prefactor as \(a\downarrow0\).

## Difference of target spectra

There is a quantitative refinement when \(F\) is the difference of two actual target spectra with the same \(a>0\) and positive primary gaps. Their positive thermal traces obey \(P_i(t)\sim t^{-1}e^{2\pi a/t}\) at small \(t\), while the positive gaps give exponential decay at large \(t\). Consequently

\[
P_{\mathrm{abs}}(t)\le P_1(t)+P_2(t)
\le C_{\mathrm{pair}}t^{-1}e^{2\pi a/t}
\quad(t>0).
\]

The multiplicative constant may depend on the pair, or on a separately proved uniform bound at fixed \((a,b)\); it should not be labeled as depending only on \(a\) without such a bound. With \(y_0=\sqrt3/2\), the orbital estimate gives

\[
\mathcal N_F(\phi)
\le C_{\mathrm{pair}}\delta^{-1}m^{-2}
e^{4\pi a/(my_0)}
\le C'_{\mathrm{pair}}\delta^{-3}
e^{8\pi a/(y_0\delta)}.
\]

For a uniform spherical lower bound near the boundary, put
\(\phi=\pi/2-r^{-1/2}\), \(\theta=2\phi\), and \(\delta=\cos\phi\asymp r^{-1/2}\). Restrict the Mehler integral to
\(\theta-1/r\le t\le\theta-1/(2r)\). On this interval,
\(\cos t-\cos\theta\le C\delta/r\) and
\(\cosh(rt)\ge ce^{r\theta}\), so

\[
W_r(\phi)\ge c\,\frac{e^{2\phi r}}{\sqrt{r\delta}}.
\]

The orbital identity then bounds each real-parameter coefficient by

\[
|c_j|^2
\le C_{\mathrm{pair}}r_j^{7/4}
\exp\!\left[-\pi r_j+O_a(\sqrt{r_j})\right],
\]

and therefore

\[
\boxed{|c_j|\le
\exp\!\left[-\frac{\pi r_j}{2}+O_a(\sqrt{r_j})\right]}
\]

after a threshold that may depend on the pair. This improves the existence of every subcritical exponential bound. The remaining subexponential loss still prevents an inference of critical summability, even before the polynomial weight required by the conditional atomic obstruction.

## Main report audit

The [main report](REPORT.md) was read in full after its completion and passes review. In particular, its \(L^2\)-valued continuation uses the thermal cusp estimate before bounded representation projections, so it does not assume the infinite continued spectral expansion it needs to prove. The doubled angle, unit compact-subgroup Haar normalization, and exceptional terms agree with the independent derivation above.

For the derivative endpoint statement, the positive Laplacian is \(\Delta=-y^2(\partial_x^2+\partial_y^2)\). Direct differentiation gives the displayed factor
\(\frac14+2\pi yE-4\pi^2y^2(E^2-J^2)\). In the complex domain, powers of the complexified height are bounded on each fixed crown orbit by constants times powers of the original height; the remaining energy powers are absorbed at a lower positive temperature. Hence \((1+\Delta)F\) has the needed interior orbital norms. The boundary identity then inserts \((1+\lambda_j)^2\asymp(1+r_j)^4\), which is precisely sufficient for the previous obstruction with \(\epsilon=1\). Both the vanishing implication and its superlogarithmic-growth contrapositive are justified.

The asserted exponential summability abscissa \(\alpha_*=\pi\) for a hypothetical nonzero atomic direction is also correct: every smaller exponent is available, while any larger exponent would absorb the critical polynomial weight and force zero. This leaves the unweighted endpoint undecided, as the report explicitly says. The target-pair refinement retains its pair-dependent constant and subexponential loss. No universal atomic uniqueness or new \(\kappa_*\) claim is being made.
