# Signed thermal test and cusp cancellation

A fixed finite family of distinct tilted thermal tests cannot improve its cold-region density bound by choosing signed, charge-dependent coefficients. Positivity at the family's own canonical saddle points forces the total negative vacuum cost to be exponentially smaller than the total positive cost. This is a signed obstruction: the coefficients need not have fixed signs, bounded size, or limiting exponential rates.

A separate statement treats rational-cusp localization at one fixed common temperature. Positivity forces a nonnegative angular polynomial, whose constant Fourier coefficient bounds every signed cusp coefficient. The ordinary cusp's vacuum exponent then survives. Neither result excludes a growing or coalescing thermal family, or an arbitrary signed cusp construction with several temperatures.

The [entry](../ENTRY.md) was read in full. The exact vacuum, independent-temperature continuation, and anisotropic density cap are those in [complete-density cap](complete-density-cap.md). The statements below concern crossing tests applied to the full modular candidate, including its complete inverse response and direct anchor. They do not estimate either contribution separately and supply no actual negative-density lower bound.

## Fixed thermal family

Fix \(0<\kappa<1\), let \(g=\kappa a\), and consider a canonical modular primary measure with zero scalar threshold. For real \(\theta\), write

$$
\begin{aligned}
E_\theta&=E\cosh\theta+J\sinh\theta,\\
V_{a,\theta}(t)
&=e^{2\pi at\cosh\theta}
 (1-e^{-2\pi te^\theta})(1-e^{-2\pi te^{-\theta}}).
\end{aligned}
\tag{1}
$$

For \(0<y<1\), define the elementary parity-even crossing test and its exact vacuum cost by

$$
\begin{aligned}
h_y(x)&=y e^{-2\pi yx}-e^{-2\pi x/y},\\
K_{y,\theta}(E,J)
&=\tfrac12[h_y(E_\theta)+h_y(E_{-\theta})],\\
B_{a;y,\theta}
&=V_{a,\theta}(1/y)-yV_{a,\theta}(y).
\end{aligned}
\tag{2}
$$

The ordinary modular relation after parity symmetrization gives

$$
\int K_{y,\theta}\,d\mu_a=B_{a;y,\theta}.
\tag{3}
$$

At \(y=1\), use the normalized self-dual derivative:

$$
\begin{aligned}
h_1(x)&=(4\pi x-1)e^{-2\pi x},\\
K_{1,\theta}(E,J)
&=\tfrac12[h_1(E_\theta)+h_1(E_{-\theta})],\\
B_{a;1,\theta}
&=V_{a,\theta}(1)+2V_{a,\theta}'(1).
\end{aligned}
\tag{4}
$$

These are the limits of (2) divided by \(1-y\). For each fixed \((y,\theta)\), the kernel and cost are positive on \(E\ge g,\ E\ge|J|\) for all sufficiently large \(a\): \(E_{\pm\theta}\ge e^{-|\theta|}g\to\infty\).

Choose a finite collection

$$
(y_i,\theta_i)\in(0,1]\times[0,\infty),
\qquad 1\le i\le n,
\tag{5}
$$

independent of \(a\). Group identical pairs before proceeding. The restriction \(\theta_i\ge0\) already identifies the identical parity pairs \(\theta\) and \(-\theta\). Abbreviate their kernels and costs by \(K_i,B_i\).

Let

$$
f_a(E,J)=\sum_{i=1}^n c_i(a)K_i(E,J),
\qquad
\mathcal B_a=\sum_i c_i(a)B_i,
\tag{6}
$$

where the real coefficients are arbitrary functions of \(a\). Set

$$
\mathcal P_a=\sum_{c_i>0}c_iB_i,
\qquad
\mathcal N_a=\sum_{c_i<0}|c_i|B_i.
\tag{7}
$$

**Theorem.** There are constants \(C,\delta>0\), depending only on the fixed distinct family, such that positivity of \(f_a\) on the physical region \(E\ge g\) implies

$$
\boxed{
\mathcal N_a\le Ce^{-\delta a}\mathcal P_a,
\qquad
\mathcal B_a\ge(1-Ce^{-\delta a})\mathcal P_a.
}
\tag{8}
$$

It suffices to assume positivity at the finitely many physical points constructed next. Those points are also exterior to every shaped cutoff \(B=ba\) with fixed \(b<1\), for sufficiently large \(a\).

## Canonical saddle separation

Associate to the \(i\)-th pair the positive square-root coordinates

