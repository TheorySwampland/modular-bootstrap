# Integer transform route

Date: 11 September 2026. Scope: the exact positive integer torus spectrum in the [authoritative Conjecture C](../input/source/notes/conjectures/conjectures.tex). The concrete new estimate below is a lower bound on a quadratic spectral average at every averaging scale. Standard Fourier-quasicrystal classification does not transfer to this spectrum: its unweighted positive counting measure is provably not tempered. Neither observation decides C.

## Setup

Write

$$
a=\frac{c-1}{12},\qquad
\Delta_\alpha=h_\alpha+\bar h_\alpha,\qquad
J_\alpha=h_\alpha-\bar h_\alpha\in\mathbb Z,
$$

and group identical weight pairs before assigning their multiplicity \(d_\alpha\in\mathbb Z_{>0}\). Thus \((\Delta_\alpha,J_\alpha)\) are distinct. For \(y>0\), set

$$
M(y)=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha},
\qquad
A_y(t,x)=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}
e^{2\pi i(t\Delta_\alpha+xJ_\alpha)}.
\tag{1}
$$

The sum converges absolutely and uniformly for real \(t,x\), with \(|A_y(t,x)|\leq M(y)<\infty\). The variable \(x\) is periodic with period one. The variable \(t\) phases the dimension, and is not a physical angular chemical potential.

## An integer lower bound at every averaging scale

For \(T>0\), define the normalized triangular average

$$
\mathcal I_T(y)=\frac1T\int_{-T}^{T}
\left(1-\frac{|t|}{T}\right)
\int_{-1/2}^{1/2}|A_y(t,x)|^2\,dx\,dt.
\tag{2}
$$

The normalization makes the time weight integrate to one. Expanding the square is justified by the finite absolute sum \(M(y)^2\). Angular integration retains only equal spins. The time transform is

$$
\frac1T\int_{-T}^{T}
\left(1-\frac{|t|}{T}\right)e^{2\pi it\omega}\,dt
=\operatorname{sinc}^2(\pi T\omega),
\qquad \operatorname{sinc}z=\frac{\sin z}{z}.
\tag{3}
$$

Consequently

$$
\begin{aligned}
\mathcal I_T(y)
={}&\sum_{\alpha,\beta:J_\alpha=J_\beta}
d_\alpha d_\beta e^{-2\pi y(\Delta_\alpha+\Delta_\beta)}
\operatorname{sinc}^2\!\bigl(\pi T(\Delta_\alpha-\Delta_\beta)\bigr)\\
\geq{}&\sum_\alpha d_\alpha^2e^{-4\pi y\Delta_\alpha}\\
\geq{}&M(2y).
\end{aligned}
\tag{4}
$$

Every off-diagonal summand in the first line is nonnegative. The last inequality uses \(d_\alpha^2\geq d_\alpha\), hence the unit lower bound on a nonzero integer multiplicity. In particular,

$$
\boxed{\quad
\frac{\mathcal I_T(y)}{M(y)^2}
\geq\frac{M(2y)}{M(y)^2},
\qquad y,T>0.
\quad}
\tag{5}
$$

The estimate is valid for the complete infinite spectrum and needs no lower bound on energy spacings. It also holds for arbitrary real multiplicities bounded below by one; it uses this consequence of integrality rather than its full arithmetic content. For unrestricted positive real weights, the replacement of \(d_\alpha^2\) by \(d_\alpha\) is unavailable.

A Gaussian time average gives the same inequality. Replacing the time weight in (2) by

$$
\frac1T e^{-\pi t^2/T^2},\qquad t\in\mathbb R,
$$

replaces the last factor in the first line of (4) by
\(e^{-\pi T^2(\Delta_\alpha-\Delta_\beta)^2}\). This is again nonnegative and equals one on the diagonal. The triangular version requires an upper estimate only on the finite interval \([-T,T]\); the Gaussian version is sometimes simpler to transform.

Dominated convergence in (4) gives the exact plateau

