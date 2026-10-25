# A linear-order obstruction to raising a compact reference head

A protected unit primary in an actual modular reference gives a source-aligned obstruction to replacing its compact head by a head with a fixed proportionally larger gap. A genuine thermal jet functional of order $O(a)$ is nonnegative on every permitted replacement energy and strictly negative on the complete old head. Its physical trace norm is at most $e^{Ca}$. Consequently every such replacement has a source norm at least $ce^{-Ca}$, independently of its total variation or number of atoms.

This obstructs exact compact-head jet matching beyond a linear order. It does not exclude a higher-gap modular spectrum whose tail also changes, and it does not compare the lower source bound with the supplied canonical correction radius. The asymptotic gap bracket is unchanged.

The [entry](../ENTRY.md) was read in full. The physical radial modes and complete-vacuum first-jet identity are those of [integer jet compactness](integer-jet-compactness.md). The trace space is the one in [compact jet source](compact-jet-source.md). The proof below constructs the separating function and its normalized source bound directly; it does not apply the cardinality-dependent interpolation theorem for a general compact physical face. No numerical certificate or independent audit was commissioned.

## Statement

Fix constants

$$
0<\kappa_0<\kappa_1<\beta,\qquad \theta>0,\qquad s>6.
\tag{CHG-1}
$$

Let $\mu_a$ be any actual positive integral modular primary spectrum at charge parameter $a$, with complete unit vacuum, shifted gap at least $\kappa_0a$, and at least one unit copy at energy $E_0=\kappa_0a$. The canonical reference with its protected first scalar primary is an example in its established existence range. The proof does not require the protected copy to be scalar. Put

$$
R=\beta a,\qquad \nu_a=\boldsymbol1_{E\le R}\mu_a,
\qquad
\varphi_n(E)=e^{-2\pi E}L_n(4\pi E).
\tag{CHG-2}
$$

For radial physical functions, retain the complete integer-spin trace norm

$$
\|f\|_{\mathcal H_a}^2
=\sum_{J\in\mathbb Z}\int_{|J|}^{\infty}
(1+E)^s
e^{2\pi\theta\sqrt a(\sqrt{E+J}+\sqrt{E-J})}
|f'(E)|^2\,dE.
\tag{CHG-3}
$$

**Theorem.** There are constants $a_0,K,C,c>0$, depending only on (CHG-1), such that for every $a\ge a_0$ there is an odd integer $N\le Ka$ and a real function

$$
f_a\in\operatorname{span}\{\varphi_n:1\le n\le N,\ n\text{ odd}\}
\tag{CHG-4}
$$

with

$$
\begin{aligned}
f_a(E)&\ge0 &&(\kappa_1a\le E\le\beta a),\\
\nu_a(f_a)&\le-ce^{-Ca},
&\qquad \|f_a\|_{\mathcal H_a}&\le Ce^{Ca}.
\end{aligned}
\tag{CHG-5}
$$

In particular, for every finite positive replacement measure $Q_a$ supported on the physical integer-spin cone with $\kappa_1a\le E\le\beta a$, its compact signed source satisfies

$$
\boxed{
\|Q_a-\nu_a\|_{\mathcal H_a^*}\ge ce^{-Ca}.}
\tag{CHG-6}
$$

The constants have been enlarged between displays. The bound concerns the dual of the complete physical trace space: the single radial test in (CHG-4) is an admissible member of that space. Integrality of $Q_a$ is permitted but unnecessary for the exclusion.

It is impossible that $Q_a-\nu_a$ annihilate every genuine thermal crossing jet through $N$. More quantitatively, in the displayed Laguerre normalization,

$$
\boxed{
\max_{\substack{1\le n\le N\\n\text{ odd}}}
|(Q_a-\nu_a)(\varphi_n)|\ge ce^{-Ca}.}
\tag{CHG-7}
$$

Thus exact matching of the full mixed jet through this order is impossible as well. No conversion of (CHG-7) into an unnormalized derivative error is asserted.

## Complete vacuum budget

Write

$$
r_0=\frac1{4\pi},\qquad
r_v=r_0+\frac2{e^{2\pi}-1},\qquad
V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2.
\tag{CHG-8}
$$

