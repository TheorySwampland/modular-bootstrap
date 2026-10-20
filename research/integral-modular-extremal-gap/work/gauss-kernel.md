# Ordinary Virasoro composition and an unusable proposed bound

Date: 2026-10-20. A fresh literature search found a claimed BTZ no-go theorem in [Tierz, arXiv:2512.00361v1](https://arxiv.org/html/2512.00361v1). That conclusion is not adopted here. Its stated cusp identity, Gauss sum and modular-element classification fail elementary exact checks. The following independent calculations locate the failures before any numerical surplus calculation is considered. They do not establish a new spectral bound.

## Finite-integral check

For real $p$, define

$$
I(p)=\int_{\mathbb R}
       \frac{e^{\pi i w^2-2\pi i p w}}{\cosh(\pi w)}\,dw.
$$

This is an absolutely convergent integral, and

$$
|I(p)|\le \int_{\mathbb R}\frac{dw}{\cosh(\pi w)}=1.
$$

Dominated convergence also makes $I$ continuous on the real line. At $p=0$, the $n=1,z=0$ specialization of the proposed identity in Lemma 2.1 has right side $\operatorname{sech}(i\pi/2)$, which has a pole. A finite continuous integral cannot equal that expression. More generally, taking $z=ip$ in the same specialization produces real-axis poles while the integral remains uniformly bounded. No choice of an overall finite phase removes this contradiction. [Proposed identity](https://arxiv.org/html/2512.00361v1#S2.SS2).

## Exact finite-sum check

Independently, evaluate the stated phases at width three:

$$
\sum_{r=0}^{2}e^{\pi i r(r+1)/3}
=1+e^{2\pi i/3}+e^{2\pi i}
=\frac32+\frac{\sqrt3}{2}i.
$$

Its modulus is $\sqrt3$. The proposed evaluation in Lemma 2.2 instead has modulus $3$, so even an overall phase convention cannot make the two agree. [Proposed sum evaluation](https://arxiv.org/html/2512.00361v1#S2.SS3).

## Modular element

With the usual generators

$$
S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
$$

direct multiplication gives

$$
ST^nS=\begin{pmatrix}-1&0\\n&-1\end{pmatrix},
\qquad
\tau\longmapsto \frac{\tau}{1-n\tau}.
$$

For every nonzero integer $n$, its only fixed point is the boundary point $\tau=0$. Its trace has absolute value two, and it is parabolic. Thus none of these elements has an elliptic fixed point in the upper half plane. The distinct element $ST$ does have such a point; substituting one element for the other changes the crossing equation. This contradicts the classification asserted in the paper's §2.1. [Modular-element discussion](https://arxiv.org/html/2512.00361v1#S2.SS1).

## Gaussian composition

There is a direct calculation of the ordinary nondegenerate Virasoro character kernel. Use the momentum normalization

$$
h=\frac{c-1}{24}+p^2,\qquad
\chi_p(\tau)=\frac{e^{2\pi i\tau p^2}}{\eta(\tau)},\qquad p\ge0.
$$

The Gaussian Fourier identity gives the half-line kernel

$$
\chi_p(-1/\tau)
=\int_0^\infty 2\sqrt2\cos(4\pi p q)\,\chi_q(\tau)\,dq,
$$

while

$$
\chi_p(\tau+n)
=e^{2\pi i n(p^2-1/24)}\chi_p(\tau).
$$

Compose these identities, first inserting a regulator $e^{-2\pi\epsilon x^2}$, $\epsilon>0$, in the intermediate momentum. For $n>0$, the regulated kernel is

$$
K_{n,\epsilon}(p,q)
=8e^{-\pi i n/12}\int_0^\infty
\cos(4\pi p x)\cos(4\pi q x)
e^{-2\pi(\epsilon-in)x^2}\,dx.
$$

The product-to-sum formula and the convergent Gaussian integral evaluate it exactly. Taking the Fresnel boundary value $\epsilon\downarrow0$ gives

$$
\boxed{
K_n(p,q)=
\sqrt{\frac2n}\,e^{i\pi/4-\pi i n/12}
\left[
e^{-2\pi i(p-q)^2/n}
+e^{-2\pi i(p+q)^2/n}
\right].
}
$$

Equivalently,

$$
K_n(p,q)=
2\sqrt{\frac2n}\,e^{i\pi/4-\pi i n/12}
e^{-2\pi i(p^2+q^2)/n}
\cos\!\left(\frac{4\pi pq}{n}\right).
$$

The formula is understood on Gaussian test functions, or by the displayed regulator. It is entire in both momenta. Its normalization follows directly from the Gaussian character and the Dedekind eta multipliers; no assumption about a putative CFT spectrum enters the computation.

For the vacuum, write its character as a difference of two such Gaussian characters at complex momenta

$$
p_0^2=-\frac{c-1}{24},
\qquad
p_1^2=1-\frac{c-1}{24}.
$$

Analytic continuation gives the vacuum kernel $K_n(p_0,q)-K_n(p_1,q)$. This remains entire in $q$. In particular, composing the ordinary Virasoro $S$ and $T$ kernels does not introduce an additional Mordell remainder or real-momentum poles.

This calculation does not rule out Mordell integrals in other character theories, nor every possible reformulation involving them. It fixes the ordinary Virasoro composition relevant to the present problem. An alternative representation must reproduce this Gaussian kernel and its analytic properties before it can supply an additional bootstrap constraint.

## Consequence for this exploration

The external claim cannot be used to replace the current upper bound or to contradict the accepted constructive input. No assertion about the ultimate truth of every no-go statement follows from these checks; they show that this particular proposed derivation does not supply one. The present spectral bracket is unchanged.