$$
\begin{aligned}
u_i&=\frac{e^{-\theta_i}}{y_i},
&v_i&=\frac{e^{\theta_i}}{y_i},\\
\lambda_i&=\frac{\cosh(2\theta_i)}{y_i^2},
&\xi_i&=-\frac{\sinh(2\theta_i)}{y_i^2},\\
S_i&=2\pi(u_i+v_i)
=\frac{4\pi\cosh\theta_i}{y_i}.
\end{aligned}
\tag{9}
$$

Take \(E_i(a)=\lambda_i a\), and choose the integer \(J_i(a)\) nearest to \(\xi_i a\). Since \(\lambda_i\ge1>\kappa\) and \(\lambda_i-|\xi_i|>0\), these are physical exterior points for large \(a\). The rounding changes every fixed thermal exponent by \(O(1)\), which affects only fixed multiplicative constants.

For \(i\ne j\), define

$$
\delta_{ij}
=\pi y_j\min_{\epsilon=\pm1}
\left[
e^{\epsilon\theta_j}
\left(u_i-\frac{e^{-\epsilon\theta_j}}{y_j}\right)^2
+e^{-\epsilon\theta_j}
\left(v_i-\frac{e^{\epsilon\theta_j}}{y_j}\right)^2
\right].
\tag{10}
$$

Every \(\delta_{ij}\) is strictly positive. Equality would identify \(y_i=y_j\) and \(\theta_i=\pm\theta_j\), which was removed by grouping.

The needed asymptotics have uniform fixed constants:

$$
\begin{aligned}
c\,e^{-aS_i}
&\le
\frac{K_i(E_i,J_i)}{B_i}
\le C e^{-aS_i},\\
0\le
\frac{K_j(E_i,J_i)}{B_j}
&\le C e^{-a(S_i+\delta_{ij})},
\qquad j\ne i.
\end{aligned}
\tag{11}
$$

They follow from the exact square completion

$$
\begin{aligned}
&2\pi(u_i+v_i)
-\pi y_j(e^{\epsilon\theta_j}u_i^2
          +e^{-\epsilon\theta_j}v_i^2)\\
&\quad=
\frac{2\pi\cosh\theta_j}{y_j}
-\pi y_j
\left[
e^{\epsilon\theta_j}
\left(u_i-\frac{e^{-\epsilon\theta_j}}{y_j}\right)^2
+e^{-\epsilon\theta_j}
\left(v_i-\frac{e^{\epsilon\theta_j}}{y_j}\right)^2
\right].
\end{aligned}
\tag{12}
$$

For fixed \(y_j<1\), the low-temperature term in \(h_{y_j}\) is the leading term at every indicated point, and \(B_j\) has exponent \(2\pi a\cosh\theta_j/y_j\). For \(y_j=1\), both the kernel and the vacuum cost acquire a factor of order \(a\); those factors cancel in their ratio. This proves (11), including the normalized derivative case.

If \(c_i<0\), positivity at its own saddle gives

$$
|c_i|K_i(E_i,J_i)
\le\sum_{j:c_j>0}c_jK_j(E_i,J_i).
\tag{13}
$$

Divide by the positive diagonal ratio in (11). Since a positive coefficient cannot have the same index as this negative coefficient,

$$
|c_i|B_i
\le C\sum_{j:c_j>0}c_jB_j e^{-\delta_{ij}a}.
\tag{14}
$$

Summing over negative indices proves (8), for example with any fixed
\(\delta<\min_{i\ne j}\delta_{ij}\). The one-element family is immediate.

No asymptotic hypothesis on \(c_i(a)\) entered this proof. In particular, an exponentially small grouped coefficient or an oscillating sign does not evade it.

## Consequence for a localized detector

At a physical target \(x_a=(\lambda a,\xi a+O(1))\), assume \(f_a(x_a)>0\). Since all elementary kernels are positive there,

$$
f_a(x_a)
\le\sum_{c_i>0}c_iK_i(x_a)
\le\mathcal P_a\max_i\frac{K_i(x_a)}{B_i}.
\tag{15}
$$

Combining with (8) yields the finite-\(a\) comparison

$$
\boxed{
\frac{\mathcal B_a}{f_a(x_a)}
\ge(1-Ce^{-\delta a})
\min_i\frac{B_i}{K_i(x_a)}.
}
\tag{16}
$$

Thus the best positive elementary test controls every globally nonnegative signed combination in this fixed family, up to the displayed exponentially small factor.

The elementary ratio has exponent

