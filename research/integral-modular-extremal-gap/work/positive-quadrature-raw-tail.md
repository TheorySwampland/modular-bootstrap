# Raw exterior error of positive shaped quadrature

The positive Gaussian replacement of the exact canonical measure has an exponentially small raw modular error throughout the full shaped exterior. This holds uniformly over every output energy and integer spin, with every arithmetic denominator retained. It closes the raw estimate (PQS-14) in [the quadrature source reduction](positive-quadrature-source.md).

The proof uses the positive Peano kernel of Gaussian quadrature. Its part near the scalar origin is controlled by the canonical weight rather than by a complex contour surrounding that origin. Thus the rational nonzero-spin energy map causes no unresolved pole in this raw estimate. The complete inverse and threshold error remain separate; no bound for them is inferred here.

The [entry](../ENTRY.md) was reread in full. The actual canonical weight and positive Gaussian rule are those of [shaped positive quadrature](shaped-positive-quadrature-gap.md). The full physical kernel and arithmetic bound are the accepted ones recorded in [neutral exterior control](neutral-seed-tail.md). The elementary Gaussian error facts used below are derived explicitly. No numerical producer or old certificate is used. These deductions await independent review.

## Statement

Fix

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
d=\sqrt\kappa,\qquad L=\sqrt\beta=\frac35,
\qquad T=4\pi L.
\tag{PQR-1}
$$

Choose any fixed $\alpha\in[13/20,33/50]$ and put $n=\lfloor\alpha a\rfloor$. On every nonempty physical row in $\Omega_{\beta a}$, let $Q_{a,J}$ be the positive $n$-point Gaussian rule for the exact leading canonical row measure, in its shaped coordinate $v$. Let

$$
\sigma_a=\sum_JQ_{a,J}-\mu_a^{(1)},
\qquad
\mu_a^{(1)}=\rho_a^{(1)}\mathbf1_{\Omega_{\beta a}}d\omega.
\tag{PQR-2}
$$

The degree lies strictly below $\pi(L-d)$, so the cited quadrature theorem puts all nodes above the required shaped gap. This note concerns the plain Gaussian rule of the canonical measure, as used in the source reduction. It does not replace that measure by a modified signed moment functional.

For every fixed $\xi>0$, with the actual reference envelope

$$
A=2\pi\sqrt a\bigl(\sqrt{E+K}+\sqrt{E-K}\bigr),
\qquad
H_{a,K}^{\xi}(E)=\xi(a+E+1)^{-10}e^A,
\tag{PQR-3}
$$

the conclusion is

$$
\boxed{
\sup_{(E,K)\notin\Omega_{\beta a}}
\frac{|(R\sigma_a)_K(E)|}{H_{a,K}^{\xi}(E)}
\le e^{-a/20}
\quad\text{for all sufficiently large }a.
}
\tag{PQR-4}
$$

The lower charge threshold may depend on $\xi$ and $\alpha$. The exponent $1/20$ is a convenient strict margin, not an optimization.

## Uniform canonical weight

On input row $J$, set

$$
v_0=\sqrt{\frac{|J|}{2a}},\qquad
E'=a\left(v^2+\frac{v_0^4}{v^2}\right),\qquad
v_\pm=v\pm\frac{v_0^2}{v},\qquad v_0<v<L.
\tag{PQR-5}
$$

The exact row measure has density
$w_{a,J}(v)=16\prod_\pm\sinh(A_av_\pm)\sinh(B_av_\pm)/v$,
where $A_a+B_a=2\pi a$ and $0<B_a\le2\pi$ for $a>2$.
The inequalities $\sinh x\le e^x/2$ and $\sinh x\le xe^x$, together with $v_+v_-\le v^2$, give the uniform bound

$$
0\le w_{a,J}(v)
\le4B_a^2v\,e^{4\pi av}
\le K_\beta e^{4\pi av},
\qquad K_\beta=16\pi^2L.
\tag{PQR-6}
$$

This includes the scalar row down to its integrable origin and rows with arbitrarily short physical intervals. In particular, summing the $O(a)$ rows gives
$\mu_a^{(1)}(\Omega_{\beta a})\le\operatorname{poly}(a)e^{Ta}$.
The Gaussian weights preserve each row mass, so
$\|\sigma_a\|_{\rm TV}=2\mu_a^{(1)}(\Omega_{\beta a})$.

## Positive error kernel

