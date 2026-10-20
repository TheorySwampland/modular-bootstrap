# A moment reserve supplied by an arbitrary real input

An admissible real spectrum with a proportional shifted gap supplies a quantitative finite-band moment reserve of its own. The result below applies separately to every spin $|J|\le a/2$, through polynomial degree $\lfloor2a/5\rfloor$, even when the input is purely discrete. It also yields the ordinary polynomial variation inequality used for integer quadrature. Thus a lack of continuous input density does not by itself prevent all finite initialization. The unresolved step is controlling the *complete modular response* of the resulting long-cell integer replacements.

The later [correlated design](input-response.md) uses this reserve to move actual quantile atoms while matching half-thermal moments, with a smaller response cost. The [narrower row reserve](boost-initialization.md) gives a different finite block ending near $4a/3$. The complete initialization remains open.

The [entry](../ENTRY.md) was reread in full for this continuation. The positive periodized S-vacuum reference and its normalization are those of [relative crossing](relative-crossing.md) and [the reference reserve](moment-reserve.md). This note derives its estimates for the **actual input's** moments. It does not revisit the accepted [small-gap lift](vacuum-lift.md), and it does not claim a high-gap integral completion.

## Statement

Let $\nu$ be the positive primary measure of any member of $\mathcal U^{\mathbb R}_{12a+1}$. Assume its shifted gap satisfies $E\ge\kappa a$, where $\kappa>0$ is fixed. As usual $E\ge|J|$ and $J\in\mathbb Z$. Throughout the row estimate the raw moment coordinate is $e=E/a$, without centering. Put

\[
\alpha_* = \frac{31\pi}{8},\qquad N=\lfloor2a/5\rfloor,
\quad n=N+1,
\quad Q_a=\frac{e^{\alpha_*a}}{640n^2\,30^N}.
\tag{1}
\]

For each integer $|J|\le a/2$, define

\[
L_J(p)=\int_{a\le E\le9a}e^{-\pi E}p(E/a)\,d\nu_J(E),
\qquad p\in\Pi_N.
\tag{2}
\]

**Theorem 1.** For all sufficiently large $a$, depending only on $\kappa$, every real functional $m_J$ with

\[
|m_J(e^p)|\le Q_a/2,\qquad 0\le p\le N,
\tag{3}
\]

has the property that $L_J+m_J$ admits a positive representing measure supported on $a\le E\le9a$. A representing measure can be chosen to contain the Gaussian anchors

\[
E_i=a(4+s_i/2),\qquad
q_{J,i}\ge \frac{w_i}{1280}e^{\alpha_*a}
\ge\frac{e^{\alpha_*a}}{640n^2},
\tag{4}
\]

where $s_i,w_i$ are the $n$-point Gauss–Legendre nodes and weights on $[-1,1]$. The quantities $q_{J,i}$ are thermal weights, so the corresponding physical primary multiplicities are $e^{\pi E_i}q_{J,i}$.

This is a statement about the input's truncated moment vector. It does not assert that the input already contains these particular atoms or has a continuous density.

It does force at least $\lfloor N/2\rfloor+1$ distinct input energies in $[a,9a]$ in every such spin row, independently of their weights. Otherwise the product of the squared distances to those energies would be a nonzero nonnegative polynomial of degree at most $N$ with zero input moment. Its moment in the anchor representation (4) is strictly positive, since a degree-$N$ polynomial cannot vanish at all $N+1$ distinct anchors. Thus the full band contains at least $(2\lfloor a/2\rfloor+1)(\lfloor N/2\rfloor+1)$ distinct primary weight pairs. This count supplies no bound on their minimum separation.

There is also a joint version. Set $N_{\rm joint}=\lfloor a/5\rfloor$, $n_{\rm joint}=N_{\rm joint}+1$, $e=E/a$, $j=J/a$, and

\[
Q_a^{\rm joint}=
\frac{e^{\alpha_*a}}{640n_{\rm joint}^2(480\mathrm e)^{N_{\rm joint}}},
\tag{5}
\]