$$
\Lambda_i(\lambda,\xi)
=2\pi\left[
\frac{\cosh\theta_i}{y_i}
+y_i(\lambda\cosh\theta_i-|\xi|\sinh\theta_i)
\right].
\tag{17}
$$

Minimizing over all \(0<y\le1,\ \theta\ge0\) gives the accepted full-spin cap

$$
T(\lambda,\xi)=
\begin{cases}
2\pi\sqrt{(1+\lambda)^2-\xi^2},
 &r:=\sqrt{\lambda^2-\xi^2}\le1,\\[1mm]
2\pi(\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}),
 &r\ge1.
\end{cases}
\tag{18}
$$

Consequently, the ratio in (16) has lower exponential rate at least \(T(\lambda,\xi)\). The same statement holds when a test is required to be at least one on a bounded-length target cell: apply (16) at any point in that cell.

For a signed complete candidate \(\mu\), a nonnegative test gives

$$
\int f_a\,d\mu^-=
\int f_a\,d\mu^+-\mathcal B_a.
\tag{19}
$$

This is the route by which a sufficiently large positive observation forces a negative excursion. Equation (16) shows that the present signed family cannot reduce its vacuum budget to the smaller cold canonical reserve. At the scalar point \(\lambda=0.15\), the missing exponent remains

$$
T(0.15,0)-4\pi\sqrt{0.15}
=2\pi(1-\sqrt{0.15})^2
=2.358728692088190\ldots.
\tag{20}
$$

In fact, (8) excludes the required cancellation of positive and negative vacuum costs: their ratio \(\mathcal N_a/\mathcal P_a\) tends to zero exponentially. This is stronger than merely observing that positive mixtures cannot improve a ratio.

The proof has a quantitative extension. Suppose a charge-dependent finite family has uniform constants \(c,C\) in (11), with the corresponding \(\delta_{ij}\). Summing (14) by positive index gives

$$
\mathcal N_a\le\eta_a\mathcal P_a,
\qquad
\eta_a=\frac Cc\max_j\sum_{i\ne j}e^{-a\delta_{ij}}.
\tag{20a}
$$

Thus (16) holds with \(1-\eta_a\) in place of \(1-Ce^{-\delta a}\), whenever \(\eta_a<1\). In particular, the same obstruction survives growing families for which \(\eta_a=o(1)\).

Uniform constants are available on each fixed compact parameter set

$$
0<y_*\le y_i\le1,\qquad 0\le\theta_i\le\Theta<\infty.
\tag{20b}
$$

To include \(y_i\to1\), keep the exact difference factors in (2). Both the primary kernel and vacuum cost contain a factor comparable to \(\min\{1,a(1-y_i)\}\), uniformly at these compact saddle points; their ratio cancels that factor. The normalized derivative supplies the endpoint \(y_i=1\). Integer-spin rounding changes the remaining exponent by a uniformly bounded amount.

On (20b), the map \((y,\theta)\mapsto(e^{-\theta}/y,e^\theta/y)\) and its inverse have bounded derivatives. The positive quadratic form in (10) therefore gives

$$
\delta_{ij}\ge
c_*\bigl[(y_i-y_j)^2+(\theta_i-\theta_j)^2\bigr].
\tag{20c}
$$

The alternate parity branch has parameter \(-\theta_j\), whose distance from \(\theta_i\ge0\) is no smaller. If \(d_a\) is the minimum distance between distinct grouped parameter pairs and \(n_a\) is the family size, a concrete sufficient condition for isolation is

$$
\eta_a\le C_*n_a e^{-c_*ad_a^2}=o(1),
\qquad
c_*ad_a^2-\log n_a\longrightarrow+\infty.
\tag{20d}
$$

An improvement must leave this regime. Within a fixed compact set, loss of the bound requires, along a subsequence,
\(d_a^2\le(\log n_a+O(1))/(c_*a)\).
This identifies the scale on which a growing family must coalesce before the present signed obstruction can fail; it does not prove that coalescence succeeds. Higher derivative families obtained from coalescing temperatures are not included, apart from the explicitly normalized first derivative in (4).

## A common-temperature rational-cusp family

Fix an integer \(Q\ge2\) and a temperature \(0<y<1/Q\), independently of \(a\). For each \(0\le r<Q\), reduce \(r/Q=p/q\). For \(r\ne0\), choose integers \(A,B\) such that

$$
Ap+Bq=-1.
\tag{21}
$$

Then

