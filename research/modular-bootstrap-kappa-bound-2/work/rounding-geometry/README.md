# The interpolation geometry of a rounding residual

The favorable [finite rounding-zonotope bound](../correlated-integerization/README.md) does not follow from Cardy-size multiplicities alone. This note identifies the physical energy inverse with an explicit interpolation operator and proves a lower bound for a particular **actual weight-rounding direction**, using both terms of the thermal crossing kernel. On a specified square grid, that direction eventually forces a large negative linear energy displacement even if the integer block multiplicities grow at any fixed Cardy rate.

The conclusion is about the linear predictor and the local correction criterion built from it. It is not nonlinear nonexistence, does not exclude an overcomplete reservoir, and does not assert that a fixed exact vacuum solution has the unfavorable fractional weights used in the probe. For general fractional weights, the same calculation gives an explicit cancellation condition. That source condition, rather than an arbitrary inverse norm, is the remaining quantity to test.

All energies are the shifted energy in [the problem](../../input/problem.md). Put \(\lambda=2\pi\).

## Energy motion as interpolation

Fix an even integer \(m\ge2\), and set

\[
\Delta={\log2\over2\pi},\qquad H=10m,
\qquad E_j=H+j\Delta\quad(0\le j<m).
\tag{1}
\]

Choose the \(m\) Chebyshev zeros on \([3/5,5/8]\):

\[
q_i={49\over80}+{1\over80}
\cos{(2i+1)\pi\over2m},\qquad
t_i={-\log2\over\log q_i},\quad 0\le i<m.
\tag{2}
\]

Then \(4/3<t_i<3/2\), so both thermal heights \(t_i\) and \(1/t_i\) lie strictly above \(1/2\). These are genuine thermal observations in the one-cap lens for \(s=1/2\).

Use the actual reduced thermal crossing column

\[
k_t(E)=\sqrt t\,e^{-\lambda tE}
-t^{-1/2}e^{-\lambda E/t}.
\tag{3}
\]

Let \(N_j>0\) be the integer total multiplicity at \(E_j\), and allow its energy to move by \(h_j\). Spin does not enter these thermal rows. If several spins share \(E_j\), \(N_jh_j\) can instead denote the multiplicity-weighted sum of their energy motions. A lower bound on their average motion still forces at least one such motion to be as negative.

Consider a real source whose weight at \(E_0\) is \(N_0+\delta\), where \(0<\delta<1\), and whose other displayed weights are already integers. Any additional fixed part of the source cancels from its rounding residual. Flooring this one weight produces \(-\delta k_{t_i}(H)\). Its exact linear energy correction is

\[
\sum_{j=0}^{m-1}N_j\partial_Ek_{t_i}(E_j)h_j
=\delta k_{t_i}(H).
\tag{4}
\]

Define

\[
p(q)=\sum_{j=0}^{m-1}N_jh_jq^j,
\quad r_i=2^{-t_i},
\quad c_i=t_i e^{-\lambda H(t_i-1/t_i)}.
\tag{5}
\]

Factoring the two exponentials in (3) gives the exact, unapproximated system

\[
\boxed{
p(q_i)-t_i^2c_i p(r_i)
=-\delta {t_i\over\lambda}(1-c_i).
}
\tag{6}
\]

Thus the inverse is a polynomial interpolation problem with a small reflected evaluation. The second modular term has not been discarded. Without the reflected term, the polynomial is the interpolant of

\[
-\delta f(q),\qquad
f(q)={\Delta\over-\log q}={t(q)\over\lambda}.
\tag{7}
\]

## Reciprocal logarithm

For \(0<q<1\),

\[
\boxed{
{1\over-\log q}
={1\over1-q}
-\int_0^\infty
{du\over(q+u)[(\log u)^2+\pi^2]}.
}
\tag{8}
\]

A short derivation uses the principal logarithm on the slit plane. The function

\[
g(z)={1\over\log z}-{1\over z-1}
\]

is regular at \(z=1\). Apply Cauchy's formula on a keyhole contour around the negative axis. Its large-circle contribution tends to zero like \(1/\log R\), and the small-circle contribution tends to zero. Across \(-u\), the logarithm's two values are \(\log u\pm i\pi\), whose reciprocal jump is \(-2\pi i/[(\log u)^2+\pi^2]\). The resulting Stieltjes representation for \(g\) is (8). All integrals in (8) converge.

Let \(I_m\) interpolate at the nodes (2). Its coefficient of \(q^{m-1}\) is the divided difference on those nodes. For the constant source and even \(m\), (8) yields

\[
\begin{aligned}
[q^{m-1}]I_m f
&=\Delta\left[
{1\over\prod_i(1-q_i)}
+\int_0^\infty
{du\over\prod_i(q_i+u)[(\log u)^2+\pi^2]}
\right]\\
&\ge\Delta\left({5\over2}\right)^m.
\end{aligned}
\tag{9}
\]

The sign matters: \(m-1\) is odd, so the Stieltjes term adds to the pole term. This is a lower bound on the preimage of the specified rounding column, rather than a lower bound obtained by choosing an arbitrary output vector after inspecting the inverse.

