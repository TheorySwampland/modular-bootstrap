# Complete even kernel from Niebur coefficients

The Niebur reconstruction in [arithmetic recovery](niebur-arithmetic-recovery.md) also gives a factorially convergent, separable expansion of the complete nonzero-spin even kernel. The expansion includes the continued arithmetic constant and every cosine denominator. It therefore avoids a second slow modulus truncation when the recovered arithmetic data are used in a compact inverse. This note gives the exact representation and its tail bound; no physical inverse or boundary sign is computed here.

The canonical kernel and signed Selberg identity are fixed by [Appendix A](../input/paper/appendices/A-canonical-completion.tex). The Niebur Fourier normalization is the one used in the recovery note, based on [Cogdell–Jorgenson–Smajlović, Section 3.1.1](https://people.math.osu.edu/cogdell.1/CJS3-www.pdf). The required Bessel identities follow directly from their generating functions.

## Coefficient

For $n\ge1$ and $k\ge0$, write

$$
a_k^+(n)=\sum_{c\ge1}\frac1c\left[
S(n,1;c)J_{2k}\!\left(\frac{4\pi\sqrt n}{c}\right)
+S(n,-1;c)I_{2k}\!\left(\frac{4\pi\sqrt n}{c}\right)
\right].
\tag{KN-1}
$$

At $k=0$, the two leading constants use the canonical continuation. The remainders $J_0-1$ and $I_0-1$ are absolutely summable, so this prescription is unambiguous. At $k\ge1$, the sum is absolutely convergent. The even Niebur completion with seed $\sqrt y I_k(2\pi ny)\cos(2\pi nx)$ has first nonzero cosine term $2a_k^+(n)\sqrt yK_k(2\pi y)\cos(2\pi x)$. Thus every coefficient in (KN-1) is obtained from the even Neumann reconstruction, including odd values of $k$.

This last point differs from recovery of the bare continued constant $b_n$: the Bessel-order identity for $b_n$ uses an odd Dirichlet coefficient when $k$ is odd. Those odd coefficients cannot replace $a_k^+$ in the physical-kernel formula below.

For positive input and output spins $j,J$, define

$$
A_k(j,J)=\sum_{d\mid\gcd(j,J)}a_k^+\!\left(\frac{jJ}{d^2}\right).
\tag{KN-2}
$$

There is no divisor weight in this formula. Indeed, in the finite Selberg identity set $c=d\ell$. Its prefactor $d/c$ becomes $1/\ell$, and its Bessel argument becomes $4\pi\sqrt{jJ/d^2}/\ell$.

## Exact kernel

Use one common density on the input rows $+J$ and $-J$. For physical energies $E\ge j>0$ and $E'\ge J>0$, the combined kernel is

$$
\boxed{
Q_{j,J}(E,E')+Q_{j,-J}(E,E')
=2A_0(j,J)
+4\sum_{k\ge1}(-1)^k A_k(j,J)
T_k(E/j)T_k(E'/J).}
\tag{KN-3}
$$

Here $T_k$ is the ordinary Chebyshev polynomial, so $T_k(\cosh u)=\cosh(ku)$. The same formula holds for $R$ on these nonzero-spin rows. Its separate scalar rank term is still $12g\otimes g$.

To prove (KN-3), write $E=j\cosh u$, $E'=J\cosh v$ with $u,v\ge0$, and put $z=4\pi\sqrt{jJ}/c$. For the same-sign input, the two cosine arguments in the canonical kernel have sum and difference

$$
z\cosh\frac{u+v}{2},\qquad
z\cosh\frac{u-v}{2}.
$$

The product-to-sum formula and the entire identity

$$
\cos(tz)=J_0(z)+2\sum_{k\ge1}(-1)^kJ_{2k}(z)T_{2k}(t)
\tag{KN-4}
$$

therefore expand the same-sign cosine product as

$$
J_0(z)+2\sum_{k\ge1}(-1)^kJ_{2k}(z)\cosh(ku)\cosh(kv).
$$

For the opposite-sign input, the corresponding sum and difference are $z\sinh((u+v)/2)$ and $z\sinh((v-u)/2)$. Use

$$
\cos(tz)=I_0(z)+2\sum_{k\ge1}I_{2k}(z)T_{2k}(it),
\qquad
T_{2k}(i\sinh w)=(-1)^k\cosh(2kw).
\tag{KN-5}
$$

The resulting expression has the same separated factors, with $J_{2k}$ replaced by $I_{2k}$. Multiplication by the canonical factor $2S/c$, addition of the two input signs, and (KN-2) prove (KN-3). At $k=0$, first separate the constant $1$ from $J_0$ and $I_0$: the canonical continued term is retained exactly, and all remaining rearrangements are absolutely convergent by the bound below.

## Compact tail

The elementary bound $|S(n,\pm1;c)|\le c$ and the positive series of $I_{2k}$ give, for $k\ge1$,

$$
|a_k^+(n)|\le2\zeta(2k)I_{2k}(4\pi\sqrt n).
\tag{KN-6}
$$

Suppose the output lies in the shaped band $\Omega_C$ and the input in $\Omega_B$. On their positive-spin rows,

$$
0\le u\le\log\frac{2C}{j},\qquad
0\le v\le\log\frac{2B}{J}.
$$

Since $T_k(E/j)T_k(E'/J)\le e^{k(u+v)}$ and $L^k I_{2k}(z)\le I_{2k}(z\sqrt L)$ for $L\ge1$, the uniform remainder after order $K$ in (KN-3) is at most

$$
8\sum_{d\mid\gcd(j,J)}\sum_{k>K}
\zeta(2k)I_{2k}\!\left(\frac{8\pi\sqrt{BC}}d\right).
\tag{KN-7}
$$

This is factorially decreasing with $K$ at fixed $B,C$. A finite bound follows by setting $r=2K+2$, $z_d=8\pi\sqrt{BC}/d$, and

$$
q_d=\frac{z_d^2}{4(r+1)(r+2)}<1:
\qquad
\text{remainder}\le
8\sum_{d\mid\gcd(j,J)}
\frac{\zeta(r)I_r(z_d)}{1-q_d}.
\tag{KN-8}
$$

The ratio bound follows term by term from the positive series for $I_r$: $I_{r+2}(z)/I_r(z)\le z^2/[4(r+1)(r+2)]$. Thus (KN-8) is an explicit omitted-tail bound, with no unspecified arithmetic constant.

If finite coefficient enclosures satisfy $|a_k^+(n)-\widehat a_k^+(n)|\le\epsilon_k(n)$, the error in (KN-3) is bounded by (KN-8), plus

$$
2\sum_{d\mid\gcd(j,J)}\epsilon_0(jJ/d^2)
+4\sum_{k=1}^{K}T_k(E/j)T_k(E'/J)
\sum_{d\mid\gcd(j,J)}\epsilon_k(jJ/d^2).
\tag{KN-9}
$$

This error can be integrated against the finite nonzero-spin row measures to bound a compressed operator. The polynomial factors make each retained term finite rank in the energy variables. Scalar input or output still uses the separate Ramanujan formulas, and the scalar rank correction must be retained. The resulting full inverse requires its own coercivity and source certificate. The successful arithmetic recovery run that motivated this note certifies $b_1$; the attempted four-value block was not completed. It does not yet provide every even coefficient needed by (KN-3), a full physical inverse, or a boundary-sign conclusion.

## Polar source

The locally uniform factorial convergence makes the right side of (KN-3) entire in both energy variables. The canonical kernel has the same holomorphy, so (KN-3) continues to polar input energies as well. In particular, it also evaluates the paired spin $\pm1$ vacuum columns at $E'=1-a$ when $a>2$. No additional continued arithmetic constants are required for those columns.

For a real input $E'\le-J$, replace $B$ in (KN-7)–(KN-8) by

$$
B_{\rm polar}=\frac{|E'|+\sqrt{E'^2-J^2}}2.
\tag{KN-10}
$$

Indeed, $|T_k(E'/J)|=\cosh(kv)$ with $e^v=2B_{\rm polar}/J$, so the same proof gives the bound. This continuation is relevant to the full MWK source; it does not assert that its required Bessel-order cutoff is the same as the cutoff needed for the compact physical kernel or for the bare constant $b_n$.
