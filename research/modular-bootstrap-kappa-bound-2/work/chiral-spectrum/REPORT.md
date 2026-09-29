# Chiral spectral density and arithmetic obstruction

Date: 2026-09-29. All statements concern an exact target spectrum in [the problem](../../input/problem.md), at fixed \(a=(c-1)/12>0\). No OPE or smooth dependence on a is assumed.

The thermal density below is a self-contained derivation of an established lightcone result. [Pal–Qiao–van Rees](https://arxiv.org/html/2505.02897), equations (19)–(21), give the same transform and density; their Corollary 4.6 proves a stronger asymptotic at fixed integer spin. The [source note](literature-note.md) checks applicability and normalization. The useful consequences here concern arithmetic support and bounded spectral motion. The [independent review](review.md) checks the proof and those consequences.

## Statement

For every primary, set

\[
x=h-a/2\ge0,\qquad y=\bar h-a/2\ge0,
\qquad J=x-y\in\mathbb Z,
\qquad\widehat E=x+y.
\]

For any bounded interval I of positive length in \([0,\infty)\), define

\[
C_I=\int_I\rho_a(x)\,dx,
\qquad
\rho_a(x)=\frac{\sqrt2}{\sqrt x}
\left[
\cosh(2\pi\sqrt{2ax})-
\cosh(2\pi\sqrt{2(a-2)x})
\right].
\tag{1}
\]

When \(0<a<2\), the second cosh means \(\cos(2\pi\sqrt{2(2-a)x})\). The density is strictly positive for every x>0, and \(C_I\) is finite and positive. Every choice of open or closed interval endpoints gives the same following asymptotic:

\[
\boxed{
\sum_{x_\alpha\in I}d_\alpha e^{-2\pi t y_\alpha}
\sim C_I\,t^{-1/2}e^{\pi a/t}
\quad(t\downarrow0).
}
\tag{2}
\]

In particular, writing

\[
N_I(Y)=\sum_{x_\alpha\in I,\ y_\alpha\le Y}d_\alpha,
\]

one has the cumulative logarithmic law

\[
\boxed{\log N_I(Y)\sim2\pi\sqrt{2aY}.}
\tag{3}
\]

Every such interval contains primaries with arbitrarily large y. The projection onto x is dense throughout \([0,\infty)\), and it remains dense after discarding all states with y below any fixed cutoff. The same holds with the two chiralities exchanged.

## Vacuum projection

Complexify the partition function using independent left and right variables in the upper half-plane. Thermal convergence makes the character series normally convergent on compact subsets of this product domain. Physical modular invariance extends by the identity theorem; the details, including the opposite right T action, are given in the [holomorphic-rank proof](../central-charge-rigidity/REPORT.md).

At independent positive imaginary parts p and t, multiply the partition function by its two eta factors. The resulting function is

\[
H(p,t)=V(p,t)+P(p,t),
\]

\[
V(p,t)=e^{\pi a(p+t)}(1-e^{-2\pi p})(1-e^{-2\pi t}),
\qquad
P(p,t)=\sum_\alpha d_\alpha e^{-2\pi(px_\alpha+ty_\alpha)}.
\]

The independent-temperature S identity is

\[
H(p,t)=(pt)^{-1/2}H(1/p,1/t).
\]

At fixed p>0, purity bounds \(P(1/p,1/t)\) by \(P(1/p,1)\) for t≤1. The original-channel vacuum is O(t), while the dual vacuum grows as \(e^{\pi a/t}\). Hence

\[
\boxed{
\lim_{t\downarrow0}\sqrt t\,e^{-\pi a/t}P(p,t)
=K_a(p):=p^{-1/2}
\left[e^{\pi a/p}-e^{\pi(a-2)/p}\right].
}
\tag{4}
\]

This step uses the actual vacuum and the full crossed spectrum. It does not impose isolated-vacuum moment matching at fixed temperature.

## Positive inverse transform

For any real b and p>0, a Gaussian integral gives

\[
\int_0^\infty
\frac{\sqrt2}{\sqrt x}e^{-2\pi px}
\cosh(2\pi\sqrt{2bx})\,dx
=p^{-1/2}e^{\pi b/p},
\]

with cosine continuation for b<0. Subtracting the cases b=a and b=a−2 proves

\[
K_a(p)=\int_0^\infty e^{-2\pi px}\rho_a(x)\,dx.
\tag{5}
\]

If a≥2, the first cosh in (1) is strictly larger for x>0. If 0<a<2, the first cosh is strictly larger than one while the cosine is at most one. Thus \(\rho_a(x)>0\) throughout x>0. At the origin,

\[
\rho_a(x)=8\sqrt2\,\pi^2\sqrt x+O(x^{3/2}),
\]

so its measure has no atom at zero. At infinity its growth is at most exponential in \(\sqrt x\), and every positive exponential tilt is integrable.

## Interval limit without a continuity theorem

Fix p₀>0 and consider the finite positive measures

\[
\nu_t(dx)=\sqrt t\,e^{-\pi a/t}
e^{-2\pi p_0x}
\sum_\alpha d_\alpha e^{-2\pi ty_\alpha}\delta_{x_\alpha}(dx).
\]

Their total masses converge to \(K_a(p_0)\). Push them forward under \(z=e^{-2\pi x}\) to measures on [0,1], assigning no mass at z=0. By (4), every nonnegative integer moment converges:

\[
\int z^n\,d\nu_t\longrightarrow K_a(p_0+n).
\]

These are exactly the moments of the pushforward of

\[
\nu(dx)=e^{-2\pi p_0x}\rho_a(x)\,dx.
\]

Polynomial approximation on [0,1], together with the uniform bound on total mass, now proves convergence against every continuous function on [0,1]. This proves the required weak convergence without invoking an abstract Laplace continuity theorem.

On a bounded interval I, the unweighting factor \(e^{2\pi p_0x}\) is bounded. Its product with the interval indicator is a bounded function with discontinuities only at the endpoints, where the limiting measure has no atoms. Continuous upper and lower approximations therefore give

\[
\int_I e^{2\pi p_0x}\,d\nu_t
\longrightarrow\int_I\rho_a(x)\,dx=C_I.
\]

This is (2). Boundedness of I is essential to this argument; an unbounded interval can have infinite unweighted mass and infinite \(C_I\).

## Counting and tail density

The count \(N_I(Y)\) is finite for every finite Y, since x bounded and y≤Y bounds the total dimension. Set \(\theta=2\pi t\). Equation (2) implies that its Laplace transform satisfies

\[
\log\int e^{-\theta y}\,dN_I(y)
=\frac{2\pi^2a}{\theta}+O(\log(1/\theta)).
\]

The elementary exponential Tauberian argument in the [counting proof](../central-charge-rigidity/REPORT.md) applies with \(A=2\pi^2a\). For completeness, the upper bound is \(N_I(Y)\le e^{\theta Y}L_I(\theta)\), optimized at \(\theta=\sqrt{A/Y}\). For the lower bound, tilt by \(e^{-\theta y}\); transform ratios at \((1\pm\epsilon)\theta\) concentrate its mass in \([(1-\delta)A/\theta^2,(1+\delta)A/\theta^2]\). Removing the tilt there gives the matching limiting coefficient \(2\sqrt A\). This proves (3) without a pointwise density assumption or a condition on individual degeneracies.

For a fixed Y₀, there are only finitely many states in \(I\times[0,Y_0]\), counted with multiplicity. Their contribution to (2), after multiplication by \(\sqrt t e^{-\pi a/t}\), vanishes. The same positive interval limit therefore holds after discarding them. Since this works for every interval of positive length, every tail \(\{y>Y_0\}\) has dense x projection. Large spin is forced here by \(J=x-y\), while x remains bounded.

## Arithmetic consequence

The tail density has several precise consequences.

* The x support cannot lie in a finite union of lattice cosets with positive spacings, even after finitely many exceptional states: such a union is locally finite and has an open gap. This concerns a one-dimensional chiral projection. It does not exclude a higher-dimensional lattice whose projection is dense.
* The phases \(x\bmod1\), \(h\bmod1\), and \(\bar h\bmod1\) are dense in the circle, including at arbitrarily large opposite-chirality weight. The last two phases agree state by state because spin is integral.
* Since \(\widehat E=2x-J\), the phases \(\widehat E\bmod1\) are also dense. This excludes a finite residue set or a proper closed phase restriction containing an open hole. It does not by itself exclude an irrational-spacing lattice in \(\widehat E\), whose phases may already be dense.

There is a quantitative implication for bounded corrections of arithmetic seed spectra. Suppose all seed x phases, except those of finitely many states, lie in K distinct unit-period cosets \(\beta_1,\ldots,\beta_K\). Let g be the largest circular gap between these phases, so \(g\ge1/K\). If a retained seed state moves at fixed integer J by

\[
\widehat E\longmapsto\widehat E+u,
\qquad |u|\le w,
\]

then \(x\longmapsto x+u/2\). Its phase stays within circular distance w/2 of the original phase. When w<g, the middle of the largest gap remains an open hole. Removing seed states or changing multiplicities cannot fill this hole, and finitely many exceptional added states cannot fill it at arbitrarily high opposite-chirality weight. Therefore a full target obtained under these restrictions must satisfy

\[
\boxed{w\ge g\ge1/K.}
\tag{6}
\]

For a single unit-period chiral coset, at least unit-sized energy motion is necessary. Equation (6) is only a necessary condition. It permits larger motions, an increasing number of cosets, or infinitely many additional states with unrestricted phases.

Likewise, suppose every seed state has \(x,y\ge m>0\). Energy shifts at fixed spin with \(|u|\le w<2m\) leave \(x,y\ge m-w/2>0\), contradicting the required tail density arbitrarily near x=0. Such a reservoir cannot by itself supply an exact complete spectrum through those bounded shifts. It may still be used as part of a construction that supplies the missing chiral region independently.

## Scope

These statements hold at each fixed central charge and concern arbitrarily large spin. They do not force a new state at bounded total energy, exclude a positive shifted dimension gap, restrict a to a countable set, or improve the current κ bound. Their role is to identify spectral support and motion that an exact construction must allow.
