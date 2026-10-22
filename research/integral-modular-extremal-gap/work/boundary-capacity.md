# Actual capacity near the spin boundary

The actual occupied-window theorem extends to a fixed sufficiently large distance from the light cone. At fixed charge, every interval of width twelve centered at \((z,J)\), with \(z\) sufficiently large and \(z-|J|\ge D_0(a)\), contains a quantitatively large amount of the original positive modular spectrum. The constants are uniform in the integer row, including moving rows with \(z-|J|=o(z)\).

Freezing a separate positive weight at each actual control node then gives a growing polynomial matrix in a narrow band next to the light cone. Fresh local rounding can be repaired there with movements at most \(e^{-8\sqrt{aR}}\). This supplies actual reserve in the moving boundary region required by the [joint angular obstruction](elliptic-angular-phase-obstruction.md); it does not prove a lower bound for its high-degree conditional crossing matrix.

The inherited-source issue is also sharpened. Any nonzero fixed compact atomic change with nonzero energy aggregate has a self-dual physical source norm at least \(e^{-N\log N-O(N)}\) in the coordinates of a hot band at \(R\asymp N^2\). Such a contribution cannot separately satisfy the \(e^{-2\pi R+O(N)}\) budget in [hot local capacity](hot-local-capacity.md). This holds even after any prescribed finite earlier jet block has been canceled, and has an actual positive integral intermediate realization. It does not exclude cancellations between different evolving blocks.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the canonical independent-temperature identity, its common-gap thermal cap, the explicit positive periodized S-vacuum reference, and the finite thermal-velocity identity. These are used in the cited notes without replaying their certificates. The helper polar_lift supplied the compact-source argument and its primary asymptotic citation.

## A uniform occupied window

Fix \(a\ge4\) and a common shifted-gap lower bound
\[
g>\frac1{4\pi}.
\]
Let \(\nu\) be any positive real canonical input with that gap. Constants below may depend on \(a,g\), but not on the selected integer spin.

**Theorem 1.** There exist \(D_0=D_0(a)\ge32\), \(R_0=R_0(a,g)\), and \(c=c(a,g)>0\) such that, whenever
\[
z\ge R_0,\qquad J\in\mathbb Z,\qquad z-|J|\ge D_0,
\]
one has

$$
\boxed{\qquad
\nu_J([z-6,z+6])
\ge
\frac{c}{\sqrt{z^2-J^2}}\,
\exp\!\left[
2\pi\sqrt a\bigl(\sqrt{z+J}+\sqrt{z-J}\bigr)
\right].
\qquad}
\tag{1}
$$

The same assertion, with a smaller \(c\), holds for an actual unit-cell quantization whose row cumulative discrepancy is at most one. Arbitrary subsequent movements of absolute size at most one per unit label preserve this mass in the enlarged window \([z-7,z+7]\).

### Fourier extraction at an unequal saddle

Use the scaled minorant

$$
\Phi(t)=
\left[\frac{\sin(\pi t/16)}{\pi t/16}\right]^4
\left(1-\frac{t^2}{36}\right).
\tag{2}
$$

The elementary calculation in hot-local-capacity, with the variable doubled, gives

$$
\Phi\le\mathbf1_{[-6,6]},\qquad
\operatorname{supp}\widehat\Phi\subset[-1/8,1/8],
\qquad
\widehat\Phi\in L^1,
\qquad
I_\Phi:=\int\Phi
=\frac{32}{3}-\frac{512}{9\pi^2}>0.
\tag{3}
$$

At a prescribed center \((z,J)\), put

$$
u_0=z+J,\quad v_0=z-J,\quad
p=\sqrt{a/u_0},\quad q=\sqrt{a/v_0},
\quad
\beta=\pi(p+q),\quad \gamma=\pi(p-q),
\tag{4}
$$

and

$$
H(z,J)
=\pi\sqrt a(\sqrt{u_0}+\sqrt{v_0})
=\beta z+\gamma J
=\pi a(p^{-1}+q^{-1}).
\tag{5}
$$

