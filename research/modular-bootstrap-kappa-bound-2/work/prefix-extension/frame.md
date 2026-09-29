# Explicit reservoir frame for finite crossing

## Status

This note gives a quantitative, residual-specific correction theorem for a positive real tail. Its constants come from the actual exponential and integer-spin structure of modular crossing, with no assumed bound for an inverse operator. A density reserve on finitely many spin sectors supplies a finite zonotope with a certified interior radius. The thermal coordinate is included, so the correction can preserve a thermal cap exactly.

For a reserve beginning at energy H, a window of length O(N) accommodates N radial sample heights. An odd angular Fourier grid of size M uses M integer-spin sectors. The conditioning cost is at most C^N, independent of M apart from explicit polynomial factors. If the reserve density is at least A exp(c sqrt(H)), the result permits N of order sqrt(H), M of order H, and a shell extension of order sqrt(H), subject to an explicit tradeoff between their constants. This is O(H^(3/2)) real crossing constraints.

The reserve hypothesis is substantive. The theorem does not construct a compatible sequence of real tails, control a newly introduced sample residual, or prove all-stage feasibility. In particular, an error created far below H is exponentially amplified in the coordinates used here. The note neither improves the proven κ interval nor asserts that a finite-stage frame closes the existence problem.

The construction uses the [integer-prefix hierarchy](../transport-lift/prefix-reduction.md) and the same shifted energy E = E-hat as the [problem](../../input/problem.md).

An independent agent reviewed the complete proof on 2026-09-29. The review checked the real DFT normalization, the packet inverse estimate, exact cap restoration, shell endpoint discrepancy, and growth tradeoff. It requested explicit positivity of the density constants and uniform hypotheses for the two-spin asymptotic statement; those qualifications are included below.

## Feature and coordinate

Fix 0 < s < v_- < v_+ < sqrt(3)/2. Let M = 2Q+1 be odd, and choose N distinct heights v_k in [v_-,v_+]. Use

\[
x_j={j\over M},\qquad
w_{jk}=x_j+iv_k,\qquad z_{jk}=-1/w_{jk},
\qquad -Q\le j\le Q,\quad1\le k\le N.
\tag{1}
\]

Every w and z has height greater than s. Also |w| < 1, so the inverted term in k_z decays more slowly in E than the direct term. Put

\[
\begin{aligned}
\beta_0&=2\pi s,& \beta_k&=2\pi v_k,\\
\alpha_{jk}&={\beta_k\over x_j^2+v_k^2},&
\gamma_{jk}&=\alpha_{jk}-\beta_k>0,\\
a_{jk}&=(x_j^2+v_k^2)^{-1/2},&
\vartheta_{jk}&=2\pi\operatorname{Re}z_{jk}.
\end{aligned}
\tag{2}
\]

For a signed real measure ξ, its crossing contribution is

\[
\int k_z(E,J)\,d\xi,
\qquad
k_z(E,J)=\sqrt{\operatorname{Im}z}\,
e^{-2\pi\operatorname{Im}zE+2\pi i\operatorname{Re}zJ}
-\sqrt{\operatorname{Im}(-1/z)}\,
e^{-2\pi\operatorname{Im}(-1/z)E+2\pi i\operatorname{Re}(-1/z)J}.
\tag{3}
\]

The fixed vacuum cancels when comparing two measures. Normalize the thermal coordinate by e^(β_0 H), and the (j,k) crossing coordinate by −e^(β_k H)/sqrt(v_k). At E = H+u the resulting feature is

\[
\begin{aligned}
F_{H,0}(u,J)&=e^{-\beta_0u},\\
F_{H,jk}(u,J)&=
e^{-\beta_ku}e^{2\pi i jJ/M}
-a_{jk}e^{-\gamma_{jk}H}
e^{-\alpha_{jk}u}e^{i\vartheta_{jk}J}.
\end{aligned}
\tag{4}
\]

This normalization is essential. The unscaled reserve has exponentially different widths in different sample directions. Comparing its smallest Euclidean width with an unscaled rounding norm would introduce an artificial factor exp((β_max−β_min)H).

