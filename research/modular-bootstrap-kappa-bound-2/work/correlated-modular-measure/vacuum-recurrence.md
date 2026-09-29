# Imaginary vacuum and correlated almost periodic measure

Date: 2026-09-29. This [independently reviewed](recurrence-review.md) note tests a complex-zero quasicrystal mechanism for the [target spectrum](../../input/problem.md). It gives two elementary obstructions with explicit scope. It does not classify arbitrary Fourier analytic functionals or construct a target spectrum.

## Source and proposed mechanism

Favorov's [2025 primary paper](https://arxiv.org/html/2504.03365v1) studies the zero-counting approach for entire almost periodic functions of exponential growth with zeros in a horizontal strip. Its generalized transform evaluates the entire Fourier transform of a compactly supported smooth test function at complex zeros. The paper relates this transform to logarithmic-derivative coefficients; its pure-point Radon-measure conclusion uses coefficient control, including condition (5) in the proof of its main theorem. It explicitly distinguishes the generalized transform from an automatically invertible Fourier transform on complex measures. This suggests testing whether complex zeros could carry the required imaginary vacuum while real zeros carry primary states.

The results below are proved directly. The recurrence statement also applies to a genuinely correlated common-zero set in two complex variables, under a specified joint almost-periodicity hypothesis. It makes no factorization, finite-rank, or finite-signature assumption.

## Exact vacuum functional

Assume \(a>2\), as is sufficient when testing the all-sufficiently-large-real-\(a\) target. Put

\[
p_L^2=2h-a,\qquad p_R^2=2\bar h-a.
\]

A nonvacuum pure primary has real \(p_L,p_R\),

\[
E=\frac{p_L^2+p_R^2}{2},\qquad
J=\frac{p_L^2-p_R^2}{2}\in\mathbb Z.
\tag{1}
\]

Use the average over independent momentum sign changes to represent one physical primary. Its total physical multiplicity remains the coefficient of that averaged orbit.

For an entire even test function in one variable, define

\[
v_a=\frac{\delta_{i\sqrt a}+\delta_{-i\sqrt a}}2
-\frac{\delta_{i\sqrt{a-2}}+\delta_{-i\sqrt{a-2}}}2,
\qquad V_a=v_a\otimes v_a.
\tag{2}
\]

Here a delta at a complex point denotes evaluation of an entire test function. It is not a distribution on the real line. For \(g_z(p)=e^{\pi izp^2}\),

\[
v_a(g_z)=e^{-\pi iaz}(1-e^{2\pi iz}).
\tag{3}
\]

Thus \(V_a(g_\tau\otimes g_{-\bar\tau})\) is exactly the vacuum numerator \(|q^{-a/2}(1-q)|^2\). Its support consists of a finite nonempty set of imaginary momentum pairs. The complete desired momentum functional has the form

\[
\mathcal M=V_a+\mu,\qquad
\operatorname{supp}\mu\subset\mathbb R^2,
\tag{4}
\]

with the primary coefficients positive integers after the orbit normalization. The obstruction below already concerns the weaker support condition (4), before positivity, integrality, the proportional gap, or S-invariance is imposed.

## Correlated recurrence obstruction

Call a continuous function \(H:\mathbb R^d\to\mathbb C\) Bohr almost periodic when every positive error admits a relatively dense set of translation vectors uniformly approximating \(H\). A set is relatively dense when every ball of some fixed radius intersects it.

**Proposition 1.** Let \(\mathcal M\) be a locally finite signed or complex measure on \(\mathbb C^d\), regarded as \(\mathbb R^{2d}\), with

\[
\operatorname{supp}\mathcal M\subset\mathbb R^d\cup P,
\qquad P\subset\mathbb C^d\setminus\mathbb R^d\text{ finite}.
\tag{5}
\]

Suppose that for every \(\phi\in C_c^\infty(\mathbb C^d)\), the horizontal convolution

\[
H_\phi(t)=\int\phi(z-t)\,d\mathcal M(z),\qquad t\in\mathbb R^d,
\tag{6}
\]

is Bohr almost periodic. Then \(\mathcal M\) has no nonzero mass at \(P\).

**Proof.** If \(p\in P\) has nonzero mass, choose \(\phi\) supported near \(p\), away from the real plane and all other points of \(P\), with \(H_\phi(0)\ne0\). Horizontal translation preserves imaginary coordinates, so the real part of the measure contributes nothing to (6). The remaining contribution is a finite sum of compactly supported functions of \(t\). Therefore \(H_\phi\) is compactly supported and nonzero. Such a function cannot be Bohr almost periodic: an almost period with arbitrarily large norm would reproduce its nonzero value outside its compact support. This is a contradiction. \(\square\)

For (4), the finite net vacuum measure has nonzero mass. Proposition 1 therefore excludes an aggregate horizontal almost-periodic divisor or measure even if its construction allows infinitely many positive and negative channels. The hypothesis concerns the final aggregate, so cancellation among individual channels does not evade this particular statement.

There is also a direct common-zero formulation that does not assume a theorem identifying the resulting divisor as an almost-periodic measure.

**Proposition 2.** Let \(F=(F_1,\ldots,F_d):\mathbb C^d\to\mathbb C^d\) be entire. Suppose that, for every compact set \(B\subset\mathbb R^d\) and every \(\varepsilon>0\), the set

