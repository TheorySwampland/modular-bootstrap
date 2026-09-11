# Algebraic energy isolation in a collision sum

Date: 12 September 2026. Normal convergence does not generally permit termwise extraction of spectral coefficients: the [Cantor example](metric-collision-positivity-route.md#accumulation-can-telescope-disjoint-endpoint-spectra) gives complete cancellation among disjoint nonzero-charge endpoint spectra. Here a polynomial separation bound for the original energies combines with exponentially summable displacement to control a shrinking spectral test, despite accumulation.

For the determinant-preserving shear of the compact metrics in [Infinite modular correction](infinite-cycle-route.md), this proves a negative primary contribution at dimension \(1/2\), with coefficient \(-K\), at every integer \(K\geq2\). It excludes this improved row-preserving construction, not every possible signed modular repair.

## Shrinking-test criterion

Consider a grouped distribution \(T=T_0+\sum_{M\geq1}T_M\) on nonnegative energy. Each group is a signed locally finite sum of paired atoms. On a fixed bounded neighborhood of \(x>0\), assume:

* Every original endpoint \(e\) either equals \(x\), or satisfies \(|e-x|\geq cM^{-d}\), with \(c,d>0\) independent of \(M\).
* Each relevant displacement, and the sum of absolute coefficient times displacement in the \(M\)-th group, are at most \(C2^{-M}\).
* For all sufficiently large \(M\), every pair whose original endpoint equals \(x\) cancels identically, and no other paired endpoint in those groups equals \(x\). The finitely many exceptional groups may have atoms at \(x\).
* The base and every fixed finite collection of groups are locally finite signed measures.

The bounds include pairs meeting the neighborhood with one endpoint outside it. Let nonnegative smooth bumps satisfy

\[
0\leq\phi_r\leq1,\quad
\phi_r(x)=1,\quad
\operatorname{supp}\phi_r\subset(x-r,x+r),\quad
\|\phi_r'\|_\infty\leq C_\phi/r.
\tag{1}
\]

Then \(\langle T,\phi_r\rangle\) tends to the coefficient at \(x\) in the base and finitely many exceptional groups. Indeed, choose \(M_0\) with \(C2^{-M}\leq(c/2)M^{-d}\) for \(M\geq M_0\), and discard identically cancelling pairs. Both remaining endpoints have distance at least \((c/2)M^{-d}\) from \(x\). Put

\[
N(r)=\left\lfloor(c/(4r))^{1/d}\right\rfloor.
\tag{2}
\]

Groups \(M_0\leq M\leq N(r)\) vanish against \(\phi_r\), while

\[
\left|\sum_{M>N(r)}\langle T_M,\phi_r\rangle\right|
\leq \frac{C'}r\sum_{M>N(r)}2^{-M}
\leq \frac{C''}r2^{-N(r)}\longrightarrow0.
\tag{3}
\]

The finite remaining part has the ordinary atom-extraction limit. A negative limit therefore rules out positivity without first proving that the full distribution is a measure. Disjoint endpoint sets alone give no such estimate.

## Metric and exact shear

Fix \(K\geq2\). For \(M\geq2\), use

\[
\begin{gathered}
k=\lfloor\sqrt M\rfloor,\quad l=\lfloor M/k\rfloor,\quad r=M-kl,\\
m=(k,1)^t,\quad n=(l,r)^t,\quad m^tn=M,\quad N=|n|^2,\\
G_M^{(2)}=\frac{mm^t}{M}+\sqrt2\left(I-\frac{nn^t}{N}\right)
=\begin{pmatrix}A&B\\B&C\end{pmatrix},\qquad
d=\det G_M^{(2)}=\frac{\sqrt2 M}{N}.
\end{gathered}
\tag{4}
\]

Append \(K-2\) spectator entries \(\sqrt2\). At \(M=1\), allow either this formula with \(m=(1,1)^t,n=(1,0)^t\), or \(\operatorname{diag}(1,\sqrt2)\). Both compact choices have the required \(\theta_1\) row. The base is \(G_0=\sqrt2 I_K\).

Define

\[
G_M^{(2)}(s)=
\begin{pmatrix}
A&B+s\\
B+s&C+(2Bs+s^2)/A
\end{pmatrix}.
\tag{5}
\]

This is a congruence by \(\begin{pmatrix}1&s/A\\0&1\end{pmatrix}\), has determinant \(d\), and is positive definite. Choose

\[
s_M=\pi2^{-L_M}>0,\qquad
s_M\leq\frac{2^{-M}}{1+|w_M|},\qquad s_M<1/200,
\tag{6}
\]

with integer \(L_M\). Further smallness requirements for normal convergence, both exact vacuum projections or a low-energy cancellation band are allowed. The coefficients are

\[
\begin{aligned}
B_K(q)&=(1-q)\prod_{j\geq1}(1-q^j)^{K-1}
=1+\sum_{M\geq1}b_Mq^M,\\
w_M&=\frac12\sum_{d_0^2\mid M}\mu(d_0)b_{M/d_0^2},
\qquad w_1=-K/2.
\end{aligned}
\tag{7}
\]

Only the last identity is needed for the negative coefficient.

For first-block momentum \(p=(p_1,p_2)\) and winding \(v=(v_1,v_2)\),

\[
\begin{aligned}
2\Delta_s(p,v)
={}&\frac{p_1^2}{A}
+\frac A d\left(p_2-\frac{B+s}{A}p_1\right)^2\\
&+A\left(v_1+\frac{B+s}{A}v_2\right)^2
+\frac d A v_2^2+2\Delta_{\rm spectator}.
\end{aligned}
\tag{8}
\]

Thus all charges with \(p_1=0,v_2=0\), including arbitrary spectator charges, have both weights unchanged: \(G_{11}=A\), \((G^{-1})_{22}=A/d\), and spin is metric-independent. The coefficient of \(s^2\) in the total dimension is

\[
\frac12\left(\frac{p_1^2}{Ad}+\frac{v_2^2}{A}\right).
\tag{9}
\]

It is positive for every nonpreserved charge. The original entries lie in \(\mathbb Q(\sqrt2)\), and \(s_M\) is transcendental over that field. A nonpreserved perturbed charge therefore cannot have dimension in \(\mathbb Q(\sqrt2)\), in particular \(1/2\).

The same transcendence removes nonzero chiral charges. In \(p=G_M(s_M)v\), the first coordinate forces \(v_2=0\), and the second then forces \(v_1=0\); irrational spectators also vanish. The original chiral row is \(\theta_M\), so each difference retains projected row \(\eta^{-K}(\theta_M-1)\). The earlier compact-metric Gaussian and spin-preserving projection estimates apply to these arbitrarily small perturbations as well. Choosing each \(s_M\) sufficiently small gives both exact isolated rows, compatibly with (6).

## Complete list at dimension one half

For the metrics defined by (4), including the uniform \(M=1\) option, the original forms have the exact decomposition

\[
\begin{aligned}
p^tG_M^{-1}p&=\frac{(p^tn)^2}{M}
+\frac{N\det(m,p)^2}{\sqrt2 M^2},\\
v^tG_Mv&=\frac{(m^tv)^2}{M}
+\frac{\sqrt2\det(n,v)^2}{N}.
\end{aligned}
\tag{10}
\]

Thus every original charge dimension is a nonnegative rational number plus \(\sqrt2\) times a nonnegative rational number. Spectators add nonnegative multiples of \(\sqrt2\). At dimension \(1/2\), there are no oscillators, and rationality forces

\[
\det(m,p)=\det(n,v)=0,\qquad
\text{all spectator charges vanish}.
\tag{11}
\]

Since \(m=(k,1)\) is primitive, putting \(g=\gcd(l,r)\) gives

\[
p=jm,\quad j\in\mathbb Z,\qquad
v=(z/g)n,\quad z\in\mathbb Z,\qquad
\Delta=\frac M2\left(j^2+\frac{z^2}{g^2}\right).
\tag{12}
\]

For \(M\geq2\), \(\Delta=1/2\) forces \(j=0\) and \(Mz^2=g^2\). If \(r>0\), then \(g\leq r<k\leq\sqrt M\), impossible. If \(r=0\), then \(g=l,M=kl\), so \(kz^2=l\). The bounds \(k\leq l\leq k+2\) force \(|z|=1,l=k\). The only possibilities are therefore

\[
M=k^2,\qquad p=0,\quad v=\pm e_1.
\tag{13}
\]

These charges are shear-preserved and cancel identically in every difference.

For \(M=1\) in the uniform formula, the complete list is \(p=\pm m,v=0\), and \(p=0,v=\pm e_1\). The winding pair is preserved, while the momentum pair is not. It leaves original coefficient

\[
2w_1=-K
\tag{14}
\]

at dimension \(1/2\). For the compact diagonal \(M=1\) choice, use its separate formula

\[
\Delta=\frac{p_1^2+v_1^2}{2}
+\sqrt2\left(\frac{p_2^2}{4}+\frac{v_2^2}{2}\right)
+\Delta_{\rm spectator}.
\]

It gives the same conclusion, with momentum pair \(p=\pm e_1\). All these states have spin zero. The base \(G_0\) has no state at this dimension: nonzero charge energy is a positive irrational multiple of \(\sqrt2\), and oscillators begin at one.

This classification does not by itself permit endpoint extraction from the infinite sum. The following bound supplies the missing limit argument.

## Algebraic separation and the infinite tail

Fix a bounded window around \(1/2\) with upper endpoint \(R<1\). Compact metrics and small shears give a uniform positive quadratic energy bound, so only a fixed finite set of charge vectors can meet this window in any group. A slightly enlarged fixed window also bounds the original endpoint of every pair that can meet it.

For those original charges, a common denominator of both rational coefficients in (10), including spectators, is

\[
Q_M=4M^2N\leq40M^3.
\tag{15}
\]

Write

\[
\Delta=\frac{u_M+\sqrt2 v_M}{Q_M},
\qquad u_M,v_M\in\mathbb Z_{\geq0},
\qquad u_M,v_M\leq C_RQ_M.
\tag{16}
\]

The upper bound uses their nonnegativity and bounded energy. If \(\Delta\ne1/2\), the algebraic norm of \((2u_M-Q_M)+2\sqrt2 v_M\) is a nonzero integer. Its conjugate has absolute value at most \(C_R'Q_M\). Hence

\[
|\Delta-1/2|\geq c_RQ_M^{-2}\geq c_R'M^{-6}.
\tag{17}
\]

Finitely many exceptional initial metrics need no uniform denominator estimate.

On the same bounded charge set, (5) gives \(|\Delta_{s_M}-\Delta_0|\leq C_Rs_M\). The complete weighted displacement cost of each group is bounded by

\[
C_{R,K}|w_M|s_M\leq C_{R,K}2^{-M},
\tag{18}
\]

and its individual displacements are \(O(2^{-M})\). Below one no oscillator shifts contribute. Thus every assumption of the shrinking-test criterion holds with \(x=1/2,d=6\): original tail atoms exactly at the tested point are preserved, and every nonpreserved perturbed atom avoids it.

Let

\[
\mathcal F_K^{\rm sh}
=\mathcal Z_{G_0}
+\sum_{M\geq1}w_M
\bigl(\mathcal Z_{G_M}-\mathcal Z_{G_M(s_M)}\bigr),
\tag{19}
\]

and let \(\sigma_K^{\rm sh}\) be its normalized state distribution. The nonnegative bumps (1), centered at \(1/2\), obey

\[
\boxed{\displaystyle
\lim_{r\downarrow0}\langle\sigma_K^{\rm sh},\phi_r\rangle=-K<0.}
\tag{20}
\]

After finitely many groups are separated, the tail is \(O(r^{-1}2^{-c r^{-1/6}})\). This is a test of the full distribution, rather than a formal endpoint sum.

On the neighborhood in (20), inverse oscillator convolution has no nontrivial translation and the vacuum polynomial has no support. The candidate primary distribution equals the state distribution there, so the same negative limit holds for primaries. Consequently (19) cannot belong to \(\mathcal T_K\), even when its shears also give both exact isolated vacuum rows and an improved empty low-energy band.

## Scope

The shear cancels an entire scalar charge sublattice but leaves the forced negative contribution at \(1/2\) for the metric sequence, base and two compact \(M=1\) choices specified here. This holds for every positive dyadic-transcendental shear sequence satisfying (6), including all further smaller choices needed for the projections.

Different original metrics, an additional row-preserving modular correction, a different base with compensating low-energy states, or perturbations outside this shear class are not excluded. No admissible spectrum or asymptotic gap is obtained.

The isolation principle requires quantitative separation and sufficiently rapid weighted transport decay. Algebraicity or pairwise disjointness alone is insufficient. It is compatible with the earlier Cantor cancellation example, which has no such separation bound at the relevant accumulating endpoint.

## Verification

The lead derived the shrinking-test criterion, shear formula, rational-energy classification and quadratic-field separation. The construction investigator independently checked the complete dimension-\(1/2\) list, its coefficient and the shrinking-tail estimate, then read the entire artifact. Two further independent full reviews accepted the proof, with separate arithmetic checks of the denominator, both first-metric choices and all integer-vector cases. Review clarified the finite exceptions in the shrinking-test criterion and separated the optional diagonal first-metric formula from (10). The negative limit remains a statement about the full distribution, without presupposing a measure. No numerical optimizer or new source classification is used.
