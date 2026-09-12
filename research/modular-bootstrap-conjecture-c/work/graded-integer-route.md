# Spin-graded integer thermal hierarchy

Date: 12 September 2026. This note gives an exact joint dimension-and-spin integrality criterion, using the exterior-power generating function of a positive thermal measure. It complements the dimension-only characterization in [newton-integer-route.md](newton-integer-route.md). The full hierarchy is stronger than its dimension aggregation, but a fixed spin-modulus projection still passes every subexponential order under the established violating-gap thermal and angular laws. Neither result supplies a contradiction for Conjecture C.

## Measure and graded coefficient

Let \(\mu\) be a positive Borel measure on \((\Delta,J)\), with

\[
\Delta\geq g>0,\qquad J\in\mathbb Z,\qquad |J|<\Delta,
\qquad
\int e^{-\beta\Delta}\,d\mu<\infty
\tag{1}
\]

at a fixed \(\beta>0\). It need not initially be atomic or have integer masses. Put \(z=e^{-\beta(\Delta-g)}\in(0,1]\), and write the pushforward measure as \(\mu(dz,dJ)\). Define

\[
S_n(\theta)=\int z^n e^{inJ\theta}\,d\mu,
\qquad A=S_1(0)=\int z\,d\mu<\infty.
\tag{2}
\]

For \(|t|<1\), set

\[
\mathscr D(t,\theta)
=\exp\left[\sum_{n\geq1}\frac{(-1)^{n-1}}n
S_n(\theta)t^n\right]
=\sum_{k\geq0}E_k(\theta)t^k,
\qquad
E_k(\theta)=\sum_{Q\in\mathbb Z} e_{k,Q}e^{iQ\theta}.
\tag{3}
\]

Here \(Q\) is the total spin in the formal \(k\)-fold exterior power. Each \(S_n\) has an absolutely convergent Fourier series, with coefficient norm at most \(A\); each \(E_k\) is a finite polynomial in \(S_1,\ldots,S_k\), so its Fourier series is also absolutely convergent. The real numbers \(e_{k,Q}\) are therefore unambiguously defined. For example,

\[
E_1=S_1,\qquad
E_2=\frac{S_1^2-S_2}{2},\qquad
E_3=\frac{S_1^3-3S_1S_2+2S_3}{6}.
\tag{4}
\]

The spin in \(S_n\) is multiplied by \(n\); replacing it by \(e^{iJ\theta}\) would define a different hierarchy.

## Exact integrality theorem

**Theorem.** Under (1), the following are equivalent.

* Every Fourier coefficient \(e_{k,Q}\) in (3) is nonnegative.
* The measure \(\mu\) is purely atomic at joint labels \((\Delta,J)\), with positive integer masses.

Such an integer measure is locally finite in dimension, and its single-temperature convergence remains (1). The theorem supplies neither modularity nor all-temperature convergence from one temperature.

For the forward implication, coefficient nonnegativity gives

\[
E_k(0)=\sum_Q e_{k,Q}\geq0.
\tag{5}
\]

The dimension-only Newton theorem therefore implies that the \(z\)-marginal is purely atomic, with positive integer masses, and that \(\mathscr D(t,0)\) extends to an entire function. The exclusion of an atom at \(z=0\) is essential here, as in that theorem.

Write the distinct dimension atoms as \(z_j\), with marginal masses \(m_j\). There are finitely many of them on every interval \(z\geq\eta>0\), because each \(m_j\geq1\) and \(\sum_j m_jz_j=A\). The physical bound in (1) leaves only finitely many possible spins at each \(z_j\). Thus

\[
\mu=\sum_{j,J}d_{j,J}\delta_{(z_j,J)},
\qquad d_{j,J}>0,\qquad
\sum_Jd_{j,J}=m_j\in\mathbb Z_{>0},
\qquad
\sum_{j,J}d_{j,J}z_j=A.
\tag{6}
\]

The masses \(d_{j,J}\) are not yet known to be integers.

For every real \(\theta\), nonnegative Fourier coefficients imply

\[
|E_k(\theta)|\leq E_k(0).
\tag{7}
\]

Since \(\sum_k E_k(0)|t|^k\) converges for every \(t\), (7) makes \(\mathscr D(t,\theta)\) entire in \(t\). Choose \(\theta/(2\pi)\) irrational. The points

\[
t_{j,J}=-z_j^{-1}e^{-iJ\theta}
\tag{8}
\]

are distinct: their moduli distinguish \(z_j\), and irrationality distinguishes the finitely many different spins at a fixed \(z_j\). They have no finite accumulation point. The logarithmic derivative of the germ (3) is