For every real measure, the j and −j crossing coordinates are complex conjugates; the j=0 coordinate is real. Let Y be this real vector space, augmented by the real thermal coordinate. Its dimension and norm are

\[
\dim_{\mathbb R}Y=MN+1,
\qquad
\|r\|_Y^2=r_0^2+\sum_{k=1}^N\sum_{j=-Q}^Q|r_{jk}|^2.
\tag{5}
\]

Thus a positive j contributes sqrt(2) times its real and imaginary parts in an orthonormal real coordinate system. The odd value of M matters: there is no unpaired Nyquist sample at x=−1/2 whose exact direct term could have a nonzero imaginary part.

The following constants are uniform in M, N, and H:

\[
\begin{aligned}
\Lambda&=2\pi v_+,&
r_+^2&={1\over4}+v_+^2<1,\\
A&={1\over v_-},&
\Gamma&={\Lambda\over v_-^2},&
\gamma_*&=2\pi v_-\left({1\over r_+^2}-1\right)>0.
\end{aligned}
\tag{6}
\]

They give β_k ≤ Λ, a_jk ≤ A, α_jk ≤ Γ, and γ_jk ≥ γ_*.

## Packet Vandermonde bound

Set m = N+1. Choose δ > 0 and disjoint consecutive packets

\[
I_\ell=[\ell\delta,(\ell+1)\delta],\quad
0\le\ell\le N,\qquad L=m\delta.
\tag{7}
\]

Endpoints have zero Lebesgue mass and may be assigned to either adjacent packet. The matrix of integrated radial exponentials is

\[
W_{k\ell}=\int_{I_\ell}e^{-\beta_ku}\,du
=f_k t_k^\ell,
\qquad
f_k={1-e^{-\beta_k\delta}\over\beta_k},\quad
t_k=e^{-\beta_k\delta},\quad0\le k,\ell\le N.
\tag{8}
\]

All β_k are positive and distinct. Define the finite explicit quantity

\[
K_N=\max_{0\le k\le N}
{\prod_{r\ne k}(1+t_r)\over
\prod_{r\ne k}|t_k-t_r|},
\qquad
f_*={1-e^{-\Lambda\delta}\over\Lambda}.
\tag{9}
\]

Then

\[
\boxed{\sigma_{\min}(W)\ge
w_N:={f_*\over\sqrt{N+1}\,K_N}>0.}
\tag{10}
\]

Here σ_min is the smallest singular value, and β_0 < β_k ≤ Λ ensures f_k ≥ f_*.

**Proof.** Write W = diag(f_k)V, where V_kℓ = t_k^ℓ. The kth column of V^(-1) is the coefficient vector of the Lagrange polynomial

\[
\ell_k(t)={\prod_{r\ne k}(t-t_r)\over
\prod_{r\ne k}(t_k-t_r)}.
\]

Because every t_r is positive, its coefficient absolute values sum to the ratio in (9). Its Euclidean coefficient norm is no greater than that sum. Consequently

\[
\|V^{-1}\|_2\le\|V^{-1}\|_{\mathrm F}
\le\sqrt{N+1}\,K_N.
\]

Combining this with f_k ≥ f_* proves (10). This uses a fully specified inverse formula, not a qualitative independence claim. ∎

Suppose the sorted rates β_0,...,β_N have adjacent spacing at least d_*/N, where d_* > 0 does not depend on N. The mean value theorem gives

\[
|t_k-t_r|\ge
\delta e^{-\Lambda\delta}{d_*\over N}|k-r|.
\]

Thus, after sorting the rates,

\[
K_N\le
{\left(2e^{\Lambda\delta}N/(\delta d_*)\right)^N
\over \lfloor N/2\rfloor!\,\lceil N/2\rceil!}
\le C^N,
\qquad
C={4e\,e^{\Lambda\delta}\over\delta d_*}.
\tag{11}
\]

The second inequality uses floor(N/2)! ceil(N/2)! = N!/binom(N,floor(N/2)) ≥ (N/(2e))^N. In particular, δ = 1/Λ gives

\[
C={4e^2\Lambda\over d_*},\qquad
f_*={1-e^{-1}\over\Lambda},\qquad
w_N\ge {f_* C^{-N}\over\sqrt{N+1}}.
\tag{12}
\]