For energy frequency \(|s|\le1/8\) and angular coordinate \(|x|\le1/2\), the complex temperatures are

$$
p_c=p-i(s+x),\qquad q_c=q-i(s-x).
\tag{6}
$$

They give the direct kernel
\(e^{-\beta E-\gamma J'}e^{2\pi i(sE+xJ')}\).
Set \(m=\min(p,q)\), \(M=\max(p,q)\). Since \(|s\pm x|\le5/8\),

$$
\left[\min\bigl(\operatorname{Re}(1/p_c),
\operatorname{Re}(1/q_c)\bigr)\right]^{-1}
\le M+\frac{25}{64m},
\qquad
|p_cq_c|^{-1/2}\le m^{-1}.
\tag{7}
$$

Apply the canonical cap to the transformed primary term. Subtract the direct S-vacuum term and add the remaining translates of the positive periodized S-vacuum reference \(\mu_a\). The nonzero translates have imaginary denominators at least \(|k|-5/8\); their null factors and square-root prefactor give a summable cubic bound. The direct vacuum is bounded when \(M\) is bounded.

Project onto the selected row by integrating \(x\) against \(e^{-2\pi iJx}\). This phase has modulus one, irrespective of the row. For \(z-|J|\ge D\ge a\), the resulting estimate is

$$
\begin{aligned}
&\left|
\int e^{-\beta E-\gamma J+2\pi isE}\,
d(\nu_J-\mu_{a,J})(E)
\right|\\
&\hspace{1cm}\le
C_{a,g,D}(1+z)^C
\exp\!\left[
2\pi aM+\frac{25\pi a}{32m}
\right]
\le
C_{a,g,D}(1+z)^C
\exp\!\left[\frac{25}{32}H(z,J)+C_{a,D}\right].
\end{aligned}
\tag{8}
$$

Here \(M\le\sqrt{a/D}\), \(m^{-1}\le\sqrt{2z/a}\), and \(H\ge\pi a/m\). Fourier inversion against \(\widehat\Phi\) gives the same bound for the integral with \(\Phi(E-z)\) in place of \(e^{2\pi isE}\).

Thus the error fraction remains strictly below one when one chiral energy is much smaller than the other. No bound on the ratio \(u_0/v_0\) has been used.

### Uniform reference mass

Write \(u=E+J\), \(v=E-J\). The explicit reference row density is

$$
\rho_a(E,J)
=\frac{2W_a(\sqrt u)W_a(\sqrt v)}{\sqrt{uv}},
\qquad
W_a(r)=\cosh(2\pi\sqrt a\,r)
-\cosh(2\pi\sqrt{a-2}\,r).
\tag{9}
$$

At \(E=z+t\), its leading tilted action has the exact form

$$
\begin{aligned}
&2\pi\sqrt a(\sqrt{u_0+t}+\sqrt{v_0+t})
-\beta(z+t)-\gamma J\\
&\quad=
H(z,J)-\pi\sqrt a
\left[
\frac{(\sqrt{u_0+t}-\sqrt{u_0})^2}{\sqrt{u_0}}
+\frac{(\sqrt{v_0+t}-\sqrt{v_0})^2}{\sqrt{v_0}}
\right].
\end{aligned}
\tag{10}
$$

Consequently, as \(\min(u_0,v_0)\to\infty\),

$$
2\sqrt{u_0v_0}\,e^{-H(z,J)}
e^{-\beta(z+t)-\gamma J}\rho_a(z+t,J)
\longrightarrow1
\tag{11}
$$

for each fixed \(t\), uniformly in the ratio \(u_0/v_0\).

There is also a uniform global bound for the left side of (11), extended by zero below the physical edge. To see this, assume \(u_0\ge v_0\). For \(t\ge0\), the prefactor decreases and (10) only decreases the action. For \(-v_0/2\le t\le0\), the prefactor ratio is bounded. In the remaining region, \(v=v_0+t\le v_0/2\), the second action loss in (10) is at least a positive constant times \(\sqrt{v_0}\).

