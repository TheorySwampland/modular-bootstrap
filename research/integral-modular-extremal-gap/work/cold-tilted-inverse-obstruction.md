# Actual inverse obstruction for the cold-tilted head

The fixed positive cold-tilted subband rule from the preceding batch is over budget. For its prescribed degree $n=\lfloor a/20\rfloor$, subband $.27a$, and tilt height $.7a$, the actual inverse part has lower limiting root-energy rate at least $7.6047310240\ldots$, above the reserve $7.5398223686\ldots$. The conclusion holds for every sufficiently large real charge, with all changed integer-spin rows and the actual $Hf-f$ windows retained.

The mechanism is different from the earlier complex Gaussian saddle. A sharper node estimate puts every new atom above the saddle of a lower actual cold window. The reweighted Gaussian atoms have at most the local canonical exponential mass. They therefore miss a required cold moment. A zero-origin difference of two nearby actual windows converts that deficit into a full-kernel inverse lower bound, independently of the threshold anchor.

The [entry](../ENTRY.md) was reread in full. The candidate is exactly [cold-tilted subband quadrature](cold-tilted-subband-quadrature.md), with none of its parameters retuned. The node comparison is [shaped positive quadrature](shaped-positive-quadrature-gap.md). The regular orthogonal-polynomial argument below adapts the explicit Bessel/Airy Riemann--Hilbert construction in [actual scalar Gaussian window](actual-scalar-gaussian-window.md), including its exact-prefactor and inactive-endpoint treatment; that construction cites its primary source. The full zero-origin window identity and tail argument are those used in [positive window moment replacement](positive-window-moment-replacement.md). These new deductions await independent review. No numerical pilot is used.

## Fixed candidate and stronger node location

Retain

$$
\lambda=4\pi,\quad \kappa=.15,\quad \beta=.36,\quad
b=.27,\quad b'=.7,\quad L=\sqrt b,\quad
C=\beta a,\quad n=\lfloor a/20\rfloor.
\tag{CTI-1}
$$

On the old rows $|J|\le2\kappa a$, write $j=|J|/a$, $v_0=\sqrt{j/2}$ and $x_j(v)=v^2+j^2/(4v^2)$. The source set is $S_a=\Omega_{ba}\cap\{|J|\le2\kappa a\}$. The positive Gaussian rule is formed for $H_a\,d\mu^{(1)}_{a,J}$, where $H_a=Hf_{32,b'a}$, and its original spectral weights are $q_{J,r}=\omega_{J,r}/H_a(E_{J,r})$. Put
$\sigma_a=Q_a-\mu_a^{(1)}|_{S_a}$.

There is a sharper uniform logarithmic derivative estimate than the coarse one needed to construct the candidate. In the physical range, put $u=j^2/(4v^4)\in[0,1]$. The square of the negative tilt-derivative factor is

$$
\frac{b'v^2(1-u)^2}{b'-v^2(1+u)}.
\tag{CTI-2}
$$

It decreases with $u$: the sign of its derivative is the sign of
$-2b'+3v^2+v^2u<0$, since $b'>2b$.
It is therefore largest at $j=0$, then at $v=L$. Using the exact Bessel derivative from (CTS-7), its ratio $I_{34}/I_{33}<1$, and the canonical logarithmic derivative gives

$$
\partial_v\log\bigl(w_{a,J}(v)H_a(a x_j(v))\bigr)
\ge t_a:=2A_a-\lambda a r_*,\qquad
r_*:=\sqrt{\frac{b'b}{b'-b}}=\sqrt{\frac{189}{430}},
\qquad
\frac{t_a}{a}\longrightarrow
t_0:=\lambda(1-r_*)=4.2351902199\ldots.
\tag{CTI-3}
$$

The same positive Rayleigh/Laguerre comparison as before now yields

$$
v_{J,r}\ge L-\frac{4n}{t_a},\qquad
\liminf_{a\to\infty}\min_{J,r}v_{J,r}
\ge d_0:=L-\frac{1/5}{t_0}
=.4723918615\ldots.
\tag{CTI-4}
$$

In particular every node has $v\ge s:=.472$ eventually. This strict assertion has a coarse elementary check: $r_*<.663$, $\pi>3.14$, and $L>.5196$ imply $t_0>4.23272$; eventually $t_a/a>4.23$, and $.5196-.2/4.23>.472$.

## The local size of a reweighted atom

The uniform bound needed below is

$$
q_{J,r}\le\exp\{\lambda a v_{J,r}+o(a)\},
\tag{CTI-5}
$$

with one $o(a)$ for all changed rows and nodes. This is a local mass estimate, stronger than the already established total-variation rate $\lambda\sqrt b$.

Here are the orthogonal-polynomial hypotheses and the no-outlier step supporting it. The exact tilted weight has the form

$$
w_{a,J}(v)H_a(a x_j(v))
=a^{-1/2}e^{aS_j(v)}K_{a,j}(v),
\qquad
S_j(v)=\lambda v+\lambda\sqrt{b'(b'-x_j(v))}.
\tag{CTI-6}
$$

