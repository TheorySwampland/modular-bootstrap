# Conjecture D, round 18: exact thermal null vectors and a genuinely exponential all-spin Schur inverse

Date: 19 September 2026.

## 0. Result, non-result, and why the distinction matters

**No larger feasible kappa is proved in this round.** The inherited conditional
record remains

\[
\kappa_{\mathrm{explicit}}=0.090169943749,
\qquad \kappa_*\ge\frac{5\sqrt5-11}{2}.
\]

The second statement is a lower bound on an attainable supremum, not a sharp
upper obstruction and not attainment of the endpoint. No spectrum, source
moment, ceiling, quadrature node, or adopted repository instance is changed.

This round does establish a new large-cutoff result in the **full even-spin
problem**, not just in the scalar block. Let

\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},\qquad
\Omega_B=\{E>0,\ |J|\le E,\ \mathcal S(E,J)\le2\sqrt B\},
\]

and let \(P_B=P_{\Omega_B}\). Its scalar boundary is B. Let \(S_B\) be the
spinning Schur complement after eliminating its scalar block. On the inherited
canonical/modular and positive-invertibility premises, the following bounds hold:

\[
\boxed{
\frac{e^{4\pi B}}{2^{61}B^{10}}
\le\|(S_B^{\mathrm{even}})^{-1}\|
\le\|(P_B^{\mathrm{even}})^{-1}\|
\le\|P_B^{-1}\|
\le10^{162}B^{14}e^{25.134B}\qquad(B\ge10^6).
}
\tag{0.1}
\]

The lower bound itself holds for B>=2 whenever the stated finite-band inverses
exist. The same two-sided bounds apply to the unrestricted spinning Schur
inverse. The upper bound uses the explicit energy-evaluation estimate of round
11 with q=12.567; it is not a new numerical evaluation of an inverse.

Using that estimate's already established family with every fixed q>4pi gives,
for X equal to the full/even operator or its spinning Schur complement,

\[
\boxed{
4\pi\le\liminf_{B\to\infty}\frac{\log\|X_B^{-1}\|}{B}
\le\limsup_{B\to\infty}\frac{\log\|X_B^{-1}\|}{B}\le8\pi.
}
\tag{0.2}
\]

In particular, the logarithmic growth is **Theta(B)**. This is different from
the inherited scalar result \(\log\|A_B^{-1}\|=\Theta(\sqrt B)\). A prospective
subexponential-in-B upper bound for the entire even Schur residual is therefore
not a viable route to improving kappa. A smaller *positive* exponential rate,
or a source-specific repair bound, remains possible. Neither 4pi nor 8pi in
(0.2) is asserted to be the sharp full-spin coefficient.

There are two other new results. A universal dual test forces an actual local
modular repair to pay at least \(e^{2\pi(B-E)}\), up to polynomial factors, for
a scalar input atom at energy E. Also, the same test has a computable nonzero
leading overlap with the actual gap source. These results distinguish a real
operator constraint from the generic-entire-function barrier of round 12.
They still do not imply that the golden-ratio kappa endpoint is sharp.

## 1. Precise premises, conventions, and provenance

The Hilbert weights and kernel are the original ones:

\[
d\omega_0=dE/E,\qquad d\omega_J=dE/\sqrt{E^2-J^2}\quad(J\ne0),
\]
\[
\mathcal R=Q+12g_0\otimes g_0,\quad
(g_0)_J(E)=\mathbf1_{J=0}\sqrt E.
\]

The scalar zero-energy atom is separate. Ordinary prescribed measures may have
atoms; they are not identified with Hilbert numerators.

For a compact physical seed sigma, the complete reduced modular function is

\[
\mathscr C[\sigma](iy)
=\sqrt y\left[\mathfrak a(\sigma)+
 \sum_J\int e^{-2\pi yE}\,d\{\sigma+(\mathcal R\sigma)d\omega\}_J(E)\right].
\tag{1.1}
\]

The rank correction is already encoded by its continuum numerator here; it is
not a second scalar threshold. In the other equivalent definition it is a
constant reduced modular function. Its derivative contribution below is zero.

The new null-vector argument needs the **exact modularity and the complete
spectral identity (1.1)**, not only positivity. These are inherited analytic
premises, not independently proved by the new numerical checker. The subsequent
inverse bounds use Gram positivity, finite-band invertibility, and real-kernel
bounds as indicated.

