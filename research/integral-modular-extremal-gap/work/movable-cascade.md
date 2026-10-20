# A permanent movable-node cascade

Earlier integer nodes can remain available for later corrections. The correct cost of adding a physical crossing constraint is its actual defect divided by the derivative Gram left after preserving the earlier constraints. This note proves a summable nonlinear cascade criterion in that norm, identifies its exact linear source condition, and supplies a quantitative initialization from the actual input: all physical crossing jets through an order proportional to $a$ can be realized by an integral spectrum with exponentially small movements of nodes near energy $a$.

The last statement is a growing-order finite-jet result, not exact modularity at one fixed charge. The infinite cascade needs an additional estimate on the inherited source innovations identified below. Neither the fixed finite reservoir theorem nor the existing actual-input reserve presently supplies that estimate for every order at a fixed $a$.

The [entry](../ENTRY.md) was read in full. Inputs are the [joint actual-input reserve](joint-reserve.md), the canonical cap and moment conventions in [input reserve](input-reserve.md), and the finite frame contraction used in [overlapping initialization](overlapping-initialization.md). The Schur cascade and its source formula were developed jointly with the delegated `polar_lift` analysis. This note does not use the complete-response coefficient $D$ or the inverse of an entire protected band.

## Physical jet and movable node

Fix $a>2$ and a target shifted gap $g_*>0$. Let $\nu$ be an exactly modular positive real input. Enumerate independent real Taylor coefficients of the reduced $S$-crossing defect at $\tau=i$. The first $N$ coefficients of a spectrum $Q$ form an affine vector $D_N(Q)$, and one primary contributes a vector $d_N(E,J)$. Every component has the form

$$
\phi(E,J)=e^{-2\pi E}p(E,J),
\tag{1}
$$

where $p$ is a polynomial. A coefficient of total differentiation order at most $d$ has polynomial degree at most $d$. Dependencies among these primary polynomials are omitted. Their corresponding vacuum combination also vanishes, since the exactly modular input satisfies the same relation.

For an integral starting spectrum

$$
Q^0=\sum_i\delta_{(E_i^0,J_i)},
\tag{2}
$$

choose fixed movement scales

$$
0\le s_i\le\frac12\min\{1,E_i^0-g_*,E_i^0-|J_i|\}.
\tag{3}
$$

A node with $s_i=0$ is fixed. These scales always refer to the original positions, even when a node is reused in many stages. Each finite derivative matrix below may use any finite subset of the movable nodes.

The same notation applies if the initial tail is left real and successive bands are cumulatively rounded. Once a unit node is created, its original position and scale are fixed. A bandwise cumulative floor rounding has counts bounded by the input counts; movements of size at most one preserve a bound by $N_\nu(X+1)$. The remaining real tail is positive and disappears from each compact region when the processing cutoff tends to infinity.

## The exact cost of one new constraint

At a given configuration, let $A$ be the scaled derivative matrix of the old constraints and $B$ that of a new block, on the chosen movable nodes. A column of the augmented matrix $J$ is

$$
J_i=s_i\partial_Ed(E_i,J_i),
\qquad J=\binom{A}{B}.
\tag{4}
$$

Assume the old and augmented matrices have full row rank. Put

$$
G=AA^{\mathsf T},\qquad K=AB^{\mathsf T},\qquad
S=BB^{\mathsf T}-K^{\mathsf T}G^{-1}K.
\tag{5}
$$

For an actual old/new defect vector $(p,r)$, define

$$
\delta^2
=p^{\mathsf T}G^{-1}p
+(r-K^{\mathsf T}G^{-1}p)^{\mathsf T}
S^{-1}(r-K^{\mathsf T}G^{-1}p).
\tag{6}
$$

This is exactly the minimum squared scaled $\ell^2$ norm of a linearized node correction. If the old constraints already vanish, $p=0$ and the cost is simply

$$
\delta=\|S^{-1/2}r\|.
\tag{7}
$$

Thus the new Gram $BB^{\mathsf T}$ alone is not the relevant denominator. The old constraints consume the component already spanned by $A$.

For the nonlinear solve, use the triangular whitening

