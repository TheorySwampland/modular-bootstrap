# Atomic cusp boundary growth

Date: 2026-09-29. This note uses the [full target](../../input/problem.md) and the normalization of the [crown analysis](../cuspidal-analyticity/REPORT.md). The energy below is the shifted primary energy \(E=\widehat E\).

## Result

Atomicity forces critical spectral mass at every sufficiently large multiplicative scale. Let a nonzero scalar-free homogeneous modular direction have a locally finite signed pure-point spectrum, integer spins, \(E\ge |J|\), a positive gap, and absolute thermal convergence at every positive temperature. Write its norm-one Maass coefficients as \(c_j\), with real parameters \(r_j\ge0\), and set

\[
S(R)=\sum_{r_j\le R}|c_j|^2e^{\pi r_j}.
\tag{1}
\]

There are constants \(c>0\) and \(R_0\), depending on the direction, such that

\[
\boxed{\ \sum_{R\le r_j<2R}|c_j|^2e^{\pi r_j}\ge c
\qquad(R\ge R_0).\ }
\tag{2}
\]

In particular,

\[
\boxed{\ S(R)\ge c_1\log R,\qquad
\mathcal N_F(\phi)\ge c_2
\left[\log\frac1{\cos\phi}\right]^2\ }
\tag{3}
\]

for sufficiently large \(R\) and \(\phi\) sufficiently close to \(\pi/2\). Here \(\mathcal N_F\) is the squared imaginary-geodesic orbital norm used in the crown analysis.

Consequently the **unweighted** critical condition

\[
\sum_j|c_j|^2e^{\pi r_j}<\infty
\tag{4}
\]

already forces a scalar-free atomic direction to vanish. This improves the previous sufficient condition with the additional factor \((1+r_j)^{3+\epsilon}\). The proof below does not assume (4): it proves the stronger scale-by-scale lower bound (2) directly from an atom.

No lower bound on the nonzero coefficients is needed. Signed integer differences of actual target partitions are included, and a single coefficient of magnitude at least one gives an explicit positive lower bound for the Wiener constant in the proof. The same argument detects an atomic component even when a continuous component is also present.

This is a necessary condition, not a general exclusion of atomic cusp directions. The available Cardy upper bounds allow the growth in (3). The unresolved question remains whether a nonzero atomic direction satisfying these conditions exists. The [source audit](source.md) also explains why ordinary unitary mixing and fixed-eigenfunction wavefront statements do not settle it.

The [independent review](ap-review.md) checks the full quantitative proof and also records a separate critical Sobolev proof of the weaker implication (4). The main argument below avoids needing the unwindowed inverse cosine series to be a distribution.

## Hypothesis and spectral input

Suppose

\[
F(x+iy)=\sqrt y\sum_{E,J}d(E,J)
e^{-2\pi yE+2\pi ixJ},
\qquad E\ge |J|,\quad E\ge b>0,
\tag{5}
\]

has full \(S,T\) invariance, identically zero spin-zero Fourier coefficient, and

\[
\sum_{E,J}|d(E,J)|e^{-2\pi tE}<\infty
\qquad(t>0).
\tag{6}
\]

Coincident spectral points are combined. The [cuspidal reduction](../cuspidal-discreteness/REPORT.md) gives

\[
F=\sum_jc_ju_j,\qquad
u_j(x+iy)=\sqrt y\sum_{n\ne0}\rho_j(n)
K_{ir_j}(2\pi|n|y)e^{2\pi inx}.
\tag{7}
\]

The \(u_j\) have unit automorphic \(L^2\) norm. Possible exceptional parameters \(r_j=i\sigma_j\), \(0<\sigma_j<1/2\), form a finite set and will be separated from the real spectrum.

The previously proved chiral continuation and orbital identity imply, for every \(\epsilon>0\) and every fixed \(M\),

\[
\sum_{r_j\in\mathbb R}|c_j|^2
e^{(\pi-\epsilon)r_j}(1+r_j)^M<\infty.
\tag{8}
\]

