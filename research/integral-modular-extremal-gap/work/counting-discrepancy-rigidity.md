# A quarter-power counting discrepancy is necessary

Infinite radial transport is necessary for changing a discrete modular spectrum, but it is not sufficient. The aggregate counting discrepancy must also reach a quarter-power scale in energy. In particular, a bounded cumulative phase carry on finitely many spin rows cannot complete a changed thermal head, even if its total radial displacement diverges.

The statement concerns two actual spectra with the same complete vacuum. It gives a compatibility condition for a tail graft, not a new bound on the asymptotic gap. The full-spin case remains open: bounded discrepancy on each of a growing number of rows can exceed the necessary aggregate scale.

The [entry](../ENTRY.md) was reread in full. The radial distribution formulation follows the accepted [finite transport rigidity](finite-transport-rigidity.md). The new input is a shrinking-annulus test and its uniform Bessel estimate. The Bessel expansion used below is [DLMF 10.17.3](https://dlmf.nist.gov/10.17.E3), with the real-argument remainder described in [DLMF 10.17(iii)](https://dlmf.nist.gov/10.17.iii). No established producer was rerun or independently audited.

## Actual counting difference

Let $\mu_0,\mu_1$ be locally finite discrete positive spectra with the same vacuum, positive shifted gaps, and finite primary transforms at every positive temperature. Both obey the exact modular equation. Push their primary measures forward to energy and put

$$
\sigma=\pi_E\mu_1-\pi_E\mu_0,\qquad
H(X)=\sigma([0,X]).
\tag{CDR-1}
$$

The sum over every spin is included in $H$. The common complete vacuum cancels before this difference is formed. Its thermal transform obeys

$$
P_\sigma(y)=\int e^{-2\pi yE}\,d\sigma(E),\qquad
P_\sigma(y)=y^{-1}P_\sigma(1/y),\quad y>0.
\tag{CDR-2}
$$

Suppose $E_*>0$ is an atom of $\sigma$ with nonzero coefficient $m_*$. Local finiteness isolates this energy from every other energy of $\sigma$ in a sufficiently small neighborhood.

**Counting discrepancy theorem.** There is a universal constant $c>0$ such that

$$
\boxed{
\limsup_{X\to\infty}\frac{|H(X)|}{X^{1/4}}
\ge c\,|m_*|\,E_*^{-3/4}.
}
\tag{CDR-3}
$$

The left side is allowed to be infinite. In particular,

$$
H(X)=o(X^{1/4})
\quad\Longrightarrow\quad \sigma=0.
\tag{CDR-4}
$$

For integer spectra every nonzero $m_*$ has absolute value at least one. The theorem also holds for discrete real multiplicities. It distinguishes total energy measures; redistribution between spins at unchanged energies is not excluded.

## Radial Fourier representation

Use the unitary Fourier transform on $\mathbb R^2$ with kernel $(2\pi)^{-1}e^{-ix\cdot\xi}$. Put

$$
r(E)=\sqrt{4\pi E},\qquad
\widetilde H(r)=H(r^2/(4\pi)).
\tag{CDR-5}
$$

Lift each energy atom to probability measure on its radius-$r(E)$ circle. If $H$ grows polynomially, the resulting radial tempered distribution $T$ is well defined by

$$
\langle T,\varphi\rangle
=-\int_0^\infty\widetilde H(r)
\frac{d}{dr}\overline\varphi(r)\,dr,
\qquad
\overline\varphi(r)=\frac1{2\pi}\int_0^{2\pi}
\varphi(r\cos\theta,r\sin\theta)\,d\theta.
\tag{CDR-6}
$$

On compactly supported tests this is the ordinary circle measure associated with $\sigma$. Equation (CDR-2) says that $T-\mathcal FT$ annihilates every positive-width radial Gaussian, because

$$
\mathcal F(e^{-y|x|^2/2})
=y^{-1}e^{-|x|^2/(2y)}.
\tag{CDR-7}
$$

Consequently $T=\mathcal FT$. One way to verify the uniqueness step is to push a radial tempered distribution to $u=|x|^2/2\ge0$. Its Laplace transform is holomorphic for $\Re y>0$. Vanishing on positive real $y$ gives vanishing throughout that half-plane. At any fixed positive real part, Fourier uniqueness applied to its exponentially damped distribution then gives zero. This is the same Gaussian uniqueness argument as in finite transport rigidity.

To prove (CDR-3), it is enough to treat the case in which its left side is finite. In that case $H=O((1+X)^{1/4})$, so the preceding tempered representation applies. No polynomial-growth hypothesis is imposed separately on arbitrary pairs of spectra.

## A uniform annulus estimate

Fix a real smooth function $\chi$ supported in $(-1/2,1/2)$ with $\chi(0)=1$. For $0<\delta<1/2$, let $\Phi_\delta$ be the radial function

$$
\Phi_\delta(x)=\chi\left(\frac{|x|-1}{\delta}\right),
\qquad
G_\delta(r)=(\mathcal F\Phi_\delta)(r).
\tag{CDR-8}
$$

The two-dimensional radial Fourier formula gives

$$
G_\delta(r)=\int_0^\infty
\chi\left(\frac{s-1}{\delta}\right)J_0(rs)s\,ds,
\qquad
G_\delta'(r)=-\int_0^\infty
\chi\left(\frac{s-1}{\delta}\right)J_1(rs)s^2\,ds.
\tag{CDR-9}
$$

There is a constant $C_\chi$, independent of $\delta$, such that

$$
\boxed{
\int_0^\infty r^{1/2}|G_\delta'(r)|\,dr\le C_\chi,
\qquad
\sup_{0\le r\le A}|G_\delta'(r)|\le C_{\chi,A}\delta
\quad(A<\infty).
}
\tag{CDR-10}
$$

Here is a direct proof with only a finite Bessel expansion. For $0\le r\le1$, the power series for $J_1$ gives $|G_\delta'(r)|\le C\delta r$. On $r\ge1$, with the bounded initial range absorbed into the constant, use

$$
J_1(z)=\sqrt{\frac2{\pi z}}
\left[\cos(z-3\pi/4)-\frac3{8z}\sin(z-3\pi/4)
+O(z^{-2})\right].
\tag{CDR-11}
$$

The remainder is uniform on the positive real ray. In (CDR-9), substitute $s=1+\delta t$. The first two oscillatory integrals have amplitudes $\chi(t)(1+\delta t)^{3/2}$ and $\chi(t)(1+\delta t)^{1/2}$. Their first two $t$ derivatives are uniformly bounded and vanish at the integration endpoints. Two integrations by parts therefore give

$$
|G_\delta'(r)|
\le C\delta\left[
r^{-1/2}(1+\delta r)^{-2}+r^{-5/2}\right],
\qquad r\ge1.
\tag{CDR-12}
$$

The $r^{-3/2}$ oscillatory term has been absorbed into the first term. Multiplying by $r^{1/2}$ and integrating gives a bounded contribution from $\delta\int_1^\infty(1+\delta r)^{-2}dr$, and an $O(\delta)$ contribution from $\delta\int_1^\infty r^{-2}dr$. This proves (CDR-10). The compact-interval estimate follows directly from (CDR-9).

## Isolating an actual atom

Set $r_* =\sqrt{4\pi E_*}$ and use the scaled annulus

$$
\varphi_\delta(x)=\Phi_\delta(x/r_*).
\tag{CDR-13}
$$

For every sufficiently small $\delta$, its support meets only the circle corresponding to $E_*$, so $T(\varphi_\delta)=m_*$. More generally, if the signed difference is a locally finite measure with a nonzero atom there and an additional nonatomic part, the same action tends to $m_*$: the remaining variation in the shrinking annulus tends to zero. Fourier scaling gives, in the stated discrete case,

$$
(\mathcal F\varphi_\delta)(r)
=r_*^2G_\delta(r_*r),
\qquad
m_*=-r_*^2\int_0^\infty
H\left(\frac{t^2}{4\pi r_*^2}\right)G_\delta'(t)\,dt.
\tag{CDR-14}
$$

Let $M=\limsup_{X\to\infty}|H(X)|X^{-1/4}<\infty$. For every $\epsilon>0$, beyond a fixed threshold,

$$
\left|H\left(\frac{t^2}{4\pi r_*^2}\right)\right|
\le(M+\epsilon)(4\pi)^{-1/4}r_*^{-1/2}t^{1/2}.
\tag{CDR-15}
$$

The contribution below that threshold tends to zero by the compact part of (CDR-10). Its remaining part is bounded by the first part of (CDR-10). Therefore

$$
|m_*|\le C_\chi(M+\epsilon)(4\pi)^{-1/4}r_*^{3/2}
=C_\chi\sqrt{4\pi}\,(M+\epsilon)E_*^{3/4}.
\tag{CDR-16}
$$

Letting $\epsilon\downarrow0$ proves (CDR-3) with $c=(C_\chi\sqrt{4\pi})^{-1}$.

The quarter power comes from the $r^{-1/2}$ oscillatory Bessel amplitude and the two-dimensional radial Fourier normalization. For example, if $H(X)=O((1+X)^\alpha)$ with $0\le\alpha<1/4$, the same calculation gives $T(\mathcal F\varphi_\delta)=O(\delta^{1/2-2\alpha})$, contradicting the nonzero atom. No assertion that the critical bound $O(X^{1/4})$ is attainable by a higher-gap graft is made.

## Consequence for an actual tail carry

Suppose a proposed integer graft removes a protected old unit at $E_*=\kappa_0a$ and retains no new atom there, while preserving the vacuum and raising the gap. Then its actual all-spin count difference must satisfy

$$
\boxed{
\limsup_{X\to\infty}\frac{|N_{\rm new}(X)-N_{\rm old}(X)|}{X^{1/4}}
\ge c(\kappa_0a)^{-3/4}.
}
\tag{CDR-17}
$$

This is a fixed-charge necessary condition. It does not by itself compare macroscopic gap slopes as $a\to\infty$.

For a carrier formulated row by row, write its actual cumulative differences as $H_J(X)$. If $|H_J(X)|\le B$ on each active row, and at most $A(X)$ rows have a nonzero difference at energy $X$, then

$$
|H(X)|\le B A(X).
\tag{CDR-18}
$$

Thus $A(X)=o(X^{1/4})$ is incompatible with any changed thermal head. In particular, any fixed finite spin set with bounded row carries is excluded, regardless of how many copies occupy its canonical cells or how large its fixed bound $B$ is. Such carriers can have infinite total radial transport, so this exclusion is stronger than the finite-transport theorem for that proposed construction.

A full-spin carrier can escape (CDR-18): the physical region has $O(X)$ possible spin rows. It must nevertheless produce the required aggregate counting fluctuation and all genuine mixed cancellations together. Merely summing absolute row phase bounds neither constructs that fluctuation nor proves modularity. Quantile availability and local thermal convergence alone therefore leave a substantial source-alignment problem.

## Continuous reference

The limiting-annulus observation following (CDR-13) proves a useful extension. Let $\nu$ be an exactly modular positive real measure whose energy pushforward is nonatomic, and let $Q$ be an exactly modular discrete spectrum with the same vacuum. Both have positive gaps and all-temperature convergence. For any energy atom of $Q$ with energy $E_*$ and multiplicity $d_*>0$,

$$
\boxed{
\limsup_{X\to\infty}
\frac{|Q\{E\le X\}-\nu\{E\le X\}|}{X^{1/4}}
\ge c\,d_*E_*^{-3/4}.
}
\tag{CDR-19}
$$

The same proof applies if $\nu$ has some atoms, provided the selected atom has nonzero coefficient in the difference. In this more general setting, $o(X^{1/4})$ discrepancy forces the difference to have no atoms; it does not force a possible continuous homogeneous difference to vanish.

Consequently a bounded aggregate quantile discrepancy cannot itself be an exact integerization of a nonatomic modular reference. Any subsequent exact repair must change that aggregate discrepancy on the scale required by (CDR-19). The canonical cell count can pay for many small phase movements, but it cannot remove this necessary counting condition.