The real-kernel inputs used quantitatively are

\[
D_0=345895983,\quad L_0=2\cdot10^9,
\quad |\mathcal R_{jJ}(e,E)|\le D_0(1+\log C)\sqrt{eE}\quad(E\le C,\ C\ge2),
\tag{1.2}
\]
\[
|\mathcal R_{0J}(e,E)|\le63\sqrt{eE},\qquad
N(R):=\sum_J\int_{|J|}^{R}E\,d\omega_J(E)\le3R^2\quad(R\ge2),
\tag{1.3}
\]
\[
P_D\succeq0,\quad \|P_D\|\le L_0D^3,
\quad P_{\Omega_B}\succeq e^{-50.6B}I\quad(B\ge10^6).
\tag{1.4}
\]

For the upper bound we also use round 11, equation (4.14): for every shaped
Hilbert vector f, writing Q_f=<f,P_B f>,

\[
| (\mathcal Rf)_J(E)|\le10^{80}B^6
 e^{q\sqrt{B^2-BE+J^2/4}}\sqrt{Q_f},
\quad(E,J)\in\Omega_B,\quad q=12.567,\ B\ge10^6.
\tag{1.5}
\]

Its family with each fixed q>4pi has a finite geometry-dependent polynomial
prefactor and a sufficiently large starting B. That family, not a claim at
q=4pi itself, supplies the final limsup in (0.2).

The live repository file read in this round is
`notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`, Git blob
`5604c7c0aa916a4d6fbd91502ec3a73fb5736b9d`. The reads cover lines 1310--1465
(complete rank-corrected modular/spectral map), 1550--1660 (finite-band
positivity and injectivity), and 3650--3830 (pretrace and energy pairing).
The full round-17 analysis was read through Files. Earlier quantitative inputs
remain identified in the preserved archive; their analytic truth is a premise,
not a consequence of a checksum.

External cross-checks are Hellerman, arXiv:0902.2790v2, section 2.2, for the
standard use of odd logarithmic-temperature derivatives at the self-dual point,
and NIST DLMF 18.12.13 for the optional Laguerre generating function. No external
new numerical constant enters the proof. The relevant argument is derived below.

## 2. An explicit even, all-spin thermal null vector

Put D=y d/dy and define

\[
\mathcal L=-2D^3+\tfrac12D.
\]

For every smooth reduced modular function F, F(iy)=F(i/y). In t=log(y) its
restriction is even, so

\[
\mathcal L F(iy)|_{y=1}=0.
\tag{2.1}
\]

Both \(\mathcal L1=0\) and \(\mathcal L\sqrt y|_1=0\). For x=2pi E, direct
polynomial differentiation gives

\[
\mathcal L[\sqrt y e^{-xy}]|_{y=1}=p(x)e^{-x},
\qquad \boxed{p(x)=2x^3-9x^2+6x.}
\tag{2.2}
\]

Define, in every integer-spin row of the physical cone,

\[
\boxed{V_J(E)=v(E):=p(2\pi E)e^{-2\pi E},\qquad E\ge|J|.}
\tag{2.3}
\]

This is even under J->-J and uses infinitely many spin rows. It is not a positive
spectrum. In the scalar row it is O(E) at zero, so its Hilbert norm and ordinary
mass converge there. At infinity it has polynomial times exponential decay.
Equation (1.3) proves convergence of its all-spin Hilbert norm and every fixed
positive polynomial moment of its ordinary absolute measure.

Apply (2.1) to the compact column completion \(\mathscr C[\delta_{(e,j)}]\).
Equation (1.1), with its full thermal convergence, permits differentiation three
times at y=1 under the integrals and spin sum. The scalar threshold is killed by
(2.2) at x=0. This yields

\[
v(e)+\sum_J\int v(E)\mathcal R_{Jj}(E,e)d\omega_J(E)=0.
\]

Kernel symmetry therefore proves the pointwise identity

\[
\boxed{(I+\mathcal R)V=0}
\tag{2.4}
\]

on every physical row. All these integrals are absolutely convergent by (1.2),
the exponential tail and the scalar zero. No unbounded global operator on all
of the direct-sum Hilbert space is asserted: (2.4) is on this explicit
well-defined vector and its absolutely convergent pairing domain.

The scalar rank pairing can also be checked independently:

