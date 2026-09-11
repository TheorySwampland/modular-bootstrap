# Infinite modular correction of the vacuum row

Date: 12 September 2026. This investigation began with infinite cycle and Hecke combinations and led to an explicit alternative: a countable sum of signed differences of nearby Narain partition functions. For every integer \(K\geq2\), the sum converges normally on two independent upper half-planes, is fully modular invariant, and has exactly the isolated Virasoro vacuum as both of its vacuum-projected rows. Every finite grouped partial sum has integer signed state coefficients. The construction therefore changes the entire common oscillator row, rather than only deleting a charged theta factor.

The same construction can be arranged to have the exact negative first excited thermal coefficient \(-K\). It then cannot have any positive unit-vacuum state decomposition, and in particular cannot belong to \(\mathcal T_K\). The infinite spectral sum is controlled as a distribution of order at most one; local finiteness and integer coefficients of a final measure are not established. This is an actual analytic modular completion with a proved positivity failure, not a counterexample to Conjecture C.

## What fixed output charge does to an infinite cycle sum

The [finite cycle-row theorem](hecke-vacuum-route.md#vacuum-character-and-cycle-product) excludes the exact row

\[
D(q)=\prod_{n\geq2}(1-q^n)^{-1}
\]

from every finite span of the other cycle products. Here take seeds \(Z_i\in\mathcal T_{c_i}\), \(c_i>1\), so each has exactly the isolated Virasoro vacuum row, and use unnormalized ordinary scalar Hecke transforms. Allowing infinitely many such seed spectra at fixed output charge \(c\) does not by itself produce infinitely many cycle patterns. For a product of transforms with covering indices \(k_i\), its native charge obeys

\[
\sum_i k_i c_i=c,\qquad \sum_i k_i<c.
\tag{1}
\]

There are only finitely many possible multisets of positive integers \(k_i\) satisfying (1). This statement permits the seed charges and seed spectra to vary from summand to summand.

Suppose the positive state measures \(\mu_j\) of such ingredients, with their vacuum exponents removed at the common output charge, satisfy at one independent thermal pair

\[
\sum_j |a_j|
\int e^{-2\pi(xh+Y_0\bar h)}\,d\mu_j(h,\bar h)<\infty,
\qquad x,Y_0>0.
\tag{2}
\]

Dominated convergence on the disjoint union of these positive measures permits termwise vacuum projection for left height at least \(x\) and right height at least \(Y_0\). Each ingredient has one vacuum, so (2) also implies \(\sum_j|a_j|<\infty\). Grouping the resulting rows by their finitely many cycle patterns reduces to the finite theorem. Excluding the untouched single factor \(D\), the required row is impossible. If that factor is allowed, its aggregate coefficient has to be one.

The condition (2) controls absolute variation of the positive ingredients before cancellation. It is stronger than normal convergence of grouped differences of functions. The construction below uses precisely that distinction. Its ingredients have common charge \(K\), but are Narain theories with oscillator chiral states, rather than seeds already in \(\mathcal T_K\). It is not a counterexample to the cycle theorem.

## Exact integer theta-row identity

Put

\[
\mathcal E(q)=\prod_{n\geq1}(1-q^n)^{-1},
\qquad
B_K(q)=(1-q)\mathcal E(q)^{-(K-1)}
=1+\sum_{M\geq1}b_Mq^M.
\tag{3}
\]

The required row with a common \(K\)-boson oscillator denominator is

\[
\eta(\tau)^{-K}B_K(q)
=q^{-K/24}(1-q)\mathcal E(q)
=\chi^{(K)}_0(\tau).
\tag{4}
\]

Define

\[
\theta_M(\tau)=\sum_{j\in\mathbb Z}q^{Mj^2},
\qquad
w_M=\frac12\sum_{d^2\mid M}\mu(d)b_{M/d^2},
\tag{5}
\]

where \(\mu\) is the elementary Möbius function. Then

\[
B_K(q)-1=\sum_{M\geq1}w_M\bigl(\theta_M(\tau)-1\bigr),
\qquad 2w_M\in\mathbb Z,\qquad w_1=-\frac K2.
\tag{6}
\]

Indeed, the coefficient at \(q^N\) on the right is \(2\sum_{d^2\mid N}w_{N/d^2}=b_N\), by ordinary divisor inversion on square divisors.

This is a convergent identity, not just a formal one. The product (3) is analytic in the open unit disk. For every \(\varepsilon>0\), Cauchy's coefficient bound on a slightly smaller circle, followed by the finite divisor sum in (5), gives

\[
|w_M|\leq C_{K,\varepsilon}e^{\varepsilon M}.
\tag{7}
\]

For every \(0<r<1\), the sum of \(|w_M|\sum_{j\ne0}r^{Mj^2}\) is finite. Thus (6) converges normally on the disk. In particular its partial sum through \(M=N\) matches every required row coefficient through \(q^N\).

## A compact family with each prescribed charge row

For a positive definite real \(K\times K\) matrix \(G\), set the antisymmetric background field to zero and write

\[
\begin{aligned}
h_G(p,n)&=\frac14(p+Gn)^tG^{-1}(p+Gn),\\
\bar h_G(p,n)&=\frac14(p-Gn)^tG^{-1}(p-Gn),\\
\Theta_G(\tau_L,\tau_R)
&=\sum_{p,n\in\mathbb Z^K}
e^{2\pi i\tau_Lh_G(p,n)}
e^{2\pi i\tau_R\bar h_G(p,n)},\\
\mathcal Z_G(\tau_L,\tau_R)
&=\frac{\Theta_G(\tau_L,\tau_R)}
{\eta(\tau_L)^K\eta(\tau_R)^K}.
\end{aligned}
\tag{8}
\]

Both variables lie in \(\mathbb H\); the physical restriction is \(\tau_R=-\bar\tau_L\). The weights obey

\[
h_G-\bar h_G=p^tn,\qquad
h_G+\bar h_G=\frac12(p^tG^{-1}p+n^tGn).
\tag{9}
\]

The momentum lattice in (8) has integral even Lorentzian Gram form \(\begin{pmatrix}0&I\\I&0\end{pmatrix}\) in the charge basis and is self-dual. Poisson summation therefore gives \(S\)-invariance of \(\mathcal Z_G\), while the first identity in (9) gives \(T\)-invariance. In independent variables these generators act by \((\tau_L,\tau_R)\mapsto(-1/\tau_L,-1/\tau_R)\) and \((\tau_L+1,\tau_R-1)\). The Gaussian bound from (9) gives a locally finite positive integer state spectrum and normal convergence on \(\mathbb H^2\) for each \(G\).

The standard Narain partition function and its modularity are recorded in Afkhami-Jeddi, Cohn, Hartman and Tajdini, [Free partition functions and an averaged holographic duality](https://arxiv.org/html/2006.04839v2#S2.SS3), arXiv:2006.04839v2, revised 3 February 2021, §2.3, equations (2.18)–(2.21). The [versioned abstract](https://arxiv.org/abs/2006.04839v2) was checked on the date of this note. For one circle, their radius is \(\sqrt2\) times the radius whose square is \(G\) here.

For each integer \(M\geq2\), define

\[
\begin{gathered}
k=\lfloor\sqrt M\rfloor,\quad
l=\lfloor M/k\rfloor,\quad r=M-kl,\\
m=(k,1)^t,\quad n=(l,r)^t,\quad m^tn=M,\\
A_M=\frac{mm^t}{M},\qquad
P_M=I-\frac{nn^t}{|n|^2},\qquad
G_M^{(2)}=A_M+\sqrt2\,P_M.
\end{gathered}
\tag{10}
\]

This is a positive definite rank-two metric and \(G_M^{(2)}n=m\). Its complete right-chiral integer charge set is

\[
\{(p',n'):\ p'=G_M^{(2)}n'\}
=\{(jm,jn):j\in\mathbb Z\}.
\tag{11}
\]

To prove (11), the rationality of \(A_M,P_M\) and irrationality of \(\sqrt2\) imply \(P_Mn'=0\). Thus \(n'=s n\) and \(p'=s m\). The second component of \(m\) is one, so integrality of \(p'\) forces \(s\in\mathbb Z\). These charges have \((h,\bar h)=(Mj^2,0)\). Replacing \(p'\) by \(-p'\) gives the same left-chiral row. Append \(K-2\) diagonal entries \(\sqrt2\) to obtain \(G_M\); the spectator circles have no nonzero chiral charge.

The metrics in (10) remain in a fixed compact set as \(M\) increases. Namely,

\[
|m|^2\leq2M,\qquad |n|^2\leq10M,
\qquad
\operatorname{tr}G_M^{(2)}\leq4,\qquad
\det G_M^{(2)}=\frac{\sqrt2\,M}{|n|^2}\geq\frac{\sqrt2}{10}.
\tag{12}
\]

Hence every eigenvalue lies between \(\sqrt2/40\) and \(4\). The determinant follows by using \(n/|n|\) and its perpendicular as an orthonormal basis. The inequalities on \(m,n\) follow from \(k^2\leq M<(k+1)^2\), \(l\leq k+2\), and \(0\leq r<k\).

For \(M=1\), instead choose

\[
G_1=\operatorname{diag}(1,T,\sqrt2,\ldots,\sqrt2),
\qquad T=1000+\sqrt2.
\tag{13}
\]

Its complete nonzero right-chiral charge row is again \(\theta_1-1\), with the identical left row. This deliberate anisotropy will make the later positivity failure transparent.

Let \(G'_M\) differ from \(G_M\) by \(+\delta_MI_2\) on its first two directions for \(M\geq2\), and by \(-\delta_1I_2\) for \(M=1\). Leave the spectators unchanged. Take

\[
\delta_M=\pi\,2^{-L_M},\qquad 0<\delta_M<1/200,
\tag{14}
\]

with integers \(L_M\) to be chosen sufficiently large. Every entry of the original first block belongs to \(\mathbb Q(\sqrt2)\). Since \(\delta_M\) is transcendental over this field, an integer equation \(p'=G'_Mn'\) forces the first two components of \(n'\) to vanish. The irrational spectators force the rest to vanish. Thus \(G'_M\) has no nonzero right- or left-chiral charge. The two exact projected rows of

\[
\mathcal T_M=\mathcal Z_{G_M}-\mathcal Z_{G'_M}
\tag{15}
\]

are consequently \(\eta^{-K}(\theta_M-1)\). Each difference has zero vacuum coefficient.

For \(M\geq2\), all metrics on the interpolation from \(G_M\) to \(G'_M\) have eigenvalues in \([1/40,5]\), including the spectators. In particular,

\[
h_G(p,n)+\bar h_G(p,n)\geq
\frac{|p|^2+|n|^2}{80}
\tag{16}
\]

uniformly on those interpolations. Metric derivatives of \(h_G,\bar h_G\) are bounded by a constant times \(|p|^2+|n|^2\).

## Uniform projection for each nearly coincident pair

Fix \(M\), a compact set \(C\subset\mathbb H\) for \(\tau_L\), and \(Y_0>0\). Put \(x_0=\min_{\tau\in C}\operatorname{Im}\tau>0\). The relevant seminorm is

\[
\|\mathcal T_M\|_{C,Y_0}
=\sup_{\tau\in C,\ Y\geq Y_0}
\left|e^{-\pi KY/12}\mathcal T_M(\tau,iY)\right|.
\tag{17}
\]

The left height remains in a compact interval here. Uniformity at arbitrarily large left height would encounter the other chiral collision and is not needed.

Let

\[
C^{\mathrm{osc}}_{C,Y_0}
=\left(\sup_{\tau\in C}|\eta(\tau)|^{-K}\right)
\left(\sup_{Y\geq Y_0}\mathcal E(e^{-2\pi Y})^K\right)<\infty.
\]

Then

\[
\limsup_{\delta_M\downarrow0}
\|\mathcal T_M\|_{C,Y_0}
\leq
2C^{\mathrm{osc}}_{C,Y_0}
\bigl(\theta_M(ix_0)-1\bigr).
\tag{18}
\]

To see this, separate the zero charge, the original nonzero right-chiral charges, and all remaining charges in the theta difference. The zero charge cancels. For each fixed charge with original \(\bar h>0\), its summand difference tends to zero uniformly over \(C\times[Y_0,\infty)\): after a small perturbation \(\bar h'\geq\bar h/2\), and a derivative estimate uses the finite bound on \(Y e^{-\pi Y\bar h}\). Compactness of \(C\) controls the left-variable derivative. A uniform Gaussian majorant from (9) permits summing these limits over the nonchiral charges.

For the original chiral line \((jm,jn)\), the two summands have absolute values at most \(e^{-2\pi x_0Mj^2}\) and \(e^{-2\pi x_0h'_j}\). Spin is metric-independent, so \(h'_j-\bar h'_j=Mj^2\) and \(h'_j\geq Mj^2\). Its right damping never exceeds one. Thus their total is bounded by \(2\sum_{j\ne0}e^{-2\pi x_0Mj^2}\) for every perturbation. The normalized right oscillator factor is \(\mathcal E(e^{-2\pi Y})^K\), which is bounded for \(Y\geq Y_0\). This proves (18). Reflection symmetry gives the identical statement with left and right interchanged.

Choose the perturbations in (14) so small that

\[
\delta_M\leq\frac{2^{-M}}{1+|w_M|},
\tag{19}
\]

and, for each of the finitely many \(j\leq M\),

\[
|w_M|\,\|\mathcal T_M\|_{C_j,1/j}
\leq
2C^{\mathrm{osc}}_{C_j,1/j}|w_M|
\bigl(\theta_M(i/j)-1\bigr)+2^{-M},
\tag{20}
\]

where \(C_j=\{\tau:|\operatorname{Re}\tau|\leq j,\ 1/j\leq\operatorname{Im}\tau\leq j\}\). The limsup bound (18) guarantees such a choice along the permitted values \(\pi2^{-L}\). Indices with \(w_M=0\) need no special treatment. Taking \(L_M\) to be the least positive integer obeying these requirements, (14), and positive definiteness specifies one sequence. At zero background field, \((p,n)\mapsto(-p,n)\) exchanges the two weights; therefore the same choice also obeys the mirrored left-projection constraints.

The right side of (20) is summable in \(M\), for each fixed \(j\), by (7). Therefore the weighted differences have absolutely uniform convergence in every seminorm (17). This is stronger than normal convergence on finite-temperature compacts in the particular direction needed for vacuum projection.

## A full analytic completion with the isolated row

Take the base metric

\[
G_0=\sqrt2\,I_K
\]

and define the grouped sum

\[
\mathcal F_K(\tau_L,\tau_R)
=\mathcal Z_{G_0}(\tau_L,\tau_R)
+\sum_{M\geq1}w_M\mathcal T_M(\tau_L,\tau_R).
\tag{21}
\]

The base supplies the unit vacuum; none of the zero-vacuum differences can supply it. On every compact subset of \(\mathbb H^2\), the uniform metric derivative bound following (16) gives \(\|\mathcal T_M\|\leq C\delta_M\) for \(M\geq2\). Equation (19) gives absolute normal convergence of (21). Thus \(\mathcal F_K\) is holomorphic on \(\mathbb H^2\), and its physical restriction is a real analytic, fully modular invariant function.

Equations (18)–(20) justify termwise right-vacuum projection. Using (6),

\[
\begin{aligned}
\lim_{Y\to\infty}e^{-\pi KY/12}\mathcal F_K(\tau,iY)
&=\frac{1+\sum_{M\geq1}w_M(\theta_M(\tau)-1)}
{\eta(\tau)^K}\\
&=\chi^{(K)}_0(\tau).
\end{aligned}
\tag{22}
\]

The convergence is locally uniform in the remaining variable. The identical left limit holds. This establishes the entire exact Virasoro vacuum row at each fixed \(K\geq2\). It is not an inference from finitely many coefficients, nor an interchange justified only at positive temperatures.

Every finite grouped partial sum in (21) has signed integer state coefficients, nonnegative state weights, integer spin, local finiteness and all-temperature convergence. To check integrality despite the half-integer \(w_M\), note that the zero-charge oscillator contribution cancels inside \(\mathcal T_M\), and every nonzero charge comes with its opposite at the identical pair of weights. Its remaining state multiplicities are even integers. Multiplication by \(w_M\in\frac12\mathbb Z\) therefore preserves integrality. Formal triangular removal of integer Virasoro descendant series also preserves integer coefficients, without implying their positivity.

The infinite sum requires a different statement. On a compact energy window, the uniform Gaussian lower bound leaves only finitely many charge vectors in every metric. For a smooth compactly supported test function \(\varphi(h,\bar h)\), the charge-measure difference obeys

\[
\left|\langle\mu_{G_M}-\mu_{G'_M},\varphi\rangle\right|
\leq C_{\operatorname{supp}\varphi}\delta_M
\|\varphi\|_{C^1}.
\tag{23}
\]

Thus (19) defines the signed charge sum as a distribution of order at most one; convolution with the oscillator levels preserves that local statement. Gaussian bounds also identify its thermal transform with (21). This does not prove that the distribution is a measure, that its support is locally finite, or that final atomic coefficients are integers. Absolute convergence of the grouped functions in (21) is not absolute convergence of their signed spectral variation.

## A negative first excitation

The choice (13) makes an exact positivity test possible. Its two charge vectors with \(p=\pm e_2\), \(n=0\) have

\[
h=\bar h=\frac1{4T},\qquad
e_1:=h+\bar h=\frac1{2T}.
\tag{24}
\]

They are the only states of \(\mathcal Z_{G_1}\) at its first nonzero charge energy. Since \(w_1=-K/2\), their contribution in (21) has coefficient \(-K\).

The least nonzero charge energy of \(G'_1\) is

\[
e'_1=\frac1{2(T-\delta_1)}>e_1.
\tag{25}
\]

The next \(G_1\) charge energy is at least \(\min(4e_1,1/(2\sqrt2))>e_1\). The base has charge gap \(1/(2\sqrt2)\), and oscillator excitations begin at integer level one. The metric bound (16) separates every individual tail charge from \(e_1\).

The infinite tail cannot upset this separation by a nonuniform limit. At \(\tau_L=\tau_R=iy\), \(y\geq1\), differentiation along its compact metric interpolations gives

\[
\left|
\Theta_{G_M}(iy,iy)-\Theta_{G'_M}(iy,iy)
\right|
\leq
C_K\delta_M\,y\,e^{-2\pi y/80},
\qquad M\geq2.
\tag{26}
\]

Indeed, each derivative is bounded by \(C_K y(|p|^2+|n|^2)e^{-2\pi y(|p|^2+|n|^2)/80}\); the zero charge cancels, and the remaining Gaussian sum is at most a constant times \(e^{-2\pi y/80}\). Equations (19) and (26) make the summed tail \(O_K(y e^{-2\pi y/80})\).

Since \(e_1<1/80\), the complete function consequently obeys

\[
e^{-\pi Ky/6}\mathcal F_K(iy,iy)
=1-Ke^{-2\pi e_1y}
+o(e^{-2\pi e_1y}).
\tag{27}
\]

The normalized oscillator factor is \(\mathcal E(e^{-2\pi y})^{2K}=1+O_K(e^{-2\pi y})\), so it does not change this coefficient. The left side of (27) is strictly less than one for all sufficiently large \(y\). Any positive state decomposition with a unit vacuum and nonnegative state weights has normalized trace at least one. This proves that \(\mathcal F_K\) has no such positive decomposition, independently of the unresolved local-finiteness question. A positive Virasoro-primary decomposition in \(\mathcal T_K\) would imply the forbidden positive state decomposition.

## Consequence and remaining construction problem

The complete oscillator-row correction \(B_K-1\) can be realized by an actual normally convergent signed modular series at every integer \(K\geq2\), with both vacuum projections justified uniformly on compact sets of the other variable. Neither a finite theta-row obstruction nor the infinite modular orbit of the Virasoro vacuum rules out this mechanism. The signed partial sums fall outside the positive-regulator theorem in [Modular vacuum limit route](modular-vacuum-limit-route.md#positive-regulators-in-a-finite-dimensional-row-space), and their row spaces increase with the cutoff.

This construction was deliberately arranged to expose a negative excitation of dimension \(1/(2T)\). It supplies no positive relaxation and no large-\(K\) gap. The remaining task is to impose a positive, locally finite integer final spectral measure while carrying out such infinitely many exact row corrections; it would then still be necessary to prove the required gap on an unbounded charge sequence. The present argument neither supplies that repair nor excludes other choices of signed correction.

## Verification

The square-divisor identity, compact metric construction, exact chiral charge lattice, perturbation removing chiral charge, uniform vacuum projection, integer coefficients of finite partial sums, and negative thermal asymptotic were independently checked during development. Two reviewers then read the complete written artifact and accepted it. The Hecke-context seed hypothesis was made explicit as \(Z_i\in\mathcal T_{c_i}\); the projection proof also records the exact spin-preserving bound on each original chiral charge. The lead independently reproduced the metric bounds, projection argument and negative asymptotic. No material mathematical correction remains, and this note is frozen.

Bounded Python checks run through uv verified (6) through \(q^{80}\) for \(2\leq K\leq12\), and the metric eigenvalue inequalities for \(2\leq M\leq10000\). They passed; the proofs above do not depend on these finite checks. Math delimiters and trailing whitespace were checked separately. The only external convention used is the versioned Narain normalization cited above; the correction series and its convergence and sign proofs are derived here.