\[
G_\theta(t)
=\sum_{j,J}\frac{d_{j,J}z_je^{iJ\theta}}
{1+t z_je^{iJ\theta}}.
\tag{9}
\]

This series defines a meromorphic function on the plane. Indeed, on \(|t|\leq R\), the tail with \(z_j\leq1/(2R)\) is bounded termwise by \(2d_{j,J}z_j\), and the remaining terms are finite. Its pole at \(t_{j,J}\) has residue exactly \(d_{j,J}\).

The meromorphic functions \(\partial_t\mathscr D/\mathscr D\) and \(G_\theta\) agree near zero, hence everywhere by continuation. The logarithmic derivative of an entire function with value one at zero has positive integer residues at its poles, equal to its zero multiplicities. Consequently every \(d_{j,J}\) is a positive integer. This proves the forward implication without a per-spin lower bound on thermal mass.

Conversely, for integer joint masses the product

\[
\mathscr D(t,\theta)
=\prod_{j,J}(1+t z_je^{iJ\theta})^{d_{j,J}}
\tag{10}
\]

converges normally in \(t\), uniformly for real \(\theta\), because \(\sum d_{j,J}z_j<\infty\). Each finite product has nonnegative spin Fourier coefficients at every order. Those coefficients increase as further atoms are included, and their sums are bounded by the corresponding finite entire coefficient at \(\theta=0\). Their limits are the coefficients in (3), proving nonnegativity.

Equivalently, once the positive underlying measure is given, entirety at \(\theta=0\) and at any one irrational angular phase already characterizes joint integrality. Positivity of all Fourier coefficients is a direct sufficient way of obtaining those entire extensions. The full criterion can also be expressed as positive definiteness of every continuous angular function \(E_k\), since its Fourier series is absolutely convergent. Nonnegative Fourier coefficients make every finite angular quadratic form a sum of nonnegative multiples of squared moduli. Conversely, positive definiteness makes the corresponding double integral against a Fourier mode nonnegative, by approximation with finite Riemann sums; that integral extracts its Fourier coefficient.

## Dimension aggregation can lose a low-order obstruction

Fix a dimension \(\Delta_0>1\), take \(g=\Delta_0\), and place masses

\[
d_0=A-\frac32\quad\text{at }(\Delta_0,0),
\qquad
d_1=\frac32\quad\text{at }(\Delta_0,1),
\qquad A\in\mathbb Z,\quad A\geq3.
\tag{11}
\]

Both masses are at least one, and both labels are strictly physical. Since \(z=1\),

\[
\mathscr D(t,\theta)
=(1+t)^{A-3/2}(1+te^{i\theta})^{3/2},
\qquad
\mathscr D(t,0)=(1+t)^A.
\tag{12}
\]

Thus every dimension-only Newton coefficient is nonnegative, for arbitrarily large \(A\). But the order-three spin-three coefficient is

\[
e_{3,3}=\binom{3/2}{3}=-\frac1{16}.
\tag{13}
\]

The four spin modes available at order three are \(0,1,2,3\), so four equidistant angular values extract (13) exactly:

\[
e_{3,3}
=\frac14\sum_{j=0}^3
E_3(\pi j/2)e^{-3\pi i j/2}.
\tag{14}
\]

This example demonstrates that a large total mass, and even the entire dimension-only hierarchy, do not force the graded hierarchy at low order. It is a finite nonmodular real-weight measure. It does not obey the angular law derived from a hypothetical full-class counterexample, which is used next.

## A uniform coefficient remainder

For the asymptotic application it is convenient to use unscaled entries \(x=e^{-\beta\Delta}\leq L=e^{-\beta g}\). Define

\[
P_n(\theta)=\int x^n e^{inJ\theta}\,d\mu,
\qquad M=P_1(0)>0,\qquad \delta=\frac{L}{M},
\tag{15}
\]

and let \(\mathcal E_k(\theta)\) be the coefficient generated by the same formula as (3), with \(P_n\) in place of \(S_n\). Then \(\mathcal E_k=L^kE_k\), so its Fourier coefficient signs are unchanged.

For every real angle,

\[
|P_n(\theta)|\leq P_n(0)\leq ML^{n-1}.
\tag{16}
\]

Separate the linear exponential \(\exp(P_1t)\) from the terms of degree at least two. Taking coefficientwise absolute values in the latter gives the bound

\[
\left|\mathcal E_k(\theta)-\frac{P_1(\theta)^k}{k!}\right|
\leq\frac{M^k}{k!}
\left[\prod_{j=0}^{k-1}(1+j\delta)-1\right].
\tag{17}
\]

To verify (17), substitute \(s=Mt\). The absolute majorant of the full product is