## Controlling the reflected term

Equip polynomials of degree below \(m\) with the supremum norm on \([0,1]\). The Chebyshev node polynomial is

\[
P_m(q)=2^{1-m}80^{-m}T_m(80q-49).
\]

At its roots,

\[
|P_m'(q_i)|\ge m\,160^{-(m-1)}.
\]

For \(q\in[0,1]\), every numerator factor in a Lagrange cardinal polynomial has absolute value at most \(5/8\). Therefore

\[
\|I_m v\|_{[0,1]}\le100^{m-1}\max_i|v_i|,
\qquad
|[q^{m-1}]I_m v|\le160^{m-1}\max_i|v_i|.
\tag{10}
\]

Also \(0<r_i<2/5\), and

\[
c_i\le {3\over2}e^{-35\pi m/3},\qquad
t_i^2c_i\le {27\over8}e^{-35\pi m/3}.
\tag{11}
\]

Define the reflected interpolation operator

\[
Tp=I_m\{t_i^2c_i p(r_i)\}.
\]

It has norm at most

\[
\alpha_m={27\over8}100^{m-1}e^{-35\pi m/3}<1.
\tag{12}
\]

Thus (6) has a unique solution. Let \(p_0=-\delta I_m f\). Since \(f(q_i)\le3/(4\pi)<1/4\),

\[
\|p-p_0\|_{[0,1]}
\le {\delta\over4}100^{m-1}
{\alpha_m+(3/2)e^{-35\pi m/3}\over1-\alpha_m}.
\tag{13}
\]

Combining (10) and (13) gives

\[
|[q^{m-1}](p-p_0)|
\le {\delta\over4}160^{m-1}100^{m-1}
{\alpha_m+(3/2)e^{-35\pi m/3}\over1-\alpha_m}
< {\delta\Delta\over2}\left({5\over2}\right)^m.
\tag{14}
\]

For completeness, no delicate constants enter the last inequality. Using \(\pi>3\), \(\log100<5\), \(\log16000<10\), and \(27/8<e^2\), one has \(\alpha_m\le e^{-28m}\) and \((3/2)e^{-35\pi m/3}\le e^{-34m}\). The left side of (14) is at most \((\delta/2)e^{-17m}\). On the right, \(\Delta>1/16\), so the strict comparison follows already for \(m\ge2\).

Consequently the actual thermal Jacobian is invertible, and its unique preimage obeys

\[
\boxed{
h_{m-1}\le
-{\delta\Delta\over2N_{m-1}}
\left({5\over2}\right)^m.
}
\tag{15}
\]

## Physical meaning

Hold the fractional part \(\delta>0\) fixed as \(m\) grows; \(\delta=1/2\) suffices. Suppose the available integer block at the last energy has any fixed Cardy-type upper bound

\[
N_{m-1}\le C(1+E_{m-1})^d e^{c\sqrt{E_{m-1}}},
\tag{16}
\]

where the constants may depend on the fixed central-charge parameter \(a\), but not on \(m\). Since \(E_{m-1}<11m\), the magnitude in (15) eventually exceeds \(E_{m-1}-b\). The unique linear correction would then place its last block below the required gap. If that energy carries several spins, at least one block has an equally negative displacement and leaves the allowed region as well.

The same conclusion holds under any uniform subexponential bound in energy. One can also let \(\delta=\delta_m\) vary provided \(\log(1/\delta_m)=o(m)\); unrestricted shrinking fractional parts need not cause this failure. In particular, if these multiplicities are bounded by the atoms of one fixed all-temperature positive seed, then

\[
N_{m-1}\le P_\mu(t)e^{2\pi tE_{m-1}}
\]

for every fixed \(t>0\). Choose \(t\) sufficiently small compared with \(\log(5/2)/(22\pi)\), and the exponential factor in (15) still wins. This argument uses a fixed seed or uniform all-temperature bounds; a single cap on varying finite candidates does not imply this subexponential bound.

The obstruction concerns a square reserve with the specified distinct energies and thermal observations. The source discrepancy is just removal of one fractional atom, \(0<\delta<1\), and hence belongs to the usual integer-rounding zonotope. Therefore Cardy-scale degeneracy by itself cannot establish a uniform admissible energy predictor for **all** rounding patterns on these grids.

A large negative predictor is not a proof that the nonlinear equations have no admissible root. The nonlinear problem may require substantial rearrangement, more energy locations, or additional directions. Moreover, a thermal transport norm may assign very small cost to a large displacement in this distant tail; that does not make the displayed negative linear displacement a feasible local energy update. The statement does not revive a blanket fixed-corridor assumption for all possible constructions.

## What a correlated source must cancel

Let \(d_j\) be a general signed discrepancy between the real and rounded weights, and put

\[
P(q)=\sum_{j=0}^{m-1}d_jq^j.
\]

The exact replacement for (6) is

\[
p(q_i)-t_i^2c_i p(r_i)
=-f(q_i)[P(q_i)-c_iP(r_i)].
\tag{17}
\]

In the unreflected interpolation, the leading coefficient is the negative of