The argument below uses this subcritical input, not a critical summability assumption. It also uses the [Bessel integral](https://dlmf.nist.gov/10.32.E9)

\[
K_{ir}(z)=\int_0^\infty e^{-z\cosh u}\cos(ru)\,du.
\tag{9}
\]

## A fixed-spin cluster bound

For every fixed nonzero integer \(n\),

\[
\boxed{\quad
\sum_{R\le r_j<R+1}e^{-\pi r_j}|\rho_j(n)|^2
\le C_n(1+R).
\ }
\tag{10}
\]

This estimate follows directly from orthogonality, without a Hecke normalization or a local Weyl-law remainder.

Choose a nonzero nonnegative \(\chi\in C_c^\infty((0,\ell))\), where \(0<\ell<\log2\), and form the automorphic \(L^2\) test function supported on the cusp rectangle

\[
f_R(x+iy)=\sqrt y\,e^{2\pi inx}
\chi(\log y)e^{iR\log y},
\qquad -\tfrac12\le x\le\tfrac12,\quad 1\le y\le2.
\tag{11}
\]

Its squared norm is \(\int|\chi(s)|^2ds\), independent of \(R\). The fixed-argument large-order expansion already proved in the [Fourier-coefficient estimate](../cuspidal-discreteness/REPORT.md) is, uniformly for \(0\le s\le\ell\),

\[
K_{ir}(2\pi|n|e^s)=
\left(\frac{\pi}{r\sinh\pi r}\right)^{1/2}
\left[\sin(\vartheta_{n,r}-rs)+O_n(r^{-1})\right].
\tag{12}
\]

In the inner product \(\langle u_j,f_R\rangle\), one exponential branch in (12) gives

\[
\int\chi(s)e^{i(r_j-R)s}\,ds.
\]

Its real part is at least \(\cos\ell\int\chi>0\) when \(R\le r_j<R+1\). The opposite branch is \(O(R^{-1})\) by integration by parts. The remainder in (12) is also \(O_n(R^{-1})\). Hence, for all sufficiently large \(R\),

\[
|\langle u_j,f_R\rangle|^2
\ge c_n|\rho_j(n)|^2\frac{e^{-\pi r_j}}{1+r_j}
\qquad(R\le r_j<R+1).
\tag{13}
\]

Bessel's inequality and the fixed norm of \(f_R\) prove (10). The finitely many low-lying parameters are absorbed into its constant. The proof allows repeated eigenvalues.

For later use, set

\[
a_j=c_j\rho_j(n),\qquad
s_j=|c_j|^2e^{\pi r_j},\qquad
S_m=\sum_{m\le r_j<m+1}s_j,\qquad
B_m=\sum_{m\le r_j<m+1}|a_j|.
\]

Cauchy–Schwarz and (10) give

\[
B_m^2\le C_n(1+m)S_m.
\tag{14}
\]

Together with (8), this also proves

\[
\sum_j|a_j|e^{-\alpha r_j}<\infty
\qquad(\alpha>0).
\tag{15}
\]

This also justifies the forward Bessel expansion of the actual spin coefficient at every positive temperature. The contour bound (21) gives locally uniform convergence of \(\sum_j a_jK_{ir_j}(2\pi Nt)\) on \(\Re t>0\), choosing a sufficiently small contour angle on each compact subset. Above height one it agrees with the automorphic \(L^2\) Fourier projection, and holomorphic uniqueness gives agreement throughout that half-plane.

## A windowed inverse identity

Fix a nonzero spin \(n\), put \(N=|n|\), and write its energy measure as

\[
\mu_n=\sum_E d(E,n)\delta_E,\qquad
L(t)=\int e^{-2\pi tE}\,d\mu_n(E).
\]

For a fixed \(t>0\), let \(\eta_t\) be the finite even measure on the \(u\)-axis obtained by sending \(E\) to \(u_E=\operatorname{arcosh}(E/N)\), multiplying its coefficient by \(e^{-2\pi tE}\), and splitting that mass equally between \(u_E\) and \(-u_E\). A threshold atom \(E=N\) retains its full mass at zero. Thus

\[
\widehat\eta_t(\xi)=
\int e^{-2\pi tE}
\cos\!\left(\xi\operatorname{arcosh}(E/N)\right)d\mu_n(E).
\tag{16}
\]

With \(B=2\pi tN\), the exact identity is

\[
\boxed{
\widehat\eta_t(\xi)=
\frac12\sum_{r_j\in\mathbb R}a_j
\left[K_{i(r_j-\xi)}(B)+K_{i(r_j+\xi)}(B)\right]
+H_{\mathrm{exc}}(\xi).
}
\tag{17}
\]

The exceptional contribution decays exponentially as \(|\xi|\to\infty\), at every fixed rate below \(\pi/2\).

An infinite formal inverse cosine sum need not be a distribution under (8), so (17) requires its own proof. It can be obtained using real temperatures alone. For \(v\ge1\) and \(\xi>0\),

\[
\cos(\xi\operatorname{arcosh}v)
=1-\frac{\xi\sinh\pi\xi}{\pi}
\int_0^\infty
\left(e^{-z}-e^{-vz}\right)K_{i\xi}(z)\frac{dz}{z}.
\tag{18}
\]

To verify (18), first use (9) and Fubini to obtain

\[
\int_0^\infty e^{-vz}K_{i\xi}(z)\,dz
=\int_0^\infty\frac{\cos(\xi u)}{v+\cosh u}\,du
=\frac{\pi\sin(\xi\operatorname{arcosh}v)}
{\sinh(\pi\xi)\sqrt{v^2-1}}.
\tag{19}
\]

For \(v=\cosh q>1\), the last equality follows by integrating \(e^{i\xi u}/(\cosh u+\cosh q)\) around a rectangle of height \(2\pi\). Its poles are \(u=\pm q+i\pi\); the upper horizontal integral is \(e^{-2\pi\xi}\) times the lower one. The limit \(v\downarrow1\) is continuous. Integrating (19) from \(v=1\) proves (18), including its sign and normalization.

Multiplying (18) by \(e^{-2\pi tE}\) and integrating against \(\mu_n\) expresses (16) through

\[
L(t)-\frac{\xi\sinh\pi\xi}{\pi}
\int_0^\infty K_{i\xi}(z)
\left[e^{-z}L(t)-L\!\left(t+\frac{z}{2\pi N}\right)\right]\frac{dz}{z}.
\tag{20}
\]

This interchange is valid in total variation: at zero the bracket at the level of one energy is \(O(z(1+E)e^{-2\pi tE})\), and at infinity it is bounded by \(2e^{-z}e^{-2\pi tE}\), using \(E/N\ge1\).

Now insert the Maass expansion of \(L\) into (20). For every \(0<\alpha<\pi/2\), shifting the contour in the whole-line version of (9) gives

\[
|K_{ir}(x)|\le e^{-\alpha r}K_0(x\cos\alpha),\qquad
|\partial_xK_{ir}(x)|\le e^{-\alpha r}K_1(x\cos\alpha).
\tag{21}
\]

For \(0<z\le1\), the spectral bracket
\(e^{-z}K_{ir}(B)-K_{ir}(B+z)\)
is bounded by \(C_{B,\alpha}ze^{-\alpha r}\). For \(z\ge1\), it is bounded by \(C_{B,\alpha}e^{-z\cos\alpha}e^{-\alpha r}\). These bounds, the integrability of \(|K_{i\xi}(z)|\) at zero, and (15) justify the sum-integral interchange for each fixed \(\xi\). For an individual Maass term, multiplication of the two cosines in (9) gives the two shifted orders in (17). This proves the identity for the actual atomic measure, without assuming distributional convergence of the unwindowed inverse series. Finite exceptional terms are handled by their ordinary \(\cosh(\sigma u)\) inverse densities.

## Atomic mean square and spectral mass

For a nonzero atomic \(\mu_n\), the measure \(\eta_t\) is nonzero and finite. Its diagonal mass is

\[
Q_t=\sum_{u\in\mathbb R}|\eta_t\{u\}|^2
=\frac12\sum_{E>N}|d(E,n)|^2e^{-4\pi tE}
+|d(N,n)|^2e^{-4\pi tN}>0.
\tag{22}
\]

The elementary Wiener mean-square identity gives

\[
\frac1R\int_0^R|\widehat\eta_t(\xi)|^2\,d\xi\longrightarrow Q_t,
\qquad
\frac2R\int_{5R/4}^{7R/4}|\widehat\eta_t(\xi)|^2\,d\xi\longrightarrow Q_t.
\tag{23}
\]

For completeness, expand the symmetric integral as a double integral against \(\eta_t\otimes\overline{\eta_t}\). The normalized exponential integral tends to zero off the diagonal and to one on it, with absolute value at most one. Dominated convergence proves the first limit; evenness and subtraction at \(5R/4,7R/4\) give the second. This proof also detects atoms in a finite measure with a continuous part.

Fix \(0<\alpha<\pi/2\) and put \(I_R=[5R/4,7R/4]\). Equation (21), now applied to the order \(r_j\pm\xi\), bounds the kernel in (17) by \(C_{B,\alpha}e^{-\alpha|r_j-\xi|}\) and its reflected analogue. Grouping real parameters into unit intervals and applying the discrete Schur estimate gives

\[
\int_{I_R}|\widehat\eta_t(\xi)|^2\,d\xi
\le C_{n,t,\alpha}
\sum_{m\ge0}(1+m)S_m
e^{-\alpha\operatorname{dist}(m,I_R)}
+O(e^{-cR}).
\tag{24}
\]

To see the estimate directly, bound the real-spectrum contribution by
\(C\sum_m B_me^{-\alpha|\xi-m|}\).
The sum of these exponential kernels is uniformly bounded in \(\xi\). Cauchy–Schwarz against that sum, followed by integration in \(\xi\), bounds the squared norm by
\(C\sum_mB_m^2e^{-\alpha\operatorname{dist}(m,I_R)}\).
Equation (14) gives (24). The reflected kernels and finitely many exceptional terms have exponentially small contributions on the positive high-frequency interval.

Splitting the actual spectral parameters into \(R\le r_j<2R\) and its complement sharpens (24) to

\[
\int_{I_R}|\widehat\eta_t(\xi)|^2\,d\xi
\le C_{n,t}R\sum_{R\le r_j<2R}s_j
+O_F(e^{-cR}).
\tag{25}
\]

Indeed the middle unit bins have \(1+m=O(R)\). For the low and high tails, choose \(\eta=\alpha/16\) in (15). When \(\xi\in I_R\) and either \(r<R\) or \(r\ge2R\), the quantity \(e^{\eta r-\alpha|\xi-r|}\) is at most \(e^{-\alpha R/8}\). Thus the whole exterior contribution is uniformly exponentially small. The reflected and exceptional terms obey the same conclusion. Splitting a bin at an annulus endpoint does not change (14). No critical total mass is presumed finite.

Combining (23) and (25) proves (2). Summing the disjoint half-open dyadic annuli proves \(S(R)\ge c_1\log R\). If \(d(E_0,n)\) is a nonzero integer, then (22) gives the explicit estimate \(Q_t\ge\frac12e^{-4\pi tE_0}\); integrality is otherwise unused.

## Orbital growth

The [orbital Parseval identity](../cuspidal-analyticity/REPORT.md) reads

\[
\mathcal N_F(\phi)=\sum_j|c_j|^2W_{r_j}(\phi),
\qquad
W_r(\phi)=\frac{\sqrt2}{\pi}
\int_0^{2\phi}
\frac{\cosh(ru)}{\sqrt{\cos u-\cos2\phi}}\,du.
\tag{26}
\]

Let \(h=\pi/2-\phi\). Changing variable \(v=\pi-u\), restrict the integral to

\[
4h\le v\le\frac1{1+r}.
\]

On this interval,
\(\cos2h-\cos v\le v^2/2\)
and
\(\cosh(r(\pi-v))\ge\frac12e^{\pi r-rv}\).
Thus, whenever \(4h(1+r)<1\),

\[
e^{-\pi r}W_r(\phi)
\ge c\log\frac1{4h(1+r)}.
\tag{27}
\]

For \(r\le h^{-1/2}\) and sufficiently small \(h\), the right side is at least \(c'\log(1/h)\). Therefore

\[
\mathcal N_F(\phi)
\ge c'\log(1/h)\,S(h^{-1/2})
\ge c''[\log(1/h)]^2.
\tag{28}
\]

Since \(\cos\phi=\sin h\asymp h\), this proves the second bound in (3). The finite exceptional contribution is nonnegative.

## Scope

This argument uses the pure support to define \(u=\operatorname{arcosh}(E/|n|)\), full modularity to obtain the cuspidal spectral expansion and subcritical crown estimates, and atomicity through the positive Wiener constant. It neither assumes nor derives a finite holomorphic factorization, a finite Maass sum, arithmetic energy spacing, or parity.

The result rules out critical summability and subquadratic logarithmic orbital growth for any nonzero atomic cuspidal direction. It also prevents its critical spectral mass from disappearing on arbitrarily large multiplicative annuli. It does not conflict with the currently available upper bound \(\mathcal N_F(\phi)\le C(\cos\phi)^{-3}\exp(C_a/\cos\phi)\) for a difference of actual target partitions.

The remaining step is not an interchange of the formal inverse Maass series: the windowed identity (17) settles that issue at every fixed positive temperature. A general exclusion would require a further constraint that contradicts the atomic mass lower bound, or a construction would have to realize that lower bound together with all spin sectors and signed integer multiplicities. No such conclusion is asserted here.
