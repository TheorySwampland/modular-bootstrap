# Sharp third moment for integer thermal spectra

Date: 12 September 2026. This note proves a sharp lower bound using three thermal masses, including a countable spectrum, the equality case, and a prescribed atom cap. It supplements [the capped thermal inequality](nonlinear-source-route.md) and [the Newton coefficient test](newton-integer-route.md). The bound detects some fractional multiplicities that pass the previous cap bounds and the first three Newton signs. It is a kinematic necessary condition for the full spectrum class in the [entry](../ENTRY.md), not a proof or counterexample to Conjecture C.

## Statement

Let \((x_i)\) be a nonempty finite or countable list of unit entries with

\[
0<x_i\le L,\qquad 0<P_1=\sum_i x_i<\infty,
\qquad P_j=\sum_i x_i^j\quad(j=2,3).
\tag{1}
\]

The cap ensures convergence of \(P_2,P_3\). Repetition of an entry is allowed; its multiplicity is the integer number of repetitions. Put

\[
p_i=\frac{x_i}{P_1},\qquad
s=\sum_i p_i^2=\frac{P_2}{P_1^2}\in(0,1],
\qquad n=\left\lfloor\frac1s\right\rfloor.
\tag{2}
\]

Define

\[
a=\frac{1+\sqrt{((n+1)s-1)/n}}{n+1},
\qquad b=1-na
=\frac{1-\sqrt{n((n+1)s-1)}}{n+1},
\qquad F(s)=na^3+b^3.
\tag{3}
\]

These numbers satisfy \(a\ge b\ge0\), \(na+b=1\), and \(na^2+b^2=s\). The sharp bound is

\[
\boxed{\quad
P_3\ge P_1^3F\!\left(\frac{P_2}{P_1^2}\right).
\quad}
\tag{4}
\]

Equality holds exactly, up to permutation and zero padding, for \(n\) entries \(x_i=P_1a\), together with one entry \(P_1b\) when \(b>0\). At \(s=1/k\), this means exactly \(k\) entries equal to \(P_1/k\); the zero entry in the formula is omitted. A genuinely infinite positive list has strict inequality.

If \((P_1,P_2,L)\) is feasible for (1), the equality configuration also obeys the cap \(P_1a\le L\). Thus (4) is the exact minimum for every feasible fixed mass, second moment, and cap, in the class allowing both finite and countable lists. This sharpness statement does not assert that a finite equality configuration is modular.

## Finite proof

Fix a finite list length \(N\), allowing zero padding. The set

\[
K_{N,s}=\left\{(p_1,\ldots,p_N):p_i\ge0,
\ \sum_i p_i=1,\ \sum_i p_i^2=s\right\}
\tag{5}
\]

is compact and nonempty whenever the initial list exists. The continuous cubic sum attains a global minimum. Restrict a minimizer to its positive support, of size \(m\); variations within this support remain admissible for sufficiently small displacement.

If all its positive entries are equal, then each is \(1/m\), so \(s=1/m\) and the cubic sum is \(1/m^2=F(s)\). Otherwise the gradients of the two constraints are independent. Lagrange multipliers give

\[
3p_i^2=\alpha+2\gamma p_i.
\tag{6}
\]

There are at most two positive roots of this quadratic. Denote the two distinct values by \(a>b>0\). Their sum gives \(2\gamma=3(a+b)\), and the Hessian of the constrained Lagrangian is

\[
H=6\operatorname{diag}(p_i)-3(a+b)I.
\tag{7}
\]

Suppose \(b\) occurred at least twice. Take a vector with entries \(1,-1\) at two such positions and zero elsewhere. It is tangent to both constraints because its coordinate sum and its scalar product with \((p_i)\) vanish. Its quadratic form in (7) is

\[
2[6b-3(a+b)]=-6(a-b)<0.
\tag{8}
\]

This contradicts the necessary second-order condition for a constrained minimum. The constraint gradients are independent here, so the tangent direction is realized by a local feasible curve. Consequently the smaller value occurs exactly once.

If the larger value occurs \(r\) times, then \(ra+b=1\) and \(ra^2+b^2=s\). The conditions \(a>b>0\) imply \(1/(r+1)<a<1/r\); the quadratic expression \(ra^2+(1-ra)^2\) increases strictly on this interval. Hence

\[
\frac1{r+1}<s<\frac1r,
\qquad r=\lfloor1/s\rfloor=n.
\tag{9}
\]