\[
\int_0^\infty\sqrt E\,v(E)\frac{dE}{E}
=(2\pi)^{-1/2}\sum_{n=1}^3p_n\Gamma(n+1/2)=0.
\tag{2.5}
\]

The ordinary scalar mass is one, not zero. We do not confuse scalar mass with
the full threshold functional across all rows, and do not need any assertion
about the latter to establish (2.4).

This construction is a spectral use of a standard modular derivative
functional. It does not give an additional independent proof of modularity of
the canonical completion. It also does not contradict compact-band
invertibility: V has neither bounded energy support nor finitely many spin rows.

### 2.1 There is a whole thermal-functional family

The optional Laguerre description is

\[
p(x)=\tfrac32[L_1(2x)-L_3(2x)].
\]

Indeed

\[
\sum_{n\ge0}L_n(2x)z^n e^{-x}
=(1-z)^{-1}\exp[-x(1+z)/(1-z)]
=\frac{\sqrt y\,e^{-xy}}{\sqrt{1-z^2}},
\quad y=\frac{1+z}{1-z}.
\]

For an invariant F, F(iy)/sqrt(1-z^2) is even in z. Thus odd coefficient
functionals are null. Linear combinations of odd coefficients with coefficient
sum zero also kill the threshold and vanish at E=0. They generate further
all-spin null vectors. Only the explicit cubic (2.2) is needed quantitatively;
no optimization over increasing derivative order is claimed.

## 3. Truncation forces exponential full-spin inverse growth

Write V_B=1_{Omega_B}V and W_B=1_{Omega_B^c}V. The latter is supported in E>B.
All pairings are absolute, so (2.4) gives

\[
\boxed{\langle V_B,P_BV_B\rangle
=\langle W_B,(I+\mathcal R)W_B\rangle.}
\tag{3.1}
\]

The right form is defined by its convergent double integral. Its positivity
also follows by approximating W_B by finite energy truncations and using Gram
positivity. The equality itself follows by expanding V=V_B+W_B and using
\(\langle V, (I+\mathcal R)u\rangle=0\).

### 3.1 A tail integration lemma with all spin edges retained

Let dmu(E)=sum_J d omega_J(E) on the physical cone. The measure itself has an
infinite scalar mass at zero; instead use the finite cumulative moment
N(R)=int_0^R E dmu(E), which satisfies (1.3). For k>=1, t>0, and
B>=max(2,2k/t,12/t), integration by parts against N gives

\[
\int_B^\infty E^k e^{-tE}d\mu(E)
\le3B^{k+1}e^{-tB}+6\int_B^\infty E^ke^{-tE}dE
\le4B^{k+1}e^{-tB}.
\tag{3.2}
\]

For the second inequality use log(E/B)<=(E-B)/B to bound the last integral by
\((2/t)B^ke^{-tB}\). Stieltjes integration is legitimate even if B is an
integer: the spin-edge singularities are integrable and do not create atoms.
No pointwise bound on the summed weight at an integer energy is assumed.

For E>=2, p(2pi E) is positive and at most 2(2pi E)^3, whence

\[
|v(E)|\le512E^3e^{-2\pi E}.
\]

Using (3.2) for (k,t)=(6,4pi) and (4,2pi),

\[
\|W_B\|^2\le2^{20}B^7e^{-4\pi B},\qquad
\sum_J\int E|(W_B)_J(E)|d\omega_J(E)
\le2^{11}B^5e^{-2\pi B}.
\tag{3.3}
\]

For e,E>=2, symmetry of (1.2) and 1+log(x)<=x imply

\[
|\mathcal R_{jJ}(e,E)|\le D_0\min(e,E)\sqrt{eE}\le D_0eE.
\]

Consequently

\[
\boxed{0\le\langle V_B,P_BV_B\rangle
\le2^{52}B^{10}e^{-4\pi B}\qquad(B\ge2).}
\tag{3.4}
\]

This uses D0<2^29 and includes both the identity and every kernel term.

### 3.2 A fixed positive amount of spinning norm

In rows J=+/-1 and E in [1,101/100], x=2pi E lies in [6,7]. The polynomial
p is increasing there and p(6)=144. The exact positive-series enclosure e^7<1100
therefore gives v(E)>1/8. Also

