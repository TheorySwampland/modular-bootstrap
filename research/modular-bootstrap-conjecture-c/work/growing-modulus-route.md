# Growing spin modulus in the integer hierarchy

Date: 12 September 2026. This note extends the fixed-modulus conclusion in [graded-integer-route.md](graded-integer-route.md) to moduli growing with central charge and exterior degree. An exact Gaussian bound for the primary spin characteristic function combines with a permutation-cycle estimate. The result describes a range in which positive real-weight modular spectra already satisfy the projected integer tests. It does not establish joint integrality, a modular counterexample, or Conjecture C.

## Setup

Assume the full positive real-weight torus relaxation with integer spin, strictly positive nonvacuum chiral weights, all-temperature convergence and exact modular crossing. Suppose a family has a lower primary gap

\[
g\geq(1/12+\varepsilon)c,\qquad
a=(c-1)/12,\qquad c\longrightarrow\infty,
\tag{1}
\]

for a fixed \(\varepsilon>0\). Fix \(0<y<\sqrt3/2\), and use

\[
\begin{aligned}
M&=\int e^{-2\pi y\Delta}\,d\mu,\\
p_J&=M^{-1}\int_{J_\alpha=J}e^{-2\pi y\Delta}\,d\mu,\\
\phi(x)&=\sum_{J\in\mathbb Z}p_Je^{2\pi iJx},
\qquad -1/2\leq x\leq1/2.
\end{aligned}
\tag{2}
\]

The underlying positive measure need not have integer multiplicities. Constants below can depend on the fixed gap margin and temperature, but are uniform over these spectra. The arguments also work uniformly on fixed compact temperature intervals inside the stated open range.

Put \(\beta=2\pi y\), \(L=e^{-\beta g}\), and

\[
P_n(x)=\int e^{-n\beta\Delta}e^{2\pi inJx}\,d\mu,
\qquad
\delta=L/M.
\tag{3}
\]

Define the raw exterior coefficient and its projection to total spin modulo an integer \(m\geq1\) by

\[
\begin{aligned}
\exp\!\left[\sum_{n\geq1}\frac{(-1)^{n-1}}nP_n(x)t^n\right]
&=\sum_{k\geq0}\mathcal E_k(x)t^k,\\
\mathcal E_k^{[r]}
&=\frac1m\sum_{j=0}^{m-1}
\mathcal E_k(j/m)e^{-2\pi irj/m}.
\end{aligned}
\tag{4}
\]

All angular Fourier series at a fixed degree converge absolutely, as proved in the linked graded note. In particular, these projected coefficients are real even before their positivity has been established. The spin multiplier in \(P_n\) is \(nJ\).

## An exact Gaussian bound with unit prefactor

The [central local spin law](angular-integral-route.md) supplies constants \(b>0,C\geq1,\kappa>0\) such that, for sufficiently large \(a\),

\[
p_J\geq b/\sqrt a\quad (|J|\leq\sqrt a,\ J\in\mathbb Z),
\qquad
|\phi(x)|\leq C e^{-\kappa ax^2}
\quad(|x|\leq1/2).
\tag{5}
\]

The fixed prefactor in the second bound can be removed.

**Lemma.** There is \(\lambda>0\) such that every sufficiently large member of the family obeys the exact inequality

\[
|\phi(x)|\leq e^{-\lambda ax^2},
\qquad |x|\leq1/2.
\tag{6}
\]

Choose a fixed \(T\geq1\) with \(T^2\geq2\log C/\kappa\). On \(|x|\geq T/\sqrt a\), (5) is at most \(e^{-\kappa ax^2/2}\).

