# Exact elliptic coefficient basis

Date: 11 September 2026. Status: the coordinate map, coefficient formula, finite-order equivalence, vacuum factorization, and parity averaging were independently checked by a second agent. This note supplies the exact local modular subspace for the proposed derivative-order-\(O(c)\) search. It does not provide a positive certificate or settle Conjecture C.

## Coordinate

Use the [authoritative character convention](../input/source/notes/conjectures/conjectures.tex):

$$
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad J=h-\bar h,
$$

$$
F(\tau,\bar\tau)=\sqrt{\operatorname{Im}\tau}\,|\eta(\tau)|^2Z(\tau,\bar\tau).
$$

Put

$$
\rho=x_0+iy_0=-\frac12+i\frac{\sqrt3}{2},\qquad
\beta=2\pi y_0=\sqrt3\pi,
$$

$$
w=\frac{\tau-\rho}{\tau-\bar\rho},\qquad
z=\frac{\bar\tau-\bar\rho}{\bar\tau-\rho}.
$$

On the physical upper half-plane, \(z=\bar w\). Locally they may be treated as independent complex variables. The inverse formulas are

$$
\tau=x_0+iy_0\frac{1+w}{1-w},\qquad
\bar\tau=x_0-iy_0\frac{1+z}{1-z}.
$$

Consequently

$$
y=\frac{\tau-\bar\tau}{2i}
=y_0\frac{1-wz}{(1-w)(1-z)},
$$

$$
x=\frac{\tau+\bar\tau}{2}
=x_0+iy_0\left(\frac{w}{1-w}-\frac{z}{1-z}\right).
$$

For \(\omega=e^{2\pi i/3}\), the stabilizer \(ST:\tau\mapsto-1/(\tau+1)\) acts exactly by

$$
(w,z)\longmapsto(\omega^2w,\omega z).
$$

The phase can be checked from \((ST)'(\rho)=(\rho+1)^{-2}=\omega^2\); the disk coordinate conjugates a Möbius transformation fixing \(\rho,\bar\rho\) to that rotation.

## Invariant multiplier

Define the analytic germ

$$
H(w,z)=(1-wz)^{-1/2}F(\tau(w),\bar\tau(z)),
$$

using the branch equal to one at the origin. Since \(wz\) is rotation invariant, modular invariance implies

$$
H(w,z)=H(\omega^2w,\omega z).
$$

If

$$
C_{pq}[F]=[w^pz^q]H
=\left.\frac{1}{p!\,q!}\partial_w^p\partial_z^qH\right|_{w=z=0},
$$

then

$$
\boxed{C_{pq}[F]=0
\quad\text{whenever}\quad p-q\not\equiv0\pmod3.}
\tag{1}
$$

These are exactly the linear constraints imposed by the local stabilizer. A rotation-invariant analytic germ can have arbitrary coefficients in the other residue class.

This is also an exact statement at a finite total-order cutoff. The multiplier has constant term one and contains only powers \((wz)^n\), so

$$
C_{pq}[F]=
\sum_{n=0}^{\min(p,q)}
\frac{\binom{2n}{n}}{4^n}
[w^{p-n}z^{q-n}]F.
$$

This transformation is triangular, invertible, preserves \(p-q\), and never increases total order. Thus through total order \(N\), (1) spans the same local constraints as differentiating the original invariant \(F\) through order \(N\). Multiplying by the invariant factor has not introduced a new assumption or an infinite-order approximation.

Thermal convergence and \(|J|<\Delta\) justify every finite coefficient extraction term by term. A small complex neighborhood of \(w=z=0\) has both chiral damping rates positive; a polynomial from finitely many derivatives is dominated by the thermal sum at a smaller positive damping rate.

## Primary coefficient

For the reduced primary kernel,

$$
K_{E,J}(x,y)=\sqrt y\,e^{-2\pi yE}e^{2\pi ixJ},
$$

direct substitution gives

$$
\begin{aligned}
(1-wz)^{-1/2}K_{E,J}
={}&\sqrt{y_0}(-1)^Je^{-\beta E}\\
&\times(1-w)^{-1/2}
\exp\!\left[-\frac{\beta(E+J)w}{1-w}\right]\\
&\times(1-z)^{-1/2}
\exp\!\left[-\frac{\beta(E-J)z}{1-z}\right].
\end{aligned}
$$

The integer-spin phase is \(e^{2\pi ix_0J}=e^{-i\pi J}=(-1)^J\). Using the generating function

$$
(1-t)^{-1/2}\exp\!\left(-\frac{ut}{1-t}\right)
=\sum_{n=0}^{\infty}L_n^{(-1/2)}(u)t^n,
$$

define

$$
B_{pq}(E,J)=
L_p^{(-1/2)}\bigl(\beta(E+J)\bigr)
L_q^{(-1/2)}\bigl(\beta(E-J)\bigr).
$$

Then the exact coefficient action is

$$
\boxed{
C_{pq}[K_{E,J}]
=\sqrt{y_0}(-1)^Je^{-\beta E}B_{pq}(E,J).
}
\tag{2}
$$

The two arguments involve \(\beta\), not \(2\beta\). Equivalently, they are \(2\beta(h-a/2)\) and \(2\beta(\bar h-a/2)\). A raw derivative \(\partial_w^p\partial_z^qH|_0\) has \(p!q!\) times the action in (2). This distinction matters at derivative order comparable to \(c\).

For each finite \(N\), the products \(B_{pq}\) with \(p+q\le N\) form a basis of bivariate polynomials of total degree at most \(N\): their leading monomials in the independent variables \(\beta(E+J),\beta(E-J)\) are nonzero multiples of \(U^pV^q\). Therefore the restriction \(p-q\not\equiv0\pmod3\) specifies an exact proper polynomial subspace, not merely a maximal-degree condition.

## Vacuum factorization

Let \(r=e^{-\beta}\) and define the one-index vacuum vector

$$
v_n=
L_n^{(-1/2)}(-\beta a)
+rL_n^{(-1/2)}\bigl(\beta(2-a)\bigr).
$$

The vacuum is

$$
K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0},
$$

