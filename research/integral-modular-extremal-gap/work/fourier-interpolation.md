# Fourier interpolation and a chiral arithmetic obstruction

Date: 2026-10-20.

The nonlinear square-root nodes used in Fourier interpolation do not provide an admissible spectrum for this problem. There is an exact obstruction stronger than the lattice obstruction in [exponential-spectrum.md](exponential-spectrum.md): the left or right conformal weights cannot all lie in the zero set of a nonzero finite exponential polynomial in that weight. In particular, neither chiral projection can be contained in a finite union of arithmetic progressions, even when the progressions have different real spacings.

This excludes the usual tensor square-root grids. Together with integer spin, it also excludes the usual arithmetic sequence of squared radial nodes. The proof uses only the convergent Gaussian partition function, its ordinary modular covariance, and the full vacuum character. It does not extend a Schwartz interpolation identity to a spectrum of exponential growth.

No new admissible seed or numerical improvement to the gap bracket is claimed.

## Interpolation input

Radchenko and Viazovska construct functions giving, for even Schwartz functions,

$$
f(x)=\sum_{n\geq0}a_n(x)f(\sqrt n)
     +\sum_{n\geq0}\widehat a_n(x)\widehat f(\sqrt n).
\tag{1}
$$

Their sample map has one compatibility condition, the ordinary Poisson relation on the square-indexed subsequence; arbitrary values of the two sample sequences cannot be assigned independently. These are Theorems 1 and 2 of [Fourier interpolation on the real line](https://www.numdam.org/item/10.1007/s10240-018-0101-z.pdf).

Stoller extends reconstruction to nonradial Schwartz functions using their restrictions, and those of their Fourier transforms, on all spheres of radius $\sqrt n$. The angular data are part of the theorem, rather than freely chosen atomic weights. See [Fourier interpolation from spheres](https://arxiv.org/abs/2002.11627).

Thus these constructions do preserve ordinary Fourier covariance. The remaining difficulty is to obtain one full polar vacuum and a positive discrete measure with integer spin and multiplicity. The following obstruction applies before positivity of the proposed interpolation coefficients needs to be tested.

## Two-variable Gaussian identity

Write

$$
a=\frac{c-1}{12}>0,\qquad
\xi=\frac a2,\qquad
v_a(z)=e^{-\pi iaz}(1-e^{2\pi iz}),
\qquad z\in\mathbb H.
\tag{2}
$$

The reduced partition function, with the two Dedekind eta factors removed from the Virasoro characters, is

$$
A(z,w)=v_a(z)v_a(w)
 +\sum_{\mathcal P}N_{h,\bar h}
   e^{2\pi i(h-\xi)z}
   e^{2\pi i(\bar h-\xi)w}.
\tag{3}
$$

For the admissible class in this unit, $h,\bar h\geq\xi>0$ for every nonvacuum primary. Thermal convergence gives local normal convergence of (3) on $\mathbb H^2$: the absolute value on a compact subset is bounded by a constant times a thermal sum at the smaller of the two imaginary parts.

On the physical slice $w=-\bar z$, modular invariance and the eta transformation give

$$
A(-1/z,-1/w)=(-iz)^{1/2}(-iw)^{1/2}A(z,w).
\tag{4}
$$

Both sides are holomorphic on $\mathbb H^2$. The physical slice is a maximally totally real uniqueness set, so (4) holds for independently varying $z,w\in\mathbb H$. Concretely, a local holomorphic power series vanishing at $(z_0+\zeta,-\bar z_0-\bar\zeta)$ has every coefficient zero.

Define operators on holomorphic functions of one variable by

$$
(\mathsf T_b f)(z)=f(z+b),\qquad
(\mathsf S f)(z)=(-iz)^{-1/2}f(-1/z),
\qquad b\in\mathbb R.
\tag{5}
$$

The square roots in (5) are the analytic branches positive on $z=iY$, $Y>0$. They give $\mathsf S^2=1$, and (4) says

$$
\mathsf S_L\mathsf S_R A=A.
\tag{6}
$$

No independent chiral modular invariance has been assumed.

The right vacuum is isolated by the limit

$$
\lim_{Y\to\infty}e^{-\pi aY}A(z,iY)=v_a(z).
\tag{7}
$$

Indeed, the normalized primary sum is

$$
\sum_{\mathcal P}N_{h,\bar h}
 e^{2\pi i(h-\xi)z}e^{-2\pi\bar hY},
\tag{8}
$$

which tends to zero by dominated convergence. A fixed $Y_0>0$ supplies an absolutely summable majorant. This argument would also work with merely $\bar h>0$ for every nonvacuum primary, provided the same convergence and character decomposition hold. Extra chiral primaries with $\bar h=0$ would change (7), which is why they cannot be silently included.

## Theorem

**Chiral exponential-polynomial obstruction.** Under (3), (4), thermal convergence, and $h,\bar h\geq a/2>0$ for nonvacuum primaries, there is no nonzero function

$$
p(u)=\sum_{\ell=1}^{M}d_\ell e^{2\pi i b_\ell u},
\qquad b_\ell\in\mathbb R,
\tag{9}
$$

that vanishes at the left conformal weight of every nonvacuum primary. The same statement holds for the right conformal weight.

**Proof.** Suppose such a $p$ exists. Multiplying it by $e^{2\pi iu}-1$ produces a nonzero exponential polynomial which also vanishes at $u=0$ and $u=1$. These are precisely the two left weights in the reduced vacuum character, including the null subtraction. After collecting equal frequencies and absorbing the fixed shift $\xi$ into the coefficients, write the resulting polynomial as

$$
\widetilde p(u)=
\sum_{j=1}^{m}c_j e^{2\pi i\beta_j(u-\xi)},
\qquad c_j\ne0,\qquad \beta_j\ne\beta_k\quad(j\ne k).
\tag{10}
$$

It vanishes on every left exponent in (3), including both vacuum terms. Termwise translation of the normally convergent series therefore gives

$$
\sum_j c_j\mathsf T_{\beta_j,L}A=0.
\tag{11}
$$

Conjugate (11) by $\mathsf S_L\mathsf S_R$ and use (6). Since operators acting in different variables commute,

$$
\sum_jc_j\mathsf U_{\beta_j,L}A=0,
\qquad
\mathsf U_b=\mathsf S\mathsf T_b\mathsf S.
\tag{12}
$$

Direct composition yields

$$
(\mathsf U_b f)(z)
=(1-bz)^{-1/2}f\!\left(\frac{z}{1-bz}\right).
\tag{13}
$$

Here the branch is determined by the composition in (12). An irrelevant constant phase may be retained instead of choosing an explicit branch. The Möbius map in (13) preserves $\mathbb H$ for every real $b$.

Taking the vacuum limit (7), separately in each of the finitely many terms in (12), gives the finite relation

$$
\sum_jc_j\mathsf U_{\beta_j}v_a=0.
\tag{14}
$$

A nonzero constant exponential polynomial cannot vanish at $u=0$, so at least one frequency $\beta_j=b$ is nonzero. Approach its boundary pole along

$$
z=\frac1b+iy,\qquad y\downarrow0.
\tag{15}
$$

Then

$$
1-bz=-iby,\qquad
\frac{z}{1-bz}
=-\frac1b+\frac{i}{b^2y}.
\tag{16}
$$

Consequently the modulus of its term is

$$
\left|(\mathsf U_b v_a)(1/b+iy)\right|
=(|b|y)^{-1/2}
  e^{\pi a/(b^2y)}
  \left|1-e^{-2\pi i/b}e^{-2\pi/(b^2y)}\right|,
\tag{17}
$$

which diverges exponentially because $a>0$. For every other frequency $\beta_k\ne b$, the denominator $1-\beta_kz$ tends to a nonzero number and the argument in (13) tends to a finite real number. Since $v_a$ is an entire function, all these other terms remain bounded. Thus they cannot cancel the nonzero coefficient of (17), contradicting (14). Interchanging the two variables proves the right-weight statement. $\square$

The proof does not require integral multiplicities. It does not require a tempered measure, Fourier inversion on arbitrary Schwartz functions, convergence of an interpolating basis against the spectrum, or a finite-dimensional chiral representation. The additional parabolic relation (12) was deduced from a hypothesized support annihilator, not added as an independent modular constraint.

## Arithmetic consequence

Suppose all left weights lie in

$$
\bigcup_{\ell=1}^{L}
\bigl(\alpha_\ell+r_\ell\mathbb Z\bigr),
\qquad r_\ell>0.
\tag{18}
$$

The nonzero exponential polynomial

$$
p(u)=\prod_{\ell=1}^{L}
\left(e^{2\pi i(u-\alpha_\ell)/r_\ell}-1\right)
\tag{19}
$$

vanishes on this union. The theorem therefore excludes (18). Neither rationality nor a common spacing of the progressions is needed.

In particular, for every fixed $r>0$, the set of residues $h\bmod r$ must be infinite. The same holds for $\bar h\bmod r$. Rational conformal weights with unbounded denominators are not excluded by this statement.

For the momentum normalization

$$
x_1^2=2h-a,\qquad x_2^2=2\bar h-a,
\qquad
E=\frac{x_1^2+x_2^2}{2},\qquad
J=\frac{x_1^2-x_2^2}{2},
\tag{20}
$$

the consequences for candidate interpolation supports are:

* A tensor grid with $x_1^2$ in a finite union of arithmetic progressions is impossible, regardless of the second coordinate. This includes standard, rescaled, and finitely shifted square-root grids.
* If $x_1^2+x_2^2\in\mathbb Z_{\geq0}$ and $J\in\mathbb Z$, then

    $$
    h=\frac a2+\frac{x_1^2+x_2^2}{4}+\frac J2
      \in\frac a2+\frac14\mathbb Z.
    \tag{21}
    $$

    Thus the standard radial spheres of radius $\sqrt n$ cannot support an admissible integer-spin spectrum.
* The same radial conclusion holds for finitely many shifted arithmetic sequences of squared radii when their spacings are rational in the normalization (20). An irrational common radial spacing need not make the chiral projection a finite union of arithmetic progressions and is not excluded by this argument.

This is a quadratic-phase support obstruction in momentum space. It differs from the finite linear-phase and polynomial annihilator theorem in [exponential-spectrum.md](exponential-spectrum.md). In particular, a square-root grid need not lie in a finite union of affine momentum lattices.

## Perturbed node interface

Perturbation theorems show that Fourier interpolation or uniqueness can survive sufficiently small changes of the nodes. Relevant primary sources are [Ramos–Sousa, Perturbed interpolation formulae and applications](https://arxiv.org/abs/2005.10337), [Ramos–Stoller, Perturbed Fourier uniqueness and interpolation results in higher dimensions](https://arxiv.org/abs/2103.12015), and [Cassese–Ramos, On the regularity of Fourier interpolation formulas](https://arxiv.org/abs/2503.15733). These statements concern function spaces and reconstruction; none supplies positive integral spectral coefficients with the vacuum (2).

For a shared tensor node set of the form

$$
x_n^2=n+\delta_n,\qquad |\delta_n|<\frac14,
\tag{22}
$$

a pair of nodes $(x_m,x_n)$ has integer spin only if

$$
m-n+\delta_m-\delta_n\in2\mathbb Z.
\tag{23}
$$

Since $|\delta_m-\delta_n|<1/2$, equation (23) forces

$$
\delta_m=\delta_n,\qquad m\equiv n\pmod2.
\tag{24}
$$

Consequently independent generic perturbations of the two tensor coordinates do not preserve the allowed spin set. With a shared injective sequence $\delta_n$, only diagonal pairs remain and every primary has $J=0$. That support is already ruled out by the polynomial momentum-annihilator theorem in [exponential-spectrum.md](exponential-spectrum.md). If the sequence takes only finitely many values, the arithmetic theorem above applies instead.

Infinitely many repeated perturbation values, or a genuinely nonfactorized perturbation of the radial nodes and angular support, escape these two elementary conclusions. They still need an ordinary Fourier-covariant measure, convergence on the imaginary vacuum evaluations, nonnegative integer coefficients, and exact integer spin. A Schwartz interpolation theorem alone does not establish those properties.

## Remaining construction problem

The standard square-root interpolation support has now been excluded using the physical Gaussian identity itself. The open branch is an irregular support with infinitely many chiral residues, coupled across the two coordinates so that $J\in\mathbb Z$ exactly. Such a support is not ruled out by this note or by the earlier finite momentum-annihilator theorem.

The sharp missing interface is a two-variable interpolation or eigenmeasure construction on that integer-spin set, with analytic control strong enough to include the full imaginary vacuum source and with a mechanism enforcing positive integral coefficients. No source inspected in this continuation provides that interface.