Solving the two constraints gives exactly (3). Every global minimizer therefore has the stated value and form. This proves (4) for finite lists and classifies their equality case. At a reciprocal \(s=1/k\), (9) rules out a minimizer with two distinct positive values, so only the \(k\)-entry equal configuration remains.

## Countable extension

On a closed branch \(1/(n+1)\le s\le1/n\), formula (3) is continuous and has endpoint values

\[
F\!\left(\frac1{n+1}\right)=\frac1{(n+1)^2},
\qquad F\!\left(\frac1n\right)=\frac1{n^2}.
\tag{10}
\]

At the lower endpoint, this branch represents \(n+1\) equal entries with \(a=b\); the floor convention instead uses the next branch with its last entry zero. Both give the same value. Thus \(F\) is continuous on \((0,1]\).

For a countable normalized list, let \(t_M=\sum_{i>M}p_i\). Merge the tail into one entry and apply the finite result:

\[
\sum_{i\le M}p_i^3+t_M^3
\ge F\!\left(\sum_{i\le M}p_i^2+t_M^2\right).
\tag{11}
\]

As \(M\to\infty\), \(t_M\to0\), and both moments in (11) converge to those of the original sequence. Continuity of \(F\) proves the countable bound. No existence assertion for an infinite-dimensional minimizer is used.

To check equality, suppose the positive support is infinite. Summability implies that it contains three distinct positive values \(x,y,z\). Keeping their sum and square sum fixed gives a local circle whose tangent at this point is proportional to

\[
v=(y-z,z-x,x-y).
\]

The cubic directional derivative is

\[
3(x^2,y^2,z^2)\mathbin{\cdot}v
=3(x-y)(x-z)(y-z)\ne0.
\tag{12}
\]

A sufficiently small displacement in one direction along the circle preserves positivity and strictly decreases the cubic sum, while leaving every other entry unchanged. If equality had held, the new list would violate the already proved countable bound. Infinite positive support therefore gives strict inequality. The finite proof supplies all remaining equality cases.

## Cap feasibility

Write \(C=L/P_1\). If \(C\ge1\), the asserted inequality \(a\le C\) is immediate. For \(0<C\le1\), define

\[
Q(C)=kC^2+(1-kC)^2,
\qquad k=\lfloor1/C\rfloor.
\tag{13}
\]

Every finite or countable list with total mass one and entries at most \(C\) satisfies \(s\le Q(C)\). For completeness, in a finite list replace two entries strictly between zero and \(C\) by

\[
\min(C,x+y),\qquad \max(0,x+y-C).
\]

This preserves their sum and does not decrease their square sum, by convexity of \(u^2\). Iteration leaves only cap entries and at most one residual entry. For an infinite list, apply this finite statement to the first \(M\) entries, whose sum is \(S_M\). The resulting upper bound is

\[
\sum_{i\le M}p_i^2
\le \left\lfloor\frac{S_M}{C}\right\rfloor C^2
+\left(S_M-\left\lfloor\frac{S_M}{C}\right\rfloor C\right)^2.
\tag{14}
\]

The right side is continuous in \(S_M\), including where its floor changes. Passing to \(S_M\to1\) gives (13).

The function \(Q\) is continuous and strictly increasing on \((0,1]\). On each interval \([1/(k+1),1/k]\), its continuous branch has derivative

\[
Q'(C)=2k((k+1)C-1),
\tag{15}
\]

which is positive in the interior, and adjacent branches agree at their endpoints. Formula (3) gives \(1/(n+1)<a\le1/n\) and \(Q(a)=s\). Feasibility gives \(Q(a)=s\le Q(C)\), hence \(a\le C\). The equality configuration is consequently feasible under the original cap and attains the global lower bound.

## Comparison and size

The ordinary positive-measure moment inequality is \(P_1P_3\ge P_2^2\), obtained by Cauchy–Schwarz. The exact extra term in (4) satisfies

\[
D(s):=F(s)-s^2=nab(a-b)^2.
\tag{16}
\]

One way to see (16) is to regard \(na\) and \(b\) as two probability weights. Their weighted variance for values \(a,b\) is \(na^3+b^3-(na^2+b^2)^2\). Thus the improvement is positive precisely when \(s\) is not a reciprocal integer. At a reciprocal the lower envelope agrees with Cauchy–Schwarz, even though an infinite positive list still has strict inequality above that envelope.

The improvement has a sharp small-\(s\) scale. Put \(t=b/a\); the floor convention gives \(0\le t<1\). Then