The first thermal crossing jet, retaining both vacuum null terms, gives

$$
\int(E-r_0)e^{-2\pi E}\,d\mu_a
=(a+r_v)V_a(1).
\tag{CHG-9}
$$

For sufficiently large $a$, the lower gap therefore implies

$$
P_a(1):=\int e^{-2\pi E}\,d\mu_a
\le M_0e^{2\pi a},\qquad
M_0=\frac{2(1+r_v)}{\kappa_0}.
\tag{CHG-10}
$$

Consequently the entire old head, with multiplicity, has the uniform bound

$$
\nu_a(1)\le M_0e^{ma},\qquad m=2\pi(1+\beta).
\tag{CHG-11}
$$

Define the positive first-jet response

$$
H(E)=-\varphi_1(E)=(4\pi E-1)e^{-2\pi E}.
\tag{CHG-12}
$$

It is decreasing on $E\ge3r_0$. Positivity and (CHG-9) also give, for sufficiently large $a$,

$$
\frac{\nu_a(H)}{H(\beta a)}
\le M_1e^{ma},\qquad M_1=\frac{2(1+r_v)}\beta.
\tag{CHG-13}
$$

This estimate controls the later sign adjustment against the complete old head. A protected atom alone would not suffice to control that adjustment.

## A polynomial aligned with the removed gap

Put $\Delta=\kappa_1-\kappa_0>0$ and

$$
z(e)=\frac{2e-(\beta+\kappa_1)}{\beta-\kappa_1},\qquad
\eta=\operatorname{arcosh}\!\left(
\frac{\beta+\kappa_1-2\kappa_0}{\beta-\kappa_1}\right)>0.
\tag{CHG-14}
$$

For an integer $d\ge1$, use the Chebyshev polynomial $T_d$ to set

$$
q_d(e)=\frac{T_d(z(e))}{T_d(z(\kappa_0))},\qquad
p_d(e)=(e-\kappa_1)q_d(e)^2.
\tag{CHG-15}
$$

Then $p_d(\kappa_0)=-\Delta$, $p_d\le0$ on $[\kappa_0,\kappa_1]$, and

$$
0\le p_d(e)\le4(\beta-\kappa_1)e^{-2\eta d}
\quad(\kappa_1\le e\le\beta).
\tag{CHG-16}
$$

Indeed $|T_d|\le1$ on $[-1,1]$ and $|T_d(z(\kappa_0))|=\cosh(d\eta)$. On the lower interval, $|q_d|\le1$ as well.

Choose

$$
d=\lceil d_*a\rceil,\qquad
d_* =\frac{m+2\pi\kappa_0+2}{2\eta},\qquad
D=2d+1\le D_*a,
\tag{CHG-17}
$$

where $D_*=2d_*+3$ works for $a\ge1$. If $\|p_d\|_{\rm coef}$ denotes the sum of absolute monomial coefficients in the variable $e$, then

$$
\|p_d\|_{\rm coef}\le C_p^D
\tag{CHG-18}
$$

for a fixed $C_p>1$. For example, write $z(e)=Ae+B$. The recurrence for $T_d$ bounds the coefficient sum of $T_d(Ae+B)$ by $[2(|A|+|B|)+1]^d$; the denominator in (CHG-15) has modulus at least one. Increasing $C_p$ also pays for $e-\kappa_1$.

For a width $T\ge1$ to be fixed below, define

$$
G_a(E)=p_d(E/a)e^{-2\pi E/T},\qquad
\alpha=\frac{2\pi\kappa_0}{T}.
\tag{CHG-19}
$$

The protected unit atom contributes exactly $-\Delta e^{-\alpha a}$. Every old atom below the new gap contributes nonpositively. Equations (CHG-11), (CHG-16), and (CHG-17) bound the complete positive contribution above the new gap by

$$
4(\beta-\kappa_1)M_0e^{-(2\pi\kappa_0+2)a}.
$$

Hence, after increasing $a_0$, uniformly for every fixed $T\ge1$,

$$
\nu_a(G_a)\le-\frac{3\Delta}{4}e^{-\alpha a}.
\tag{CHG-20}
$$

This is the actual source alignment. It keeps the whole old head, rather than estimating a signed replacement only by its variation.

