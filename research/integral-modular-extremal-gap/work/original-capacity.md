# Original-charge capacity obstruction

Two concrete approaches to removing the entire canonical prefix fail for separate reasons. First, optimizing the shaped repair cutoff cannot make the available absolute-column estimate fit the original spectrum's boundary reserve. The exact all-spin optimization below quantifies the missing exponential improvement, including the constrained case where a nonscalar source is worst. Second, a proposed integer surgery that preserves sufficiently many original tail-cell moments cannot delete a nonempty low prefix at all.

The first statement is an obstruction to a particular **estimate**, not a lower bound on the actual inverse or signed correction. The second is an obstruction to an actual **moment-preserving surgery**. Neither excludes a completion with useful signed cancellations and persistent moment defects. No established gap bound changes.

The [complete shaped inverse](shaped-inverse.md), [canonical tail](quantitative-lower.md), [coupled integer tail](coupled-integer-tail.md), and [central-spin packet](central-packet.md) are accepted inputs. Every repair column below includes the inverse response and the direct threshold anchor.

## Canonical prefix

Put \(a=(c-1)/12\), fix

$$
\frac18<\delta<\kappa,
\qquad
g=\kappa a,
\tag{1}
$$

and let \(\nu_a\) be the complete positive integral prefix with
\(\delta a\le E<\kappa a\) of a canonical integer tail. In particular, one can use the established construction at \(\delta=0.142351\). The needed source property is that bounded-length cells at every fixed interior macroscopic point
\(E=\lambda a,\ J=\xi a\), with
\(\delta<\lambda<\kappa,\ |\xi|<\lambda\), have mass

$$
\exp\!\left[
2\pi a\bigl(\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}\bigr)+o(a)
\right].
\tag{2}
$$

The corresponding upper bound holds uniformly over the full finite prefix. This is stronger than an arbitrary prescribed-prefix upper bound: it uses the entire actual canonical prefix. The exact unit designs preserve cell masses, and the tail invariant compares the current cell density with the positive reference. Their polynomial reserve losses and bounded-cell action oscillation contribute \(o(a)\). There are only polynomially many cells in this prefix.

Boundary values of \(\lambda,\xi\) used in the optimization mean limits of interior cells. Thus the lower asymptotic in (2) suffices even when the optimum has \(\lambda=\delta\). No atom is presumed to lie at a selected real energy.

For \(B=ba\), \(b\ge\kappa\), let

$$
\Omega_B=
\left\{(E,J): E\ge |J|,\quad
\sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\right\},
\qquad
\tau_J(B)=B+\frac{J^2}{4B}.
\tag{3}
$$

This band contains the deleted prefix. The original charge's reference action on its boundary is \(4\pi a\sqrt b\).

## Exact absolute-envelope rate

The complete nonraw repair column is

$$
\mathcal N_{B;jJ}(e,E)
=-(Rf_{E,J})_j(e)
-\zeta_J(E)\mathcal A^{\rm num}_j(e),
\tag{4}
$$

where \(\mathcal A^{\rm num}\) includes its direct seed density. The accepted bound, for every fixed \(q>4\pi\), is

$$
|\mathcal N_{B;jJ}(e,E)|
\le \operatorname{poly}(B,e)
\exp\!\left[
q\sqrt B\sqrt{\tau_J(B)-E}+o(B)
\right].
\tag{5}
$$

The estimate is uniform in all exterior output spins and energies. The physical raw column has polynomial growth and is not the source of the excess below.

To give this approach its most favorable possible exponent, define the **optimistic absolute envelope**

$$
\mathfrak E_a(b)
=
\int_{\delta a\le E<\kappa a}
\exp\!\left[
4\pi\sqrt{ba}\sqrt{\tau_J(ba)-E}
\right]\,d\nu_a(E,J).
\tag{6}
$$

Equation (6) is a positive majorant model, not the actual exterior density. Using the unattained limiting coefficient \(4\pi\) only strengthens the obstruction: every available fixed-\(q\) absolute estimate is at least as expensive at leading exponential order.

Write

$$
u=\frac{\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}}2,
\qquad
v=\frac{\sqrt{\lambda+\xi}-\sqrt{\lambda-\xi}}2.
\tag{7}
$$

Then \(u\ge |v|\), \(\lambda=u^2+v^2\), \(\xi=2uv\), and

$$
b\left(b+\frac{\xi^2}{4b}-\lambda\right)
=(b-u^2)(b-v^2).
\tag{8}
$$

