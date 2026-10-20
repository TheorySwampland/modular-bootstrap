# An actual residual cell direction

Removing the degree-\(O(a)\) physical block does not remove every fluctuation of an actual non-Dirac unit cell. This note gives an explicit remaining radial direction and compares it with the complete derivative response, including the actual raw tail capacity.

The principal conclusion concerns a finite bulk whose later correcting reservoirs recede to infinity. If an original nonreserved cell has two distinct energies of positive probability, its projected covariance stays nonzero in a finite physical radial direction that annihilates every bulk derivative observation. The available response in that direction decays like \(e^{-(4\pi-\beta)R}\), up to a polynomial, for a reservoir above \(R\). Its actual inverse-Schur cost therefore diverges exponentially. This includes bounded movement scales on all available tail units; it does not rely on normalizing away their multiplicity.

A separate statement retains the exact nonlinear initialization and its moved derivative Gram. Two possible outcomes of the same actual cell lead to a paired lower bound on the subsequent correction cost. The statements exclude pushing every later reservoir arbitrarily far away while keeping only a finite bulk available. They do not exclude repair using all actual cells or a globally correlated choice of the rounding outcomes.

There is also a quantitative direction at the existing normalized-tail onset. If an actual randomized cell below the near-\(a\) band has two atoms of probabilities \(p,q\) separated by \(\delta\le1\), the remaining relative covariance is at least \(c_\kappa pq\delta^3/a^7\), under explicit smallness conditions on the initialization error. This is a data-dependent polynomial lower bound, not a uniform obstruction to every useful notion of smallness.

The [entry](../ENTRY.md) was reread in full. The common input, deterministic bulk, original unit cells, low physical block, and nonlinear initialization are those of [nonlinear covariance initialization](initialized-covariance.md). The source covariance is the actual cell covariance, with its deterministic reserve bias retained. The `polar_lift` helper developed the fixed-onset packet estimate below. No nonmodular test spectrum is introduced.

## Actual cell and finite bulk

Fix the charge and an actual canonical modular input \(\nu\). Let

$$
\mathcal B=\{(b_i,J_i,s_i):1\le i\le M\}
\tag{1}
$$

be the fixed finite bulk used to solve an independent physical block \(\Phi=(\phi_1,\ldots,\phi_m)\). Zero-scale coordinates can be omitted. Assume its old derivative Gram is positive:

$$
G_{\mathcal B}
=\sum_{i=1}^M s_i^2
\Phi'(b_i,J_i)\Phi'(b_i,J_i)^{\mathsf T}>0.
\tag{2}
$$

The actual near-\(a\) reserve supplies (2), with the quantitative lower bound already established in the preceding note.

Suppose one original nonreserved unit cell \(\mu\), in a fixed integer-spin row \(J_*\), contains two atoms

$$
x\ne y,\qquad
p=\mu(\{x\})>0,\qquad q=\mu(\{y\})>0.
\tag{3}
$$

The cell is bounded and remains outside the reserved cells as their tail onset grows. Its probabilities are those of the actual input, including any splitting of original atomic weights into unit cells. They may be very small.

For an arbitrary positive-measure input, the corresponding hypothesis is that \(\mu\) is non-Dirac and has two separated positive-probability subsets. The analytic test constructed below is then chosen near two support points; continuity supplies separated neighborhoods of positive probability. The discrete setting of the question directly gives (3) for each non-Dirac cell.

Let \(\mathcal T_R\) be any additional correcting coordinates whose energies are at least \(R\), with scales bounded by a fixed \(s_*\). The only global capacity assumption is

$$
\sup_R\sum_{i\in\mathcal T_R}e^{-\beta x_i}
\le M_\beta<\infty
\qquad(\beta>0).
\tag{4}
$$

This assumption is automatic for retained subsets of the actual rounded unit nodes in the preceding construction, even with their raw multiplicities and after uniformly bounded movements. For example, a row CDF error at most two gives

$$
N_Q(E)\le N_\nu(E)+4E+2,
\qquad
\sum_i e^{-\beta E_i}
\le\int e^{-\beta E}\,d\nu+\frac4\beta+2.
\tag{5}
$$

A common movement bound \(h\) multiplies the right side by at most \(e^{\beta h}\). Thus the constants in (4) can be fixed for the common actual input, independently of \(R\).

