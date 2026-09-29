# Accumulation in a common physical Hilbert space

## Status

There is an exact recursion for a policy that rounds the current shell, freezes it, and chooses the minimum physical L² correction for the enlarged crossing jet and thermal cap. Its ambient domain includes every integer spin from the outset. Physical restriction contracts the old correction; no full relocation matrix is required for that step. At a degree increase the new correction decomposes orthogonally into the old-row shell response and a genuinely new crossing component.

The recursion unrolls without a product of projection or inverse norms. All fresh shell responses together satisfy a Cardy-scale bound under a bounded positive step schedule and derivative depth proportional to the cutoff. The unbounded-stage question is reduced to the actual new crossing components, whose size the theorem does not bound. Exact formulas below retain the prefix terms which produce their cancellations; they must not be replaced by a sum of unrelated old shell sources.

The common metric uses the true thermal Riesz representer, not the single moving Laguerre cap mode from the finite frame. This removes an artificial degree-embedding defect. It does not remove the cost of reproducing a fixed low-energy signal beyond a distant cutoff.

The [problem](../../input/problem.md), [Laguerre shell frame](../observation-geometry/jet-frame.md), and [inherited transition](../inherited-jet/transition.md) fix the spectral and crossing conventions. No κ improvement or all-stage feasibility claim is made here.

Independent complete review on 2026-09-29 checked the true-cap normalization, all-spin evaluation estimate, restriction and nesting identities, physical prefix signs, seed-residual compatibility including the polar vacuum, exact energy balance, bound (21a), and the fresh-source scale. A separate derivation checked the common cap frame and accumulated square-sum bound. The companion [reserve calculation](reserve.md) was independently cross-reviewed in the opposite direction; its weighted metric strengthens the fresh-source conclusion without estimating the new-constraint injections.

## Fixed pure domain

Write λ = 2π, σ = λs with 0 < s < 1, and H ≥ b. Use all integer spins on the pure tail

