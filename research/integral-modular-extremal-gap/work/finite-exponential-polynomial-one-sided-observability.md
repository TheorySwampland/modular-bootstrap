# Finite exponential-polynomial one-sided observability

Date: 2026-10-22. Batch 31. This note proves a finite-dimensional lemma requested by the root agent. Its application to a particular modular jet family still requires a separate identification of an invariant coefficient and a bound on the remainder. It makes no unconditional claim about arbitrary jet corrections.

## Statement

Fix distinct complex numbers $\lambda_1,\ldots,\lambda_J$. Choose $h>0$ so that $q_j=e^{h\lambda_j}$ are distinct. Put $N=M+1$ and $d=JN$. Write

\[
f(x)=\sum_{j=1}^J e^{\lambda_jx}P_j(x),
\qquad
P_j(x)=\sum_{k=0}^{N-1}a_{j,k}\binom{x/h}{k},
\qquad
A=\max_{j,k}|a_{j,k}|.
\]

Here $\binom{z}{k}=z(z-1)\cdots(z-k+1)/k!$, including $\binom{z}{0}=1$. There is a constant $K_{\rm obs}\ge1$, depending only on the fixed exponent set and $h$, such that for every $N\ge1$,

\[
\boxed{\quad
A\le K_{\rm obs}^{N}\max_{0\le n<d}|f(hn)|
\le K_{\rm obs}^{N}\sup_{0\le x\le h(JN-1)}|f(x)|.
\quad} \tag{1}
\]

Suppose in addition that every $\lambda_j$ has nonzero imaginary part, the exponent set is closed under complex conjugation, and $f$ is real on the real axis. Choose one representative $\lambda_r=a_r+ib_r$, $b_r>0$, from each conjugate pair; let this representative set have size $s$. There are a finite positive probability measure $\mu_N$, supported on

\[
S_N=
\left\{
hn+\sum_{r=1}^s k_r\ell_r:
0\le n<JN,\quad 0\le k_r\le N
\right\},
\qquad
\ell_r=\frac{\pi}{b_r},
\tag{2}
\]

and a constant $K_{\rm sign}\ge1$, depending only on the exponent set and $h$, such that

\[
\int f\,d\mu_N=0,
\qquad
\boxed{\quad
\max_{x\in S_N}(-f(x))_+\ge K_{\rm sign}^{-N}A.
\quad} \tag{3}
\]

In particular, the support lies in $[0,L_N]$ with

\[
L_N=N\sum_{r=1}^s\ell_r+h(JN-1)=O(N).
\tag{4}
\]

The nonreal assumption is needed for the positive annihilator, not for (1). All conditioning losses are $\exp(O(N))$; there is no $N\log N$ or $N^2$ loss.

## Finite sample recovery

Set $y_n=f(hn)$ and $U=\max_{0\le n<d}|y_n|$. As a formal power series at zero,

\[
F(z)=\sum_{n\ge0}y_nz^n
=\sum_{j=1}^J\sum_{k=0}^{N-1}
a_{j,k}\frac{(q_jz)^k}{(1-q_jz)^{k+1}}.
\tag{5}
\]

Thus

\[
Q(z)=\prod_{j=1}^J(1-q_jz)^N,
\qquad
R(z)=Q(z)F(z)
\tag{6}
\]

are polynomials of degree $d$ and at most $d-1$, respectively. The first $d$ coefficients of $F$ determine every coefficient of $R$. Put

\[
\mathcal A=\prod_{j=1}^J(1+|q_j|).
\]

The sum of absolute coefficients of $Q$ is at most $\mathcal A^N$, so each coefficient of $R$ has modulus at most $\mathcal A^N U$.

Choose a fixed number

\[
0<\rho\le\frac12,
\qquad
\rho\le\frac{|1-q_i/q_j|}{2|q_i/q_j|}
\quad(i\ne j).
\tag{7}
\]

