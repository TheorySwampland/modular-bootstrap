# Global behavior of the cusp completion

The atom-preserving cusp completion has a global polynomially weighted $L^2$ tail bound. It nevertheless cannot support a finite-stage positive replacement procedure on a smooth canonical background. Removing the Eisenstein component creates negative density spikes on every open rapidity interval of spin one. Their Poisson averages diverge logarithmically. A compact $L^2$ correction seed, including the correction from the local Neumann solve, cannot cancel these spikes outside its own support.

This is a pointwise obstruction at a fixed charge. An arbitrarily large but locally bounded Cardy density does not remove it. The theorem does not exclude a coordinated infinite construction whose corrections cease to belong to the stated finite-seed class.

There is a second global obstruction in the scalar row. A vacuum-free modular scalar discrepancy with an integrable second cumulative primitive must be continuous. In particular, exact scalar rounding that preserves mass and first moment in sufficiently fine cells cannot already be modular, regardless of how many cusp forms are added. The general nonlinear node-motion method is not excluded, because its motions need not stay within those cells.

The [entry](../ENTRY.md) was reread in full. The exact cusp completion and its spectral normalization are taken from [cusp localization](cusp-localization.md); the canonical kernel bound is an accepted input from [the supplied paper](../input/README.md). The weighted tail estimate and the logarithmic obstruction below are new deductions. The `pair_theory` helper developed the scalar completion and integrable-second-primitive argument, whose complete proof is included here.

## The global weighted bound

Let $\sigma$ be a finite signed seed supported in finitely many nonzero integer-spin rows and in $E\le B$, with $B\ge1$. Set

$$
M_\sigma=\sum_{j\ne0}\|\sigma_j\|_{\rm TV},
\qquad
D_\sigma=\sum_{j\ne0}d(|j|)\|\sigma_j\|_{\rm TV}
\le2\sqrt B\,M_\sigma.
\tag{1}
$$

For an output spin $J\ne0$, write $k=|J|$ and $E=k\cosh u$. The continuous companion of the pure-cusp completion is

$$
h^\sigma_J(u)=(Q\sigma)_J(k\cosh u)
-(\mathcal E\sigma)_J(u),
\tag{2}
$$

in addition to the direct seed $\sigma_J$. Its scalar row is identically zero. The two terms obey

$$
\begin{aligned}
|(Q\sigma)_J(E)|
&\le C\sqrt B\log(2+B)M_\sigma\sqrt E,\\
\|(\mathcal E\sigma)_J\|_{L^2(\mathbb R)}
&\le C\,d(k)D_\sigma.
\end{aligned}
\tag{3}
$$

The first estimate is the canonical compact-seed kernel bound. The second is Minkowski's inequality applied to [cusp localization, equation (37)](cusp-localization.md). The extension in rapidity is even.

For $s>2$, define

$$
\|h\|_{X_s}^2=
\sum_{J\ne0}\int_0^\infty
(1+|J|\cosh u)^{-s}|h_J(u)|^2\,du.
\tag{4}
$$

Then

$$
\boxed{
\|h^\sigma\|_{X_s}
\le C_s\sqrt B\log(2+B)M_\sigma.
}
\tag{5}
$$

Indeed, the squared canonical term is bounded by a constant times
$\sum_{k\ge1}k^{1-s}\int_0^\infty(\cosh u)^{1-s}du$.
For the Eisenstein term, use $(1+E)^{-s}\le(1+k)^{-s}$ and $d(k)^2\le4k$ in (3).

There is also an explicit energy-tail estimate:

$$
\boxed{
\|\mathbf1_{\{E\ge R\}}h^\sigma\|_{X_s}
\le C_s\sqrt B\log(2+B)M_\sigma
(1+R)^{1-s/2},
\qquad R\ge1.
}
\tag{6}
$$

For the Eisenstein part, split $k\le R$ and $k>R$. The first range contributes at most $R^{-s}\sum_{k\le R}d(k)^2=O(R^{2-s})$ to the squared norm; the second contributes $O(\sum_{k>R}k^{1-s})$. For the canonical part, split further at $k=R/2$. When $k\le R/2$ and $E\ge R$, the denominator in $d\omega_J=dE/\sqrt{E^2-J^2}$ is comparable to $E$. The other ranges are bounded by the full-row integral already used in (5).