\[
\boxed{
\mathcal L_m(P)=\Delta\left[
{P(1)\over\prod_i(1-q_i)}
+\int_0^\infty
{P(-u)\,du\over\prod_i(q_i+u)[(\log u)^2+\pi^2]}
\right]
\quad(m\text{ even}).
}
\tag{18}
\]

To verify it, divide \(P(q)\) by \(1-q\) and by \(q+u\). The polynomial quotients have degree at most \(m-2\) and disappear from the \((m-1)\)-st divided difference. The remainders are respectively \(P(1)\) and \(P(-u)\). Although the second integral contains a polynomial of degree up to \(m-1\), it converges at infinity like \(du/[u(\log u)^2]\) in the highest-degree case, and also converges at zero.

For \(D=\sum_j|d_j|\), one has \(\|P\|_{[0,1]}\le D\), and exactly the estimate (14), with \(\delta\) replaced by \(D\), bounds the reflected correction to the leading coefficient. In particular, its bound is at most \((D/2)e^{-17m}\).

Thus a local energy-motion rule requiring \(|h_{m-1}|\le L_m\) must satisfy the explicit source-dependent necessary condition

\[
\boxed{
|\mathcal L_m(P)|
\le N_{m-1}L_m+{D\over2}e^{-17m}.
}
\tag{19}
\]

This condition is directly checkable from the fractional source weights. It is not a norm bound on an unspecified residual. With floor discrepancies \(d_j\ge0\), the first term in (18) has one sign. If every odd-index discrepancy vanishes, then \(P(-u)\ge0\), so the integral has the same sign and no cancellation is available. For general floor discrepancies, avoiding the exponential term requires a compensating alternating Stieltjes integral. Cardy growth estimates for the underlying real weights do not, by themselves, estimate their fractional parts or establish that cancellation.

Balanced rounding could target (19), but satisfying one leading-coefficient condition does not control the other coefficients or all future observations. Conversely, an overcomplete physical reserve need not use this square interpolant at all. Those are genuine ways this obstruction can be avoided. The result identifies the source correlation or additional reserve geometry that a uniform construction would have to prove, rather than supplying a new all-stage theorem.

## A finite vacuum embedding

The unfavorable discrepancy can occur inside a positive finite fiber of the prescribed vacuum equations. The [Arb verifier](embed.py) uses \(a=30\), the exact scalar gap pin \((E,J,d)=(6,0,1)\), and the eight temperatures (2) with \(m=8\). It adds the scalar probe

\[
E_j=80+j\Delta,\qquad
d_0=3/2,\quad d_j=1\ (1\le j\le7),
\]

and eight positive real background weights at the rational energies

\[
97/2,\ 49,\ 113/2,\ 57,\ 129/2,\ 65,\ 74,\ 149/2.
\]

Define the background weights as the unique solution of the eight exact thermal equations

\[
V(t_i)-V(1/t_i)+k_{t_i}(6)
+\sum_{\ell=0}^7w_\ell k_{t_i}(F_\ell)
+\sum_{j=0}^7d_jk_{t_i}(E_j)=0,
\qquad
V(t)=\sqrt t\,e^{60\pi t}(1-e^{-2\pi t})^2.
\]

Validated Arb linear solves certify invertibility and positive weights. This analytic definition specifies exact real weights; the decimal balls in [the background table](embedding-background.csv) enclose them. The saved [certificate](embedding-certificate.json) also verifies the exact gap, purity, and the canonical one-cap inequality

\[
{P(1/2)\over M_{30,6,2}(0)}<1.88\times10^{-8},
\qquad
M_{30,6,2}(0)
={\sqrt2\,[V(2)-V(1/2)]\over1-2e^{-18\pi}}.
\]

All primary spins are zero and all energies other than the protected pin exceed \(6\). Finite support gives convergence at every temperature. The real background is fixed while the probe weight \(3/2\) is floored to \(1\); the eight now-unit probe blocks alone form the energy reserve. The exact physical Jacobian has the unique linear predictor

\[
h_7\in(-108.744,-108.743),
\qquad
E_7+h_7\in(-27.972,-27.970).
\]

Thus this actual rounding residual in the finite vacuum fiber has an inadmissible restricted linear predictor. The direct Arb calculation is sharper here than the deliberately coarse asymptotic bound (15). The background remains real, the eight observations are thermal only, and the example does not claim full modular crossing, an integer completed spectrum, or nonlinear nonexistence. Unfreezing the positive background supplies additional directions; the example does not exclude their use. The analytic large-\(m\) theorem and this finite vacuum embedding are distinct statements: the latter does not construct the former's adverse fractional pattern in an exact vacuum fiber for every \(m\).

From the repository root, the saved verification is reproduced by

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/rounding-geometry/embed.py --output-dir /tmp/modular-rounding-replay
```

The normal verification reads the fixed [rational support](embedding-support.csv); it does not run a floating-point optimizer. The optional `--discover` flag repeats the support search before validated verification. Output files bind the source and support hashes. [Independent review](review.md) checks the analytic transfer and the numerical certificate separately.
