# Background field and exact chiral row seeds

Date: 12 September 2026. This note extends the signed row construction in [infinite-cycle-route.md](infinite-cycle-route.md) to a fixed nonzero antisymmetric background. It gives a rank-two pair with identical empty charge spectra below a threshold strictly above \(1/2\), although one member has exactly one charged chiral line on each axis and the other has none. It also constructs uniformly bounded metrics with the exact \(\theta_M\) rows for every integer \(M\geq1\), and assembles their differences into a normally convergent signed modular completion with the isolated Virasoro rows.

No positive primary spectrum or growing gap is established. The rank-two gap statement must not be transferred to the construction after spectators are appended.

## Convention and companion energy

For a positive real symmetric \(K\times K\) metric \(G\), a real antisymmetric matrix \(B\), and \(p,n\in\mathbb Z^K\), put

\[
\begin{aligned}
\Delta_{G,B}(p,n)
&=\frac12\left[(p-Bn)^TG^{-1}(p-Bn)+n^TGn\right],\\
J(p,n)&=p^Tn,\qquad
h=\frac{\Delta+J}{2},\qquad
\bar h=\frac{\Delta-J}{2}.
\end{aligned}
\tag{1}
\]

Both chiral weights are nonnegative, since

\[
\bar h=\frac14(p-Bn-Gn)^TG^{-1}(p-Bn-Gn),
\quad
h=\frac14(p-Bn+Gn)^TG^{-1}(p-Bn+Gn).
\tag{2}
\]

Thus \(\bar h=0\) means \(p=(G+B)n\), while \(h=0\) means \(p=-(G-B)n\). The Narain partition function is

\[
Z_{G,B}(z,w)=
\frac{\sum_{p,n}e^{2\pi iz h(p,n)}e^{2\pi iw\bar h(p,n)}}
{\eta(z)^K\eta(w)^K},
\qquad \operatorname{Im}z,\operatorname{Im}w>0.
\tag{3}
\]

