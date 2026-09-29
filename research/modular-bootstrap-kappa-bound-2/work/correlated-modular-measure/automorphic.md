# Distributional Eisenstein completion from spin one

This note tests an explicit automorphic construction for the [full spectrum problem](../../input/problem.md). It gives a distributional completion in which the spin-one inverse spectrum determines every nonzero-spin sector. A spin-one atom produces precisely the divisor sectors of a circle spectrum. For finitely many spin-one atoms, requiring the scalar sector to be atomic forces a finite circle combination, so an origin-free nonzero result has shifted gap strictly below \(1/2\).

The distribution class below includes unbounded radius support and does not assume an absolutely convergent radius mixture. It does not include every Eisenstein expansion of a physical partition function. In particular, the actual polar vacuum is outside this class unless separately subtracted. No restriction on the unrestricted cuspidal contribution, new value of \(\kappa_*\), or admissible target spectrum follows.

## Normalization

Write \(\tau=x+iy\), and reserve \(E=\widehat E\) for shifted primary energy. A primary spectral transform \(P\) obeys \(P(-1/\tau)=|\tau|P(\tau)\); hence

\[
F(\tau)=\sqrt y\,P(\tau)
\]

is modular invariant. The circle function is

\[
F_R(\tau)=\sqrt y\sum_{m,n\in\mathbb Z}
e^{-\pi y(m^2/R^2+n^2R^2)+2\pi ixmn},
\qquad R>0.
\tag{1}
\]

Let \(E_s(\tau)\) be the standard Eisenstein series with leading constant term \(y^s\), and put

\[
\Lambda(s)=\pi^{-s}\Gamma(s)\zeta(2s),\qquad
\mathcal E_t(\tau)=\Lambda(\tfrac12+it)E_{1/2+it}(\tau).
\tag{2}
\]

The completed function is even in \(t\). Its apparent singularity at \(t=0\) is removable. For \(j\ge1\), its coefficient of \(e^{2\pi ijx}\), after division by \(\sqrt y\), is

\[
2A_j(t)K_{it}(2\pi jy),\qquad
A_j(t)=\frac{\sigma_{2it}(j)}{j^{it}}
=\sum_{d\mid j}e^{it\log(j/d^2)}.
\tag{3}
\]