Write $N=2n$, $\tau=4\pi a$, and let $p_{n,J}$ be the monic orthogonal polynomial of the row measure. Put $h_{n,J}=\int p_{n,J}^2w_{a,J}dv$ and
$\mathcal L_J(F)=\int Fw_{a,J}dv-Q_{a,J}(F)$.
Gaussian exactness gives the Peano representation

$$
\mathcal L_J(F)=\int_{v_0}^L F^{(N)}(t)\,\mathcal K_J(t)\,dt,
\qquad
\mathcal K_J(t)\ge0,
\qquad
\int\mathcal K_J(t)\,dt=\frac{h_{n,J}}{N!}.
\tag{PQR-7}
$$

For completeness, its kernel is
$\mathcal L_J((v-t)_+^{N-1})/(N-1)!$.
Hermite interpolation at the Gaussian nodes shows that a function with nonnegative $N$th derivative has nonnegative quadrature error; approximation applies this fact to the truncated power and proves $\mathcal K_J\ge0$.
Evaluating the representation on $v^N/N!$ gives its total integral, since $v^N-p_{n,J}^2$ has degree at most $N-1$.
Exactness on $(v-t)^{N-1}$ also gives the same kernel using $(t-v)_+^{N-1}$. Dropping its nonnegative quadrature term and applying (PQR-6) yields

$$
\mathcal K_J(t)
\le\frac{K_\beta e^{\tau t}}{(N-1)!}
\int_0^{t-v_0}u^{N-1}e^{-\tau u}\,du.
\tag{PQR-8}
$$

The total kernel mass has a complementary bound. The monic trial
$n!\tau^{-n}L_n(\tau(L-v))$, where $L_n$ is the ordinary Laguerre polynomial, has squared norm at most its full exponential-weight norm on $v\le L$. The identity $\int_0^\infty L_n(x)^2e^{-x}dx=1$, which follows from Rodrigues' formula by integration by parts, gives

$$
h_{n,J}
\le K_\beta e^{\tau L}\frac{(n!)^2}{\tau^{2n+1}}.
\tag{PQR-9}
$$

Both bounds are uniform in the row and its endpoint $v_0$. No lower bound for the row length is required.

## The actual cosine phase

At a physical output $(E,K)$, put
$u=\sqrt{(E+K)/a}$, $w=\sqrt{(E-K)/a}$ and $s=A/a=2\pi(u+w)$.
The product of the two physical cosines in arithmetic denominator $m$ is one half of the sum of two cosines with phases of the form

$$
\frac a m\left(c_1v+c_2\frac{v_0^2}{v}\right),
\qquad |c_1|,|c_2|\le s.
\tag{PQR-10}
$$

Indeed the two coefficient pairs are
$2\pi(u+w,\operatorname{sgn}(J)(u-w))$ and
$2\pi(u-w,\operatorname{sgn}(J)(u+w))$.
On the scalar row the inverse-power term is zero.

Consider the analytic function
$F_m(z)=\cos[(a/m)(c_1z+c_2v_0^2/z)]-1$.
On a circle $|z-t|=r<t$, its imaginary phase is bounded by

$$
\frac{asr}{m}
\left(1+\frac{v_0^2}{(t-r)^2}\right).
\tag{PQR-11}
$$

On each circle used below, the absolute phase is at most $C as/m$, with a fixed $C$. The elementary complex cosine estimate therefore gives
$|F_m|\le C a^2s^2m^{-2}$ times the exponential of (PQR-11).
Keeping this $m^{-2}$ factor is essential for summing all arithmetic denominators.

For the moment restrict the output to

$$
T\le s\le s_*:=T+\frac1{10}.
\tag{PQR-12}
$$

All following constants are uniform in this interval and in the actual coefficient pairs (PQR-10).

## Error away from the origin

On $t\ge d$, use the fixed Cauchy radius $r_*=3/50<d$. Since $v_0\le t$,

$$
s r_*\left(1+\frac{v_0^2}{(t-r_*)^2}\right)
\le\Gamma:=s_*r_*\left(1+\frac{d^2}{(d-r_*)^2}\right)
<\frac{111}{100}.
\tag{PQR-13}
$$

The circle stays away from the pole at zero even if the physical input interval begins below $d$. Cauchy's estimate, (PQR-7) and (PQR-9) bound this part of the quadrature error by

$$
\frac{\operatorname{poly}(a)}{m^2}
e^{Ta+a\Gamma}
\left(\frac{n}{4\pi e a r_*}\right)^{2n}.
\tag{PQR-14}
$$