For fixed \(x=u^2\), the smallest permitted \(v^2\) maximizes the exponent:
\(v^2=\max\{0,\delta-x\}\).
The full optimization is therefore one-dimensional:

$$
\boxed{
M_{\delta,\kappa}(b)
=
\max_{\delta/2\le x\le\kappa}
\left\{
\sqrt x+
\sqrt{(b-x)\bigl(b-\max\{0,\delta-x\}\bigr)}
\right\}.
}
\tag{9}
$$

The canonical cell mass upper bound, the polynomial number of cells, and the lower bound from any interior cell approaching a maximizing point prove

$$
\lim_{a\to\infty}\frac1a\log\mathfrak E_a(b)
=4\pi M_{\delta,\kappa}(b)
\qquad(b\ge\kappa\text{ fixed}).
\tag{10}
$$

Thus this is the sharp rate of the positive envelope for the whole actual prefix. It is not a sharp rate for \(\mathcal N_B[-\nu_a]\).

## Cutoff optimization

Define the excess over the original boundary reserve by

$$
D_{\delta,\kappa}(b)
=M_{\delta,\kappa}(b)-\sqrt b.
\tag{11}
$$

For \(\delta>1/8\), this function is strictly increasing on \(b\ge\kappa\). Consequently the most favorable shaped cutoff is the smallest one, \(B=\kappa a+o(a)\).

Here is a proof retaining the nonscalar branch. For \(x\ge\delta\), the expression being maximized minus \(\sqrt b\) is

$$
\sqrt x+\sqrt{b(b-x)}-\sqrt b.
\tag{12}
$$

Its \(b\)-derivative is positive. Indeed, with \(t=\sqrt{b-x}>0\), its sign is the sign of

$$
2t+\frac{x}{t}-1
\ge2\sqrt{2x}-1>0.
\tag{13}
$$

The possible corner \(b=x=\kappa\) cannot maximize (11): choosing \(x<\kappa\) sufficiently close to \(\kappa\) makes (12) positive, whereas the corner gives zero.

For \(\delta/2\le x<\delta\), put

$$
Q=b(b-\delta)+\delta x-x^2.
\tag{14}
$$

The lower endpoint \(x=\delta/2\) is never a maximizer, because the \(x\)-derivative of \(\sqrt x+\sqrt Q\) is positive there. At an interior maximizer, stationarity gives

$$
\sqrt Q=(2x-\delta)\sqrt x.
\tag{15}
$$

Its \(b\)-derivative after subtracting \(\sqrt b\) is positive because

$$
(2b-\delta)\sqrt b
>(2x-\delta)\sqrt x,
\qquad b\ge\kappa>\delta>x.
\tag{16}
$$

The endpoint \(x=\delta\) is already covered by (13). The maximized function is locally Lipschitz, with its active set separated from the singular nonmaximizing corner. The elementary envelope theorem now gives a positive derivative almost everywhere on every compact \(b\)-interval. Absolute continuity proves strict increase.

In particular,

$$
\boxed{
\inf_{b\ge\kappa}D_{\delta,\kappa}(b)
=D_{\delta,\kappa}(\kappa)>0.
}
\tag{17}
$$

Positivity follows already from (12) with \(x<\kappa\) sufficiently close to \(\kappa\). Allowing \(B/a\to\infty\) also cannot help this envelope: any fixed scalar source cell with \(\delta<\lambda<\kappa\) contributes an excess
\(\sqrt\lambda+\sqrt{b(b-\lambda)}-\sqrt b\to+\infty\).

This argument compares the larger cutoff's new boundary reserve with its correspondingly larger complete-column cost. Keeping the old cost while moving the boundary outward would miss the obstruction.

## Closed form at the optimal cutoff

Write \(M_*=M_{\delta,\kappa}(\kappa)\) and

$$
x_0=\frac{\kappa}{1+\kappa}.
\tag{18}
$$

There are three cases.

* If \(\delta\le x_0\), the optimum is scalar:

    $$
    M_*=\sqrt{\kappa(1+\kappa)},
    \qquad \lambda=x_0,\quad \xi=0.
    \tag{19}
    $$

* If \(\delta>x_0\) and \(\delta^3\le\kappa(\kappa-\delta)\), the optimum is the lower scalar endpoint:

    $$
    M_*=\sqrt\delta+\sqrt{\kappa(\kappa-\delta)},
    \qquad \lambda=\delta,\quad \xi=0.
    \tag{20}
    $$