## Scaled Fourier projection

Use oscillator coordinates $X\in\mathbb R^2$ with $E=|X|^2/(4\pi)$ and the unitary Fourier kernel $(2\pi)^{-1}e^{-iX\cdot\Xi}$. The mode $\varphi_n$ has Fourier eigenvalue $(-1)^n$.

The exact transform of a scaled monomial Gaussian is

$$
\mathcal F\!\left[(E/a)^k e^{-2\pi E/T}\right]
=T e^{-2\pi TE}\,
k!\left(\frac{T}{2\pi a}\right)^k L_k(2\pi TE).
\tag{CHG-21}
$$

It follows by differentiating the Gaussian width $k$ times. The coefficient formula for $L_k$ gives the elementary bound

$$
k!|L_k(x)|
\le\sum_{j=0}^k\binom kj k^{k-j}x^j
=(k+x)^k\qquad(x\ge0).
\tag{CHG-22}
$$

The case $k=0$ is interpreted directly. Therefore, on $\kappa_0a\le E\le\beta a$,

$$
|\mathcal FG_a(E)|
\le T\exp\!\left[
D_*a\log B(T)-2\pi\kappa_0Ta\right],
\quad
B(T)=C_p\max\!\left(1,\frac{TD_*}{2\pi}+\beta T^2\right).
\tag{CHG-23}
$$

The scaling $E/a$ is essential: the bound has no $a\log a$ term. Fix

$$
L=m+2\pi\kappa_0+4
\tag{CHG-24}
$$

and choose a sufficiently large constant $T>1$ such that

$$
2\pi\kappa_0T-D_*\log B(T)\ge L+2.
\tag{CHG-25}
$$

Such a choice exists because the first term is linear in $T$ and $\log B(T)=O(\log T)$. After increasing $a_0$, (CHG-23) is at most $\tfrac12e^{-La}$. The exact Fourier-odd projection $G_a-\mathcal FG_a$ is thus already close to $G_a$ throughout the complete head band.

## A linear finite jet

Put $t=1/T$. The Laguerre generating function gives

$$
e^{-2\pi tE}
=\frac2{1+t}\sum_{n\ge0}
\left(\frac{t-1}{t+1}\right)^n\varphi_n(E).
\tag{CHG-26}
$$

For complex $w$ with $|w-t|\le t/2$, the coefficient at $n$ has modulus at most $2q^n$, where one may use the fixed number

$$
q=\left[1-\frac{2t}{(1+3t/2)^2}\right]^{1/2}<1.
\tag{CHG-27}
$$

Differentiating the width produces $(E/a)^k$. Cauchy's estimate and $k!\le D^k$ show that the Laguerre coefficients $c_n$ of $G_a$ obey

$$
|c_n|\le2e^{C_*a}q^n,
\qquad
C_*=D_*\log\!\left[C_p\max\!\left(1,\frac{D_*T}{\pi}\right)\right].
\tag{CHG-28}
$$

In particular the expansions and width differentiations converge uniformly on nonnegative energies. Fourier oddness retains exactly the odd coefficients. Let $N$ be the smallest odd integer above

$$
\frac{C_*+L+2}{-\log q}\,a,
\qquad
f^{\rm raw}_{a,N}=2\sum_{\substack{n\le N\\n\text{ odd}}}c_n\varphi_n.
\tag{CHG-29}
$$

The bound $|\varphi_n(E)|\le1$ on $E\ge0$, proved in [positive Laguerre truncation](positive-laguerre-truncation.md), gives

$$
\sup_{E\ge0}|f^{\rm raw}_{a,N}-(G_a-\mathcal FG_a)|
\le\frac{4e^{C_*a}q^{N+1}}{1-q}
\le\frac12e^{-La}
\tag{CHG-30}
$$

for sufficiently large $a$. Combining (CHG-23) and (CHG-30),

$$
\sup_{\kappa_0a\le E\le\beta a}
|f^{\rm raw}_{a,N}(E)-G_a(E)|\le e^{-La}.
\tag{CHG-31}
$$

All constants in (CHG-29) are fixed once (CHG-1) is fixed, so $N\le Ka$.

