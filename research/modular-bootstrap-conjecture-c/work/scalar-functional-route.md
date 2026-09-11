# Integral scalar functional obstruction

Date: 11 September 2026. Scope: the [authoritative Conjecture C](../input/source/notes/conjectures/conjectures.tex). This note extends the finite single-point obstruction in [scalar crossing](scalar-crossing-route.md) to specified integral classes. It also tests an explicit Gaussian integral. It obtains no gap contradiction.

## Result and scope

Three operator statements are established.

* A compactly supported distribution in the real radius parameter, including multipoint derivatives and signed integrals with infinite support, cannot turn the nonzero logarithmic scalar kernel into a kernel with exponential rate faster than $e^{-t}$, where $t=2\pi\sqrt{2E}$.
* A noncompact class of signed radius integrals obeys the stronger obstruction $\int_1^\infty e^{Bt}|K(t)|\,dt=\infty$ for every $B>1$. An explicit Gaussian weight cancels the unknown constant exactly and produces an eventually positive kernel, but its tail is too slow.
* Compactly supported height integrals give kernels decaying exponentially in $E$, with exact finite vacuum action. However, the only such distributional functional annihilating every unknown Eisenstein packet is zero.

The first two conclusions concern kernel decay and absolute integration. They do not rule out a conditional sum over a particular discrete spectrum. The third conclusion concerns exact cancellation on the full continuous spectral packet space, not a proved description of the set of physically admissible remainders. None is a no-go theorem for every infinite-order or complex-contour functional.

## Source and normalization

Use $a=(c-1)/12$ and the shifted dimension $E=\Delta-a$. The logarithmic kernel is

$$
\mathcal F(t,r)=
\frac{\log(1-e^{-tr})-\log(1-e^{-t/r})}{r-r^{-1}},
\qquad t=2\pi\sqrt{2E},\quad E>0.
\tag{1}
$$

