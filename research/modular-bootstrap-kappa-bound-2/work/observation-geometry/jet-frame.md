# Laguerre lift of a shell discrepancy

## Status

A signed discrepancy from rounding a bounded energy shell has an explicit correction above that shell which reproduces all primary mixed derivatives through a prescribed order at the self-dual point and exactly reproduces one thermal value. Consequently it restores the corresponding full crossing derivatives and the thermal cap. The correction uses the actual physical exponential features and an explicit Laguerre kernel, rather than a bound assumed for a matrix inverse.

For a shell of fixed width ℓ, the required density reserve per spin is bounded by a polynomial in the derivative order d times exp(2 sqrt(4πdℓ)). Thus a reserve exp(c sqrt(H)) can support derivative order proportional to the cutoff H. This is better than applying a generic sampled inverse to the same shell residual. The reserve must extend throughout the tail, or dominate the explicit decaying envelope below; a finite-band reserve alone is insufficient for this particular kernel.

The finite construction does not supply an all-stage spectrum. Matching all primary derivatives to a fixed noninteger seed under one cap would contradict integer compactness. A finite orthogonal projection, described below, preserves only crossing derivatives and the cap while allowing primary-transform drift. Errors at newly introduced derivatives still require control. An exact off-center transform formula records that obligation.

Throughout, energy is the shifted energy E = E-hat from the [problem](../../input/problem.md). No parity condition is imposed. This note concerns signed corrections to positive real tails; integer multiplicities are imposed only on the protected prefix, as in [prefix reduction](../transport-lift/prefix-reduction.md).

The complete proof received independent review on 2026-09-29, including the cap coefficient, cumulative endpoint term, full mixed derivatives, projection bound, and the derivative majorant for the off-center error. A separate derivation checked the kernel and its cap correction. The lower-prefix integrality and initial thermal convergence assumptions are stated explicitly below. A 70-digit numerical quadrature check at d = 4, H = 3, ℓ = 1/8, s = 1/4 reproduced the polynomial moments and cap to relative error below 10^(−60), and the off-center identity at t = 0.7 to absolute error below 10^(−60); this diagnostic supplements the proofs and is not an interval certificate.

## Laguerre identity

Write λ = 2π and

\[
L_n(x)=\sum_{j=0}^n\binom nj{(-x)^j\over j!},\qquad
L_n^{(1)}(x)=\sum_{k=0}^n L_k(x).
\tag{1}
\]

The generating function and orthogonality are

\[
\sum_{n\ge0}L_n(x)z^n
={1\over1-z}\exp\left(-{xz\over1-z}\right),
\qquad
\int_0^\infty e^{-x}L_n(x)L_m(x)\,dx=\delta_{nm}.
\tag{2}
\]

The generating function follows by summing the finite coefficient formula in the opposite order for |z| < 1. For orthogonality, use Rodrigues' formula

\[
L_n(x)={e^x\over n!}{d^n\over dx^n}(e^{-x}x^n),
\]

which follows by Leibniz' rule. Integrating by parts n times annihilates a polynomial of degree less than n; with L_n, its nth derivative is (−1)^n and the norm is Γ(n+1)/n! = 1. The boundary terms vanish at zero and infinity.

For the actual thermal crossing kernel, put

\[
t={1+z\over1-z},\qquad |z|<1.
\]

Then the exact identity is

\[
{\sqrt t\,e^{-\lambda tE}-t^{-1/2}e^{-\lambda E/t}
\over\sqrt{1-z^2}}
=2e^{-\lambda E}\sum_{m\ge0}L_{2m+1}(2\lambda E)z^{2m+1}.
\tag{3}
\]

Indeed, after division by sqrt(1−z²), the first term is the generating function in (2) times e^(−λE); inversion t ↦ 1/t sends z ↦ −z. Therefore odd Laguerre moments are exact self-dual thermal crossing derivatives in a nonsingular local coordinate. This is not an approximation valid only at large E. On the imaginary axis the vacuum is the signed combination of energies −a, 1−a, 2−a with coefficients 1, −2, 1, so the same identity also computes its right-hand side.

The following uniform estimate will control densities:

\[
\boxed{|e^{-x/2}L_n(x)|\le1\qquad(x\ge0).}
\tag{4}
\]

Here is a self-contained proof. Give holomorphic polynomials the Gaussian norm

\[
\|f\|^2=\int_{\mathbb C}|f(z)|^2e^{-|z|^2}{d^2z\over\pi}.
\]