where $\mathrm e$ denotes Euler's number. Every perturbation of the actual finite-band moments $\int_{a\le E\le9a}e^{-\pi E}e^pj^q\,d\nu$, $p,q\le N_{\rm joint}$, of absolute size at most $Q_a^{\rm joint}/2$ has a positive representing measure on the same uncensored integer-spin band. Its anchors use $N_{\rm joint}+1$ selected consecutive-scale integer spins and the same energy core. The degree and reserve constants are uniform over all admissible input spectra.

## Canonical cap and analytic comparison

Write

\[
P_\nu(x+iy)=\int e^{-2\pi yE+2\pi ixJ}\,d\nu,
\qquad v_a(iy)=e^{2\pi ay}(1-e^{-2\pi y})^2.
\]

The derivative of $\sqrt y[v_a(iy)+P_\nu(iy)]$ vanishes at $y=1$. With

\[
r_0=\frac1{4\pi},\qquad
r_v=r_0+\frac2{e^{2\pi}-1},
\]

this gives the exact identity

\[
\int(E-r_0)e^{-2\pi E}\,d\nu=(a+r_v)v_a(i).
\tag{6}
\]

For $a\ge\max(1,2r_0/\kappa)$, positivity therefore gives

\[
P_\nu(i)\le C_\kappa e^{2\pi a},
\qquad C_\kappa=\frac{2(1+r_v)}\kappa.
\tag{7}
\]

In particular,

\[
P_\nu(it)\le
\begin{cases}
C_\kappa e^{2\pi a-2\pi\kappa a(t-1)},&t\ge1,\\
t^{-1}(1+C_\kappa)e^{2\pi a/t},&0<t\le1.
\end{cases}
\tag{8}
\]

The second line follows directly from exact modularity and the first line. These bounds are uniform over the input and justify all moment estimates below.

Introduce independent chiral temperatures

\[
\mathcal P(p,q)=\int e^{-\pi p(E+J)-\pi q(E-J)}\,d\nu,
\quad
\mathcal V_a(p,q)=e^{\pi a(p+q)}(1-e^{-2\pi p})(1-e^{-2\pi q}).
\]

They are holomorphic for $\Re p,\Re q>0$, by purity and thermal summability. Physical modular invariance continues analytically to

\[
\mathcal P(p,q)+\mathcal V_a(p,q)
=(pq)^{-1/2}
\left[\mathcal P(1/p,1/q)+\mathcal V_a(1/p,1/q)\right].
\tag{9}
\]

The continuation follows locally from the real $(x,y)$ variables, with $p=y-ix$, $q=y+ix$, and then throughout the connected product of right half-planes. The square root is the branch positive at real positive $p,q$.

Let $\mu_a$ be the positive integer-spin reference obtained by periodizing the S-vacuum. Its transform is

\[
\mathcal P_{\mu_a}(p,q)=\sum_{k\in\mathbb Z}
[(p-ik)(q+ik)]^{-1/2}
\mathcal V_a\left((p-ik)^{-1},(q+ik)^{-1}\right).
\tag{10}
\]

This is the positive ordinary density $\rho_a(E,J)$ in the linked reference note, not the signed canonical MWK density.

For real $|x|\le1/2$ and complex $|y-1/2|\le1/40$, one has

\[
\Re p,\Re q\ge19/40,
\quad |\Im p|,|\Im q|\le21/40,
\quad
\Re(1/p),\Re(1/q)\ge\frac{380}{441}.
\]

The latter reciprocal is less than $6/5$. For nonzero translates in (10), the real inverse temperatures are at most $420/361<6/5$. Their prefactors, including the two vacuum null factors, are bounded by a summable constant times $(1+|k|)^{-3}$; use $|1-e^{-z}|\le|z|$ when $\Re z\ge0$. Subtracting the $k=0$ term in (9) and (10), and applying (8), yields

\[
\sup_{\substack{|x|\le1/2\\|y-1/2|\le1/40}}
|P_\nu(x,y)-P_{\mu_a}(x,y)|
\le C_\kappa' e^{12\pi a/5}.
\tag{11}
\]

Here and below primed constants may change but depend only on $\kappa$. At real $y=1/2$, the sharper exponent $2\pi a$ holds: the transformed physical height is at least one throughout the entire angular interval.

