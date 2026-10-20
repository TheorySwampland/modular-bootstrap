# A positive moment reserve at linear degree

This note gives an explicit positive correction of all thermal moments of bidegree $N,N$ in $(E/a,J/a)$, with $N$ proportional to $a$. It supplies both a continuous correction and positive Gaussian-quadrature anchors. The reference is the positive integer-spin periodized S-vacuum measure used in [relative crossing](relative-crossing.md). The result is finite-moment feasibility, not exact modular invariance or a lower bound on $\gamma_{\mathbb Z}$.

## Reference and reserve

As in the linked note, $E=\Delta-a$ is shifted primary energy, and

$$
w_a(X)=\sqrt2X^{-1/2}\left[
\cosh(2\pi\sqrt{2aX})-\cosh(2\pi\sqrt{2(a-2)X})\right],
$$

$$
\rho_a(E,J)=\frac12w_a((E+J)/2)w_a((E-J)/2),\qquad E>|J|.
$$

Write $b_a(E,J)=e^{-2\pi E}\rho_a(E,J)$ for its thermal density. This density is not divided by $e^{2\pi a}$. Fix $0<\rho\le1/4$ and the core

$$
\mathcal C_{a,\rho}=\{(E,J):|E/a-1|\le\rho,\ |J|/a\le\rho,\ J\in\mathbb Z\}.
$$

**Lemma 1.** For $a\ge4$,

$$
b_a(E,J)\ge\frac1{40a}\exp\{(2\pi-4\pi\rho^2)a\},
\qquad (E,J)\in\mathcal C_{a,\rho}.
\tag{1}
$$

Thus after division by $e^{2\pi a}$ the lower density is $(40a)^{-1}e^{-4\pi\rho^2a}$.

**Proof.** Put $e=E/a$, $j=J/a$. For either sign, set $A=2\pi a\sqrt{e\pm j}$ and $B=A\sqrt{1-2/a}$. Since $e\pm j\ge1/2$,

$$
A-B=\frac{2A/a}{1+\sqrt{1-2/a}}\ge2\pi/\sqrt2.
$$

The identity

$$
\cosh A-\cosh B
=\tfrac12e^A(1-e^{-(A-B)})(1-e^{-(A+B)})
\ge\tfrac18e^A
$$

holds for these parameters. Consequently

$$
\rho_a(E,J)\ge\frac1{32\sqrt{E^2-J^2}}
\exp\{2\pi a(\sqrt{e+j}+\sqrt{e-j})\}
\ge\frac1{40a}\exp\{2\pi a(\sqrt{e+j}+\sqrt{e-j})\}.
$$

For $|z|\le1/2$, Taylor's theorem gives $\sqrt{1+z}\ge1+z/2-z^2/2$. Set $s=e-1$ and apply this to $s+j$ and $s-j$. It follows that

$$
\sqrt{e+j}+\sqrt{e-j}-e\ge1-s^2-j^2\ge1-2\rho^2.
$$

Multiplication by $e^{-2\pi E}$ proves (1). $\square$

## Integer spin frame

Let $1\le N\le\rho a/2$. Choose integers $J_k$ nearest to $\rho a(-1/2+k/N)$ for $0\le k\le N$, and put $t_k=J_k/(\rho a)$. Ties may be resolved arbitrarily. Then $|t_k|\le3/4$, and for $k\ne l$,

$$
|t_k-t_l|\ge\frac{|k-l|}{2N}.
$$

For the spin Lagrange polynomials

$$
L_k(t)=\prod_{l\ne k}\frac{t-t_l}{t_k-t_l},
$$

let $\|p\|_{\mathrm{coef}}$ denote the sum of absolute monomial coefficients. The spacing estimate gives

$$
\|L_k\|_{\mathrm{coef}}
\le\frac{(4N)^N}{k!(N-k)!}
\le(8\mathrm e)^N.
\tag{2}
$$

Here $\mathrm e$ is Euler's number, distinct from the scaled energy $e$. The last inequality uses $\binom Nk\le2^N$ and $N!\ge(N/\mathrm e)^N$. In particular, the cost is exponential in $N$, without an $N\log N$ term.

## Moment correction