Stirling factors not displayed are polynomial. Uniformly for the stated degree interval,
$\alpha/(4\pi e r_*)<1/3$ and $2\alpha\ge13/10$.
Since $\log3>1$, the relative exponential rate in (PQR-14) is strictly less than
$111/100-13/10=-19/100$.
The generous numerical inequalities follow, for example, from $d>3/8$, $\pi<22/7$, $\pi>31/10$ and $e>27/10$.

## Error near the origin

It remains to estimate the portion $v_0<t<d$, when it exists. Put
$\ell=t-v_0$ and choose the Cauchy radius

$$
r=\min\left\{\ell,\frac{n}{a s_*}\right\}.
\tag{PQR-15}
$$

For $v_0>0$ the circle stays at real part at least $v_0$, so (PQR-11) is at most $2as_*r$. For $v_0=0$, the phase is entire and has the smaller bound $as_*r$; the possible circle contact with zero is harmless. The absolute phase is uniformly bounded by $3as_*d/m$.
Combining Cauchy's estimate with the left kernel bound (PQR-8) reduces the error integrand, up to $\operatorname{poly}(a)m^{-2}$, to

$$
N e^{\tau t+2as_*r}r^{-N}
\int_0^\ell u^{N-1}e^{-\tau u}\,du.
\tag{PQR-16}
$$

If $\ell\ge n/(as_*)$, extend the integral to infinity. Stirling's formula and $2as_*r=N$ then bound (PQR-16) by
$\operatorname{poly}(a)e^{\tau t}(s_*/(2\pi))^N$.
If $\ell<n/(as_*)$, its integrand $u^{N-1}e^{-\tau u}$ is increasing up to $\ell$ for all sufficiently large $a$, because $s_*>2\pi$. Its integral is at most $\ell^Ne^{-\tau\ell}$, and $r=\ell$ cancels the apparent small-radius singularity. The resulting exponent is at most
$\tau t+2n(1-2\pi/s_*)$.
The inequality $1-x^{-1}\le\log x$ for $x>0$ gives the same preceding upper bound.

Consequently the entire near-origin part has rate at most

$$
4\pi d+2\alpha\log\frac{s_*}{2\pi}<5.24<T.
\tag{PQR-17}
$$

For the displayed coarse bound, use $d<.39$, $\pi<22/7$, $s_*/(2\pi)<5/4$ and $\log(5/4)<1/4$. This argument includes all rows with $v_0\to0$; it never extends their rational phase through its pole.

## Arithmetic sum and unbounded output

Equations (PQR-14)--(PQR-17) prove, for each row and each phase in (PQR-10),

$$
|\mathcal L_J(F_m)|
\le\frac{\operatorname{poly}(a)}{m^2}
\exp[(T-19/100+o(1))a],
\qquad T\le A/a\le T+1/10.
\tag{PQR-18}
$$

The $o(1)$ is uniform in the input row and the indicated output region. The low part has a much larger strict margin. The same estimate applies to the cosine product minus one by taking its two phases.

Every row mass of $\sigma_a$ vanishes, and its scalar first $v$-moment vanishes. Thus the continued arithmetic constants and the scalar rank term of $R$ cancel exactly. The remaining kernel is the full physical cosine series. Its coefficient obeys $|S(K,J;m)|/m\le1$. Summing (PQR-18) over all $m\ge1$ and the $O(a)$ input rows therefore gives the same strict rate for $(R\sigma_a)_K(E)$. In the output region (PQR-12), $E=O(a)$, so division by (PQR-3) costs only a polynomial and retains the margin.

For the rest of the exterior, $A\ge(T+1/10)a$. The physical all-denominator kernel bound and (PQR-6) give

$$
|(R\sigma_a)_K(E)|
\le36\pi\sqrt{2\beta a E}\,\|\sigma_a\|_{\rm TV}
\le\operatorname{poly}(a)\sqrt E\,e^{Ta}.
\tag{PQR-19}
$$

Since $E\le A^2/(8\pi^2a)$, the full envelope ratio is a fixed polynomial in $a,A$ times $e^{Ta-A}$. Its supremum for $A\ge(T+1/10)a$ is at most $e^{-(1/10-o(1))a}$. Together with the near-output estimate this proves (PQR-4), including arbitrarily large energy, every output spin and spin openings.

The positive quadrature discrepancy therefore has an affordable raw field even though its total variation has exactly the exterior reserve exponent. The remaining test is its complete nonraw seminorm (PQS-13), including the actual inverse and repaired threshold. This note supplies no estimate for that different quantity.
