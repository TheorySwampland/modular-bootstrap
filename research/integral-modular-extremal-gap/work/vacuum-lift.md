# Positive integer completion of a signed vacuum difference

This note constructs the signed-vacuum bridge proposed in [the construction analysis](construction-route.md), for a nonempty fixed small-$\kappa$ interval. The proof extends the accepted source paper's recursive construction to a two-vacuum polar source. It produces an exact modular function with a positive integral uncensored remainder, rather than a finite-stage sign estimate or an approximate crossing solution. Its gap range is still governed by the source construction's sufficient estimates; no improvement of $\gamma_{\mathbb Z}$ or equality with $\gamma_{\mathbb R}$ follows.

The later [quantitative lift](quantitative-lift.md) extends the range to every fixed $0<\kappa\le0.142351$ using the new shaped initialization. The comparison and sublinear charge cost proved below remain unchanged.

The [entry](../ENTRY.md) was reread in full for this continuation on 2026-10-20. The imported analytic results are the accepted paper's [local repair](../input/paper/sections/03-local-repair.tex), [integer recursion](../input/paper/sections/04-construction.tex), [global consistency](../input/paper/sections/05-global-consistency.tex), and [Appendix D](../input/paper/appendices/D-global-estimates.tex). References below use the source equation labels so that each transferred estimate is identifiable.

## Completion theorem

Use the reduced convention

\[
F(\tau)=\sqrt y\,|\eta(\tau)|^2Z(\tau),\qquad
V_a(\tau)=\sqrt y\,e^{2\pi ay}|1-e^{2\pi i\tau}|^2,
\quad \tau=x+iy.
\tag{1}
\]

Here $a=(c-1)/12$, and an uncensored primary has shifted energy $E=h+\bar h-a\ge|J|$, with $J=h-\bar h\in\mathbb Z$.

**Theorem.** There is a constant $\kappa_{\rm lift}>0$, supplied by the source paper's small-gap estimates, with the following property. Fix $0<\kappa<\kappa_{\rm lift}$. Let $a\to\infty$ through arbitrary real values, and let $M=M(a)$ be positive integers satisfying $\log M=o(a)$. Set

\[
\delta=\frac{\log(4M)}{\pi\sqrt{2\kappa}},\qquad
A=a+\delta,\qquad B=\kappa A.
\tag{2}
\]

For all sufficiently large $a$, there is a modular invariant function

\[
H_{a,M}=V_A-MV_a+
\sqrt y\left[e^{-2\pi yB}
+\sum_\alpha d_\alpha e^{-2\pi yE_\alpha+2\pi ixJ_\alpha}\right]
\tag{3}
\]

such that

\[
d_\alpha\in\mathbb Z_{>0},\quad J_\alpha\in\mathbb Z,
\quad E_\alpha>B,\quad E_\alpha\ge|J_\alpha|.
\tag{4}
\]

The positive remainder has finitely many states below every finite energy, counted with multiplicity, and converges absolutely at every positive temperature. It has exactly one scalar state at shifted energy $B$, and no threshold atom or other state at or below $B$.

The function $H_{a,M}$ itself is a signed polar bridge, not a member of $\mathcal U_{12A+1}$: the term $-MV_a$ remains until an input spectrum cancels it. Equation (3) prescribes the entire vacuum difference, including all four signed reduced atoms in each vacuum character.

No numerical value or endpoint claim is made for $\kappa_{\rm lift}$. An explicit sufficient expression in terms of the accepted paper's estimate constants appears below. In particular, this theorem does not extend the construction to all gaps allowed by the universal bootstrap bound.

## Uniform comparison of the reference density

The source's positive denominator-one reference is

\[
\rho^{(1)}_{a,J}(E)=2D_a(E+J)D_a(E-J),
\qquad D_a(z)=\cosh(2\pi\sqrt{az})-
\cosh(2\pi\sqrt{(a-2)z}).
\tag{5}
\]

For $a>2$, put

\[
u_a=\sqrt a+\sqrt{a-2},\qquad v_a=\sqrt a-\sqrt{a-2}=2/u_a.
\]

The exact factorization

\[
D_a(z)=\frac12 e^{2\pi\sqrt{az}}
(1-e^{-2\pi u_a\sqrt z})(1-e^{-2\pi v_a\sqrt z})
\tag{6}
\]

gives, for $A>a$ and $k=u_A/u_a$,

\[
k^{-1}e^{2\pi(\sqrt A-\sqrt a)\sqrt z}
\le\frac{D_A(z)}{D_a(z)}
\le e^{2\pi(\sqrt A-\sqrt a)\sqrt z},\qquad z>0.
\tag{7}
\]

