# Exact integer cost for two thermal responses

Date: 2026-10-23. Status: two fixed imaginary-axis crossing equations admit an exact scalar integer optimization formula, with the full vacuum and unbounded physical domain retained. Its arithmetic correction is one continuous concave periodic profile, so no finite group table is needed. Every cost above the integer minimum is attained by a finite integer spectrum matching both equations. At large charge, the optimal shifted gap for this two-equation problem differs from its real relaxation by at most an exponentially small amount. These finite witnesses are not modular spectra and give no improvement to the physical gap bracket.

The [entry](../ENTRY.md) was read in full. This note supplies an analytically compressed special case of the [complete periodic certificate](periodic-cut-completeness.md), complementary to the [finite graph](finite-periodic-cut-graph.md) and its [resolution bound](periodic-graph-resolution.md). Unlike the general [integer cost proximity](integer-cost-proximity.md), the response error here is repaired exactly, and the minimum cost itself is computed. The fixed-family existence result is compatible with the more general [integer cusp witness](integer-cusp-witness.md); the new information is the exact finite-charge optimum and the size of the resulting gap displacement. New deductions await separate review.

## Physical pair and concavity

Fix temperatures $Y>Z>1$ and a shifted gap $g>0$. Use the positive crossing responses

$$
q(E)=h_Z(E)=e^{-2\pi E/Z}-Z e^{-2\pi ZE},
\qquad
h(E)=h_Y(E)=e^{-2\pi E/Y}-Y e^{-2\pi YE}.
\tag{1}
$$

Their exact vacuum sources are

$$
B_T(a)=T e^{2\pi aT}(1-e^{-2\pi T})^2
-e^{2\pi a/T}(1-e^{-2\pi/T})^2,
\qquad T=Y,Z.
\tag{2}
$$

Every full modular candidate obeys $\int q=B_Z$ and $\int h=B_Y$. Both responses are spin independent. A finite scalar spectrum at $J=0$ is allowed on the whole domain $E\ge g$, so this reduction loses no optimizer for the two displayed observations.

Put

$$
p=\frac ZY\in(0,1),\qquad r=ZY>1,\qquad s=Z^2>1,
\qquad v_g=e^{-2\pi g/Z}.
\tag{3}
$$

We impose the explicit sufficient cutoff

$$
2\pi g>\frac32,
\qquad
Z^3v_g^{s-1}<\frac{1-p}{s-p}.
\tag{4}
$$

For fixed $Y>Z>1$, every sufficiently large $g$ satisfies it. This condition is not asserted to be necessary, or uniform when the two temperatures coalesce.

Set $u=q(E)$ and $u_g=q(g)$. On $E\ge g$, the map $q$ is strictly decreasing from $u_g>0$ to zero, and $h$ is positive and decreasing. Thus there is a continuous function $F:[0,u_g]\to\mathbb R_{\ge0}$ with

$$
F(0)=0,\qquad F(q(E))=h(E).
\tag{5}
$$

**Concavity lemma.** Under (4), $F$ is strictly concave.

To prove it, use $v=e^{-2\pi E/Z}$, so $u(v)=v-Zv^s$ and $H(v)=v^p-Yv^r$. The derivative $u'=1-Z^3v^{s-1}$ is positive on $(0,v_g]$. The sign of $F''$ is the sign of $H''u'-H'u''$, and direct differentiation gives

$$
\begin{aligned}
H''u'-H'u''
={}&p v^{p-2}\bigl[(p-1)+Z^3(s-p)v^{s-1}\bigr]\\
&-Yr v^{r-2}\bigl[(r-1)-Z^3(r-s)v^{s-1}\bigr].
\end{aligned}
\tag{6}
$$

The first bracket is negative by (4). Since $r>s>1$, the ratio $(r-1)/(r-s)$ is greater than one, while (4) also gives $Z^3v^{s-1}<1$. The second bracket is positive. Both terms in (6) are therefore negative. Continuity at zero follows from $H(v)\to0$.

The condition $2\pi g>3/2$ makes each $h_T$ decreasing uniformly for $T>1$: its derivative is negative when $2\pi g>3\log T/(T-T^{-1})$, and $\log T/(T-T^{-1})\le1/2$. Positivity follows already from the weaker threshold with $3$ replaced by $1$.

## Exact capped integer optimum

Let $b>0$ be a prescribed $q$ source. Consider all positive integer counting measures on the complete physical domain with $\int q=b$. They may have infinitely many atoms, provided the displayed transforms converge. Define

$$
d=\frac b{u_g},\qquad n=\lfloor d\rfloor,\qquad t=\{d\}.
\tag{7}
$$

**Integer cost theorem.** The least possible hotter cost is

$$
\boxed{H_{\mathbb Z}(b;g)=n h(g)+F(tu_g).}
\tag{8}
$$

