# Growing compact window

The compact thermal windows remain effective energy witnesses when their order grows linearly with a, but their exterior decay exponent changes. At the benchmark \((\kappa,\beta,\gamma)=(1/10,1/5,1/4)\), the resulting certificate remains strictly above the base energy rate through orders \(n\sim\theta a\) for every

\[
0<\theta<\theta_*,
\qquad
0.248736120771<\theta_*<0.248736120772.
\]

This requires a residual moment that retains the source's exponential size. Omitting a matching equation does not establish that premise. Conversely, the base energy cap requires exponentially accurate relative cancellation of these growing-order moments: the necessary accuracy exponent is greater than \(0.032308286493884089\) at \(\theta=0.23\), and greater than \(0.014899930413097258\) at \(\theta=0.24\).

The base cap is stronger than the \(2\pi\) threshold of the spatial remote-tail estimate. For that second comparison, the critical slope instead satisfies \(0.025479311543<\theta_{\rm remote}<0.025479311544\). A moment fit through \(n=32+\lfloor a/24\rfloor\) therefore extends beyond this particular source-sized residual certificate for the remote estimate. It does not establish the full energy bound.

The proof derives the order-uniform source and tail estimates directly from exact Bessel integrals and series. It does not reuse fixed-order tail constants. Exact finite matching has a separate [physical moment result](physical-moment-cost.md); its full energy cost remains open.

## Premise and definition

Use the canonical kernel, positive compression \(P_C\), integrated all-spin measure bound, and exact thermal closure from [inverse-rate.md](../output/inverse-rate.md). In particular,

\[
\int_0^R E\,d\mu(E)\le3R^2\quad(R\ge2),\qquad
|\mathcal R_{jJ}(e,E)|\le D_0eE\quad(e,E\ge2),
\tag{1}
\]

where \(d\mu=\sum_Jd\omega_J\), \(d\omega_0=dE/E\), and the nonzero-spin measures retain their integrable opening singularities. The shaped region satisfies \(\Omega_C^c\subset\{E>C\}\).

For a spin-dependent region X, the notation \(\int_Xg(E)\,d\mu(E)\) means \(\sum_J\int\mathbf1_X(E,J)g(E)\,d\omega_J(E)\); it does not replace the shaped region by an energy-only cutoff.

Set \(C=\gamma a\), \(\lambda=\ell a\), and \(\ell=4\pi\gamma\). For integers \(n\ge32\), let

\[
f_{n,C}(E)=\mathbf1_{[0,C]}(E)
(1-E/C)^{n/2}I_n(\lambda\sqrt{1-E/C}),
\]

\[
d_n=I_n(\lambda)-I_{n+1}(\lambda)>0,\qquad
v_{n,C}=\frac{f_{n,C}-Hf_{n,C}}{d_n}
-\frac{f_{n+1,C}-Hf_{n+1,C}}{d_{n+1}}.
\tag{2}
\]

These are the unheated compact windows used in the sharp fixed-order theorem. For each a separately, \(V_{n,C;J}(E)=v_{n,C}(E)\) is an exact all-spin thermal null function and \(v_{n,C}(0)=0\). The established closure proof applies to every chosen integer \(n\ge32\); its Laguerre truncation limit is taken at fixed a and n, so its approximation constants need not be uniform in the subsequent limit.

Write \(\theta_a=n/a\). All uniform assertions below allow \(\theta_a\) to vary in an arbitrary fixed compact subset of \((0,\infty)\). A limit at specified \(\theta>0\) means \(\theta_a\to\theta\), including \(n=32+\lfloor\theta a\rfloor\).

## Interior phase

Define

\[
\psi_\theta(z)=\sqrt{\theta^2+z^2}
-\theta\operatorname{arsinh}(\theta/z),\qquad
h_{\ell,\theta}(x)
=-\frac{\theta}{2}\log x
+\psi_\theta(\ell\sqrt x)-\psi_\theta(\ell).
\tag{3}
\]

