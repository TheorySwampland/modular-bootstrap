# Alternating characterization of the reserve weighted optimizer

Date: 2026-09-23. The attained row profile in [weighted-row-cost.md](weighted-row-cost.md) is uniquely determined almost everywhere, even for a signed actual-source functional. On the scalar row, the actual vacuum source satisfies a stronger finite root-cone positivity condition for \(a\ge100\) and \(L\le21a/25\). This forces exactly L simple interior switching roots and a unique normalized dual polynomial. The optimum is therefore characterized by L + 1 explicit alternating moment equations with a nonsingular Jacobian.

This characterization uses actual vacuum moments, not evaluation at one source point. It supplies a rigorous route to a finite computation, local conditioning formulas, and a signed-transform certificate. No source moment or optimizer root is evaluated numerically here.

## Row problem and unconditional uniqueness

Fix a physical row and its shell \(I=(l,u)\). Write
\[
w(E)\,dE=H_J(E)\,d\omega_J(E),\qquad
\Lambda(p)=-\int p(E)n_J(E)\,d\omega_J(E),
\qquad p\in\mathcal P_L.
\tag{1}
\]
On the closed shell, w is continuous and strictly positive; the shell stays away from its spin opening. Define
\[
\mathcal N(p)=\int_l^u w(E)|p(E)|\,dE,
\qquad B_* =\max_{\mathcal N(p)=1}\Lambda(p).
\tag{2}
\]
The canonical weighted-row theorem proves attainment and produces a minimum-cost matching numerator
\[
r_*(E)=B_*H_J(E)\operatorname{sgn}p_*(E)\mathbf1_I(E).
\tag{3}
\]
If \(\Lambda=0\) on \(\mathcal P_L\), the unique minimum-cost profile is zero. Otherwise \(B_*>0\).

**Unique primal profile.** Any matching numerator r with \(\|r/H_J\|_\infty=B_*\) satisfies
\[
B_*\mathcal N(p_*)=\Lambda(p_*)
=\int_I p_*r\,d\omega_J
\le\int_I|p_*|\,|r/H_J|\,w\,dE
\le B_*\mathcal N(p_*).
\]
Equality forces \(r/H_J=B_*\operatorname{sgn}p_*\) away from the finite zero set of \(p_*\). Thus the optimal profile is unique almost everywhere. This assertion does not require a positive source measure.

All dual optimizers consequently have the same sign function on I. Let \(x_1<\cdots<x_d\) be its interior sign changes, where \(d\le L\). A reduced dual polynomial is
\[
\varepsilon\prod_{i=1}^d(x_i-E),\qquad \varepsilon\in\{+1,-1\},
\tag{4}
\]
with \(\varepsilon\) the leftmost sign. It is itself optimal after normalization, by equality against the already unique primal. Other polynomial representatives can exist when \(d<L\); uniqueness of the primal alone does not prove uniqueness of a degree-L coefficient vector.

## A sufficient condition for full alternation

Consider the following condition on the actual functional:
\[
\boxed{\Lambda\!\left(\prod_{i=1}^k(y_i-E)\right)>0
\quad\text{for every }0\le k\le L,
\quad y_i\in[l,u].}
\tag{5}
\]
The empty product is one, and repeated roots and shell endpoints are allowed. A nonzero positive measure supported strictly to the left of l satisfies (5), but (5) is weaker and can hold for a signed measure.

Under (5), the optimizer has exactly L simple roots in I. Indeed, let \(P_d(E)=\prod_{i=1}^d(x_i-E)\) be the reduced polynomial in (4). Matching gives \(\Lambda(\varepsilon P_d)=B_*\mathcal N(P_d)>0\). Since \(\Lambda(P_d)>0\), this forces \(\varepsilon=+1\). If \(d<L\), the allowed test \((l-E)P_d\) has positive source functional by (5), whereas
\[
\Lambda((l-E)P_d)
=B_*\int_l^u(l-E)|P_d(E)|w(E)\,dE<0,
\]
a contradiction. Hence \(d=L\). A polynomial of degree at most L with L distinct sign-changing interior roots has exactly those roots, all simple. The normalized dual polynomial is therefore unique as well.

## Positivity for the actual scalar source