$$
W=\begin{pmatrix}
G^{-1/2}&0\\
-S^{-1/2}K^{\mathsf T}G^{-1}&S^{-1/2}
\end{pmatrix},
\qquad WJJ^{\mathsf T}W^{\mathsf T}=I.
\tag{8}
$$

Write $u_i=WJ_i$, so $\sum_i u_i u_i^{\mathsf T}=I$. For $z$ in the whitened constraint space, move node $i$ by $s_i(u_i\cdot z)$. The derivative of the whitened constraint map at zero is the identity. Define

$$
M=\sup_i\ \sup_{|t|\le2\delta s_i}
\left\|W s_i^2\partial_E^2d(E_i+t,J_i)\right\|.
\tag{9}
$$

**Lemma 1.** If $M\delta\le1/4$, the old and new constraints can all be solved exactly with

$$
\left(\sum_i\left|\frac{\Delta E_i}{s_i}\right|^2\right)^{1/2}
\le2\delta.
\tag{10}
$$

**Proof.** The frame identity and Cauchy–Schwarz bound the second derivative of the whitened constraint map by $M$ in operator norm. On the ball $\|z\|\le2\delta$, the map obtained by subtracting the nonlinear remainder from the negative initial defect is a contraction of that ball, with Lipschitz constant at most $2M\delta\le1/2$. Its fixed point solves the constraints. The frame identity also gives $\sum_i|u_i\cdot z|^2=\|z\|^2$, proving (10). $\square$

Appending further movable nodes cannot decrease the conditional Gram. Indeed, for every vector $v$ in the new constraint space,

$$
v^{\mathsf T}Sv
=\min_c\sum_i|v^{\mathsf T}B_i-c^{\mathsf T}A_i|^2.
\tag{11}
$$

Adding columns adds nonnegative terms before taking the minimum. This monotonicity does not by itself bound the resulting source norm or curvature.

## A summable nonlinear construction

**Theorem 2.** Start with a positive integral thermally summable spectrum $Q^0$, or with bandwise integral replacements of the exactly modular input $\nu$. At stage $n$, include all previously solved crossing constraints and a new finite block, so that eventually every Taylor coefficient is included. Let $\delta_n$ be the actual defect norm (6), after any new band rounding, and let $M_n$ be (9). Suppose

$$
M_n\delta_n\le\frac14,
\qquad
2\sum_{n=1}^{\infty}\delta_n<1.
\tag{12}
$$

Then successive applications of Lemma 1 give an exactly modular positive integral limit with gap at least $g_*$ and with the same single vacuum. Earlier integer nodes may be moved at every later stage. No uniform bound on $M_n$ or on a matrix inverse is required.

For bandwise rounding, additionally require the processing cutoff to tend to infinity and retain a uniform count bound, for example the cumulative rounding bound described after (3).

**Proof.** Extend every finite movement vector by zero to the countable set of node labels. Equation (10) and (12) make the total normalized movement converge strongly in $\ell^2$. Each coordinate has total absolute movement less than $s_i$, so (3) preserves the gap and purity inequalities. All spins and multiplicities remain integral. Bounded physical movement preserves local finiteness and thermal convergence: an atom can move by at most one, and every differentiated thermal sum is dominated by the original count bound at a slightly smaller positive temperature.

Each fixed crossing coefficient is exactly zero from some stage onward and passes to the limit by this domination. The reduced crossing function is real analytic on the upper half-plane, so the vanishing of its complete Taylor germ gives exact $S$ invariance. Integer spins give exact $T$ invariance. In the bandwise version, the real unprocessed tail disappears in every thermal norm, while the same domination applies to the moved integer nodes. $\square$

This is a genuine infinite construction under the explicit source and curvature conditions (12). It requires no exactly modular signed intermediate spectrum and no bound on a global exterior coefficient.

## The source innovation

Let $\phi_{\rm old},\phi_{\rm new}$ denote the primary kernel vectors at the current stage and define the projected new feature

$$
\psi=\phi_{\rm new}-K^{\mathsf T}G^{-1}\phi_{\rm old}.
\tag{13}
$$

Since the real input is exactly modular, a current discrepancy $\sigma=Q-\nu$ gives

