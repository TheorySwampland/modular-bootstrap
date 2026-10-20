# Fourier quasicrystal route

The positive integer masses in Fourier quasicrystal constructions suggest a possible algebraic source of integral modular spectra. The direct identification fails for an exact reason: the primary momentum measure of every admissible spectrum at every fixed $c>1$ has exponential mass growth, whereas Fourier quasicrystals have polynomial mass growth. This exclusion is independent of the gap and of integrality. It does not exclude a construction that uses a quasicrystal only as an auxiliary ingredient and changes its growth by an additional operation.

## Source scope

[Wei, arXiv:2610.10652v1](https://arxiv.org/html/2610.10652), Definition 1.1, defines Fourier quasicrystals using locally finite physical and Fourier supports and polynomial bounds on both total variations. Theorems B–C characterize positive integer-mass measures through finite-dimensional effective Lee–Yang cycles; their section measures are translation bounded. These are claimed results of the cited preprint; none of the exclusion argument below depends on its classification proof.

[Lawton–Tsikh, arXiv:2302.07464](https://arxiv.org/html/2302.07464), Propositions 7–9, treat square systems of trigonometric polynomials with isolated common zeros, using an unfolded Newton-polytope hypothesis for the finite-density construction and its summation formula. Proposition 8 gives a second obstruction to adding an isolated imaginary vacuum: a nonreal root forces a positive-density family of nonreal roots. This statement must not be extended to arbitrary overdetermined systems.

## Exponential momentum growth

Fix $c>1$, write $a=(c-1)/12$, and let $Z\in\mathcal U_c$. Define
$$
E_\alpha=h_\alpha+\bar h_\alpha-a\ge0,
\qquad
H(y)=\sum_\alpha d_\alpha e^{-2\pi yE_\alpha},
\qquad y>0.
$$
The reduced character sum on the imaginary axis is
$$
F(y)=|\eta(iy)|^2 Z(iy)
=V_a(y)+H(y),
\qquad
V_a(y)=e^{2\pi ay}(1-e^{-2\pi y})^2.
$$
Modularity and the eta transformation give $F(1/y)=yF(y)$. Since $H(t)\le H(1)<\infty$ for $t\ge1$,
$$
H(y)=\frac{V_a(1/y)+H(1/y)}{y}-V_a(y)
\sim y^{-1}e^{2\pi a/y}
\qquad (y\downarrow0).
\tag{1}
$$
No assumption about parity, spin distribution, or the value of the primary gap is used here.

Introduce the real primary momenta
$$
p_\alpha=\sqrt{h_\alpha-a/2},
\qquad
q_\alpha=\sqrt{\bar h_\alpha-a/2},
\qquad
E_\alpha=p_\alpha^2+q_\alpha^2,
$$
and the cumulative weighted count
$$
M(R)=\sum_{E_\alpha\le R^2}d_\alpha.
$$

**Proposition.** Every admissible spectrum satisfies
$$
\limsup_{R\to\infty}\frac{\log M(R)}{R}=4\pi\sqrt a.
\tag{2}
$$
In particular its positive primary momentum measure is not tempered.

**Proof.** Positivity implies
$$
M(R)\le e^{2\pi yR^2}H(y).
$$
Taking $y=\sqrt a/R$ in (1) gives
$$
M(R)\le \frac{R}{\sqrt a}
e^{4\pi\sqrt a R}(1+o(1)),
$$
which proves the upper bound in (2). If the lower bound were false, some $0<\lambda<4\pi\sqrt a$ and $C<\infty$ would satisfy $M(R)\le Ce^{\lambda R}$ for every $R\ge0$. Stieltjes integration then gives
$$
H(y)=4\pi y\int_0^\infty r e^{-2\pi yr^2}M(r)\,dr
\le4\pi Cy\int_0^\infty r e^{-2\pi yr^2+\lambda r}\,dr.
$$
Completing the square bounds the right side by a factor polynomial in $y^{-1}$ times $\exp(\lambda^2/(8\pi y))$. Consequently
$$
\limsup_{y\downarrow0}y\log H(y)
\le\frac{\lambda^2}{8\pi}<2\pi a,
$$
contradicting (1). Finally a positive tempered measure has polynomial mass in Euclidean balls, which contradicts (2). $\square$

This establishes an exact exponential type in a limsup sense; it does not assert an unproved pointwise asymptotic formula for $M(R)$.

## Consequence for the construction

The separately even lift
$$
\mu=\sum_\alpha d_\alpha
\sum_{\epsilon,\epsilon'\in\{\pm1\}}
\delta_{(\epsilon p_\alpha,\epsilon' q_\alpha)}
$$
has positive integer masses, including the combined multiplicity when coordinates vanish. It obeys
$$
\mu(B_R)=4M(R),
\qquad
\int e^{-2\pi y|u|^2}\,d\mu(u)=4H(y).
$$
Thus neither this lift nor the unsymmetrized quadrant measure can be a Fourier quasicrystal in the cited sense. A positive polynomial-growth measure would instead give a Gaussian integral bounded by a power of $y^{-1}$.

Allowing the dimension or torus rank to increase with $c$ does not remove the contradiction: for each individual $c>1$, any finite polynomial-growth exponent is incompatible with the fixed-$c$ limit (1). Finite unions and finite changes of primary atoms likewise preserve the obstruction. The finite polar vacuum terms cannot cancel the exponentially growing positive mass of the real primary measure.

The square-system residue construction has a separate difficulty. It represents multiplicities by zero multiplicities of finite exponential-polynomial systems. The Virasoro vacuum requires nonreal momentum evaluations, including $p^2=q^2=-a/2$, with only finitely many polar terms after the null-state subtraction. Under the hypotheses of Lawton–Tsikh's isolated-zero construction, introducing one nonreal root cannot leave only that finite polar set. The resulting additional nonreal roots lie outside the required uncensored real primary support.

The latter statement is deliberately narrow. For example, the two equations
$$
e^{2\pi i(z-i)}-1=0,
\qquad
e^{2\pi i\sqrt2(z-i)}-1=0
$$
have the sole common zero $z=i$. Thus a general claim that every finite trigonometric system propagates nonreal roots would be false. Wei's possibly overdetermined support equations do not inherit the square-system obstruction, but their FQ measures still fail (1).

## Remaining possibility

A useful extension would have to leave the positive tempered setting and work with exponentially growing discrete measures paired against sufficiently decaying analytic test functions. It would also have to accommodate the signed finite imaginary-momentum vacuum, preserve exact positive integer primary masses, and impose both the modular Fourier relation and the quadratic spin constraint $p^2-q^2\in\mathbb Z$. Neither cited theorem provides such an extension. Gaussian damping does not transport this problem into the existing classification: the damped primary measure is finite and nonzero by thermal summability, so its Fourier transform is a nonzero continuous function, not a locally finite pure-point measure. Damping also changes the integer masses.

The actionable conclusion is to avoid optimization over finite Lee–Yang cycles as a direct primary-spectrum ansatz. An auxiliary-cycle construction would need an explicit additional operation producing (1) before its gap optimization becomes relevant. This route presently gives no new admissible spectrum and no improvement of the bounds on $\gamma_{\mathbb Z}$.