For the lower bound, the first parenthesis in (6) increases, while concavity of $1-e^{-t}$ makes the ratio of the second parentheses at least $1/k$. For the upper bound, with $s=2\pi\sqrt z$, the logarithmic derivative of $(1-e^{-su})(1-e^{-2s/u})$ with respect to $\log u$ is

\[
\frac{su}{e^{su}-1}-\frac{2s/u}{e^{2s/u}-1}\le0,
\]

because $u\ge2/u$ and $t/(e^t-1)$ decreases.

For $E>|J|$, (7) implies

\[
\frac{\rho^{(1)}_{A,J}(E)}{\rho^{(1)}_{a,J}(E)}
\ge k^{-2}\exp\!\left[2\pi(\sqrt A-\sqrt a)
\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)\right]
\ge k^{-2}e^{2\pi(\sqrt A-\sqrt a)\sqrt{2E}}.
\tag{8}
\]

This is uniform as either chiral coordinate approaches zero. At $E\ge B=\kappa A$,

\[
2\pi(\sqrt A-\sqrt a)\sqrt{2E}
\ge\pi\delta\sqrt{2\kappa}.
\]

By (2), $\delta=o(a)$, hence $k^2\le2$ eventually. Therefore (8) is at least $2M$. The signed reference

\[
R_J(E)=\rho^{(1)}_{A,J}(E)-M\rho^{(1)}_{a,J}(E)
\tag{9}
\]

satisfies

\[
\frac12\rho^{(1)}_{A,J}(E)\le R_J(E)\le\rho^{(1)}_{A,J}(E)
\qquad(E\ge B,\ E>|J|).
\tag{10}
\]

The upper bound uses positivity of the subtracted reference. The continuous extension of (10) to $E=|J|$ reads $0\le0$. No claim is made that the complete canonical continuum is pointwise positive near that edge.

