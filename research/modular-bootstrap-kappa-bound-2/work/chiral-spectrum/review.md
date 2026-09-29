# Independent review

The chiral measure limit, its counting consequence, and the bounded displacement obstructions below follow from the exact spectrum assumptions in [the problem](../../input/problem.md). The interval asymptotic requires a bounded interval of positive length. No parity, OPE, or higher genus assumption is used.

## Modular limit

Put

\[
x=h-a/2,\qquad y=\bar h-a/2,\qquad
P(p,t)=\sum_\alpha d_\alpha e^{-2\pi(px_\alpha+ty_\alpha)},
\qquad p,t>0.
\]

Purity gives \(x,y\ge0\). Every such mixed thermal sum is finite: comparison with a thermal sum at the smaller of \(p,t\) suffices. With \(v_a(p)=e^{\pi ap}(1-e^{-2\pi p})\), the holomorphic complexification of the physical partition function satisfies

\[
\mathcal Z(ip,it)=\frac{v_a(p)v_a(t)+P(p,t)}
{\eta(ip)\eta(it)}.
\]

The complexification and continuation of physical modular invariance are justified by normal convergence and uniqueness on \(w=-\bar\tau\), as proved independently in the [holomorphic rank review](../central-charge-rigidity/review.md). Simultaneous \(S\) and the eta transformation therefore give the exact relation

\[
v_a(p)v_a(t)+P(p,t)
=\frac{v_a(1/p)v_a(1/t)+P(1/p,1/t)}{\sqrt{pt}}.
\]

For fixed \(p>0\), \(P(1/p,1/t)\le P(1/p,1)\) when \(0<t\le1\). Since \(a>0\), multiplication by \(\sqrt t\,e^{-\pi a/t}\) gives

\[
\boxed{
\sqrt t\,e^{-\pi a/t}P(p,t)\longrightarrow
K_a(p):=p^{-1/2}
\left[e^{\pi a/p}-e^{\pi(a-2)/p}\right].
}
\]

Indeed, the transformed primary contribution is bounded by a constant times \(e^{-\pi a/t}\); the original vacuum contribution also vanishes after this scaling; and the transformed vacuum tends to the displayed limit. The estimate permits states on either pure boundary.

## Density and measure

Define, for \(x>0\),

\[
\rho_a(x)=\sqrt2\,x^{-1/2}
\left[
\cosh(2\pi\sqrt{2ax})
-\cosh(2\pi\sqrt{2(a-2)x})
\right].
\]

For \(0<a<2\), the second hyperbolic cosine means
\(\cos(2\pi\sqrt{2(2-a)x})\). Gaussian integration after \(x=u^2\) verifies

\[
\int_0^\infty e^{-2\pi px}\sqrt2\,x^{-1/2}
\cosh(2\pi\sqrt{2bx})\,dx
=p^{-1/2}e^{\pi b/p}
\]

for real \(b\), with that same cosine convention when \(b<0\). Consequently the Laplace transform of \(\rho_a\) is exactly \(K_a\).

This is a positive density. For \(a\ge2\), strict positivity follows by comparing the two nonnegative arguments of the hyperbolic cosine. For \(0<a<2\), the first term exceeds one for \(x>0\), whereas the cosine is at most one. At the origin,

\[
\rho_a(x)=8\sqrt2\,\pi^2\sqrt x+O(x^{3/2}),
\]

so the measure has no atom or integrability problem there. At infinity its growth is at most a constant times \(x^{-1/2}e^{2\pi\sqrt{2ax}}\), making every positive exponential tilt integrable.

Fix \(p_0>0\). The finite positive measures

\[
\nu_t(dx)=\sqrt t\,e^{-\pi a/t}
e^{-2\pi p_0x}
\sum_\alpha d_\alpha e^{-2\pi ty_\alpha}\delta_{x_\alpha}(dx)
\]

converge weakly to \(e^{-2\pi p_0x}\rho_a(x)\,dx\). Their Laplace transforms converge by the preceding modular limit. Tightness also has an elementary direct bound:

\[
\int e^{\pi p_0x}\,\nu_t(dx)
=\sqrt t\,e^{-\pi a/t}P(p_0/2,t)
\longrightarrow K_a(p_0/2).
\]

This bounds the mass above \(R\) by \(Ce^{-\pi p_0R}\) for all sufficiently small \(t\). Every subsequential weak limit has the claimed Laplace transform and total mass; uniqueness of the Laplace transform identifies it. Thus the complete family converges.

For any bounded interval \(I\subset[0,\infty)\) of positive length, either choice of endpoint inclusion gives

\[
\boxed{
\sum_{x_\alpha\in I}d_\alpha e^{-2\pi ty_\alpha}
\sim t^{-1/2}e^{\pi a/t}\int_I\rho_a(x)\,dx.
}
\]