$$
\lim_{T\to\infty}\mathcal I_T(y)
=\sum_\alpha d_\alpha^2e^{-4\pi y\Delta_\alpha}.
\tag{6}
$$

Distinct pairs with equal spin have distinct dimensions, so only the diagonal survives. A uniform rate of convergence in (6) would require further information about nearby same-spin dimensions. No such rate is needed in (4).

For a hypothetical violating sequence with fixed \(\varepsilon>0\),

$$
g\geq\left(\frac1{12}+\varepsilon\right)c,
\qquad c\longrightarrow\infty,
\tag{7}
$$

[thermal-control.md](thermal-control.md) gives, for fixed \(0<s<1\),

$$
\frac1c\log M(s)\longrightarrow
f(s)=\frac\pi6(s^{-1}-s).
\tag{8}
$$

Thus for fixed \(0<y<1/2\),

$$
\boxed{
\frac1c\log\frac{M(2y)}{M(y)^2}
\longrightarrow f(2y)-2f(y)=-\frac{\pi}{4y}.
}
\tag{9}
$$

Equation (5) therefore supplies an explicit exponential floor, uniform in any choice of \(T=T(c)>0\). It would contradict an independently proved upper bound with a strictly smaller exponential rate. No such upper bound is established here.

The distinction from the physical angular theorem matters. In chiral variables, the phase in (1) assigns real parts \(x+t\) and \(x-t\) to the left and right variables. Except at \(t=0\), they do not describe conjugate torus moduli. Analytic continuation of crossing is available, but the positive physical-temperature bounds do not automatically give small values of this average. Bohr almost periodicity of (1) at fixed \(y\) also supplies no uniform large-\(c\) recurrence scale.

## The coherent peak limits the integer estimate

There is a stronger lower bound at moderate averaging times which uses arbitrary positive weights. It shows why (5) does not add an exponential obstruction in that regime.

Let \(\varphi(y)=\log M(y)\) and denote the canonical mean dimension by \(\langle\Delta\rangle_y\). Convexity gives