It is invariant under $r\mapsto1/r$, and its removable value at $r=1$ is $t/(e^t-1)$. The source crossing equation has an unknown constant independent of $r$. Its convergence and regularization qualifications remain those in [Benjamin–Chang–Fitzpatrick–Ramella, arXiv:2505.18314v1, equations (1.6), (2.7)–(2.11), and (3.26)](https://arxiv.org/html/2505.18314v1). Those portions were rechecked on the date above. The arguments below do not assume that the source's MWK-subtracted density permits a Mellin interchange.

For the Eisenstein normalization, write

$$
\zeta^*(z)=\pi^{-z/2}\Gamma(z/2)\zeta(z),
\qquad
\varphi(s)=\frac{\zeta^*(2s-1)}{\zeta^*(2s)}.
\tag{2}
$$

Here $\zeta^*$ is meromorphic, rather than the entire Riemann xi function. The scalar part of the Eisenstein series normalized to have leading coefficient one is $y^s+\varphi(s)y^{1-s}$. This follows from [Lagarias–Suzuki, arXiv:math/0412039v4, 3 November 2005, equations (2), (10), (11)](https://arxiv.org/html/math/0412039v4), using $\zeta^*(z)=\zeta^*(1-z)$.

## Compact radius distribution

Let $T$ be a compactly supported distribution on $(0,\infty)$ and put

$$
K_T(t)=\langle T(r),\mathcal F(t,r)\rangle,\qquad
T_{\mathrm e}=\frac12(T+I_*T),\qquad I(r)=1/r.
\tag{3}
$$

The inversion-odd part gives zero identically. If $T_{\mathrm e}\ne0$, define $\alpha=\min\operatorname{supp}T_{\mathrm e}$. Inversion symmetry gives $0<\alpha\leq1$.

**Proposition.** One has

$$
\limsup_{t\to\infty}\frac{\log|K_T(t)|}{t}=-\alpha.
\tag{4}
$$

In particular, a bound $|K_T(t)|\leq C(1+t)^N e^{-(1+\delta)t}$ with $\delta>0$ forces $K_T=0$. Compactness is the assumption here; the support need not consist of finitely many points. The support and distributional order may depend on $c$, since the conclusion applies separately at each fixed $c$.

**Inverse Laplace construction.** For a test function $\phi$ on the positive frequency axis, define

$$
\langle M_n,\phi\rangle
=-\left\langle T_{\mathrm e}(r),
\int_0^1\phi'\!\left(n[\theta r+(1-\theta)/r]\right)d\theta
\right\rangle.
\tag{5}
$$

For $r\ne1$, the negative integral in (5) equals the divided difference

$$
\frac{\phi(n/r)-\phi(nr)}{n(r-r^{-1})}.
\tag{6}
$$

Equation (5) supplies its smooth extension at $r=1$ and is essential for distributions supported there. The sum $M=\sum_{n\geq1}M_n$ is locally finite and tempered. Indeed, its $n$th term is supported at frequencies at least $n\alpha$; derivatives of a compact order-$N$ distribution introduce at most powers of $n$, which Schwartz decay absorbs. The logarithmic series gives

$$
K_T(t)=\langle M(x),e^{-tx}\rangle,\qquad t>0.
\tag{7}
$$

If $\alpha<1$, take a small neighborhood of $\alpha$ below $\min(2\alpha,1)$. Only the first harmonic contributes there. Its two reciprocal endpoint contributions add because $T_{\mathrm e}$ is invariant, giving the local distribution

$$
M=\frac{2r}{1-r^2}T_{\mathrm e}.
\tag{8}
$$

Thus $\inf\operatorname{supp}M=\alpha$; signed weights cannot cancel the leftmost endpoint with higher harmonics.

If $\alpha=1$, inversion symmetry forces support at $r=1$. In $u=\log r$, the distribution is a finite combination of even derivatives of $\delta_0$. The first harmonic of (1) is

$$
e^{-t\cosh u}\frac{\sinh(t\sinh u)}{\sinh u}.
\tag{9}
$$

Its derivative of order $2k$ at zero equals $e^{-t}Q_k(t)$, where $Q_k$ has degree $2k+1$ and leading coefficient $1/(2k+1)$. The highest nonzero derivative therefore cannot cancel. The inverse Laplace distribution has left endpoint one.

For completeness, the elementary Laplace support fact used to conclude (4) is as follows. If a tempered distribution supported on a lower-bounded positive half-line has a Laplace transform $O(e^{-bt})$, then its support lies in $[b,\infty)$. Multiply the distribution by $e^{-t_0x}$ and push it by $z=e^{-x}$ to a compact distribution. Its moments are the original transform at $t_0+n$. Their exponential bound makes the moment expansion of its Cauchy transform holomorphic outside $|z|\leq e^{-b}$. The distributional jump of that Cauchy transform across the real interval forces support inside $[0,e^{-b}]$. This proves the asserted support statement after changing variables back. Polynomial prefactors are absorbed by decreasing $b$ slightly. Temperedness supplies the converse upper exponential estimate, proving (4).

No non-smooth folding map such as $r\mapsto\min(r,1/r)$ is applied to a distribution in this proof.

## Noncompact radius integral

A separate argument covers a class of noncompact signed measures and gives an absolute-integrability obstruction. Let $\nu$ be a real or complex signed measure on $(0,1)$ satisfying

$$
\int_0^1(1+|\log s|)^2\,d|\nu|(s)<\infty.
\tag{10}
$$

Define

$$
K_\nu(t)=
\int_0^1\sum_{n\geq1}
\frac{e^{-nst}-e^{-nt/s}}n\,d\nu(s).
\tag{11}
$$

For each $t>0$, the integral and series converge absolutely: the slow logarithmic sum grows at most as $C_t+|\log s|$ near zero. This includes noncompact radius support through $s=1/r$.

**Proposition.** If $\nu\ne0$, then for every $B>1$,

$$
\int_1^\infty e^{Bt}|K_\nu(t)|\,dt=\infty.
\tag{12}
$$

Consequently $K_\nu$ cannot have any pointwise exponential majorant with rate strictly greater than one.

**Inverse measure and convergence.** With $D_n(s)=ns$ and $I(s)=1/s$, define

$$
\mu=\sum_{n\geq1}\frac1n
\left[(D_n)_*\nu-(D_n\circ I)_*\nu\right].
\tag{13}
$$

The harmonic-sum estimate

$$
\sum_{n\leq X/s}\frac1n\leq1+\log_+(X/s)
\tag{14}
$$

proves local finiteness and $|\mu|([0,X])=O(1+\log(2+X))$. The same estimate for $n\leq Xs$ bounds the second branch. Hence

$$
K_\nu(t)=\int_0^\infty e^{-tx}\,d\mu(x)
\tag{15}
$$

is an ordinary absolutely convergent Laplace integral. No residue expansion has been used.

**Why a fast transform removes low-frequency support.** Suppose the integral in (12) were finite. Then

$$
A(z)=\int_1^\infty e^{zt}K_\nu(t)\,dt
\tag{16}
$$

is holomorphic for $\operatorname{Re}z<B$. For $\operatorname{Re}z<0$, absolute Fubini gives

$$
e^{-z}A(z)=
\int_0^\infty\frac{e^{-x}}{x-z}\,d\mu(x).
\tag{17}
$$

The right side is the Cauchy transform of the finite measure $e^{-x}\mu$. Equation (16) continues it from both half-planes across $(0,B)$. Its upper-minus-lower boundary value, in the distributional sense, is $2\pi i e^{-x}\mu$. This follows directly by integrating the Poisson kernel against a compactly supported test function. The continuation makes that jump zero, so $\mu$ vanishes on $(0,B)$. This step retains the entire jump; it does not discard poles or residues.

**Möbius inversion.** On $(0,1)$ the second branch of (13) is absent. Writing $\mu_{\mathrm M}$ for the number-theoretic Möbius function, one has

$$
\nu=\sum_{m\geq1}\frac{\mu_{\mathrm M}(m)}m(D_m)_*\mu
\quad\text{on }(0,1).
\tag{18}
$$

For a test function supported in $(0,b)$ with $b<1$, the absolute double sum is bounded by a constant times

$$
\int_0^1
\left[1+\log_+(b/s)\right]^2\,d|\nu|(s).
\tag{19}
$$

This is finite by (10), so Fubini and the divisor identity $\sum_{m\mid k}\mu_{\mathrm M}(m)=\mathbf1_{k=1}$ justify (18). If $\mu$ vanishes on $(0,B)$ with $B>1$, every term on the right side of (18) vanishes. Thus $\nu=0$, proving (12).

### Unknown constant

The correspondence to (1) is

$$
d\lambda(s)=(s^{-1}-s)\,d\nu(s),
\qquad
K_\nu(t)=\int_0^1\mathcal F(t,s)\,d\lambda(s).
\tag{20}
$$

To apply this as a finite signed integral of the source equation, additionally require $\int(s^{-1}-s)\,d|\nu|<\infty$. Its action on the unknown constant is then exactly $\lambda((0,1))$. Imposing

$$
\int_0^1(s^{-1}-s)\,d\nu(s)=0
\tag{21}
$$

kills that constant. It does not alter the obstruction (12). Equation (20) is an identity for individual positive-energy kernels. Interchanging it with a regularized full spectral equation remains a separate requirement.

### An explicit Gaussian attempt

Set $u=-\log s>0$ and choose

$$
d\nu(s)=b(u)\,du,\qquad
b(u)=u\left(u^2-\frac74\right)e^{-u^2},
\tag{22}
$$

where the notation means the pushforward of this signed measure under $s=e^{-u}$. All moments required in (10) and (20) are finite. The Gaussian identity

$$
I(v):=\int_0^\infty u e^{-u^2}\sinh(vu)\,du
=\frac{\sqrt\pi}{4}v e^{v^2/4}
\tag{23}
$$

gives $I''(1)=(7/4)I(1)$, hence

$$
\lambda((0,1))
=2\int_0^\infty\sinh u\,b(u)\,du=0.
\tag{24}
$$

This is a nonzero, noncompact Gaussian integral that eliminates the constant exactly.

It even has a positive eventual kernel, but at an inadequate rate. Let $L(x)=-\log(1-e^{-x})$ and $u_*=\sqrt7/2$. Equation (11) becomes

$$
K_\nu(t)=\int_0^\infty b(u)
\left[L(te^{-u})-L(te^u)\right]du.
\tag{25}
$$

The bracket is positive. The negative part is confined to $0<u<u_*$ and has absolute value at most $C e^{-e^{-u_*}t}$ for large $t$. On the interval $\log t\leq u\leq\log t+1$, the first logarithm is at least $L(1)$, while the second is at most $L(t^2)$. The positive contribution from that interval is at least

$$
C_1(\log t)^3 e^{-(\log t+1)^2}.
\tag{26}
$$

It follows that, for sufficiently large $t$,

$$
K_\nu(t)\geq
C_2(\log t)^3 e^{-(\log t+1)^2}>0.
\tag{27}
$$

This tail cannot be integrated against any positive exponential Cardy density. Gaussian smoothing in this explicit class has canceled the unknown constant and retained eventual positivity, while worsening the large-energy decay.

This is a failed heavy-kernel experiment. No vacuum contour prescription or full crossing functional is claimed for it: negative-energy logarithms have additional singularities, and the heavy tail already fails the necessary absolute-convergence test.

## Relation to the Cardy tail

In the variable $t$, the scalar Cardy exponential used by the source is

$$
e^{q_ct},\qquad q_c=\sqrt{\frac{c-1}{6}}.
\tag{28}
$$

For $c>7$, $q_c>1$. Equations (4) and (12) rule out a nonzero exponentially faster majorant within their specified classes. Equation (12) also rules out absolute integration against a continuous weight bounded below by $t^{-N}e^{q_ct}$ at sufficiently large $t$: choose $1<B<q_c$.

For example, at every fixed $c>25$, the positive vacuum MWK density in [scalar crossing](scalar-crossing-route.md#positive-vacuum-density) has the large-$E$ behavior

$$
\rho_c^{\mathrm{vac}}(E)\sim
\frac1{2E}e^{4\pi\sqrt{aE}},
\qquad
\rho_c^{\mathrm{vac}}(E)\,dE
\sim \frac1t e^{q_ct}\,dt.
\tag{29}
$$

The first exponential in the explicit hyperbolic-cosine formula dominates all other terms at fixed $a>2$. Thus the noncompact kernels in (12) cannot be absolutely paired with even this known continuum.

This does not prove divergence against every individual discrete scalar spectrum. A continuous Cardy density, a smoothed asymptotic, and a particular discrete counting measure are different objects. The result blocks an absolute integral or uniform tail-majorant justification; it leaves conditional summation and analytically continued values separate. Raising the lower endpoint to $E_0=\varepsilon c+1/12$ does not repair a failure at $E=\infty$.

## Compact height functional

There is another natural way to get much faster decay. Let $\psi$ be a compactly supported finite-order distribution on $(0,\infty)$, with support contained in $[y_-,y_+]$ and $y_->0$. Define the weighted scalar functional and its Mellin transform by

$$
\mathcal L_\psi(f)=\langle\psi(y),y^{-2}f(y)\rangle,
\qquad
\Psi(s)=\langle\psi(y),y^{s-2}\rangle.
\tag{30}
$$

Its primary kernel is

$$
k_\psi(E)=
\left\langle\psi(y),y^{-3/2}e^{-2\pi Ey}\right\rangle.
\tag{31}
$$

For an order-$N$ distribution this obeys $|k_\psi(E)|\leq C(1+E)^N e^{-2\pi y_-E}$ for $E\geq0$. Thermal convergence makes the positive spectral sum absolutely convergent at every fixed $c$. If $\psi$ is a nonzero positive measure, the kernel is positive for every real $E$.

The scalar vacuum terms have exact action

$$
\mathcal L_\psi(V_{c,0})=k_\psi(-a)+k_\psi(2-a),
\tag{32}
$$

because the two spin-one null-state terms vanish under angular averaging. A separately chosen known modular completion contributes its own explicit scalar action; compact support introduces no cusp regularization. Thus this class addresses the convergence and vacuum-evaluation problems.

Its obstruction is exact removal of the unknown continuous spectrum.

**Proposition.** If

$$
\Psi(s)+\varphi(s)\Psi(1-s)=0
\quad\text{for every }s=\frac12+it,
\tag{33}
$$

then $\psi=0$. In particular, no nonzero compact-height functional can annihilate every unknown Eisenstein packet, even before imposing the separate constant condition $\Psi(0)=0$.

**Entire transform.** Compact support gives an entire function satisfying, for some $A,C,N$,

$$
|\Psi(s)|\leq C(1+|s|)^N e^{A|\operatorname{Re}s|}.
\tag{34}
$$

If it is nonzero, Jensen's formula, centered at a point where $\Psi$ is nonzero, bounds the number of its zeros in a radius-$R$ disk by $O(R)$, counting multiplicity. The logarithmic polynomial term in (34) does not change that conclusion.

**Scattering poles.** Equation (33) continues meromorphically to all $s$. If $\rho_\zeta$ is a nontrivial zeta zero of multiplicity $m$, then $\varphi(s)$ has a pole of precisely order $m$ at $s=\rho_\zeta/2$. Its numerator is nonzero there:

$$
\zeta^*(\rho_\zeta-1)=\zeta^*(2-\rho_\zeta)\ne0,
\tag{35}
$$

because $\operatorname{Re}(2-\rho_\zeta)>1$. Therefore

$$
\Psi(1-\rho_\zeta/2)=0
\quad\text{with multiplicity at least }m.
\tag{36}
$$

The Riemann–von Mangoldt zero count gives $N_\zeta(T)\sim T\log T/(2\pi)$ for positive imaginary part, including multiplicities; see the [American Institute of Mathematics statement](https://www.aimath.org/WWN/rh/articles/html/71a/). Thus (36) forces order $R\log R$ zeros inside radius $R$, contradicting (34) unless $\Psi=0$. The Fourier injectivity of the compact distribution obtained by $x=\log y$ then gives $\psi=0$. No Riemann hypothesis or simple-zero assumption is used.

**Why packets impose (33).** For the ordinary cutoff remainder, use the continuous spectral packet convention in [the scalar norm identity](remainder-rate-route.md#exact-scalar-norm-identity). A packet has arbitrary smooth coefficient on the positive spectral half-line; its negative-frequency coefficient is fixed by scattering. Pairing its scalar part with $\mathcal L_\psi$ gives the factor in (33). The two halves reinforce under that relation, so vanishing for every such packet forces (33). This argument may be made entirely with smooth compact spectral packets and requires no raw Eisenstein inner product of a nonsquare-integrable MWK remainder.

The theorem is an obstruction to universal elimination of unspecified continuous overlap data. It does not assert that physically admissible torus remainders fill the whole packet space. If additional physical information determined their amplitudes, or supplied a sufficient inequality for them, it would be additional input outside (33).

## Remaining route

The compact-height result identifies a necessary analytic cost of an exact universal annihilator: if its Mellin transform is entire, it must accommodate the zeros (36), and consequently cannot have the finite exponential type supplied by compact height support. Noncompact height weights can escape this argument, but their endpoint decay, vacuum integral and full scattering contribution must then be controlled separately.

The real-radius results eliminate both finite-support and specified noncompact smoothing repairs of the original logarithmic kernel. They leave complex contours, noncompact distributions outside (10), and genuinely infinite-order analytic functionals unresolved. A contour deformation must include the jump or residue terms at the encountered singularities; an arbitrary deletion of those terms would evade the theorem by changing the functional.

No functional constructed here gives a contradiction at $g=(1/12+\varepsilon)c$. The explicit Gaussian construction fails absolute convergence, while the compact-height construction fails exact cancellation of the unknown Eisenstein contribution. A successful scalar route still needs either a different convergent annihilator with a proved sign, or new physical control of the continuous overlap data identified in [the remainder criterion](remainder-rate-route.md).

## Verification

The compact-radius distribution proof was independently checked, including the removable point $r=1$. The noncompact inverse measure, Cauchy-transform continuation and logarithmic-square justification of Möbius inversion received an independent review. The compact-height Mellin theorem was checked separately, including the exact scattering normalization, zero multiplicities, Jensen bound and packet symmetry. The Gaussian constant cancellation and its eventual-positive lower bound were also independently checked.

No numerical search or spectral construction was used. The sources are versioned above; all new obstructions retain the precise operator and absolute-convergence assumptions stated in the propositions.