For the remaining interval, choose \(0<\eta_0\leq\min(1,1/(4T))\) and \(N=\lfloor\eta_0\sqrt a\rfloor\). Let \(J'\) be an independent copy of \(J\). Positivity gives

\[
\begin{aligned}
1-|\phi(x)|^2
&=\sum_{j,\ell}p_jp_\ell[1-\cos(2\pi x(j-\ell))]\\
&\geq\frac{8b^2x^2}{a}
\sum_{j,\ell=-N}^N(j-\ell)^2.
\end{aligned}
\tag{7}
\]

Indeed, for the retained pairs \(|2\pi x(j-\ell)|\leq\pi\), and \(1-\cos t\geq2t^2/\pi^2\) on that interval. The finite sum is

\[
\sum_{j,\ell=-N}^N(j-\ell)^2
=\frac23N(N+1)(2N+1)^2
\geq\frac83N^4.
\tag{8}
\]

For large \(a\), \(N\geq\eta_0\sqrt a/2\), so (7) is at least \(dax^2\), where \(d=4b^2\eta_0^4/3>0\). Therefore \(|\phi(x)|\leq e^{-dax^2/2}\). Taking \(\lambda=\min(d/2,\kappa/2)\) proves (6). No moment derivative, parity assumption or asymptotic raising to an unbounded power was used.

## Mixing of total spin modulo a growing integer

Let \(\pi_{f,r}\) be the probability that the sum of \(f\geq1\) independent spins of law \(p\) is \(r\) modulo \(m\). Exact finite Fourier inversion and (6) give

\[
\left|m\pi_{f,r}-1\right|
\leq\Theta(\lambda af/m^2),
\qquad
\Theta(t)=2\sum_{j=1}^{\infty}e^{-tj^2}.
\tag{9}
\]

The negative frequencies are represented in \([-1/2,1/2]\); the right side overcounts a possible single endpoint and so is a valid uniform bound. Since \(j^2\geq j\),

\[
\Theta(t)\leq\frac{2e^{-t}}{1-e^{-t}}.
\tag{10}
\]

Fix \(\eta>0\) so small that

\[
\eta^2\leq\frac{\lambda}{2\log9}.
\tag{11}
\]

Whenever \(m\leq\eta\sqrt{ak}\), (9)–(11) imply

\[
\frac3{4m}\leq\pi_{k,r}\leq\frac5{4m},
\qquad
\pi_{f,r}\leq\frac5{4m}\quad(f\geq k/2,\ f\geq1).
\tag{12}
\]

These hold for every positive integer \(k\), without any upper degree restriction. They refer to ordinary independent-spin convolution, not yet to the exterior coefficient.

## Permutation cycle remainder

For a permutation \(\sigma\in S_k\), let \(f(\sigma)\) be its number of fixed points and let

\[
q(\sigma)=k-\#\{\text{cycles of }\sigma\}
\]

be its cycle defect. The exact cycle expansion is

\[
k!\,\mathcal E_k(x)
=\sum_{\sigma\in S_k}(-1)^{q(\sigma)}
\prod_{B\ {\rm cycle\ of}\ \sigma}P_{|B|}(x).
\tag{13}
\]

This follows by counting permutations with a prescribed list of cycle lengths in the exponential in (4). It is a finite identity, valid for all the positive measures in the setup.

Each \(P_n/M^n\) has nonnegative Fourier coefficients with total mass at most \(\delta^{n-1}\). Consequently the normalized product associated with \(\sigma\) is a positive angular measure of total mass at most \(\delta^{q(\sigma)}\), convolved with \(f(\sigma)\) independent copies of \(p\). The identity permutation contributes exactly \(\pi_{k,r}\) after projection.

The total cycle majorant is

\[
\sum_{\sigma\in S_k}z^{q(\sigma)}
=\prod_{j=0}^{k-1}(1+jz).
\tag{14}
\]

One can prove (14) inductively by inserting the last symbol either as its own cycle, leaving the defect unchanged, or into one of the \(k-1\) existing cycle positions, increasing the defect by one.

Write

\[
R_k=e^{k(k-1)\delta/2}-1.
\tag{15}
\]

If \(m\leq\eta\sqrt{ak}\), all nonidentity permutations with \(f(\sigma)\geq k/2\) contribute in absolute value at most \(5R_k/(4m)\) to \(k!\mathcal E_k^{[r]}/M^k\), by (12) and (14).

It remains to bound permutations with fewer fixed points. Define

\[
T_k=\sum_{\substack{\sigma\in S_k\\f(\sigma)<k/2}}
\delta^{q(\sigma)}.
\tag{16}
\]

Every nontrivial cycle of length \(n\) contributes \(n-1\geq n/2\) to the defect. Thus \(f(\sigma)<k/2\) implies \(q(\sigma)>k/4\). For \(0<\delta<1\),

\[
T_k\leq
\delta^{k/8}\prod_{j=0}^{k-1}(1+j\sqrt\delta)
\leq\delta^{k/8}\exp(k^2\sqrt\delta/2).
\tag{17}
\]

Suppose now that

\[
k^2\delta\leq1,\qquad \delta\leq e^{-8}.
\tag{18}
\]

Then \(k^2\sqrt\delta\leq k\). For \(k\geq8\),

\[
\sqrt k\,T_k
\leq\sqrt k\,\delta^{k/8}e^{k/2}
\leq\sqrt8\,e^4\delta.
\tag{19}
\]

For the last inequality, the logarithmic derivative of \(\sqrt t\,\delta^{t/8}e^{t/2}\) is \(1/(2t)+(\log\delta)/8+1/2<0\) for \(t\geq8\), under (18). Its maximum is its value at eight. For \(2\leq k\leq7\), every term in (16) has defect at least one, so \(T_k\leq k!\delta\). These finitely many cases combine with (19) to give an absolute constant \(C_0\) such that

\[
\sqrt k\,T_k\leq C_0\delta
\quad(k\geq2).
\tag{20}
\]

For \(k=1\), \(T_k=R_k=0\). In particular, \(mT_k\leq\eta C_0\sqrt a\,\delta\) throughout the mixing range.

## Positive exterior coefficients in a growing range

Combining the identity contribution, the two cycle classes and (12) gives the explicit lower bound

\[
\boxed{
\mathcal E_k^{[r]}
\geq\frac{M^k}{mk!}
\left[\frac34-\frac54R_k-C_1\sqrt a\,\delta\right]
}
\tag{21}
\]

whenever \(m\leq\eta\sqrt{ak}\) and (18) holds; \(C_1=\eta C_0\) is sufficient. For \(k=1\), (12) gives the stronger bound without either remainder.

Unlike a direct pointwise majorant followed by Fourier sampling, (21) does not lose a factor \(m\) on \(R_k\). The fixed points in most permutation terms retain the same spin mixing as the identity term. The few-fixed-point terms have a large cycle defect and are controlled separately by (20).

The hot thermal law gives

\[
\delta\leq e^{-\rho_yc+o(c)},
\qquad
\rho_y=\frac{\pi}{6y}+2\pi\varepsilon y>0.
\tag{22}
\]

Hence every residue coefficient is strictly positive for sufficiently large \(c\), uniformly along any schedules satisfying

\[
m(c)\leq\eta\sqrt{a\,k(c)},\qquad
k(c)^2\delta(c)\longrightarrow0.
\tag{23}
\]

The conclusion is uniform for every \(k\) in a whole band

\[
\max\!\left(1,\left\lceil\frac{m(c)^2}{\eta^2a}\right\rceil\right)
\leq k\leq K(c),
\qquad
K(c)^2\delta(c)\longrightarrow0,
\tag{24}
\]

whenever that band is nonempty. A sufficient upper-degree condition is \(\limsup c^{-1}\log K(c)<\rho_y/2\).

For example, exponential schedules with \(\log m/c\to\mu\) and \(\log k/c\to\sigma\) satisfy the conditions if

\[
0\leq2\mu<\sigma<\rho_y/2.
\tag{25}
\]

Thus some exponentially growing moduli, with any rate \(\mu<\rho_y/4\), are included by a compatible degree choice. The exact inequalities (23) also include constant and polynomial schedules not described by strict exponential-rate inequalities.

In the same mixing range, the two-sided estimate is

\[
\left|\frac{mk!\mathcal E_k^{[r]}}{M^k}-1\right|
\leq\Theta(\lambda ak/m^2)+\frac54R_k+\eta C_0\sqrt a\,\delta.
\]

Thus if \(m^2/(ak)\to0\) in addition to \(k^2\delta\to0\), the sharper identity bound (9) and the same cycle estimates give

\[
\mathcal E_k^{[r]}=
\frac{M^k}{mk!}[1+o(1)]
\tag{26}
\]

uniformly in the residue. At a fixed positive ratio \(m/\sqrt{ak}\), only the stated bounds are asserted; uniform equipartition is not inferred from (21).

## Scope and verification

This is an automatic-positivity theorem for projected exterior coefficients of the positive real-weight modular relaxation under a fixed violating gap. For a modulus growing faster than \(\sqrt a\), the guaranteed band need not start at degree one. Positivity in that band therefore does not imply that the entire initial hierarchy passes. Lower degrees at the same modulus, moduli larger than the proved mixing scale, individual total-spin coefficients, other temperature regimes and other joint integer inequalities remain outside the conclusion.

The exact joint integrality theorem in the linked graded note is unchanged. No finite band, even at an exponentially growing modulus, establishes integer multiplicity or excludes an admissible torus spectrum. The result narrows the resource scales on which this particular projection can supply a new contradiction.

The proof uses only the reviewed thermal and central spin laws, finite Fourier inversion and explicitly derived cycle estimates. No external classification theorem, numerical optimizer or asymptotic differentiation is used. An independent full-artifact review accepted the Gaussian lemma, Fourier estimate, uniform degree band and exponential-rate scope. A separate cycle-algebra review accepted the permutation normalization, fixed-point convolution bound, large-defect tail and the two-sided asymptotic. The displayed remainder before (26) makes that asymptotic explicit. The lead checked the entire derivation; the improved long-cycle estimate was also independently obtained in the parallel individual-spin investigation.