The divisor involution \(d\mapsto j/d\) makes \(A_j\) real and even on the real \(t\)-axis. These conventions are checked against equations (A.2), (A.3), and (A.5) of [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, *Harmonic analysis of 2d CFT partition functions*](https://arxiv.org/html/2107.10744#A1.SS1). Their equation (3.14), in the same normalization, is

\[
F_R(\tau)-(R+R^{-1})
=\frac1\pi\int_{\mathbb R}
\cos(2t\log R)\,\mathcal E_t(\tau)\,dt.
\tag{4}
\]

Equations (3) and (4) are the only spectral-decomposition inputs taken from that source. The distributional extension, injectivity, and inverse-measure statements below are derived here.

## A convergent distributional kernel

Set \(u=2\log R\) and define

\[
\Psi_u(\tau)=F_{e^{u/2}}(\tau)-2\cosh(u/2).
\tag{5}
\]

For each \(\tau\), this is an even Schwartz function of \(u\). The assertion holds with all \(\tau\)-derivatives, locally uniformly on \(\mathbb H\).

Indeed, Poisson summation in the momentum variable in (1) gives

\[
F_R(\tau)=R\sum_{m,n\in\mathbb Z}
\exp\!\left(-\pi R^2\frac{|m\tau+n|^2}{y}\right).
\tag{6}
\]

On a compact subset of \(\mathbb H\), the quadratic form in (6) has a uniform positive lower bound on nonzero lattice vectors. For \(u\to+\infty\), therefore,

\[
\Psi_u(\tau)=-e^{-u/2}
+O_K\!\left(e^{u/2}e^{-c_K e^u}\right).
\tag{7}
\]

Any fixed number of derivatives only inserts polynomial factors in the lattice coordinates and \(e^u\), which the Gaussian absorbs. Radius duality supplies the estimate as \(u\to-\infty\).

Let \(\sigma\in\mathcal S'(\mathbb R)\) be an **even tempered distribution**. Define the modular function

\[
\boxed{\quad
\mathcal A_\sigma(\tau)=\frac12\langle\sigma(u),\Psi_u(\tau)\rangle.
\quad}
\tag{8}
\]

This pairing needs no first radius moment and no summation of unsubtracted circle spectra. For example, a tempered comb with unbounded support in \(u\) is allowed, although the corresponding absolute radius integral can diverge.

Use the Fourier convention \(\widehat\sigma(t)=\int e^{-itu}\,d\sigma(u)\), extended to distributions. Equation (4) and Schwartz Fourier inversion give the equivalent expression

\[
\mathcal A_\sigma(\tau)
=\frac1{2\pi}\langle\widehat\sigma(t),\mathcal E_t(\tau)\rangle.
\tag{9}
\]

In particular, the completed Eisenstein function is a Schwartz test function of \(t\): it is half the Fourier transform of (5). This also gives a direct justification of the distributional pairing in (9), without estimating an uncompleted Eisenstein series near zeros of its normalization.

The construction has moderate cusp growth. For a tempered distribution, only finitely many Schwartz seminorms of \(\Psi_u\) enter its pairing. On \(|x|\le1/2\), \(y\ge1\), split \(|u|\le2\log y\) from its complement. The original theta sum bounds all fixed \(u\)-derivatives polynomially in \(y\) in the first region; (6), with its shortest-vector bound of order \(y^{-1}\), supplies an exponentially decreasing tail in the second. Thus each required seminorm, and consequently (8), grows at most polynomially in \(y\).

## Exact inverse and uniqueness

For \(j\ge1\), let

\[
E_{j,d}(u)
=j\cosh\!\left(u+\log(j/d^2)\right)
=\frac{(j/d)^2e^u+d^2e^{-u}}2,
\qquad d\mid j.
\tag{10}
\]

The coefficient of \(e^{2\pi ijx}\) in \(\mathcal A_\sigma/\sqrt y\) is exactly

\[
L_j(y)=\sum_{d\mid j}
\left\langle\sigma(u),e^{-2\pi y E_{j,d}(u)}\right\rangle.
\tag{11}
\]

One proof is to take the spin coefficient in (1): the pairs with \(mn=j\) occur in two overall-sign copies, and the factor \(1/2\) in (8) removes this factor two. The subtraction in (5) affects only spin zero. This proof already justifies (11) for distributions, since each displayed kernel is Schwartz in \(u\).

Equivalently, [the Bessel integral](https://dlmf.nist.gov/10.32.E9) and Fourier inversion yield

\[
\frac2\pi\int_0^\infty\cos(tu_0)K_{it}(z)\,dt
=e^{-z\cosh u_0},\qquad z>0.
\tag{12}
\]

Multiplication by the finite exponential sum \(A_j(t)\) translates the rapidity variable and gives (10). The unrestricted coefficient \(\cos(tu_0)\) is bounded and nondecaying, so this atomic construction is outside a finite-total-variation spectral-coefficient assumption.

The exact inverse distribution is

\[
\rho_j=\sum_{d\mid j}(E_{j,d})_*\sigma,
\qquad \operatorname{supp}\rho_j\subset[j,\infty).
\tag{13}
\]

The pushforward is well-defined and tempered: composition of a Schwartz energy test function with \(E_{j,d}\) is a Schwartz rapidity test function. Derivatives produce powers of \(e^{|u|}\), absorbed by the rapid decrease of the original energy test function. The negative-spin coefficient equals the positive-spin coefficient in this construction.

**Theorem.** The spin-one transform \(\sigma\mapsto L_1\) is injective on even tempered distributions. Therefore all nonzero-spin inverse distributions (13) are fixed by the spin-one inverse distribution.

**Proof.** Here \(E_{1,1}(u)=\cosh u\), so

\[
L_1(y)=\langle\rho_1(E),e^{-2\pi yE}\rangle,
\qquad \rho_1=(\cosh)_*\sigma.
\tag{14}
\]

A tempered distribution supported on \([1,\infty)\) is uniquely determined by these Laplace values. Explicitly, its Laplace transform is holomorphic for positive real part. If it vanishes on the positive real axis, holomorphic uniqueness makes it vanish in that half-plane. Restricting to a vertical line gives the Fourier transform of an exponentially damped distribution, which then vanishes.

It remains to check that pushing an even distribution through \(\cosh\) loses no information, including at zero. Every compactly supported even smooth test function \(\psi(u)\) can be written as \(\phi(\cosh u)\) for a compactly supported smooth \(\phi\) on the energy line. Smoothness at \(E=1\) follows because an even smooth function is a smooth function of \(u^2\), and \((\operatorname{arcosh}E)^2\) is smooth in \(E-1\) there. Extend \(\phi\) smoothly below 1. Consequently \(\rho_1=0\) implies that \(\sigma\) annihilates every even test function; evenness also annihilates every odd test function. Hence \(\sigma=0\). \(\square\)

This statement excludes hidden spin-one nullmodes in (8). It is stronger than merely observing that each basis Eisenstein series has a nonzero first Fourier coefficient.

## Atomic arithmetic completion

Suppose the spin-one measure is a finite signed or complex atomic measure

\[
\nu_1=\sum_{k=1}^M b_k\delta_{E_k},\qquad E_k\ge1.
\]

Set \(u_k=\operatorname{arcosh}E_k\) and \(R_k=e^{u_k/2}\ge1\). The unique distribution in (8) realizing this data is

\[
\sigma=\sum_{k=1}^M\frac{b_k}{2}
(\delta_{u_k}+\delta_{-u_k}),
\qquad
\widehat\sigma(t)=\sum_{k=1}^M b_k\cos(tu_k).
\tag{15}
\]

At \(u_k=0\), the two halves combine into one mass \(b_k\). Equations (10)–(13), with the divisor involution, give

\[
\boxed{\quad
\rho_j=\sum_{k=1}^M b_k\sum_{d\mid j}
\delta_{\frac12((j/d)^2R_k^2+d^2/R_k^2)},
\qquad j\ge1.
\quad}
\tag{16}
\]

Thus arbitrary real \(E_k\ge1\) are allowed, and integer \(b_k\) propagate to integer coefficients in every nonzero spin. The same formula holds locally for an infinite locally finite atomic rapidity measure whenever that measure defines an even tempered distribution. Each fixed-spin pushforward remains locally finite because (10) is proper; bounded total energy involves only finitely many spins. This does not establish an atomic scalar sector or absolute all-temperature convergence for an infinite input.

For the finite input, the full modular function is explicitly

\[
\mathcal A_\sigma
=\frac12\sum_{k=1}^M b_k\bigl[F_{R_k}-(R_k+R_k^{-1})\bigr].
\tag{17}
\]

There is no further scalar-only modular freedom except an additive constant. To see this, a scalar-only modular function is \(G(y)\); invariance under \(S\) gives \(G(y)=G(y/(x^2+y^2))\). Varying real \(x\) makes \(G\) constant on every interval \((0,1/y]\), and these intervals exhaust the positive line.

For \(F=\mathcal A_\sigma+C\), the scalar inverse is therefore the scalar part of \(\frac12\sum_k b_k\Theta_{R_k}\), plus

\[
\sqrt2\left[C-\frac12\sum_kb_k(R_k+R_k^{-1})\right]
E^{-1/2}\,dE.
\tag{18}
\]

The normalization uses \(y^{-1/2}=\sqrt2\int_0^\infty E^{-1/2}e^{-2\pi yE}\,dE\). Atomicity forces the bracket in (18) to vanish. Accordingly the unique fully atomic completion in this class is

\[
\boxed{\quad F=\frac12\sum_{k=1}^M b_kF_{R_k}.\quad}
\tag{19}
\]

Its origin mass is \(\frac12\sum_kb_k\). If this vanishes and the result is nonzero, combine equal radii. The largest remaining radius satisfies \(R_*>1\), and its unique first scalar has shifted energy \(1/(2R_*^2)<1/2\), exactly as in the [circle gap theorem](../homogeneous-direction/README.md). Thus the unrestricted oscillatory spectral coefficients that realize finitely many spin-one atoms do not evade that theorem: arithmetic completion puts them back into its finite-circle subclass.

## One-sign spin-one obstruction

The distributional class admits an additional obstruction without finite radius support or a first radius moment.

**Proposition.** Suppose \(F=\mathcal A_\sigma+C\) has a nonnegative, nonzero spin-one inverse measure. Then \(F(iy)\) cannot tend to zero as \(y\to\infty\). More precisely, there are \(m>0\) and \(C_0<\infty\) such that

\[
\operatorname{Re}F(iy)\ge\frac m2\sqrt y-C_0.
\tag{20}
\]

The same conclusion with the sign reversed holds for a nonpositive, nonzero spin-one measure. Consequently a nonzero positive-gap homogeneous spectrum in this distributional Eisenstein class must have both positive and negative spin-one coefficients, even if signs in every other sector are unrestricted.

**Proof.** Injectivity through \(\cosh\) also preserves positivity in the reverse direction on even distributions. For any nonnegative rapidity test function, first take its even part and write it as \(\phi(\cosh u)\). The function \(\phi\) is nonnegative on \([1,\infty)\); its extension below 1 is irrelevant to the positive measure \(\rho_1\). Thus \(\sigma\) is a positive tempered measure. Such a measure has polynomial mass growth, as follows by testing it against rescaled nonnegative cutoff functions. In particular,

\[
\int_{\mathbb R}e^{-|u|/2}\,d\sigma(u)<\infty.
\tag{21}
\]

Write \(R=e^{|u|/2}\ge1\). Equation (6) gives \(F_R(iy)\ge R\), hence \(\Psi_u(iy)\ge-R^{-1}\) for all \(u\). Choose a compact interval \(K=[-U,U]\) of positive mass \(m=\sigma(K)\). On \(K\), the origin term in (1), whose terms are all positive at \(\tau=iy\), gives

\[
\Psi_u(iy)\ge\sqrt y-(R+R^{-1}).
\]

Integrating this bound on \(K\) and the bound \(-R^{-1}\) off \(K\) proves (20). Both negative terms are finite by compactness and (21). An additive modular constant changes only \(C_0\).

A signed spectral measure with a positive shifted gap \(b\), absolute thermal convergence, and no vacuum obeys \(F(iy)=O(\sqrt y\,e^{-2\pi by})\), with a harmless change in the implied constant after fixing one reference temperature. This contradicts (20). The zero spin-one case gives \(\sigma=0\) by injectivity, leaving only a modular constant; that constant also cannot have a nonzero positive-gap atomic inverse. \(\square\)

This is a constraint on a single spin sector in a defined distributional Eisenstein construction, rather than the elementary exclusion of a homogeneous spectrum positive in every spin. The scalar sector in the proposition was allowed to have either sign or a continuous component.

## Relation to the vacuum problem

The actual primary vacuum numerator is

\[
V_a(x,y)=e^{2\pi ay}
\left[1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y}\right].
\tag{22}
\]

For every \(a>0\), \(\sqrt yV_a\) grows exponentially at the cusp. The moderate-growth construction (8), with any modular constant added, cannot supply it. There is no restriction to rational \(a\) in this observation: every positive real \(a\) is outside the unsubtracted class.

If an affine construction first supplies the exact polar vacuum by a separate modular completion, the theorem applies only to an explicitly identified remainder of the form (8). Its spin-one inverse may then contain continuous terms inherited from that subtraction; the finite-atomic hypothesis must be checked on that remainder, not on the final target spectrum. An unrestricted cusp contribution changes the nonzero-spin arithmetic relation (16) and lies outside this classification.

The useful new output is the exact relation (13), its injectivity from spin one, the scalar obstruction (18), and the one-sign criterion (20). The earlier [atomic cusp boundary result](../atomic-cusp-boundary/REPORT.md) treats a different mechanism and is not re-proved here. The unresolved construction must coordinate the polar source, the scalar sector, and genuinely new cuspidal spin data, or leave the tempered rapidity class.

## Check

The independent [review](automorphic-review.md) passed the Fourier normalization, distributional kernel, spin-one injectivity, finite atomic completion, and one-sign obstruction. A separate reviewer checked the Fourier constants and divisor orientation. No mathematical correction remained after review; the source terminology was adjusted to distinguish the primary numerator from its invariant transform.

The divisor factor and the circle spectral identity were checked directly against the primary source cited above. The distributional theorem has an explicit proof, including the critical point of \(\cosh\) at zero and the modular constant ambiguity. Numerical checks of (12) with the divisor factor test \((j,R,y)=(1,1,0.3),(2,1.7,0.2),(6,2.3,0.12)\); the integral is truncated at \(t=60\). A bound for the omitted integral is

\[
\frac{2\tau(j)}{\pi\alpha}
K_0(2\pi jy\cos\alpha)e^{-60\alpha},\qquad 0<\alpha<\pi/2,
\]

using the contour-shift estimate for \(K_{it}\). These computations check normalization and the divisor-energy formula; they do not replace the analytic proofs.

These are exploratory numerical checks, not interval certificates. Using 40-decimal arithmetic, the three integral values were respectively \(0.1518358019806488868825\), \(0.06875189640670814576\), and \(0.01064470316024822477637\). They agreed with their finite divisor sums to the working precision; the largest reported discrepancy was \(9\times10^{-43}\). With \(\alpha=1.2\), numerical evaluation of each analytic omitted-tail bound was below \(2.74\times10^{-32}\). Replay with:

```sh
uv run --with mpmath python - <<'PY'
import mpmath as m

m.mp.dps = 40
case = [(1, '1', '.3'), (2, '1.7', '.2'), (6, '2.3', '.12')]
for j, radius_text, temperature_text in case:
    radius = m.mpf(radius_text)
    y = m.mpf(temperature_text)
    u = 2 * m.log(radius)
    z = 2 * m.pi * j * y
    divisor = [d for d in range(1, j + 1) if j % d == 0]

    def integrand(t):
        factor = sum(m.cos(t * m.log(m.mpf(j) / d**2))
                     for d in divisor)
        return factor * m.cos(t * u) * m.re(m.besselk(1j * t, z))

    integral = 2 / m.pi * m.quad(integrand, list(range(0, 61, 3)))
    finite_sum = sum(m.exp(-z * m.cosh(u + m.log(m.mpf(j) / d**2)))
                     for d in divisor)
    alpha = m.mpf('1.2')
    tail = (2 / m.pi * len(divisor) / alpha
            * m.besselk(0, z * m.cos(alpha)) * m.exp(-60 * alpha))
    print(j, radius, y, m.nstr(integral, 22),
          m.nstr(abs(integral - finite_sum), 5), m.nstr(tail, 5))
PY
```