\[
a=\frac1{n+t},\quad
s=\frac{n+t^2}{(n+t)^2},\quad
F(s)=\frac{n+t^3}{(n+t)^3},\quad
D(s)=\frac{nt(1-t)^2}{(n+t)^4}.
\tag{17}
\]

Since \(\max_{0\le t\le1}t(1-t)^2=4/27\),

\[
0\le\frac{D(s)}{s^2}
=\frac{nt(1-t)^2}{(n+t^2)^2}
\le\frac4{27n}.
\tag{18}
\]

Using \(n>1/s-1\) yields the convenient uniform bound

\[
\boxed{\quad
0\le D(s)\le\frac{4s^3}{27(1-s)}
\qquad(0<s<1).
\quad}
\tag{19}
\]

In particular \(F(s)=s^2+O(s^3)\) as \(s\downarrow0\). Taking \(t=1/3\) and \(n\to\infty\) in (17), while (19) bounds every approach to zero, proves

\[
\limsup_{s\downarrow0}\frac{F(s)-s^2}{s^3}=\frac4{27}.
\tag{20}
\]

The corresponding liminf is zero along \(s=1/n\). There is no positive lower envelope proportional to \(s^3\).

For a concrete comparison with the earlier tests, take a real-weight atom of multiplicity \(5/2\) at \(x=2/5\), with the stipulated cap \(L=1/2\). It has

\[
(P_1,P_2,P_3)=\left(1,\frac25,\frac4{25}\right).
\tag{21}
\]

Every previous fixed-mass, fixed-cap power bound based at \(P_1\) passes: its cap packing has two entries of size \(1/2\), and for every real \(q>1\),

\[
P_q=\left(\frac25\right)^{q-1}
\le 2\left(\frac12\right)^q
=\left(\frac12\right)^{q-1}.
\tag{22}
\]

The remaining pairwise power constraint using these three masses also passes. Taking \(P_2=2/5\) as the base mass, with cap \(L^2=1/4\) and exponent \(3/2\), gives the upper bound

\[
P_3\le\left(\frac14\right)^{3/2}
+\left(\frac3{20}\right)^{3/2}
=\frac{25+3\sqrt{15}}{200}
\approx0.183094750>\frac4{25}.
\]

The original cap has zero fractional-part correction in the earlier mass-and-energy inequality. In thermal variables \(x=e^{-\beta\Delta}\), the example has \(\Delta=-\beta^{-1}\log(2/5)>-\beta^{-1}\log(1/2)=g\), so that inequality passes as well. The first three Newton coefficients formed from (21) are

\[
e_1=P_1=1,\qquad
e_2=\frac{P_1^2-P_2}{2}=\frac3{10},\qquad
e_3=\frac{P_1^3-3P_1P_2+2P_3}{6}=\frac1{50}.
\tag{23}
\]

They are positive. Rescaling atoms to \(z=x/L\), as in the Newton note, multiplies \(e_k\) by \(L^{-k}\) and preserves these signs. Nevertheless,

\[
F\!\left(\frac25\right)
=\frac{80-\sqrt{10}}{450}
\approx0.170750494
>\frac4{25}=0.16.
\tag{24}
\]

The new inequality therefore excludes this fractional atom using only the three stated masses. The cap is part of the comparison: if one instead specifies its actual largest atom as the tighter cap \(L=2/5\), the older second-moment upper bound already gives \(P_2\le2(2/5)^2+(1/5)^2=9/25\), which (21) violates. The example establishes a stronger joint constraint at the specified cap, not independence from every choice of cap or every higher Newton coefficient.

## Thermal application

For the nonvacuum primary spectrum, sum over all spins and expand each positive integer multiplicity into repeated unit entries. At \(\beta>0\), set

\[
\mathcal M(\beta)=\sum_\alpha d_\alpha e^{-\beta\Delta_\alpha},
\qquad x_i=e^{-\beta\Delta_i},\qquad
L=e^{-\beta g}
\tag{25}
\]

when every nonvacuum dimension is at least \(g>0\). Thermal convergence gives (1), with \(P_j=\mathcal M(j\beta)\). Thus every spectrum in the entry obeys

\[
\boxed{\quad
\mathcal M(3\beta)\ge
\mathcal M(\beta)^3
F\!\left(\frac{\mathcal M(2\beta)}{\mathcal M(\beta)^2}\right).
\quad}
\tag{26}
\]