\[
\sqrt{(101/100)^2-1}<1/7,
\quad\int_1^{101/100}d\omega_1(E)>7/100.
\]

For every B>=2 these intervals lie inside Omega_B. The squared norm of the
spinning part g_B of V_B therefore satisfies

\[
\boxed{\|g_B\|^2>\frac7{3200}>\frac1{500}.}
\tag{3.5}
\]

### 3.3 The same lower inverse bound holds after scalar elimination

Write the even compression as

\[
P_B^{\rm even}=\begin{pmatrix}A_B&C_B\\C_B^*&D_B\end{pmatrix},
\qquad S_B^{\rm even}=D_B-C_B^*A_B^{-1}C_B.
\]

Its Schur quadratic form minimizes over the scalar coordinate. Thus, taking
that coordinate to be the scalar part of V_B,

\[
\langle g_B,S_B^{\rm even}g_B\rangle
\le\langle V_B,P_BV_B\rangle.
\]

Combining (3.4)--(3.5) and 500<2^9 proves

\[
\boxed{\lambda_{\min}(S_B^{\rm even}),\ \lambda_{\min}(P_B^{\rm even})
\le2^{61}B^{10}e^{-4\pi B}.}
\tag{3.6}
\]

Inversion gives the lower inequality in (0.1). An upper bound on a Rayleigh
quotient is being used in the correct direction: it gives a **lower** bound on
inverse norms. The unrestricted operators have at least as large inverse norm.
This argument does not require identifying the residual with a cusp sum and
does not assume that the residual is uniformly coercive from positivity alone.

## 4. A sharper all-spin upper bound already follows from the energy-evaluation lemma

This is a deduction from the precise inherited estimate (1.5), not a new
canonical-kernel evaluation. On physical Omega_B,

\[
0\le B^2-BE+J^2/4\le B^2.
\]

For arbitrary f let Q=<f,P_B f> and

\[
M_B=10^{80}B^6e^{qB}.
\]

Equation (1.5) gives |Rcal f|<=M_B sqrt(Q) everywhere on the shaped low band.
The infinite scalar reference mass prevents integrating this constant bound
naively. The following additional estimate resolves that endpoint exactly.

The real scalar kernel, moment bound and coarse inherited coercivity imply

\[
|(\mathcal R f)_0(E)|
\le63\sqrt{12}\,B\sqrt E\,\|f\|
\le256B e^{25.3B}\sqrt E\sqrt Q=:H_B\sqrt E\sqrt Q.
\tag{4.1}
\]

Hence

\[
\int_0^B|(\mathcal R f)_0(E)|^2\frac{dE}{E}
\le Q\int_0^B\min(M_B^2,H_B^2E)\frac{dE}{E}
\le QM_B^2[1+\log_+(BH_B^2/M_B^2)].
\tag{4.2}
\]

The last bracket is at most 53B for B>=10^6. Indeed M_B>=1 and
3log(B)+2log(256)+50.6B<=52B. This bound and its derivative continuation are
checked exactly. The coarse inverse enters only this *logarithmic* factor;
it does not reintroduce its large exponential rate.

There are at most 4B nonzero rows, each of mass at most log(4B), so their
combined mass is at most 4B^2 on the same domain. Therefore

\[
\|\mathcal Rf\|^2\le(53B+4B^2)M_B^2Q\le5B^2M_B^2Q.
\]

Positivity gives \(\|P_B f\|\le\sqrt{\|P_B\|Q}\), and
\(\|P_B\|\le L_0(2B)^3\). From f=P_Bf-Rcal f,

\[
\|f\|\le[200000B^{3/2}+3B M_B]\sqrt Q
\le4\cdot10^{80}B^7e^{qB}\sqrt Q.
\]

Squaring and using 16*10^160<10^162 proves

\[
\boxed{\|P_B^{-1}\|\le10^{162}B^{14}e^{25.134B},\quad B\ge10^6.}
\tag{4.3}
\]

The inverse of a Schur complement is the corresponding diagonal block of the
full inverse, so its norm is no larger. Even restriction preserves the same
upper bound.

For every fixed q>4pi, repeat with the polynomial prefactor and starting B
provided by that inherited propagation lemma. Equation (4.2) still costs at
most a polynomial in B, since the coarse real-kernel bound remains available.
Thus \(\limsup B^{-1}\log\|P_B^{-1}\|\le2q\). Taking the infimum over fixed
q>4pi proves the upper rate 8pi. No estimate at q=4pi or uniform starting cutoff
as q tends to 4pi is asserted. Together with (3.6) this proves (0.2).