$$
\langle\Delta\rangle_y=-\frac{\varphi'(y)}{2\pi}
\leq\frac{\varphi(y/2)-\varphi(y)}{\pi y}
=O_{\varepsilon,y}(c),
\qquad 0<y<1,
\tag{9a}
$$

where the last estimate follows from (8). Because \(|J_\alpha|\leq\Delta_\alpha\),

$$
|A_y(t,x)-M(y)|
\leq2\pi(|t|+|x|)M(y)\langle\Delta\rangle_y.
\tag{9b}
$$

For all sufficiently large \(c\), choose a fixed \(\kappa>0\), depending on \(y,\varepsilon\), small enough that \(|A_y(t,x)|\geq M(y)/2\) on the square \(|t|,|x|\leq\kappa/c\). For \(T\geq2\kappa/c\), both normalized time weights are bounded below by a fixed positive multiple of \(T^{-1}\) on that square. Integrating over it proves

$$
\boxed{
\frac{\mathcal I_T(y)}{M(y)^2}
\geq\frac{C_{\varepsilon,y}}{c^2T},
\qquad T\geq2\kappa/c.
}
\tag{9c}
$$

For \(0<T<2\kappa/c\), restrict the time integral instead to \(|t|\leq T/2\) and retain \(|x|\leq\kappa/c\). This rectangle remains inside the coherent square. The normalized triangular or Gaussian weight assigns it a fixed positive time mass, so the average is at least \(C_{\varepsilon,y}/c\). Combining the two cases, both windows satisfy

$$
\boxed{
\frac{\mathcal I_T(y)}{M(y)^2}
\geq C_{\varepsilon,y}
\min\!\left(\frac1c,\frac1{c^2T}\right),
\qquad T>0.
}
\tag{9d}
$$

Together with the upper bound one, this implies a zero exponential rate whenever \(\log T=o(c)\). For \(0<y<1/2\), the resulting lower bound is exponentially larger than the integer floor (9). More generally, the coherent peak still dominates that floor if
\(\limsup c^{-1}\log T<\pi/(4y)\).

Thus these window inequalities do not add a leading exponential restriction at subexponential averaging scales. To make the integer floor stronger than this elementary positive-weight peak bound would require exponentially long averaging, at least at the displayed rate. No sufficient upper bound at that scale is available here.

## The counting measure is not tempered

This obstruction is already forced at each fixed \(c>1\), without a violating gap or integer multiplicities. Let

$$
v(y)=(1-e^{-2\pi y})^2.
$$

Exact thermal \(S\) invariance gives

$$
M(y)=y^{-1}e^{2\pi a(1/y-y)}
[v(1/y)+M(1/y)]-v(y).
\tag{10}
$$

Since each nonvacuum dimension is positive, dominated convergence using one finite thermal moment gives \(M(1/y)\to0\) as \(y\downarrow0\). Since \(a>0\),

$$
\boxed{
M(y)\sim y^{-1}e^{2\pi a/y},
\qquad y\downarrow0,\quad c>1\text{ fixed}.
}
\tag{11}
$$

Consider the positive counting measure on the dimension line,

$$
\nu_\Delta=\sum_\alpha d_\alpha\delta_{\Delta_\alpha}.
$$

A positive tempered measure has polynomial mass on balls. If
\(\nu_\Delta([0,R])\leq C(1+R)^N\), integration by parts would give a polynomial bound in \(y^{-1}\) on
\(\int e^{-2\pi y\Delta}\,d\nu_\Delta=M(y)\). This contradicts (11). Therefore \(\nu_\Delta\) is not a tempered distribution.

The same argument applies to the real two-dimensional pushforward

$$
\nu_{\sqrt h}=\sum_\alpha d_\alpha
\delta_{(\sqrt{h_\alpha},\sqrt{\bar h_\alpha})}.
\tag{12}
$$

Its Gaussian transform is \(M(y)\). Polynomial ball mass in (12) would again imply only polynomial growth as \(y\downarrow0\). Under the additional assumption \(g>a\), even the real radial measure

$$
\nu_{\mathrm{rad}}=\sum_\alpha d_\alpha
\delta_{\sqrt{\Delta_\alpha-a}}
\tag{13}
$$

is not tempered: its Gaussian transform is \(e^{2\pi ay}M(y)\), with the same obstruction.

These conclusions concern multiplicity-weighted measures. Uniform separation of distinct support points, even if separately proved, would not bound their integer multiplicities and would not remove the obstruction. Conversely, splitting a large multiplicity into coincident unit atoms does not produce a uniformly discrete set of distinct points.

## The Virasoro transform is not an ordinary positive Fourier comb

Put \(\xi=(c-1)/24=a/2\) and \(P^2=h-\xi\). For the nondegenerate character continued in \(P\),

$$
\chi_P(\tau)=\frac{e^{2\pi i\tau P^2}}{\eta(\tau)}.
$$

The Gaussian integral and the eta transformation give

$$
\chi_P(-1/\tau)
=\sqrt2\int_{\mathbb R}e^{4\pi iPP'}\chi_{P'}(\tau)\,dP'
=2\sqrt2\int_0^\infty
\cos(4\pi PP')\chi_{P'}(\tau)\,dP'.
\tag{14}
$$

For each fixed complex \(P\), these integrals converge when \(\operatorname{Im}\tau>0\). This character identity is not yet a Fourier identity for an infinite counting measure.

The vacuum lies off the real momentum axis:

$$
\chi_{\mathrm{vac}}
=\chi_{P_0}-\chi_{P_1},
\qquad
P_0=i\sqrt\xi,\quad P_1^2=1-\xi.
\tag{15}
$$

Eventually \(c>25\), and both displayed momenta can be chosen imaginary. Their kernel difference is

$$
2\sqrt2\left[
\cosh(4\pi\sqrt\xi\,P')
-\cosh(4\pi\sqrt{\xi-1}\,P')
\right].
\tag{16}
$$

It grows exponentially along real \(P'\), precisely the kind of growth incompatible with tempered Fourier theory. An evaluation at an imaginary momentum is not a Dirac measure on the real momentum line.

Moreover, an all-spin gap \(\Delta>a\) says only \(P^2+\bar P^2>0\). It does not require \(P^2,\bar P^2\geq0\) separately. Nonvacuum states with \(h<\xi\) and large \(\bar h\) are not excluded by that gap. The unit's exclusion of chiral primaries does not add this separate momentum condition.

There are two common attempted repairs, each with a concrete cost.

* Thermal weighting makes a real counting measure finite. Its ordinary Fourier transform is then a bounded continuous function, regarded as an absolutely continuous distribution. It cannot also be a nonzero pure-point measure: its value at the origin is the positive total mass. Thus weighting fixes growth while losing the discrete Fourier support required by the classification.
* Subtracting a modular vacuum completion produces a signed correction and need not produce a tempered spectral measure. The polynomial control needed for that latter claim is precisely an additional assumption encountered in [scalar-crossing-route.md](scalar-crossing-route.md). The subtraction also loses positive integer coefficients. Ordinary square integrability of a modular function is a different property from temperedness of its inverse-Laplace counting measure.

Multiplying by enough eta factors is another change of representation, but it does not preserve the positive Virasoro primary coefficients; the explicit negative-coefficient mechanism is recorded in the scalar note.

## What the Fourier classification actually requires

The following versioned primary statements were inspected on the date above. Their scope distinguishes a missing hypothesis from one contradicted by (11).

* [Lev–Olevskii, arXiv:1512.08735v2, 31 May 2017](https://arxiv.org/html/1512.08735v2), Theorem 2.1, together with Theorem 1.1: a positive-definite measure with uniformly discrete support and discrete closed Fourier support has a finite translated and modulated lattice-comb representation. Positive-definite here concerns positivity of the Fourier transform; positivity of the original atomic coefficients alone is not this condition.
* [Olevskii–Ulanovskii, arXiv:2009.12810v1, 27 September 2020](https://arxiv.org/html/2009.12810v1), Theorem 1 and Remark 1: one-dimensional Fourier quasicrystals with positive integer masses arise from real zeros of an exponential polynomial. Their definition requires the measure, its atomic Fourier transform, and their total variations to be tempered. Proposition 1 derives a translation-uniform bound \(\mu((u,v))\leq C(1+v-u)\). Uniform separation is therefore not a necessary input to every integer-mass theorem; the tempered Fourier assumptions already do essential work.
* [Dudko–Favorov, arXiv:2510.11061v1, 13 October 2025](https://arxiv.org/html/2510.11061v1), §5, Theorem 6 and its following paragraph: the support multiset of a positive integer Fourier quasicrystal is a bounded displacement of a lattice and has polynomial ball counts with a surface-order discrepancy. This newer statement retains the tempered-measure definition. It does not extend the class to Cardy-growing counting measures.
* [Kurasov–Sarnak, arXiv:2004.05678v1, 12 April 2020](https://arxiv.org/html/2004.05678v1), §3: positive unit-mass aperiodic examples show that integer masses do not by themselves imply an ordinary periodic comb. Their Fourier-side coefficients are not a substitute for a positive self-Fourier torus spectrum.

For the unweighted primary measures considered here, temperedness is false, not merely unproved. Local finiteness also does not mean uniform discreteness. For example, the spin-zero unit atoms at dimensions \(n\) and \(n+e^{-n^2}\), for integers \(n\) above any chosen threshold, obey local finiteness and every thermal convergence condition while their separations approach zero. This example is not modular invariant; it demonstrates only that the spectrum's kinematic and integer conditions do not supply uniform separation. No transfer theorem establishing the needed Fourier hypotheses from full torus crossing was found.

## A counting certificate that does transfer

There is a valid way to use exact integrality without a Fourier-comb hypothesis. Let

$$
F_{\mathrm{vac}}+\sum_\alpha d_\alpha F_{\Delta_\alpha,J_\alpha}=0
\tag{17}
$$

be any exact convergent crossing-vector identity. Fix a finite interval \([u,v]\) and an integer spin \(s\), and put

$$
I(\Delta,J)=\mathbf1_{[u,v]}(\Delta)\mathbf1_{\{s\}}(J),
\qquad
K=\sum_\alpha d_\alpha I(\Delta_\alpha,J_\alpha)\in\mathbb Z_{\geq0}.
\tag{18}
$$

Suppose functionals obey, on every allowed dimension and spin,

$$
\alpha_LF_{\Delta,J}\geq-I(\Delta,J),
\qquad
\alpha_UF_{\Delta,J}\geq I(\Delta,J),
\tag{19}
$$

with justified action on the full sum. Applying them to (17) gives

$$
\boxed{
\alpha_LF_{\mathrm{vac}}\leq K
\leq-\alpha_UF_{\mathrm{vac}}.
}
\tag{20}
$$

If

$$
\max\!\left(0,\left\lceil\alpha_LF_{\mathrm{vac}}\right\rceil\right)
>
\left\lfloor-\alpha_UF_{\mathrm{vac}}\right\rfloor,
\tag{21}
$$

the complete integer spectrum is excluded. This is the interval-count mechanism of [Fitzpatrick–Li, arXiv:2308.08725v1, 17 August 2023, (2.18)–(2.22)](https://arxiv.org/html/2308.08725v1#S2.SS3), written with an interval indicator to avoid reversed Heaviside arguments in the v1 display. Unlike (4), this mechanism detects the integer lattice of allowed counts rather than only the unit lower bound on a weight.

The implication (19)–(21) applies to the full class if its hypotheses are certified globally. The remaining work would be to construct such functionals uniformly at large \(c\), with a count interval containing no integer under the fixed violating-gap assumption. A finite spin or dimension grid does not certify (19). Leading exponential asymptotics alone generally do not locate a count to absolute accuracy below one.

## Recent integer optimization

The current primary version of [Benjamin–Fitzpatrick–Li–Thaler, arXiv:2604.01275v3, 2 August 2026](https://arxiv.org/html/2604.01275v3), was published as [JHEP09(2026)029 on 2 September 2026](https://doi.org/10.1007/JHEP09(2026)029). It implements integer weights through repeated unit-mass atoms, optimizes finite spectra and modular residuals, and studies small central charges. Section 2.1 additionally assumes parity and a positive infimum twist. The model-tail estimate (71) is not a uniform bound on every admissible tail. The paper leaves definitive exclusion and persistence with increasing cutoff unresolved. These are useful diagnostics, but they supply neither (19) for the full class nor an unbounded-\(c\) theorem.

A related warning comes from [Kaidi–Perlmutter, arXiv:2008.02190v3, 23 October 2020](https://arxiv.org/html/2008.02190v3). Theorem 5.1 excludes a nonzero cuspidal modular function with discrete, integral, nonnegative coefficients; the nonnegative-coefficient argument does not need integrality. It cannot be applied to a vacuum-subtracted torus remainder: subtracting the bare vacuum breaks modularity, while a modular completion introduces signed coefficients. Claim 6.2 is a spectral-uniqueness statement with a qualification about fine tuning, not an unconditional state-existence bound below \((c-1)/12\).

## Verification and remaining question

An independent checker accepted the complete-spectrum expansion (4), the plateau limit, the rate (9), and the non-temperedness and thermal-weighting arguments. The counting-certificate signs in (19)–(20) were independently verified against the primary source. The Gaussian variant follows from the displayed elementary Fourier transform. The coherent-peak limitation (9a)–(9d) was independently proposed by the root investigator and checked through convexity and the phase-difference bound above.

The concrete possibilities left by this investigation are an upper bound on the quadratic average strong enough to contradict (5), or globally valid interval-count certificates satisfying (21). The inspected Fourier classifications cannot provide either through the unweighted Virasoro counting measure, and the inspected integer bootstrap calculations do not yet supply the required large-\(c\) certificates.
