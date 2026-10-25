# Compact modular accuracy from a finite jet

An exact mixed crossing jet of sufficiently large finite order forces an integer truncation of the witness to satisfy crossing exponentially accurately on any fixed compact region of the upper half-plane. The bound is $C\exp(Aa-cN)$, where $N$ is the available odd jet order and the positive constants depend on the region and a fixed lower gap, not on the charge or the witness. Consequently a strict positive nonlocal functional with a controlled norm on such a region gives a quantitative finite-jet obstruction.

The essential input is the globally positive odd-Laguerre polynomial in [positive thermal truncation](positive-laguerre-truncation.md). It supplies a hotter cap for the truncated measure and growing moment bounds for the discarded tail. Neither a hotter cap for the original finite witness nor an approximation of a hot exponential by finitely many moments is assumed. The [entry](../ENTRY.md) was reread in full. No existing upper certificate is compiled or rechecked here, and no new gap slope or all-order feasibility is claimed.

## Statement

Fix $u_0>1$ and a compact physical moduli set $K\subset\{(x,y)\in\mathbb R^2:y>0\}$. There are constants $N_0,C,A,c>0$ with the following property. Let $a\ge2$, let $N\ge N_0$ be odd, and let $\mu$ be a finite positive primary measure supported on

$$
u=4\pi E\ge u_0,\qquad E\ge |J|,\qquad J\in\mathbb Z.
\tag{FJMA-1}
$$

Assume its complete reduced crossing defect has zero mixed jet through total order $N$ at $(x,y)=(0,1)$. Keep the complete unit vacuum and restrict only the primary measure:

$$
\mu^{\le N}=\boldsymbol1_{u\le4N}\mu,\qquad
F^{\le N}(x,y)=\sqrt y\left[V_a(x,y)+\int e^{-2\pi yE+2\pi ixJ}\,d\mu^{\le N}\right],
\tag{FJMA-2}
$$

where $V_a(x,y)=e^{2\pi ay}(1-e^{-2\pi y+2\pi ix})(1-e^{-2\pi y-2\pi ix})$. Write $\mathcal D^{\le N}=F^{\le N}-F^{\le N}\circ S$. Then

$$
\boxed{\sup_{(x,y)\in K}|\mathcal D^{\le N}(x,y)|
\le C e^{Aa-cN}.}
\tag{FJMA-3}
$$

The same bound, with possibly different constants, holds on a fixed complex neighborhood of $K$. The truncation preserves integer multiplicities when present, positivity, integer spin, the original lower gap, and the unit vacuum. No requirement that its minimum energy be unchanged is needed.

The proof gives choices for these constants through a finite chain of neighborhoods. It is not a claim that those constants are small. For a nonodd available order, use its largest odd suborder.

## Positive truncation input

Fix a temperature $0<t<1$. The companion theorem supplies constants $C_t,N_t$ depending also on $u_0$. Choose

$$
0<\eta<\frac{(1-t)^2}{4},\qquad M=\lfloor\eta N\rfloor.
\tag{FJMA-4}
$$

For all sufficiently large odd $N$, uniformly in $a\ge2$ and the witness,

$$
\begin{aligned}
\int e^{-2\pi tE}\,d\mu^{\le N}&\le C_t e^{2\pi a/t},\\
\int_{u>4N}u^k e^{-u/2}\,d\mu
&\le C_t e^{2\pi a/t}(4N)^k e^{-2(1-t)N},
\qquad 0\le k\le M.
\end{aligned}
\tag{FJMA-5}
$$

All required orders are independent of $a$. In detail, these are (PLT-14) and (PLT-20), using the complete vacuum budget $B_a(z)\le(1+t)e^{2\pi a/t}/(4t)$ and the strict inequality in (FJMA-4). The hypotheses follow from the genuine thermal subjets of the assumed mixed jet.

## Local analytic estimate

Put $w=y-1$ and regard $(x,w)$ as independent complex variables. The local $S$ map is