The elementary bound
\[
W_a(\sqrt v)\le C_a\min(v,1)e^{2\pi\sqrt{av}}
\]
removes the apparent edge singularity. If \(u_0\ge2v_0\), the other prefactor is bounded and the residual polynomial is at most \(C_a\sqrt{v_0}\). If \(u_0<2v_0\), both prefactors together are at most \(C_av_0\). In either case the action loss absorbs that polynomial uniformly. This proves the asserted global bound.

Dominated convergence against the integrable \(\Phi\), uniformly over all pairs \(\min(u_0,v_0)\ge D\) as \(D\to\infty\), now gives

$$
\int e^{-\beta E-\gamma J}\Phi(E-z)\,d\mu_{a,J}(E)
\ge
\frac{I_\Phi}{4\sqrt{u_0v_0}}e^{H(z,J)}
\tag{12}
$$

for a sufficiently large fixed \(D=D_0(a)\).

The error (8) is exponentially smaller than (12), uniformly as \(z\to\infty\), since
\[
H(z,J)\ge\pi\sqrt{2az},\qquad
\sqrt{u_0v_0}\le z.
\]
Positivity and \(\Phi\le\mathbf1_{[-6,6]}\) imply the corresponding lower bound for the actual tilted window. On that window,
\[
e^{-\beta E-\gamma J}
\le e^{-H(z,J)+6\beta},
\qquad \beta\le2\pi\sqrt{a/D_0}.
\]
Removing this bounded local tilt proves (1).

For a unit-cell quantization, interval mass changes by at most two. The right side of (1) tends to infinity uniformly, so its lower bound survives. Enlarging each window by one accounts for all previous bounded label movements. This proves the theorem.

## A matrix in the moving boundary region

Let

$$
A=\sqrt{aR},\qquad
N=\lfloor A/200\rfloor,\qquad
W=16N+14.
\tag{13}
$$

Choose an integer boundary row \(J_0\) with

$$
\frac R2\le |J_0|\le R-D_*,
\qquad D_*=D_0+32.
\tag{14}
$$

No lower bound growing with \(R\) is imposed on \(R-|J_0|\). Set \(\varepsilon=\operatorname{sgn}(J_0)\), and take the \(N+1\) inward rows

$$
J_\ell=\varepsilon(|J_0|-\ell),
\qquad 0\le\ell\le N.
\tag{15}
$$

For large \(R\), they have the same sign. The original energy windows have radius six and centers

$$
z_k=R+7+16k,\qquad 0\le k\le N.
\tag{16}
$$

After arbitrary previous movements of size at most one, their selected current nodes lie in the disjoint enlarged windows of radius seven, all inside \([R,R+W]\). Let their energies be \(X_i\).

Use normalized coordinates

$$
x=(E-R)/W,\qquad j=\ell/N,
\tag{17}
$$

and let \(v(x,j)\) be the vector of all monomials of bidegree at most \((N,N)\). Freeze at each current node the positive weight

$$
\omega_i=e^{-H(X_i,J_i)},
\qquad
\mathsf H_R=\sum_i\omega_i v_i v_i^{\mathsf T}.
\tag{18}
$$

These are fixed label weights during a correction. They are not differentiated when a node moves.

**Theorem 2.** Uniformly over the boundary rows in (14), for all sufficiently large \(R\),

$$
\boxed{\qquad
\lambda_{\min}(\mathsf H_R)
\ge
\frac{c_{a,g}}{R(N+1)^2}
\exp[H_0-15N],
\qquad
H_0=H(R,J_0).
\qquad}
\tag{19}
$$

To prove it, first apply (1) in each original window. Across its enlargement, the energy derivative of \(H\) is bounded by a constant depending only on \(a,D_0\). Thus its aggregate frozen weight is at least
\[
\frac{c}{R}e^{H(z_k,J_\ell)}.
\]
Increasing \(E\) and decreasing \(|J|\) both increase \(H(E,J)\), so
\[
H(z_k,J_\ell)\ge H_0.
\]
Each selected enlarged window therefore has frozen weight at least \(cR^{-1}e^{H_0}\).

