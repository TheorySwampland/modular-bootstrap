# Positive thermal truncation by odd Laguerre jets

For every fixed hotter temperature, sufficiently long geometric sums of the genuine odd thermal jets have nonnegative primary response on the entire allowed half-line. Their exact jet budget uniformly bounds the hotter transform of the spectrum truncated at energy proportional to the jet order. They also bound the removed self-dual tail exponentially, including polynomial moments through a sufficiently small linear fraction of the available order.

This supplies a global primary sign argument that a Taylor approximation of hotter evaluations alone lacks. The original finite witness can still have arbitrarily large hotter transform beyond the cutoff. No existence theorem or improved asymptotic gap bound is inferred here.

The [entry](../ENTRY.md) was read in full. The genuine odd Laguerre equations and complete vacuum quartet are those of [integer jet compactness](integer-jet-compactness.md). The positivity proof below is elementary. No old certificate was replayed and no independent audit was commissioned.

## Exact finite hypothesis

Write $u=4\pi E$, and suppose a positive measure $\mu$, with integer spin and $E\ge |J|$, has shifted gap $u\ge u_0>1$. Integer multiplicities may be imposed but are not needed for the estimates. At charge $a\ge2$, suppose its genuine thermal crossing jets through an odd order $N$ are exact. Equivalently,

$$
\int e^{-u/2}L_n(u)\,d\mu=-A_{a,n},\qquad 1\le n\le N,\quad n\text{ odd},
\tag{PLT-1}
$$

where

$$
A_{a,n}=e^{2\pi a}L_n(-4\pi a)-2e^{2\pi(a-1)}L_n(4\pi(1-a))+e^{2\pi(a-2)}L_n(4\pi(2-a)).
\tag{PLT-2}
$$

All three thermal terms in (PLT-2) are retained; the middle term represents both vacuum null states. Write $V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2$.

Fix $0<t<1$, and define

$$
z=\frac{1-t}{1+t},\qquad
c_t=\frac{1+t}{4}\left[1-t^{-1}e^{-u_0(t^{-1}-t)/2}\right]>0,
\qquad
\delta_t=-\log z-2t>0.
\tag{PLT-3}
$$

For the first positivity, the zero of the bracketed thermal kernel is $2t\log(1/t)/(1-t^2)<1$. The inequality follows from $\log x<(x-x^{-1})/2$ for $x>1$. The last positivity follows from $-\log z=2\operatorname{arctanh}t>2t$.

The explicit order requirement used below is

$$
4N\ge u_0,\qquad
\frac{z^{N+2}}{1-z^2}\le\frac{c_t}{2}e^{-2tN}.
\tag{PLT-4}
$$

Thus it suffices that $N\delta_t\ge\log[2z^2/(c_t(1-z^2))]$, in addition to $4N\ge u_0$. A negative right side requires no extra restriction.

## Global polynomial sign

Set

$$
P_{N,z}(u)=-\sum_{\substack{1\le n\le N\\n\text{ odd}}}z^nL_n(u).
\tag{PLT-5}
$$

The Laguerre generating function gives

$$
H_z(u):=e^{-u/2}P_{\infty,z}(u)
=\frac{1+t}{4}\left[e^{-tu/2}-t^{-1}e^{-u/(2t)}\right]
\ge c_te^{-tu/2}\qquad(u\ge u_0).
\tag{PLT-6}
$$

The elementary Laguerre bound

$$
|e^{-u/2}L_n(u)|\le1\qquad(u\ge0)
\tag{PLT-7}
$$

can be obtained from a unitary translation. If $\phi_n(x)=(\sqrt\pi\,2^nn!)^{-1/2}H_n(x)e^{-x^2/2}$ is the normalized Hermite function, then

$$
\int_{\mathbb R}\phi_n(x)\phi_n(x+s)\,dx=e^{-s^2/4}L_n(s^2/2).
\tag{PLT-8}
$$

For completeness, insert the Hermite generating functions $e^{2xv-v^2}$ and $e^{2(x+s)w-w^2}$. Gaussian integration gives $\sqrt\pi e^{-s^2/4}e^{2vw+s(w-v)}$. Taking the coefficient of $v^nw^n$, with the Hermite normalization, yields (PLT-8). Cauchy–Schwarz and translation invariance of the $L^2$ norm prove (PLT-7).

Consequently the omitted odd terms obey the uniform estimate

$$
\left|e^{-u/2}P_{N,z}(u)-H_z(u)\right|
\le\frac{z^{N+2}}{1-z^2}.
\tag{PLT-9}
$$

On $u_0\le u\le4N$, equations (PLT-4), (PLT-6), and (PLT-9) imply

$$
\boxed{P_{N,z}(u)\ge\frac{c_t}{2}e^{(1-t)u/2}.}
\tag{PLT-10}
$$

Every zero of $L_n$ lies in $0<u<4n$, as follows from its Jacobi matrix. For odd $n\le N$, the polynomial $-L_n(u)$ has positive leading coefficient and all its zeros below $4N$. Thus every summand in (PLT-5) is nonnegative when $u\ge4N$. Together with (PLT-10), this proves

$$
\boxed{P_{N,z}(u)\ge0\quad\text{for every }u\ge u_0.}
\tag{PLT-11}
$$

The tail sign is exact; no approximation to an exponential is used outside the finite interval.

## Exact budget and hotter cap

For $a\ge2$, the numbers $A_{a,n}$ are positive. Indeed, $f_n(x)=e^{2\pi x}L_n(-4\pi x)$ has a power series with nonnegative coefficients, so its second derivative is strictly positive on $x\ge0$; equation (PLT-2) is its unit second difference at $a-2,a-1,a$.