$$
D=x^2+(1+w)^2,\qquad x_S=-x/D,\qquad
y_S-1=(-w-w^2-x^2)/D.
\tag{FJMA-6}
$$

The primary crossing column is $K_{E,J}=\sqrt y\,e^{-2\pi yE+2\pi ixJ}-\sqrt{y_S}\,e^{-2\pi y_SE+2\pi ix_SJ}$. For a power series, use the coefficient majorant obtained by taking absolute values of its coefficients and replacing both variables by a nonnegative scalar $r$. For $0\le r<1/4$, define

$$
Q(r)=\frac{r+r^2}{1-2r-2r^2},\qquad
C_0(r)=\frac{2}{(1-r)(1-2r-2r^2)}.
\tag{FJMA-7}
$$

The coefficient majorant of $e^{u/2}K_{E,J}$ is bounded coefficientwise by $C_0(r)\exp[uQ(r)]$. To verify this, $D^{-1}$ is majorized by $(1-2r-2r^2)^{-1}$. Equation (FJMA-6) then bounds the sum of the two transformed phase deviations by $uQ(r)$, using $2\pi|J|\le u/2$. The direct phase is bounded by $ur\le uQ(r)$. The two analytic square-root prefactors are majorized by $C_0(r)$. All these majorants have nonnegative coefficients, and $Q(0)=0$.

Let $\mathcal J_M$ denote Taylor truncation through total degree $M$. Since the $k$th exponential term has degree at least $k$, the preceding coefficientwise bound gives, on $|x|,|w|\le r$,

$$
|\mathcal J_M K_{E,J}(x,w)|
\le e^{-u/2}C_0(r)\sum_{k=0}^M\frac{u^kQ(r)^k}{k!}.
\tag{FJMA-8}
$$

The complete original jet vanishes. Therefore $\mathcal J_M\mathcal D^{\le N}$ is the negative of the removed tail's crossing polynomial. Applying (FJMA-5) to the finite sum in (FJMA-8) yields

$$
\sup_{|x|,|w|\le r}|\mathcal J_M\mathcal D^{\le N}|
\le C_tC_0(r)\exp\left[\frac{2\pi a}{t}-\{2(1-t)-4Q(r)\}N\right].
\tag{FJMA-9}
$$

There is no integration of an uncontrolled hot exponential over the original tail: only the moments through $M$ enter this calculation.

Choose $R\in(0,1/4)$ so small that $Q(R)\le(1-t)/4$, and put $r=R/2$. On the complex polydisc of radius $R$, both direct and transformed coordinates satisfy $\operatorname{Re}y-|\operatorname{Im}x|>t$. Indeed the direct loss is at most $2R$, and the transformed loss is at most $2Q(R)$. The strict margin also fixes the analytic square-root branches. The hotter cap in (FJMA-5) and the elementary vacuum bound imply

$$
\sup_{|x|,|w|\le R}|\mathcal D^{\le N}(x,w)|
\le C_t' e^{2\pi a/t}.
\tag{FJMA-10}
$$

For the vacuum bound, the real parts of the direct and transformed heights are at most $1+2Q(R)\le1/t$, and their null factors are bounded. Cauchy's estimate on this polydisc bounds the Taylor remainder at radius $r=R/2$ by

$$
C_t'e^{2\pi a/t}\sum_{n>M}(n+1)2^{-n}
\le C_t''e^{2\pi a/t}(M+2)2^{-M}.
\tag{FJMA-11}
$$

In (FJMA-9), $4Q(r)\le1-t$. Combining the low polynomial and high remainder proves, for some $c_0>0$ independent of $a,N,\mu$,