Arbitrary points in different enlarged windows satisfy

$$
|x_k-x_l|
\ge\frac{16|k-l|-14}{16N+14}
\ge\frac{|k-l|}{15N}.
\tag{20}
$$

The energy Lagrange cardinal polynomials have total coefficient norm at most \((60e)^N\). The spin grid \(\ell/N\) gives \((4e)^N\). For any polynomial \(P(x,j)\), choose in every window a selected node where \(|P|\) is minimal. Tensor interpolation yields

$$
\|P\|_{\rm coeff}
\le(240e^2)^N
\max_{k,\ell}\min_{\text{window }k,\text{ row }\ell}|P|.
\tag{21}
$$

At least one full occupied window therefore has squared \(|P|\) at least \((240e^2)^{-2N}\|P\|_{\rm coeff}^2\). Its actual aggregate weight and \(2\log(240e^2)<15\) prove (19), with the displayed harmless polynomial slack.

The theorem uses aggregate mass of actual nodes. It does not assume pointwise density, a particular multiplicity, or an exponentially small mesh. It remains valid after all previous bounded label movements.

## Fresh correction with frozen label weights

The thermal-velocity calculation permits arbitrary fixed positive weights. For
\[
1\le\lambda\le2\pi,\qquad
T_R=-\lambda I+W^{-1}D_x,
\]
one has \(\|D_x\|\le N\), \(N/W\le1/16\), and uniform bounds on \(T_R\) and \(T_R^{-1}\). Define

$$
\alpha_i=e^{\lambda X_i}\omega_i,\qquad
\psi_i=\mathsf H_R^{-1/2}v_i,\qquad
\delta_i(z)=\alpha_i\psi_i^{\mathsf T}z.
\tag{22}
$$

The identity
\(\sum_i\omega_i\psi_i\psi_i^{\mathsf T}=I\)
is unchanged. The derivative of the physical moment map
\(\sum_i e^{-\lambda(X_i+\delta_i)}v((X_i+\delta_i-R)/W,j_i)\)
has the same exact normalization as in [thermal velocity capacity](thermal-velocity-capacity.md). Its normalized Hessian is bounded by \(e^{\lambda r}\Lambda_1(r)\). No derivative of \(\omega_i\) occurs.

Consider fresh quantization of any subcollection of complete original unit cells in the selected rows whose hulls intersect \([R,R+W]\). Include enough cells that the control windows are integral; already integral control labels may also be used. Theorem 1 implies mass greater than two in every nearby width-twelve window. Consequently the local unit-cell hulls have length at most twelve and the new source is supported in
\[
[R-12,R+W+12].
\]
The choice \(D_*=D_0+32\) keeps these neighboring windows in the scope of Theorem 1.

The row cumulative discrepancy of this source has absolute value at most one, including when already processed cells are omitted. Integration by parts therefore bounds its actual local thermal moment vector by

$$
\|b_R\|
\le C(N+1)^2 e^{-\lambda R}.
\tag{23}
$$

The fixed twelve-unit enlargement changes only \(C\): polynomial evaluation on the enlarged normalized interval is bounded by \((N+1)(1+12/W)^N\).

For all selected nodes, \(H(X_i,J_i)\ge H_0\), so

$$
\max_i\alpha_i
\le e^{\lambda(R+W)-H_0}.
\tag{24}
$$

Combining (19), (23), and (24), exactly one inverse matrix loss enters both nonlinear control products:

$$
\Lambda_0s,\ \Lambda_1(1)s
\le
\operatorname{poly}_{a,g}(R,N)
\exp[-2H_0+\lambda W+15N],
\qquad
s=\|\mathsf H_R^{-1/2}T_R^{-1}b_R\|.
\tag{25}
$$

Since \(H_0\ge\pi\sqrt2\,A\) and