To obtain this, test weak convergence against the bounded function \(e^{2\pi p_0x}\mathbf1_I(x)\). Its only discontinuities are the interval endpoints, which have zero limiting mass. An interval extending to infinity is outside this argument: \(\int_I\rho_a\) then diverges, and the unweighted primary sum need not be finite.

## Counting

Let

\[
N_I(Y)=\sum_{\substack{x_\alpha\in I\\y_\alpha\le Y}}d_\alpha.
\]

This is finite at finite \(Y\), because bounded \(x\) and \(y\le Y\) bound \(\Delta=a+x+y\). If \(\mathcal L_I(\theta)=\sum_{x_\alpha\in I}d_\alpha e^{-\theta y_\alpha}\), the interval result implies

\[
\log\mathcal L_I(\theta)\sim\frac{A}{\theta},
\qquad A=2\pi^2a.
\]

For completeness, positivity gives the upper bound \(N_I(Y)\le e^{\theta Y}\mathcal L_I(\theta)\), optimized at \(\theta=\sqrt{A/Y}\). For the lower bound, the probability measure proportional to \(d_\alpha e^{-\theta y_\alpha}\), restricted to \(x_\alpha\in I\), concentrates in
\([(1-\delta)A/\theta^2,(1+\delta)A/\theta^2]\) for every fixed \(0<\delta<1\). Chernoff bounds using \(\mathcal L_I((1\pm\epsilon)\theta)/\mathcal L_I(\theta)\) make the omitted probabilities exponentially small in \(1/\theta\). Hence

\[
N_I((1+\delta)A/\theta^2)
\ge e^{(1-\delta)A/\theta}
\mathcal L_I(\theta)(1-o(1)).
\]

The upper and lower bounds, followed by \(\delta\downarrow0\), prove

\[
\boxed{\log N_I(Y)\sim2\pi\sqrt{2aY}.}
\]

This is a cumulative strip count. It does not assert a smooth local density at each individual right energy or a lower bound on the number of distinct left coordinates.

## Projection

For every \(Y_0<\infty\), the set

\[
\{x_\alpha:y_\alpha>Y_0\}
\]

is dense in \([0,\infty)\). Every bounded interval of positive length has \(N_I(Y)\to\infty\); only finitely many of its states have \(y\le Y_0\). Therefore each such interval contains states above any prescribed right energy. The analogous statement follows with left and right exchanged.

In particular, the phases \(x_\alpha\bmod1\) of every right energy tail are dense on the circle. Since

\[
J=x-y\in\mathbb Z,\qquad
\widehat E=x+y=2x-J,
\]

the phases \(\widehat E\bmod1\) are dense as well: multiplication by two maps the circle continuously onto itself. The phases \(h\bmod1=(x+a/2)\bmod1\) and \(\bar h\bmod1\) are dense too, because \(h-\bar h=J\). Removing or adding finitely many primary states does not change these tail statements.

## Displacement obstruction

Consider a proposed construction starting from primary states whose left shifted coordinates, with at most finitely many exceptional states, obey

\[
x\bmod1\in\{\beta_1,\ldots,\beta_K\},
\]

where the \(K\ge1\) phases are distinct. Suppose final states retain their integer spin and their shifted energies change by

\[
\widehat E\longmapsto\widehat E+u,\qquad |u|\le w.
\]

Then \(x\mapsto x+u/2\) and \(y\mapsto y+u/2\). Apart from finitely many states, final left phases lie in the union of the closed circular intervals of radius \(w/2\) around the \(\beta_i\).

Let \(g\) be the largest circular gap between consecutive seed phases, counting the wraparound gap. If \(w<g\), the middle of this gap contains an open arc outside every allowed final phase interval. Finite exceptional states cannot supply a dense set of phases in every right energy tail. The projection theorem therefore proves the necessary condition

\[
\boxed{w\ge g\ge 1/K.}
\]

For a single seed phase, this reads \(w\ge1\). The equality case is not excluded by the covering argument, and satisfying the inequality is not sufficient for modularity. Removing seed states, changing their finite multiplicities, or adding only finitely many exceptional primary states cannot avoid the obstruction. Arbitrarily adding an infinite new spectral component is outside this corollary.

There is a separate obstruction for a seed uniformly inside the pure cone. If all but finitely many seed states satisfy \(x,y\ge m>0\) and \(w<2m\), then all their moved states satisfy

\[
x,y\ge m-w/2>0.
\]

This misses a fixed interval next to \(x=0\) in every sufficiently high right energy tail, contradicting the projection theorem. Such an interior collection can still be part of a larger construction with additional infinitely many states approaching the pure boundary; it cannot be the whole target spectrum after the stated bounded displacement and finite exceptions.
