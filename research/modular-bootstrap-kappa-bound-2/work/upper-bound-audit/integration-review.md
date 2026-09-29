# Independent integration review

## Scope and status

This review checks the logical passage from the separately certified inputs to the round-21 claim

\[
\exists C_*<\infty\ \forall c\in\mathbb R,\ c\ge C_*:
\qquad \Delta_1<\frac{116837}{10^6}c.
\tag{1}
\]

The class at issue is a positive, thermally convergent primary measure with nonnegative dimension, the unique complete Virasoro vacuum, and thermal \(S\) crossing. The target spectrum class is a subclass. The numerical covers alone do not prove (1): global saddle control, the real-piece bounds, uncertain endpoint layers, exact high-energy positivity, and fixed-charge interchange must also fit together.

The review read the full [target problem](../../input/problem.md), the pinned round 16–21 reports, [the Barnes proof](barnes/PROOF.md), [swapping and its review](swapping-review.md), [the real-piece certificate](real/README.md), [the primary proof](primary/PROOF.md), [the vacuum proof and replay](vacuum/README.md), their cover records, the round-21 scalar checker and its output, and the relevant exact formulas and positivity statements in the pinned HMR source. The checks below reconstruct the integration independently and were then matched against the complete [assembled proof](REPORT.md).

**Verdict: pass.** The assembled argument establishes (1), using the explicitly imported exact HMR positive-real-kernel result described below. No further unproved assertion from the inaccessible Pro attachments is needed. The proof has a common existential large-real-charge threshold, covers all real primary dimensions above the claimed threshold, and extends to the stated positive thermal measure class. The resulting target bound is \(\kappa_*\le0.402044\); no endpoint-attainment conclusion follows. A numerical sufficient \(C_*\) has not been evaluated.

## Exact high-energy sign

This is an essential imported HMR kernel fact, not a conclusion of compact-argument asymptotics. The paragraph after HMR (118) states \(Q_d^\beta(z)>0\) for every \(d>0\) and \(0<z<1\). The paragraph after (233) states

\[
Q_d^\beta(z)+8a_{\rm HMR}dQ_d^{\widetilde\alpha}(z)\ge0
\tag{2}
\]

at the optimized Virasoro parameter. The normalization follows from (225), with the auxiliary charge \(c_{\rm aux}=8d\). HMR's exact inequality is retained as an explicit external premise; this review does not claim a new derivation of (2) from its hypergeometric formulas.

The required comparison \(\gamma=113703/10^7<a_{\rm HMR}\) has a simple exact proof. The undeformed Virasoro vacuum saddle \(v>1/2\) satisfies

\[
(2v-1)K(v)^2=\frac{\pi^2}{2}.
\]

The left side strictly increases. Put

\[
S=\sum_{n=0}^{23}\frac{\binom{2n}{n}^2}{16^n}\left(\frac89\right)^n.
\]

Exact rational arithmetic gives \(S^2>18/7\). The positive power series for \(K\) then gives \(v<8/9\). Since \(G(x)=x(1-x)/[4(x(1-x)+2)]\) increases on \((0,1/2)\),

\[
a_{\rm HMR}=G(1-v)>G(1/9)=\frac1{85},
\qquad \frac1{85}-\gamma=\frac{67049}{170000000}>0.
\]

Both rational comparisons were independently replayed using Python `Fraction`. Thus, for \(\theta=\gamma/a_{\rm HMR}\in(0,1)\),

\[
Q_d^\beta+8\gamma dQ_d^{\widetilde\alpha}
=(1-\theta)Q_d^\beta+
\theta\left(Q_d^\beta+8a_{\rm HMR}dQ_d^{\widetilde\alpha}\right)>0.
\tag{3}
\]

The multiplier \(b_i(z)[256z(1-z)]^{-k}\) is positive on \((0,1)\), preserving this exact sign. No integer restriction on \(d\) enters the interpolation.