where the first kernel label is \(E\). Applying (2), the two odd-spin phases cancel the two subtraction signs. Hence

$$
\begin{aligned}
C_{pq}[F_{\rm vac}]
={}&\sqrt{y_0}e^{\beta a}
\bigl[B_{pq}(-a,0)\\
&\quad+rB_{pq}(1-a,1)+rB_{pq}(1-a,-1)
+r^2B_{pq}(2-a,0)\bigr]\\
={}&\boxed{\sqrt{y_0}e^{\beta a}v_pv_q.}
\end{aligned}
\tag{3}
$$

The factorization follows because the four terms evaluate the two chiral Laguerre arguments at all pairs from \(\{-\beta a,\beta(2-a)\}\). It provides an exact check on the vacuum row of a numerical search.

After dividing a crossing equation by the common positive factor \(\sqrt{y_0}e^{\beta a}\), its normalization is

$$
\boxed{
v_pv_q+
\sum_\alpha d_\alpha(-1)^{J_\alpha}e^{-\beta\Delta_\alpha}
B_{pq}(E_\alpha,J_\alpha)=0
}
\tag{4}
$$

for every forbidden pair. In particular, no extra factor \(e^{-\beta a}\), factorial, or minus sign belongs in the vacuum row when primary weights are \(e^{-\beta\Delta}\) as in (4).

## Real symmetric basis

All coefficients in (2) are real for real \(E,J,c\) and integer \(J\). This does not assert that a spectrum without parity symmetry has a real partition function at a general angular potential.

Since \(B_{pq}(E,-J)=B_{qp}(E,J)\), define for \(p>q\)

$$
S_{pq}=\frac{B_{pq}+B_{qp}}2,\qquad
A_{pq}=\frac{B_{pq}-B_{qp}}2.
$$