Such a spacing is available throughout a fixed radial interval: for v_k = v_- + k(v_+−v_-)/(N+1), take

\[
d_*=\min\left(2\pi(v_--s),\ \pi(v_+-v_-)\right).
\tag{13}
\]

The length L = (N+1)δ grows linearly with N. If L were held fixed instead, δ = L/(N+1), and the same proof would give log(K_N) = O(N log N). Allowing the reserve window to grow improves this conditioning cost to O(N).

## Angular frame

Use the M integer spins J = −Q,...,Q. Let A_H be the real matrix with values in Y whose column indexed by (J,ℓ) is

\[
\int_{I_\ell}F_H(u,J)\,du.
\tag{14}
\]

It has MN+1 rows and M(N+1) columns. Let A_infinity denote the matrix obtained by removing the second term in (4). Then

\[
\boxed{\sigma_{\min}(A_\infty)\ge\sqrt M\,w_N.}
\tag{15}
\]

**Proof.** On each radial grid apply the unitary discrete Fourier transform

\[
\widehat r_{k,J}={1\over\sqrt M}
\sum_{j=-Q}^Q r_{jk}e^{-2\pi i jJ/M}.
\tag{16}
\]

Conjugate symmetry makes each transformed coordinate real. The transform preserves the norm in (5), and sends the dominant feature for spin J to sqrt(M)e^(−β_k u) in the Jth transformed coordinate, zero in the other spin coordinates. Its thermal coordinate remains e^(−β_0 u).

For a dual vector (ξ_0, ξ_kJ), the packet output in spin sector J is therefore W^T applied to

\[
(\xi_0,\sqrt M\,\xi_{1J},\ldots,\sqrt M\,\xi_{NJ}).
\]

The squared norms of these coefficient vectors, summed over all M spins, equal M||ξ||_Y^2. Equation (10) now gives ||A_infinity^T ξ||_2^2 ≥ M w_N^2 ||ξ||_Y^2, which is (15). ∎

The actual direct-term perturbation has the explicit bound

\[
\|A_H-A_\infty\|_2\le\|A_H-A_\infty\|_{\mathrm F}
\le e_H:=\delta A M\sqrt{N(N+1)}e^{-\gamma_*H}.
\tag{17}
\]

Indeed, each column has MN complex entries of modulus at most δ A exp(−γ_* H), interpreted with exactly the real norm (5), and zero thermal entry. There are M(N+1) columns. The Frobenius estimate gives (17). It follows directly from the triangle inequality for A_H^T that

\[
\boxed{\sigma_{\min}(A_H)\ge
\eta_H:=\sqrt M\,w_N-e_H.}
\tag{18}
\]

No numerical singular-value calculation is needed to establish positivity of this lower bound. Actual interval arithmetic on (14) can improve it if desired.

## Reserve correction theorem

Let μ be a positive real measure on the pure support E ≥ max(b,|J|), with finite thermal transform at s. Suppose

\[
H>\max(b,Q),\qquad
\mu|_{\{J\}}\ge \rho_H\,1_{(H,H+L)}(E)\,dE
\quad\text{for every }-Q\le J\le Q,
\tag{19}
\]

where ρ_H > 0. Assume η_H > 0. For every prescribed change r in the normalized thermal and crossing coordinates with

\[
\boxed{\|r\|_Y\le\rho_H\eta_H,}
\tag{20}
\]

there is a positive real measure ν, equal to μ outside these reserve packets, which realizes that change exactly.

**Proof.** By (18), A_H has full row rank. Take

\[
c=A_H^T(A_HA_H^T)^{-1}r,
\qquad \|c\|_2\le\|r\|_Y/\eta_H\le\rho_H.
\]

Add constant density c_Jℓ on packet H+I_ℓ in spin J. Since |c_Jℓ| ≤ ||c||_2 ≤ ρ_H, (19) proves positivity. Definition (14) gives the desired coordinate change. The correction is finite and compactly supported, so it preserves every thermal convergence property possessed by μ. Purity follows from H > Q. ∎