For $J=1$ the second condition is empty. Define fixed positive constants

\[
Z=\max\left(1,\max_j\frac{1+\rho}{|q_j|}\right),
\qquad
D=\min_j\prod_{i\ne j}\frac{|1-q_i/q_j|}{2}.
\tag{8}
\]

The empty product is one. For each $j$, use the local coordinate $w=1-q_jz$ and define

\[
G_j(w)=
\frac{R((1-w)/q_j)}
{\displaystyle\prod_{i\ne j}\bigl(1-(q_i/q_j)(1-w)\bigr)^N}.
\tag{9}
\]

This function is analytic on a neighborhood of $|w|\le\rho$. On that circle the numerator has modulus at most

\[
d\,\mathcal A^N U Z^{d-1}
\le d(\mathcal A Z^J)^N U,
\]

and the denominator has modulus at least $D^N$. Write $G_j(w)=\sum_{r\ge0}b_{j,r}w^r$. Cauchy's coefficient estimate gives, for $0\le r<N$,

\[
|b_{j,r}|
\le d\left(\frac{\mathcal A Z^J}{D\rho}\right)^N U.
\tag{10}
\]

This use of Cauchy's formula is only a bound on a rational function in fixed disjoint pole disks; it introduces no asymptotic analytic approximation. It can equivalently be replaced by the finite binomial expansion of the denominator in (9).

The principal part of $F$ at $z=1/q_j$ is

\[
\sum_{\ell=1}^N\frac{c_{j,\ell}}{(1-q_jz)^\ell},
\qquad
c_{j,\ell}=b_{j,N-\ell}.
\tag{11}
\]

These principal parts give all of $F$, since $F$ is proper rational. The finite binomial identities

\[
\frac{(q_jz)^k}{(1-q_jz)^{k+1}}
=\sum_{r=0}^k(-1)^{k-r}\binom{k}{r}(1-q_jz)^{-r-1}
\]

and

\[
a_{j,k}=\sum_{r=k}^{N-1}\binom{r}{k}c_{j,r+1}
\tag{12}
\]

show that recovering the Newton coefficient costs at most $2^N$, because

\[
\sum_{r=k}^{N-1}\binom{r}{k}=\binom{N}{k+1}\le2^N.
\]

Since $d=JN\le(2J)^N$, a permissible explicit constant in (1) is

\[
K_{\rm obs}
=4J\max\left(1,\frac{\mathcal A Z^J}{D\rho}\right).
\tag{13}
\]

Distinctness of the $q_j$ is always achievable. For example, if $B=\max_j|\operatorname{Im}\lambda_j|$, then any $0<h<\pi/(1+B)$ avoids aliasing: exponents with different real parts cannot alias, and the imaginary difference of any pair has modulus less than $2\pi/h$.

## Positive discrete annihilator

For a representative $\lambda_r=a_r+ib_r$ define

\[
\nu_r=
\frac{\delta_0+e^{-a_r\ell_r}\delta_{\ell_r}}
{1+e^{-a_r\ell_r}},
\qquad
\ell_r=\frac{\pi}{b_r}.
\tag{14}
\]

Its exponential transform is

\[
\widehat\nu_r(z)
=\frac{1+e^{(z-a_r)\ell_r}}{1+e^{-a_r\ell_r}}.
\tag{15}
\]

This has a simple zero at both $\lambda_r$ and $\overline{\lambda_r}$, since $e^{\pm ib_r\ell_r}=-1$. Consequently

\[
\nu_N=\mathop{*}_{r=1}^s\nu_r^{*N}
\tag{16}
\]

has a transform vanishing to order at least $N$ at every exponent in the set. Let

\[
\sigma_N=\frac1d\sum_{n=0}^{d-1}\delta_{hn},
\qquad
\mu_N=\nu_N*\sigma_N.
\tag{17}
\]

Convolution preserves those zeros. Differentiating the transform at a zero gives

