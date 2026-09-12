# A positive baseline and a signed gap construction

Date: 12 September 2026. Scope: the [complete torus class and Conjecture C](../input/statement.md). This note constructs two ingredients of a proposed continuous reference: a positive modular baseline with a censored spinning pair above the total-energy threshold, and a compact signed seed correction that opens a prescribed low band at generic cutoffs. Their combination has an exactly empty low band and an eventually positive continuum. Positivity at its remaining direct anchor and in a finite intermediate energy region is not established.

Thus no positive reference with a fixed positive gap margin above \(a=(c-1)/12\), discrete integer spectrum or counterexample to C is claimed. The construction does not impose OPE or higher-genus conditions. Its chosen baseline is parity invariant; that is a construction choice, not a restriction on the target class.

## Convention

Put

\[
a=\frac{c-1}{12},\qquad
e=\Delta-a,\qquad j=h-\bar h,\qquad
F=\sqrt y\,|\eta|^2Z.
\]

Use the canonical regularized Keller–Maloney completion \(\mathcal P_{E,J}\) in the [seed note](spinning-seed-route.md#seed-and-regularization), with its ordinary primary inverse measure. This does not assert absolute convergence of the original individual Poincaré sums at the continued parameter. Its direct seed is \(\sqrt y e^{-2\pi Ey+2\pi iJx}\). Its induced primary measure is supported on \(e\ge |j|\). The baseline is

\[
B_a=F_{\rm MWK}+6\Theta
\]

from the [Hecke note](hecke-wave-route.md#baseline), including its exact Virasoro vacuum. Its scalar threshold atom is zero.

Write

\[
w_j(e)=\sqrt{e^2-j^2}\quad(j\ne0),\qquad w_0(e)=e,
\qquad q_j(e)=w_j(e)\rho_j(e)
\tag{1}
\]

for a continuous density. Scalar threshold atoms are always kept separately. For an uncensored seed \(E\ge |J|\), its induced continuum kernel is \(k_{jJ}(e,E)=Q_{jJ}(e,E)/w_j(e)\), where

\[
\begin{aligned}
Q_{jJ}(e,E)={}&
2\mathbf1_{j\ne0,\ J\ne0}Z_{j,J}(1/2)\\
&+2\sum_{s\ge1}\frac{S(j,J;s)}s
\left[
\cos\!\left(\frac{2\pi}{s}\sqrt{(E+J)(e+j)}\right)
\cos\!\left(\frac{2\pi}{s}\sqrt{(E-J)(e-j)}\right)-1
\right].
\end{aligned}
\tag{2}
\]

The higher-order formula and the continued zeroth term are justified in the [compact seed calculation](spinning-seed-route.md#compact-uncensored-repair). Each cosine is interpreted by its even entire power series. Equation (2) is entire in each energy variable and locally normally convergent, since the bracket is \(O(s^{-2})\) and \(|S(j,J;s)|\le s\). For real uncensored variables,

\[
\left|Q^{(\ge1)}_{jJ}(e,E)\right|\le C\sqrt{Ee}.
\tag{3}
\]

Indeed the bracket is bounded by \(\min(2,C Ee/s^2)\), and summing this bound proves (3). The induced scalar atom has coefficient

\[
c_0=-1,\qquad c_J=2d(|J|)\quad(J\ne0),
\tag{4}
\]

where \(d(n)\) is the divisor count. The direct seed is not included in (2) or (4).

## Joint arithmetic estimate

The [fixed-input estimate](spinning-seed-route.md#fixed-input-spin-estimate) gives

\[
|Z_{N,1}(1/2)|\le C|N|,\qquad N\in\mathbb Z\setminus\{0\},
\tag{5}
\]

with one constant for both signs of \(N\). It follows from the smooth auxiliary completion of \((E,J)=(1,1)\), its scalar \(\sqrt y\) cusp term, modular reduction and evaluation at height \(1/|N|\). It does not assume an \(L^2\) resolvent estimate.

Selberg's identity gives, for all integer \(m,n\) and positive \(s\),

\[
S(m,n;s)=
\sum_{\ell\mid(m,n,s)}
\ell\,S\!\left(1,\frac{mn}{\ell^2};\frac{s}{\ell}\right).
\tag{6}
\]

The identity and an elementary proof appear in [Ping Xi, arXiv:2306.16929v1, 29 June 2023, (1.1) and §2](https://arxiv.org/html/2306.16929v1); see also [Harcos–Károlyi, Theorem (2)](https://users.renyi.hu/~gharcos/selberg_identity.pdf). Both sources were inspected on 12 September 2026. They use the same additive-character normalization and explicitly permit both signs.

For \(mn\ne0\), summing (6) in the absolutely convergent half-plane gives

\[
Z_{m,n}(z)=
\sum_{\ell\mid(m,n)}
\ell^{1-2z}Z_{1,mn/\ell^2}(z).
\]

This finite identity continues meromorphically. All terms are regular at \(z=1/2\), so (5) proves

\[
\boxed{|Z_{m,n}(1/2)|\le C\zeta(2)|mn|.}
\tag{7}
\]

If exactly one index is zero, the continued value is zero. This argument supplies a joint bound sufficient here. It does not import the conjectural estimate in the final paragraph of Keller–Maloney Appendix B.

Equations (2), (3) and (7) imply, for any finite-variation compact uncensored seed measure \(\nu\),

\[
|q_{\nu,j}(e)|
\le C\left(
|j|\sum_J |J|\,\|\nu_J\|_{\rm TV}
+\sqrt e\sum_J\int\sqrt E\,d|\nu_J|(E)
\right).
\tag{8}
\]

The scalar induced atom remains separate. In particular, the continuum correction is bounded by \(C_\nu(e+\sqrt e)\) uniformly over \(|j|\le e\). All these induced signed measures have absolute thermal convergence. Polynomial factors are absorbed by the thermal exponential; the output-edge integral is a \(K_0\) integral for \(j\ne0\), while the scalar kernel is regular at zero.

## Positive censored pair

Choose the unbounded sequence

\[
a=\frac{100K}{31},\qquad K\in\mathbb Z_{>0},
\]

and put

\[
E_0=\frac a{100},\qquad
m=K-E_0=\frac{3a}{10},\qquad
n=K+E_0=\frac{8a}{25}.
\tag{9}
\]

Define

\[
C_a=B_a+\mathcal P_{E_0,K}+\mathcal P_{E_0,-K}.
\tag{10}
\]

Both direct seeds have multiplicity one. Their physical weights are \((33a/50,7a/20)\) and its reflection. Thus their total dimension is \(101a/100\), their twist is \(7a/10\), and both chiral weights are strictly positive.

**Proposition 1.** For every sufficiently large \(K\), (10) has a nonnegative full primary measure and a strictly positive continuum at every \(e>|j|\). All its nonvacuum atoms are nonnegative.

The following proof gives uniform continuum margins. The value of “sufficiently large” need not be effective because (5) is used with an unspecified absolute constant.

### Scalar margin

Set

\[
t=2\pi\sqrt{ae},\qquad r=\sqrt{1-2/a},\qquad
\eta=\frac3{10},\quad \kappa_0=\frac1{100}.
\]

For the scalar continuum define \(\mathcal S=e\rho_0/4\). Here \(\phi\) and \(\mu\) are the Euler totient and Möbius functions, \(c_s(K)=S(0,K;s)\) is a Ramanujan sum, and \(\sigma_p(K)=\sum_{\ell\mid K}\ell^p\). The exact vacuum expression is

\[
\mathcal S_{\rm vac}(t)
=\sum_{s\ge1}\frac1s
\left[
\frac{\phi(s)}2\bigl(\sinh^2(t/s)+\sinh^2(rt/s)\bigr)
-\mu(s)\bigl(\cosh(t/s)\cosh(rt/s)-1\bigr)
\right].
\tag{11}
\]

It bounds below

\[
V(rt),\qquad
V(t)=\sum_{s\ge1}\frac{\phi(s)-\mu(s)}s\sinh^2(t/s).
\tag{12}
\]

To check this separately at each denominator, put \(A=\cosh(t/s)\), \(B=\cosh(rt/s)\). The difference is

\[
\frac{A-B}{2s}\left[\phi(s)(A-B)+2(\phi(s)-\mu(s))B\right]\ge0.
\]

The difference also has nonnegative Taylor coefficients. The pair contributes exactly

\[
\mathcal S_{\rm pair}(t)=
\sum_{s\ge1}\frac{c_s(K)}s
\left[
\cosh(\sqrt\eta\,t/s)\cos(\sqrt{\eta+2\kappa_0}\,t/s)-1
\right].
\tag{13}
\]

Let \(z=\sqrt\eta+i\sqrt{\eta+2\kappa_0}\), so \(|z|^2=31/50\). Multiplying the coefficient of \(t^{2N}/(2N)!\) by \(\zeta(2N+1)\), the corresponding coefficients in \(V(rt)\) and (13) are

\[
A_N=2^{2N-1}r^{2N}\bigl(\zeta(2N)-1\bigr),
\qquad
B_N=\operatorname{Re}(z^{2N})\sigma_{-2N}(K).
\tag{14}
\]

These formulas use the Ramanujan Dirichlet identity and are exact at every \(K\).

For \(a\ge100\), \(r^2\ge49/50\). For \(N\ge2\),

\[
A_N\ge\frac12r^{2N},\qquad
\frac{|B_N|}{A_N}
\le2\left(\frac{31}{49}\right)^N\zeta(2N)
\le\frac{11}{5}\left(\frac{31}{49}\right)^2<\frac9{10}.
\tag{15}
\]

Here \(\zeta(2N)\le\zeta(4)<11/10\). For \(N=1\), \(B_1=-2\kappa_0\sigma_{-2}(K)\), and

\[
\frac{|B_1|}{A_1}
\le\frac{\kappa_0\zeta(2)}{r^2(\zeta(2)-1)}
<\frac1{10}.
\]

For example, \(\zeta(2)<5/3\) and \(\zeta(2)-1>1/2\) suffice for the last strict inequality. Normal convergence of the coefficient series now proves

\[
\mathcal S_{\rm vac}(t)+\mathcal S_{\rm pair}(t)
\ge\frac1{10}V(rt)
\ge\frac1{10}\sinh^2(rt/2).
\tag{16}
\]

The final term is the \(s=2\) summand of (12). In particular,

\[
\rho_{C_a,0}(e)
\ge\frac{2}{5e}\sinh^2\!\left(\pi\sqrt{(a-2)e}\right)
\ge\frac25\pi^2(a-2)>0.
\tag{17}
\]

This is a uniform scalar margin, including its limiting value at \(e=0\).

### Nonzero-spin margin

Parity permits \(j\ge1\). Put

\[
u=e+j\ge2,\qquad v=e-j\ge0,\qquad v_0=\frac1{100},
\]

and

\[
D_a(x)=\cosh(2\pi\sqrt{ax})
-\cosh(2\pi\sqrt{(a-2)x}).
\]

The exact vacuum denominator-one numerator is \(2D_a(u)D_a(v)\). The continued zeroth numerator of the vacuum and pair is \(O(a|j|)\), uniformly, by (7).

Every subtracted cosh or mixed cosine product obeys an elementary second-derivative estimate. Together with \(|S|/s\le1\), this bounds the full vacuum denominator-\(s\ge2\) tail by

\[
Cae\,\exp\!\left(\pi\sqrt a(\sqrt u+\sqrt v)\right).
\tag{18}
\]

It bounds the pair's complete higher-order contribution by

\[
Cae\,\exp\!\left(2\pi\sqrt{\eta a}(\sqrt u+\sqrt v)\right),
\tag{19}
\]

and its denominator-\(s\ge2\) tail by the same expression with \(2\pi\) replaced by \(\pi\). The constants are independent of \(a,e,j,K\) in (9). Indeed each bracket is bounded by \(Cae\,s^{-2}\) times its indicated exponential with an additional factor \(1/s\) in the exponent, and the remaining sum of \(s^{-2}\) converges.

First suppose \(v\ge v_0/a\). Integrating the hyperbolic sine between \(2\pi\sqrt{(a-2)x}\) and \(2\pi\sqrt{ax}\) gives, uniformly for \(x\ge v_0/a\) and \(a\ge100\),

\[
D_a(x)\ge c_*\sqrt{x/a}\,
\exp(2\pi\sqrt{(a-2)x}).
\]

The lower endpoint of that hyperbolic sine stays bounded away from zero. Consequently,

\[
2D_a(u)D_a(v)
\ge c_* a^{-3/2}
\exp\!\left(2\pi\sqrt{a-2}(\sqrt u+\sqrt v)\right).
\tag{20}
\]

Both \(\sqrt{a-2}-\sqrt{\eta a}\) and \(\sqrt{a-2}-\sqrt a/2\) are bounded below by a positive multiple of \(\sqrt a\) for large \(a\). Thus (20) dominates (18), (19) and the continued constant uniformly over \(e\ge j\ge1\). The factors \(ae\) and \(a|j|\) cause no loss of uniformity: \(\sqrt u+\sqrt v\ge\sqrt{2e}\), and an exponential in \(\sqrt{ae}\) dominates these polynomials uniformly for \(e\ge1\).

Now suppose \(0\le v\le v_0/a\). The pair's denominator-one numerator is

\[
2\cosh(2\pi\sqrt{mu})\cos(2\pi\sqrt{nv})
+2\cos(2\pi\sqrt{nu})\cosh(2\pi\sqrt{mv})-4.
\tag{21}
\]

Here \(\cos(2\pi\sqrt{nv})\ge3/4\), while \(\cosh(2\pi\sqrt{mv})\) is bounded by an absolute constant. Therefore (21) is at least

\[
\frac34\exp(2\pi\sqrt{\eta au})-C.
\tag{22}
\]

The vacuum denominator-one term is nonnegative. The remaining vacuum tail has rate \(\pi\sqrt{au}\) up to a bounded additive exponent; the pair tail has rate \(\pi\sqrt{\eta au}\). Since \(2\sqrt\eta>1\), (22) dominates both tails and \(O(a|j|)\), uniformly in this region, for sufficiently large \(a\).

We have proved, after reducing the positive absolute constant \(c_*\),

\[
q_{C_a,j}(e)\ge
\begin{cases}
c_*\,\exp(2\pi\sqrt{\eta au}),&0\le v\le v_0/a,\\[2mm]
c_*\,a^{-3/2}
\exp\!\left(2\pi\sqrt{a-2}(\sqrt u+\sqrt v)\right),
&v\ge v_0/a.
\end{cases}
\tag{23}
\]

Reflection gives the other spin orientation. These are full-denominator estimates and include the regularized constant.

The original theta atoms are nonnegative. The pair adds scalar threshold coefficient \(4d(K)>0\), and its direct atoms have multiplicity one. No other induced atoms occur. This completes Proposition 1.

For later use, (16) and (23) imply a single weaker bound: for sufficiently large allowed \(a\), every \(e\ge1\) and integer \(|j|\le e\) obeys the following inequality, using the continuous extension of the nonzero-spin numerator at \(e=|j|\):

\[
q_{C_a,j}(e)\ge
c_*\,a^{-3/2}\exp\!\left(2\pi\sqrt{\frac{59}{100}ae}\right).
\tag{24}
\]

For near-edge spins, \(u=2e-v\ge1.99e\). Bulk spins have \(\sqrt u+\sqrt v\ge\sqrt{2e}\). Scalars use the exponential lower bound for the hyperbolic sine in (16). The scalar convention in (1) is essential in this statement.

## Compact low-band operator

Fix \(b>0\), and let \(L_j=(|j|,b)\) for \(|j|<b\). Nonzero-spin boundary atoms at \(e=|j|\) are treated separately from the continuum. The scalar atom at zero is also separate.

The kernel has reciprocity

\[
Q_{jJ}(e,E)=Q_{Jj}(E,e).
\tag{25}
\]

It follows from Kloosterman symmetry and the symmetric products in (2). At the scalar endpoint, locally uniformly on compact energy sets,

\[
Q_{00}(e,E)=O(eE),\qquad
Q_{0J}(e,E)=O(e)\ (J\ne0),\qquad
Q_{j0}(e,E)=O(E)\ (j\ne0).
\tag{26}
\]

Define

\[
\mathcal H_b=
\bigoplus_{|j|<b}L^2\!\left(L_j,\frac{de}{w_j(e)}\right),
\]

and, in coordinates \(f_j=w_j\rho_j\),

\[
(K_bf)_j(e)=
\sum_{|J|<b}\int_{L_J}
Q_{jJ}(e,E)f_J(E)\frac{dE}{w_J(E)}.
\tag{27}
\]

All nonzero-spin continued constants in (2) are included in this operator. It is self-adjoint and Hilbert–Schmidt. The nonzero-spin weights have integrable square-root endpoint singularities. In the scalar corner, (26) cancels the otherwise nonintegrable factors \(de/e\) and \(dE/E\). Mixed corners are handled by the corresponding single zero.

There is also a useful total-variation formulation. Let \(X_b\) be the finite direct sum of finite signed measures on \([|j|,b]\), with scalar atom at zero excluded. Let \(K_b\) map such measures to the induced continuum restricted below \(b\). This operator is compact in total variation: its weighted nonzero-spin output densities form a bounded equicontinuous family on the closed intervals, and its scalar output densities do likewise by (26). Arzelà–Ascoli and integration against the endpoint weights prove compactness.

The equation at eigenvalue \(-1\) has the same solutions in \(X_b\) and \(\mathcal H_b\). A measure satisfying \(u=-K_bu\) is automatically absolutely continuous with analytic weighted density, and belongs to \(\mathcal H_b\). Conversely, a Hilbert-space eigenvector satisfies \(f_0(e)=O(e)\), while each other \(f_j\) is bounded up to its endpoint, by Cauchy–Schwarz applied to (26) and the kernel. Hence \(f_j/w_j\) defines a finite measure.

In particular,

\[
A_b=I+K_b
\tag{28}
\]

is invertible on \(X_b\) exactly when \(-1\) is absent from the Hilbert-space spectrum. Its Fredholm index is zero.

### Exceptional cutoff

**Proposition 2.** The set \(\mathcal E\) of cutoffs \(b>0\) where (28) is not invertible is locally finite.

List negative eigenvalues increasingly, counting multiplicity. Under extension by zero from \(b_1\) to \(b_2>b_1\), min–max gives

\[
\lambda_k(b_2)\le\lambda_k(b_1)<0.
\]

The inequality is strict. Otherwise let \(S\) be the span of the first \(k\) old eigenvectors, extended by zero. Its intersection with the orthogonal complement of the first \(k-1\) new eigenvectors contains a nonzero \(f\). The old and new Rayleigh bounds coincide, forcing \(f\) to be a new eigenvector at the common negative eigenvalue.

But \(f\) vanishes on the new interval \((b_1,b_2)\) in every old spin sector. Every component of \(K_{b_2}f\) is entire in its energy variable. This follows from locally uniform complex-energy bounds and Cauchy–Schwarz, with the scalar-input zero in (26). The eigenvalue equation and the identity theorem force every old component of \(f\) to vanish, a contradiction.

Each negative branch crosses \(-1\) at most once. Below a fixed upper cutoff \(B\), any crossing with index \(k\) forces \(\lambda_k(B)\le-1\), and compactness leaves only finitely many such indices. Norm continuity follows from Hilbert–Schmidt convergence of the compressed kernels \(P_bK_BP_b\). At an integer spin threshold, the new nonzero-spin reference mass is \(O(\sqrt{b-|j|})\), so this continuity includes the thresholds. This proves the proposition.

Neither compactness nor strict eigenvalue monotonicity supplies a lower bound on

\[
\operatorname{dist}(-1,\operatorname{spec}K_b)
\tag{29}
\]

as \(b\) grows.

## Exact signed cancellation

Consider a modular background whose nonvacuum measure below \(b\) consists of finitely many uncensored atoms, a scalar atom, and a continuum with analytic weighted density as above. It must have no censored direct atom below \(b\): an uncensored repair could not cancel one. The background (10) satisfies this condition whenever \(b<E_0\).

First subtract the Poincaré completion of every known low atom other than the scalar point zero, using its exact coefficient. For (10), these are the finitely many theta atoms below \(b\). This removes their direct atoms, including any at \(e=|j|\ne0\). Their induced continuum and their scalar coefficients (4) must be added to the remaining source.

Write the resulting low source as

\[
D\delta_{(0,0)}+\rho_L.
\]

The signed continuum \(\rho_L\) belongs to \(X_b\), and its weighted density has the required scalar zero. Fix \(b\notin\mathcal E\). Define the bounded total-variation functional

\[
\mathfrak a_b(u)=
-u_0((0,b))
+2\sum_{0<|J|<b}d(|J|)\,u_J([|J|,b)).
\tag{30}
\]

The same mass functional is not bounded on all of \(\mathcal H_b\). No such assertion is needed: inversion is available on \(X_b\). Equivalently, \(K_bf\) has scalar coordinate \(O(e)\|f\|_{\mathcal H_b}\), so \(\mathfrak a_bK_b\) is bounded on the Hilbert space, and the actual equation \(f=g-K_bf\), with \(g_0(e)=O(e)\), gives finite masses.

The seed \(\mathcal P_{0,0}\) is zero: its direct and induced scalar atoms cancel and its continuum vanishes. A direct seed at zero is therefore not an independent threshold adjustment. A repair supported only in the low band would have to satisfy

\[
u_L=-A_b^{-1}\rho_L,\qquad
\ell_b(D,\rho_L):=
D-\mathfrak a_b(A_b^{-1}\rho_L)=0.
\tag{31}
\]

One scalar anchor above the band removes this compatibility condition in the signed class. For \(M>b\), let \(k_M\) be the induced low continuum of the scalar seed \((M,0)\), and define

\[
h_b(M)=-1-\mathfrak a_b(A_b^{-1}k_M).
\tag{32}
\]

The map \(M\mapsto k_M\) is entire with values in \(X_b\). The normal kernel series and (26) prove this locally uniformly on compact complex \(M\) sets. Hence \(h_b\) is entire. Since \(k_0=0\),

\[
h_b(0)=-1.
\]

It cannot vanish on the whole interval \((b,\infty)\). Choose \(M>b\) with \(h_b(M)\ne0\), and set

\[
\alpha=-\frac{\ell_b(D,\rho_L)}{h_b(M)},\qquad
u_L=-A_b^{-1}(\rho_L+\alpha k_M).
\tag{33}
\]

Then \(u_L+\alpha\delta_{(M,0)}\), together with the finite preprocessing seeds, is a compact finite-variation uncensored repair. It cancels the low continuum exactly, and its scalar threshold coefficient is

\[
D-\alpha+\mathfrak a_b(u_L)=0.
\]

This proves actual signed cancellation of every low nonvacuum continuum and atom. The continuous direct seed in \(u_L\) is essential; the [finite-seed moment obstruction](spinning-seed-route.md#finite-correction-obstruction) does not apply to it.

All completed signed primary measures have absolute thermal convergence, by compact seed support, (8), and the exponential-in-\(\sqrt e\) bounds for the vacuum and the finite censored pair. The construction is a full modular function in the specified continuation, preserves the exact unit vacuum, and introduces no primary with a zero chiral weight.

### Fixed asymptotic margin

The exceptional set depends on the energy kernel, not on \(a\). For each \(a_K=100K/31\), choose

\[
\frac{a_K}{400}\le b_K\le\frac{a_K}{200},
\qquad b_K\notin\mathcal E.
\tag{34}
\]

Local finiteness guarantees such a choice, even with rational \(b_K\). It obeys \(b_K<E_0\), so (33) constructs signed modular references whose nonvacuum support obeys

\[
\Delta\ge a_K+b_K\ge\left(1+\frac1{400}\right)a_K.
\tag{35}
\]

For sufficiently large \(c_K=12a_K+1\), this is at least \((1/12+1/9600)c_K\). The assertion is about signed spectra. It supplies no uniform bound on the inverse or seed variation and does not claim that a preassigned arithmetic sequence of cutoffs avoids \(\mathcal E\).

## Remaining positivity problem

For each constructed signed reference, let \(\nu\) denote its complete uncensored repair, including the finite low-atom subtraction. Beyond the largest direct seed energy, (8) and (24) prove positive continuum whenever

\[
c_*\,a^{-3/2}
\exp\!\left(2\pi\sqrt{\frac{59}{100}ae}\right)
>C_\nu(e+\sqrt e).
\tag{36}
\]

For each fixed \(a\) and its fixed repair this holds at every sufficiently large \(e\), uniformly over all output spins. Thus any remaining negative continuum is confined to a finite energy region. No uniform upper bound on the endpoint of that region divided by \(a\) follows.

Three concrete sign issues remain.

* The anchor coefficient \(\alpha\) in (33) has no established sign. If it is negative, its direct atom at \((M,0)\) must be absorbed by existing positive mass at exactly that weight; a positive continuum cannot do this.
* For \(|j|<b\), low cancellation gives \(u_{L,j}(e)=-\rho_{{\rm induced},j}(e)\) below \(b\), after all background and repair terms are included. The induced weighted density is analytic through \(b\). Positivity immediately above \(b\) therefore requires \(u_{L,j}(b^-)\le0\). Fredholm inversion does not establish this inequality.
* Between the gap and the eventual tail in (36), the continuum sign needs a further estimate. The inverse norm and the exterior action of the solved seed both enter; a large absolute upper bound on their size is not evidence of actual negative density.

Spinwise zero-moment endpoint compensation changes \(A_b\) by a finite-rank operator. It can remove some induced zeroth terms, but it neither inherits Proposition 2 without proof nor supplies the missing direct-anchor signs.

The positive baseline and exact signed cancellation are established ingredients. Their positive coupling at a fixed asymptotic margin remains unresolved, and even a positive continuous coupling would still require a separate discrete integer-spectrum construction for C.

## Verification

The fixed-input arithmetic estimate is inherited from the independently reviewed seed note. The Selberg reduction, scalar coefficient comparison and nonzero-spin two-region argument were independently reconstructed during this investigation. The low-band kernel, Hilbert and total-variation correspondence, strict cutoff monotonicity and scalar compatibility also received independent subagent checks.

A complete independent review accepted the combined written proof, including the joint arithmetic bound, both uniform spin regions, the scalar coefficient margin, the generic-cutoff and anchor construction, the fixed signed margin and the remaining positivity qualifications. A separate comparison with the detailed positive-baseline derivation caught a missing addition sign in the transcription of (8); it was corrected before complete review. The lead independently read and accepted the full note. Local paths, display delimiters and spacing, and whitespace were checked. No finite spin cutoff, numerical positivity scan or conjectural arithmetic estimate is used.