* If \(\delta>x_0\) and \(\delta^3>\kappa(\kappa-\delta)\), let \(x_*\) be the unique root in \((\delta/2,\delta)\) of

    $$
    4x^3+(1-4\delta)x^2+(\delta^2-\delta)x
    -\kappa(\kappa-\delta)=0.
    \tag{21}
    $$

    Then the optimum is nonscalar:

    $$
    \begin{aligned}
    M_*&=\sqrt{x_*}
    +\sqrt{\kappa(\kappa-\delta)+\delta x_*-x_*^2},\\
    \lambda&=\delta,\qquad
    |\xi|=2\sqrt{x_*(\delta-x_*)}.
    \end{aligned}
    \tag{22}
    $$

For the proof, the unconstrained scalar maximum is (19). If it is excluded, the scalar branch decreases from \(x=\delta\). On the nonscalar branch set \(u=\sqrt x\). The function

$$
u+\sqrt{\kappa(\kappa-\delta)+\delta u^2-u^4}
\tag{23}
$$

is strictly concave for \(\delta/2\le u^2\le\delta\): the second derivative of the expression under the square root is \(2\delta-12u^2<0\). Its derivative is positive at the lower endpoint and equals

$$
1-\frac{\delta^{3/2}}{\sqrt{\kappa(\kappa-\delta)}}
\tag{24}
$$

at the upper endpoint. This gives (20), or the unique interior stationary point whose squared equation is (21). The sign in (15) selects that root without an extraneous squaring solution.

Define the strictly positive missing exponent

$$
\Delta_{\delta,\kappa}
=4\pi(M_*-\sqrt\kappa).
\tag{25}
$$

For illustration, direct evaluation of these formulas at \(\delta=0.142351\) gives:

| \(\kappa\) | Maximizing source | \(|\xi|\) | \(\Delta_{\delta,\kappa}\) |
| --- | --- | --- | --- |
| \(0.150\) | Nonscalar lower endpoint | \(0.064137\) | \(0.331564\) |
| \(0.160\) | Nonscalar lower endpoint | \(0.011916\) | \(0.382469\) |
| \(0.180\) | Interior scalar | \(0\) | \(0.459988\) |
| \(0.200\) | Interior scalar | \(0\) | \(0.536387\) |

These values are illustrations of exact analytic formulas, not numerical certificates for any inverse operator.

A uniform comparison with the original boundary reserve would therefore need an improvement of at least
\(\exp[-\Delta_{\delta,\kappa}a+o(a)]\)
over the optimal optimistic absolute envelope. Polynomial refinements of the normalized cell reserve do not supply it. Such an improvement could come from actual signed cancellation, a sharper complete-column estimate, or output localization away from the smallest reserve. The calculation proves none of those mechanisms impossible. In particular, it does **not** infer that any actual negative packet has multiplicity \(\exp(4\pi M_*a)\).

## Original moment preservation

There is a separate exact obstruction to using the original spectrum's cell designs as an unchanged reservoir.

Let \(\eta\) be a signed, locally finite, uncensored homogeneous modular measure with integer spin, positive gap \(d>0\), no vacuum or threshold, and absolute thermal convergence. Suppose

$$
\eta|_{\{E<g\}}=-\nu,
\qquad
0\ne\nu\ge0,\quad
\operatorname{supp}\nu\subset[d,g),
\tag{26}
$$

where \(\nu\) is finite and supported in a compact subinterval below \(g\). This includes deletion of a finite integral prefix. Assume that outside finitely many cells,

$$
\eta=\eta_{\rm fin}+\sum_C\eta_C,
\qquad
\operatorname{supp}\eta_C
\subset\{J_C\}\times[L_C,L_C+\ell],
\tag{27}
$$

with a fixed \(\ell<\infty\), \(L_C\to\infty\), and

$$
\sum_C e^{-tL_C}\|\eta_C\|_{\rm TV}<\infty
\qquad\text{for every }t>0.
\tag{28}
$$

Here \(\eta_{\rm fin}\) is a compactly supported finite signed measure. Disjoint original row cells satisfy (28) automatically when the two spectra have absolute thermal convergence.

Suppose the old and new atomic measures preserve the same original cell moments through degree \(m_C\):

$$
\int(E-L_C)^r\,d\eta_C=0,
\qquad 0\le r\le m_C,
\tag{29}
$$

and

$$
\rho=
\liminf_{C:\,L_C\to\infty}
\frac{(m_C+1)\log(m_C+2)}{L_C}>0.
\tag{30}
$$

