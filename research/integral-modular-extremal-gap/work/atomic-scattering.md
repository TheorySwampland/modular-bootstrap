# Atomic homogeneous spectrum

For every finite $g>0$, there is an infinite-dimensional space of nonzero **signed** modular spectra with integer spin, uncensored support $E\ge|J|$, gap at least $g$, no vacuum or threshold atom, and a locally finite purely atomic measure on every row. The complete total variation grows polynomially, so absolute thermal convergence holds. All coefficients can be chosen real algebraic.

This is an actual all-spin atomic construction in the homogeneous problem, not merely a scalar scattering identity. It supplies no positive integral spectrum and changes no bound on $\gamma_{\mathbb Z}$. The signs are essential, and the square-modulus construction below cannot be rationalized by a common normalization when $g>1/2$.

## Finite algebraic datum

Put $A=\sqrt{2g}$ and choose an integer $M\ge2A+2$. Set

$$
T=2M,\qquad N=T^2,\qquad K=\lceil TA\rceil.
\tag{1}
$$

On $N$-periodic vectors, use the normalized finite Fourier matrix

$$
(Ua)_r=\frac1T\sum_{s=0}^{N-1}e^{-2\pi irs/N}a_s.
\tag{2}
$$

Choose a nonzero real vector satisfying

$$
Ua=a,\qquad
a_0=a_1=\cdots=a_{K-1}=0,\qquad
\sum_{n\ge1}\frac{a_n}{n^2}=0.
\tag{3}
$$

These are finite algebraic linear conditions. First, $U^2$ is reflection, so a fixed vector is even. Its real fixed space has dimension $M^2+1$: the quadratic sum is $T(1-i)$, hence $\operatorname{tr}U=1-i$, $\operatorname{tr}U^2=2$, and

$$
\operatorname{tr}\frac{I+U+U^2+U^3}{4}=M^2+1.
\tag{4}
$$

For the quadratic sum, write an index as $r+Tk$, with $0\le r,k<T$. Summing in $k$ leaves only $r=0,T/2$, with factors $1,-i$, respectively. The fixed space is defined over the real algebraic numbers.

The last condition in (3) is also algebraic after removing a common factor:

$$
\sum_{n\ge1}\frac{a_n}{n^2}
=\frac{\pi^2}{2N^2}\sum_{r=1}^{N-1}
a_r\csc^2\!\left(\frac{\pi r}{N}\right).
\tag{5}
$$