\[
\Omega_H=\{(E,J):J\in\mathbb Z,\ E>\max(H,|J|)\},
\qquad
\mathcal H_H=L^2(\Omega_H,dE\,d\#J;\mathbb R).
\tag{1}
\]

Endpoint sets have zero density measure. Atomic prefix measures are treated separately. At a larger cutoff K, physical restriction is the contraction

\[
R_{K,H}f=f|_{\Omega_K},\qquad
\|R_{K,H}f\|_2^2
=\|f\|_2^2-\|f\|_{L^2(\Omega_H\setminus\Omega_K)}^2.
\tag{2}
\]

For each mixed full-crossing derivative at i, split its feature into real and imaginary parts. Each resulting real feature is e^(−λE) times a polynomial in E and J. The polynomial degree in E is at most the derivative's total order. Include the actual thermal feature g_s(E,J) = e^(−σE). These are L² functions on Ω_H: purity bounds |J| by E, only O(E+1) spins occur at a fixed energy, and the exponential absorbs every fixed polynomial.

Let V_(H,d) be the finite-dimensional span of these restricted features through total order d, together with g_s. Let P_(H,d) be its orthogonal projection and Q_(H,d) = I−P_(H,d). Dependent crossing rows cause no difficulty.

Two exact geometric facts hold:

\[
V_{H,d}\subset V_{H,D}\quad(d\le D),\qquad
R_{K,H}V_{H,d}\subset V_{K,d}\quad(K\ge H).
\tag{3}
\]

The first is nesting of the actual observable lists. The second follows because the same global feature functions are merely restricted to a smaller domain. In particular, for K ≥ H and D ≥ d,

\[
\boxed{
P_{K,D}R_{K,H}P_{H,d}=R_{K,H}P_{H,d},\qquad
Q_{K,D}R_{K,H}Q_{H,d}=Q_{K,D}R_{K,H}.}
\tag{4}
\]

These statements would generally fail if one enlarged a finite spin set by zero embedding: an old row would acquire additional components in the new spins. The all-spin domain (1) avoids that change of ambient problem. A projection here can populate infinitely many spin sectors; positivity requires a reserve on those sectors, or a suitable pointwise envelope.

## Common cap coordinate

The stability of the common metric is explicit. In one spin sector set u = E−max(H,|J|), and use the orthonormal functions

\[
\phi_k(u)=\sqrt{2\lambda}e^{-\lambda u}L_k(2\lambda u),\qquad
r={\lambda-\sigma\over\lambda+\sigma},\quad q=-r.
\tag{5}
\]

The true cap representer g(u) = e^(−σu) has coefficients

\[
\langle g,\phi_k\rangle={\sqrt{2\lambda}\over\lambda+\sigma}q^k,
\qquad
\left\|g-\sum_{k=0}^d\langle g,\phi_k\rangle\phi_k\right\|_2^2
={r^{2(d+1)}\over2\sigma}.
\tag{6}
\]

These follow by integrating the Laguerre generating function. The geometric expansion converges to g in L²; its pointwise generating function identifies the limit. Define the normalized remaining cap direction by

\[
\psi_d=\sqrt{1-r^2}\sum_{l\ge0}q^l\phi_{d+1+l}.
\tag{7}
\]

Then φ_0,...,φ_d,ψ_d are an orthonormal basis of

\[
W_d=\operatorname{span}\{e^{-\lambda u}p(u):\deg p\le d\}
+\operatorname{span}\{e^{-\sigma u}\}.
\]

Unlike the span obtained by keeping just the single mode φ_(d+1), these spaces are genuinely nested as d increases. An equivalent output-coordinate representation is

\[
f(u)=\sqrt{2\lambda}\left[
\sum_{k=0}^d c_k\phi_k(u)
+(1-r^2)c_*\sum_{l\ge0}q^l\phi_{d+1+l}(u)\right],
\]

\[
\|f\|_2^2=2\lambda\left(\sum_{k=0}^d|c_k|^2+(1-r^2)|c_*|^2\right).
\tag{8}
\]

Its primary moments through degree d and cap value equal those of the former single-mode representation with top coefficient c_*. To embed it at degree D ≥ d, retain c_0,...,c_d and set

\[
c'_k=(1-r^2)c_*q^{k-d-1}\quad(d<k\le D),\qquad
c'_* =q^{D-d}c_*.
\tag{9}
\]

This preserves the physical function exactly and is an isometry for (8). The embeddings compose. Thus increasing the polynomial degree alone need not create a cap-mode reweighting loss.

The Laguerre estimate |exp(−x/2)L_k(x)| ≤ 1, proved in the frame, gives

\[
|\phi_k(u)|\le\sqrt{2\lambda},\qquad
|\psi_d(u)|\le\sqrt{2\lambda/s}.
\]

Consequently every f in W_d obeys

\[
\boxed{\|f\|_\infty
\le\sqrt{2\lambda(d+1+s^{-1})}\,\|f\|_2.}
\tag{10}
\]

At u = 0 the exact squared evaluation norm is 2λ(d+1)+2σ, since ψ_d(0) = sqrt(2σ). Every actual crossing representer in V_(H,d), restricted to one spin, lies in the corresponding W_d. Applying (10) in that sector and then using the global norm yields the uniform all-spin bound

\[
\boxed{\sup_{(E,J)\in\Omega_H}|f(E,J)|
\le\sqrt{2\lambda(d+1+s^{-1})}\,\|f\|_{\mathcal H_H}
\quad(f\in V_{H,d}).}
\tag{11}
\]

No normalization of a separate cap mode in each spin is assumed for V; the larger direct-sum spaces W_d are used only to prove this bound.

## Explicit source representative

For a finite signed source ξ supported at E ≤ H, its crossing and cap outputs have a concrete L² representative. Work separately in each of its finitely many spins. An atom at e = H−v, v ≥ 0, has the following orthonormal coefficients in the basis (5)–(7):

\[
A_k(v)=\sqrt{2\lambda}e^{\lambda v}L_k(-2\lambda v)
\quad(0\le k\le d),\qquad
B_d(v)=\sqrt{2\lambda(1-r^2)}e^{\lambda v}b_d(2\lambda v).
\tag{12}
\]

Here b_d is the exact cap-remainder coefficient from the frame. Orthogonality matches all e^(−λE)p(E), deg(p) ≤ d. Equation (6) and the generating-function remainder match e^(−σE) exactly. The factor r^(d+1) in the cap mismatch cancels the same factor in the cap representer's norm; there is no inverse exponential in d.

Integrate (12) against ξ to define the explicit representative L_(H,d)ξ. Then P_(H,d)L_(H,d)ξ is the unique minimum-L² representative of ξ's actual crossing and cap outputs. It does not require an assumed inverse bound. The finite coefficient formulas and the orthogonal projection define it even when some crossing rows are dependent.

If ξ is supported in a shell (H−ℓ,H] and each of its S spin sectors has cumulative discrepancy at most q_0, the coefficientwise derivative bounds and integration by parts from the frame give

\[
\boxed{\|L_{H,d}\xi\|_2
\le q_0\sqrt{2\lambda S(d+2)}\,
e^{\lambda\ell}L_{d+1}(-2\lambda\ell).}
\tag{13}
\]

Each ordinary coefficient in (12) is bounded by q_0 sqrt(2λ) exp(λℓ)L_(d+1)(−2λℓ); the cap coefficient has the same bound because sqrt(1−r²) ≤ 1 and b_d has the required derivative majorant. Sum their squares. Endpoint fractional mass is included by the cumulative integration-by-parts formula.

Projection contracts (13). Combining it with (11) gives the all-spin density bound

\[
\boxed{\|P_{H,d}L_{H,d}\xi\|_\infty
\le 2\lambda q_0\sqrt{S(d+2)(d+1+s^{-1})}
e^{\lambda\ell}L_{d+1}(-2\lambda\ell).}
\tag{14}
\]

The projected density can occupy spins absent from ξ, but its global L² norm and uniform amplitude are bounded as stated.

## Actual freezing policy

Fix a positive real reference primary measure μ_* on E ≥ max(b,|J|), with integer spin and finite P_(μ_*)(s). It need not satisfy modular crossing. Let R_(\*,d) denote its actual vacuum-plus-primary residual derivatives through order d. In the crossing-and-cap output vector append a zero thermal component to this residual. For a prefix source F, the required tail output is therefore

\[
Y_d(F)=B_dF+(R_{*,d},0),
\tag{14a}
\]

where B_d integrates the global crossing and cap features. If the reference is exactly modular, the extra term vanishes. For a reference known to satisfy only finitely many derivatives, its unchecked higher residuals remain in this term.

These target vectors have an L² representative on Ω_H. To check compatibility, a linear relation among the restricted Riesz rows vanishes, separately in each integer spin, as an exponential polynomial on the open interval E > max(H,|J|). Analyticity extends the relation to all real E in that sector. Independence of exp(−σE) from exp(−λE) times polynomials also makes its cap coefficient zero. The relation consequently annihilates the seed's primary contribution and the vacuum contribution. The latter is the finite signed feature combination (E,J) = (−a,0), (1−a,1), (1−a,−1), (2−a,0), with coefficients 1, −1, −1, 1. Thus the seed residual satisfies every row relation. Finite-dimensional linear algebra gives a unique minimum-L² representative a_(H,d) in V_(H,d) of (R_(\*,d),0). No small norm for it is asserted.

The algebra below is conditional on this reference and on positivity of the candidates; it does not construct them. Let H_n increase and d_n be nondecreasing. At stage n write

\[
\mu_n=\mu_*+F_n-t_n(E,J)\,dE,
\qquad
\operatorname{supp}F_n\subset\{E\le H_n\},\quad
t_n\in V_{H_n,d_n}.
\tag{15}
\]

Here F_n is the actual frozen integer prefix minus the reference prefix, and t_n is the minimum-L² representative of Y_(d_n)(F_n). Thus μ_n has the reference cap and satisfies the stated crossing derivatives through d_n. The prefix retains the gap pin when rounding starts above it. A bound such as (11) is only a sufficient positivity test against the reference tail; no positivity is inferred from Hilbert projection alone.

Let

\[
A_n=\Omega_{H_{n-1}}\setminus\Omega_{H_n},\qquad
\bar t_n=R_{H_n,H_{n-1}}t_{n-1}.
\]

Round the current shell μ_*−t_(n−1)dE on A_n. Let ξ_n denote rounded shell minus current shell. The exact prefix update is

\[
\boxed{F_n=F_{n-1}-t_{n-1}1_{A_n}\,dE+\xi_n.}
\tag{16}
\]

The removed part of the old correction is frozen into the prefix. Omitting this term would instead model relocation of the entire old correction and count an additional boundary cost which the actual policy does not incur.

Within H_(H_n), write P_n^- = P_(H_n,d_(n−1)), P_n = P_(H_n,d_n), and define

\[
\ell_n=P_n^-L_{H_n,d_{n-1}}\xi_n,
\qquad
g_n=(P_n-P_n^-)\left[L_{H_n,d_n}F_n+a_{H_n,d_n}\right].
\tag{17}
\]

The term ℓ_n responds to the fresh rounding in the old rows. The term g_n is the actual new-row component; it includes the reference's unchecked residual as well as the current frozen source. Neither contribution is presumed small.

Then the minimum-norm policy has the exact recursion

\[
\boxed{t_n=\bar t_n+\ell_n+g_n,\qquad
g_n\perp V_{H_n,d_{n-1}}.}
\tag{18}
\]

**Proof.** Restriction invariance (3) puts bar(t_n) in the old-row space V_(H_n,d_(n−1)). The old equations at stage n−1 say that t_(n−1) has outputs B_(d_(n−1))F_(n−1)+(R_(\*,d_(n−1)),0). Subtracting the removed slice in (16), the old required outputs at the new stage are those of bar(t_n)+ξ_n. The fixed seed residual cancels between those two old-stage identities. Hence the old-row projection of the new minimum-norm solution is bar(t_n)+ℓ_n. The remaining component is precisely g_n by nested projections. ∎

In particular, retaining only ℓ_n and ignoring g_n preserves the old equations but does not in general enforce the new ones.

## Accumulated identity

Restriction composes. Iterating (18) gives

\[
\boxed{t_N=R_{H_N,H_0}t_0+
\sum_{n=1}^N R_{H_N,H_n}(\ell_n+g_n).}
\tag{19}
\]

There is no product of frame inverse bounds or projection norms. All previous terms already belong to the enlarged observable span after restriction, by (3). Nevertheless, restriction can destroy an orthogonality established at an earlier cutoff, so (19) must not be read as a sum of mutually orthogonal vectors at H_N.

There is an exact energy balance at every step:

\[
\boxed{\begin{aligned}
\|t_n\|_2^2={}&\|t_{n-1}\|_2^2
-\|t_{n-1}1_{A_n}\|_2^2\\
&+2\langle\bar t_n,\ell_n\rangle
+\|\ell_n\|_2^2+\|g_n\|_2^2.
\end{aligned}}
\tag{20}
\]

The first loss is the actual energy frozen into the new prefix. The new-row injection is orthogonal to both bar(t_n) and ℓ_n. Summing gives

\[
\boxed{\begin{aligned}
\|t_N\|_2^2+\sum_{n=1}^N\|t_{n-1}1_{A_n}\|_2^2
={}&\|t_0\|_2^2\\
&+\sum_{n=1}^N\left(
2\langle\bar t_n,\ell_n\rangle+\|\ell_n\|_2^2+\|g_n\|_2^2\right).
\end{aligned}}
\tag{21}
\]

At one fixed cutoff without fresh rounding, this reduces to the usual nested-projection Pythagorean law. Along moving cutoffs, (21) keeps the boundary loss explicitly instead of incorrectly carrying over old orthogonality.

A useful accumulated bound depends on the sum of squared injections, rather than the sum of their norms:

\[
\boxed{\|t_N\|_2\le
\sum_{n=1}^N\|\ell_n\|_2
+\left(\|t_0\|_2^2+\sum_{n=1}^N\|g_n\|_2^2\right)^{1/2}.}
\tag{21a}
\]

Indeed (20) implies E_n ≤ (sqrt(E_(n−1))+a_n)²+b_n², where a_n = ||ℓ_n||_2 and b_n = ||g_n||_2. Induct on n using sqrt((A+sqrt(V))²+b²) ≤ A+sqrt(V+b²), for A,V,b ≥ 0. This proves (21a) without pretending that the restricted injections remain mutually orthogonal.

The source determining each injection also has the exact expansion

\[
\boxed{F_n=F_0+\sum_{j=1}^n\xi_j
-\sum_{j=1}^n t_{j-1}1_{A_j}\,dE.}
\tag{22}
\]

Equations (14a), (17), and (22) determine every inherited error from the actual prefix, reference residual, and earlier correction. The shell corrections in the last sum may cancel part of the older source contributions. Discarding them and transporting every ξ_j independently loses the defining feedback of the policy. Setting R_(\*,d) to zero merely because the reference passes older finite jets would likewise remove a genuine part of the new injection.

## Fresh-source scale

Assume, for this estimate only,

\[
0<h_-\le H_n-H_{n-1}\le h_+<\infty,\qquad
d_n\le\nu H_n+C_0,\qquad |D_{n,J}|\le q_0,
\tag{23}
\]

with constants independent of n. There are at most S_n ≤ 2 floor(H_n)+1 affected spins. By (13), projection contraction, and L_k(−x) ≤ exp(2 sqrt(kx)),

\[
\|\ell_n\|_2
\le q_0\sqrt{2\lambda S_n(d_{n-1}+2)}
e^{\lambda h_+}
\exp\left(2\sqrt{2\lambda(d_{n-1}+1)h_+}\right).
\tag{24}
\]

The number of steps is O(H_N), so their total restricted contribution obeys

\[
\boxed{\left\|\sum_{n=1}^N R_{H_N,H_n}\ell_n\right\|_2
\le \operatorname{poly}(H_N)
\exp\left(2\sqrt{2\lambda\nu h_+}\sqrt{H_N}\right).}
\tag{25}
\]

The polynomial has fixed degree and constants determined by (23); no additional exponential arises from the number of projections. The same bound, with one further polynomial factor, controls the pointwise density by (11). Hence a uniform tail reserve A exp(c sqrt(H_N)) dominates this fresh-source contribution for sufficiently large H_N if

\[
\boxed{c>2\sqrt{2\lambda\nu h_+}.}
\tag{26}
\]

If step sizes have no positive lower bound, replace that assumption by an explicit polynomial bound on the number of stages below H. An upper bound on step size alone does not justify (25).

For any f in H_H, Cauchy–Schwarz gives the thermal variation estimate

\[
\boxed{\int_{\Omega_H}e^{-\sigma E}|f|\,dE\,d\#J
\le\|f\|_2\left[{1\over2\sigma}
\sum_{J\in\mathbb Z}e^{-2\sigma\max(H,|J|)}\right]^{1/2}.}
\tag{27}
\]

The bracket is O((H+1)exp(−2σH)), with an elementary geometric spin sum. Thus a Cardy-scale coefficient bound also has a thermally small cost on the full pure tail. Neither (25) nor (27) bounds the inherited sum of g_n.

## Scope of collapse

The common physical cap frame resolves degree-embedding losses, and (4), (18), and (19) show exactly which projection products disappear. They do not make frozen-prefix errors disappear. An old source below H remains in F_n even though its physical density cannot be obtained by restricting a tail function. Its new observable content is represented in g_n.

For comparison, a fixed nonzero output represented beyond a growing cutoff is a different problem. Its minimum L² norm can grow exponentially; a change of coefficient metric cannot make that physical cost uniformly small. The present recursion instead freezes the removed correction into the prefix and updates the required output vector according to (16).

The outstanding quantitative object is therefore the sequence of actual injections (17), together with positivity of μ_*−t_n on every pure spin sector. Bounding those injections by the latest shell width alone is unjustified. A proof controlling their sum or the exact energy balance (21) could complete a global iteration; the current theorem supplies its algebra and the fresh-source estimate, without asserting such control.