On every compact subinterval of \(0<x<1\), the exact window is eventually positive and

\[
v_{n,C}(C(1-x))
=B_{\ell,\theta_a}(x)e^{a h_{\ell,\theta_a}(x)}
\bigl(1+O(a^{-1})\bigr),
\tag{4}
\]

uniformly in x and the prescribed order range. Put

\[
D_x=\sqrt{\theta^2+\ell^2x},\quad D_1=\sqrt{\theta^2+\ell^2},
\quad r_1=\frac{\ell}{D_1+\theta},\quad
\rho=\frac{D_1+\theta}{D_x+\theta}>1.
\]

The explicit positive prefactor is

\[
B_{\ell,\theta}(x)
=\sqrt{\frac{D_1}{D_x}}\,
\frac{\ell(\rho-1)}{(D_x+\theta)(1-r_1)}.
\tag{5}
\]

To retain the growing order, start from the exact Poisson integral

\[
I_n(az)=\frac{(az/2)^n}{\sqrt\pi\,\Gamma(n+1/2)}
\int_{-1}^1e^{azt}(1-t^2)^{n-1/2}\,dt.
\tag{6}
\]

The phase \(zt+\theta\log(1-t^2)\) has a unique nondegenerate maximum at \(t_*=z/(\sqrt{\theta^2+z^2}+\theta)\). On compact positive ranges of \((\theta,z)\), this saddle stays uniformly inside \((-1,1)\). Laplace expansion and Stirling's formula give, using \(\theta_a=n/a\) exactly,

\[
I_n(az)=
\frac{e^{a\psi_{\theta_a}(z)}}
{\sqrt{2\pi a\sqrt{\theta_a^2+z^2}}}
\bigl(1+O(a^{-1})\bigr).
\tag{7}
\]

The ratio \(I_{n+1}(az)/I_n(az)\) is also exactly the expectation of t under the positive integral in (6), so it tends uniformly to \(t_*\).

For \(P_n(x)=x^{n/2}I_n(\lambda\sqrt x)\) and \(Q_n(x)=x^{-n/2}I_n(\lambda\sqrt x)\), the interior formula is

\[
v_n(x)=\frac{P_n(x)-Q_{n+1}(x)}{d_n}
-\frac{P_{n+1}(x)-Q_{n+2}(x)}{d_{n+1}}.
\]

The normalizer obeys \(d_n/I_n(\lambda)\to1-r_1>0\). The ratio of the two normalized Q terms tends to \(\rho>1\), whereas \(P_n/Q_{n+1}=x^{n+1/2}/[I_{n+1}(\lambda\sqrt x)/I_n(\lambda\sqrt x)]\) is exponentially small on the stated interval. This proves (4)–(5), including absence of exponential cancellation in the adjacent subtraction.

The useful phase identities are

\[
\partial_x h_{\ell,\theta}(x)
=\frac{\ell^2}{2(\sqrt{\theta^2+\ell^2x}+\theta)}>0,
\qquad h_{\ell,\theta}(1)=0,
\]

\[
\partial_\theta h_{\ell,\theta}(x)
=\log\frac{\sqrt{\theta^2+\ell^2}+\theta}
{\sqrt{\theta^2+\ell^2x}+\theta}>0\quad(x<1).
\tag{8}
\]

Thus \(h_{\ell,\theta}\le0\), and its limit as \(\theta\downarrow0\) is \(\ell(\sqrt x-1)\). The phase agrees with the fixed-order limit; the uniform prefactor assertion (4) itself excludes \(\theta=0\).

## Source overlap

Specialize to \(\gamma=1/4\), \(\kappa=1/10\), and the vacuum-only deletion source

\[
\nu_a=-\mathbf1_{0<E\le\kappa a}\,q_a^{\rm vac}(E,J)\,d\omega_J.
\]