Its restriction \(w=-\bar z\) is the physical torus function with \(c_L=c_R=K\). The charge lattice is even and unimodular for its Lorentzian pairing; Poisson summation and the eta transformation give exact modular invariance. The general metric/background formula is the usual Narain expression, with the sign of \(B\) reversed relative to [Maloney–Witten, arXiv:2006.04855v2, (2.22), (A.5)–(A.7)](https://arxiv.org/html/2006.04855v2). Their revision is dated 16 July 2020; the formulas were checked on 12 September 2026.

At \(B=0\), a charged chiral pair \(Gn=p\), \(p^Tn=M\), has pure momentum and pure winding companions of dimension \(M/2\). At nonzero \(B\), the same conclusion need not hold. If \(p=(G+B)n\), antisymmetry gives \(n^TGn=M\), and direct expansion gives

\[
\Delta_{G,B}(p,0)=\Delta_{G,B}(0,n)
=\frac12\left[M+(Bn)^TG^{-1}(Bn)\right].
\tag{4}
\]

The cross term vanishes because \(n^TBn=0\). The additional positive term is the mechanism used below.

## Rank-two row pair above dimension one half

Let

\[
B_*=\frac12\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
G_\gamma=\begin{pmatrix}1&1/2\\1/2&\gamma\end{pmatrix},
\qquad \gamma>\frac14.
\tag{5}
\]

At \(\gamma=1\), write \(p=(a,b)\), \(n=(r,s)\). Then

\[
3\Delta_{G_1,B_*}(p,n)
=2(a^2-ab+b^2+r^2+rs+s^2)
-ar-2as+2br+bs\in\mathbb Z.
\tag{6}
\]

If \(n\ne0\), the winding term alone gives \(\Delta\geq(r^2+rs+s^2)/2\geq1/2\). Equation (6) upgrades this to \(\Delta\geq2/3\). If \(n=0\), then \(\Delta=(2/3)(a^2-ab+b^2)\geq2/3\) for \(p\ne0\). Equality occurs, so the nonzero charge gap is exactly \(2/3\). The pair \(n=e_1,p=e_1\) has \((h,\bar h)=(1,0)\), and its two pure companions have dimension \(2/3\), in agreement with (4).

Now choose \(\gamma\) irrational. The two triangular matrices

\[
G_\gamma+B_*=\begin{pmatrix}1&1\\0&\gamma\end{pmatrix},
\qquad
G_\gamma-B_*=\begin{pmatrix}1&0\\1&\gamma\end{pmatrix}
\tag{7}
\]

show that all charged chiral pairs are exactly

\[
\begin{array}{ll}
\bar h=0:& n=(s,0),\quad p=(s,0),\\
h=0:& n=(s,0),\quad p=(-s,-s),
\end{array}
\qquad s\in\mathbb Z.
\tag{8}
\]

Each nonzero chiral weight is \(s^2\). Both charge rows are therefore \(\theta_1(q)=\sum_{s\in\mathbb Z}q^{s^2}\).

There is a quantitative common low-energy band. Put \(\gamma=1+\delta\), \(\delta>0\), and \(R=1+4\delta/3\). Since \((G_1^{-1})_{22}=4/3\),

\[
G_1\preceq G_\gamma\preceq R G_1.
\]

For \(\sigma=1+t\geq1\), inverse-metric comparison in (1) gives

\[
\Delta_{\sigma G_\gamma,B_*}(p,n)
\geq\frac1{\sigma R}\Delta_{G_1,B_*}(p,n)
\geq\frac{2}{3\sigma R}
\quad ((p,n)\ne0).
\tag{9}
\]

Choose, for example,

\[
\gamma=1+\frac{\sqrt2}{100},
\qquad t=\pi2^{-N},\quad N\geq10.
\tag{10}
\]

Then \(\sigma R<4/3\), so both \(G_\gamma\) and \(\sigma G_\gamma\) have charge gap strictly above \(1/2\). The scaled metric has no nonzero charged chiral pair: if \(p-B_*n=\pm\sigma G_\gamma n\) with \(n\ne0\), a nonzero component expresses \(\sigma\) as an algebraic number, contradicting (10). If \(n=0\), (2) forces \(p=0\).

More generally, the component argument works whenever \(\sigma\notin\mathbb Q(\gamma)\). Transcendence over \(\mathbb Q(\gamma)\) is one sufficient choice; ordinary transcendence is sufficient when \(\gamma\) is algebraic. Merely taking \(\gamma\) irrational and \(t\) transcendental is insufficient. For example, if \(\sigma=1+t\) is transcendental and \(\gamma=1/4+3/(4\sigma)\), the scaled metric retains \(n=(-1,2),p=(1,2)\) as a chiral pair of spin three.

Consequently, for any \(L\) strictly between \(1/2\) and \(2/(3\sigma R)\), the two metrics in (10) have identical empty nonzero-charge spectra in \(0<\Delta<L\), while their charged chiral rows differ by \(\theta_1-1\) on both axes. Their oscillator sectors are identical and still contain chiral currents. The signed difference is an exact modular row seed, not an admissible spectrum.

## Uniform theta row at every index

For every integer \(M\geq1\), set

\[
k=\lfloor\sqrt M\rfloor,\quad
\ell=\lfloor M/k\rfloor,\quad r=M-k\ell,
\quad
n_M=(k,1),\quad p_M=(\ell,r),\quad
v_M=p_M-B_*n_M,
\]

and define

\[
G_M=\frac{v_Mv_M^T}{M}
+\sqrt2\left(I-\frac{n_Mn_M^T}{|n_M|^2}\right).
\tag{11}
\]

Because \(n_M^Tv_M=p_M^Tn_M=M\), this satisfies \(G_Mn_M=v_M\). Its determinant is

\[
\det G_M=\frac{\sqrt2\,M}{|n_M|^2}>0.
\tag{12}
\]

The positive transverse term in (11), together with \(n_M^Tv_M>0\), proves positive definiteness.

The elementary bounds \(|n_M|^2\leq2M\) and \(|p_M|^2\leq3M\) give uniform compactness. For the second bound, \(k=1\) is immediate. For \(k\geq2\), use \(\ell\leq k+2\leq2k\), \(r<k\), and \(M\geq k^2\):

\[
\ell^2+r^2\leq2k\ell+kr
=2M+(k-2)r\leq3M.
\]

Since \(|B_*n|=|n|/2\), one has \(|v_M|^2\leq7M\). Thus \(\operatorname{Tr}G_M\leq7+\sqrt2<9\), while (12) is at least \(\sqrt2/2\). In particular,

\[
\frac1{16}I\preceq G_M\preceq9I
\qquad(M\geq1).
\tag{13}
\]

All entries other than the transverse \(\sqrt2\) factor in (11) are rational. In either chiral equation (2), the irrational coefficient therefore forces \((I-n_Mn_M^T/|n_M|^2)n'=0\). As \(n_M=(k,1)\) is primitive, an integer vector \(n'\) must equal \(s n_M\) for an integer \(s\). The two exact charged chiral lattices are

\[
\begin{array}{ll}
\bar h=0:& (n',p')=(s n_M,s p_M),\\
h=0:& (n',p')=(s n_M,s(-p_M+2B_*n_M)).
\end{array}
\tag{14}
\]

Crucially \(2B_*n_M=(1,-k)\) is integral. Both chiral weights are \(Ms^2\), so both rows equal \(\theta_M\). In fact the integral involution \((p,n)\mapsto(-p+2B_*n,n)\) exchanges \(h\) and \(\bar h\) for every charge.

For rank \(K\geq2\), append \(\sqrt2 I_{K-2}\) to \(G_M\) and zeros to \(B_*\). The spectator block has no nonzero charged chiral vector, so (14) still gives the complete charged chiral rows. The bounds (13) remain valid. The \(M=1\) block may instead be replaced by the explicit algebraic metric (10), which has the same rows and satisfies the same coarse compactness bounds.

These spectators create pure momentum states at dimension \(1/(2\sqrt2)\). Therefore (9) remains a statement about the rank-two seed only; neither the rank-\(K\) family nor its final signed sum has a proved gap above \(1/2\).

For positive \(t_M\) transcendental over \(\mathbb Q(\sqrt2)\), replace the full metric by \(\widetilde G_M=(1+t_M)G_M\) and keep the background fixed. The same component argument as after (10) removes every nonzero charged chiral vector. The difference of the two rank-\(K\) partition functions has row

\[
\eta(z)^{-K}\bigl(\theta_M(z)-1\bigr)
\tag{15}
\]

in both vacuum projections.

## Normally convergent isolated-row completion

Fix \(K\geq2\) and write

\[
B_K(q)=(1-q)\prod_{n\geq1}(1-q^n)^{K-1}
=1+\sum_{N\geq1}b_Nq^N,
\quad
w_M=\frac12\sum_{d^2\mid M}\mu_{\rm Mob}(d)b_{M/d^2}.
\tag{16}
\]

The coefficients \(b_N\) are integers; \(2w_M\) are integers. Square-divisor inversion gives the absolutely convergent identity on \(|q|<1\),

\[
1+\sum_{M\geq1}w_M(\theta_M(q)-1)=B_K(q).
\tag{17}
\]

The analyticity of \(B_K\) in the unit disc gives subexponential growth of \(b_N\) and \(w_M\) at fixed \(K\).

Choose a base metric/background with no nonzero charged chiral vector, for example \(G_{\rm b}=\sqrt2 I_K\) with the same embedded \(B_*\). For suitable arbitrarily small \(t_M=\pi2^{-L_M}>0\), define

\[
Z_K^{(B)}=
Z_{G_{\rm b},B_*}
+\sum_{M\geq1}w_M
\left(Z_{G_M,B_*}-Z_{(1+t_M)G_M,B_*}\right).
\tag{18}
\]

The background in (18) is understood to be zero on the spectator directions. All metrics stay in one compact positive cone. On a compact subset \(Q\) of the two independent upper half-planes, differentiating the Gaussian charge sum along the scaling path gives

\[
\|Z_{G_M,B_*}-Z_{(1+t)G_M,B_*}\|_Q\leq C_Q t,
\tag{19}
\]

uniformly in \(M\) for sufficiently small \(t\). The energy derivative is bounded by a constant times \(|p|^2+|n|^2\), and the charge sum has a uniform Gaussian majorant. Therefore \(\sum_M|w_M|t_M<\infty\) proves local normal convergence and exact modular invariance of (18).

Explicitly, along \(0\leq t\leq1\), (13) gives

\[
\Delta_{(1+t)G_M,B_*}(p,n)
\geq\frac{|p|^2+|n|^2}{72},
\qquad
\left|\partial_t\Delta_{(1+t)G_M,B_*}(p,n)\right|
\leq16(|p|^2+|n|^2).
\]

For the first estimate use \(|B_*n|\leq|n|/2\) and \(|p|^2+|n|^2\leq2(|p-B_*n|^2+|n|^2)\). Differentiating (1) gives the second. Both estimates include the appended spectator directions.

The vacuum projections require a further choice, which can be made simultaneously. Here is an explicit compactness argument covering the nonzero background. Fix \(M\), a compact set of left variables with \(\operatorname{Im}z\geq x>0\), and right height \(Y\geq1\). Remove the common right oscillator vacuum factor. For the original \(\bar h=0\) charges, the scaling gives exactly \(\bar h_{\rm pert}=Ms^2t^2/[4(1+t)]\) and \(h_{\rm pert}=Ms^2+\bar h_{\rm pert}\). In particular \(h_{\rm pert}\geq J=Ms^2\); hence the absolute difference of their charge terms is bounded uniformly in \(Y\) by

\[
2\sum_{s\ne0}e^{-2\pi xMs^2}.
\tag{20}
\]

For the remaining original charges, the scaled difference tends uniformly to zero as \(t\downarrow0\) on this entire strip. To see this, first discard charges with \(|p|^2+|n|^2>R^2\). Their combined absolute tails are uniformly small by the compact metric bounds and \(x h+Y\bar h\geq\min(x,1)\Delta\). Among the finitely many retained charges, every original \(\bar h\) is strictly positive. A sufficiently small metric change preserves a positive lower bound for those values, and \(\sup_{Y\geq1}Y e^{-cY}<\infty\) gives uniform convergence of each difference. The common oscillator factor is bounded on the strip.

Thus, for every prescribed strip and every \(\epsilon>0\), choosing \(t_M\) small enough bounds its projected difference by a constant times (20) plus \(\epsilon\). The mirror argument uses the other chiral lattice in (14). For an exhaustion of left compact sets, impose both strip conditions for the first \(M\) sets with error at most \(2^{-M}/(1+|w_M|)\), together with \(|w_M|t_M\leq2^{-M}\). All are finitely many smallness requirements for each \(M\), and dyadic choices \(t_M=\pi2^{-L_M}\) meet them.

Subexponential \(w_M\), (20), and the summable errors now justify both termwise vacuum projections. Equation (17) gives

\[
\lim_{Y\to\infty}e^{-\pi K Y/12}Z_K^{(B)}(z,iY)
=\eta(z)^{-K}B_K(e^{2\pi iz})
=\chi_{\rm vac}^{(K)}(z),
\tag{21}
\]

and the corresponding left projection. This establishes an actual analytic signed modular function with both exact Virasoro vacuum rows.

Every finite grouped partial sum has signed integer state coefficients and unit vacuum coefficient. The zero-charge oscillator sector cancels in each difference, while each nonzero charge and its negative have the same \((h,\bar h)\); their factor of two cancels the possible half in \(w_M\). The uniformly bounded metrics and \(\sum|w_M|t_M<\infty\) also give a locally convergent spectral distribution of order at most one: pair equal-spin energies before summing, and bound their difference on a test function by its first derivative times the energy displacement.

The [integer-flux argument](integer-flux-route.md) extends to this class with the same proof. At each spin the paired cumulative functions have integer weights, bounded-energy charges are uniformly finite, and every exponentially weighted energy displacement is summable by the Gaussian bound underlying (19). Inverse oscillator convolution has integer coefficients. Thus ambient positivity of the resulting primary distribution, including its boundary, would force local finiteness and positive integer masses; weighted transport supplies all-temperature convergence, and (21) removes the forbidden chiral axes. Positivity would therefore give an admissible spectrum. It is not proved here, and no gap proportional to \(K\) is obtained.

## Consequence and verification

The background field avoids the half-dimension companion mechanism for the \(M=1\) row seed and permits an exact empty low-energy band while charged chirality is removed. The all-index family preserves the analytic row-completion mechanism. This does not prove that the resulting signed completion is positive, cancel the spectator states, or supply an asymptotic counterexample. A successful construction still needs a positive primary distribution and a gap with fixed excess over \(K/12\).

The subsequent [background positivity analysis](background-positivity-route.md) excludes the optional first block (10) in the stated exponentially bounded dyadic scalar completion: its primary shrinking-test limit at \(\gamma/[2(\gamma-1/4)]\) is \(-4K\). The unreplaced all-index formula (11) at \(M=1\) is excluded separately by the [uniform background analysis](uniform-background-route.md), which proves the same negative primary limit at \(1/2+\sqrt2/8\). This does not affect the analytic completion or exact-row conclusions above.

Independent checks accepted the rank-two arithmetic, exact two-axis chiral lines, the uniform gap comparison and the sufficient field condition for removing charged chirals. Review identified the explicit counterexample to using ordinary transcendence with arbitrary irrational \(\gamma\), and retained the spectator limitation. Two complete independent reviews accepted the all-index construction, normal and strip convergence, compatible dyadic choices, finite grouped integrality, and the fixed-background extension of integer flux. An additional review checked the primary convolution and boundary hypotheses. The final wording distinguishes sufficient transcendence from necessity and requires ambient primary positivity, including the boundary.