## First-jet sign adjustment

Set

$$
\lambda_a=\frac{e^{-La}}{H(\beta a)},\qquad
f_a=f^{\rm raw}_{a,N}+\lambda_aH.
\tag{CHG-32}
$$

For sufficiently large $a$, $H$ is positive and decreasing on $[\kappa_1a,\beta a]$. Since $G_a\ge0$ there, (CHG-31) proves $f_a\ge0$ on that entire interval. No sign is claimed outside it.

For the complete old head, (CHG-11), (CHG-13), (CHG-20), and (CHG-31) give

$$
\begin{aligned}
\nu_a(f_a)
&\le-\frac{3\Delta}{4}e^{-\alpha a}
+e^{-La}\nu_a(1)
+e^{-La}\frac{\nu_a(H)}{H(\beta a)}\\
&\le-\frac{3\Delta}{4}e^{-\alpha a}
+(M_0+M_1)e^{-(L-m)a}
\le-\frac\Delta2e^{-\alpha a}.
\end{aligned}
\tag{CHG-33}
$$

The last inequality follows from $L-m=2\pi\kappa_0+4\ge\alpha+4$ after increasing $a_0$. Thus the sign adjustment cannot reverse the source sign by accumulating over the exponentially many old atoms.

Every positive new head satisfies $Q_a(f_a)\ge0$. Therefore

$$
(Q_a-\nu_a)(f_a)\ge\frac\Delta2e^{-\alpha a}>0.
\tag{CHG-34}
$$

This proves the finite exact jet obstruction. Also (CHG-28) and (CHG-32) bound the sum of absolute Laguerre coefficients of $f_a$ by $Ce^{C_*a}$, after enlarging the constants. Applying that bound to (CHG-34) proves (CHG-7).

## Physical norm cost

For $u\ge0$, the Laguerre coefficient bound and $L_n'=-\sum_{j<n}L_j$ imply

$$
\begin{aligned}
|\varphi_n'(E)|
&\le4\pi(n+1)e^{-u/2+2\sqrt{nu}}\\
&\le4\pi(n+1)e^{4n}e^{-\pi E},
\qquad u=4\pi E.
\end{aligned}
\tag{CHG-35}
$$

The second line uses $2\sqrt{nu}\le u/4+4n$. Equations (CHG-28)--(CHG-32), with $N\le Ka$, consequently give

$$
|f_a'(E)|\le\operatorname{poly}(a)e^{C_Da}e^{-\pi E}
\tag{CHG-36}
$$

for a fixed $C_D$. The first-jet adjustment satisfies the same bound; its coefficient is exponentially small by (CHG-24) and (CHG-32).

At energy $E$, at most $2E+1$ integer-spin rows occur, and $\sqrt{E+J}+\sqrt{E-J}\le2\sqrt E$. Hence

$$
\begin{aligned}
\|f_a\|_{\mathcal H_a}^2
&\le\int_0^\infty(2E+1)(1+E)^s
e^{4\pi\theta\sqrt{aE}}|f_a'(E)|^2\,dE\\
&\le\operatorname{poly}(a)e^{(2C_D+4\pi\theta^2)a}
\int_0^\infty(2E+1)(1+E)^s e^{-\pi E}\,dE.
\end{aligned}
\tag{CHG-37}
$$

Here $4\pi\theta\sqrt{aE}\le\pi E+4\pi\theta^2a$. This proves the norm bound in (CHG-5), and normalization of the actual source action (CHG-34) proves (CHG-6).

## Consequence for a reference-tail repair

Keeping the vacuum and old tail initially unchanged makes $Q_a-\nu_a$ the complete replacement source. Equations (CHG-6) and (CHG-7) therefore apply directly to the proposed higher-gap initialization in [compact jet source](compact-jet-source.md). Its low-mode residual cannot be set to zero through arbitrarily large order: a separating order is already bounded by a constant times $a$.

The lower source bound is exponential, with constants depending on the gap increase and head cutoff. It need not exceed the available canonical tail correction radius. The theorem consequently neither rules out a successful tail correction nor supplies one. Its new content is the explicit source sign, the uniform linear jet order, and the physical norm bound without the candidate head's variation in the lower estimate.