\[
\left\{t\in\mathbb R^d:
\sup_{x\in\mathbb R^d,\ y\in B}
\|F(x+t+iy)-F(x+iy)\|<\varepsilon\right\}
\tag{7}
\]

is relatively dense. If \(F\) has a simple common zero \(p\notin\mathbb R^d\), then it has infinitely many common zeros outside the real plane, with unbounded real parts. Consequently its complete common-zero set cannot consist of real points and a nonempty finite set of nonreal points. It cannot supply an isolated vacuum zero of the required type, even before arranging the signed null subtraction in (2).

**Proof.** Choose a small ball about \(p\) whose closure avoids \(\mathbb R^d\). The complex Jacobian at \(p\) is invertible. Stability of a simple zero under sufficiently small \(C^1\) perturbations gives a nearby zero of every sufficiently close holomorphic map. Condition (7), applied on a slightly larger ball, supplies uniform closeness for \(F_t(z)=F(z+t)\); the Cauchy estimate supplies derivative closeness on the smaller ball. Thus every sufficiently good almost period \(t\) yields a zero \(z_t\) near \(p\) of \(F_t\), hence a zero \(z_t+t\) of \(F\). Relative density supplies an unbounded separated sequence of such real vectors \(t\). Their zeros are distinct and remain a fixed positive distance from the real plane. \(\square\)

Finite exponential sums with real frequency vectors satisfy (7). So do uniformly convergent vector Dirichlet series with bounded real frequency support and absolutely summable coefficients. These are correlated functions of all variables; no tensor decomposition is needed. A simple off-real vacuum zero cannot be isolated inside their full common-zero set. Proposition 2 is stated for simple common zeros; no claim about arbitrary singular intersections is needed here.

The same one-variable argument, using Rouché's theorem instead of simple-zero stability, permits zeros of any finite multiplicity. It applies directly to the complex-zero mechanism in the cited paper.

## Finite surgery obstruction

One might instead start with an acceptable real zero set and insert the finite vacuum divisor by multiplying defining functions by polynomial factors. Such an operation loses the almost-periodicity premise. Its Fourier effect can nevertheless be calculated exactly.

For \(\phi\in C_c^\infty(\mathbb R^d)\), set

\[
\widehat\phi^{\,c}(z)
=\int_{\mathbb R^d}\phi(\xi)e^{-2\pi iz\cdot\xi}\,d\xi.
\tag{8}
\]

If \(D=\sum_{k=1}^m c_k\delta_{z_k}\) is a finite complex evaluation divisor, its transform on this test class is the ordinary smooth density

\[
\widehat D^{\,c}=G_D(\xi)\,d\xi,
\qquad
G_D(\xi)=\sum_{k=1}^m c_ke^{-2\pi iz_k\cdot\xi}.
\tag{9}
\]

Distinct complex exponentials are linearly independent, so \(G_D\equiv0\) only when the net divisor \(D\) is zero. For completeness, restrict to a real line \(\xi=sw\) with the numbers \(z_k\cdot w\) distinct; such a real vector exists outside finitely many proper real subspaces. The first \(m\) derivatives in \(s\) at zero give an invertible Vandermonde system.

**Proposition 3.** Suppose an initial functional \(\mathcal M_0\) has a well-defined transform on (8) given by a locally finite pure-point measure. No nonzero finite complex evaluation divisor \(D\) can be added to \(\mathcal M_0\) while keeping that transform pure point.

**Proof.** The transformed difference is the nonzero absolutely continuous measure (9). The difference of two locally finite pure-point measures is pure point. Uniqueness of the atomic and absolutely continuous parts forces \(G_D=0\), a contradiction. \(\square\)

In particular, the exact vacuum has transform

\[
\widehat V_a^{\,c}
=D_a(\xi_L)D_a(\xi_R)\,d\xi_L\,d\xi_R,
\qquad
D_a(s)=\cosh(2\pi\sqrt a\,s)
-\cosh(2\pi\sqrt{a-2}\,s).
\tag{10}
\]

This density is nonzero and is positive whenever both coordinates are nonzero. Inserting the actual vacuum by finite zero surgery therefore creates a continuous Fourier contribution. Adding finitely many real or complex zeros and poles cannot cancel it unless the entire net inserted divisor is removed. An infinite modification of the real tail is outside Proposition 3.

Proposition 3 concerns the cited complex-evaluation transform with a pure-point output on the real frequency space. It does not identify a compactly supported smooth test function with an entire function evaluable at imaginary nodes. A Fourier-invariance problem posed entirely on an analytic Gaussian test space, with complex vacuum evaluations on both sides, is a different formulation and is not classified by this proposition.

## Consequence and remaining scope

These results rule out two concrete ways of using complex-zero quasicrystals to supply the imaginary vacuum: retaining a horizontally almost-periodic aggregate with only the prescribed finite off-real support, or making a finite divisor modification of an existing pure-point Fourier pair. The first result permits a correlated signed aggregate with infinitely many negative channels. The second computes the exact offending vacuum density.

They do not rule out a non-almost-periodic analytic functional with Cardy growth, an infinite rearrangement of real atoms whose transform cancels (10), or a genuinely correlated interpolation formula adapted to such growth. None of the source theorems examined supplies that operation together with positive integer coefficients and the integer-spin support condition. This note gives no new κ interval and no endpoint conclusion.