$$
\boxed{\sup_{|x|,|w|\le r}|\mathcal D^{\le N}(x,w)|
\le C_t'''e^{2\pi a/t-c_0N}.}
\tag{FJMA-12}
$$

For example, after increasing the order threshold, one may take any $c_0<\min\{1-t,\eta\log2/2\}$. The use of a small linear fraction $M$ is essential: a bound on an arbitrarily normalized derivative of order comparable to $N$ would not follow just by quoting the tail moment estimate.

## Propagation to a compact moduli set

Choose $t$ smaller than $1$ and the minimum of $y$ and $y/(x^2+y^2)$ on $K$. The physical domain

$$
\mathcal U_t=\{y>t,\quad x^2+y^2<y/t\}
\tag{FJMA-13}
$$

is convex: it is the intersection of a half-plane and a disk. The compact convex hull $Q_K$ of $K\cup\{(0,1)\}$ is contained in this domain. Its strict margin permits a fixed complex neighborhood on which both direct and transformed points satisfy $\operatorname{Re}y-|\operatorname{Im}x|>t$. On that neighborhood, (FJMA-5), the bounded coordinate heights, and the full vacuum expression give

$$
|\mathcal D^{\le N}|\le C_K e^{A_Ka}.
\tag{FJMA-14}
$$

Choose $h>0$ so that every complex polydisc of radius $4h$ centered in $Q_K$ lies in this neighborhood, and $h\le r$ from (FJMA-12). Join $(0,1)$ to each point of $K$ by a segment, subdivided into steps of length at most $h$ in the maximum norm. The number of steps is bounded by a finite $L_K$ independent of $a,N$.

The required propagation inequality is elementary. If a holomorphic function is bounded by $\mathcal M$ on a polydisc of radius $4h$ and by $\varepsilon\le\mathcal M$ on its concentric polydisc of radius $h$, then it is bounded by $\sqrt{\varepsilon\mathcal M}$ on radius $2h$. Apply the one-variable annular maximum principle to $\log|f(c+\zeta v)|$ on each complex radial line; logarithmic interpolation between radii $h$ and $4h$ gives exponent $1/2$ at $2h$. The polydisc of radius $h$ about the next center lies inside this radius-$2h$ polydisc.

After at most $L_K$ steps, the bound is $\mathcal M^{1-2^{-L_K}}\varepsilon^{2^{-L_K}}$. Enlarge the constants so that (FJMA-14) and (FJMA-12) have the common prefactor $C_Ke^{A_Ka}$. The result is

$$
|\mathcal D^{\le N}|
\le C_Ke^{A_Ka-c_0 2^{-L_K}N}
\tag{FJMA-15}
$$

on $K$, and on a smaller fixed complex neighborhood of it. This proves (FJMA-3). Only the cutoff measure is continued; its hotter cap was supplied before propagation.

## Quantitative finite obstruction

Here is a precise consequence for a proposed nonlocal exclusion. Let $\mathcal A_a$ be a real linear functional on the relevant analytic functions with a bound

$$
|\mathcal A_a[F]|\le\Lambda_a\sup_K|F|.
\tag{FJMA-16}
$$

One may instead use the fixed complex neighborhood just proved. This accommodates derivatives when their Cauchy norm cost is included in $\Lambda_a$. Suppose its full primary response and complete vacuum satisfy

$$
\mathcal A_a[K_{E,J}]\ge0\quad(E\ge g,\ E\ge|J|,\ J\in\mathbb Z),\qquad
\mathcal A_a[C_a]=m_a>0,
\tag{FJMA-17}
$$

where $g\ge u_0/(4\pi)$ and $C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0}$. The cutoff still satisfies $E\ge g$, $E\ge|J|$, and $J\in\mathbb Z$, so its positive primary part gives $\mathcal A_a[\mathcal D^{\le N}]\ge m_a$. Equations (FJMA-3) and (FJMA-16) contradict this whenever

$$
\boxed{C\Lambda_a e^{Aa-cN}<m_a.}
\tag{FJMA-18}
$$

Thus such a strict nonlocal exclusion rules out exact finite jet feasibility once

$$
N>\frac{Aa+\log(C\Lambda_a/m_a)}{c},\qquad N\ge N_0,
\tag{FJMA-19}
$$

with the odd-order convention retained. If the compact region is fixed and $\log(\Lambda_a/m_a)=O(a)$, a linear order $N=O(a)$ suffices. This conclusion is conditional on the stated global primary sign and norm estimates for the actual functional; it does not assign them to an unexamined boundary-supported or charge-dependent-contour certificate.

The theorem supplies a quantitative finite obstruction rather than an explicit optimized odd-Laguerre polynomial for every supplied functional. It leaves all-order feasibility and the sharp integral gap unresolved. It also remains consistent with [finite-jet thermal escape](finite-jet-thermal-escape.md): the untruncated witness may have unbounded hot mass beyond $E=N/\pi$, while positivity and the discarded-tail moment bounds control its integer truncation.

## Approximate input

The same argument also quantifies the approximate hierarchy. Replace exact vanishing by the raw derivative bounds

$$
|\partial_x^p\partial_y^q\mathcal D(0,1)|\le\varepsilon,
\qquad p+q\le N,\qquad 0\le\varepsilon\le1.
\tag{FJMA-20}
$$

These are unnormalized derivative errors. They do not acquire an uncontrolled factor with $N$ when forming the weighted Laguerre budget. In fact, put $y(z)=(1+z)/(1-z)$. The exact generating identity gives

$$
\frac{\mathcal D(0,y(z))}{2\sqrt{1-z^2}}
=\sum_{n\text{ odd}}\epsilon_n z^n,
\qquad
\epsilon_n=A_{a,n}+\int e^{-u/2}L_n(u)\,d\mu.
\tag{FJMA-21}
$$

For coefficients through degree $N$, the Taylor polynomial of $\mathcal D(0,y)$ through degree $N$ gives the exact same composition. Its coefficient majorant is $\varepsilon\sum_{k=0}^N|y-1|^k/k!$. Since $y(z)-1=2z/(1-z)$ has nonnegative coefficients, evaluation of the resulting majorant at the positive $z=(1-t)/(1+t)$ yields

$$
\sum_{\substack{n\le N\\n\text{ odd}}}z^n|\epsilon_n|
\le\varepsilon C_z,\qquad
C_z=\frac{\exp[2z/(1-z)]}{2\sqrt{1-z^2}}.
\tag{FJMA-22}
$$

Consequently all truncation estimates remain valid with $B_a(z)$ replaced by $B_a(z)+C_z\varepsilon$. This is the approximate-residual extension of the companion positive polynomial theorem. Its hotter cap is still bounded by $C_t e^{2\pi a/t}$ for $\varepsilon\le1$.

The low Taylor polynomial in (FJMA-9) now also contains the original defect, whose absolute value on radius $r$ is at most $\varepsilon e^{2r}$. Thus the local bound becomes $C_t\varepsilon+C_te^{2\pi a/t-c_0N}$. Propagating through the same chain, with $\alpha_K=2^{-L_K}>0$, and using $(s+t)^{\alpha_K}\le s^{\alpha_K}+t^{\alpha_K}$, gives

$$
\boxed{\sup_K|\mathcal D^{\le N}|
\le C e^{Aa}\left(\varepsilon^{\alpha_K}+e^{-cN}\right).}
\tag{FJMA-23}
$$

The complex-neighborhood version holds as before. At compact charge, the approximate errors $\varepsilon=1/N$ used in the integer hierarchy therefore give an explicit vanishing compact-crossing error. This statement concerns the cutoff witness and does not add a hotter bound to the original measure.

Under the functional hypotheses (FJMA-16)--(FJMA-17), approximate finite-jet feasibility is excluded whenever $C\Lambda_a e^{Aa}(\varepsilon^{\alpha_K}+e^{-cN})<m_a$. This retains the actual derivative normalization, functional norm, and vacuum margin; a polynomially small input error in a simultaneous large-charge limit is not automatically sufficient.