Fourier inversion in $x$ extracts any single spin row without increasing (11). Cauchy's estimate in $y$ gives

\[
\left|\int e^{-\pi E}(E/a)^p\,d(\nu_J-\mu_{a,J})\right|
\le C_\kappa'e^{12\pi a/5}
\frac{p!}{(\pi a/20)^p}
\le C_\kappa'e^{\gamma_{\rm row}a},
\tag{12}
\]

for $p\le N$, where

\[
\gamma_{\rm row}=\frac{12\pi}{5}+\frac25\log\frac8\pi
<7.914.
\]

For the joint estimate, use $|x|,|y-1/2|\le1/40$. The transformed real chiral temperatures are at least $180/121>1$, while the nonzero-translate exponents have real inverse temperatures at most $110/221<1$. The comparison error is therefore at most $C_\kappa'e^{2\pi a}$. Two-variable Cauchy gives, for $p,q\le N_{\rm joint}$, an exponent at most

\[
\gamma_{\rm joint}=2\pi+\frac25\log\frac4\pi<6.380.
\tag{13}
\]

## Finite-band error

Both the input and the reference satisfy

\[
P(i)\le C_\kappa'e^{2\pi a},\qquad
P(i/3)\le C_\kappa'e^{6\pi a}.
\]

Below $E=a$, all relevant scaled monomials have magnitude at most one, and

\[
\int_{E<a}e^{-\pi E}\,d\nu\le e^{\pi a}P_\nu(i)
\le C_\kappa'e^{3\pi a}.
\tag{14}
\]

Above $E=9a$, with total monomial degree $d\le2a/5$, the function $(E/a)^d e^{-\pi E/3}$ decreases. Thus

\[
\int_{E>9a}e^{-\pi E}|e^pj^q|\,d\nu
\le9^{p+q}e^{-3\pi a}P_\nu(i/3)
\le C_\kappa'9^{p+q}e^{3\pi a}.
\tag{15}
\]

The same bounds hold for the reference and on each individual row. Combining (12)–(15), the discrepancy between input and reference after restricting to $a\le E\le9a$ is at most

\[
D_a^{\rm row}=C_\kappa'(1+9^N)e^{3\pi a},\qquad
D_a^{\rm joint}=C_\kappa'(1+9^{2N_{\rm joint}})e^{3\pi a}.
\tag{16}
\]

The finite-band restriction therefore costs less than the reserve constructed next, uniformly in the input and in the indicated spin rows.

## Positive reference and actual input reserve

On the core $|E/a-4|\le1/2$, $|J/a|\le1/2$, the explicit reference density satisfies

\[
e^{-\pi E}\rho_a(E,J)\ge\frac1{160a}e^{\alpha_*a}.
\tag{17}
\]

Indeed the cosh-difference estimate in [the reference reserve](moment-reserve.md) gives

\[
\rho_a(E,J)\ge
\frac{\exp[2\pi a(\sqrt{e+j}+\sqrt{e-j})]}{32\sqrt{E^2-J^2}}.
\]

For $e=4+s$, $|s|,|j|\le1/2$, the elementary inequality $\sqrt{4+z}\ge2+z/4-z^2/16$ yields

\[
\sqrt{e+j}+\sqrt{e-j}-e/2
\ge2-(s^2+j^2)/8\ge2-1/16.
\]

This proves (17), including its constant.

Carve the constant thermal density $e^{\alpha_*a}/(320a)$ from each row's core. Replacing it by Gauss–Legendre quadrature preserves all degree-$N$ moments, with initial weights $q_i^0=w_i e^{\alpha_*a}/640$. The raw moment coordinate remains $e=E/a$, so the tail factor in (16) is $9^N$. To derive the correction constant in this same coordinate, put $s=2(e-4)=2e-8$. The coefficient sum of $s^r$ as a polynomial in $e$ is exactly $10^r$. If $P_l$ is the Legendre polynomial normalized by $P_l(1)=1$, its coefficient sum in $s$ is at most $3^l$, hence the coefficient sum of $P_l(2e-8)$ in $e$ is at most $30^l$. For a raw moment error functional $m$ with $|m(e^p)|\le D$, it follows that $|m(P_l(2e-8))|\le30^lD$.