## 5. A necessary amplification bound for an actual local modular repair

This result does not concern an arbitrary class of entire functions. Suppose
an exact local modular repair has prescribed positive-energy output nu on
Omega_B, no vacuum change, and exterior continuous numerator r_J(E). Assume
its polynomial exterior norm is finite:

\[
\mathcal N_B(r)=\sup_{(E,J)\notin\Omega_B}\frac{|r_J(E)|}{(E+2)^2}<\infty.
\]

Apply the same thermal functional to the complete repair. The threshold is
killed even if present. The exact constraint is

\[
\boxed{\sum_J\int_{\Omega_B}v(E)d\nu_J(E)
+\sum_J\int_{\Omega_B^c}v(E)r_J(E)d\omega_J(E)=0.}
\tag{5.1}
\]

All derivatives and pairings converge by the polynomial exterior bound. For
B>=2, use (3.2) with k=5,t=2pi and (E+2)^2<=4E^2 to obtain

\[
\sum_J\int_{\Omega_B^c}|v(E)|(E+2)^2d\omega_J(E)
\le2^{13}B^6e^{-2\pi B}.
\tag{5.2}
\]

In particular, if nu is the unit scalar atom at 2<=E0<B, then p(2pi E0)>=(2pi E0)^3
and

\[
\boxed{\mathcal N_B(r)\ge
\frac{(2\pi E_0)^3}{2^{13}B^6}e^{2\pi(B-E_0)}.}
\tag{5.3}
\]

This applies to the entire repair, including any cancellation between low
inverse and anchor outputs. It does not put an input atom in a Hilbert space.

A universal estimate of the older weighted form

\[
\mathcal N_B(r[\nu])\le\operatorname{poly}(B)
\sum_J\int e^{q\sqrt{B^2-BE+J^2/4}}d|\nu_J|(E)
\]

must therefore have **q>=2pi**. To see this, take E0=tB with fixed 0<t<1;
comparison of exponential rates gives q>=2pi sqrt(1-t), and t may be chosen
arbitrarily small before B tends to infinity.

This is a real modular-repair obstruction below 2pi, not a proof that the current
4pi coefficient is sharp. The interval between these two constants remains
unresolved. No estimate with q=2pi is supplied here.

## 6. The actual gap source is not orthogonal to the thermal obstruction

Let \(\nu_b=-(\mu_a^{\rm base})_{0<E\le b}\), including the cancelled theta
atoms, with b=kappa*a and fixed 0<kappa<1. Define the exact finite-measure
pairing

\[
J_a=\sum_J\int v(E)d\nu_{b,J}(E).
\]

Then the inherited vacuum factorization and remainder estimates imply

\[
\boxed{\lim_{a\to\infty}\frac1a\log|J_a|
=4\pi\sqrt\kappa-2\pi\kappa.}
\tag{6.1}
\]

Here is a proof that does not assume the signed source is positive everywhere.
The denominator-one contribution q1 is nonnegative. For E>=1, v(E)>0. The
possible negative part of v at bounded E contributes at most exp(O(sqrt(a)))
times a polynomial. On the scalar interval E in [b-1,b], the exact formula

\[
D_a(E)=\tfrac12e^{2\pi\sqrt{aE}}
(1-e^{-2\pi(\sqrt a-\sqrt{a-2})\sqrt E})
(1-e^{-2\pi(\sqrt a+\sqrt{a-2})\sqrt E})
\]

has a strictly positive, kappa-dependent limiting prefactor. The scalar
contribution alone therefore has rate 4pi sqrt(kappa)-2pi kappa. The same rate
is an upper bound on the entire leading term, because S(E,J)<=2sqrt(E), the
number/weight of rows is polynomial, and 4pi sqrt(x)-2pi x is increasing for
0<x<1.

The non-leading vacuum remainder has rate at most

\[
\max_{0\le x\le\kappa}(2\pi\sqrt x-2\pi x),
\]

strictly smaller than the leading rate for every fixed 0<kappa<1. Its scalar
near-zero part is handled by the original O(aE) numerator bound, and only gives
exp(O(sqrt(a))). The theta contribution has at most polynomial size (in fact
its exponentially weighted full lattice sum converges). Thus neither can cancel
the leading positive contribution. This proves (6.1); J_a is eventually
negative with the sign convention for nu_b.