Let $\mathfrak m$ be a real linear functional on polynomials of bidegree at most $N,N$ in $(e,j)$, representing the desired change of thermal moments. Suppose

$$
|\mathfrak m(e^p j^q)|\le e^{2\pi a}\varepsilon_a,
\qquad 0\le p,q\le N.
\tag{3}
$$

Use the centered core coordinates $s=(e-1)/\rho$ and $t=j/\rho$. The binomial theorem implies

$$
|\mathfrak m(s^p t^q)|
\le e^{2\pi a}\varepsilon_a(2/\rho^2)^N,
\qquad 0\le p,q\le N.
\tag{4}
$$

Let $P_l$ be the usual Legendre polynomial with $P_l(1)=1$. Its elementary recurrence gives $\|P_l\|_{\mathrm{coef}}\le3^l$, and $|P_l(s)|\le1$ on $[-1,1]$. Define on each selected spin row

$$
f_k(s)=\sum_{l=0}^N\frac{2l+1}{2}
\mathfrak m(P_l(s)L_k(t))P_l(s).
\tag{5}
$$

Legendre orthogonality and spin interpolation show that

$$
\sum_{k=0}^N t_k^q\int_{-1}^1s^p f_k(s)\,ds
=\mathfrak m(s^pt^q),\qquad0\le p,q\le N.
\tag{6}
$$

Equations (2), (4), and (5) yield the explicit bound

$$
\max_k\|f_k\|_\infty
\le\frac{(N+1)^2}{2}
\left(\frac{48\mathrm e}{\rho^2}\right)^N
e^{2\pi a}\varepsilon_a.
\tag{7}
$$

**Proposition 2: continuous correction.** Define a signed measure $\eta$ on the selected rows by

$$
e^{-2\pi E}\frac{d\eta_{J_k}}{dE}
=\frac1{a\rho}f_k\left(\frac{E/a-1}{\rho}\right)
\mathbf1_{\{|E/a-1|\le\rho\}},
$$

and zero elsewhere. Then $\eta$ realizes exactly the thermal moment change $\mathfrak m$. If

$$
\varepsilon_a\le
\frac{\rho}{40(N+1)^2}
\left(\frac{\rho^2}{48\mathrm e}\right)^N
e^{-4\pi\rho^2a},
\tag{8}
$$

adding $\eta$ to the reference preserves positivity and leaves at least half of the original density everywhere on the core.

The moment statement is (6) after the affine coordinate change. Condition (8), together with (1) and (7), gives $|d\eta_{J_k}/dE|\le\rho_a(E,J_k)/2$. Outside the selected rows and core the measure is unchanged. This also applies when the reference was truncated outside a region containing the entire core.

## Gaussian anchor

A discrete version of the same correction avoids having to preserve the continuous correction during a later integerization. Let $n=N+1$, and let $s_i\in(-1,1)$ and $w_i>0$, $1\le i\le n$, be the $n$-point Gauss–Legendre rule on $[-1,1]$. It is exact through degree $2N+1$ and $\sum_iw_i=2$.

For completeness, its weight and inverse bounds follow directly from the degree-$N$ reproducing kernel

$$
K_N(s,u)=\sum_{l=0}^N\frac{2l+1}{2}P_l(s)P_l(u).
$$

The energy Lagrange polynomial $\ell_i$ obeys $\ell_i(s)=w_iK_N(s,s_i)$: both sides represent the functional $p\mapsto w_i p(s_i)$ under the $L^2[-1,1]$ pairing on degree-$N$ polynomials, by quadrature exactness. Evaluation at $s_i$ gives

$$
w_i^{-1}=K_N(s_i,s_i)\le\frac{n^2}{2},
\qquad
w_i\ge\frac2{n^2}.
\tag{9}
$$

The same formula and the Legendre coefficient bound give

$$
\|\ell_i\|_{\mathrm{coef}}
\le\frac{w_i n^2}{2}3^N.
\tag{10}
$$

Thus the inverse monomial moment matrix has exponential, rather than factorial, growth. Combining (10) with the spin frame (2) and the coordinate change (4) bounds the corresponding row of the full inverse by

$$
\frac{w_i n^2}{2}\left(\frac{48\mathrm e}{\rho^2}\right)^N.
\tag{11}
$$

