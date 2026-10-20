# Variational structure of a renormalized angular weight

Date: 2026-10-20. Status: analytic structure for the angular-weight problem, complementing the full modular pricing theorem and certified finite witnesses in [angular-variational.md](angular-variational.md). The kernel identities, finite-dimensional optimality system, and measure compactification below are exact. The objective without a modular error term is an idealized pricing problem; its infinite-degree solution is not asserted to give a modular certificate.

The main structural conclusions are:

* The positive-kernel condition and the pricing cap form a coupled Dirichlet-to-Neumann obstacle problem.
* At every regular pricing contact of a nonconstant polynomial, the kernel is strictly positive, quantitatively. The two contact sets cannot coincide.
* Every finite-degree tradeoff has an attained optimum and a finite positive-measure optimality certificate supported on its contact sets.
* A natural infinite-degree measure relaxation has an attained optimum. Its pricing-slack measure has no atoms, and the angular-cost measure cannot concentrate an atom at the normalization point.

No shape grid, numerical search, previous certificate replay, or new scalar computation was performed for this note.

## Exact boundary variable

Work on the circle \(-\pi\le\theta\le\pi\), with normalized uniform measure \(dm=d\theta/(2\pi)\). All functions and measures below are even. Write

\[
q(\theta)=1-\cos\theta,\qquad
C(\theta)=1-\cos(\theta/2),\qquad
K_0(\theta)=q(\theta)^{-1}.
\]

For a real coefficient vector of degree \(D\), define

\[
F(z)=\sum_{n=1}^D\frac{\alpha_n}{n}z^n,\qquad
f(\theta)=\operatorname{Re}F(e^{i\theta}),\qquad
K(\theta)=K_0(\theta)+\sum_{n=1}^D\alpha_n\cos n\theta.
\tag{1}
\]

Let \(\Lambda=|D_\theta|\) denote the circle Dirichlet-to-Neumann operator:
\(\Lambda\cos n\theta=n\cos n\theta\), and \(\Lambda1=0\). Thus

\[
K=K_0+\Lambda f.
\tag{2}
\]

The finite positive angular measure used in the modular dual is proportional to \(CK\,dm\). Its cost ratio relative to the unperturbed measure is

\[
\mathfrak c(\alpha)
=1+\sum_{n=1}^D d_n\alpha_n,\qquad
d_n=\frac{2(-1)^n}{4n^2-1}.
\tag{3}
\]

The equality follows from the exact Fourier moments of \(C\), as in [angular-equilibrium.md](angular-equilibrium.md).

Introduce a pricing cap \(M\ge\max_\theta f(\theta)\), and its nonnegative slack

\[
g(\theta)=M-f(\theta)\ge0.
\]

Since \(f\) has zero mean, \(\int g\,dm=M\). The two positivity conditions become

\[
\boxed{
g\ge0,\qquad \Lambda g\le K_0
\quad(\theta\ne0).
}
\tag{4}
\]

Equivalently, the bounded trigonometric polynomials

\[
S(\theta)=q(\theta)K(\theta)
=1+q(\theta)\Lambda f(\theta),\qquad
T(\theta)=M-f(\theta)
\tag{5}
\]

are nonnegative everywhere. In particular, \(S(0)=1\); the apparent kernel pole does not create a positivity constraint at zero.

The harmonic extension of \(g\) is nonnegative in the disk. On a pricing-contact arc \(g=0\), it has Dirichlet data zero. On a kernel-contact arc \(K=0\), it has outward normal derivative
\(\Lambda g=K_0\). This is the mixed obstacle geometry of the weight problem. It is not an assertion that all of the boundary is covered by these two kinds of arc.

## Separation of the contact set

Suppose \(F\) is nonconstant and \(M=\max_\theta f(\theta)\). Then \(M>0\), because \(F(0)=0\). At any pricing contact \(\theta_*\), the nonnegative harmonic function

\[
G(z)=M-\operatorname{Re}F(z)
\]

satisfies \(G(0)=M\) and \(G(e^{i\theta_*})=0\). Harnack's inequality gives

\[
G(re^{i\theta_*})\ge M\frac{1-r}{1+r}.
\]

Since a polynomial is differentiable at the boundary,