It is attained by $n$ unit primaries at $(g,0)$ and, if $t>0$, one at $(E_t,0)$, where $q(E_t)=tu_g$. The coincident primaries at $g$ have multiplicity $n$. Zero multiplicities and the residual term at $t=0$ are omitted.

Here is a proof that includes every infinite configuration. For $0\le x,y\le u_g$, concavity and $F(0)=0$ give

$$
F(x)+F(y)\ge
\begin{cases}
F(x+y),&x+y\le u_g,\\
F(u_g)+F(x+y-u_g),&x+y\ge u_g.
\end{cases}
\tag{9}
$$

The second case follows by moving mass between $x$ and $y$ toward an endpoint while keeping their sum fixed; a concave function has its minimum at an endpoint of that interval. Repeatedly applying (9) to a finite list packs all its $q$ mass into full columns $u_g$ and at most one remainder. Consequently its cost is bounded below by the expression in (8), evaluated at that list's total source.

For a countable configuration, enumerate its unit copies and apply the finite statement to each prefix. The partial sources increase to $b$. The packed-cost function in (8) is continuous at every multiple of $u_g$, since $F(0)=0$ and $F(u_g)=h(g)$. Taking the limit proves the same lower bound; infinite total cost presents no exception. The stated finite configuration attains it and is automatically locally finite and thermally summable at every positive temperature.

The positive-real optimum is

$$
H_{\mathbb R}(b;g)=d h(g).
\tag{10}
$$

Indeed, the chord bound $F(u)\ge uF(u_g)/u_g$ gives the lower bound, and real multiplicity $d$ at $g$ attains it. Hence the exact integrality penalty is

$$
H_{\mathbb Z}-H_{\mathbb R}=\Phi_g(t),
\qquad
\Phi_g(t)=F(tu_g)-t h(g),
\qquad 0\le\Phi_g(t)\le h(g).
\tag{11}
$$

The last upper bound uses the monotonicity of $h$: $F(tu_g)=h(E_t)\le h(g)$. The penalty is strictly positive for $0<t<1$ and vanishes at both endpoints.

## A compressed complete periodic cut

Extend $\Phi_g$ continuously with period one. It is nonnegative and subadditive. For $x,y\in[0,1)$, equation (9), after subtraction of the common linear term, gives

$$
\Phi_g(x)+\Phi_g(y)\ge\Phi_g(\{x+y\}).
\tag{12}
$$

Periodicity gives the result for all real arguments. It is a concave arch on each unit interval. Its derivative is unbounded at the integers because $F(u)\sim u^p$ as $u\downarrow0$; a Lipschitz assertion is neither used nor made.

On every allowed primary column, the following majorant is exact:

$$
\Phi_g\!\left(\frac{q(E)}{u_g}\right)
=h(E)-\frac{h(g)}{u_g}q(E).
\tag{13}
$$

At the endpoint $E=g$, both sides vanish. Thus the cost after subtracting the supporting real functional is itself the precise periodic residual cost. Applying the finite packing inequality and then the preceding countable limit shows that an integer candidate must satisfy

$$
\boxed{
B-\frac b{u_g}h(g)
\ge\Phi_g\!\left(\left\{\frac b{u_g}\right\}\right).
}
\tag{14}
$$

Here $B$ may be either an exact cost or a cost cap. Conversely, (8) proves that (14) is sufficient for the capped two-observation problem. This is an exact complete arithmetic test for this special pair, using one inverse of the monotone function $q$ and one fractional part. It does not use a reachable-state table.

The function in (13) is itself a signed combination of two genuine crossing responses, so its source is exactly the left side of (14) with $b=B_Z(a)$, $B=B_Y(a)$. No generic thermal observable has been assigned a vacuum source. The finite graph's hypotheses and its Lipschitz empty-path tail approximation do not describe this direct concave formula; its exponential state bound is therefore not contradicted.

At fixed $Y>Z>1$, let $g\to\infty$. Inverting $q$ uniformly for $0<t\le1$ gives

$$
\frac{F(tu_g)}{h(g)}=t^p[1+O(\epsilon_g)],
\qquad
\epsilon_g=e^{-2\pi g(Z-Z^{-1})}+e^{-2\pi g(Y-Y^{-1})}.
\tag{15}
$$

Indeed, $q(E)/q(g)$ equals $e^{-2\pi(E-g)/Z}$ times a factor $1+O(e^{-2\pi g(Z-Z^{-1})})$ uniformly for $E\ge g$. Taking the power $p$ and using the analogous expression for $h(E)/h(g)$ proves (15), including the limit $t=0$ by continuity. In particular,

$$
\max_{0\le t\le1}\frac{\Phi_g(t)}{h(g)}
=(1-p)p^{p/(1-p)}+O(\epsilon_g).
\tag{16}
$$