The normalized monomial e_n(z) = z^n/sqrt(n!) has norm one. For a real number a, the operator U_a f(z) = exp(−a²/2+az) f(z−a) preserves the norm, by substituting z−a in the Gaussian integral. Expanding the polynomial and exponential, and using the Gaussian monomial integral, gives

\[
\langle e_n,U_ae_n\rangle=e^{-a^2/2}L_n(a^2).
\]

Cauchy–Schwarz proves (4) with x = a². The integrals converge absolutely, so the coefficient extraction is legitimate.

## Kernel with an exact thermal coordinate

Fix a thermal parameter 0 < s < 1 and put

\[
\sigma=\lambda s,\qquad
r={\lambda-\sigma\over\lambda+\sigma}\in(0,1),\qquad q_s=-r.
\tag{5}
\]

For x ≥ 0 define

\[
G_x(q)={1\over1-q}\exp\left({xq\over1-q}\right)
=\sum_{k\ge0}L_k(-x)q^k,
\]

\[
b_d(x;q)={G_x(q)-\sum_{k=0}^dL_k(-x)q^k\over q^{d+1}},
\qquad b_d(x;0)=L_{d+1}(-x),\qquad
b_d(x)=b_d(x;q_s).
\tag{6}
\]

Thus b_d(x;q) is analytic for |q| < 1, including the specified removable value at zero. Let H be the beginning of the reserve and let an atom to be reproduced lie at e = H−v, with 0 ≤ v ≤ ℓ. Define its signed density on E = H+u, u ≥ 0, by

\[
\boxed{
K_{d,v}(u)=2\lambda e^{\lambda v}e^{-\lambda u}
\left[
\sum_{k=0}^d L_k(-2\lambda v)L_k(2\lambda u)
+b_d(2\lambda v)L_{d+1}(2\lambda u)
\right].}
\tag{7}
\]

For every polynomial p of degree at most d,

\[
\int_0^\infty e^{-\lambda(H+u)}p(H+u)K_{d,v}(u)\,du
=e^{-\lambda(H-v)}p(H-v).
\tag{8}
\]

This follows immediately from (2): the first sum is the reproducing kernel for polynomials of degree at most d under e^(−2λu) du, and the last Laguerre mode is orthogonal to all those polynomials.

The last mode also gives

\[
\boxed{\int_0^\infty e^{-\sigma(H+u)}K_{d,v}(u)\,du
=e^{-\sigma(H-v)}.}
\tag{9}
\]

To verify it, integrate the coefficient formula in (1):

\[
\int_0^\infty e^{-(\lambda+\sigma)u}L_k(2\lambda u)\,du
={q_s^k\over\lambda+\sigma}.
\tag{10}
\]

The bracket in (7) therefore contributes G_(2λv)(q_s) by (6). The identity

\[
{2\lambda\over\lambda+\sigma}
e^{\lambda v}G_{2\lambda v}(q_s)=e^{\sigma v}
\]

proves (9). In particular, dividing by the small value q_s^(d+1) in (6) causes no loss in the following density bound: its numerator is the same Taylor remainder.

## Coefficient bound

The cap-restoring coefficient satisfies

\[
0\le b_d(x)\le L_{d+1}(-x)\qquad(x\ge0).
\tag{11}
\]

More precisely, differentiating the generating function gives

\[
G_x^{(m)}(q)=m!(1-q)^{-m-1}
\exp\left({xq\over1-q}\right)
L_m\left(-{x\over1-q}\right).
\]

The integral Taylor remainder at q_s = −r yields

\[
b_d(x)=(d+1)\int_0^1
{(1-t)^d\over(1+rt)^{d+2}}
\exp\left(-{xrt\over1+rt}\right)
L_{d+1}\left(-{x\over1+rt}\right)dt.
\tag{12}
\]

All terms are nonnegative. Every factor except L_(d+1)(−x) is at most one after comparison, and (d+1) times the integral of (1−t)^d is one, proving (11).

An equally useful derivative statement follows from the same formula. As a function of v ≥ 0, the integrand of exp(λv)b_d(2λv) has the exponential rate

\[
\lambda{1-rt\over1+rt}\in[\sigma,\lambda]
\]

and a polynomial with nonnegative coefficients, termwise bounded by those of L_(d+1)(−2λv). Consequently, for every integer j ≥ 0,

\[
0\le {d^j\over dv^j}\left[e^{\lambda v}b_d(2\lambda v)\right]
\le {d^j\over dv^j}\left[e^{\lambda v}L_{d+1}(-2\lambda v)\right].
\tag{13}
\]

Define the increasing function

\[
S_d(v)=e^{\lambda v}L_{d+1}^{(1)}(-2\lambda v).
\tag{14}
\]