The endpoint powers of the exact kernels make the real integral \(I_{ik}(\Delta)\) converge for

\[
\Delta>\frac c8+3M_i+\frac{k+1}{2}.
\]

In particular, both channels converge above \(r_i c+1\), where \(r_i=1/8+3M_i/c\). For every real dimension there,

\[
\Omega_i=(1+\cos\phi)I_{i0}+(1-\cos\phi)I_{i1}
\ge2\min(I_{i0},I_{i1})>0,
\qquad \phi=2\pi(\Delta-c/8).
\tag{4}
\]

This supplies positivity on the unbounded dimension range. It does not require a positive lower bound uniform as \(\Delta\to\infty\), nor an integer dimension or spin. A separate subreview checked this normalization and complementary-channel argument.

## Strength and contour domain

At every real \(c\ge10^{24}\), rounding \(m_{i\ell}=\lceil cL_i n_\ell\rceil\) puts

\[
\nu_{i\ell}=m_{i\ell}/c\in[L_i n_\ell,L_i n_\ell+10^{-24}].
\]

Dividing by the fixed \(L_i\) places all six strengths inside the independently allowed base box. The top family \(L_3=1.07\) is not incorrectly required to have its rounded ratio \(\nu_{i\ell}/n_\ell\le1.07\). Scalar comparisons and cover inequalities use the full independent boxes.

The primary joint bound, scaled by \(L\), leaves the exact odd-theta margin

\[
2+48L\sum u_\ell-1.9L
\ge\frac{180810597}{156250000000}>\frac1{1000}.
\]

The full \(48\sum\nu_\ell\) contribution must be kept. On the vacuum band the corresponding estimate gives damping stronger than \(\exp[-c(1-\cos\theta)/12]\). The complete vacuum factor \((1-q)^2\) cancels two inverse even-product powers at the first factor; the remaining exponent \(48M_i\) is nonnegative, so it does not spoil damping. The channel factor \((256s)^{-k}\) adds \(24k\) favorable odd-theta powers and does not worsen the modulus estimate.

The common primary endpoint has nome below \(1/128\). The three vacuum saddles have nomes strictly between \(0.1355\) and \(0.137\). In all cases \(t>1/2\), so the horizontal segment \(\tau=x+it\), \(0\le x\le1\), stays on the physical upper-half-plane sheet required by the finite-contour formula.

## Saddle control over an interval

Write \(N=\sum\nu_\ell\), \(r=1/8+3N\), \(\alpha=1/4+6N=2r\), and let \(\Psi_{\mu,\nu}(z)\) be the reported leading phase. Its real stationary map is