The source estimates inherit the denominator-one vacuum factorization and signed-remainder bounds stated in the source-specific section of [inverse-rate.md](../output/inverse-rate.md). The positive leading vacuum term has scalar rate \(4\pi\sqrt y\) at \(E=ay\), all spins have no larger rate, and the signed remainder has upper rate \(2\pi\sqrt y\), with polynomial prefactors. The scalar numerator retains its zero at E = 0. Positivity of the entire signed source is not assumed.

Let

\[
S(\theta)=\frac{4\pi}{\sqrt{10}}+h_{\pi,\theta}(3/5).
\tag{9}
\]

Uniformly on compact positive order ranges,

\[
\langle V_{n,C},\nu_a\rangle<0
\quad\hbox{eventually},\qquad
\log|\langle V_{n,C},\nu_a\rangle|
=aS(\theta_a)+O(\log a).
\tag{10}
\]

For the source maximum, put \(t=\theta/\pi\), \(x=1-4y\), and \(D(y)=\sqrt{t^2+1-4y}+t\). Then

\[
\frac{d}{dy}\left[4\pi\sqrt y+h_{\pi,\theta}(1-4y)\right]
=2\pi\left(\frac1{\sqrt y}-\frac1{D(y)}\right)>0
\quad(0<y\le1/10),
\tag{11}
\]

because \(D(y)\ge\sqrt{1-4y}>\sqrt y\). The remainder phase is also increasing:

\[
\frac{d}{dy}\left[2\pi\sqrt y+h_{\pi,\theta}(1-4y)\right]
=\pi\left(\frac1{\sqrt y}-\frac2{D(y)}\right)>0,
\tag{12}
\]

since \(1-4y>4y\) on this interval. Its maximum is therefore

\[
G(\theta)=\frac{2\pi}{\sqrt{10}}+h_{\pi,\theta}(3/5),
\qquad S(\theta)-G(\theta)=\frac{2\pi}{\sqrt{10}}>0.
\tag{13}
\]