\[
\int x^k e^{\lambda_jx}\,d\mu_N(x)=0
\qquad(0\le k<N),
\tag{18}
\]

which proves $\int f\,d\mu_N=0$.

Put

\[
p=\prod_{r=1}^s\frac1{1+e^{-a_r\ell_r}}>0.
\tag{19}
\]

The all-zero atom of $\nu_N$ has mass $p^N$. Every sample point $hn$ therefore has mass

\[
w_n=\mu_N(\{hn\})\ge\frac{p^N}{d}.
\tag{20}
\]

Collisions among support points only increase this mass. If $f\ge-B$ throughout $S_N$ for some $B\ge0$, then positivity of the remaining mass and the zero integral imply

\[
0=\int f\,d\mu_N
\ge w_nf(hn)-(1-w_n)B,
\]

so

\[
-B\le f(hn)\le\frac{1-w_n}{w_n}B
\le d\,p^{-N}B.
\tag{21}
\]

Using (1),

\[
A\le K_{\rm obs}^N d\,p^{-N}B
\le\left(\frac{2J K_{\rm obs}}p\right)^N B.
\tag{22}
\]

Thus $K_{\rm sign}=2J K_{\rm obs}/p$ is valid. Taking $B=\max_{S_N}(-f)_+$ proves (3). The argument also proves that every nonzero real $f$ in this space assumes both signs on $S_N$.

## Controlled translation

For a real shift $t$, write

\[
f(t+x)=\sum_j e^{\lambda_jx}
\sum_{\ell=0}^{N-1}a_{j,\ell}(t)\binom{x/h}{\ell}.
\]

Vandermonde's polynomial identity gives the exact change of basis

\[
a_{j,\ell}(t)
=e^{\lambda_jt}
\sum_{k=\ell}^{N-1}a_{j,k}\binom{t/h}{k-\ell}.
\tag{23}
\]

For any fixed $c\ge0$, if $|t|\le cN$, then

\[
\sum_{r=0}^{N-1}\left|\binom{t/h}{r}\right|
\le\sum_{r=0}^{N-1}\frac{((c/h+1)N)^r}{r!}
\le e^{(c/h+1)N}.
\tag{24}
\]

Applying this estimate to both shifts $t$ and $-t$ shows

\[
e^{-C_cN}A\le\max_{j,k}|a_{j,k}(t)|\le e^{C_cN}A,
\qquad
C_c=c\max_j|\operatorname{Re}\lambda_j|+c/h+1.
\tag{25}
\]

Therefore translating the observation window by $O(N)$ preserves the $\exp(O(N))$ loss. Larger translations require their actual coefficient cost to be retained and are not covered by a uniform constant independent of $t/N$.

## Conditional asymptotic use

Suppose a real response on $S_N$ has an exact decomposition

\[
H_C(x)=f_C(x)+r_C(x),
\qquad
N\le\varepsilon C+1,
\tag{26}
\]

where $f_C$ lies in the fixed exponent space above. If

\[
\max_{j,k}|a_{j,k}(C)|\ge e^{\alpha C},
\qquad
\sup_{S_N}r_C\le e^{\beta C},
\qquad
\alpha>\beta,
\tag{27}
\]

then $H_C\ge0$ on $S_N$ would imply

\[
e^{\alpha C}
\le K_{\rm sign}^{\varepsilon C+1}e^{\beta C}.
\tag{28}
\]

This is impossible for all sufficiently large $C$ whenever

\[
\varepsilon\log K_{\rm sign}<\alpha-\beta.
\tag{29}
\]

Equivalently, (3) exhibits a support point at which the negative component has size at least $K_{\rm sign}^{-N}\max|a_{j,k}(C)|$, which overwhelms the stated upper bound on the remainder. Only an upper bound on $r_C$ is required for this conclusion. Establishing (26)–(27) for the intended modular response, uniformly over its legal correction parameters, is an additional problem; this lemma alone does not establish it.