If ||r||_Y ≤ ρ_H η_H/2, the corrected measure retains at least half the reserved density in every packet. A sequence of such statements still requires control of the total density used; a half-reserve conclusion at one step is not an infinite-stage argument.

In particular, a desired thermal-coordinate change of zero leaves P_μ(s) exactly unchanged. More generally, if r cancels the thermal change produced by a preceding rounding, the combined operation restores the original thermal value. The same observation applies to all chosen crossing coordinates, including their fixed vacuum contribution.

## Integer shell extension

Suppose μ has an integer prefix through energy H−ℓ, where 0 ≤ ℓ < H−b, and satisfies the reserve hypothesis (19) above H. Round only its real shell (H−ℓ,H], separately in each spin sector, by either the cumulative floor rule or the cumulative nearest rule of [prefix reduction](../transport-lift/prefix-reduction.md). Write q_r = 1 or 1/2, respectively. The new shell is integer, positive, pure, and leaves the existing exact-gap atom unchanged.

Let Δ be rounded shell minus original shell. For a fixed spin, its cumulative discrepancy is bounded by q_r, vanishes below max(H−ℓ,|J|), and is constant above H. Integration by parts on the entire half-line therefore gives, for every λ > 0,

\[
\left|\int e^{-\lambda E}\,d\Delta_J(E)\right|
\le q_r e^{-\lambda\max(H-\ell,|J|)}.
\tag{21}
\]

No integer shell mass is assumed: the constant cumulative discrepancy above H automatically accounts for the final fractional mass. Only spins |J| ≤ H can occur in the shell. With B_H = 2 floor(H)+1, the normalized changes obey

\[
\begin{aligned}
|r_0|&\le q_r B_H e^{\beta_0\ell},\\
|r_{jk}|&\le q_r B_H
\left(e^{\beta_k\ell}
+a_{jk}e^{-\gamma_{jk}H}e^{\alpha_{jk}\ell}\right).
\end{aligned}
\tag{22}
\]

Hence

\[
\boxed{\|r\|_Y\le\mathcal E(H,\ell,M,N):=
q_r B_H\sqrt{1+MN}
\left(e^{\Lambda\ell}+A e^{-\gamma_*H+\Gamma\ell}\right).}
\tag{23}
\]

If the fully explicit inequality

\[
\boxed{\mathcal E(H,\ell,M,N)\le\rho_H\eta_H}
\tag{24}
\]

holds, the reserve theorem cancels all these changes. The result is a positive measure with an integer prefix through H, exactly the same thermal transform at s, and exactly the same crossing values at all MN samples as before the shell was rounded. The correction is supported above H, so it does not undo integerization of the new prefix.

This is a sufficient prefix-extension lemma with a genuine residual and an explicit reservoir. If a different prefix modification or an old nonzero crossing residual is present, its normalized coordinate vector must be included in r before applying (20). It cannot be omitted from (24).

## Scale with energy

Keep s, v_-, v_+, δ, and d_* fixed, and assume the radial spacing used in (11). Suppose along the intended stages

\[
\rho_H\ge A_\rho e^{c\sqrt H},\quad
N\le\nu\sqrt H,\quad
\ell\le\lambda\sqrt H,\quad
1\le M\le 2\theta H+1,
\quad0<\theta<1,
\tag{25}
\]

with M odd, A_ρ > 0, c > 0, ν > 0, λ ≥ 0, and all constants independent of H. The reserve must cover every selected spin, including |J| of order H if M is chosen of order H. A lower bound for only finitely many fixed spins does not imply this hypothesis.

Then (24) holds for all sufficiently large H whenever

\[
\boxed{\nu\log C+\Lambda\lambda<c.}
\tag{26}
\]

To check this, first use (10)–(11) and (17) to see that e_H/(sqrt(M)w_N) is at most a polynomial in H times exp(−γ_*H+ν log(C)sqrt(H)), which tends to zero. Thus η_H ≥ sqrt(M) f_* C^(−N)/(2sqrt(N+1)) eventually. Dividing (23) by ρ_H times this lower bound cancels the angular sqrt(M) factor and leaves at most a polynomial in H times