Equations (4), (11), and (13) imply

\[
\sup_{u\ge0}|K_{d,v}(u)|\le2\lambda S_d(v),\qquad
\sup_{u\ge0}|\partial_vK_{d,v}(u)|\le2\lambda S_d'(v).
\tag{15}
\]

These estimates retain the correlation between the cap residual and the polynomial residual. Treating the cap coordinate as an arbitrary independent residual would lose it.

## Cumulative shell lift

Let ξ_J be a finite signed measure in a fixed integer spin sector, supported in (H−ℓ,H]. Its cumulative function D_J(E) = ξ_J((H−ℓ,E]) is assumed to obey

\[
|D_J(E)|\le q_0\quad(H-\ell\le E\le H).
\tag{16}
\]

The total signed shell mass need not be zero. For cumulative floor rounding one can take q_0 = 1, and for nearest rounding q_0 = 1/2. Define

\[
\eta_J(H+u)=\int_{(H-\ell,H]}K_{d,H-e}(u)\,d\xi_J(e).
\tag{17}
\]

This is an explicit density, polynomial in u times exp(−λu). It is integrable in absolute value, and (8)–(9), integrated against ξ_J, give

\[
\begin{aligned}
\int_H^\infty e^{-\lambda E}p(E)\eta_J(E)\,dE
&=\int e^{-\lambda E}p(E)\,d\xi_J(E)
&& (\deg p\le d),\\
\int_H^\infty e^{-\sigma E}\eta_J(E)\,dE
&=\int e^{-\sigma E}\,d\xi_J(E).
\end{aligned}
\tag{18}
\]

The key density estimate is

\[
\boxed{\|\eta_J\|_\infty\le
\mathcal B_d(\ell,q_0):=
2\lambda q_0 e^{\lambda\ell}
L_{d+1}^{(1)}(-2\lambda\ell).}
\tag{19}
\]

For proof, integrate (17) by parts on the shell. The endpoint contribution at H is K_(d,0)(u)D_J(H); the integral contribution is controlled by q_0 times the integral of |∂_v K_(d,v)(u)| over 0 ≤ v ≤ ℓ. Thus (15) gives