## Finite radial Hermite interpolation

Let \(\mathcal V\) denote the finite span of the physical odd Laguerre functions

$$
\varphi_{2n+1}(E)
=e^{-2\pi E}L_{2n+1}(4\pi E).
\tag{6}
$$

**Lemma 1.** Values and first energy derivatives at finitely many distinct positive energies are independent linear functionals on \(\mathcal V\). Consequently, arbitrary finite Hermite data at those energies are realized by a finite physical radial test.

**Proof.** A linear relation would give a compactly supported radial distribution

$$
\sigma=\sum_\ell
\bigl(c_\ell\delta_{t_\ell}+d_\ell\delta'_{t_\ell}\bigr)
\tag{7}
$$

that annihilates every function in (6). Its radial lift to \(\mathbb R^2\) is a compactly supported tempered distribution. Finite odd radial Hermite sums are dense in the radial Fourier-odd Schwartz space, so the Fourier-odd projection of this distribution is zero. Its Fourier transform therefore equals itself.

The Fourier transform of a compactly supported distribution is an entire function on the real plane. If it is also compactly supported as a distribution, that function vanishes on a nonempty open set and hence identically. Thus \(\sigma=0\), which forces every coefficient in (7) to vanish. The finite interpolation map is therefore onto. \(\square\)

This proof supplies a terminating finite construction: increase the odd Laguerre degree until the finite value-and-derivative matrix has full row rank, then solve the interpolation system. No unknown infinite test is required.

Apply the lemma to the distinct energies occurring in the finite bulk, together with \(x,y\). There is \(f\in\mathcal V\) such that

$$
f'(b_i)=0\quad(1\le i\le M),
\qquad f(x)-f(y)=1.
\tag{8}
$$

The cell energies may coincide with some bulk energies; simultaneous value and derivative constraints remain legitimate. Write

$$
f(E)=e^{-2\pi E}P(E),\qquad \deg P=D.
\tag{9}
$$

The direction depends on the actual bulk and the actual cell. Its finite degree and coefficient size are not asserted to be uniform in those data.

## Raw tail response

For every fixed \(0<\beta<4\pi\), equations (4) and (9) imply, for sufficiently large \(R\),

$$
\begin{aligned}
\mathsf A_R(f)
&:=\sum_{i\in\mathcal T_R}s_i^2|f'(x_i)|^2\\
&\le C_{f,\beta}M_\beta
(1+R)^{2D}e^{-(4\pi-\beta)R}.
\end{aligned}
\tag{10}
$$

Indeed, \(|f'(E)|^2\le C_f(1+E)^{2D}e^{-4\pi E}\), and
\((1+E)^{2D}e^{-(4\pi-\beta)E}\) decreases for
\(E\ge 2D/(4\pi-\beta)\). The factor \(e^{-\beta E}\) is then summed using (4).

The raw bulk contribution is exactly zero by (8). Thus (10) bounds the complete retained observation of this test. Large actual multiplicities are already included in \(M_\beta\); they cannot overcome the fixed positive-temperature decay when the entire reservoir recedes.

## Actual projected covariance

Let \(A_R\) be the old derivative matrix using every coordinate in
\(\mathcal B\cup\mathcal T_R\), and let \(G_R=A_RA_R^{\mathsf T}\).
Then \(G_R\ge G_{\mathcal B}>0\). Define

$$
\begin{aligned}
c_R(f)
&=\sum_{i\in\mathcal B\cup\mathcal T_R}
s_i^2\Phi'(x_i,J_i)f'(x_i),\\
\lambda_R&=G_R^{-1}c_R(f),\\
\widetilde f_R(E,J)&=f(E)-\lambda_R^{\mathsf T}\Phi(E,J).
\end{aligned}
\tag{11}
$$

The bulk term in \(c_R(f)\) vanishes. Each component of \(\Phi'\) is an exponentially decaying polynomial. Applying (10) to that finite list and using Cauchy--Schwarz gives

$$
\|\lambda_R\|
\le C(1+R)^{D+d}e^{-(4\pi-\beta)R}
\longrightarrow0,
\tag{12}
$$

where \(d\) bounds the polynomial degrees of the old kernels and the constant may depend on \(G_{\mathcal B}^{-1}\). In particular,

$$
\widetilde f_R(x,J_*)-\widetilde f_R(y,J_*)
\longrightarrow1.
\tag{13}
$$

Let \(b_R=b_{{\rm res},R}+\xi_R\) be the actual source, with deterministic reserve bias and independent nonreserved original cells. The linearly initialized source evaluated on \(f\) is exactly

$$
(P_Rb_R)(f)=b_R(\widetilde f_R).
\tag{14}
$$

The cell in (3) alone supplies

$$
\begin{aligned}
\operatorname{Var}\bigl[(P_Rb_R)(f)\bigr]
&\ge\operatorname{Var}_\mu(\widetilde f_R)\\
&\ge pq\left|
\widetilde f_R(x,J_*)-\widetilde f_R(y,J_*)
\right|^2\\
&\ge pq/4
\end{aligned}
\tag{15}
$$

for sufficiently large \(R\). Other independent cells add nonnegative variance. The reserve bias is retained in the mean and cannot lower this second moment.

The exact one-direction Schur complement is

$$
S_R(f)
=\mathsf A_R(f)-c_R(f)^{\mathsf T}G_R^{-1}c_R(f)
\le\mathsf A_R(f).
\tag{16}
$$

If it vanishes while (15) holds, the projected source is already outside the linear response range. Otherwise the actual inverse-Schur second moment satisfies

$$
\boxed{
\mathcal D_{{\rm lin},R}
\ge
\frac{pq}{4C_{f,\beta}M_\beta}
(1+R)^{-2D}e^{(4\pi-\beta)R}.
}
\tag{17}
$$

This is a lower bound for the single appended physical direction \(f\), and hence for any larger family containing it. It applies after the entire old block has been removed exactly at the linear level.

For a non-atomic cell, choose distinct support points and interpolate their values as in (8). Real analyticity and continuity give two fixed separated neighborhoods of probabilities \(p,q>0\) on which \(f\)-values differ by at least \(1/2\). Equation (12) preserves a difference at least \(1/4\) for large \(R\), giving (15) with \(pq/16\) and the corresponding change in (17).

Consequently, this scheme cannot give a uniform small relative covariance bound
\(C_{{\rm projected},R}\le\epsilon_R S_R\) with bounded \(\epsilon_R\) as \(R\to\infty\). The obstruction comes from one actual randomized cell, not from a worst direction unrelated to the source.

## Exact nonlinear branch

The preceding covariance statement uses the fixed linear projection. The following separate argument includes the exact low-block solve and its moved Gram.

Fix all original cell representatives other than the cell in (3). Compare the two actual outcomes \(x\) and \(y\). Suppose these two energies lie outside the compact band containing every permitted bulk position during initialization. This holds, for example, for a nonreserved cell strictly below the bulk with enough separation for the specified exponentially small bulk movements.

For each \(R\), freeze an actual tail reserve above \(R\) and perform the exact low initialization using the bulk and that tail, as in [nonlinear covariance initialization](initialized-covariance.md). Couple all common cell choices across \(R\). Assume the tail replacements change the original cell rounding only above \(R\), with uniformly bounded row CDF discrepancy; the accepted whole-cell reserve and disjoint spare surgery have this property.

For raw tail scales this step uses only the finite physical low-feature map. Equation (4) makes its derivative matrix square summable, and the normalized low Hessian has the same uniform bound as before. The coisometry contraction therefore still applies. A bounded observation operator on the complete \(\mathcal H_8\) space is not needed for the finite-test estimates in this section.

There are limiting bulk-only initialized configurations, denoted
\(\mathcal B_\infty^x\) and \(\mathcal B_\infty^y\). Their bulk positions satisfy, for some fixed polynomial \(P_0\),

$$
\max_i|b_{i,R}^{\,v}-b_{i,\infty}^{\,v}|
\le P_0(R)e^{-2\pi R},
\qquad v\in\{x,y\}.
\tag{18}
$$

Here and below all constants are at the fixed charge and fixed actual input. To justify (18), use common low coordinates \(w\) with displacement
\(s_i^2\Phi'(x_i,J_i)^{\mathsf T}w\). The remote change of the initial low source is at most
\(\operatorname{poly}(R)e^{-2\pi R}\) by rowwise CDF integration by parts. The tail part of the low nonlinear map and its derivative is at most
\(\operatorname{poly}(R)e^{-(4\pi-\beta)R}\) by (4), for any fixed \(0<\beta<2\pi\). The bulk-only normalized map has the same uniform local contraction as the earlier initialization. Stability of its fixed point gives (18). This argument keeps the actual low source and does not replace its Gram by an expectation.

Use Lemma 1 again, now prescribing a finite radial test \(F\) by

$$
\begin{gathered}
F(x)=1,\qquad F(y)=0,\\
F(b)=F'(b)=0
\quad\text{at every energy in }
\mathcal B_\infty^x\cup\mathcal B_\infty^y.
\end{gathered}
\tag{19}
$$

The separation assumption ensures that these data are consistent. Let \(r_R^x,r_R^y\) be the exact initialized sources. All common original cells and the canonical vacuum cancel in their difference. The limiting bulk contributions vanish by (19), while the one changed unit contributes one. The tail movements contribute at most
\(\operatorname{poly}(R)e^{-(4\pi-\beta)R}\), again by (4) and their low-coordinate displacement formula. Therefore

$$
r_R^x(F)-r_R^y(F)\longrightarrow1.
\tag{20}
$$

In particular, the difference has magnitude at least \(1/2\) for all sufficiently large \(R\).

The actual moved bulk derivative observations are small because \(F'\) vanishes at both limiting bulk configurations. Equations (18), (19), and the raw tail estimate give

$$
\begin{aligned}
\mathsf U_R^{\,v}(F)
&:=\sum_{i\in\mathcal B\cup\mathcal T_R}
s_i^2|F'(x_{i,R}^{\,v})|^2\\
&\le C(1+R)^K e^{-(4\pi-\beta)R},
\qquad v\in\{x,y\},
\end{aligned}
\tag{21}
$$

where \(0<\beta<2\pi\) is fixed and \(K<\infty\) depends on the chosen finite test and low block. The bulk term is \(O(P_0(R)^2e^{-4\pi R})\); the tail term uses the thermal bound for the actual moved nodes.

Let \(\mathcal C_R^{\,v}\) be the squared minimum scaled linear movement required at that actual initialized configuration to cancel the next test \(F\) while preserving every solved old constraint. If the new equation is outside the available range, set the cost to infinity. The current Schur complement is at most the unprojected observation (21), so

$$
\mathcal C_R^{\,v}
\ge\frac{|r_R^v(F)|^2}{\mathsf U_R^{\,v}(F)}.
\tag{22}
$$

Combining (20)--(22) proves

$$
\boxed{
\max\{\mathcal C_R^x,\mathcal C_R^y\}
\ge c(1+R)^{-K}e^{(4\pi-\beta)R}.
}
\tag{23}
$$

For the conditional cell law, retaining just these two atoms also gives

$$
p\mathcal C_R^x+q\mathcal C_R^y
\ge
\frac{pq}{4(p+q)C}
(1+R)^{-K}e^{(4\pi-\beta)R}.
\tag{24}
$$

This follows from
\(pu^2+qv^2\ge pq(u-v)^2/(p+q)\).
It is a conditional paired-branch statement with the other cell choices fixed; its test and constants may depend on those common choices. Equation (17), in contrast, is the unconditional exact projected-covariance lower bound.

The nonlinear remainder does not cancel the direction in (23): the test was constructed at the two actual limiting initialized bulk configurations, and the estimate uses their actual moved derivative Grams. No comparison through an uncontrolled factor \(q_a\Lambda\) is required.

## A quantitative direction at the existing onset

The receding-tail limit is unnecessary for a weaker, explicit lower bound in the normalized-tail chart of [nonlinear covariance initialization](initialized-covariance.md). Suppose an actual nonreserved unit cell lies wholly below the bulk band and contains atoms

$$
\kappa a\le x<y<e_-a,\qquad
p,q>0,\qquad
\delta=\min\{1,y-x\}.
\tag{25}
$$

Keep the full raw near-\(a\) bulk, the normalized PQR tail, and its finite spares. The latter have the accepted radial upper observation bound
\(\mathsf S_{\rm tail}(f)\le C\|f\|_3^2\). The shrinking of tail scales used to preserve its frame can only improve this upper bound. With the tail mesh sufficiently fine and the spare scales bounded by \(2^{-\ell}/16\), its constant is independent of the number of spare observations.

There exists a radial anti-Hankel test \(f\), approximable by finite physical tests, such that

$$
\begin{gathered}
f(x)-f(y)\ge\frac34,\qquad
\mathsf S_{\rm bulk}(f)\le1,\\
\mathsf S_{\rm all}(f)\le B:=C_\kappa a^7\delta^{-3},
\qquad
\|f\|_8\le H:=C_\kappa a^{25/2}\delta^{-15/2}.
\end{gathered}
\tag{26}
$$

Here is a concrete construction. Put

$$
r_0=\sqrt{2x},\quad
\ell=\frac{\delta}{100r_0},\quad
m=\lceil10a\rceil,\quad
K=\frac{C_0m}{\ell},
\tag{27}
$$

where \(C_0\) is a sufficiently large absolute constant. Let \(\eta_\epsilon\) be a nonnegative smooth mollifier of width
\(\epsilon=(100m)^{-1}\), and define

$$
p_m(t)=(1-t^2)_+^{m+2},
\qquad
\beta_m(t)=
\frac{(p_m*\eta_\epsilon)(t)}
{(p_m*\eta_\epsilon)(0)}.
\tag{28}
$$

The denominator lies between \(1/2\) and \(1\). The mollification is included to make the packet smooth to every order. Its support lies in \([-2,2]\), its value at zero is one, and differentiating the polynomial before convolution gives

$$
\|\beta_m^{(k)}\|_\infty\le C_km^k
\quad(k\le8),\qquad
\|\beta_m^{(m-j)}\|_1
\le C^{m+1}m^{m-j}
\quad(j=0,1,2).
\tag{29}
$$

Define a radial function on \(\mathbb R^2\) and then its Fourier-odd part:

$$
\begin{aligned}
\Phi(r)&=\beta_m((r-r_0)/\ell)e^{iK(r-r_0)},\\
f(E)&=\operatorname{Re}
\left[\Phi(\sqrt{2E})-\widehat\Phi(\sqrt{2E})\right].
\end{aligned}
\tag{30}
$$

The Fourier convention is \(e^{-2\pi iz\cdot\xi}\). The compact packet is smooth and supported away from the origin, so \(f\) is Schwartz and anti-Hankel. Its direct term is supported within \(\delta/20\) of \(x\), hence vanishes at \(y\) and throughout the bulk band.

For \(r'=\sqrt{2E}\), the radial Fourier integral before angular integration has phase
\((K-2\pi r'\cos\theta)r\). On
\(\kappa a\le E\le e_+a+1\), its radial derivative has magnitude at least \(K/2\). Integrating \(m\) times in \(r\), using (29), gives

$$
\begin{aligned}
|\widehat\Phi(r')|
&\le Cr_0\ell
\left(\frac{Cm}{K\ell}\right)^m,\\
|\partial_E\widehat\Phi(\sqrt{2E})|
&\le C\frac{r_0^2\ell}{r'}
\left(\frac{Cm}{K\ell}\right)^m.
\end{aligned}
\tag{31}
$$

For the second line, differentiate the Fourier kernel first; the radial amplitude is a constant multiple of \(r^2/r'\). There are no boundary terms. Increasing \(C_0\) gives

$$
|\widehat\Phi(\sqrt{2E})|
+|\partial_E\widehat\Phi(\sqrt{2E})|
\le C_\kappa\delta\,16^{-m}
\tag{32}
$$

on that whole interval. Thus the first two assertions in (26) follow: the raw bulk count is at most
\(\operatorname{poly}(a)e^{2\pi(1+e_+)a}\), which is dominated by the squared decay in (32).

For completeness, the weighted norm bound follows directly from Plancherel. On the annulus,
\(|D^j\Phi|\le C_jK^j\) for \(j\le8\), and its area is \(O(r_0\ell)\). For \(p=3,9\),

$$
\int_0^\infty E^p|f'(E)|^2\,dE
\le C_p r_0\ell
\left(r_0^{2p-2}K^2+r_0^2K^{2p-2}\right).
\tag{33}
$$

The Fourier contribution uses derivatives of order \(p-1\) of \(z_j\Phi(z)\). Since \(K\ge r_0\), this gives

$$
\|f\|_3^2\le Cr_0^3\ell K^4
\le C_\kappa a^7\delta^{-3}.
\tag{34}
$$

For a radial test, the row multiplicity in the full trace norm is at most \(2E+1\). Therefore

$$
\|f\|_8^2
\le3\int_0^\infty(1+E)^9|f'(E)|^2\,dE
\le C_\kappa a^{25}\delta^{-15}.
\tag{35}
$$

The interval \(E\le1\) is bounded separately using
\(\sup|\nabla^2\widehat\Phi|\le Cr_0^3\ell\). This proves the remaining assertions in (26).

To compare with the exact low projection, let \(G\) be the retained old Gram and write
\(P^*f=f-\lambda^{\mathsf T}\Phi_{\rm old}\), where \(\Phi_{\rm old}\) is the physical low-feature vector. The frame identity and \(G\ge e^{-10\eta a}I\) give

$$
\|\lambda\|\le e^{5\eta a}\sqrt{\mathsf S_{\rm all}(f)}.
\tag{36}
$$

The low features at \(x,y\) are exponentially small. With
\(\varepsilon=e^{-(2\pi\kappa-6\eta)a}\), it follows that

$$
|(P^*f)(x,J_*)-(P^*f)(y,J_*)|
\ge\frac34-2\varepsilon\sqrt B.
\tag{37}
$$

The actual projected cell covariance and the corresponding Schur response consequently obey

$$
C_{\rm projected}(f,f)
\ge pq\left(\frac34-2\varepsilon\sqrt B\right)_+^2,
\qquad
S_{\rm cond}(f)\le B.
\tag{38}
$$

In particular, if \(\varepsilon\sqrt B\le1/8\), then

$$
\boxed{
\frac{C_{\rm projected}(f,f)}{S_{\rm cond}(f)}
\ge\frac{pq}{4B}
\ge c_\kappa pq\,\frac{\delta^3}{a^7}.
}
\tag{39}
$$

This lower bound uses the actual fractional probabilities and separation. It holds at the chosen tail's existing onset.

The nonlinear covariance and chart bounds from the preceding note retain the same direction. Put
\(q_a=e^{-3\pi\kappa a}\) and \(c_*=2K_2s_*^2\). For the exact initialized source \(r\),

$$
\operatorname{Var}r(f)
\ge
\left[
\sqrt{pq}\left(\frac34-2\varepsilon\sqrt B\right)_+
-q_aH
\right]_+^2,
\tag{40}
$$

while every actual moved observation satisfies

$$
\mathsf S_{\rm moved}(f)
\le\left(\sqrt B+c_*\varepsilon H\right)^2.
\tag{41}
$$

Since the current Schur response is no larger than (41), the expected next correction cost while preserving the initialized block is at least

$$
\boxed{
\frac{
\left[
\sqrt{pq}\left(\frac34-2\varepsilon\sqrt B\right)_+
-q_aH
\right]_+^2
}{
\left(\sqrt B+c_*\varepsilon H\right)^2
}.
}
\tag{42}
$$

For example, when \(p,q,\delta\) are bounded below by inverse powers of \(a\), all displayed exponential error terms are negligible and this remains a polynomial lower bound. This prevents identifying the size of the remaining covariance with the exponentially small nonlinear remainder. It does not prevent a polynomial upper bound that is sufficiently small for a different construction.

Finally, finite odd Laguerre sums approximate (30) in Schwartz topology by harmonic-oscillator expansion. The actual source and retained observation operator are continuous in the trace norm, and the finitely many displayed evaluations are continuous as well. Thus a finite physical radial test retains (38)--(42) with any prescribed small constant loss. The direction belongs to a finite future constraint family.

## Limitation

The estimates depend on a specified actual non-Dirac cell, its probabilities, the finite bulk, and a finite physical interpolation problem. They do not assert a uniform lower bound when all fractional probabilities or energy separations become small with charge.

They rule out one continuation mechanism: freezing all available non-tail correction coordinates into a fixed finite bulk, then hoping that arbitrarily remote actual reservoirs will make the remaining independent-cell source inexpensive. Every fixed positive-temperature bound suppresses those remote observations of a finite physical test, including their full raw capacity.

A successful correlated construction can still use earlier nonreserved cells, revise its cell choices jointly, or enlarge its correcting bulk with the source. The present theorem places no obstruction on those mechanisms and does not determine \(\gamma_{\mathbb Z}\).