It follows from (PLT-1) that

$$
\int e^{-u/2}P_{N,z}(u)\,d\mu=B_{a,N}(z):=\sum_{\substack{1\le n\le N\\n\text{ odd}}}z^n A_{a,n}
\le B_a(z),
\tag{PLT-12}
$$

where the complete generating function evaluates the infinite sum exactly:

$$
B_a(z)=\frac{1+t}{4}\left[t^{-1}V_a(1/t)-V_a(t)\right]
\le\frac{1+t}{4t}e^{2\pi a/t}.
\tag{PLT-13}
$$

Let $\mu^{\le N}$ denote the restriction to $u\le4N$, equivalently $E\le N/\pi$. The global nonnegativity in (PLT-11) permits discarding the entire complementary tail from the budget. Equation (PLT-10) gives

$$
\boxed{\int e^{-2\pi tE}\,d\mu^{\le N}\le\frac{2B_a(z)}{c_t}.}
\tag{PLT-14}
$$

For a compact charge window this is uniform in $N$. The cutoff measure remains positive, integral when the input is integral, and on the original physical integer-spin support. Its vacuum is left unchanged.

If (PLT-1) instead has residuals $\epsilon_n$, every upper bound below remains valid after replacing $B_a(z)$ by $B_a(z)+\sum_{n\le N,\ n\text{ odd}}z^n|\epsilon_n|$. This statement uses residuals in the Laguerre normalization; converting a different jet-error norm must retain its coefficient factors.

This is deliberately a bound on the cutoff measure. Uniform bounds on finitely many jet magnitudes do not by themselves bound the original hotter transform: a scalar packet with integer multiplicity $\lfloor e^{2\pi R}R^{-(N+2)}\rfloor$ at energy $R\to\infty$ has jets tending to zero through fixed order $N$, but divergent transform at every $t<1$.

## Exponential self-dual tail bound

Each $-L_n(u)$, $n\le N$ odd, is increasing on $u\ge4N$, because its positive-leading root product has all roots below $4N$. Hence (PLT-10) at the endpoint gives

$$
\boxed{\int_{u>4N}e^{-u/2}\,d\mu
\le\frac{2B_a(z)}{c_t}e^{-2(1-t)N}.}
\tag{PLT-15}
$$

There is a useful bound for growing polynomial moments. For $0\le k<N$, define

$$
Q_{N,k,z}(u)=-\sum_{\substack{k<n\le N\\n\text{ odd}}}z^nL_n(u).
\tag{PLT-16}
$$

For $u\ge4N$, every summand of $Q_{N,k,z}(u)/u^k$ is increasing: its logarithmic derivative is

$$
\sum_{j=1}^n\frac1{u-r_{n,j}}-\frac{k}{u}\ge\frac{n-k}{u}>0.
\tag{PLT-17}
$$

At $u=4N$, the terms removed from $P_{N,z}$ have total absolute value at most

$$
(k+1)e^{4\sqrt{Nk}}.
\tag{PLT-18}
$$

Indeed the coefficient formula gives $|L_n(u)|\le\sum_{j\ge0}(nu)^j/(j!)^2\le e^{2\sqrt{nu}}$, and $n\le k$. If

$$
(k+1)e^{4\sqrt{Nk}}\le\frac{c_t}{4}e^{2(1-t)N},
\tag{PLT-19}
$$

then $Q_{N,k,z}(4N)\ge(c_t/4)e^{2(1-t)N}$. On the tail, $0\le Q_{N,k,z}\le P_{N,z}$. Using (PLT-12) and (PLT-17) therefore yields

$$
\boxed{\int_{u>4N}u^k e^{-u/2}\,d\mu
\le\frac{4B_a(z)}{c_t}(4N)^k e^{-2(1-t)N}.}
\tag{PLT-20}
$$

For every fixed $0<\eta<(1-t)^2/4$, condition (PLT-19) holds for all sufficiently large $N$, uniformly for integers $0\le k\le\eta N$. This follows from the strict inequality $4\sqrt\eta<2(1-t)$. For a fixed $k$, (PLT-20) is an exponentially small tail bound with only a polynomial factor in $N$.

Because $|J|\le E$, the same estimate controls mixed energy-spin monomials of total degree $k$, after their fixed normalization factors. Every fixed mixed crossing jet at $i$ is such a polynomial times $e^{-2\pi E}$, so removing the tail changes it by $O_{a,k,t}(N^ke^{-2(1-t)N})$. Bounds for a linearly growing jet order must also retain the coefficients and factorial normalization of those polynomials; (PLT-20) alone does not suppress an arbitrary unnormalized derivative of growing order.

## Consequence and remaining step

At a fixed compact charge window and gap $u_0>1$, exact finite mixed-jet witnesses can be replaced by integer cutoff measures that have a uniform hotter cap at any prescribed fixed $t>0$, once $N$ is sufficiently large for that temperature. Their removed self-dual tails are exponentially small at every fixed derivative order. The required cutoff and positivity order are explicit.

This gives a quantitative replacement for the initial analytic-neighborhood step in the compactness theorem. To compile a particular nonlocal exclusion into a finite jet exclusion, one must additionally retain its functional norm, vacuum margin, and full primary sign after the cutoff and continuation errors. A local Taylor estimate without (PLT-11) cannot provide these tail bounds. No compilation of the existing asymptotic upper certificate, no all-order feasibility at a larger gap, and no change to $\gamma_{\mathbb Z}$ is claimed here.