Take the benchmark scalar data
\[
a\ge100,\quad \kappa=\frac1{10},\quad b=\kappa a,
\quad l=\alpha a,\quad u=va,
\quad \alpha=\frac{2001}{10000},\quad v=\frac{2499}{10000},
\quad 0\le L\le\frac{21a}{25}.
\tag{6}
\]
Here
\[
\Lambda(p)=\int_0^b p(F)q^{\rm vac}_{a,0}(F)\,\frac{dF}{F}.
\]
No assertion that the actual vacuum is pointwise nonnegative is used. The [exact factorization](physical-cost-gram.md), (18a), and the [scalar remainder estimate](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md), (V2), give
\[
q^{(1)}_{a,0}(F)
=8\sinh^2(A_a\sqrt F)\sinh^2(A'_a\sqrt F)\ge0,
\]
\[
A_a=\pi(\sqrt a+\sqrt{a-2}),\qquad
A'_a=\frac{2\pi}{\sqrt a+\sqrt{a-2}},
\qquad
|q^{\rm vac}_{a,0}-q^{(1)}_{a,0}|
\le512aF e^{2\pi\sqrt{aF}}\quad(F>0).
\tag{7}
\]
The remainder bound below energy one uses (V2) and the vanishing scalar continued central term, rather than extending the stated nonzero-spin domain of (V6).

Let \(P(F)=\prod_{i=1}^k(y_i-F)\), with \(y_i\in[l,u]\) and \(k\le L\). It is positive on the entire source interval. With \(x=F/a\), the derivative of
\[
2\pi\sqrt x+\frac1a\log\frac{P(ax)}{P(b)}
\]
is
\[
\frac\pi{\sqrt x}-\frac1a\sum_{i=1}^k\frac1{y_i/a-x}
>9-\frac{42}{5}=\frac35>0.
\tag{8}
\]
We used \(\sqrt\kappa<1/3\), \(\pi>3\), \(\alpha-\kappa>1/10\), and \(k/a\le21/25\). Continuity covers x = 0. The scalar numerator factor F cancels its reference singularity before integration, so (7)–(8) imply
\[
\int_0^b P(F)|q^{\rm vac}_{a,0}-q^{(1)}_{a,0}|\,\frac{dF}{F}
\le512\kappa a^2P(b)e^{2\pi\sqrt\kappa\,a}
<512\kappa a^2P(b)e^{21a/10}.
\tag{9}
\]
The last strict inequality follows from \(\pi<22/7\) and \(\sqrt\kappa<1/3\).

On the fixed-width interval \([b-1,b]\), one has \(F\ge9a/100\),
\[
A_a\sqrt F>\frac{57\pi}{100}a>\frac{171}{100}a\ge1,
\qquad A'_a\sqrt F>\frac{3\pi}{10}>\frac9{10}.
\]
Here \(A_a>(19/10)\pi\sqrt a\) and \(A'_a>\pi/\sqrt a\). Use \(\sinh t\ge e^t/4\) for \(t\ge1\) on the first factor and \(\sinh t\ge t\) for \(t\ge0\) on the second. Equation (7) then gives the convenient lower bound
\[
q^{(1)}_{a,0}(F)>
\frac{81}{200}e^{171a/50}>\frac14e^{3a}
\qquad(b-1\le F\le b).
\]
Also \(P(F)\ge P(b)\) there. Hence
\[
\boxed{\Lambda(P)\ge P(b)\Xi_a>0,\qquad
\Xi_a:=\frac{e^{3a}}{4\kappa a}
-512\kappa a^2e^{21a/10}.}
\tag{10}
\]
To verify \(\Xi_a>0\) at every \(a\ge100\), it suffices that
\[
e^{9a/10}>2048\kappa^2a^3.
\]
The ratio \(e^{9a/10}/a^3\) increases on this range. At a = 100, \(e^{90}>2^{90}>20480000=2048\kappa^2 100^3\). Thus (5) holds for the actual scalar functional throughout (6), even without a pointwise sign theorem for the actual source.

It follows that the scalar optimizer at \(L=\lfloor21a/25\rfloor\) has exactly L simple interior roots, positive leftmost sign, a unique cost, and a unique normalized dual polynomial. Nonzero rows still have unconditional primal uniqueness; applying this full-root conclusion to them requires their own proof of (5). Near a spin opening, the positive denominator-one numerator vanishes, so scalar positivity cannot simply be transferred to all rows.

## Finite alternating equations

Assume (5), and set \(x_0=l\), \(x_{L+1}=u\). Define the actual source moments and shell primitives
\[
m_k=\Lambda(E^k),\qquad
W_k(y)=\int_l^y E^kw(E)\,dE
\qquad(0\le k\le L).
\]
The unique ordered switching roots and amplitude solve exactly
\[
\boxed{m_k=B\sum_{i=0}^L(-1)^i
[W_k(x_{i+1})-W_k(x_i)]
\quad(0\le k\le L),}
\tag{11}
\]
\[
\boxed{l<x_1<\cdots<x_L<u,\qquad B>0.}
\tag{12}
\]
Equivalently, the bracket in (11) is
\[
A_k(x)=(-1)^LW_k(u)+2\sum_{i=1}^L(-1)^{i-1}W_k(x_i).
\tag{13}
\]
These are L + 1 equations in L roots and one amplitude. Every solution in (12) is automatically an optimal primal–dual pair: the polynomial \(\Pi(E)=\prod_i(x_i-E)\) has precisely the displayed alternating sign, and testing (11) against it gives \(\Lambda(\Pi)=B\mathcal N(\Pi)\). The resulting feasible saturated profile therefore attains the dual lower bound. The preceding uniqueness theorem proves uniqueness of the entire ordered solution, not merely local uniqueness near one candidate.

For a general signed source without (5), the unique reduced sign profile instead satisfies the same moment equations with \(d\le L\) roots and a leftmost sign \(\varepsilon\in\{\pm1\}\). There are still L + 1 moment equations. This distinction avoids forcing full alternation when a signed row functional does not warrant it.

For L = 0, \(B=m_0/W_0(u)\). For L = 1, put \(\mu=m_1/m_0\). Condition (5) gives \(\mu<l\), and the unique switching root is the weighted median determined by
\[
\int_l^{x_1}(E-\mu)w(E)\,dE
=\frac12\int_l^u(E-\mu)w(E)\,dE.
\tag{14}
\]
Its amplitude is \(B=m_0/[2W_0(x_1)-W_0(u)]>0\). The positive increasing factor \(E-\mu\) puts this median strictly to the right of the ordinary w median, which proves the denominator is positive. Formula (14) already uses the distributed actual source through \(m_0,m_1\); it is not a point-source substitution.

## Jacobian and conditioning

Let \(v_L(E)=(1,E,\ldots,E^L)^T\), and write the residual of (11) as
\[
\mathcal F(x,B)=BA(x)-m.
\]
At any ordered candidate, the Jacobian columns are
\[
\frac{\partial\mathcal F}{\partial x_i}
=2B(-1)^{i-1}w(x_i)v_L(x_i),\qquad
\frac{\partial\mathcal F}{\partial B}=A(x).
\tag{15}
\]
The last column equals \(m/B\) only at an exact solution. Put
\[
W_\Pi=\int_l^u w(E)|\Pi(E)|\,dE,
\qquad V(x)=\prod_{i<j}(x_j-x_i)>0.
\]
Expanding the determinant against the integral defining A gives
\[
\boxed{|\det D\mathcal F(x,B)|
=(2B)^L\left[\prod_{i=1}^Lw(x_i)\right]V(x)W_\Pi>0.}
\tag{16}
\]
This includes L = 0. One way to see the integral factor is to place the A column first: the Vandermonde determinant with its integrated column contributes \(\prod_i(x_i-E)\); multiplication by the alternating sign turns it into \(|\Pi(E)|\). No quadrature assertion is needed.

For explicit local sensitivity, hold the shell weight fixed and perturb the source moments by the functional \(\delta\Lambda\). Let \(\ell_i\) be the degree-\(L-1\) Lagrange polynomial equal to one at \(x_i\) and zero at the other roots, and let
\[
\mathcal A(f)=\int_l^u f(E)w(E)\operatorname{sgn}\Pi(E)\,dE.
\]
The linearized inverse is exactly
\[
\boxed{\delta B=\frac{\delta\Lambda(\Pi)}{W_\Pi},\qquad
\delta x_i=
\frac{\delta\Lambda(\ell_i)-\mathcal A(\ell_i)\delta B}
{2B(-1)^{i-1}w(x_i)}.}
\tag{17}
\]
If \(\|\delta\Lambda\|_{\mathcal N^*}\le\eta\), then
\[
|\delta B|\le\eta,\qquad
|\delta x_i|\le
\frac{\eta\,\mathcal N(\ell_i)}{B w(x_i)}.
\tag{18}
\]
The amplitude is also globally Lipschitz in this functional norm, because \(B_*\) is the dual norm of \(\Lambda\). The root bounds in (17)–(18) are differential statements. Small shell density at a root, root clustering through the denominators of \(\ell_i\), and small relevant normalization integrals can cause poor conditioning. Nonsingularity alone is not a polynomial-in-a or polynomial-in-L condition estimate.

For computation, first map the energy interval affinely to \([-1,1]\) and use a numerically scaled polynomial basis. This does not change the root system or uniqueness, and avoids large powers of a caused purely by a monomial coordinate choice.

## Finite residual and transform certificate

A candidate can be certified without interpreting a small raw moment residual as a root error. Let \(z_0=(x_0^{\rm cand},B_0)\) be ordered with positive amplitude, choose a nonsingular preconditioner \(C_0\), for example \(D\mathcal F(z_0)^{-1}\), and choose a closed sup-norm box K of radius r around it that lies entirely in the ordered positive-amplitude domain. If certified bounds give
\[
Y=\|C_0\mathcal F(z_0)\|_\infty,\qquad
Z=\sup_{z\in K}\|I-C_0D\mathcal F(z)\|_\infty<1,
\qquad Y\le(1-Z)r,
\tag{19}
\]
then \(z\mapsto z-C_0\mathcal F(z)\) is a self-map and contraction on K. It certifies the exact optimizer there and
\[
\|z_*-z_0\|_\infty\le\frac{Y}{1-Z}.
\]
The inputs are intervals for actual source moments, shell primitives and shell densities. Equations (15)–(16) provide the Jacobian directly. No conditioning or certificate is claimed before those bounds have been evaluated.

For any test kernel K integrable against the shell measure, let
\[
\mathcal W_K(y)=\int_l^y K(E)w(E)\,dE.
\]
The signed transform of the optimal profile is exactly
\[
\boxed{\int_I K(E)r_*(E)\,d\omega_J(E)
=B\left[(-1)^L\mathcal W_K(u)
+2\sum_{i=1}^L(-1)^{i-1}\mathcal W_K(x_i)\right].}
\tag{20}
\]
For the source plus output, subtract the actual source functional \(\Lambda(K)\), when defined. Formula (20) retains the alternating cancellations and supplies a finite evaluation target for a spatial kernel; it does not replace them by an unsigned full-energy estimate.

If certified approximate roots and amplitude are \(\widetilde x_i,\widetilde B\), their transform error is bounded by
\[
\boxed{|T_K(B,x)-T_K(\widetilde B,\widetilde x)|
\le|B-\widetilde B|\int_I|K|w
+2\max(B,\widetilde B)
\sum_{i=1}^L\int_{\min(x_i,\widetilde x_i)}^{\max(x_i,\widetilde x_i)}|K|w.}
\tag{21}
\]
Thus root intervals from (19) propagate directly to a signed-transform certificate. The source transform requires its own actual-source enclosure.

## Arithmetic and scope

The simple finite comparisons in the scalar positivity proof can be replayed exactly:

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
alpha, kappa, theta = F(2001,10000), F(1,10), F(21,25)
assert alpha-kappa > F(1,10)
assert kappa < F(1,3)**2
assert F(9)-10*theta == F(3,5) > 0
assert 2*F(22,7)/3 < F(21,10)
assert F(1)-F(2,100) > F(9,10)**2
assert F(19,10)*F(3,10)*3 == F(171,100)
assert 8*F(1,16)*F(9,10)**2 == F(81,200) > F(1,4)
assert 2*F(171,100) == F(171,50) > 3
assert 2048*kappa**2*100**3 == 20480000 < 2**90
assert F(9,10)-F(3,100) > 0
print('PASS: actual scalar root-cone positivity for a >= 100')
PY
```

The scalar full-alternation theorem is finite in a and L as stated in (6). It does not assume the actual vacuum source is a positive measure, and does not automatically extend the root-cone positivity estimate to nonzero rows arbitrarily close to their source spin opening. The profile-uniqueness statement applies to signed rows without that extra condition.

The augmented scalar space \(\mathcal P_L+\mathbb R\sqrt E\) remains a separate optimizer problem. Its attained saturated primal is also unique by the same dual-equality argument, but the polynomial root-cone proof above does not establish its full-root pattern. Neither a numerical optimizer nor a signed spatial field has been certified in this note. The finite equation, Jacobian and error formulas identify the data such a computation must verify.

## Review

Separate independent derivations checked the primal uniqueness and alternation argument, the Jacobian and inverse sensitivity formulas, and the finite actual-scalar-source positivity estimate. An independent reviewer then read the completed note, equations (1)–(21), and its source-formula dependencies in full. That review also verified the one-root median formula, the nonsingular-preconditioner contraction certificate, the finite signed-transform error, and the limitations concerning nonzero spin and the augmented scalar space. The parent separately audited the complete proof. Both full reviews passed without mathematical corrections.

The embedded exact `Fraction` comparisons were replayed successfully during review and again at canonical promotion. Promotion changed only local links and added this record. No source moment, root, shell quadrature, numerical density or spatial field was evaluated; the result is an analytic characterization and certification framework.
