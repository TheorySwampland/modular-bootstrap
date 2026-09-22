# Central route B: an explicit uniform arithmetic constant from the scalar mean

Date: 13 September 2026, second research round.

**Result of this route.** In the canonical normalization of the imported
review, the estimates below prove

\[
\boxed{\|\mathcal P_{1,1}(\cdot;1/2)-2\Theta\|_\infty\le26300,}
\tag{B1}
\]

and hence, by the finite signed Selberg identity,

\[
\boxed{|Z_{j,J}(1/2)|\le172947960\sqrt{|jJ|}\,
\sigma_{-1}(\gcd(|j|,|J|)),\qquad jJ\ne0.}
\tag{B2}
\]

These are deliberately loose bounds. They use the **known scalar horocycle
mean** to control the threshold contribution, rather than invert the
Laplacian on unrestricted `L2` or compute an Eisenstein projection. The
proof does not require individual Maass data or completeness of a numerical
spectral list. It does **not** give arbitrary-precision values of the central
coefficients, a general threshold inverse, numerical construction
parameters, or a counterexample.

The new analytic steps are proved in this note. `src/central_b_bounds.py`
checks their rational constant margins and writes
`certificates/central-b-bound.json`. That finite arithmetic certificate is
to be read together with the proof, not as a standalone formal verification
of the infinite-dimensional lemmas.

## 1. Canonical inputs and normalization

Let `F` be the standard modular fundamental domain, let
`y0=sqrt(3)/2`, and use

\[
d\mu=dx\,dy/y^2,\qquad
\Delta=-y^2(\partial_x^2+\partial_y^2),\qquad
G=\mathcal P_{1,1}(\cdot;1/2)-2\Theta.
\]

The Poincare seed is `y^s exp(-2 pi y+2 pi i x)`. For `Re(s)>1`,
its ordinary Poincare sum and all identities used below converge. Continuing
the same identity as in the pinned canonical convention gives

\[
(\Delta-1/4)G=H,
\quad H=2\pi\mathcal P_{1,1}(\cdot;3/2)
             -2(\Delta-1/4)\Theta.
\tag{B3}
\]

The sign in (B3) is positive: direct differentiation gives
`Delta(y^s exp(-2 pi y+2 pi i x))=s(1-s)seed+4 pi s y seed`.
The ordinary `s=3/2` series and theta Gaussian sums give an explicitly
computable source. The canonical scalar threshold of `P_(1,1)` is
`2 sqrt(y)`, and its scalar positive-energy numerator is `Q_(0,1)(e,1)`.
Its scalar kernel satisfies `|Q_(0,1)(e,1)|<=130 e`.

The imported review proves, **before** using a joint arithmetic constant,
that `G` is smooth, modular, and bounded. Its argument first uses a fixed
height to obtain ordinary Fourier-Laplace convergence, then subtracts the
scalar cusp term. Only the qualitative statement `||G||_infinity<infinity`
is used in cutoff justifications below; its unspecified size is never used
in a numerical estimate. Thus the proof does not assume (B1) or (B2).