This follows from evenness and [DLMF 4.22.4](https://dlmf.nist.gov/4.22.E4). Thus (3) leaves dimension at least $M^2-K>0$. Taking $M$ arbitrarily large makes these dimensions unbounded. Exact linear algebra, rather than rounding the entries of a numerical Fourier eigenvector, defines the construction.

Let $\mu_{\rm ar}$ denote the arithmetic Möbius function. Define

$$
c_n=(\mu_{\rm ar}*a)(n),\qquad
w_n=\frac{Tc_n}{n},\qquad R_n=\frac nT.
\tag{6}
$$

Then $c_n=0$ for $n<K$, and $|c_n|\le \|a\|_\infty d(n)$, where $d(n)$ counts divisors.

## Convergent modular series

Use the reduced radius theta function

$$
\Theta_R(x+iy)
=\sqrt y\sum_{m,\ell\in\mathbb Z}
e^{-\pi y(m^2R^2+\ell^2R^{-2})+2\pi im\ell x},
\tag{7}
$$

and define

$$
\boxed{
F(\tau)=\sum_{n\ge1}w_n
\left[\frac{\Theta_{R_n}(\tau)}2
-\frac{R_n+R_n^{-1}}2\right].
}
\tag{8}
$$

The bracket is modular and is $-1/(2R_n)$ plus a superexponentially small term as $R_n\to\infty$, uniformly with derivatives on compact subsets of $\mathbb H$. Consequently (8) converges absolutely and locally normally, since $\sum_n d(n)/n^2<\infty$. The subtraction is inside each summand. Its two parts are not separately summed.

Each bracket has zero automorphic mean and zero cusp overlap. The radius-theta spectral identity establishing this is [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, equations (3.13)–(3.14) and appendix C](https://arxiv.org/html/2107.10744v2). The Schwartz-radius construction in [infinite scalar synthesis](infinite-spectrum.md) justifies these statements also for the convergent infinite combination (8).

All nonzero-spin atoms are explicit. For $n,m,\ell\ge1$, they have

$$
\boxed{
E_{n,m,\ell}
=\frac12\left(\frac{m^2n^2}{N}+\frac{\ell^2N}{n^2}\right),
\qquad J=\pm m\ell,\qquad \text{weight }w_n.
}
\tag{9}
$$

Coincident atoms are combined. At fixed energy cutoff there are only finitely many contributing triples: first $n\le T\sqrt{2E}$, and then both $m,\ell$ are bounded. The arithmetic–geometric mean inequality gives $E_{n,m,\ell}\ge|J|$, while
$E_{n,m,\ell}\ge n^2/(2N)\ge g$.

## Exact scalar cancellation

The scalar spectrum is also purely atomic:

$$
\boxed{
E_n=\frac{n^2}{2N},\qquad
b_n=a_n+\frac Tn\sum_{d\mid n}\varphi(d)a_{n/d}.
}
\tag{10}
$$

Here is a direct proof including the threshold and continuous terms. Write

$$
\theta(s)=\sum_{k\ge1}e^{-\pi k^2s},\qquad
\theta_a(y)=\sum_{n\ge1}a_ne^{-\pi yn^2/T^2}.
\tag{11}
$$

Poisson summation for the weighted comb and (2)–(3) give

$$
\theta_a(y)=y^{-1/2}\theta_a(1/y).
\tag{12}
$$

For one radius, Poisson summation of its reciprocal scalar tower rewrites the **complete** scalar coefficient as

$$
\frac{[\Theta_R/2-(R+R^{-1})/2]_0(y)}{\sqrt y}
=\theta(yR^2)+\frac R{\sqrt y}\theta(R^2/y)
-\frac1{2R\sqrt y}.
\tag{13}
$$

All three resulting sums are absolutely convergent after multiplication by $w_n$ and summation in $n$. The first has coefficients

$$
T\sum_{d\mid n}\frac{c_d}{d}
=\frac Tn(\mathrm{id}*c)(n)
=\frac Tn(\varphi*a)(n).
\tag{14}
$$

The second is

$$
\frac1{\sqrt y}\sum_n c_n\theta\!\left(\frac{n^2}{T^2y}\right)
=\frac1{\sqrt y}\theta_a(1/y)
=\theta_a(y),
\tag{15}
$$

using $1*c=a$. The final term vanishes exactly:

$$
-\frac{T^2}{2\sqrt y}\sum_n\frac{c_n}{n^2}
=-\frac{T^2}{2\zeta(2)\sqrt y}\sum_n\frac{a_n}{n^2}=0.
\tag{16}
$$

Therefore, for every $y>0$,

$$
\boxed{
\frac{F_0(y)}{\sqrt y}
=\sum_{n\ge1}b_ne^{-\pi yn^2/T^2}.
}
\tag{17}
$$

There is neither a scalar threshold atom nor a continuum. Since $b_n=0$ for $n<K$, the scalar gap is at least $g$. The disappearance of the reciprocal light towers is an exact identity of the convergent thermal sums (13)–(16); it is not a termwise cancellation of divergent atomic measures.

## Variation and nontriviality

Put $A_0=\|a\|_\infty$. Since $\sum_{d\mid n}\varphi(d)=n$,

$$
|b_n|\le(1+T)A_0.
\tag{18}
$$

The scalar total variation up to energy $H$ is therefore at most
$(1+T)A_0T\sqrt{2H}$. For each radius, there are at most $2H$ positive pairs $(m,\ell)$ contributing below $H$. Including both signs of spin gives

$$
|\mu_{\ne0}|([0,H])
\le4HTA_0\sum_{n\le T\sqrt{2H}}\frac{d(n)}n
\le C HTA_0\log^2(2+T\sqrt H).
\tag{19}
$$

This bounds the **total** variation over all spins, including coincident atoms before their cancellation. It proves local finiteness and absolute thermal convergence at every positive temperature.

Let $n_0$ be the first positive index with $a_{n_0}\ne0$. Then

$$
b_{n_0}=\left(1+\frac T{n_0}\right)a_{n_0}\ne0.
\tag{20}
$$

Thus the map from the finite datum to the scalar measure, and hence to $F$, is injective. The unbounded dimension following (5) proves the stated infinite-dimensional existence result for each fixed $g$.

The function is necessarily signed. If all its atomic weights were nonnegative, any nonzero atom would give $F(iy)\ge c\sqrt y$ as $y\downarrow0$. Modularity and the positive gap instead give $F(iy)=F(i/y)=O(y^{-1/2}e^{-c'/y})$, a contradiction. The constructed functions are homogeneous corrections, not partition functions with a positive vacuum.

## Scattering class and regularity

This construction lies inside the tempered scalar interface of [infinite scalar synthesis](infinite-spectrum.md). Its radius distribution is the ordinary signed atomic measure

$$
\eta
=T\sum_{n\ge1}\frac{c_n}{n}
\left[
\delta_{2\log(n/T)}+\delta_{-2\log(n/T)}
\right].
\tag{21}
$$

It is tempered: pairing its total variation with a sufficiently rapidly decaying power of $1+|v|$ converges, since $|c_n|\le A_0d(n)$. Formula (8) is exactly the theta pairing $\mathcal E[\eta]$. Its evenness gives the scalar scattering equation $\mathsf QD_0^u=D_0^u$.

One can also check temperedness directly from the scalar count. The periodic sequence $a_n$ has mean zero because $(Ua)_0=a_0=0$. Its partial sums are bounded. Furthermore,

$$
\sum_{d\le X}\frac{\varphi(d)}d
=\frac X{\zeta(2)}+O(\log(2X)).
\tag{22}
$$

Applying (22) to the second term of (10), the linear term vanishes by (3), and the remaining sum is $O(\log^2(2X))$. The omitted tail of $\sum a_n/n^2$ contributes only $O(X^{-1})$ by bounded partial sums. Thus the scalar cumulative count is $O(\log^2 E)$, so its pushforward to log energy is tempered.

There is no contradiction with the earlier theorem excluding scalar atoms when the second cumulative primitive is integrable. Here that hypothesis fails explicitly. For primes $p\equiv1\pmod N$ with $p\nmid n_0$, the divisors of $n_0p$ split into $d$ and $pd$ with $d\mid n_0$. Minimality of $n_0$ and periodicity imply

$$
(\varphi*a)(n_0p)=p\,a_{n_0},\qquad
b_{n_0p}=\left(1+\frac T{n_0}\right)a_{n_0}.
\tag{23}
$$

There are infinitely many such primes by [Dirichlet's theorem](https://dlmf.nist.gov/27.12#E8). The neighboring possible scalar energies in the square lattice have separation comparable to $n_0p/N$. Let $C''=D_0$ be its second primitive and choose a smooth bump equal to one at $E_{n_0p}$, supported inside the neighboring gaps, with width $\ell_p\asymp n_0p/N$. Then

$$
|b_{n_0p}|
=|\langle C,\phi_p''\rangle|
\le C_1\ell_p^{-2}\int_{\operatorname{supp}\phi_p}|C(E)|\,dE.
\tag{24}
$$

The fixed nonzero mass in (23) forces these local $L^1$ norms to grow like $\ell_p^2$. Hence $C\notin L^1$. The same repeated nonzero masses show that the spectrum does not have finite total variation; the polynomial bound (19) does not assert finite total mass.

## Rational normalization barrier

For the square modulus $N=T^2$ used here, a nonzero rational Fourier-fixed vector cannot vanish at every $1\le n\le T$. Indeed, applying each cyclotomic Galois automorphism to $Ua=a$ shows that a rational $a$ is invariant under multiplication of the index by every unit modulo $N$. It is therefore constant on gcd classes and has a unique expansion

$$
a_n=\sum_{d\mid N}\alpha_d\mathbf1_{d\mid n}.
\tag{25}
$$

The Fourier transform sends

$$
U\mathbf1_{d\mid n}
=\frac Td\,\mathbf1_{N/d\mid n}.
\tag{26}
$$

If $a_n=0$ for $1\le n\le T$, triangular Möbius inversion gives $\alpha_d=0$ for each divisor $d\le T$. Fourier invariance pairs $d$ with $N/d$, so all remaining coefficients vanish too.

For $g>1/2$, (3) contains this entire zero block. Thus the nonzero admissible input vectors are intrinsically nonrational. Moreover, if a common nonzero normalization made every scalar coefficient $b_n$ rational, the triangular formula (10), whose coefficient of $a_n$ is $1+T/n$, would make every normalized $a_n$ rational. This is impossible. In particular there is no common scaling that makes this family's scalar weights integral.

A Galois trace cannot be used without rechecking Fourier invariance and the zero block: if it retained both and were nonzero rational, it would contradict (25)–(26). This is a barrier for this explicit square-modulus construction, not a classification of all integral homogeneous modular spectra.

The result supplies actual noncompact atomic cancellation with an arbitrary gap and compatible spin rows. To turn it into a positive integral deformation, a further mechanism must control negative atomic coefficients at their exact locations and overcome the rational-normalization barrier. A positive continuous reserve cannot absorb a negative atom. Neither requirement is solved by the present family.