The maximum of $t^p-t$ occurs at $t=p^{1/(1-p)}$. This describes the full fractional correction, not merely its maximum bound.

## Exact equality of both thermal moments

Every $B\ge H_{\mathbb Z}(b;g)$ is attained by a finite positive integer spectrum with

$$
\int q=b,\qquad\int h=B.
\tag{17}
$$

Equality at the minimum was already constructed. Suppose $B>H_{\mathbb Z}$. Choose an integer $N$ larger than the number of atoms in the minimum configuration and with $b/N<u_g$. The equal-source configuration of $N$ atoms has cost $NF(b/N)$. Since $F(u)\sim u^p$ and $p<1$, this cost tends to infinity as $N\to\infty$.

Pad the packed minimum's list of $q$ values with zeros to length $N$, and linearly interpolate it with $(b/N,\ldots,b/N)$. The sum remains $b$, all entries stay in $[0,u_g]$, and every entry is strictly positive at every positive interpolation parameter. The total $F$ cost is continuous, begins at $H_{\mathbb Z}$, and ends above $B$ for large enough $N$. An intermediate parameter in $(0,1)$ therefore has cost $B$. Each of its positive $q$ values has a finite inverse energy at least $g$. The padded zeros are only an auxiliary endpoint of this argument; no primary at infinite energy occurs in the resulting witness.

Thus (14) is also necessary and sufficient for the exact two-equation problem. Its finite witnesses have integer spins and multiplicities, physical support, and every thermal convergence property required of an actual spectrum. Only the remaining modular equations are missing.

## Exponentially small displacement of the relaxed gap

Fix $Y>Z>1$ and let $a\to\infty$. For the exact sources (2), let $g_{\mathbb R}(a)$ be the largest gap allowed by the positive-real two-equation problem in the large-gap region (4). Since $h(g)/q(g)$ is strictly increasing there, it is the unique solution of

$$
B_Z(a)\frac{h(g_{\mathbb R})}{q(g_{\mathbb R})}=B_Y(a).
\tag{18}
$$

The positive-real equality problem has the same boundary: real weights at energies above $g$ allow every larger cost, since $h(E)/q(E)\to\infty$. Write $f(T)=(1-e^{-2\pi T})^2$ and $\lambda=2\pi(Z^{-1}-Y^{-1})>0$. The complete sources and responses yield

$$
g_{\mathbb R}(a)
=aYZ+\frac1\lambda\log\frac{Yf(Y)}{Zf(Z)}+o(1).
\tag{19}
$$

Every omitted term in this fixed-temperature asymptotic decays exponentially in $a$. Both vacuum null factors remain in the constant term.

Let $g_{\mathbb Z}(a)$ be the corresponding supremum for finite positive integer witnesses matching both equations. Then

$$
\boxed{
0\le g_{\mathbb R}(a)-g_{\mathbb Z}(a)
\le C_{Y,Z}e^{-2\pi(Y+Z)a}
}
\tag{20}
$$

for all sufficiently large $a$.

For the upper inequality on $g_{\mathbb Z}$, every integer witness is real. For the lower estimate, the logarithmic derivative of $h(g)/q(g)$ tends to $\lambda$, and is at least $\lambda/2$ uniformly in a fixed neighborhood of $g_{\mathbb R}$. Decreasing $g$ from $g_{\mathbb R}$ by

$$
\delta_a=\frac{8h(g_{\mathbb R})}{\lambda B_Y(a)}
\tag{21}
$$

therefore creates real cost slack at least $2h(g_{\mathbb R})$ for large $a$. Meanwhile $h(g_{\mathbb R}-\delta_a)\le2h(g_{\mathbb R})$. Equation (11) makes this slack sufficient for the exact integer criterion (14), and (17) supplies an exact finite witness. Finally (19) gives

$$
\frac{h(g_{\mathbb R})}{B_Y(a)}
=e^{-2\pi(Y+Z)a+O_{Y,Z}(1)},
\tag{22}
$$

proving (20). This is an upper bound on the displacement, not a matching positive lower bound: at charges with an integral endpoint count, the displacement can vanish.

In particular, at $g=\kappa a$ with fixed $\kappa<YZ$, the real optimum has exponentially small ratio to the available hotter budget:

$$
\frac{H_{\mathbb R}(B_Z;g)}{B_Y}
=\exp\!\left[-2\pi a(Y-Z)\left(1-\frac{\kappa}{YZ}\right)+O(1)\right].
\tag{23}
$$

The bounded unit-cost arithmetic correction cannot consume that slack. The two selected equations consequently admit exact integer witnesses far beyond the physical gap currently under study. This gives an explicit, compressed complete cut and simultaneously demonstrates why its actual budget cannot improve the asymptotic primary-gap bound. More physical information, with controlled joint cost geometry, is needed.