\[
\lim_{r\uparrow1}\frac{G(re^{i\theta_*})}{1-r}
=\operatorname{Re}\!\left[e^{i\theta_*}F'(e^{i\theta_*})\right]
=\Lambda f(\theta_*).
\]

Therefore

\[
\boxed{
\Lambda f(\theta_*)\ge\frac M2,\qquad
K(\theta_*)\ge K_0(\theta_*)+\frac M2>0
\quad(\theta_*\ne0).
}
\tag{6}
\]

At zero, \(S(0)=1\) already excludes a kernel contact. Consequently

\[
\{S=0\}\cap\{M-f=0\}=\varnothing
\tag{7}
\]

for every nonconstant polynomial weight, independently of optimality. This explains why pricing contacts and kernel zeros occur at different angles in the finite witnesses.

The same argument applies to an infinite analytic \(F\) at any contact where its boundary value and finite radial derivative exist. It does not justify a pointwise derivative statement at a singular boundary point.

For polynomial data, both contact sets are finite. Written in \(x=\cos\theta\), \(S\) has degree at most \(D+1\) and \(T\) degree at most \(D\). Every zero in \(-1<x<1\) has even multiplicity. These facts limit the possible contact patterns. They do not, by themselves, prove an alternating order of the two sets.

## Finite-degree tradeoff

A useful scalar family of optimization problems is

\[
\mathcal V_D(\eta)=
\min_{\alpha,M}
\left\{\mathfrak c(\alpha)+\eta M:
S\ge0,\ T\ge0\right\},
\qquad \eta>0.
\tag{8}
\]

This is the natural idealized tradeoff at a fixed positive primal mass. For example, if a pricing inequality has the form

\[
\kappa(b_v+N)\le
(2+48N)L\,\mathfrak c(\alpha)+NM,
\]

then minimizing its right side is (8) with
\(\eta=N/[(2+48N)L]\). The full modular version has an additional error term, discussed below.

The feasible set of (8) is convex, and its minimum is attained. To see the necessary compactness, the baseline \(\alpha=0,M=0\) has value \(1\), whereas \(\mathfrak c(\alpha)\ge0\) follows from positivity of the angular measure. Hence a minimizing sequence can be restricted to \(0\le M\le1/\eta\). Since \(g=M-f\ge0\),

\[
\left|\frac{\alpha_n}{2n}\right|
=\left|\int g(\theta)\cos n\theta\,dm\right|
\le M,
\]

so every coefficient is bounded:

\[
|\alpha_n|\le2nM.
\tag{9}
\]

The remaining constraints are closed in this finite-dimensional space.

There is also an exact positive-measure dual. Let \(\sigma,\tau\) be finite nonnegative even measures on the circle, satisfying

\[
\tau(\mathbb T)=\eta,
\]

\[
d_n=
\int q(\theta)\cos n\theta\,d\sigma(\theta)
-\frac1n\int\cos n\theta\,d\tau(\theta),
\qquad 1\le n\le D.
\tag{10}
\]

Then

\[
\boxed{
\mathfrak c(\alpha)+\eta M
-(1-\sigma(\mathbb T))
=\int S\,d\sigma+\int T\,d\tau\ge0.
}
\tag{11}
\]

Thus \(1-\sigma(\mathbb T)\) is a certified lower bound for (8). The coefficient and mass equations in (10) are precisely the cancellation of all free variables in its Lagrangian.

The constraint functions have a strict feasible point, for example \(\alpha=0,M=1\). Finite-dimensional separation, with continuous constraints indexed by the compact circle, therefore supplies an attained positive-measure multiplier at the optimum and no duality gap. Equivalently, one may apply separation to the moment cone generated by the evaluations in (10). Optimality is characterized by (10) together with

\[
\boxed{
\operatorname{supp}\sigma\subseteq\{S=0\},\qquad
\operatorname{supp}\tau\subseteq\{T=0\}.
}
\tag{12}
\]

These are sufficient as well as necessary: if a feasible weight and positive measures satisfy (10) and (12), equation (11) proves global optimality for that degree and that \(\eta\).

The measures may be chosen atomic with at most \(D+2\) angular locations in total modulo reflection. Indeed the combined moment vector, the \(\tau\)-mass, and the \(\sigma\)-mass lie in a cone in \(\mathbb R^{D+2}\); conic Carathéodory reduction preserves all of them using at most \(D+2\) generators. Each generator is an even point mass, a reflected pair away from \(0,\pi\), and its location belongs to the relevant contact set by (12). This gives a finite variational certificate without interpreting a sampled angular grid as the continuum problem.

## Distributional optimality system

The infinite-degree version of (10) has a compact form. Put

\[
d\mu=q\,d\sigma.
\]

Since
\(\int C(\theta)\cos n\theta\,dm=d_n/\pi\),
the moment equations for all \(n\ge1\), together with the total mass of \(\tau\), are equivalent to

\[
\boxed{
\tau-\Lambda\mu=\eta m-\pi\Lambda(Cm)
}
\tag{13}
\]

as distributions on the circle. Here \(\Lambda\) acts on measures by duality with smooth test functions.

If an infinite-degree optimizer and such multipliers are sufficiently regular and satisfy complementary slackness, the resulting obstacle system is

\[
\begin{gathered}
g\ge0,\qquad K_0-\Lambda g\ge0,\\
\operatorname{supp}\tau\subseteq\{g=0\},\qquad
\operatorname{supp}\sigma\subseteq\{K=0\},\\
\tau-\Lambda(q\sigma)=\eta m-\pi\Lambda(Cm).
\end{gathered}
\tag{14}
\]

The two active sets are disjoint wherever the boundary derivative in (6) is finite. Equation (14) is a necessary and sufficient certificate whenever all terms are defined, the positivity conditions hold, and the pairing underlying (11) is justified. No general infinite-dimensional multiplier attainment or regularity theorem is assumed here.

## Compact infinite-degree relaxation

The unbounded source \(K_0\) can be avoided entirely by working with positive boundary measures. Regard \(g\,dm\) as a measure \(\gamma\ge0\), with mass \(M\). Allow \(\gamma\) to be any finite even positive measure, and define

\[
\boxed{
\mathsf S=m-q\Lambda\gamma\ge0.
}
\tag{15}
\]

For polynomial data, \(\mathsf S=S\,dm\), so every finite-degree feasible point belongs to this relaxation.

The cost has a continuous bounded test function:

\[
\omega(\theta)=\frac{C(\theta)}{q(\theta)}
=\frac1{4\cos^2(\theta/4)},\qquad
\frac14\le\omega\le\frac12.
\]

The value at zero is defined by continuity; the endpoint values at \(-\pi,\pi\) agree. The exact cost identity is

\[
\mathfrak c=\pi\int\omega\,d\mathsf S.
\tag{16}
\]

Thus the relaxed problem is

\[
\boxed{
\mathcal V_\infty^{\rm rel}(\eta)
=\min_{\gamma,\mathsf S\ge0}
\left\{
\pi\int\omega\,d\mathsf S+\eta\gamma(\mathbb T):
\mathsf S=m-q\Lambda\gamma
\right\}.
}
\tag{17}
\]

**Existence.** For every \(\eta>0\), the minimum in (17) is attained.

The baseline \(\gamma=0,\mathsf S=m\) has value \(1\). A minimizing sequence with value at most \(1\) satisfies

\[
\gamma(\mathbb T)\le\frac1\eta,\qquad
\mathsf S(\mathbb T)\le\frac4\pi.
\]

Positive measures of bounded mass on the compact circle have weakly convergent subsequences. The relation in (15) is closed under that convergence: for every smooth periodic test function \(\psi\),

\[
\langle\mathsf S,\psi\rangle
=\langle m,\psi\rangle
-\langle\gamma,\Lambda(q\psi)\rangle,
\]

and \(\Lambda(q\psi)\) is continuous. Finally, the objective is continuous because \(\omega\) is continuous. This proves existence.

The associated analytic cap function is recovered by the Herglotz formula

\[
F(z)=M-\int_{\mathbb T}
\frac{e^{i\theta}+z}{e^{i\theta}-z}\,d\gamma(\theta),
\qquad M=\gamma(\mathbb T).
\tag{18}
\]

It satisfies \(F(0)=0\) and \(\operatorname{Re}F(z)\le M\). Formula (18) explains why the measure relaxation is the natural compactification of the pricing cap.

The theorem is deliberately a relaxation theorem. It does not establish that every feasible pair in (17), or its optimizer, can be approximated by finite polynomials while preserving \(S,T\ge0\). Simple convolution does not immediately prove this, because multiplication by \(q\) does not commute with \(\Lambda\) and convolution.

## Concentration in the relaxed dual

The positivity relation (15) rules out most atomic concentration.

**Lemma.** Every feasible \(\gamma\) in (17) has no atom away from \(\theta=0\).

Fix \(\theta_0\ne0\). Let \(\psi_\varepsilon\) be a nonnegative smooth bump of width \(\varepsilon\), equal to one at \(\theta_0\). The circle operator has the singular-integral form

\[
\Lambda h(x)=
\int\frac{h(x)-h(y)}{1-\cos(x-y)}\,dm(y),
\tag{19}
\]

with the usual symmetric interpretation. It gives

\[
\varepsilon\Lambda(q\psi_\varepsilon)(\theta_0)
\longrightarrow c_\psi q(\theta_0)>0,
\]

while the same expression tends to zero at every other fixed point and remains uniformly bounded. If \(\gamma\) had an atom \(m_0>0\) at \(\theta_0\), dominated convergence would yield

\[
\varepsilon\langle\gamma,\Lambda(q\psi_\varepsilon)\rangle
\longrightarrow c_\psi q(\theta_0)m_0>0.
\]

But (15) would then imply

\[
0\le\varepsilon\langle\mathsf S,\psi_\varepsilon\rangle
=\varepsilon\langle m,\psi_\varepsilon\rangle
-\varepsilon\langle\gamma,\Lambda(q\psi_\varepsilon)\rangle
\longrightarrow-c_\psi q(\theta_0)m_0<0,
\]

a contradiction.

An atom at zero is compatible with feasibility but never with optimality. The exact distributional identity

\[
q\Lambda\delta_0=-m
\tag{20}
\]

follows immediately from Fourier coefficients. If
\(\gamma=m_0\delta_0+\gamma_1\), \(m_0>0\), then

\[
\mathsf S=(1+m_0)m-q\Lambda\gamma_1.
\]

Consequently

\[
\widetilde\gamma=\frac{\gamma_1}{1+m_0},\qquad
\widetilde{\mathsf S}=\frac{\mathsf S}{1+m_0}
\]

is another feasible pair. If \(J\) denotes the original objective value, its new value is
\((J-\eta m_0)/(1+m_0)<J\). Therefore every relaxed optimizer has a diffuse, atom-free \(\gamma\).

The cost measure \(\mathsf S\) also has no atom at zero. More precisely, a fixed smooth bump supported in \(|\theta|\le2\varepsilon\), equal to one on \(|\theta|\le\varepsilon\), satisfies

\[
\|\Lambda(q\psi_\varepsilon)\|_\infty\le C_\psi\varepsilon.
\]

The estimate follows from \(q(\theta)=O(\theta^2)\), splitting the singular integral (19) at distance \(\varepsilon\). Thus

\[
\mathsf S(\{|\theta|\le\varepsilon\})
\le C_\psi[1+\gamma(\mathbb T)]\,\varepsilon.
\tag{21}
\]

This bound is uniform on bounded-cost families. The compact relaxation therefore does not hide a positive atom of dual angular cost at the normalization point. These conclusions do not exclude a singular continuous component of \(\gamma\), and they do not prove smoothness or an interval structure for the contact sets.

## An exact high-degree variation

Even the idealized problem has a genuinely infinite-degree feature: the baseline \(K_0\) is not optimal for any finite \(\eta>0\) once the degree is unrestricted.

Let

\[
\Phi_D(\theta-\pi)
=1+2\sum_{n=1}^D
\left(1-\frac n{D+1}\right)(-1)^n\cos n\theta
\ge0
\]

be the Fejér kernel centered at \(\pi\), normalized to have mean one. Set

\[
g=\varepsilon\Phi_D(\theta-\pi),\qquad M=\varepsilon,
\]

\[
\alpha_n=-2\varepsilon n
\left(1-\frac n{D+1}\right)(-1)^n.
\tag{22}
\]

The cap is exact, and for every fixed \(D\), sufficiently small \(\varepsilon>0\) makes \(S=1+q\Lambda f\) strictly positive. The objective is exactly

\[
\mathfrak c+\eta M
=1+\varepsilon(\eta-H_D),
\]

\[
H_D=4\sum_{n=1}^D
\frac{n(1-n/(D+1))}{4n^2-1}.
\tag{23}
\]

Since \(H_D\to\infty\), some degree has \(H_D>\eta\), proving a strict improvement over the baseline. For example, the terms with \(n\le D/2\) already dominate a positive constant times the harmonic sum, so no asymptotic summation is needed.

This is consistent with the atom-exclusion result: as \(D\) grows, positivity of \(S\) can force the allowed \(\varepsilon\) to shrink. The argument does not produce an admissible finite-mass atom of \(\gamma\) at \(\pi\).

## Full modular scope

The exact finite-weight pricing theorem in [angular-variational.md](angular-variational.md) retains the complete modular functions. Its conservative global penalty has the form

\[
M+\epsilon(\alpha),\qquad
\epsilon(\alpha)=\sum_{n=1}^D e_n|\alpha_n|,
\quad e_n\ge0,
\tag{24}
\]

where the \(e_n\) bound the discriminant and the full univalent-map correction. The corresponding variational objective is

\[
\mathfrak c(\alpha)+\eta[M+\epsilon(\alpha)].
\tag{25}
\]

The positivity constraints, compactness of each finite-degree problem, and contact separation (6) remain exact. The coefficient stationarity equations (10) acquire the additional term

\[
d_n+\eta e_n s_n
=\int q\cos n\theta\,d\sigma
-\frac1n\int\cos n\theta\,d\tau,
\]

\[
s_n=\operatorname{sign}\alpha_n
\quad(\alpha_n\ne0),\qquad
s_n\in[-1,1]\quad(\alpha_n=0).
\tag{26}
\]

This is the subgradient condition for the proven modular seminorm. Together with positivity, (12), and \(\tau(\mathbb T)=\eta\), it certifies the finite-degree modular tradeoff.

The high-degree gain in (23) does not automatically survive the penalty (24). Likewise, existence for the idealized relaxation (17) does not prove existence or sharpness of an infinite-degree full modular certificate. What carries over without approximation is the coupled positivity geometry and the finite variational certificate. A sharp continuation would need either an exact modular boundary operator with suitable compactness, or a controlled approximation theorem preserving both obstacles and the complete pricing error.