\[
\exp\left((\nu\log C+\Lambda\lambda-c)\sqrt H\right)
\left(1+A e^{-\gamma_*H+(\Gamma-\Lambda)\lambda\sqrt H}\right),
\]

which tends to zero by (26). This proves the assertion, including exact restoration of the thermal coordinate.

For example, the fixed geometry

\[
s={1\over4},\quad v_-={1\over2},\quad v_+={5\over8},\quad
\delta={4\over5\pi},\quad d_*={\pi\over8}
\]

allows

\[
\Lambda={5\pi\over4},\quad
C=40e^2,\quad A=2,\quad
\Gamma=5\pi,\quad\gamma_*={23\pi\over41}.
\tag{27}
\]

Consequently the concrete sufficient tradeoff is ν log(40e²)+(5π/4)λ < c. With M of order H and N of order sqrt(H), the dimension MN+1 is of order H^(3/2), while the reserve window length L is of order sqrt(H). These counts are finite-stage consequences under (19) and (25), not a density theorem for an exact modular tail.

## Two-spin variant

A less demanding reserve is possible when only spin 0 and spin 1 have a proven density lower bound. Choose n samples z_i outside the unit circle, with distinct β_i = 2π Im(−1/z_i) > β_0 and phases θ_i = 2π Re(−1/z_i) satisfying sin(θ_i) ≠ 0. Write

\[
\vartheta_*=1-\max_i|\cos\theta_i|>0.
\]

Use the n+1 packet matrix W from (8), choosing Λ as an upper bound for every rate in this variant, and a real data space of dimension 2n+1, with both parts of each crossing coordinate and the thermal coordinate. After the same row normalization, the dominant dual coefficients on the two spins are

\[
(\xi_0,A_1,\ldots,A_n),\qquad
(\xi_0,A_1\cos\theta_1+B_1\sin\theta_1,\ldots,
A_n\cos\theta_n+B_n\sin\theta_n).
\]

For each pair (A_i,B_i), the sum of squared coefficients has least eigenvalue 1−|cos(θ_i)|; the thermal coefficient is duplicated. Therefore

\[
\sigma_{\min}(A_\infty)\ge\sqrt{\vartheta_*}\,w_n.
\tag{28}
\]

If the direct-term amplitude ratio is at most A and exponent gap at least γ_*, its packet perturbation norm is at most δ A sqrt(2n(n+1)) exp(−γ_* H). Replacing η_H by

\[
\sqrt{\vartheta_*}\,w_n
-\delta A\sqrt{2n(n+1)}e^{-\gamma_*H}
\tag{29}
\]

gives the same reserve theorem. If the rates additionally satisfy the adjacent-spacing bound of (11), fixed-window packets yield n log n in the conditioning exponent, whereas a window of length (n+1)δ yields n log C. To infer n of order sqrt(H) under density exp(c sqrt(H)), one must also have uniform bounds Λ < infinity, A < infinity, γ_* > 0, and ϑ_* ≥ ϑ_0 > 0 as n grows, and the shell-width tradeoff corresponding to (26). Mere distinctness of the rates and nonvanishing of each sine are not enough for that asymptotic claim. Under these quantitative hypotheses the variant asks for a uniform reserve in only two fixed spin sectors.

## Remaining issue

The estimate repairs the specific error caused by rounding a nearby shell while retaining a chosen finite sample set. It does not say that an arbitrary feasible prefix has a reservoir satisfying (19), or that the reserve remains positive after infinitely many corrections. When a stage adds new sample points, the previous real tail can have an uncontrolled residual at those points. Canceling that residual may cost far more than the shell bound (23).

Likewise, for an error generated at an energy H_0 far below the new reserve, row normalization contributes exp(β_k(H−H_0)). The density exp(c sqrt(H)) does not dominate exp(β_k(H−H_0)) when H−H_0 is of order H. Moving the correction to arbitrarily high energy therefore does not by itself make a fixed low-energy discrepancy repairable.

An all-stage construction must supply compatible reserves and a residual envelope for newly introduced constraints, or another mechanism that avoids accumulating such low-energy discrepancies. Equations (20), (24), and (26) specify quantitative obligations for that missing step.