Its real action satisfies $t_0\le S'_j\le\lambda$ and $S''_j<0$, uniformly on the physical interval. The latter follows from $x_j''>0$, $x_j'\ge0$, and both first and second derivatives of $h_{b'}(x)=\lambda\sqrt{b'(b'-x)}$ being negative.

Put $\alpha_a=n/a$. The equilibrium support for the external field $-S_j/\alpha_a$ is a single interval $[d_j,L]$, with the soft left endpoint determined by

$$
\alpha_a=\frac1{2\pi}\int_{d_j}^{L}
S'_j(t)\sqrt{\frac{L-t}{t-d_j}}\,dt,
\qquad
L-\frac{4\alpha_a}{t_0}\le d_j\le L-\frac{4\alpha_a}{\lambda}.
\tag{CTI-7}
$$

The integral is strictly decreasing as $d_j$ increases, so its solution is unique. The explicit density is

$$
\rho_j(x)=\frac{\sqrt{(x-d_j)/(L-x)}}{2\pi\alpha_a}
\left[
S'_j(x)+\frac1\pi\int_{d_j}^{L}
\frac{S'_j(t)-S'_j(x)}{x-t}
\sqrt{\frac{L-t}{t-d_j}}\,dt
\right].
\tag{CTI-8}
$$

Its bracket is at least $t_0$, because $S'_j$ decreases. The Cauchy transform of (CTI-8) checks the linear normalization condition (CTI-7) and the variational equality. Strict concavity of $S_j$ gives the strict variational inequality to the left of $d_j$. Thus both endpoint coefficients are uniformly nonzero, the support width stays positive, and its left endpoint stays a fixed distance above $v_0\le\sqrt{.15}$.

On a common complex neighborhood of these active intervals, $K_{a,j}$ converges at rate $O(a^{-1})$ to a positive analytic nonvanishing prefactor. This follows directly from the exact canonical hyperbolic-sine factors and the fixed-order $I_{33}$ asymptotic: both chiral arguments have positive real part there, and $b'-x_j$ stays away from zero. On the physical inactive part, $K_{a,j}\le C$ uniformly. More precisely its possible endpoint vanishing can be bounded below by $c(v-v_0)^3$ after a fixed harmless normalization. It creates no new active endpoint.

The same $g$ transformation, Szegő outer solution, Airy construction at $d_j$, and Bessel construction at $L$ as in the cited regular Riemann--Hilbert proof now have uniform $O(a^{-1})$ matching errors. The inactive jump, including the moving physical endpoint, is exponentially small. In particular the outer polynomial factor is nonzero on every fixed inactive interval $v\le d_j-\varepsilon$. This proves absence of separated outlier zeros there. Together with the positive equilibrium density and endpoint behavior, it gives

$$
\max_{J,r<n}(v_{J,r+1}-v_{J,r})\longrightarrow0,
\qquad
\max_J(L-v_{J,n})\longrightarrow0.
\tag{CTI-9}
$$

The no-outlier statement is essential: weak convergence of the zero counting measure alone would not imply (CTI-9). Uniformity here includes $\alpha_a\to1/20$ and all $0\le j\le.3$; their active intervals and regularity constants stay in compact admissible ranges.

The Chebyshev--Markov--Stieltjes inequalities give, for a nonfinal node,

$$
\omega_{J,r}
\le\widetilde\mu_{a,J}([v_0,v_{J,r+1}])
\le\operatorname{poly}(a)e^{aS_j(v_{J,r+1})},
\qquad
H_a(E_{J,r})\ge\operatorname{poly}(a)^{-1}
e^{a h_{b'}(x_j(v_{J,r}))}.
\tag{CTI-10}
$$

Since $S'_j\le\lambda$, division and (CTI-9) prove (CTI-5). For the final node use the total tilted mass and $L-v_{J,n}=o(1)$. This establishes the local mass bound for the actual tilted measure, rather than assuming it from its leading action.

## A colder actual probe

Choose the test cutoff, not a new quadrature parameter,

$$
p=\frac{57}{200}=.285,\qquad P=pa,\qquad
v_p=\sqrt{\frac p{1+p}}=\sqrt{\frac{57}{257}}<.471<s,
\qquad
R_p=\lambda\sqrt{p(1+p)}
=7.6047310240\ldots>T.
\tag{CTI-11}
$$

The last inequality is exact because $p(1+p)=14649/40000>.36$. The scalar saddle lies strictly inside the removed canonical source interval, since $v_p<L$, but below every new node by (CTI-4).

Use the actual order-$32$ zero-origin window difference

$$
W_a=U_{P+1}-U_P,\qquad W_a(0)=0,\qquad
G_a=\mathbf1_{0<E<P}W_a,\qquad T_a=W_a-G_a.
\tag{CTI-12}
$$

On compact subsets of $0<x<p$, the fixed-order expansion of the complete $Hf-f$ difference gives

$$
W_a(ax)
=-a\,c_p(x)e^{a u_p(x)}
\bigl(e^{s_p(x)}-1\bigr)(1+O(a^{-1})),
\qquad c_p(x)>0,
\tag{CTI-13}
$$

where $u_p(x)=\lambda[\sqrt{p(p-x)}-p]$ and
$s_p(x)=\partial_pu_p(x)>0$ for $x>0$.
The factor $c_p$ retains the compact Bessel term. The difference is therefore negative at the physical saddle, with a nonzero coefficient.

The scalar canonical action is

$$
F_p(v)=\lambda v+\lambda\sqrt{p(p-v^2)},
\qquad
\max_{0\le v\le\sqrt p}F_p(v)=F_p(v_p)=R_p.
\tag{CTI-14}
$$

It is strictly concave, and strictly decreasing for $v>v_p$. Every nonzero scaled spin has $x_j(v)\ge v^2$, so it cannot increase this action. The scalar row supplies the lower bound; fixed-order window bounds give the upper bound on all rows. Near the unique maximal region the sign in (CTI-13) is fixed. The origin and turning regions have smaller action. Hence

$$
\int G_a\,d\mu_a^{(1)}|_{S_a}<0\quad\text{eventually},
\qquad
\lim_{a\to\infty}a^{-1}
\log\left|\int G_a\,d\mu_a^{(1)}|_{S_a}\right|
=R_p-\lambda p.
\tag{CTI-15}
$$

For the positive replacement, (CTI-5) and the node lower bound imply

$$
\left|\int G_a\,dQ_a\right|
\le\exp\{[F_p(s)-\lambda p+o(1)]a\},
\qquad F_p(s)<R_p.
\tag{CTI-16}
$$

There are only polynomially many nodes and rows. At a cold node, use $x_j(v)\ge v^2$ and $v\ge s$; nodes with $E\ge P$ do not enter $G_a$. Thus (CTI-16) does not analytically continue the compact support of the test. Combining the last two displays gives a fixed-sign full-spin discrepancy:

$$
\int G_a\,d\sigma_a>0\quad\text{eventually},
\qquad
\lim_{a\to\infty}a^{-1}
\log\left|\int G_a\,d\sigma_a\right|
=R_p-\lambda p.
\tag{CTI-17}
$$

No complex phase or sparse-charge exception is present.

## Complete inverse and threshold accounting

The physical disk $E<P<C$ lies in $\Omega_C$, so $G_a$ is an admitted Hilbert test. Its scalar origin is integrable because $W_a(0)=0$. The exact ordinary full-kernel window identity gives $(1+R)W_a=0$. The accepted all-spin tail estimate, including the fixed cold sliver $P\le E<P+1$, yields

$$
\sup_{E\ge P}|T_a(E)|
+\int |T_a|(1+\sqrt E\log(2+E))\,d\omega
\le e^{-\lambda p a+o(a)},\qquad
Q_C(G_a)=Q(T_a)\le e^{-2\lambda p a+o(a)}.
\tag{CTI-18}
$$

On that sliver the Bessel argument is $O(\sqrt a)$, which only contributes to $o(a)$. Beyond it the fixed-order oscillatory tails have the required absolute integrability. Positivity and compact exhaustion justify the form identity.

Some source energies exceed the probe cutoff. The full identity therefore retains both tail terms:

$$
\int (RG_a)\,d\sigma_a
=-\int G_a\,d\sigma_a
-\int T_a\,d\sigma_a
-\int T_a(R\sigma_a)\,d\omega.
\tag{CTI-19}
$$

The direct tail and the raw-response tail each have upper rate $\lambda\sqrt b-\lambda p$, using the previously proved strict source-variation bound and the full physical kernel estimate. This is smaller than $R_p-\lambda p$, since $\lambda\sqrt b<T<R_p$. Consequently they cannot cancel (CTI-17).

With $f_\sigma=P_C^{-1}(R\sigma_a)_{\Omega_C}$, actual source duality and (CTI-18)--(CTI-19) prove

$$
\boxed{\displaystyle
\liminf_{a\to\infty}a^{-1}\log\sqrt{Q_C(f_\sigma)}
\ge R_p=7.6047310240\ldots>T.}
\tag{CTI-20}
$$

This is already a lower bound for the inverse part. The full nonraw seminorm also contains the repaired threshold component, and is no smaller. The remote threshold anchor is form-orthogonal to compact vectors supported in $\Omega_C$, so it cannot cancel this cost. The full MWK remainder, protected unit atom and six extra anchors have smaller root-energy rates and do not change the lower bound after their exact inclusion.

Thus the positive gap and strict raw variation of the fixed cold-tilted candidate remain valid, but its complete nonraw budget fails on every unbounded charge family. No claim is made that (CTI-20) is its exact energy exponent or that all other generalized quadrature designs fail.

## A general local-mass consequence

The last cold-moment argument is not specific to orthogonal polynomials. Keep a canonical source region containing the scalar saddle $v_p$. Suppose the whole discrepancy is compactly supported in $\Omega_C$ and has source-variation rate below $T<R_p$. Suppose also that the positive replacement has radius support $v\ge s>v_p$, with $s<\sqrt p$, and has the local canonical mass envelope

$$
\limsup_{a\to\infty}a^{-1}
\log Q_a\{v\in I\}\le\lambda\sup I
\quad\text{for every fixed closed interval }I
\text{ in its bounded radius support.}
\tag{CTI-21}
$$

A finite partition followed by a vanishing mesh gives the same Laplace upper bound as (CTI-16). The actual zero-origin witness then proves (CTI-20) for that replacement as well. Polynomially many atoms with (CTI-5), or a positive continuum with the corresponding local exponential envelope, satisfy this hypothesis.

This identifies the missing positive mass more precisely than a moment count. An affordable head must reproduce cold weighted mass of rate at least $R_p$. If it keeps its support separated above $v_p$, its mass must exceed the local canonical envelope somewhere: at radius $v>v_p$, the required mass exponent is at least
$R_p-\lambda\sqrt{p(p-v^2)}>\lambda v$
when that radius is cold. Alternatively, the head can retain positive mass near the colder allowed saddle itself. The corollary does not decide whether either option admits an affordable exact inverse; it shows why a positive design with only canonical-size weights and this warmer support cannot do so.