Explicitly set $f(s)=\sum_{l=0}^N(2l+1)m(P_l(2e-8))P_l(s)/2$ and $\delta q_i=w_if(s_i)$. Legendre orthogonality and Gaussian exactness through degree $2N+1$ show that these anchor changes realize the raw moment error. Since $|P_l(s_i)|\le1$ and $\sum_{l=0}^N(2l+1)=n^2$, the correction obeys

\[
|\delta q_i|\le\frac{w_i n^2}{2}\,30^N D.
\tag{18}
\]

If $D\le Q_a$, this is at most $q_i^0/2$, proving (4). The difference in exponential rates between $Q_a$ and the first expression in (16) is

\[
\frac{7\pi}{8}-\frac25\log270
=0.509524788\ldots>0.
\tag{19}
\]

Hence $D_a^{\rm row}\le Q_a/2$ eventually, leaving the other half for the perturbation (3). This proves Theorem 1.

For the joint case, choose $J_k$ nearest to $(a/2)(-1/2+k/N_{\rm joint})$, $0\le k\le N_{\rm joint}$, and use $s=2e-8$, $t=2j$. The coordinate change costs $10^{N_{\rm joint}}2^{N_{\rm joint}}=20^{N_{\rm joint}}$, the Legendre factor costs $3^{N_{\rm joint}}$, and the integer-spin Lagrange frame from the linked reserve note costs $(8\mathrm e)^{N_{\rm joint}}$. Their product is $(480\mathrm e)^{N_{\rm joint}}$. The frame fits because $N_{\rm joint}\le a/4$, and all selected spins lie in the core. The remaining rate margin is

\[
\frac{7\pi}{8}-\frac15\log(38880\mathrm e)
=0.435246520\ldots>0,
\tag{20}
\]

which proves the joint assertion.

Strict positivity of both rate margins can also be checked without their decimal evaluations: use $\pi>3$, $\log270<28/5$, and $\log(38880\mathrm e)<58/5$. The two logarithmic bounds follow from the first 41 positive terms of the exponential series at $28/5$ and $53/5$, respectively; these rational inequalities were executed during integration.

## Ordinary polynomial variation reserve

The row theorem also supplies an unweighted polynomial reserve for the *original measure*, not only a representation of its thermal moments. Fix $|J|\le a/2$, choose $0\le L\le a$, and restrict the input row to $[L,9a]$. For every polynomial $p$ of degree at most $N$ that is nonnegative on that interval,

\[
\int_L^{9a}p(E/a)\,d\nu_J(E)
\ge\beta_a\operatorname{Var}_{[L/a,9]}p,
\qquad
\beta_a=\frac{e^{39\pi a/8}}{10240N^4\,20^N}.
\tag{21}
\]

To prove this, apply the unperturbed anchor representation (4) to $p$ on $[1,9]$. Positivity and exact Gaussian quadrature give

\[
\int_{a}^{9a}e^{-\pi E}p(E/a)\,d\nu_J
\ge\frac{e^{\alpha_*a}}{640}\int_{7/2}^{9/2}p(e)\,de.
\]

Dropping the thermal factor costs only $e^{\pi a}$ from below. On the unit core interval, Markov's derivative bound gives $\int p\ge\sup p/(8N^2)$. Chebyshev extrapolation from that core to $[L/a,9]$ gives $\sup_{[L/a,9]}p\le20^N\sup_{[7/2,9/2]}p$, and Markov's bound on the larger interval gives $\operatorname{Var}p\le2N^2\sup p$. Combining them proves (21).

The reserve rate is strictly positive:

\[
\liminf_{a\to\infty}\frac1a\log\beta_a
\ge\frac{39\pi}{8}-\frac25\log20>14.
\]

The assertion remains true with $\beta_a/2$ after adding a signed measure of total variation at most $\beta_a/2$, provided the resulting total mass is nonnegative. Subtract the minimum of $p$ before bounding the signed perturbation; its nonconstant part is at most $\operatorname{Var}p$.