These estimates imply absolute thermal convergence, including the entire spin sum. Directly, the Eisenstein term on row $J$ has thermal variation at most

$$
C\,d(k)D_\sigma
\left[\int_0^\infty e^{-4\pi yk\cosh u}\,du\right]^{1/2}
=C\,d(k)D_\sigma\sqrt{K_0(4\pi yk)}.
\tag{7}
$$

The right side is summable in $J$ for every $y>0$. The canonical term has the polynomial estimate in (3). Thus the completion remains exactly modular and physically thermally convergent. The issue is the sign of its density.

## The arithmetic mean behind the singularity

Put

$$
F(r)=\frac1{\zeta(1+2ir)},
\qquad f(r)=|F(r)|^2,
\qquad
g(r)=\frac{\coth(\pi r)}r f(r).
\tag{8}
$$

The value $g(0)$ is interpreted by continuity and equals $4/\pi$. At large $|r|$, $g(r)=f(r)/|r|$ up to an integrable exponentially decaying term. The reciprocal-zeta estimate gives $g\in L^2(\mathbb R)$.

For every real frequency $\xi$, the mean

$$
\mathsf M_\xi(f)=
\lim_{R\to\infty}\frac1R\int_0^R f(r)e^{i\xi r}\,dr
\tag{9}
$$

exists. If $q=e^{\xi/2}$ is irrational, it is zero. If $q=A/B$ is a positive rational in lowest terms, it equals

$$
\boxed{
C(q)=
\frac{\zeta(2)}{\zeta(4)}
\frac{\mu(A)\mu(B)}{AB}
\prod_{p\mid AB}(1+p^{-2})^{-1}.
}
\tag{10}
$$

Here $\mu$ is the Möbius function, and $C(q)=0$ when $A$ or $B$ is not squarefree. Define $C(q)=0$ also for irrational $q>0$. In particular,
$C(1)=\zeta(2)/\zeta(4)>0$ and $C(q)=C(q^{-1})$.

A proof on the boundary line $\Re s=1$ is needed; absolute expansion of $1/|\zeta|^2$ there would not be valid. The classical Mertens bound

$$
\left|\sum_{n\le x}\mu(n)\right|
\le Cx e^{-c\sqrt{\log x}}
\tag{11}
$$