\[
\exp\left[s+\sum_{n\geq2}\frac{\delta^{n-1}s^n}{n}\right]
=(1-\delta s)^{-1/\delta}.
\tag{18}
\]

The coefficient of \(s^k\) in (18) is \(k!^{-1}\prod_{j=0}^{k-1}(1+j\delta)\). Removing its linear-exponential contribution gives exactly the right side of (17). In particular, put

\[
R_k=\exp\left[\frac{k(k-1)}2\delta\right]-1;
\tag{19}
\]

then the relative remainder in (17) is at most \(R_k\). This estimate holds for arbitrary positive real measures, without integrality.

## Fixed spin modulus under a violating gap

Assume the full modular and positive-measure hypotheses used in [thermal-control.md](thermal-control.md) and [angular-integral-route.md](angular-integral-route.md), along a sequence with

\[
g\geq(1/12+\varepsilon)c,\qquad \varepsilon>0,\qquad c\longrightarrow\infty.
\tag{20}
\]

Integer spin is retained; integer multiplicities are not required for those thermal and angular estimates. Fix \(\beta=2\pi y\) with \(0<y<\sqrt3/2\), and fix a positive integer modulus \(m\). The thermal law gives

\[
\delta=\frac{L}{M}
\leq \exp[-\rho_yc+o(c)],
\qquad
\rho_y=\frac{\pi}{6y}+2\pi\varepsilon y>0.
\tag{21}
\]

For \(m\geq2\), the global angular bound in the cited note gives a \(\kappa>0\) such that

\[
\frac{|P_1(2\pi j/m)|}{M}\leq Ce^{-\kappa c}
\qquad(1\leq j<m).
\tag{22}
\]

Here the angular argument of \(P_1\) is \(\theta=2\pi x\); each nonzero residue angle is represented in one period before applying the bound. Absorb the fixed constant \(C\) by decreasing \(\kappa\) and increasing the large-\(c\) threshold.

The coefficient folded into total spin \(r\) modulo \(m\) is exactly

\[
\mathcal E_k^{[r]}
=\sum_{Q\equiv r\ ({\rm mod}\ m)}
[\mathcal E_k]_Q
=\frac1m\sum_{j=0}^{m-1}
\mathcal E_k(2\pi j/m)e^{-2\pi irj/m}.
\tag{23}
\]

Absolute Fourier convergence justifies the identity even before positivity is known. Equations (17), (19), and (22) imply the explicit lower bound

\[
\mathcal E_k^{[r]}
\geq\frac{M^k}{mk!}
\left[1-(m-1)e^{-\kappa ck}-mR_k\right],
\qquad k\geq1.
\tag{24}
\]

The expression is real because it is a sum of real Fourier coefficients. For \(m=1\), the same bound holds with the angular term absent.

For every degree schedule with \(\log k(c)=o(c)\), (21) gives \(k(c)^2\delta\to0\), so \(R_{k(c)}\to0\). More generally, the same holds when \(\limsup c^{-1}\log k(c)<\rho_y/2\). Equation (24) is then strictly positive for every residue, eventually. The conclusion is uniform through a degree prefix: for \(1\leq k\leq K(c)\), its bracket is at least \(1-(m-1)e^{-\kappa c}-mR_{K(c)}\), which tends to one whenever \(K(c)^2\delta\to0\). Thus every such positive real-weight candidate automatically passes the hierarchy after projection to any fixed spin modulus, through every subexponential degree schedule.

This is a limitation of the fixed-modulus projection, not of the individual-spin Fourier coefficients in the exact theorem. It does not cover a modulus growing with \(c\), all temperatures simultaneously, or spectral candidates lacking the stipulated modular angular law. The finite example (11) has no angular suppression (22). Conversely, the automatic positivity proved here does not establish joint integrality or construct a modular counterexample.

## Consequence and verification

The joint hierarchy closes the dimension-versus-spin ambiguity at infinite order and supplies explicit low-order violations hidden by dimension aggregation. Its Fourier-modulus projections can be evaluated by finitely many angular samples, but the full modular hot angular law makes every fixed such projection automatic in the degree range proved above. A useful integrality argument must retain finer spin information, a different temperature regime, or another nonlinear constraint with controlled errors. No universal statement excluding all such approaches follows.

The equivalence and the coefficient majorant are derived explicitly above. The dimension-only entire-function characterization and the thermal and angular estimates are cited with their precise hypotheses. No external classification theorem or numerical optimizer is used in this note. An independent complete-artifact review accepted the joint characterization, irrational-phase residue argument, example, absolute coefficient majorant and thermal application. A separate review accepted the fixed-modulus bound and its degree range. The example's four available spin modes and the uniform degree-prefix statement are explicit. The lead checked the full derivation and the hypotheses of the linked estimates.