### 6.1 A source-specific lower test for the relative error

For comparison with the critical majorant of round 13, take

\[
H_{a,J}(E)=\frac{\epsilon}{(a+E+1)^{10}}
 e^{2\pi\sqrt a\mathcal S(E,J)},\qquad \epsilon>0\text{ fixed},
\]

and B=beta*a with 0<kappa<beta<1. The denominator in the dual estimate is

\[
D_a=\sum_J\int_{\Omega_B^c}|v(E)|H_{a,J}(E)d\omega_J(E).
\]

It has the exact exponential rate

\[
\lim_{a\to\infty}a^{-1}\log D_a=2\pi.
\tag{6.2}
\]

The upper bound follows from S(E,J)<=2sqrt(E) and the maximum of
-2pi E+4pi sqrt(aE), attained at E=a. For an explicit domination argument, split at E=16a. On [B,16a] the total
reference mass is at most N(16a)/B, hence polynomial in a; the exponent is at
most 2pi*a. Above 16a it is at most -pi*E, and the cumulative-moment tail
bound controls the remaining integral. The matching lower bound uses only
J=0 and a fixed-width interval near E=a, which is exterior since beta<1.
No Laplace saddle is interchanged with an uncontrolled infinite spin sum:
the cumulative weight estimate provides the upper domination, and one row
provides the lower bound.

Applying (5.1) gives a necessary, not sufficient, condition on the actual gap
repair's relative error E_gap:

\[
\boxed{\liminf_{a\to\infty}\frac1a\log\mathcal E_{\rm gap}
\ge-2\pi(1-\sqrt\kappa)^2.}
\tag{6.3}
\]

For kappa=0.1 this lower rate is -2.9376685315791047..., while the old sufficient
rate at beta=0.236 is +0.1204237730037641.... The former does **not** rule out a
small error; the latter does not certify one. These are opposite-direction
bounds on different sides of the problem, not a proof of feasibility at 0.1.
The actual gap source is not simply orthogonal to the new near-null direction.

## 7. Consequence for the research target

The uniform even-spin residual is not another subexponential scalar problem.
The exact thermal null vector proves a linear-B exponential obstruction. Using
existing energy evaluation also reduces the upper rate to 8pi, so the remaining
uniform coefficient lies between 4pi and 8pi, rather than being allowed to vanish.

This does not establish that q=4pi in the complete weighted-repair bound is
optimal. The universal repair lower test only forces q>=2pi. Furthermore a sharp
operator inverse norm is not automatically the sharp bound for a particular
signed gap source or for a correlated threshold/anchor correction.

A prospective kappa improvement must therefore do more than assert
\(S_B^{-1}=e^{o(B)}\), which is contradicted by (3.6). It could improve the
positive exponential constants and control the associated normalized threshold,
or produce a genuinely stronger source-specific upper bound. Neither is claimed
here. No new kappa, node data, or sharp spectral upper obstruction is obtained.

## 8. Verification and reproducibility

Run with Python's standard library:

```sh
python -B verify_round18.py
python -B verify_round18.py --verify
python -B verify_round18.py --bits 256 --output verification_256.json
python -B verify_round18.py --bits 256 --output verification_256.json --verify
```

The verifier checks 44 exact rational/interval comparisons at each precision.
They cover the differential polynomial, rank cancellation, witness norm,
all-spin tail constants, scalar endpoint integration in the upper estimate,
and numerical displays of the rate bounds. The two asymptotic source statements
are analytical proofs in Section 6; no finite sampling is presented as their
verification. Decimal fields never decide a comparison.

Only the round-16 44-check scalar-constant certificate is replayed here, using
byte-identical copies of its script, arithmetic module and saved result. No
replay of every historical certificate or of the round-17 cusp-packet calculation
is asserted. The original round-17 ZIP is included unchanged; provenance and
checksums record this separately from analytical validation.

These results remain conditional on the specified exact canonical completion,
its all-spin bounds and Gram positivity. The upper-rate refinement additionally
inherits the shaped energy-evaluation lemma. A finite arithmetic certificate is
not a proof assistant verification of those inputs or of the new functional
argument. The final kappa record is explicitly unchanged.