$$
\begin{pmatrix}A&B\\q&-p\end{pmatrix}
\left(\frac pq+iy\right)
=\frac Aq+\frac{i}{q^2y},
\qquad
|q(p/q+iy)-p|=qy.
\tag{22}
$$

Both \(p/q\) and \(A/q\) are nonzero characters modulo \(q\). For \(r=0\), use \(q=1\) and the ordinary \(S\) transformation, with both characters zero.

Define the complex elementary cusp test

$$
F_r(E,J)
=e^{-2\pi yE}e^{2\pi irJ/Q}
-\frac1{qy}e^{-2\pi E/(q^2y)}e^{2\pi iAJ/q}.
\tag{23}
$$

The modulus prefactor \(1/(qy)\) is essential. With

$$
V_{a,x}(t)
=e^{2\pi at}|1-e^{-2\pi t+2\pi ix}|^2,
\tag{24}
$$

its exact vacuum cost is

$$
b_r
=\frac1{qy}V_{a,A/q}(1/(q^2y))-V_{a,p/q}(y),
\qquad
\int F_r\,d\mu_a=b_r.
\tag{25}
$$

Let

$$
F_a=\sum_{r=0}^{Q-1}d_r(a)F_r,
\qquad
d_{Q-r}=\overline{d_r},
\tag{26}
$$

so the test is real. Assume it is nonnegative throughout \(E\ge g,\ E\ge|J|\). The coefficients may be signed or complex and depend arbitrarily on \(a\).

Since \(1/(q^2y)>y\) for every \(q\le Q\), positivity at \(E\to\infty\), with each integer spin fixed, implies

$$
\phi_a(J):=\sum_{r=0}^{Q-1}d_r(a)e^{2\pi irJ/Q}\ge0
\qquad(J\in\mathbb Z).
\tag{27}
$$

The discrete Fourier inversion formula gives

$$
d_0=\frac1Q\sum_{J=0}^{Q-1}\phi_a(J),
\qquad
|d_r|\le d_0.
\tag{28}
$$

If the test is nonzero, then \(d_0>0\). This conclusion holds for signed cusp coefficients; it is not an assumption that those coefficients are nonnegative.

The ordinary cusp cost and all remaining costs satisfy

$$
\begin{aligned}
b_0
&=\frac{(1-e^{-2\pi/y})^2}{y}
 e^{2\pi a/y}+O(e^{2\pi ay}),\\
|b_r|&\le C_{Q,y}e^{2\pi a/(4y)},
\qquad r\ne0.
\end{aligned}
\tag{29}
$$

Using (28), their complete signed sum therefore has the asymptotic

$$
\boxed{
\sum_r d_rb_r
=d_0\frac{(1-e^{-2\pi/y})^2}{y}
 e^{2\pi a/y}
\left[1+O_{Q,y}\!\left(e^{-3\pi a/(2y)}\right)\right].
}
\tag{30}
$$

The estimate is uniform in all charge-dependent coefficients satisfying positivity. Their magnitudes cancel from the relative error.

At a target \(E=\lambda a+O(1)\),

$$
|F_a(E,J)|
\le Qd_0(1+y^{-1})e^{-2\pi yE}.
\tag{31}
$$

Hence every positive target value has vacuum-cost ratio with lower exponential rate at least

$$
2\pi(y^{-1}+\lambda y).
\tag{32}
$$

For \(\lambda<1\) and \(Q\ge2\), the restriction \(y<1/Q\) makes this strictly larger than the ordinary cold threshold \(2\pi(1+\lambda)\). In this common-temperature family, angular localization leaves an unavoidable ordinary-cusp vacuum contribution; the smaller nonzero-cusp vacuum rates cannot cancel it.

There is also a simple exact statement for a family consisting only of nonzero rational cusp characters, at finitely many ordinary temperatures. Choose a common angular period \(Q\). Its spin average is zero at every energy. At every \(E\ge\max\{g,Q\}\), all residue classes \(0,\ldots,Q-1\) are physical. Global nonnegativity therefore makes every residue value zero. Analyticity in \(E\) forces the entire test to vanish. This statement also allows finite energy derivatives, which preserve the periodic zero angular mean. It does not cover angular tilts in that argument.

The quantitative result (30) uses one fixed common temperature. An arbitrary signed combination mixing the ordinary cusp with nonzero cusps at different temperatures can have a different ordering of its primary and vacuum exponents and is outside this proof. Such a construction, or a growing/coalescing thermal family, remains a possible source of the signed localization missing at the cold shaped boundary.