Consequently the actual input meets the source's finite-cell *ordinary-polynomial* interior condition at degree proportional to $a$. With integer total mass, the source's equal-weight design argument can be applied in the energy coordinate. This does not automatically give its prescribed square-root moments, nor does it control the complete modular error. A noninteger cell mass and movable endpoints still require an explicit initialization rule; a sufficiently narrow absolutely continuous boost can address endpoint continuity, but is not assumed in this theorem.

## The remaining quantitative estimate

The reserve establishes feasible integer moment designs on long bands. The missing estimate concerns their complete modular response, including the inverse and the threshold anchor. It is useful to state an explicit scale rather than an unrestricted inverse claim.

Take $C=10a$, $N=\lfloor2a/5\rfloor$, and input cells in $a\le E\le9a$, $|J|\le a/2$. Suppose their initialized positive measures $\sigma_J$ have integer total masses and satisfy the established moment reserve. For their integer designs $Q_J$ matching ordinary energy moments through degree $N$, set

\[
\nu_Q=\sum_J(Q_J-\sigma_J),\qquad
\mathfrak E_a(\sigma)=
\inf_{Q}\ \sup_{E>C,\,E>|J|}
\frac{|r_{C,J}[\nu_Q](E)|}{e^{7\sqrt{aE}}}.
\tag{22}
\]

The source's complete exterior density $r_C$ in (22) includes the direct anchor. A bound $\mathfrak E_a(\sigma)\le1/64$ would pay a concrete finite initialization error budget. It is required for the correlated design residuals of this supplied input, not for every signed measure or every analytic residual.

There is an explicit sufficient kernel test. Let

\[
K_{C,J}(E;E',J')=r_{C,J}[\delta_{(E',J')}](E),
\]

and define

\[
\mathfrak A_a=\sup_{E>C,\,E>|J|}e^{-7\sqrt{aE}}
\inf_{p_{J'}\in\Pi_N}
\max_{\substack{|J'|\le a/2\\a\le E'\le9a}}
|K_{C,J}(E;E',J')-p_{J'}(E'/a)|.
\tag{23}
\]

The canonical cap (8), used at $t=1/3$, bounds the actual input's mass through $9a$ by $3(1+C_\kappa)e^{12\pi a}$. If the initialized total mass obeys the same bound, moment cancellation and positivity of $Q_J$ give

\[
\mathfrak E_a(\sigma)\le6(1+C_\kappa)e^{12\pi a}\mathfrak A_a.
\tag{24}
\]

Thus the completely specified approximation estimate

\[
\boxed{\displaystyle
\mathfrak A_a\le
\frac{e^{-12\pi a}}{384(1+C_\kappa)}
}
\tag{25}
\]

would suffice for this block. If initialization changes the displayed mass bound by a known factor, the denominator in (25) changes by that factor. If its tail envelope has amplitude $\epsilon_a$, for example from an exponentially small vacuum shift, the right side of (25) must additionally be multiplied by $\epsilon_a$.

No estimate (25), or the weaker correlated estimate (22), is proved here. Ordinary moment cancellation removes only degree-$N$ polynomials of the input energy. The source's available initial-cell bound assumes a short band relative to $a$ and supplies no such estimate on $[a,9a]$; its tail bound assumes bounded-width cells. Neither may be applied to this long input reserve without a new argument. Matching thermal moments alone would be weaker still for this purpose, because the complete response kernel is not multiplied by the thermal weight.

This leaves a specific next calculation: retain the actual input and optimize its integer designs against the complete response in (22), or establish (25) for the kernel on the stated band. Failing the stronger kernel test would not exclude favorable cancellation for those correlated designs. The [eventual boost-tail reserve](boost-tail-reserve.md) addresses sufficiently high cells after initialization; it does not supply this finite-band response estimate.

The new result is the universal actual-input reserve (1)–(21). It removes the need to posit a continuous or sufficiently dense initial spectrum for those finite moment constraints, while leaving the quantitative finite-prefix completion problem explicit. No new asymptotic lower slope is established. These derivations have not received a separate independent review.