Then no such \(\eta\) exists.

To prove this, define the scalar Laplace transform

$$
L(\beta)=\int e^{-\beta E}\,d\eta(E,J),
\qquad \operatorname{Re}\beta>0.
\tag{31}
$$

For \(|\beta|\le R\), the vanishing moments and Taylor's remainder give

$$
\left|\int e^{-\beta E}\,d\eta_C\right|
\le
\|\eta_C\|_{\rm TV}
e^{R(L_C+\ell)}
\frac{(R\ell)^{m_C+1}}{(m_C+1)!}.
\tag{32}
$$

For every \(R<\rho\), Stirling's formula bounds the factor after the variation by \(e^{-tL_C}\), for some \(t>0\) and all sufficiently late cells. Equation (28) therefore gives normal convergence on the disk \(|\beta|\le R\). The finite part is entire, so \(L\) extends analytically to \(|\beta|<\rho\). If \(\rho=\infty\), it is entire.

Homogeneous modularity at zero angular potential gives exactly

$$
L(\beta)=\frac{2\pi}{\beta}
L\!\left(\frac{4\pi^2}{\beta}\right).
\tag{33}
$$

The positive gap and absolute thermal convergence imply, as \(\beta\downarrow0\),

$$
L(\beta)
=O\!\left(\beta^{-1}e^{-4\pi^2d/\beta}\right).
\tag{34}
$$

An analytic function with this flatness has every Taylor coefficient zero. Thus \(L\equiv0\) near zero and then throughout the positive half-line. This contradicts (26): its negative finite prefix dominates all \(E\ge g\) terms at sufficiently large \(\beta\). Equivalently, uniqueness of the Laplace transform makes the scalar energy pushforward vanish, whereas that pushforward has a nonzero negative restriction below \(g\).

For the accepted design coordinate \(u=\sqrt{E-|J|}\), equality of all \(u\)-moments through degree \(k_C\) implies (29) with \(m_C=\lfloor k_C/2\rfloor\), since \(E-L_C\) is a degree-two polynomial in \(u\) on the row. The usual choice \(k_C\asymp a+L_C\), at each fixed charge, gives \(\rho=\infty\). Even an ordinary moment order just above a positive multiple of \(L_C/\log L_C\) already gives \(\rho>0\).

This excludes preserving all sufficiently late original high-order cell moments, even if arbitrary modifications are allowed in finitely many earlier cells. It requires no positivity of the full signed correction beyond the negative-prefix condition (26), no integrality or atom-spacing assumption, and no bound on the finite number of modified cells.

## Necessary moment defect

The obstruction also quantifies how a successful correlated surgery must depart from the original designs. Keep (27), (28), and a chosen sequence \(m_C\) satisfying (30), but now put

$$
d_{C,r}=\int(E-L_C)^r\,d\eta_C.
\tag{35}
$$

Every successful deletion satisfying (26) must obey

$$
\boxed{
\sum_C e^{RL_C}
\sum_{r=0}^{m_C}\frac{R^r}{r!}|d_{C,r}|
=\infty
\qquad\text{for every }0<R<\rho.
}
\tag{36}
$$

Indeed, split each exponential into its degree-\(m_C\) Taylor polynomial and its remainder. The remainder series is analytic on \(|\beta|<\rho\) by (32). If the sum in (36) were finite for any \(R>0\), the series of moment-defect polynomials multiplied by \(e^{-\beta L_C}\) would converge normally on \(|\beta|\le R\). The complete Laplace transform would again be analytic at zero, contradicting (34) and (26).

The accepted coupled construction avoids this obstruction: its two atomic designs reproduce their respective **evolving** continuum functionals. Their difference moments equal the current continuum difference moments, which generally do not vanish. The theorem forbids replacing this persistent feedback by exact preservation of the original tail moments. It does not prohibit the evolving construction itself.

## Remaining task

At the original charge, a successful higher-gap surgery still needs exact negative atoms supported on the original positive spectrum and a capacity estimate in the finite shaped region where its reserve is smaller than the available absolute-column cost. The first result shows that increasing the shaped cutoff cannot repair that estimate and gives the exact exponential improvement needed from a more precise analysis. The second shows that correlated insertion cannot preserve the original high-order moments at all sufficiently late cells: moment defects must survive on the quantitative scale (36).

Neither result replaces the complete inverse-and-anchor calculation by a raw-kernel estimate, and neither treats a continuous positive density as absorbing negative atoms.