\[
|\eta_J(H+u)|\le
2\lambda q_0\left(S_d(0)+\int_0^\ell S_d'(v)\,dv\right)
=2\lambda q_0S_d(\ell).
\]

In particular, the endpoint fractional mass is included. A bound on total signed mass in place of (16) would not justify this argument.

There is also an explicit decaying envelope:

\[
\boxed{|\eta_J(H+u)|\le
2\lambda q_0e^{\lambda\ell}e^{-\lambda u}
\sum_{k=0}^{d+1}L_k(-2\lambda\ell)L_k(-2\lambda u).}
\tag{20}
\]

For this bound use |L_k(2λu)| ≤ L_k(−2λu), and apply the same coefficientwise derivative majorant before the integration by parts. The minimum of (19) and (20) is also a valid envelope. The tail density reserve can dominate that envelope instead of being uniformly bounded below on the whole half-line.

For every positive thermal parameter t,

\[
\boxed{\int_H^\infty e^{-\lambda tE}|\eta_J(E)|\,dE
\le {\mathcal B_d(\ell,q_0)\over\lambda t}
e^{-\lambda tH}.}
\tag{21}
\]

This simple bound follows from (19); (20) additionally proves finite unweighted total variation. A finite set of corrected spins contributes the sum of these bounds.

## Full crossing derivative and positivity

Suppose a positive real measure μ satisfies P_μ(s) < infinity and already has an integer restriction to E ≤ H−ℓ, including its unit gap atom at E = b. Round μ only in the shell (H−ℓ,H], producing the discrepancy ξ = rounded minus original. Assume H−ℓ > b and purity throughout. Only finitely many integer spins occur in this shell. Let η be the sum of the same-spin lifts (17), and replace the rounded measure by

\[
\nu=\mu+\xi-\eta(E,J)\,dE.
\tag{22}
\]

If the original tail in every affected spin sector dominates |η_J(E)| dE, then ν is positive. A sufficient hypothesis is density at least B_d(ℓ,q_0) throughout E > H in each affected sector; the sharper envelope (20) is an alternative. Correction support above H leaves the newly integer prefix and its unit gap atom unchanged. Purity holds because each affected spin satisfies |J| ≤ H.

For the primary transform

\[
H_\mu(x,y)=\sum_J\int e^{-\lambda yE+\lambda ixJ}\,d\mu_J(E),
\]

its mixed derivative of order (p,q) at (0,1) has integrand (λiJ)^p(−λE)^q e^(−λE). Equation (18), separately in each spin, therefore shows that μ and ν have identical mixed primary derivatives for every q ≤ d and every finite p. In particular, all total orders p+q ≤ d agree. Multiplication by sqrt(y) and composition with modular S preserve equality of jets through total order d, so

\[
\partial_x^p\partial_y^q R_{a,\nu}(i)
=\partial_x^p\partial_y^q R_{a,\mu}(i)
\quad(p+q\le d),\qquad
P_\nu(s)=P_\mu(s).
\tag{23}
\]

This covers full complex crossing derivatives, not only the imaginary axis. The vacuum cancels in the difference, so a vacuum-feasible source retains all the crossing equations it actually satisfies through this order. The theorem does not assume that it satisfies higher equations.

## Density scale

For x ≥ 0 and n ≥ 0, the positive coefficient formula gives

\[
L_n^{(1)}(-x)
\le(n+1)\sum_{j\ge0}{(nx)^j\over(j!)^2}
\le(n+1)e^{2\sqrt{nx}}.
\tag{24}
\]

The first inequality uses binom(n+1,j+1) ≤ (n+1)n^j/j!, and the second bounds the diagonal terms by the product of two exponential series. Consequently

\[
\boxed{\mathcal B_d(\ell,q_0)\le
2\lambda q_0(d+2)
\exp\left[\lambda\ell+2\sqrt{2\lambda(d+1)\ell}\right].}
\tag{25}
\]

If ℓ > 0 is fixed, d ≤ νH, and each affected sector has reserve density at least A exp(c sqrt(H)) with A > 0, then (19) is dominated for all sufficiently large H whenever

\[
\boxed{2\sqrt{2\lambda\nu\ell}<c,
\quad\text{equivalently}\quad16\pi\nu\ell<c^2.}
\tag{26}
\]

Polynomially many affected spin sectors remain compatible with a finite thermal budget: by (21), their total correction norm at s is a polynomial in H times exp(−λsH+O(sqrt(H))). Likewise, a constant reserve of this size on those sectors has the same thermal scale. This arithmetic compatibility does not prove that a vacuum-feasible source possesses the reserve.

The estimate is specific to a nearby shell. Taking ℓ of order H makes (25) exponential in H; it does not make a frozen low-energy discrepancy inexpensive to repair at a distant cutoff.

## Crossing-only projection

The lift just constructed matches more primary derivatives than crossing requires. This excess can be removed at a finite stage without assuming a new inverse bound.

Let S be the number of affected spin sectors. Expand the lift in the finite real coefficient space

\[
\eta_J(H+u)=2\lambda e^{-\lambda u}
\sum_{k=0}^{d+1}c_{Jk}L_k(2\lambda u).
\tag{27}
\]

The coefficientwise version of the shell argument gives

\[
\sum_{k=0}^{d+1}|c_{Jk}|
\le q_0e^{\lambda\ell}L_{d+1}^{(1)}(-2\lambda\ell),
\qquad
\|c\|_2\le q_0\sqrt S\,e^{\lambda\ell}L_{d+1}^{(1)}(-2\lambda\ell).
\tag{28}
\]

Let B be the explicit real linear map from these coefficients to the real and imaginary parts of the desired mixed crossing derivatives through order d, together with the single thermal coordinate at s. Its entries are the integrals in (18), differentiated through (3) or through the full crossing formula; the cap entry is (10) times its known factor. Remove dependent rows, or equivalently define the Euclidean orthogonal projection Π onto the row space of B. Set c' = Πc. Then

\[
Bc'=Bc,\qquad\|c'\|_2\le\|c\|_2.
\tag{29}
\]

Thus the new density has exactly the same required crossing and cap outputs, while permitting the primary derivatives to change. This projection can be computed from a finite known matrix; the norm statement does not require a bound for any inverse used to compute it.

By (4), its density in every selected spin satisfies

\[
\boxed{\|\eta'_J\|_\infty
\le\sqrt{S(d+2)}\,\mathcal B_d(\ell,q_0).}
\tag{30}
\]

The extra factor is polynomial when S and d are polynomial in H, so (26) still suffices. A corresponding decaying envelope follows from (27), replacing each Laguerre function by exp(−λu)L_k(−2λu) and bounding the finite coefficient norm. Positivity requires the reserve to dominate this projected density, which can be larger than (19). Projection allows primary-transform drift; it does not prove that the resulting choices solve all future crossing constraints.

## Exact off-center error

For t > 0 set

\[
q_t={t-1\over t+1},\qquad |q_t|<1.
\tag{31}
\]

Before the optional projection, the kernel's thermal transform minus that of its source atom is exactly

\[
\boxed{\begin{aligned}
\mathcal E_d(t,v)
&:=\int_0^\infty e^{-\lambda t(H+u)}K_{d,v}(u)\,du
-e^{-\lambda t(H-v)}\\
&=e^{-\lambda tH}(1-q_t)e^{\lambda v}q_t^{d+1}
\left[b_d(2\lambda v;q_s)-b_d(2\lambda v;q_t)\right].
\end{aligned}}
\tag{32}
\]

Equation (10) with σ replaced by λt proves this identity. It records both the order d+1 zero at t = 1 and the exact zero at t = s.

For x ≥ 0 and integers n,l ≥ 0, Vandermonde's binomial identity gives the coefficientwise inequality

\[
L_{n+l}(-x)\le L_n(-x)L_l(-x).
\tag{33}
\]

Indeed, the product coefficient at x^j is at least binom(n+l,j)/j!, because the convolution contains the extra factor binom(j,i) ≥ 1. Hence, with ρ = |q| < 1,

\[
|b_d(x;q)|\le\sum_{l\ge0}\rho^lL_{d+1+l}(-x)
\le L_{d+1}(-x)G_x(\rho).
\tag{34}
\]

Using the sharper cap bound (11), equation (32) yields

\[
|\mathcal E_d(t,v)|\le
e^{-\lambda tH}(1+\rho)\rho^{d+1}
e^{\lambda v}L_{d+1}(-2\lambda v)
\left[1+G_{2\lambda v}(\rho)\right],\qquad \rho=|q_t|.
\tag{35}
\]

The same inequality with v = ℓ and an extra factor q_0 bounds the error after integrating against one spin's cumulative shell discrepancy. To see this without using total variation, note that (33)–(34) are coefficientwise majorants in v with nonnegative coefficients. Together with (13), they also majorize the v derivative of the bracketed error after multiplication by exp(λv). Apply the boundary-plus-integral argument used in (19).

Thus, writing

\[
\mathcal T_d(t)=q_0e^{-\lambda tH}(1+\rho)\rho^{d+1}
e^{\lambda\ell}L_{d+1}(-2\lambda\ell)
\left[1+G_{2\lambda\ell}(\rho)\right],
\tag{36}
\]

the unprojected rounding-and-lift operation on S spin sectors changes the full crossing residual at a physical point z=x+iy where the original transforms converge at y and y′ by at most

\[
\boxed{S\left(\sqrt y\,\mathcal T_d(y)
+\sqrt{y'}\,\mathcal T_d(y')\right),\qquad y'=\operatorname{Im}(-1/z).}
\tag{37}
\]

Real angular phases have modulus one. For fixed t and fixed ℓ, (36) is exp(−λtH)|q_t|^(d+1) times exp(O(sqrt(d))) and polynomial factors. It is a residual-specific analytic envelope, not merely a generic Cauchy bound.

The convergence qualification is automatic when y,y′ ≥ s under the stated thermal cap. Without that qualification, the same right-hand side still bounds the crossing transform of the perturbation itself, which has all-temperature convergence.

Projection changes the off-center transform, so (32)–(37) must not be transferred unchanged to the projected density. Its exact transform is still finite and explicit:

\[
\int_H^\infty e^{-\lambda tE}\eta'_J(E)\,dE
=e^{-\lambda tH}(1-q_t)\sum_{k=0}^{d+1}c'_{Jk}q_t^k.
\tag{38}
\]

This formula, the source-shell transform, and the integer-spin phases give its actual off-center crossing error. Only the crossing derivatives and cap specified in B are automatically unchanged by projection.

## Limit of the theorem

The result repairs a specific shell discrepancy while preserving the current finite jet data. A later stage adds new derivatives; the earlier operation generally changed them. Formula (32), or (38) after projection, makes those changes computable. It does not show that their aggregate can be repaired by the next shell's reserve.

In particular, suppose one attempts to make every increasing primary jet agree with a fixed diffuse modular seed while imposing integer prefixes tending to infinity and one common thermal cap. The integer compactness and transform-uniqueness argument in [rounding](../analytic-integerization/rounding.md) would force that seed itself to be an integer measure. Such a scheme cannot converge to a fixed noninteger seed. The crossing-only projection removes that unnecessary finite-stage target, but an iteration must still prove positivity, cap control, and sufficiently small newly introduced crossing residuals at every stage.

The present improvement is an explicit nearby-shell inverse and its off-center remainder. Compatible all-stage residual control, and consequently the value of κ_* and endpoint attainability, remain unresolved.