The theorem uses raw nonvacuum primary masses, with multiplicities counted before normalization. Neither descendants nor the vacuum belong among its \(x_i\). No parity condition or uniform twist gap is needed. It also applies to any chosen spectral subset with integer multiplicity, positive finite thermal mass, and a known dimension lower bound.

The separate modular equation retains the vacuum and its null factor. With \(\alpha_c=(c-1)/12\) and \(v(y)=(1-e^{-2\pi y})^2\), define

\[
\mathcal R_c(y)=\sqrt y\,|\eta(iy)|^2Z(iy,-iy)
=\sqrt y\,e^{2\pi\alpha_c y}
\bigl[v(y)+\mathcal M(2\pi y)\bigr].
\tag{27}
\]

Exact \(S\) invariance gives \(\mathcal R_c(y)=\mathcal R_c(1/y)\), equivalently

\[
\mathcal M(2\pi y)
=\frac1y e^{2\pi\alpha_c(1/y-y)}
\bigl[v(1/y)+\mathcal M(2\pi/y)\bigr]-v(y).
\tag{28}
\]

Equation (26) can be imposed jointly with (28) and the remaining full modular conditions. The proof of (26) itself uses no modular invariance and does not show that these conditions have no high-gap solution.

The small-\(s\) estimate quantifies one limitation at large central charge. Under a hypothetical fixed violating gap \(g\ge(1/12+\varepsilon)c\), the established [thermal estimate](thermal-control.md), equation (8), gives, at each fixed \(\beta=2\pi y\), \(0<y<1\),

\[
\log\mathcal M(\beta)
=\frac{\pi c}{6}(1/y-y)+o(c).
\tag{29}
\]

The cap also gives \(\mathcal M(2\beta)\le L\mathcal M(\beta)\), hence

\[
s\le\frac{L}{\mathcal M(\beta)}
\le\exp\!\left\{-c\left[\frac\pi{6y}+2\pi\varepsilon y\right]+o(c)\right\}.
\tag{30}
\]

Relative to the Cauchy–Schwarz lower bound \(\mathcal M(2\beta)^2/\mathcal M(\beta)\), the additive improvement in (26) is exactly \(D(s)/s^2\). Equations (18)–(30) imply

\[
0\le
\frac{\mathcal M(\beta)^3D(s)}
{\mathcal M(2\beta)^2/\mathcal M(\beta)}
=\frac{D(s)}{s^2}
\le\frac{4s}{27(1-s)}
\le\exp\!\left\{-c\left[\frac\pi{6y}+2\pi\varepsilon y\right]+o(c)\right\}.
\tag{31}
\]

At fixed \(0<y<1/2\), both \(\beta=2\pi y\) and \(2\beta=2\pi(2y)\) lie in the range of (29). Applying that law twice gives the exact exponential rate

\[
\begin{aligned}
\log s
&=\log\mathcal M(2\beta)-2\log\mathcal M(\beta)\\
&=\frac{\pi c}{6}
\left[\left(\frac1{2y}-2y\right)
-2\left(\frac1y-y\right)\right]+o(c)
=-\frac{\pi c}{4y}+o(c).
\end{aligned}
\tag{32}
\]

Consequently (18) also gives

\[
0\le\frac{D(s)}{s^2}
\le\exp\!\left[-\frac{\pi c}{4y}+o(c)\right],
\qquad 0<y<\frac12.
\tag{33}
\]

Equation (32) determines the rate of \(s\); (33) determines an upper envelope for the relative improvement. The improvement itself can vanish at reciprocal \(s\), so its logarithm has no matching lower bound from these estimates.

This is an upper envelope on the improvement in this particular inequality. It is not a lower bound on its value, an obstruction to every nonlinear integer method, or a proof that more precise modular information cannot exploit it. A Conjecture C argument still needs a contradiction covering the complete modular spectrum class, which this note does not provide.

## Verification

The moment theorem and its comparison and size claims have self-contained derivations; the thermal asymptotic uses the previously verified local estimate cited above. No higher-dimensional boundary conjecture, numerical optimizer, or external moment-extremum theorem is invoked, and no novelty claim is made. An independent review accepted the finite global minimization, countable extension, equality classification, cap argument, and fractional example before this note was written. A separate subreview checked the countable equality argument and the sharp small-\(s\) estimate. A final independent reviewer read and accepted the completed artifact, including the additional pairwise cap comparison and every thermal formula through (33), with their premise and scope.
