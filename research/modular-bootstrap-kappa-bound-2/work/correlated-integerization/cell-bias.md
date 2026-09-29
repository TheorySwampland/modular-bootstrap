# A fixed cell's residual survives finite moment improvement

Increasing the order of a local quadrature can make its first crossing error much smaller. For quadratures whose thermal error has one sign, it cannot make that error homogeneous modular. A single nontrivial cell leaves a polynomial hot-temperature defect; a homogeneous positive-gap difference must instead be exponentially flat. This statement concerns the **actual error of the rounding rule**, independently of an inverse norm.

The result applies to every exact positive real modular seed satisfying the stated convergence and gap assumptions. It does not assume such a seed has already been constructed for the physical vacuum throughout a κ interval.

## Thermal requirement

Let \(\mu\) be a positive pure integer-spin real measure with gap at least \(b>0\), thermal convergence for every \(t>0\), and the prescribed vacuum crossing. Let \(\nu\) be a rounded positive measure with the same vacuum and gap lower bound. Write

\[
D(t)=P_\mu(t)-P_\nu(t),\qquad
P_\mu(t)=\int e^{-2\pi tE}\,d\mu.
\tag{1}
\]

If \(\nu\) also obeys exact thermal crossing, their difference is homogeneous and

\[
D(t)=t^{-1}D(1/t).
\tag{2}
\]

If \(0\le D(t)\le P_\mu(t)\) for all \(t>0\), then for any fixed \(s>0\),

\[
0\le D(t)\le t^{-1}P_\mu(s)
e^{-2\pi b(1/t-s)}
\qquad(0<t\le1/s).
\tag{3}
\]

Thus a positive thermal rounding deficit must be exponentially flat at zero to preserve modularity. Positivity of \(D\) alone is not a contradiction: a nonzero homogeneous difference can have that property. The following nonzero polynomial lower bound supplies the additional information.

## One cell forces a polynomial term

Partition the seed into positive bounded cells \(\mu_C\), each at one fixed spin, plus any protected integer prefix. Replace each cell by a positive quadrature \(Q_C\) supported in the same bounded energy interval. Assume

\[
\int e^{-2\pi tE}\,d\mu_C
-\int e^{-2\pi tE}\,dQ_C\ge0
\qquad(t>0)
\tag{4}
\]

for every cell. A discarded positive remainder also has the correct sign and only increases the full deficit. Suppose the actual chosen \(Q_C\) for at least one nontrivial cell is an \(r\)-node quadrature exact through polynomial degree \(2r-1\), with distinct nodes \(x_1,\ldots,x_r\). Set

\[
u_C=\sup\operatorname{supp}\mu_C,
\qquad p_C(E)=\prod_{j=1}^r(E-x_j),
\qquad \Gamma_C=\int p_C(E)^2\,d\mu_C>0.
\tag{5}
\]

Then

\[
\boxed{
D(t)\ge { (2\pi t)^{2r}\over(2r)!}
e^{-2\pi t u_C}\Gamma_C.
}
\tag{6}
\]

To prove it, Hermite-interpolate \(f(E)=e^{-2\pi tE}\) at the \(r\) nodes, matching values and first derivatives. The interpolant \(H_f\) has degree at most \(2r-1\), and

\[
f(E)-H_f(E)
={f^{(2r)}(\xi_E)\over(2r)!}p_C(E)^2
\ge{(2\pi t)^{2r}e^{-2\pi t u_C}\over(2r)!}p_C(E)^2.
\]

Exactness gives \(\int H_f\,d\mu_C=\int H_f\,dQ_C=\int f\,dQ_C\). Integrate the inequality and use (4) for all other cells. This also proves (4) for every cell of this Gaussian type. The weights need not be integer for the error argument; whenever they are integer, it applies to actual integer rounding.

Equations (3) and (6) are incompatible as \(t\downarrow0\). Therefore no nontrivial sum of these sign-definite finite-order cell quadratures preserves exact thermal crossing. Full crossing is consequently impossible as well.

## Actual residual bound

The rounded full residual on the imaginary axis, with the seed residual subtracted, is

\[
R_{a,\nu}(iY)
=-\sqrt Y\,D(Y)+Y^{-1/2}D(1/Y).
\]

For \(Y\ge s\), (6) gives the explicit lower bound

\[
\boxed{
R_{a,\nu}(iY)
\ge { (2\pi)^{2r}\Gamma_C\over(2r)!}
e^{-2\pi u_C/Y}Y^{-2r-1/2}
-P_\mu(s)e^{2\pi bs}\sqrt Y\,e^{-2\pi bY}.
}
\tag{7}
\]

The right side is positive for every sufficiently large \(Y\). This diagnoses the rounded residual itself. It is not a theorem that an allowed signed correction cannot cancel it, and the temperature \(1/Y\) may lie below the single cap used in the local criterion. In particular, (7) must not be converted into a one-cap lower bound on the cost of an arbitrary distant-tail correction.

## Two integer examples

For a unit-mass cell rounded to its energy barycenter \(m_C\), take \(r=1\). Then \(\Gamma_C=\int(E-m_C)^2d\mu_C\), and the hot floor is quadratic. Jensen's inequality supplies (4) in every cell. Thus the [barycenter rule](../analytic-integerization/rounding.md), while preserving every thermal cap and exploiting second-order moment cancellation, always leaves a nonzero crossing residual unless every cell was already a point mass and no remainder was discarded. If a remainder alone is nonzero, its thermal transform is bounded below by the mass of some bounded positive piece as \(t\downarrow0\), which contradicts (3) even more directly.

A uniform cell of total mass two on \([m-h/2,m+h/2]\) has an integer two-node rule

\[
Q_C=\delta_{m-h/(2\sqrt3)}+\delta_{m+h/(2\sqrt3)}.
\tag{8}
\]

It matches polynomial moments through degree three. Direct integration gives

\[
\Gamma_C={h^4\over90},\qquad
\int e^{-2\pi tE}\,d\mu_C-\int e^{-2\pi tE}\,dQ_C
\ge { (2\pi t)^4h^4\over2160}e^{-2\pi t(m+h/2)}.
\tag{9}
\]

For a constant density \(D_0\), this cell has \(h=2/D_0\). Its leading error is of order \(D_0^{-4}\), versus order \(D_0^{-2}\) for a unit barycenter cell. Large Cardy-scale density can make this an enormous finite improvement. At each fixed finite density, however, (9) still produces the \(Y^{-9/2}\) term in (7), so the improvement does not yield exact crossing.

The same point holds for every fixed finite moment order with a one-signed remainder. Increasing the order changes the power and coefficient; it does not change the necessary exponential flatness. A successful crossing-only correction must permit signed changes that cancel these hot coefficients, and it must control the new errors introduced by that correction.

## All-accuracy qualification

There is a sharper failure for a sequence that retains one fixed nontrivial cell quadrature while all remaining operations continue to underestimate every primary thermal transform. Such a sequence has common caps \(P_{\nu_n}(t)\le P_\mu(t)\) at every positive temperature, and retains the same lower bound (6). If its crossing residuals vanished on a nonempty local patch, compactness and analytic continuation would give a homogeneous limit satisfying (2). Thermal convergence then passes (6) to that limit, contradicting (3).

This does **not** exclude algorithms that revise the low cells, use signed or correlated rounding errors, or permit primary-transform drift through a homogeneous direction. For those routes, the finite [rounding-zonotope certificate](README.md) demonstrates that the actual residual geometry can be substantially more favorable than an arbitrary output-ball estimate. It supplies no uniform bound through unbounded observation depth.