$$
\lambda W+15N
\le(32\pi+15)N+28\pi
<0.578A+28\pi,
\tag{26}
$$

the nonlinear contraction closes for all sufficiently large \(R\). It gives an exact local correction with

$$
\boxed{\qquad
\max_i|\delta_i|\le e^{-8\sqrt{aR}}.
\qquad}
\tag{27}
$$

All moments of bidegree at most \((N,N)\) at the selected thermal rate are corrected. This preserves every self-dual physical jet through order \(N\) when \(\lambda=2\pi\), and every order-three forbidden jet through order \(N\) when \(\lambda=\pi\sqrt3\). For the latter, interpolate the factor \((-1)^J\) on the \(N+1\) selected rows, as in hot-local-capacity.

The correction preserves positive integer multiplicities, integer spins, the physical cone, the original gap, and thermal convergence. It is a finite local operation. Iterating equality of all thermal moments to a nonintegral reference would still force equality of the measures and is not proposed.

For a crossing-only inherited source \(r_R\), defined by the minimum extension in the local coefficient norm, the same calculation gives

$$
\Lambda_0s_R,\ \Lambda_1(1)s_R
\le
\operatorname{poly}_{a,g}(R,N)
e^{\lambda R-2H_0+\lambda W+15N}\|r_R\|.
\tag{28}
$$

For example, \(\|r_R\|\le e^{-\lambda R+A}\) suffices for a correction with movements at most \(e^{-7A}\). No such estimate for the complete inherited defect is proved here.

## A compact physical source cannot be bounded separately

Let a fixed compact atomic change have nonzero energy aggregate

$$
\sigma_E=\sum_{j=1}^{s}c_j\delta_{E_j}\ne0,
\qquad
E_j>0,
\tag{29}
$$

where the \(E_j\) are distinct. The coefficients may come from several spin rows; only their aggregate at each energy enters this subsection.

For odd \(k\), the radial kernel

$$
f_k(E)=e^{-2\pi E}L_k(4\pi E)
\tag{30}
$$

is a physical self-dual crossing kernel of order at most \(k\). Indeed,

$$
\sum_{k\ge0}f_k(E)z^k
=\frac1{1-z}
\exp\!\left[-2\pi E\frac{1+z}{1-z}\right].
\tag{31}
$$

Writing \(y=(1+z)/(1-z)\), the right side is
\((1-z^2)^{-1/2}\sqrt y\,e^{-2\pi yE}\).
The prefactor is even in \(z\), and \(y\mapsto1/y\) is \(z\mapsto-z\). Thus its odd coefficients belong to the physical crossing span.

The fixed-argument Laguerre asymptotic, with \(\alpha=0\), gives

$$
\sigma(f_k)
=k^{-1/4}
\sum_{j=1}^{s}
\frac{c_j}{\sqrt\pi(4\pi E_j)^{1/4}}
\cos\!\left(4\sqrt{\pi E_jk}-\frac\pi4\right)
+O_\sigma(k^{-3/4}).
\tag{32}
$$