$$
r-K^{\mathsf T}G^{-1}p=\int\psi\,d\sigma,
\qquad
S=\sum_i s_i^2\psi'(E_i,J_i)\psi'(E_i,J_i)^{\mathsf T}.
\tag{14}
$$

With the cumulative discrepancy $H_J(E)=\sigma_J(( -\infty,E])$, integration by parts gives

$$
\int\psi\,d\sigma
=-\sum_J\int H_J(E)\psi'_J(E)\,dE.
\tag{15}
$$

The boundary terms vanish for the polynomial-times-Boltzmann features. This applies directly to a compact processed discrepancy, and also to a globally rounded spectrum with the thermal domination above. Equation (15), together with the denominator in (14), is the source-dependent estimate needed for the next stage.

There are two distinct contributions. A new rounding performed above $L$ has, for each fixed finite whitening $W$,

$$
\|W e_{\rm tail}(L)\|
\le C_W(1+L)^{m_W}e^{-2\pi L}.
\tag{16}
$$

This follows from the bounded cumulative error of rounding and the polynomial form (1), after summing the integer rows. It can be made smaller than any chosen stage budget by taking $L$ sufficiently large. In contrast, promoting a new jet also exposes the discrepancy inherited from earlier rounding and earlier node movements. Its projected value in (15) is not reduced merely by postponing the next tail rounding. This inherited innovation is the additional quantity required in (12).

At one fixed node configuration, the corresponding linear condition is exact. Let $A_N$ be the first $N$ scaled derivative rows and $G_N=A_NA_N^{\mathsf T}$. For a consistent full defect sequence $b=(b_N)$, put

$$
\|b\|_{\rm node}^2
=\sup_N b_N^{\mathsf T}G_N^{-1}b_N.
\tag{17}
$$

**Proposition 3.** There exists a single $\ell^2$ node movement $x$ solving $A_Nx=b_N$ for every $N$ if and only if (17) is finite. The minimum squared norm is (17). Equivalently, for every finite linear combination $f$ of physical crossing kernels,