For this reference-domination criterion, the leading logarithmic cost can be sharpened to $(1+\epsilon)\log(2M)/(\pi\sqrt{2\kappa})$ for any fixed $\epsilon>0$. Formula (2) is used to keep the finite sufficient condition simple. This is a sufficient cost for the construction, distinct from the weaker necessary self-dual derivative cost in [the preceding note](construction-route.md#necessary-cost-of-the-lift).

## Signed initialization

Write $F^{\rm MWK}_s$ for the source paper's canonical modular completion of $V_s$. Its scalar threshold coefficient is $-6$. Start from

\[
F^{\rm src}=F^{\rm MWK}_A-MF^{\rm MWK}_a.
\tag{11}
\]

It has vacuum contribution $V_A-MV_a$, threshold coefficient $-6(1-M)$, and a continuous signed measure $\mu^{\rm src,>0}$ on the uncensored cone. The source repair and anchor operators have no polar contribution and accept signed finite measures.

Let $\mathcal A_B$ be the threshold anchor and $\operatorname{Repair}_B$ the zero-threshold repair of the source paper. Define

\[
F_0=F^{\rm src}+6(1-M)\mathcal A_B+
\operatorname{Repair}_B\left[-\mu^{\rm src,>0}|_{E\le B}
+\delta_{(B,0)}\right].
\tag{12}
\]

The anchor has threshold coefficient one and no positive spectrum through $B$. The repair makes exactly the indicated positive-energy change through $B$ and contributes zero threshold coefficient. Thus (12) has the desired signed polar source, zero threshold, an empty band $0<E<B$, and one scalar atom at $B$. At later stages the original protection mechanism preserves this entire prefix.

For clarity, if $w=\mathcal I_B[-\mu^{\rm src,>0}|_{E\le B}+\delta_{(B,0)}]$, the coefficient of the direct anchor in the complete continuous initialization response is $6(1-M)-t(w)$. The direct anchor density on $[2B,3B]$ is retained in all following estimates. This prevents a signed threshold coefficient from being silently omitted.

## Initial estimate

Let $K=1+M$ and $W\ge B\ge2$. Since $a\le A$, the source bounds `global-mwk-remainder-bound`, `global-initial-response-bound`, and `global-initial-variation` give

\[
|\rho^{\rm rem}_{A,J}(E)-M\rho^{\rm rem}_{a,J}(E)|
\le CKAEe^{2\pi\sqrt{AE}},
\tag{13}
\]

\[
|\rho^{\rm resp}_{J}(E)|
\le CKAB^4\sqrt E\,e^{4\pi\sqrt{AB}+C_{\rm ref}B},
\tag{14}
\]

and

\[
\sum_J\int_{\max(B,|J|)}^W|\rho_{0,J}(E)|\,d\omega_J(E)
\le CKW^2\left[Ae^{4\pi\sqrt{AW}}
+AB^4e^{4\pi\sqrt{AB}+C_{\rm ref}B}\right].
\tag{15}
\]

The scalar low-energy integrability used in (14) is exactly the source bound `global-scalar-vacuum-bound`, applied separately at $a$ and $A$. The pin in (12) has total mass one and is absorbed into the constant times $K$. Linearity of the inverse, threshold functional, anchor, and completion supplies (14); the negative coefficient of the old vacuum changes neither their domains nor their operator estimates.

Use the original growing-cutoff schedule with charge parameter $A$:

\[
T=R_0B,\qquad U=R_{\rm init}B,\qquad
\theta=R_{\rm init}\kappa,\qquad H_A(E)=e^{7\sqrt{AE}}.
\tag{16}
\]

The initial reference error is measured against $R$, not against $\rho_A^{(1)}$. Equations (13)–(14) give

\[
\sup_{E\ge T,\,E>|J|}\frac{|\rho_{0,J}(E)-R_J(E)|}{H_A(E)}
\le\exp[-\eta_{\rm ref}A+\log K+O_\kappa(\log A)],
\tag{17}
\]

where a positive sufficient margin is

\[
\eta_{\rm ref}=\min\left\{
(7-2\pi)\sqrt{R_0\kappa},
(7\sqrt{R_0}-4\pi)\sqrt\kappa-C_{\rm ref}\kappa
\right\}.
\tag{18}
\]

The original choice of $R_0$ makes this positive for $0<\kappa<1/100$. Since $\log K=o(A)$, the right side of (17) is eventually at most $1/2$.

For the initial polynomial moment estimate, (10) supplies the same lower exponential rate as the original reference on the upper half of each square-root cell. Its lower constant is reduced by at most a factor two. Equation (15) bounds the combined negative variation $N_-$ below $T+1$ by

\[
\log(2+N_-)\le C_N\sqrt{AB}+\log K+O_\kappa(\log A).
\tag{19}
\]

With degree $k_{\rm init}=\lfloor\sqrt{AU}\rfloor$, the positive upper-half contribution has exponent $4\sqrt{AU}$ and the negative extrapolated contribution has exponent at most $C_N\sqrt{AB}+k_{\rm init}\log6+\log K+O_\kappa(\log A)$. Their margin is

\[
\eta_{\rm mom}=(4-\log6)\sqrt\theta-C_N\sqrt\kappa>0
\tag{20}
\]

after the source choice of $R_{\rm init}$. Hence the source variation inequality `construction-moment-reserve` holds with a reserve tending exponentially to infinity, uniformly in the candidate endpoint and the initial spin row. The endpoint interval therefore contains an integer total mass, and the source's equal-weight moment theorem replaces the entire signed cell by positive integer atoms strictly above its left endpoint.

For the complete exterior errors of these replacements, the source estimate `global-growing-initial-error` becomes

\[
\log\mathfrak E_{\rm init}
\le-\eta_{\rm err}A+\log K+O_\kappa(\log A),
\quad
\eta_{\rm err}=\sqrt\theta\left[
\log\frac{\varepsilon_{\rm ell}}{\sqrt\theta}
-C_0-C_1\sqrt\theta\right].
\tag{21}
\]

This is the complete repair error, including the direct anchor. The difference from the one-vacuum proof is again only $\log K$. One may choose the fixed analytic constants with a factor-two slack and use

\[
\kappa_{\rm lift}=\min\left\{
\frac1{100},\frac{\tau_0}{R_{\rm init}},
\frac{\varepsilon_{\rm ell}^2}{4R_{\rm init}},
\frac{\varepsilon_{\rm ell}^2}{R_{\rm init}}
e^{-2(C_0+C_1+1)}\right\}>0,
\tag{22}
\]

as in the source equation `global-kappa-choice`. Then $\eta_{\rm err}>0$, and the full initial error budget is eventually at most $1/8$.

A finite sufficient version of the subexponential hypothesis is

\[
\log K+O_\kappa(\log A)
\le\frac A2\min\{\eta_{\rm ref},\eta_{\rm mom},\eta_{\rm err}\},
\tag{23}
\]

together with the source's elementary scale conditions and $k^2\le2$ from (7). The constants in the $O_\kappa$ term are independent of $M$. In particular, sufficiently small exponential growth $M\le e^{\epsilon_\kappa a}$ is also permitted after fixing $\epsilon_\kappa>0$ small enough; the theorem uses the simpler subexponential range to guarantee $\delta=o(a)$.

## Tail and exact limit

The inductive invariant is

\[
|\rho_{n,J}(E)-R_J(E)|\le H_A(E)
\quad\text{on unprocessed energies }E\ge T.
\tag{24}
\]

There is no growing $M$ factor in the tail. Equation (10) bounds $R$ from below by half the usual reference and from above by the usual reference. Thus the source's tail lower bound in the coordinate $\xi=\sqrt{E-|J|}$ becomes

\[
\frac{d\mu_n^\xi}{d\xi}
\ge c\sqrt L\,\xi^2e^{8\sqrt{AL}}
-CL^{-1/2}e^{7\sqrt{A(L+1)}},
\tag{25}
\]

with a changed fixed positive constant $c$. It retains the necessary $\xi^2$ factor at the spin edge. The same weighted polynomial inequality gives the positive moment reserve uniformly for every tail cell, including a cell starting at $L=|J|$.

The upper bound in (10) and (24) supplies $\log(2+\|\nu_n\|_{\rm TV})\le C(A+L_n)$. With the original bounded cell width and degree $\lceil A_{\rm tail}(A+L_n)\rceil$, the complete error obeys

\[
\varepsilon_n\le\frac1{64}(2+L_n)^{-4}.
\tag{26}
\]

The least-endpoint scheduling and protection cutoffs are unchanged. The source counting argument sums (26) over all processed spin rows to at most $1/32$. The initial $1/2$ reference error, initial $1/8$ error budget, and tail $1/32$ budget preserve (24) at every step.

Finally, $(\rho_A^{(1)}+H_A)d\omega$ is the same all-temperature comparison measure as in the source's `global-thermal-comparison`. Every bounded band is discretized after finitely many steps, and later repairs leave it fixed. The direct cell residuals and complete exterior responses are thermally summable. Their modular limit therefore has the exact signed polar source in (3), the protected unit pin at $B$, and a locally finite positive integer remainder supported strictly above $B$. This proves the theorem.

The construction tolerates a signed initialized continuum. The familiar odd-spin near-edge negative windows need not disappear at any finite stage; the infinite moment recursion removes the continuum in every fixed bounded band. Accordingly, (10) is a statement about the denominator-one reference, not the full canonical density.

## Consequence and limitation

Let $F_a=V_a+P_a$ be an admissible rational-weighted reduced spectrum whose coefficients lie in $M^{-1}\mathbb Z_{>0}$ and whose shifted gap is $g_a$. Combining it with (3) gives

\[
MF_a+H_{a,M}=V_A+MP_a+
\sqrt y\left[e^{-2\pi yB}+\sum_\alpha d_\alpha
e^{-2\pi yE_\alpha+2\pi ixJ_\alpha}\right].
\tag{27}
\]

This is an element of $\mathcal U_{12A+1}$ with shifted gap exactly $\min(g_a,B)$. The old spectrum survives with its multiplicities multiplied by $M$, and all added primaries have positive integer multiplicities.

More generally, for a desired shifted gap $g_a$ with $g_a/a\to\kappa<\kappa_{\rm lift}$, choose the construction's clearing cutoff to be $B=g_a$ and choose $\delta=\log(4M)/(\pi\sqrt{2\kappa_-})$ for any fixed $0<\kappa_-<\kappa$. Then $B/A\ge\kappa_-$ eventually and stays in a compact subinterval of the allowed small-$\kappa$ range. The estimates above are uniform on that compact subinterval. The resulting integral spectrum has shifted gap exactly $g_a$ at charge $12(a+\delta)+1$; since $\delta=o(a)$, the leading dimension-gap slope is preserved.

This closes the earlier *correction-existence* gap for rational-to-integer transfer in the established small-gap region. It does not control common denominators for arbitrary positive real spectra, and it does not provide a lift preserving a gap outside that region. Since the source already supplies integral spectra at all fixed slopes in this range, this closure theorem by itself does not improve the lower bound on $\gamma_{\mathbb Z}$.

The proof inherits the source construction's decisive initial-cell error condition (21). With $\delta=o(a)$ and $\log M=o(a)$, the signed source changes its subleading costs but not that leading exponential condition. Reaching the unknown extremal slope therefore still requires a new completion estimate or a different use of an input spectrum's high-gap positive measure. The theorem is proved relative to the accepted source estimates and has not received a separate independent review.