The asymptotic formula and phase normalization are [DLMF 18.15.14–16](https://dlmf.nist.gov/18.15#iv).

For any fixed nonzero \(\omega\),
\[
\sum_{\substack{N/2\le k\le N\\k\ {\rm odd}}}
e^{i\omega\sqrt k}=O_\omega(\sqrt N).
\]
Integral comparison proves this: the integrated phase becomes elementary after \(u=\sqrt k\), and the total derivative error is \(O(\sqrt N)\). Expanding the squared trigonometric sum in (32), all cross-frequencies vanish in the normalized average because the \(E_j\) are distinct. The doubled frequencies in the diagonal terms also vanish. Therefore

$$
\frac1{\#\{k\in[N/2,N]:k\ {\rm odd}\}}
\sum_{\substack{N/2\le k\le N\\k\ {\rm odd}}}
k^{1/2}|\sigma(f_k)|^2
\longrightarrow
\frac12\sum_j\frac{c_j^2}{\pi\sqrt{4\pi E_j}}>0.
\tag{33}
$$

Every sufficiently large \(N\) consequently contains an odd \(k\in[N/2,N]\) with

$$
|\sigma(f_k)|\ge c_\sigma N^{-1/4}.
\tag{34}
$$

Now use a hot-band coordinate \(E=R_N+W_Nx\) with
\[
R_N\asymp N^2,\qquad W_N\asymp N.
\]
Set \(Z=4\pi(R_N+W_N)\). The finite Laguerre series, with absolute coefficients, gives

$$
\begin{aligned}
\|L_k(4\pi(R_N+W_Nx))\|_{\rm coeff}
&\le L_k(-Z)\\
&\le \frac{Z^k}{k!}\exp(k^2/Z)
\le \exp[N\log N+O(N)]
\qquad (k\le N).
\end{aligned}
\tag{35}
$$

For the middle inequality, divide each term of degree \(k-r\) by the leading term \(Z^k/k!\); its ratio is at most \((k^2/Z)^r/r!\).

Let \(r_N(\sigma)\) be the crossing-only local source norm, namely the supremum of \(|\sigma(f)|\) over physical kernels through order \(N\) whose polynomial in the local coordinates has coefficient norm at most one. The spin-independent kernel (30), normalized using (35), belongs to this class. Hence

$$
\boxed{\qquad
\|r_N(\sigma)\|
\ge
\exp[-N\log N-O_\sigma(N)]
\qquad}
\tag{36}
$$

for every sufficiently large \(N\).

This is much larger than \(e^{-2\pi R_N+O(N)}\). Vanishing of any prescribed fixed finite set of earlier physical jets does not affect the proof: the odd order in (34) eventually exceeds that set.

### Actual integral realization

The accepted canonical integer construction permits a prescribed first scalar level of multiplicity two; see the first-level specification in [the input setup](../input/paper/sections/02-setup.tex). Choose such an input at an admissible small positive gap fraction and sufficiently large \(a\), so the actual near-\(a\) reserve in thermal-velocity-capacity is separated from the gap.

Move one of the two scalar units at \(g\) to \(g+h\), keeping the other at \(g\). For any prescribed fixed jet order \(K\), the finite actual thermal matrix is nonsingular once \(a\) is sufficiently large. Its local nonlinear correction therefore restores the full thermal polynomial block through \(K\) for sufficiently small nonzero \(h\), using only finitely many labels in the separated near-\(a\) reserve.

The resulting \(Q'\) remains positive integral, has the original canonical vacuum and exact gap \(g\), integer spins, and all-temperature convergence. Its physical jets through \(K\) equal those of the original modular integer spectrum \(Q\). The compact change
\[
\sigma=Q'-Q
\]
has nonzero energy aggregate: its coefficient at \(g\) is \(-1\), and all correcting labels lie in the separate reserve. Thus (36) applies to an actual partially corrected integer intermediate, whose current canonical crossing defect is precisely \(\sigma\).

This example does not claim that \(Q'\) is modular. It shows that correct finite earlier jets do not imply the later hot-band budget, even within the actual positive integral class with the desired vacuum and gap.

## Consequence for the remaining construction

The boundary reserve supplies actual mass and a stable low-degree polynomial frame throughout \(R-|J|\ge D_*\), including the moving boundary scale required by elliptic-angular-phase-obstruction. Its proof is independent of any growing-spin density assumption.

The conditional high-degree physical matrix remains a separate problem. The fixed-cone obstruction uses old physical counterterms before measuring the new block, whereas (19) controls polynomials of degree only \(O(\sqrt R)\) in explicit local coordinates. No implication from (19) to the missing conditional lower bound is asserted.

Likewise, (36) concerns one fixed compact contribution. In a genuine cascade the current defect is a sum of evolving contributions, and later blocks may cancel the earlier one. The result rules out a proof that bounds old frozen blocks separately at the hot \(e^{-\lambda R}\) scale. It leaves a correlated inherited-source estimate, or a jointly projected frame using the moving boundary reserve, as the necessary next ingredient.