These polynomials are respectively even and odd in \(J\). Their coefficient operators use the same half-sum and half-difference. If \(p-q\not\equiv0\pmod3\), both are valid real modular constraints without any assumption about spectral parity. The symmetric vacuum value is \(v_pv_q\); the antisymmetric vacuum value is zero.

For a universal linear certificate whose primary action is nonnegative for every integer spin and every allowed dimension, averaging its action under \(J\mapsto-J\) preserves that positivity and its vacuum value. It preserves total order and the allowed coefficient subspace. Therefore one may restrict the elliptic part of such a certificate to

$$
\boxed{
\operatorname{span}_{\mathbb R}
\{S_{pq}:p>q\ge0,\ p+q\le N,\ p-q\not\equiv0\pmod3\}.
}
\tag{5}
$$

This averages a functional, not a spectrum. It does not halve integer multiplicities or assume that each admissible partition function is parity invariant. A spin-independent thermal evaluation component is unchanged by the averaging.

The number of symmetric basis elements is

$$
\sum_{\substack{1\le d\le N\\3\nmid d}}
\left(\left\lfloor\frac{N-d}{2}\right\rfloor+1\right).
$$

The antisymmetric constraints remain relevant to other questions, including reconstruction of a spectrum without parity.

## Low-order check

Put \(X=\beta E,\ Y=\beta J\), and omit the superscript \((-1/2)\) temporarily. The first polynomials are

$$
L_0(u)=1,\qquad L_1(u)=\frac12-u,\qquad
L_2(u)=\frac12u^2-\frac32u+\frac38.
$$

They give

$$
S_{10}=\frac12-X,\qquad A_{10}=-Y,
$$

$$
S_{20}=\frac12(X^2+Y^2)-\frac32X+\frac38,\qquad
A_{20}=XY-\frac32Y.
$$

Set \(b=1/(2\beta)\). The exact combinations

$$
S_{10}=-\beta(E-b),
$$

$$
2(S_{20}-S_{10})
=\beta^2\bigl[(E-b)^2+J^2-2b^2\bigr],
$$

$$
A_{20}-A_{10}=\beta^2J(E-b)
$$

recover the first derivative, isotropic-Hessian, and mixed-derivative constraints in [the angular derivation](analytic-route.md#exact-elliptic-identity). The remaining equation is \(A_{10}=0\) after summing vacuum and primaries.

For an additional vacuum check, if

$$
A=(a+b)(1+r)^2-2r(1+r),
$$

$$
B=(1+r)^2\bigl[(a+b)^2-2b^2\bigr]
-4r(1+r)(a+b-1),
$$

then

$$
v_0v_1=\beta A,\qquad
2v_0(v_2-v_1)=\beta^2B.
$$

These fix both the sign and normalization of the first two even constraints.

## Recurrence and search scope

The exact recurrence is

$$
(n+1)L_{n+1}^{(-1/2)}(u)
=\left(2n+\frac12-u\right)L_n^{(-1/2)}(u)
-\left(n-\frac12\right)L_{n-1}^{(-1/2)}(u),
$$

with \(L_0=1\), \(L_1=1/2-u\). Equivalently,

$$
L_n^{(-1/2)}(u)=
\sum_{k=0}^n
\binom{n-\tfrac12}{n-k}\frac{(-u)^k}{k!}.
$$

Either form permits exact rational checks before floating-point evaluation. A numerical implementation can rescale each basis element by a nonzero real constant, provided its primary and vacuum rows use the same scaling. The coefficient convention (2) already removes factorial growth associated with raw derivatives; it does not guarantee numerical conditioning when order and central charge grow together.

The basis alone does not evade the [finite-derivative positivity obstruction](analytic-route.md#finite-derivative-positivity-obstruction). Derivatives at \(\rho\), including order \(O(c)\), still cannot supply a nonzero universally primary-positive contribution when combined only with finitely many derivatives at \(i\). The proposed \(O(c)\) experiment instead adds a thermal evaluation at a lower height, as specified in [the mixed evaluation route](mixed-evaluation-route.md). It must enforce the complete integer-spin and dimension tail; sampled positivity is only exploratory evidence.