\[
M_\nu(z)=\frac1{12}+\frac{K(z)^2}{6\pi^2}
\bigl[(1-2z)-12sF_\nu'(z)\bigr],
\qquad
\Psi'_{\mu,\nu}(z)=-2\pi t'(z)[\mu-M_\nu(z)].
\tag{5}
\]

The angular modulus inequality is stronger than a collection of saddle checks. Taking its second derivative at the horizontal origin, and using the Cauchy–Riemann equations, proves strict convexity of the leading phase as a function of thermal \(t\). Hence \(M_\nu\) increases in \(t\), or decreases in \(z\), throughout the primary nome region. Its limit as \(z\downarrow0\) is \(r\). Because the certified \(M_\nu(z_b)<0.116837\), every

\[
0.116837\le\mu<r
\]

has a unique relevant saddle in \((0,z_b)\). No global classification of unrelated real stationary branches is needed. For any fixed distance \(h>0\) from \(r\), these saddles lie in a compact interval bounded away from zero, uniformly over the small strength boxes.

The limiting signed profile is

\[
-\operatorname{Im}\mathscr R_\gamma(z+i0)
=\frac{(2z-1)[s-4\gamma(s+2)]}{s^{5/2}}.
\tag{6}
\]

For \(0<z\le z_b<1/2\), the certified inequality \(\gamma-G(z_b)>1/5000000\), together with increasing \(G\), makes (6) strictly positive. At each bracketed vacuum saddle \(z_v>1/2\), \(G(z_v)-\gamma>1/5000000\) gives the same sign. The global horizontal damping makes each chosen saddle the unique dominant point of that contour, with positive Gaussian curvature.

On a fixed compact family of those contours, the hypergeometric arguments are bounded and separated from their singular value one. Thus the proved Barnes lemma supplies uniform kernel errors. Its gamma normalizations have positive order \(\sqrt c\), and the two complementary channels differ only by fixed positive factors at the saddle. Standard local Gaussian expansion now has a strictly positive leading coefficient uniformly over each compact primary interval and each vacuum box. Near-contour zeros of a multiplier away from the saddle do not invalidate this argument: the exact modulus inequality controls that region, while all multipliers are nonzero at the real saddle.

## Real-piece suppression and the Barnes domain

The real kernel does not require an uncontrolled Barnes limit at physical \(z=1/2\). Covariance evaluates its undeformed \(R\) kernel at \(Tz=z/(z-1)<0\). For the first real interval \([z_0,1)\), its hypergeometric argument stays in a fixed negative compact interval ending at zero. For the second real interval \((0,z_0]\), use \(T(1-z)=-(1-z)/z\), with the same property. The apparently dangerous infinite argument at a real endpoint never occurs in these two retained intervals.

Explicit rational prefactors in the HMR kernels give uniform endpoint powers after applying the compact Barnes bound. The leading real phases are

\[
\Phi^+_{\mu,\nu}=\Psi_{\mu,\nu}+\alpha\log(1-z),
\qquad
\Phi^-_{\mu,\nu}=\Psi_{\mu,\nu}+\alpha\log z.
\tag{7}
\]

The independently proved \(P_\nu>1/4\) yields \(M^+_\nu\ge r+z/96\) and \(M^-_\nu<1/12\). For primary \(\mu\ge0.116837>1/12\), the second real phase increases up to \(z_0\); at the saddle its rate is smaller than the contour rate by \(-\alpha\log z_0>0\). This gap is uniform on every fixed compact primary interval. The first real contribution is nonnegative and may be discarded when proving positivity.

For the complete vacuum, its first real contribution is likewise nonnegative: the cosine coefficient is common to the integer shifts \(0,1,2\), and the combination is the positive factor \(f_0(1-q)^2\). The second real contribution is bounded by the \(f_0\) estimate. Its certified phase is below \(0.061\), whereas every vacuum saddle phase exceeds \(0.082\). Thus it is exponentially smaller with a fixed margin. This avoids applying the primary \(M^-\) inequality incorrectly at \(\mu=0\).

Endpoint prefactors left after extracting (7) are integrable uniformly for large \(c\). At the first real endpoint, the uncaptured eta factor grows at worst like a fixed \((1-z)^{-1/6}\) power times a bounded logarithmic factor; at the second endpoint the transformed rational kernel supplies nonnegative powers \(z^{2k}\). No large-\(c\) estimate is being inferred merely from fixed-\(c\) swapping.

The assembled proof also supplies a direct weighted check: \(\Phi^+=(1/6)\log(1-z)+O(1)\), so \(e^{2\Phi^+}h_0\) is uniformly integrable, where \(h_0=\prod(1-q^n)^{-2}\). Splitting \(e^{c\Phi^+}=e^{(c-2)\Phi^+}e^{2\Phi^+}\) and using monotonicity bounds the entire first real integral by its endpoint exponential rate with a fixed prefactor. This confirms that no unnoticed endpoint contribution changes the comparison exponent.

## Endpoint layer

The saddle approximation is not used as its saddle runs into zero. Choose a fixed small contour origin \(z_0=\delta>0\) first. The local phase expansion at \(\mu=r\) gives

\[
\Psi_{r,\nu}(\delta)\longrightarrow E(N)=-(1+8N)\log2
\quad(\delta\downarrow0),
\]

uniformly on the fixed compact strength boxes. For a prescribed small rate error, first choose \(\delta\), then choose a fixed layer width \(h>0\) so that \(|\mu-r|\le h\) preserves this bound and \(h<\delta/96\). The inequality for \(M^+\) makes \(\Phi^+\) decreasing on \([\delta,1)\); the \(M^-\) inequality makes \(\Phi^-\) increasing on \((0,\delta]\). Their maxima are therefore at the same fixed origin and are below its contour phase. The global angular estimate bounds the entire compact arc. The exact action in this layer consequently has absolute size at most a uniformly polynomial prefactor times

\[
\exp\{c[E(N)+\varepsilon]\}.
\tag{8}
\]

All contours and widths are fixed before \(c\to\infty\). The width can be arbitrarily small but positive; it is not set to \(1/c\), and the compact Barnes lemma is never used on a shrinking argument domain.

The slightly more conservative choices \(h<\delta/192\) and rate allowance \(3\varepsilon\) in the assembled proof preserve these implications. Its weaker absolute bound on the first real vacuum piece is also valid; direct positivity of that piece, used above, follows from the exact common cosine phase and does not require an extra assumption.

## Positive cycle and full coverage

The independent round-21 rate calculation gives every weighted donor margin above \(1.8\times10^{-7}\) for the cycle \(1\to2\to3\to1\). The arrow means that the destination supplies a positive action in the source family's uncertain layer. The first two donors use their controlled low-energy saddle. The third uses a fixed rational high-energy real probe; a neighborhood of that probe gives an exponential lower bound for each positive integral, hence for their complementary sum. It does not require the probe to be a global maximum.

Choose the errors in (8) and the donor lower estimates smaller than the cycle margins. Continuity then permits fixed pairwise disjoint endpoint layers preserving all strict rate comparisons. Outside its own layer, every family is positive: below it by the compact saddle argument, above it by (4) once \(hc>1\). In each layer, its designated donor dominates the absolute uncertainty of that one family exponentially; all other families are nonnegative. Above the last layer, all families use exact convergent real integrals, covering arbitrarily large \(\Delta\) without an asymptotic-uniformity assumption there.

Only finitely many compact estimates, rate margins, and endpoint widths are involved. Their charge thresholds can therefore be maximized into one finite \(C_*\), independent of \(\Delta\) and of the spectrum. Spectrum-dependent constants in fixed-charge swapping do not enter this sign threshold. The rounding bound \(10^{24}\) is only one lower requirement and is not asserted to equal a sufficient \(C_*\).

## Contradiction and target conversion

With positive weights \(e^{cw_i}\), the combined functional has positive complete-vacuum action and positive primary action for every real \(\Delta\ge0.116837c\). The separately proved absolute swapping gives

\[
0=\mathcal A_c(F_{\rm vac})+
\int\mathcal A_c(F_\Delta)\,d\rho(\Delta)>0
\]

under that gap assumption. The argument uses the actual complete vacuum. It does not need integer multiplicity, discreteness, parity, spin quantization, or angular crossing. Continuous positive measures are covered as long as thermal \(S\) crossing and thermal convergence are retained. Their gap need not be attained.

For the target problem, \(c=12a+1\) and \(\Delta_1=(1+\kappa)a\). Equation (1) excludes every fixed

\[
\kappa>12\cdot\frac{116837}{10^6}-1=0.402044
\]

at all sufficiently large real \(a\). Therefore it implies \(\kappa_*\le0.402044\). It does not exclude the exact endpoint: when \(\kappa=0.402044\), the requested dimension is \(0.116837(c-1)\), strictly below the excluded threshold \(0.116837c\). No endpoint nonattainment follows.