Near zero, the positive series give \(P_n(x),Q_n(x)\le I_n(\lambda)\) for \(0\le x\le1\), while the neighboring normalizer ratios stay bounded away from zero. The exact derivative identity \(A_n'(x)=(\lambda/2)(P_{n-1}(x)-Q_{n+2}(x))\), where \(A_n=P_n-Q_{n+1}\), gives

\[
|v_{n,C}(E)|\le C_K\min(E,1)
\quad(0\le E\le\kappa a).
\tag{14}
\]

Indeed bounded neighboring Bessel ratios control the derivative, and converting x to E contributes \(1/C\), canceling its order-a factor. Since \(G(\theta)\ge G(0+)>0\), choose \(\delta>0\) with \(4\pi\sqrt\delta<G(0+)\). The source region \(E\le\delta a\) has smaller rate and is absolutely integrable at the scalar origin. On \([\delta a,\kappa a]\), the window is uniformly positive. The scalar interval \([\kappa a-1,\kappa a]\) supplies the lower leading rate, and the all-spin integrated measure estimate supplies the upper rate. Equation (13) rules out signed-remainder cancellation. Fixed theta terms, if included separately, have at most polynomial contribution and do not change this rate.

## Exterior tail

For general fixed \(\gamma>0\), define

\[
b_\ell(\theta)=\theta\left[1+\log\frac{\ell}{2\theta}\right],
\qquad
\tau_\ell(\theta)=b_\ell(\theta)-\psi_\theta(\ell)
\]

\[
=\theta-\sqrt{\ell^2+\theta^2}
+\theta\log\frac{\sqrt{\ell^2+\theta^2}+\theta}{2\theta}<0.
\tag{15}
\]

For every fixed \(k\ge0\) and \(p\in\{1,2\}\),

\[
\boxed{
\lim_{a\to\infty}\frac1a
\log\int_{\Omega_C^c}(1+E)^k|v_{n,C}(E)|^p\,d\mu(E)
=p\tau_\ell(\theta).}
\tag{16}
\]

The same exact rate holds with the larger region \(E>C\). Restriction to \(\Omega_C^c\) in (16) means the actual all-spin shaped exterior.

For an explicit order-uniform bound, put \(q=n+1\), \(A_q=(\lambda/2)^q/\Gamma(q+1)\), and \(u=E/C-1\). The exact exterior transform gives

\[
Hf_{n,C}(E)=u^{-q/2}J_q(\lambda\sqrt u),\qquad
|Hf_{n,C}(E)|\le\min\{A_q,u^{-q/2}\}.
\tag{17}
\]

Here \(|J_q(s)|\le(s/2)^q/\Gamma(q+1)\) follows from its normalized Poisson integral, and \(|J_q(s)|\le1\) from its integer-order Fourier integral.

Choose a fixed \(\theta_+\) larger than the order range, set \(T=\max\{1,4\theta_+^2/\ell^2\}\), \(R=C(1+T)\), and take a large enough that \(q,n+2\le\theta_+a\). Since \(q!\le q^q\), one has \(A_q^{-2/q}\le4q^2/\lambda^2\le T\). Equation (17) implies the envelope \(A_q\) on \([C,R]\) and \(A_q(E/R)^{-q/2}\) above R. Applying (1) and summing dyadic intervals gives

\[
\int_C^\infty(1+E)^k|Hf_{n,C}(E)|^p\,d\mu(E)
\le A_q^p\left[
\frac{3R^2(1+R)^k}{C}
+\frac{12R(1+2R)^k}{1-2^{k+1-pq/2}}
\right]
\tag{18}
\]

when \(pq/2>k+1\). The bracket is \(O(a^{k+1})\) uniformly in the growing orders. Stirling gives \(a^{-1}\log A_q\to b_\ell(\theta)\), and the positive normalizer gives \(a^{-1}\log d_n\to\psi_\theta(\ell)\). Apply (18) to both exterior terms of (2) to obtain the upper bound in (16).

For sharpness, put \(B_n=A_{n+1}/d_n\). The neighboring-order ratio gives

\[
\frac{B_{n+1}}{B_n}\longrightarrow
q_\theta=\frac{\sqrt{\ell^2+\theta^2}+\theta}{2\theta}>1.
\]

Uniformly for \(0\le h\le1\), the exact Bessel series gives

\[
\frac{Hf_{n,C}(C+h)}{A_{n+1}}
\longrightarrow \exp\left[-\frac{\ell^2h}{4\gamma\theta}\right].
\]

Its jth term is \([-\lambda^2h/(4C)]^j/[j!(n+2)_j]\); an exponential series dominates the absolute terms uniformly. Consequently

\[
\frac{v_{n,C}(C+h)}{B_n}
\longrightarrow(q_\theta-1)
\exp\left[-\frac{\ell^2h}{4\gamma\theta}\right]>0.
\tag{19}
\]

The scalar strip \(C<E<C+1\) lies in \(\Omega_C^c\) and has measure of polynomial size. It supplies the lower rate in (16), for every fixed k. The adjacent subtraction has not canceled the exterior exponent.

The rate \(\tau_\ell(\theta)\) increases strictly from \(-\ell\) to 0 as \(\theta\) increases. Keeping the fixed-order tail rate \(-4\pi\gamma\) at proportional order would therefore give an incorrect energy certificate.

## Truncated energy and residual

Let \(U_{n,C}=\mathbf1_{\Omega_C}V_{n,C}\) and \(W_{n,C}=\mathbf1_{\Omega_C^c}V_{n,C}\). Exact closure, positivity, and (1) imply

\[
0\le\langle U_{n,C},P_CU_{n,C}\rangle
=\langle W_{n,C},(I+\mathcal R)W_{n,C}\rangle
\]

\[
\le\|W_{n,C}\|^2+
D_0\left(\int_{\Omega_C^c}E|W_{n,C}|\,d\mu\right)^2.
\]

Thus

\[
\boxed{\limsup_{a\to\infty}\frac1a
\log\langle U_{n,C},P_CU_{n,C}\rangle
\le2\tau_\ell(\theta).}
\tag{20}
\]

This is an upper bound for the compressed energy, although (16) is an exact tail rate. Cancellation in the kernel term could make the energy smaller; no matching lower bound is claimed.

At the benchmark, let a compact Hilbert seed \(\sigma_a\), supported in \(\Omega_C\), have ordinary output \(\nu_a+r_a\,d\omega\) on that region. Its threshold can be prescribed separately; the window vanishes at zero. Write

\[
\mathcal Q_a=\langle\sigma_a,P_C\sigma_a\rangle,\qquad
\mathcal M_{a,n}
=\int_{\Omega_C}v_{n,C}\,d(\nu_a+r_a\,d\omega)
=\langle U_{n,C},P_C\sigma_a\rangle.
\]

Energy Cauchy–Schwarz gives

\[
|\mathcal M_{a,n}|
\le\langle U_{n,C},P_CU_{n,C}\rangle^{1/2}
\mathcal Q_a^{1/2}.
\tag{21}
\]

If the residual retains the source exponent,

\[
\liminf_{a\to\infty}\frac1a\log|\mathcal M_{a,n}|\ge S(\theta),
\tag{22}
\]

then

\[
\liminf_{a\to\infty}\frac1a\log\sqrt{\mathcal Q_a}
\ge S(\theta)-\tau_\pi(\theta)=K(\theta).
\tag{23}
\]

Define

\[
\mathcal D_\theta(z)=\sqrt{\theta^2+z^2}-\theta
-\theta\log\frac{\sqrt{\theta^2+z^2}+\theta}{2\theta}.
\]

Cancellation of the common normalizer phase gives

\[
\boxed{K(\theta)=\frac{4\pi}{\sqrt{10}}
+\mathcal D_\theta\!\left(\pi\sqrt{\frac35}\right).}
\tag{24}
\]

For any fixed root-energy cap \(\Lambda\), assume

\[
\limsup a^{-1}\log\sqrt{\mathcal Q_a}\le\Lambda.
\]

Without assuming (22), this cap necessarily implies

\[
\boxed{\limsup_{a\to\infty}\frac1a
\log\frac{|\mathcal M_{a,n}|}
{|\langle V_{n,C},\nu_a\rangle|}
\le-[K(\theta)-\Lambda].}
\tag{25}
\]

Each positive gap in (25) is a required exponential cancellation rate, regardless of whether that moment was explicitly included among interpolation constraints.

The base-energy target in [spatial-construction.md](spatial-construction.md) is the particular choice \(\Lambda_\beta=4\pi(1/\sqrt{10}+1/\sqrt{50})\). It is a convenient sufficient target for that construction route, not a necessary energy cap for every feasible repair.

## Certified order range

For fixed \(z>0\),

\[
\partial_\theta\mathcal D_\theta(z)
=-\log\frac{\sqrt{\theta^2+z^2}+\theta}{2\theta}<0,\qquad
\mathcal D_{0+}(z)=z,\qquad \mathcal D_\infty(z)=0.
\tag{26}
\]

There is a unique critical root

\[
\mathcal D_{\theta_*}\!\left(\pi\sqrt{\frac35}\right)
=\frac{2\pi\sqrt2}{5}.
\tag{27}
\]

The certificate (23) exceeds the base rate precisely when \(0<\theta<\theta_*\). At equality the leading exponents tie. Above \(\theta_*\), this certificate is inconclusive; (20) does not show that these orders are harmless.

The following directed rational enclosures bound \(K(\theta)-\Lambda_\beta\).

| Exact order slope | Certified enclosure |
| --- | --- |
| \(23/100\) | \([0.032308286493884089,\ 0.032308286493884090]\) |
| \(6/25\) | \([0.014899930413097258,\ 0.014899930413097259]\) |
| \(248736120771/10^{12}\) | \([0.000000000000862864,\ 0.000000000000862865]\) |
| \(248736120772/10^{12}\) | \([-0.000000000000826706,\ -0.000000000000826705]\) |

The last two rows and monotonicity prove the root enclosure stated at the beginning. These are outward-rounded rational bounds, not floating-point sign tests.

## Remote-tail comparison

The available observation estimate from [spatial-construction.md](spatial-construction.md), equation (9), bounds the relative remote output by a polynomial times \(e^{-4\pi\sqrt\gamma\,a}\sqrt{\mathcal Q_a}\). Thus a root-energy cap \(\Lambda<4\pi\sqrt\gamma=2\pi\) guarantees exponential remote decay at this benchmark. The endpoint \(\Lambda_{\rm remote}=2\pi\) is the threshold of this sufficient upper estimate; it has not been shown necessary for every repair.

Its single-window comparison has the unique critical root

\[
K(\theta_{\rm remote})=2\pi,\qquad
\mathcal D_{\theta_{\rm remote}}\!\left(\pi\sqrt{\frac35}\right)
=\pi\left(2-\frac4{\sqrt{10}}\right).
\tag{28}
\]

Monotonicity and the directed certificate below give

\[
\boxed{0.025479311543<\theta_{\rm remote}<0.025479311544.}
\tag{29}
\]

The following intervals enclose \(K(\theta)-2\pi\).

| Exact order slope | Certified enclosure |
| --- | --- |
| \(25479311543/10^{12}\) | \([0.000000000001675147,\ 0.000000000001675148]\) |
| \(25479311544/10^{12}\) | \([-0.000000000002201381,\ -0.000000000002201380]\) |
| \(1/24\) | \([-0.058498823920605157,\ -0.058498823920605156]\) |
| \(1/16\) | \([-0.124732774597124388,\ -0.124732774597124387]\) |

In particular, the actual consecutive-order matching scale \(N=\lfloor a/24\rfloor\) from [physical-moment-cost.md](physical-moment-cost.md) exceeds the range where this source-sized residual certificate alone forces violation of the remote-estimate threshold. There is strict comparison margin: \(K(1/24)<2\pi-1/20\) and \(K(1/16)<2\pi-1/10\). These are comparisons with possible energy targets, not upper bounds achieved by a constructed seed.

An unmatched residual may exceed the source exponentially, and other dual directions can require more energy. Consequently the negative signs in this table do not certify any unmatched physical moment or any complete energy cap. They show why the base threshold \(\theta_*\approx0.248736\) must not be interpreted as a necessary matching range for feasibility.

## Directed arithmetic

The complete check below uses Machin's identity for \(\pi\), alternating arctangent bounds, integer square-root bounds, and

\[
\log u=2\sum_{j\ge0}\frac{t^{2j+1}}{2j+1},
\qquad t=\frac{u-1}{u+1}\in[0,1).
\]

The omitted logarithm tail is at most \(2t^{2N+1}/[(2N+1)(1-t^2)]\). Exact power-of-two range reduction puts the logarithm argument in \([1,2]\); the added multiple of \(\log2\) uses the same series. This is needed for the small remote root, where the unreduced argument is large. Every certificate operation is rational.

```sh
uv run --no-project python - <<'PY'
from fractions import Fraction as F
from math import isqrt

def atan_bounds(x, n=64):
    s = sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n)), F(0))
    t = x**(2*n+1)/F(2*n+1)
    return (s, s+t) if n % 2 == 0 else (s-t, s)

a0, a1 = atan_bounds(F(1, 5))
b0, b1 = atan_bounds(F(1, 239))
pi0, pi1 = 16*a0-4*b1, 16*a1-4*b0

def sqrt_bounds(q, digits=40):
    d = 10**digits
    k = isqrt(q.numerator*d*d // q.denominator)
    return F(k, d), F(k+1, d)

def log_series(q, n=64):
    t = (q-1)/(q+1)
    power, total = t, F(0)
    for k in range(n):
        total += power/F(2*k+1)
        power *= t*t
    error = 2*power/(F(2*n+1)*(1-t*t))
    return 2*total, 2*total+error

def log_bounds(q):
    assert q >= 1
    k = 0
    while q > 2:
        q /= 2
        k += 1
    lo, hi = log_series(q)
    lo2, hi2 = log_series(F(2))
    return lo+k*lo2, hi+k*hi2

s0, s1 = sqrt_bounds(F(2))
base = F(2, 5)*pi0*s0, F(2, 5)*pi1*s1
t0, t1 = sqrt_bounds(F(10))
remote = pi0*(2-4/t0), pi1*(2-4/t1)

def margin(theta, target):
    r0, _ = sqrt_bounds(theta*theta + F(3, 5)*pi0*pi0)
    _, r1 = sqrt_bounds(theta*theta + F(3, 5)*pi1*pi1)
    a0, a1 = (r0+theta)/(2*theta), (r1+theta)/(2*theta)
    log0, _ = log_bounds(a0)
    _, log1 = log_bounds(a1)
    return (r0-theta-theta*log1-target[1],
            r1-theta-theta*log0-target[0])

def decimal_integer(i, places):
    sign = '-' if i < 0 else ''
    q, r = divmod(abs(i), 10**places)
    return f'{sign}{q}.{r:0{places}d}'

def directed(lo, hi, places=18):
    scale = 10**places
    lo_i = lo.numerator*scale // lo.denominator
    hi_i = -((-hi.numerator*scale) // hi.denominator)
    return '[' + decimal_integer(lo_i, places) + ', ' + \
        decimal_integer(hi_i, places) + ']'

cases = [('base 23/100', F(23, 100), base, 1),
         ('base 6/25', F(6, 25), base, 1),
         ('base root lower', F(248736120771, 10**12), base, 1),
         ('base root upper', F(248736120772, 10**12), base, -1),
         ('remote root lower', F(25479311543, 10**12), remote, 1),
         ('remote root upper', F(25479311544, 10**12), remote, -1),
         ('remote 1/24', F(1, 24), remote, -1),
         ('remote 1/16', F(1, 16), remote, -1)]
for name, theta, target, sign in cases:
    lo, hi = margin(theta, target)
    print(name, directed(lo, hi))
    if sign > 0:
        assert lo > 0
    else:
        assert hi < 0
assert margin(F(1, 24), remote)[1] < -F(1, 20)
assert margin(F(1, 16), remote)[1] < -F(1, 10)
print('Both-cap directed certificate: PASS')
PY
```

## Scope and review

The two energy comparisons have different implications. The limiting shell model's fit through \(N=\lfloor0.23a\rfloor\) falls short of the base-cap comparison range ending at \(\theta_*\). In contrast, the actual physical fit through \(N=\lfloor a/24\rfloor\) already extends beyond the remote-estimate comparison range ending at \(\theta_{\rm remote}\), with the strict margins established above. These are distinct facts about different targets.

Neither comparison decides the complete energy of a moment-matching profile. An omitted equation does not imply a source-sized residual, and an unmatched residual can also exceed the source exponentially. Linear combinations of windows and other dual directions remain uncontrolled. The physical interpolation cost must use the actual windows and source functional, as in the separate physical moment theorem.

The new conclusions are the exact growing-order source rate, exact all-spin tail rates, an upper bound for the truncated window energy, and the conditional residual-energy certificate. The missing matching lower bound for the truncated energy prevents a sharp claim about the last dangerous order. A complete construction must still control the full energy, shell reserve, threshold, and subsequent spectral completion.

Independent agents derived the source phase and signed-remainder comparison, and the exterior tail envelope and scalar-strip lower bound. The tail derivation received an additional independent normalization check. The combined certificate algebra, derivative, root, residual quantifiers, and benchmark gaps were then independently checked. The directed arithmetic above reproduces the gaps without numerical special functions.