The primary normalization source is
[Keller--Maloney, Sections 3--4 and Appendices A--B](https://arxiv.org/html/1407.6008v1).
The delicate distinction between an analytically continued zeta function
and a naive denominator or spectral sum is also emphasized by
[Kiral's opposite-sign paper](https://arxiv.org/abs/1504.01860).
No formula from Kiral's spectral continuation is needed in this route.
The proofs below use the pinned scalar normalization and the positive-sign
identity (B3), not a threshold spectral expansion.

## 2. Exact mean and a numerical threshold budget

Write

\[
g_0(y)=\int_{-1/2}^{1/2}G(x+iy)\,dx.
\]

The theta zero-spin pairs have `mn=0`, so its scalar coefficient is
`sqrt(y)[1+4 sum_(n>=1) exp(-pi n^2 y)]`. Therefore the entire scalar mean
after the cusp terms cancel is

\[
g_0(y)=\sqrt y\int_0^\infty Q_{0,1}(e,1)e^{-2\pi ye}\frac{de}{e}
       -8\sqrt y\sum_{n\ge1}e^{-\pi n^2y}.
\tag{B4}
\]

In particular, the threshold atom, ordinary scalar density, and theta axis
atoms are all accounted for separately. There is no additional reduced
modular constant in the canonical `P_(1,1)` used here.

The scalar-kernel bound and `pi>3` imply the first term in (B4) has absolute
value less than `22/sqrt(y)`. For `y>=y0>3/4`, each function
`y exp(-pi n^2 y)` decreases, and

\[
y\sum_{n\ge1}e^{-\pi n^2y}
\le\frac34\sum_{n\ge1}e^{-9n/4}
<\frac34\sum_{n\ge1}4^{-n}=\frac14.
\]

We used only `n^2>=n`, `pi>3`, and `e>2`. Hence

\[
|g_0(y)|\le\frac{24}{\sqrt y},\qquad
Q:=\int_{y_0}^{\infty}|g_0(y)|^2\frac{dy}{y^2}
\le\frac{24^2}{2y_0^2}=384<400.
\tag{B5}
\]

This is the explicit input that replaces a spectral projection at the
continuous threshold.

## 3. Strip energy controls the full function with its known mean

For a smooth modular function `f` of finite Dirichlet energy, set

\[
\mathcal E(f)=\int_F(|f_x|^2+|f_y|^2)\,dx\,dy,
\quad f_0(y)=\int_{-1/2}^{1/2}f(x+iy)dx.
\]

Consider the full strip `S={|x|<=1/2,y>=y0}`. Its part outside `F` is
inside the unit circle and maps injectively into `F` under `z -> -1/z`.
Indeed, the transformed modulus is at least one, and
`|Re(-1/z)|<=1/2` follows from `2|x|<=x^2+y^2` on this strip. The Dirichlet
integral is conformally invariant in two dimensions. Consequently

\[
\int_S|\nabla f|^2\,dx\,dy\le2\mathcal E(f).
\tag{B6}
\]

The period-one Fourier Poincare inequality gives, at each height,
`int |f-f_0|^2 dx <= (4 pi^2)^-1 int |f_x|^2 dx`. Since
`1/y^2<=1/y0^2=4/3`, integration yields

\[
\|f\|_{L^2(F)}^2
\le\frac{2}{3\pi^2}\mathcal E(f)
   +\int_{y_0}^{\infty}|f_0(y)|^2\frac{dy}{y^2}.
\tag{B7}
\]

Equation (B7) includes the constant and continuous parts. For functions
whose full horocycle mean vanishes it recovers the familiar elementary
cuspidal gap `3 pi^2/2`, but no cusp-space projection is required here.

To apply it to `G`, boundedness of `G` and the source bound established next
give `G,H in L2(F)`. Smooth cusp cutoffs `chi_T`, equal to one below `T`
and zero above `2T`, have uniformly bounded hyperbolic gradient. Multiply
(B3) by `chi_T^2 conjugate(G)` and integrate by parts. Young's inequality
bounds the cutoff cross term and proves finite total Dirichlet energy;
the cutoff error is bounded by a fixed multiple of
`int_(T<y<2T)|G|^2 dmu`, which tends to zero. After that energy bound,
Cauchy-Schwarz makes the remaining cross term tend to zero. Side-pairing
boundary terms cancel by modularity. Thus

\[
\mathcal E(G)-\tfrac14\|G\|_2^2
=\operatorname{Re}\langle H,G\rangle.
\tag{B8}
\]

Put `L=3 pi^2/2` and `N=||G||_2`. Combining (B5), (B7), and (B8) gives

\[
(L-1/4)N^2\le\|H\|_2N+LQ.
\tag{B9}
\]

This is not an inverse estimate on unrestricted `L2`: it contains the
separately bounded full horocycle mean. Therefore the unbounded continuous
multiplier `1/r^2` has not been hidden or discarded.

## 4. Entirely numerical bound for the ordinary PDE source

For `z=x+iy` in `F`, `y>=y0>3/4`. Dropping the coprimality restriction
and the decaying exponential in the nonidentity terms gives

\[
|\mathcal P_{1,1}(z;3/2)|
\le y^{3/2}e^{-2\pi y}
  +2\zeta(3)y^{-3/2}+2\zeta(2)y^{-1/2}<17.
\tag{B10}
\]

For completeness, for each `c>=1` the shifted denominator sum is bounded
by twice the maximum plus the integral of the even decreasing profile:

\[
\sum_{d\in\mathbb Z}
\frac{y^{3/2}}{((cx+d)^2+c^2y^2)^{3/2}}
\le2c^{-3}y^{-3/2}+2c^{-2}y^{-1/2}.
\]

The direct term in (B10) is less than one: it decreases for `y>=3/4`.
Both zeta values are less than two, and both inverse powers displayed in
(B10) are less than two. This proves `17` without any continued arithmetic
input.

For a theta pair let `q=m^2+n^2` and `p=mn`. Direct differentiation gives

\[
(\Delta-1/4)\left(\sqrt y e^{-\pi qy+2\pi ipx}\right)
=\left[\pi qy-\pi^2(m^2-n^2)^2y^2\right]
  \sqrt y e^{-\pi qy+2\pi ipx}.
\tag{B11}
\]

The origin contributes zero. For `q>=1` set `t=pi q y`. The absolute value
of (B11) is at most

\[
\frac{t^{3/2}+t^{5/2}}{\sqrt{\pi q}}e^{-t}
\le33e^{-t/2}\le33e^{-q}.
\]

Here `t^(3/2)<=1+t^2`, `t^(5/2)<=1+t^3`, and elementary maximization gives
`sup t^2 exp(-t/2)=16/e^2<4` and
`sup t^3 exp(-t/2)=216/e^3<27`. Thus the two moment factors sum to less
than `(1+4)+(1+27)=33`. Also `pi y/2>1`. Finally

\[
\sum_{(m,n)\ne(0,0)}e^{-(m^2+n^2)}
<\left(1+2\sum_{n\ge1}2^{-n}\right)^2-1=8.
\]

It follows that `||(Delta-1/4)Theta||_infinity<264`. As `2 pi<8`,

\[
\|H\|_\infty<8\cdot17+2\cdot264=664<700.
\tag{B12}
\]

All functions in (B12) are modular; the bound on `F` is global. Its area is
`pi/3<4/3`, so `||H||_2<1400`. In (B9), use `L-1/4>13`, `L<24`, and
`Q<400` to obtain

\[
13N^2<1400N+9600.
\]

The quadratic on the left minus the right is positive and increasing for
`N>=128` (its value at `128` is `24192`). Hence

\[
\boxed{\|G\|_2<128.}
\tag{B13}
\]

## 5. Explicit local Poisson estimate on the compact part

We give the constants rather than invoke an unspecified elliptic estimate.
Let `R={|x|<=1,3/4<=y<=3}`. Each modular orbit meets `R` with multiplicity
at most 12 relative to `F`, apart from measure-zero boundary identifications.
To verify this, write a point in `R` as `gamma w`, `w in F`.

* If the lower-left entry is zero, `gamma` is a translation by `-1,0,1`.
* Otherwise choose its sign so `c>=1`. The imaginary-part formula forces
  `c=1`, since `Im(gamma w)<=1/(c^2 Im(w))` and both relevant lower heights
  exceed `3/4`.
* In that case `(Re(w)+d)^2<=(4/3)Im(w)-Im(w)^2<=4/9`, so
  `d in {-1,0,1}`. Writing `gamma w=a-1/(w+d)` and using
  `|Re(1/(w+d))|<=1/(2 Im(w))<2/3` gives `a in {-1,0,1}`.

There are at most `3+3*3=12` possibilities. Hyperbolic measure is invariant,
and `y^2<=9` on `R`, so

\[
\|G\|_{L^2(R,dxdy)}^2\le108\|G\|_2^2,
\quad\|G\|_{L^2(R,dxdy)}<11N.
\tag{B14}
\]

For any `z in F` with `Im(z)<=2`, the Euclidean disk `D(z,r)`,
`r=1/16`, lies in `R`. On that disk, write

\[
-\Delta_{\rm Eucl}G=f=(G/4+H)/y^2.
\]

Since `y>=3/4`, `||f||_(L2(D))<=6N+4Kr`, where `K=700`; we used
(B14), `1/(4y^2)<1/2`, `1/y^2<2`, and `sqrt(pi)<2`.

The disk-average Poisson identity implies, for a smooth complex function,

\[
|G(z)|\le\frac{\|G\|_{L^2(D)}}{\sqrt\pi\,r}
 +\frac{r}{\sqrt{8\pi}}\|f\|_{L^2(D)}.
\tag{B15}
\]

One can check (B15) directly: the kernel of the disk-average identity is
`(2 pi)^-1[log(r/s)-1/2+s^2/(2r^2)]`, with `s` the radial distance. It is
nonnegative and bounded by `(2 pi)^-1 log(r/s)`, whose `L2(D)` norm is
`r/sqrt(8 pi)`. The average itself is bounded by Cauchy-Schwarz. Thus no
boundary trace or unknown local Sobolev constant is needed.

Using `pi>2`, (B14), and `r=1/16`, the right side of (B15) is at most

\[
176N+\frac{3r}{2}N+Kr^2\le200N+K<26300.
\tag{B16}
\]

This bounds the complete compact part, including neighborhoods of the
elliptic points, because the argument is performed on the smooth lift to
the upper half-plane.

## 6. Cusp comparison and the global supremum

For `n!=0`, let `g_n(y)` and `H_n(y)` be the period-one Fourier coefficients
of `G` and `H`. On `y>=1`, (B3) gives

\[
-g_n''(y)+q_n(y)g_n(y)=H_n(y)/y^2,
\quad q_n(y)=(2\pi n)^2-1/(4y^2)\ge25n^2.
\tag{B17}
\]

The boundary value at `y=1` is bounded by `B=26300` from (B16), and
`|H_n|<=K=700`. A positive supersolution is

\[
w_n(y)=B e^{-5|n|(y-1)}+\frac{K}{25n^2}.
\]

Indeed `(-d^2/dy^2+q_n)w_n>=K>=|H_n(y)|/y^2` and
`w_n(1)>=|g_n(1)|`. The scalar maximum principle applies to every rotated
real part of the possibly complex `g_n`. To justify the half-line boundary,
first work on `[1,T]` and add
`M_0 exp(-5|n|(T-y))`, where `M_0` is any finite qualitative bound for `G`.
It supplies the far boundary and is also a supersolution. Letting `T` tend
to infinity removes this term without using its unknown numerical size.
Thus

\[
|g_n(y)|\le B e^{-5|n|(y-1)}+\frac{K}{25n^2}.
\tag{B18}
\]

For `y>=2` the series of these bounds converges uniformly. Combined with
(B5), the complete Fourier series obeys

\[
|G(x+iy)|
\le24+\frac{2B}{e^5-1}+\frac{2K\zeta(2)}{25}
<24+\frac{2B}{31}+\frac{4K}{25}
=\frac{56816}{31}<B.
\tag{B19}
\]

Uniform convergence identifies this sum with the Fourier expansion of the
smooth periodic function. Equations (B16) and (B19) prove (B1) on `F`, and
modularity makes it global.

## 7. Conversion to a uniform central Kloosterman bound

This rechecks the previously conditional reduction
`C_Z=6561(M+60)` in `kernel-effectivity.md`.

Fix a nonzero integer `j`, put `k=|j|`, and evaluate its Fourier coefficient
at height `1/k`. The complete continued central contribution to `P_(1,1)`
is `2 Z_(j,1)(1/2) k^(-1/2) K_0(2 pi)`. The higher part is at most

\[
51\int_1^\infty\frac{\sqrt v e^{-2\pi v}}{\sqrt{v^2-1}}dv<51.
\]

The last integral is at most `exp(-2 pi)/sqrt(2)<1`: put `v=1+u` and
bound the square-root ratio by `u^(-1/2)`. The direct term has absolute
value at most one. The twice-theta coefficient is at most eight, using
`d(k)<=2 sqrt(k)` and the exact integer lattice pairs `mn=j`. Equation
(B1) therefore gives

\[
2|Z_{j,1}(1/2)|k^{-1/2}K_0(2\pi)\le26300+60.
\tag{B20}
\]

The positive integral representation of `K_0`, restricted to `[0,1/2]`,
gives `K_0(2 pi)>exp(-8)/2>1/13122`. Indeed
`cosh(1/2)<53/47<8/7`, `pi<22/7`, and `e<3`. It follows that

\[
|Z_{j,1}(1/2)|\le172947960\sqrt{|j|}.
\]

The exact finite signed Selberg identity is

\[
Z_{j,J}(1/2)=
\sum_{\ell\mid\gcd(|j|,|J|)}Z_{1,jJ/\ell^2}(1/2).
\]

Symmetry and the bound for both signs of `j` imply (B2). This step uses no
ordinary denominator truncation at `s=1/2`.

## 8. What has and has not been made effective

The numerical supremum and all-spin constant are new outputs of this
route. The threshold obstruction is handled by the explicitly computable
mean (B4), not by pretending the continuous spectrum has a positive gap.
The constant function is included in the mean budget as well; theta is not
assumed to be purely cuspidal or an eigenfunction.

The argument still uses the established canonical continuation, its
qualitative cusp boundedness, the exact scalar row, and the finite Selberg
identity. These are analytical inputs from the checked dependency closure,
not new numerically guessed assumptions. The right side of (B3), the scalar
mean, and every numerical constant are elementary or ordinarily convergent.

An arbitrary-precision central-value evaluator remains a separate task.
One possible use of (B7) is a residual theorem for an automorphic candidate
with a certified full horocycle mean: its error would obey the same
quadratic inequality with the residual norm and mean-error budget. Producing
such candidates with certified modular matching is additional work; this
note does not assert that a finite numerical PDE residual alone meets that
contract. The admissible-band inverse, anchor constants, finite-a
inequalities, integer quadrature on actual cells, and the final spectrum
also remain outside this route.

Replay the finite arithmetic checks with:

```text
python3 notes/research/conjecture-d/construction/src/central_b_bounds.py
```