All energy nodes are polynomially separated from each other and from the endpoints. Indeed $|P_n'|\le n(n+1)/2$, from the telescoping Legendre derivative identity, gives distance at least $2/[n(n+1)]$ from either endpoint. Also

$$
\|\ell_i'\|_\infty
\le\frac{w_i}{4}\sum_{l=0}^N(2l+1)l(l+1)
\le\frac{n^4}{4}.
$$

Since $\ell_i(s_i)=1$ and $\ell_i(s_j)=0$ for $j\ne i$, the mean-value theorem gives $|s_i-s_j|\ge4/n^4$. These conservative bounds suffice for exponentially small later energy shifts.

**Proposition 3: positive anchor correction.** On each selected spin row carve out the constant thermal density

$$
r_a=\frac1{80a}\exp\{(2\pi-4\pi\rho^2)a\}
$$

throughout the core energy interval. Lemma 1 leaves a positive remainder at least half of the original reference. Replace the carved part by the thermal anchor weights

$$
E_i=a(1+\rho s_i),\qquad
q_{ki}=a\rho r_aw_i.
\tag{12}
$$

This replacement preserves all moments under consideration. Adjust those weights by

$$
\delta q_{ki}=w_i f_k(s_i).
\tag{13}
$$

The adjusted measure realizes exactly the moment change $\mathfrak m$. If

$$
\varepsilon_a\le
\frac{\rho}{80(N+1)^2}
\left(\frac{\rho^2}{48\mathrm e}\right)^N
e^{-4\pi\rho^2a},
\tag{14}
$$

every adjusted anchor has at least half its original positive weight, with the explicit lower bound

$$
q_{ki}+\delta q_{ki}
\ge\frac{\rho}{80(N+1)^2}
\exp\{(2\pi-4\pi\rho^2)a\}.
\tag{15}
$$

**Proof.** Gaussian quadrature is exact on $s^pf_k(s)$, whose degree is at most $2N$. Hence (13) has the same moments as the continuous correction (5)–(6). Equations (7) and (14) give $|f_k|\le a\rho r_a/2$, so $|\delta q_{ki}|\le q_{ki}/2$. The bound (15) follows from (9) and (12). $\square$

The quantities $q_{ki}$ are thermal weights $e^{-2\pi E_i}$ times the physical real multiplicities. After division by $e^{2\pi a}$, (15) is $\rho[80(N+1)^2]^{-1}e^{-4\pi\rho^2a}$. Their physical multiplicities are much larger. The inverse estimate (11) applies before rounding; control of the energy-shift Jacobian after integer rounding is a further step.

## Linear degree

Suppose the normalized raw moment error satisfies

$$
\varepsilon_a\le C a^d e^{-\delta a}
$$

for fixed $C,d,\delta>0$. Either correction succeeds for every sufficiently large $a$ and $N\le\epsilon a$, provided

$$
\epsilon\le\rho/2,
\qquad
4\pi\rho^2+\epsilon\log\left(\frac{48\mathrm e}{\rho^2}\right)<\delta.
\tag{16}
$$

All polynomial factors are absorbed by the strict exponential margin. In the concrete $\kappa=1/2$ construction, take

$$
\rho=\frac1{20},\qquad
\epsilon=\frac1{50},\qquad
\delta=\frac{11}{25}=0.44.
$$

Then the core is wholly inside $a/2<E<4a$, the integer spin row condition holds, and

$$
4\pi\rho^2+\frac1{50}\log(48\mathrm e/\rho^2)<0.249<0.44.
$$

Therefore a bound of the displayed form through bidegree $N,N$, $N=\lfloor a/50\rfloor$, is sufficient for positive exact moment matching at that linear degree. The source of that bound is the complex-neighborhood periodization and cutoff estimate, not the real-patch relative estimate alone. A pinned scalar unit atom at $E=a/2$ can be subtracted from the target before the correction: its normalized moments are at most $e^{-3\pi a}$ for $0\le p,q\le N$ because $j=0$ and $e=1/2$, so it does not affect the exponent $0.44$.

The theorem does not assert exact crossing at a fixed charge as the degree tends to infinity. Its available degree grows with charge, which is consistent with a gap slope already excluded for exact modular spectra.