$$
\left|\int f\,d\sigma\right|
\le\|b\|_{\rm node}
\left[\sum_i s_i^2|f'(E_i,J_i)|^2\right]^{1/2}.
\tag{18}
$$

**Proof.** The minimum-norm finite solution is $x_N=A_N^{\mathsf T}G_N^{-1}b_N$. Nested constraint spaces give $x_N$ as the orthogonal projection of $x_{N+1}$ onto the old derivative span. Hence

$$
\|x_{N+1}\|^2
=\|x_N\|^2+\|S_N^{-1/2}r_N^{\rm cond}\|^2,
\tag{19}
$$

where $r_N^{\rm cond}$ is the projected source innovation. Boundedness of these monotone norms is equivalent to strong convergence of $x_N$; the limit solves every finite constraint. Necessity follows by projecting any full solution. The dual form (18) is the same Hilbert-space norm. $\square$

Thus square summability of the orthogonal source innovations is necessary and sufficient for the fixed linearized problem. The nonlinear moving-frame construction uses the stronger summability in (12), together with curvature. This specifies a new operator estimate on the actual rounding source; qualitative full rank alone does not establish it.

## A quantitative actual-input initialization

The actual input supplies more than qualitative rank for a fixed number of jets. Fix $0<\kappa\le1/2$ and suppose $\nu$ has shifted gap at least $\kappa a$. Choose

$$
0<\eta\le\min\{1/100,\kappa/100\}.
\tag{20}
$$

Use $e_\pm,e_0,y,H,N,Q_a$ from [the joint reserve](joint-reserve.md), namely

$$
\begin{gathered}
e_-=1+\eta/4,\qquad e_+=1+3\eta/4,
\qquad e_0=1+\eta/2,\qquad y=e_0^{-1/2},\\
N=\left\lfloor\frac{\eta^2a}{10^6\log(10^6/\eta)}\right\rfloor,
\qquad d=\lfloor N/2\rfloor-2.
\end{gathered}
\tag{21}
$$

All assertions below are for sufficiently large $a$, depending on $\kappa,\eta$, so $d\ge1$.

**Theorem 4.** There is a positive integral spectrum $Q$ with integer spins, pure support, all-temperature convergence, and shifted gap at least $\kappa a$, whose full physical $S$-crossing Taylor jet through total order $d$ vanishes exactly. It is obtained by globally cumulative-rounding $\nu$ and moving only unit nodes in

$$
e_-a\le E\le e_+a
\tag{22}
$$

by at most $e^{-\pi\kappa a}$. In particular, the solved jet order is proportional to $a$ for fixed $\kappa,\eta$. If the input's actual gap is at most $a/2$, the output gap is at least that original gap, since no lower node is moved. The gap may increase if cumulative rounding removes the first fractional atom.

**Proof.** Define $Q^0$ by cumulative floor rounding in every row. Then

$$
|N_{Q^0,J}(X)-N_{\nu,J}(X)|\le1,
\qquad N_{Q^0}(X)\le N_\nu(X).
\tag{23}
$$

Use $e=E/a$, $j=J/a$. Let $\mathcal P_d$ be the subspace of real polynomials representing the independent physical crossing kernels through order $d$, and choose an orthonormal basis for its monomial coefficient norm. Replacing the original jet coordinates by this basis is an invertible change on the independent constraint space.

For $P\in\mathcal P_d$ with coefficient norm one, put

$$
f_P(E,J)=e^{-2\pi E}P(e,j),\qquad
T_aP=a^{-1}\partial_eP-2\pi P.
\tag{24}
$$

Then $f'_P=e^{-2\pi E}T_aP$. On total degree at most $d$, the coefficient operator norm of $\partial_e$ is at most $d$. Since $d/a<\pi$,

$$
\pi\|P\|\le\|T_aP\|\le3\pi\|P\|.
\tag{25}
$$

Integration by parts in (23), with $|J|\le E$ and $E\ge\kappa a$, gives the uniform initial defect bound

$$
\sup_{\|P\|=1}
\left|\int f_P\,d(Q^0-\nu)\right|
\le\operatorname{poly}(a,d)
\exp[-2\pi\kappa a+d\log(1+\kappa)].
\tag{26}
$$

Indeed, $|T_aP(e,j)|\le K(d+1)(1+e)^d$ on $|j|\le e$. In a fixed row the variation integral starts at $\max(\kappa a,|J|)$; summing these exponentially decreasing integrals over $J$ costs only a polynomial factor. The logarithmic derivative of $(1+E/a)^d$ is smaller than $\pi$, so it does not change the leading Boltzmann rate.

On the band (22), assign a node the fixed scale

$$
s(E,J)=\frac{e^2-j^2}{16e_+^2}.
\tag{27}
$$

This is nonnegative and at most $1/16$. For large $a$ it is at most one quarter of the distance to the spin edge. The band also lies a distance of order $a$ above $\kappa a$. Thus these movements respect the required margins, including at edge nodes where $s=0$.

We next lower-bound the derivative Gram supplied by the actual input. The joint reserve has the following useful consequence: for every polynomial $q$ whose square has bidegree at most $(N,N)$,

$$
L_\nu(q^2)\ge\frac{Q_a}{2}\|q^2\|_1
\ge\frac{Q_a}{2}\|q\|_2^2.
\tag{28}
$$

For the first inequality, choose the allowed perturbation of each moment to be $-Q_a/2$ times the sign of the corresponding coefficient of $q^2$, and use positivity of its representing measure. For the second, the coefficient $\ell^1$ norm of $q^2$ bounds its maximum modulus on the two-dimensional unit torus, which in turn bounds the torus mean of $|q|^2$, equal to $\|q\|_2^2$.

Multiplication by $e^2-j^2$ loses only a polynomial factor in the coefficient norm:

$$
\|(e^2-j^2)q\|_2\ge\frac{\|q\|_2}{d+3}
\tag{29}
$$

when $\deg q\le d$. To see this, recover the coefficient of $e^pj^q$ in the quotient by successively summing coefficients of the product along $(p+2+2k,q-2k)$. Each sum has at most $d+3$ terms, and each product coefficient enters at most $d+3$ such sums. Cauchy–Schwarz gives (29).

Apply (28) to $sT_aP$; its square has bidegree at most $(2d+4,2d+4)\le(N,N)$. Comparing the physical Gram weight $e^{-4\pi E}$ with the reserve weight $e^{-2\pi yE}$ on (22) gives

$$
\int_{(22)}s^2|f'_P|^2\,d\nu
\ge \frac{cQ_a}{(d+3)^2}
\exp[-(4\pi-2\pi y)e_+a]\,\|P\|^2.
\tag{30}
$$

This lower bound is at least $e^{-8\eta a}\|P\|^2$ for sufficiently large $a$. Here are the relevant constants. With $H=2\pi\sqrt{e_0}$,

$$
(4\pi-2\pi y)e_+-H\le5\eta
\quad(0<\eta\le1/10).
\tag{31}
$$

Also $Q_a=\rho e^{(H-\eta^2/1000)a}/[256(N+1)^2 C_\eta^N]$, with $\rho=\eta/1000$ and $C_\eta=200/\rho^2$. Since $\log C_\eta<2\log(10^6/\eta)$, its exponential degree loss is at most $2\cdot10^{-6}\eta^2a$. The remaining polynomial factors in (30) are absorbed by the stated $8\eta a$ bound for large $a$.

The Gram on the integer nodes of $Q^0$ retains this bound. For unit $P$, integrate the function $s^2|f'_P|^2$ against the cumulative discrepancy in (23), including its two band endpoints. There are $O(a)$ possible rows in (22), and ordinary polynomial derivative bounds give

$$
\left|\int_{(22)}s^2|f'_P|^2\,d(Q^0-\nu)\right|
\le\operatorname{poly}(a,d)
\exp[-4\pi e_-a+2d\log(1+e_+)].
\tag{32}
$$

This is exponentially smaller than (30). Consequently the finite scaled derivative Gram $G$ on these integer nodes obeys, with slack for all polynomial factors,

$$
\lambda_{\min}(G)\ge e^{-10\eta a}.
\tag{33}
$$

Combining (26), (33), and (20) shows that its whitened actual defect satisfies

$$
\delta=\|G^{-1/2}D(Q^0)\|\le e^{-\pi\kappa a}.
\tag{34}
$$

The curvature condition is also quantitative. The coefficient norm of $T_a^2P$ is at most $9\pi^2\|P\|$. On a unit enlargement of (22), the second physical derivative is therefore at most $\operatorname{poly}(a,d)(1+e_++1/a)^d e^{-2\pi e_-a}$ in the dual coefficient norm. Whitening with (33) costs at most $e^{5\eta a}$, and $s\le1/16$. Hence the constant in (9) is at most $e^{-\pi a}$ for large $a$.

Lemma 1 now solves every independent jet through order $d$. The scaled movement norm is at most $2\delta$, and each physical movement is at most $\delta/8$, in particular at most the bound in the statement. The unchanged global integer counts and their bounded shifts retain thermal convergence. $\square$

## The remaining infinite estimate

Theorem 4 gives a concrete small source, a concrete permanent integer reservoir, and a solved block whose order grows linearly with charge. It therefore initializes many more constraints than a fixed finite-family rank statement. It does not imply that subsequent innovations at this same fixed charge satisfy (12) or even the linear source condition (17).

Qualitative finite rank is not the missing point. The actual-input reserve supplies unbounded mass in every fixed spin row. Global quantile rounding therefore has infinitely many distinct energies in each row. Bounded node movements retain this property. If a physical jet derivative combination vanished on every such node, its polynomial factor would have infinitely many roots in each row and hence would vanish identically. After removing universal jet relations, every fixed finite derivative Gram is positive and can be witnessed by finitely many nodes. This argument gives no lower bound on the projected Gram for an increasing jet family.

The precise next target is the cumulative-source inequality (18), or its stagewise Schur version (14)–(15), for the actual rounding discrepancy after the growing-order initialization, together with the normalized curvature needed in (12). The input reserve proves those bounds through $d(a)$ above. A proof for all subsequent inherited innovations at one fixed charge would complete the movable-node construction; that estimate remains open.