is available, for example, in [Lee–Leong, Theorem 1.1](https://arxiv.org/html/2208.06141v4). Partial summation gives, uniformly for $0\le r\le R$,

$$
\left|
F(r)-\sum_{n\le X}\frac{\mu(n)}n e^{-2ir\log n}
\right|
\le C(1+R)(1+\sqrt{\log X})e^{-c\sqrt{\log X}}.
\tag{12}
$$

Choose $X=\exp(A\log^2(R+2))$ with a sufficiently large fixed $A$. The error in (12) is $O(R^{-2})$.

For a finite Dirichlet polynomial, [Montgomery–Vaughan, Corollary 3](https://personal.science.psu.edu/rcv4/personal/Publications/s2-8-1-73.pdf) gives

$$
\int_0^R\left|\sum_n a_n e^{-2ir\log n}\right|^2dr
=R\sum_n|a_n|^2+O\!\left(\sum_n n|a_n|^2\right).
\tag{13}
$$

Apply (13) to $N<n\le X$ with $a_n=\mu(n)/n$. Its error is $O(\log X)=O(\log^2R)$, even though $X$ is large. Combining (12) and (13) proves

$$
\limsup_{R\to\infty}\frac1R\int_0^R
\left|F(r)-\sum_{n\le N}\frac{\mu(n)}n e^{-2ir\log n}\right|^2dr
\le\sum_{n>N}\frac{\mu(n)^2}{n^2}
\longrightarrow0.
\tag{14}
$$

Thus $F$ is approximated in mean square by the stated Dirichlet polynomials, and $f=|F|^2$ is approximated in mean absolute value by their squared moduli. Taking any fixed Fourier mean is legitimate in this topology. For $q=A/B$, the surviving pairs have indices $Ak,Bk$ and give

$$
\sum_{k\ge1}\frac{\mu(Ak)\mu(Bk)}{ABk^2}.
\tag{15}
$$

Its absolutely convergent Euler product is (10). For an irrational $q$, no pair survives. This proves (9)–(10).

The same argument gives a useful logarithmic Abel limit. If $S$ is any finite real cosine polynomial and

$$
a_S(u)=
\lim_{R\to\infty}\frac1R
\int_0^R f(r)S(r)\cos(ru)\,dr,
\tag{16}
$$

then

$$
\boxed{
\lim_{\epsilon\downarrow0}
\frac{\displaystyle
\int_{\mathbb R}e^{-\epsilon|r|}
g(r)S(r)\cos(ru)\,dr}
{\log(1/\epsilon)}
=2a_S(u).
}
\tag{17}
$$

To prove it, let the cumulative integral in (16) be $a_S(u)R+o(R)$ and integrate by parts against $e^{-\epsilon r}/r$ on $r\ge1$. The main term is $a_S(u)\log(1/\epsilon)+O(1)$; the remainder is $o(\log(1/\epsilon))$. The negative half-line doubles the result. The interval near zero and the difference between $\coth(\pi r)$ and $1$ contribute only bounded terms.

## A dense set of positive logarithmic averages

Let the seed be a nonzero finite positive atomic measure in nonzero-spin rows:

$$
\sigma_{\rm at}=
\sum_{\ell=1}^{L}m_\ell
\delta_{(j_\ell,\ |j_\ell|\cosh v_\ell)},
\qquad m_\ell>0,\quad j_\ell\ne0,\quad v_\ell\ge0.
\tag{18}
$$

The spin-one Eisenstein inverse is

$$
(\mathcal E\sigma_{\rm at})_1(u)
=\int_{\mathbb R}g(r)S(r)\cos(ru)\,dr,
\qquad
S(r)=\sum_{\ell=1}^{L}
m_\ell\tau_{ir}(|j_\ell|)\cos(rv_\ell).
\tag{19}
$$

The integral is an $L^2$ inverse. Each divisor sum $\tau_{ir}(j)$ is a finite even exponential polynomial with nonnegative coefficients. Hence

$$
S(r)=\sum_{b\in\mathcal V}w_b\cos(br),
\qquad
\mathcal V\subset[0,\infty)\ \text{finite},
\qquad w_b>0.
\tag{20}
$$

There is some $u_*\in\mathcal V$ for which

$$
a_S(u_*)>0.
\tag{21}
$$

Indeed, $\mathsf M(fS^2)>0$. One direct proof uses (14): the mean-square function $FS$ has a nonzero Fourier coefficient at its largest exponential frequency $\max\mathcal V$. That coefficient comes only from the corresponding term of $S$ and the $n=1$ term of $F$. Its squared mean norm is therefore positive. But
$\mathsf M(fS^2)=\sum_b w_b a_S(b)$, and every $w_b$ is positive, proving (21).

By (10),

$$
a_S(u)=\frac12\sum_{b\in\mathcal V}w_b
\left[
C(e^{(u-b)/2})+C(e^{(u+b)/2})
\right].
\tag{22}
$$

Record the finitely many primes dividing the numerators or denominators of those numbers $e^{(u_*\pm b)/2}$ that are rational. Choose distinct primes $p,q$ outside this finite set. Equation (10) then gives

$$
\boxed{
a_S\!\left(u_*+2\log\frac pq\right)
=\frac{C(p/q)}{C(1)}a_S(u_*)>0.
}
\tag{23}
$$

The factorization applies to each rational term of (22), because $p,q$ are new primes. Irrational terms stay irrational after multiplication by $p/q$. The sign is positive since $\mu(p)\mu(q)=1$.

Ratios of distinct primes outside any fixed finite set are dense in $(0,\infty)$: the [prime number theorem](https://dlmf.nist.gov/27.12.E5) supplies a prime in every fixed relative interval about a sufficiently large multiple of another prime. Thus the arguments in (23) form a dense subset of the real rapidity line, and in particular of $(0,\infty)$. Semiprime integer multipliers also give such points arbitrarily far out.

At every positive point $u_0$ obtained in (23), the Poisson average of the inverse in (19) satisfies

$$
\boxed{
(P_\epsilon*(\mathcal E\sigma_{\rm at})_1)(u_0)
=2a_S(u_0)\log(1/\epsilon)
+o(\log(1/\epsilon))
\longrightarrow+\infty,
}
\tag{24}
$$

where $P_\epsilon(u)=\epsilon/[\pi(\epsilon^2+u^2)]$. Its Fourier multiplier is $e^{-\epsilon|r|}$, so this is exactly (17).

Because $(\mathcal E\sigma_{\rm at})_1\in L^2(\mathbb R)$, (24) implies that it is essentially unbounded above on every neighborhood of $u_0$. If it were bounded above by $M$ on one such neighborhood, the local part of its Poisson average would be at most $M$, while the exterior contribution is $O(\epsilon)$ by Cauchy–Schwarz. This contradicts (24).

The canonical term $(Q\sigma_{\rm at})_1$ is smooth on compact rapidity intervals. Therefore:

$$
\boxed{
\text{The continuous companion }
h^{\sigma_{\rm at}}_1
\text{ is essentially unbounded below on every open }
I\subset(0,\infty).
}
\tag{25}
$$

Only the logarithmic Poisson asymptotic is asserted; a pointwise asymptotic at each singularity is unnecessary. The conclusion concerns genuine density negativity on sets of positive measure, not values assigned at isolated points.

## Why the local correction cannot repair the exterior

Let $h_j(v)\,dv$ be any compactly supported $L^2$ seed in finitely many nonzero-spin rows. It may have either sign. Its spin-one Eisenstein response is globally bounded:

$$
\boxed{
\|(\mathcal Eh)_1\|_\infty
\le C\sum_{j\ne0}d(|j|)\|h_j\|_{L^2}.
}
\tag{26}
$$

Indeed, its Fourier expression is a product of
$g(r)\tau_{ir}(|j|)\in L^2(\mathbb R)$ and the cosine transform of $h_j$, which is also in $L^2$. Their product is integrable. Fourier inversion and Cauchy–Schwarz give (26).

The induced canonical response $Qh$ is smooth and locally bounded because the seed is compact. The direct term $h_1$ vanishes outside its compact support. Consequently, outside that support the companion of
$C_{\sigma_{\rm at}+h}$ remains essentially unbounded below on every open spin-one rapidity interval.

Suppose a background has a locally bounded spin-one density there. Then

$$
\boxed{
\text{The background plus }
C_{\sigma_{\rm at}+h}
\text{ cannot be a positive measure.}
}
\tag{27}
$$

Choose an open interval beyond the support of $h$ and all direct seed atoms. On that interval the background, $Qh$, and the canonical atom response are bounded, while (25)–(26) force the total continuous density below zero.

This applies directly to the finite-window interpolation in [cusp localization, equations (40)–(43)](cusp-localization.md). Its correcting seed is compact and $L^2$. Enlarging the protected collection by any finite collection of earlier windows does not change the conclusion. Pairing spins $j$ and $-j$ also does not help: the coefficients in (20) remain positive.

The same-charge Gevrey canonical background has smooth, locally bounded densities on every open physical row, so it satisfies the hypothesis of (27). A large Cardy reserve changes the local bound but cannot dominate an unbounded negative spike. If the direct and correction seeds are constrained to lie above a gap $g>1$, (25) already forces a nonzero induced continuum in the forbidden spin-one interval $1<E<g$.

Thus the polynomial bound (5) is real but is not the type of bound needed for a positive finite-stage globalization. A norm estimate cannot replace the missing pointwise lower bound here.

## Scalar completion and scattering

A physical scalar atom has a canonical completion with **zero cusp component**. Unfolding against a cusp form integrates its vanishing $x$-average. For a scalar atom at $t>0$, the scalar measure of this noncuspidal completion is

$$
\delta_t-\delta_0+Q_{00}(E,t)\frac{dE}{E},
\tag{28}
$$

where

$$
\boxed{
Q_{00}(E,t)=
\sum_{m\ge1}\frac{\varphi(m)}m
\left[
\cos\!\left(\frac{4\pi\sqrt{Et}}m\right)-1
\right].
}
\tag{29}
$$

Here $\varphi(m)$ is Euler's totient. The kernel is strictly negative for $E,t>0$. Every nonzero output row has only the smooth canonical density $Q_{J,0}$ and no induced atoms. Thus scalar atom insertion does not itself force an atomic Narain tower or light nonzero-spin states. The induced scalar continuum and threshold coefficient are the actual obligations.

Finite compact scalar completions have locally bounded nonzero-row densities. They therefore cannot cancel the unbounded negative spikes in (25).

For $1/2<\Re q<1$, direct Mellin integration gives

$$
\begin{aligned}
\int_0^\infty E^{-q}Q_{00}(E,t)\frac{dE}{E}
&=K(q)t^q,\\
K(q)
&=2(4\pi)^{2q}\Gamma(-2q)\cos(\pi q)
\frac{\zeta(2q)}{\zeta(1+2q)}\\
&=\boxed{2^{2q}\frac{\zeta(2q)}{\zeta(-2q)}}.
\end{aligned}
\tag{30}
$$

To obtain the first expression, substitute $x=4\pi\sqrt{Et}/m$ in each term of (29) and use
$\int_0^\infty(\cos x-1)x^{-2q-1}dx=\Gamma(-2q)\cos(\pi q)$.
The arithmetic sum is
$\sum_m\varphi(m)m^{-1-2q}=\zeta(2q)/\zeta(1+2q)$.
The zeta functional equation gives the last expression.

In particular, $K(q)K(-q)=1$. This is an involutive **Mellin scattering law**, with the associated symmetrization defined only where the transforms and origin terms have been specified. It does not assert convergence of an ordinary iterated kernel integral $Q_{00}^2$ on arbitrary measures. A Neumann solve on a small interval therefore supplies no unrestricted whole-axis inverse.

## An integrable second primitive excludes scalar atoms

Let $F$ be a smooth exactly modular, vacuum-free reduced function, supported in the physical cone and absolutely thermally convergent. Let $D$ be its signed scalar measure. Assume:

* $D(\{0\})=0$.
* Near zero, $dD(E)=f_0(E)\,dE$ with $f_0\in C^1$.
* Its second cumulative primitive

    $$
    C(E)=\int_{[0,E]}(E-t)\,dD(t)
    \tag{31}
    $$

    belongs to $L^1(0,\infty)$.

Then $D$ has no atoms. More precisely,

$$
\boxed{
dD(E)=H(E)\frac{dE}{E},
\qquad
H(E)=\int_0^\infty C(t)\,
\partial_t^2Q_{00}(E,t)\,dt,
}
\tag{32}
$$

where $H$ is continuous, $H(E)=O(E^2)$ at zero, and $H(E)=O(E)$ at infinity.

Here is a proof that retains the boundary terms. Distributional integration by parts gives

$$
\int e^{-2\pi yE}\,dD(E)
=(2\pi y)^2\int_0^\infty C(E)e^{-2\pi yE}\,dE.
\tag{33}
$$

There are no origin terms because the threshold atom is absent and $C(0)=C'(0)=0$. The scalar Fourier coefficient of the reduced function is therefore $O(y^{5/2})$ as $y\downarrow0$. At the modular cusp it is $O(y^{-1/2})$, by the assumed density near zero. The nonzero-spin rows are exponentially small there.

Define the distributional Mellin transform

$$
\mathcal D(q)=q(q+1)
\int_0^\infty C(E)E^{-q-2}\,dE,
\qquad -2<\Re q<1.
\tag{34}
$$

The integral is absolute in this strip. It is the Mellin transform of $D=C''$ in its distributional sense; ordinary absolute convergence of $\int E^{-q}\,dD$ at infinity is not assumed.

Eisenstein unfolding first applies for $1<\Re s<3/2$. Its constant-term integral is

$$
\int_0^\infty F_0(y)y^{s-2}\,dy
=\Gamma(q)(2\pi)^{-q}\mathcal D(q),
\qquad q=s-\frac12.
\tag{35}
$$

Equation (33) justifies this identity without interchanging a polynomial Mellin weight with the absolute Cardy measure. The Eisenstein functional equation
$E_s=[\Xi(2s-1)/\Xi(2s)]E_{1-s}$
then gives

$$
\boxed{\mathcal D(q)=K(q)\mathcal D(-q)}
\tag{36}
$$

on the common strip $|\Re q|<1$, interpreted meromorphically. This is the same normalization as (30).

The unfolding is legitimate for the full function: modularity and its cusp decay make $F$ bounded on the modular surface, and the integral against $E_s$ is absolute for $1<\Re s<3/2$. Its continuation agrees with the constant-term Mellin integral on the common strip. No independent arbitrary scalar sequence is presumed to satisfy this identity. The small-$y$ bound from (33) also removes the possible constant spectral residue at $s=1$.

The $C^1$ condition at the origin gives

$$
C(E)=\tfrac12 f_0(0)E^2+O(E^3).
\tag{37}
$$

Thus (34) continues to $-2<\Re q<2$, with only a possible simple pole at $q=1$. But

$$
\mathcal D(-q)=q(q-1)
\int_0^\infty C(t)t^{q-2}\,dt.
\tag{38}
$$

The last integral is analytic near $q=1$. Its factor $q-1$ cancels the simple pole of $K(q)$ there. Equation (36) therefore forces $f_0(0)=0$, removing the possible pole in (34). Now $C(E)=O(E^3)$ at zero, and (34) is an actual absolutely convergent integral throughout $-2<\Re q<2$.

Direct differentiation of (29) proves

$$
\boxed{
|\partial_t^2Q_{00}(E,t)|
\le C\min\{E^2,E/t\}.
}
\tag{39}
$$

For a cosine with argument $z=4\pi\sqrt{Et}/m$, the second derivative is
$[z\sin z-z^2\cos z]/(4t^2)$.
The numerator is $O(z^4)$ at zero and $O(z^2)$ for $z\ge1$. Sum the resulting $E^2/m^4$ and $E/(tm^2)$ bounds using $\varphi(m)/m\le1$. Equation (39) proves all stated continuity and growth properties of $H$ in (32); $\int|C(t)|\,dt/t$ is finite by the origin estimate and $C\in L^1$.

For $1<\Re q<2$, the differentiated Mellin integral is absolutely convergent. Equations (30) and (39) give

$$
\begin{aligned}
\int_0^\infty E^{-q}H(E)\frac{dE}{E}
&=K(q)q(q-1)\int_0^\infty C(t)t^{q-2}\,dt\\
&=K(q)\mathcal D(-q)
=\mathcal D(q).
\end{aligned}
\tag{40}
$$

The differentiated version of (30) follows either by analytic continuation after its linear term is removed or by direct Mellin integration of the derivative. Its absolute majorant is a constant times $|C(t)|t^{\Re q-2}$. Mellin uniqueness on any vertical line in $1<\Re q<2$, for the distribution $C''$, proves (32).

This proof uses the scalar scattering equation of the **full** modular function. Changes in nonzero-spin rows or arbitrary infinite cusp additions cannot evade it.

## Consequence for exact cell rounding

Suppose two exactly modular spectra have the same polar vacuum and no scalar threshold discrepancy. Suppose their scalar difference is obtained by replacing each cell by integral atoms while preserving the cell's mass and first energy moment. If the cell length is $\ell_n$ and its mass is $M_n$, its second primitive vanishes outside that cell and satisfies

$$
\int_{\text{cell }n}|C(E)|\,dE
\le2M_n\ell_n^2.
\tag{41}
$$

Therefore

$$
\sum_nM_n\ell_n^2<\infty
\tag{42}
$$

places the discrepancy in the class excluded by (32), provided its near-origin density has the stated regularity. Unit-mass cells in a smooth Cardy tail meet (42): their lengths decrease exponentially in $\sqrt E$, so the sum of their squared lengths is finite. A finite compact prefix with matching mass and first moment does not change this conclusion.

Thus a continuous scalar row cannot be made integral by an already modular replacement of this precise form. The obstruction is to the globally summable second primitive, not to a bounded first cumulative error alone. Signed combinations of Narain theta functions can cancel their leading scalar counting term while retaining atomic scalar discrepancies, so that weaker hypothesis would be insufficient.

The nonlinear node-motion method in [canonical initialization](canonical-initialization.md) permits movements much larger than the original quantile-cell widths. Its corrected scalar second primitive need not lie in $L^1$. The present theorem therefore does not disprove that method or supply a bound on the integral extremal gap.

## Scope of the obstruction

The theorem excludes finite positive atomic insertions with compact $L^2$ balancing seeds while the Eisenstein data are held fixed. It does not exclude an infinite atomic arrangement with coordinated noncompact corrections, a background that already contains matching unbounded densities, or a construction that changes the Eisenstein data at the same time.

Adding the exact noncuspidal completion back cancels the logarithmic term and restores the smooth canonical kernel $Q$. That is the full canonical completion already used in the supplied repair construction. Its continuum is polynomially bounded pointwise, but scalar data and finite initialization must then be controlled again.

The distinction is structural: the pure-cusp projection preserves atoms locally, but the removed continuous spectrum carried the cancellation needed for a globally controlled sign.
