# Local curvature and actual-cell collapse

The variance assumption in [cell collapse](cell-collapse-homotopy.md) can be removed. Every actual ordered unit-cell decomposition has a finite weighted collapse action in the anisotropic physical trace norm, even when the sum of its ordinary variances is infinite. The same argument controls the change of the averaged derivative operator. It gives an absolutely continuous path that preserves the canonical vacuum and exact modularity throughout and ends in unit integer atoms, provided the actual centroid observations have the stated quantitative right inverse.

There is also a simpler endpoint improvement. The second energy derivative of a normalized physical test is exponentially small above a proportional gap. Using this local curvature in the nonlinear radius doubles the leading exponential budget available to ordinary cumulative rounding. Both arguments work under

$$
k_{\rm frame}<2\pi\theta\sqrt{2\kappa}.
\tag{1}
$$

For the accepted shaped observation exponent, this becomes

$$
\boxed{\quad
\kappa<\frac{1+2\sqrt2}{8}\theta^2.
\quad}
\tag{2}
$$

Neither finite total variance nor absolute continuity of the input is needed. A direct condition on the actual mass in separated small intervals supplies the required centroid frame. That condition is not proved for every real modular input: realizing enough actual motion capacity throughout the shaped exterior remains the obstruction. Thus this is a stronger actual-input transfer theorem, not a determination of either asymptotic gap slope.

The [entry](../ENTRY.md) was reread in full. Inputs are the analytic interpolation and shaped observation results in [source comparison](source-frame.md), the physical trace quotient in [the trace note](trace-quotient.md), and the ordered unit-cell convention and thermal argument in [cell collapse](cell-collapse-homotopy.md). The local-curvature correction, weighted Peano collapse, and discrete interval-mass formulation below are new deductions. The `polar_lift` helper developed the Peano action and averaged-derivative estimates.

## Curvature above the actual gap

Fix \(s>6\), \(\theta>0\), and \(A\ge1\). Use

$$
\begin{aligned}
S_J(E)&=\sqrt{E+J}+\sqrt{E-J},\\
W_J(E)&=(1+E)^s
 \exp\!\left[2\pi\theta\sqrt A\,S_J(E)\right],\\
\|f\|_{\mathcal H_A}^2
&=\sum_{J\in\mathbb Z}\int_{|J|}^\infty
 W_J(E)|\partial_Ef(E,J)|^2\,dE.
\end{aligned}
\tag{3}
$$

As before, \(\mathcal H_A\) is the completion of the full physical crossing span modulo its integer-spin trace null space. All real angular constraints are included.

Choose a fixed integer \(M>2\), and put

$$
\alpha_2=\frac{2(M-1)}{2M+1},
\qquad
\alpha_3=\frac{2(M-2)}{2M+1}.
\tag{4}
$$

The one-sided interpolation estimate in [source comparison, equations (12)–(13)](source-frame.md), applied to \(g=\partial_Ef\), gives

$$
|\partial_E^k f(E,J)|
\le C_{A,M}W_J(E)^{-\alpha_k/2}
\|f\|_{\mathcal H_A},
\qquad k=2,3.
\tag{5}
$$

Here \(C_{A,M}=e^{o(A)}\) for fixed \(M,s,\theta\). Indeed, the differentiated reproducer bounds every fixed derivative of \(g\) using an analytic disk of radius a fixed fraction of \(\theta^2A/4\). The global derivative constant required by the interpolation inequality is therefore subexponential in \(A\). No increase of \(s\) with \(M\) is required.

The weight is increasing on each physical row, so its lack of a uniformly bounded logarithmic derivative at a spin edge does not affect this one-sided estimate. Also,

$$
S_J(E)\ge\sqrt{2E}.
\tag{6}
$$

Consequently, for a gap \(g=\kappa A\), the actual curvature constant on \(E\ge g\) satisfies

$$
L_{2,g}:=
\sup_{\substack{E\ge\max(g,|J|)\\ \|f\|_{\mathcal H_A}\le1}}
|\partial_E^2f(E,J)|
\le \exp[-\alpha_2dA+o(A)],
\qquad
d=\pi\theta\sqrt{2\kappa}.
\tag{7}
$$

This is the curvature relevant to motions that remain above the gap. Replacing it by the global curvature constant loses the exponential factor in (7).

For use with translated cells, fix \(s_*\le1/4\). A common decreasing envelope for (5), including every permitted translation by at most \(s_*\), is

$$
\ell_k(x)=C_{A,M}
\bigl(1+(x-s_*)_+\bigr)^{-s\alpha_k/2}
\exp\!\left[
-\pi\theta\alpha_k
\sqrt{2A(x-s_*)_+}
\right],
\qquad k=2,3.
\tag{8}
$$

Thus \(|f^{(k)}(x+\delta,J)|\le\ell_k(x)\|f\|_{\mathcal H_A}\) whenever \(|\delta|\le s_*\) and the translated point remains physical. Increasing the subexponential constant in (8), if necessary, covers small \(x\). In particular,

$$
\ell_k(g)\le e^{-\alpha_kdA+o(A)}.
\tag{9}
$$

## An endpoint transfer using the actual rounded nodes

Let \(\nu\) be an actual positive canonical modular primary measure with integer spins, gap lower bound \(g=\kappa A>0\), local finiteness, and convergence at every positive temperature. It may be discrete with arbitrary positive real multiplicities.

Partition each row into its original consecutive unit-mass cells. Let \(Q=\sum_i\delta_{(x_i,J_i)}\) choose one point in the closed hull of each cell. Centroids are one permitted choice. Its actual rowwise CDF discrepancy satisfies

$$
H_J(E)=(Q_J-\nu_J)([|J|,E]),
\qquad |H_J(E)|\le1,
\qquad H_J(E)=0\quad(E<g).
\tag{10}
$$

The source \(b=Q-\nu\) is therefore a bounded functional on \(\mathcal H_A\), with

$$
\begin{aligned}
B_A:=\|b\|_{\mathcal H_A^*}
&\le
\left[
\sum_J\int_{\max(g,|J|)}^\infty
W_J(E)^{-1}\,dE
\right]^{1/2}\\
&\le e^{-dA+o(A)}.
\end{aligned}
\tag{11}
$$

This is the actual discrepancy from the canonical input, not an independent polar correction.

Choose movement scales with

$$
0\le s_i\le\frac14
\min\{1,x_i-g,x_i-|J_i|\},
\qquad s_*=\sup_i s_i\le\frac14.
\tag{12}
$$

Suppose the actual node derivative operator

$$
(T_Q u)(f)=
\sum_i s_i u_i\,\partial_Ef(x_i,J_i)
\tag{13}
$$

is bounded from \(\ell^2\) onto \(\mathcal H_A^*\), with a right inverse \(R_Q\) of norm at most \(\sqrt{K_A}\).

**Theorem 1.** Put

$$
r_A=2\sqrt{K_A}B_A,
\qquad
\eta_A=2K_A L_{2,g}s_*^2B_A.
\tag{14}
$$

If \(r_A\le1\) and \(\eta_A<1/2\), there is \(u\in\ell^2\), \(\|u\|_2\le r_A\), such that

$$
Q_u=\sum_i\delta_{(x_i+s_i u_i,J_i)}
\tag{15}
$$

has the same canonical vacuum, exact modularity, integer multiplicities, integer spins, and gap lower bound \(g\).

**Proof.** For \(\|u\|_2\le1\), every segment between \(x_i\) and \(x_i+s_i u_i\) remains physical and above \(g\). Taylor's formula defines the full source

$$
\mathcal F(u)=b+T_Qu+N(u),
\qquad
\|N(u)\|\le\frac12L_{2,g}s_*^2\|u\|_2^2.
\tag{16}
$$

Its derivative remainder obeys

$$
\|DN(u)-DN(v)\|
\le L_{2,g}s_*^2\|u-v\|_2.
\tag{17}
$$

Both estimates use \(\sum_i s_i^2|u_i|^2\le s_*^2\|u\|_2^2\); there is no multiplicity-count factor.

The map

$$
u\longmapsto-R_Qb-R_QN(u)
\tag{18}
$$

has Lipschitz constant at most \(\eta_A\) on the ball of radius \(r_A\), and maps it strictly into itself:

$$
\|R_Qb+R_QN(u)\|
\le\frac{r_A}{2}+\frac{\eta_A r_A}{2}<r_A.
\tag{19}
$$

Its fixed point solves every physical crossing equation. The original rowwise CDF estimate and the uniformly bounded node motions give uniform thermal domination. Hence the vanishing full physical Taylor span implies exact \(S\) invariance by analyticity; integer spin gives \(T\) invariance. Positivity and the gap lower bound follow from (12). Local finiteness follows from the same CDF bound. \(\square\)

In particular, if

$$
K_A\le e^{k_{\rm frame}A+o(A)}
\tag{20}
$$

and \(k_{\rm frame}<2d\), choose a sufficiently large fixed \(M\) so that
\(k_{\rm frame}<(1+\alpha_2)d\). Equations (7), (11), and (14) then imply both hypotheses of Theorem 1 for all sufficiently large \(A\).

The former source comparison used a global \(L_{2,g}=O(1)\) and therefore required \(k_{\rm frame}<d\). The improved condition (1) concerns the same actual rounding and actual node frame.

## Positive cell action

The endpoint theorem is enough for integerization, but an actual canonical path is also available without finite total variance.

Return to the original ordered unit cells \(\mu_i\), with hulls \([\ell_i,r_i]\), means \(m_i\), and \(Z_i=E-m_i\). Define the positive Peano density

$$
P_i(x)=
\int(E-x)_+\,d\mu_i(E)-(m_i-x)_+.
\tag{21}
$$

Jensen's inequality gives \(P_i\ge0\), and \(P_i\) vanishes outside the cell hull. If \(x\ge m_i\), then \(P_i(x)\le m_i\le x\). If \(x<m_i\), the equal means give

$$
P_i(x)=\int(x-E)_+\,d\mu_i(E)\le x.
\tag{22}
$$

Only one ordered cell on a given row can have a nonzero Peano density at an interior point. Since a physical row at energy \(x\) has \(|J|\le x\),

$$
\boxed{\quad
\sum_iP_i(x)\le x(2\lfloor x\rfloor+1).
\quad}
\tag{23}
$$

For every twice differentiable test on the cell hull,

$$
\int f(E,J_i)\,d\mu_i(E)-f(m_i,J_i)
=\int P_i(x)\,\partial_E^2f(x,J_i)\,dx.
\tag{24}
$$

The ordinary variance is \(2\int P_i(x)\,dx\), but the proof will use weighted Peano integrals instead.

Choose fixed scales

$$
0\le s_i\le\frac14
\min\{1,\ell_i-g,\ell_i-|J_i|\}.
\tag{25}
$$

Let the envelopes \(\ell_2,\ell_3\) cover the translations allowed by (25), as in (8), and put

$$
\begin{aligned}
B_{k,i}&=\int P_i(x)\ell_k(x)\,dx,
& B_k&=\sum_iB_{k,i},\\
D_3&=\left(\sum_i s_i^2B_{3,i}^2\right)^{1/2}
\le s_*B_3,
& L_2^*&=\sup_{x\ge g}\ell_2(x).
\end{aligned}
\tag{26}
$$

The actual-input bound (23) gives

$$
\boxed{\quad
B_k\le
\int_g^\infty x(2x+1)\ell_k(x)\,dx<\infty.
\quad}
\tag{27}
$$

There is no restriction on the lengths of the cell hulls and no assumption that \(\sum_i\operatorname{Var}\mu_i\) is finite.

## A canonical path with finite weighted action

Let

$$
(A_cu)(f)=
\sum_i s_i u_i\,\partial_Ef(m_i,J_i)
\tag{28}
$$

be the actual centroid operator, assumed bounded and onto \(\mathcal H_A^*\), with right inverse \(R\), \(\|R\|\le\sqrt K\).

**Theorem 2.** Define

$$
r=2\sqrt K B_2,
\qquad
\alpha=\sqrt K\bigl(D_3+s_*^2L_2^*r\bigr).
\tag{29}
$$

If \(r\le1\) and \(\alpha<1/2\), there is an absolutely continuous \(u:[0,1]\to\ell^2\), \(u(0)=0\), such that

$$
\nu_t=
\sum_i
\bigl(m_i+(1-t)(E-m_i)+s_i u_i(t),J_i\bigr)_*\mu_i
\tag{30}
$$

is positive and exactly canonical modular for every \(t\), with the same integer spins and gap lower bound \(g\). Moreover,

$$
\int_0^1\|u'(t)\|_2\,dt\le r,
\qquad
\nu_1=\sum_i\delta_{(m_i+s_i u_i(1),J_i)}.
\tag{31}
$$

If the original input is discrete, the whole path is discrete and locally finite. Exact attainment of the minimum \(g\) can be retained by fixing a designated unit cell supported at \(g\) with scale zero, provided the remaining coordinates satisfy the frame assumption.

### Integrated force

Write \(q=1-t\). For a cell, define

$$
K_{i,q}(x)=
\int |Z_i|\,
\mathbf1_{\{x\text{ lies between }m_i
\text{ and }m_i+qZ_i\}}\,d\mu_i.
\tag{32}
$$

This is a nonnegative function. Direct integration of the indicator gives

$$
\boxed{\qquad
\int_0^1K_{i,q}(x)\,dq=P_i(x).
\qquad}
\tag{33}
$$

For example, if \(x\ge m_i\), a point \(E>x\) contributes
\(|Z_i|[1-(x-m_i)/|Z_i|]=E-x\); the lower side gives the equivalent formula in (22).

Let

$$
b_k(q)=
\sum_i\int K_{i,q}(x)\ell_k(x)\,dx.
\tag{34}
$$

Tonelli's theorem proves

$$
\int_0^1 b_k(q)\,dq=B_k.
\tag{35}
$$

Thus \(b_k(q)\) is finite almost everywhere. No finiteness claim is made at \(q=1\).

For \(\|u\|_2\le1\), the actual collapse force is

$$
\begin{aligned}
a_q(u)(f)
&=\sum_i\int
Z_i\,\partial_Ef(m_i+qZ_i+s_i u_i,J_i)\,d\mu_i\\
&=\sum_i\int
K_{i,q}(x)\,\partial_E^2f(x+s_i u_i,J_i)\,dx.
\end{aligned}
\tag{36}
$$

The centered first moment removes the derivative at \(m_i+s_i u_i\). Equations (34)–(36) imply

$$
\|a_q(u)\|\le b_2(q),
\qquad
\|a_q(u)-a_q(v)\|
\le s_*b_3(q)\|u-v\|_2.
\tag{37}
$$

Both the force bound and its Lipschitz coefficient are integrable in time.

### Averaged derivative

The derivative in the control direction is

$$
(A_q(u)h)(f)=
\sum_i s_i h_i
\int\partial_Ef(m_i+qZ_i+s_i u_i,J_i)\,d\mu_i.
\tag{38}
$$

Let \(P_i^q\) be the Peano density of the contracted cell \(m_i+qZ_i\). Contraction toward the mean decreases every convex integral, so

$$
0\le P_i^q(x)\le P_i(x).
\tag{39}
$$

Apply (24) to \(\partial_Ef(\,\cdot+s_i u_i,J_i)\). The averaged derivative differs from the derivative at the translated centroid by at most \(B_{3,i}\|f\|\). This uses cancellation of its linear centered term; an estimate using the absolute first centered moment would lose the conclusion.

The translation of the centroid contributes at most
\(s_i|u_i|L_2^*\|f\|\). Cauchy–Schwarz in the control coordinates therefore gives

$$
\boxed{\quad
\|A_q(u)-A_c\|
\le D_3+s_*^2L_2^*\|u\|_2.
\quad}
\tag{40}
$$

Also,

$$
\|A_q(u)-A_q(v)\|
\le s_*^2L_2^*\|u-v\|_2.
\tag{41}
$$

The map \(q\mapsto A_q(u)\) is continuous in operator norm. For finitely many bounded cells this follows from ordinary differentiation and uniform pointwise derivative bounds. The remaining tail is bounded by the square-summable sequence \((s_iB_{3,i})_i\), using (39); (41) handles a varying \(u\).

### Evolution and exact constraint

On the ball of radius \(r\),

$$
R_q(u)=R[A_q(u)R]^{-1}
\tag{42}
$$

exists by a Neumann series, with \(\|R_q(u)\|\le2\sqrt K\). Its Lipschitz constant in \(u\) is at most \(4Ks_*^2L_2^*\).

Equations (35), (37), and (41) give an integrable bound and integrable Lipschitz coefficient for the Carathéodory equation

$$
u'(t)=R_{1-t}(u(t))a_{1-t}(u(t)),
\qquad u(0)=0.
\tag{43}
$$

The local solution satisfies

$$
\int_0^1\|u'(t)\|_2\,dt
\le2\sqrt K\int_0^1 b_2(1-t)\,dt=r.
\tag{44}
$$

The strict inverse bound \(\alpha<1/2\) makes the corresponding bound strictly smaller than \(r\) when \(B_2>0\). Thus a first exit from the radius-\(r\) ball is impossible, and the solution extends to the entire interval. If \(B_2=0\), the zero control suffices.

The complete source \(F(t,u)=\nu_{t,u}-\nu\) is well defined in \(\mathcal H_A^*\). Its unshifted part has the absolutely convergent representation

$$
F(t,0)(f)=
\sum_i\int
[P_i^{1-t}(x)-P_i(x)]\,\partial_E^2f(x,J_i)\,dx,
\tag{45}
$$

whose norm is at most \(B_2\). Its translated part is obtained by integrating the bounded operator \(A_{1-t}(vu)\) over \(0\le v\le1\). The integrated-force estimate proves absolute continuity in \(t\), with

$$
\partial_tF(t,u)=-a_{1-t}(u),
\qquad
D_uF(t,u)=A_{1-t}(u)
\tag{46}
$$

almost everywhere in \(t\). The chain rule for the absolutely continuous solution of (43) now gives

$$
\frac{d}{dt}F(t,u(t))=0
\quad\hbox{almost everywhere}.
\tag{47}
$$

Since \(F(0,0)=0\) and \(F\) is continuous, every physical crossing constraint holds at every time.

Each unshifted cell remains in its original hull and has mass one. Its rowwise CDF discrepancy from the original measure is at most one. The translations are bounded by \(s_*r\), so, uniformly in \(t\),

$$
N_{\nu_t}(E)
\le N_\nu(E+s_*r)+2(E+s_*r)+1.
\tag{48}
$$

This gives thermal domination at every positive temperature and uniform thermal tails by using half the requested temperature. Exact \(S\) invariance follows from the full physical Taylor constraints and analytic continuation; integer spin supplies \(T\). Equation (25) preserves the physical cone and gap lower bound.

For a discrete input, every original bounded cell contains only finitely many support points. Only finitely many ordered cells can meet a compact physical band, so the path remains discrete and locally finite. At \(t=1\), every cell is a unit atom. This proves Theorem 2.

The path is only asserted to be absolutely continuous. A cell with mass at two widely separated energies can have a very large instantaneous initial collapse force even when its integrated weighted action is small. The new hypotheses do not justify a \(C^1\) claim at \(t=0\).

## Every finite angular Schur velocity

For \(B_2>0\), reparametrize the same path by

$$
\tau(t)=\frac12\left[
t+\frac1{B_2}\int_0^t b_2(1-v)\,dv
\right].
\tag{49}
$$

It maps \([0,1]\) onto \([0,1]\), is strictly increasing, and has a Lipschitz inverse because \(\tau'(t)\ge1/2\) almost everywhere. Equations (37) and (43) yield

$$
\left\|\frac{du}{d\tau}\right\|_2
\le4\sqrt K B_2
\quad\hbox{almost everywhere}.
\tag{50}
$$

Take any finite real physical feature family, with any angular and radial orders. Evaluate the actual averaged derivative operator along the path on that family. The actual collapse force, after the same time change, has the exhibited preimage \(du/d\tau\). Hence its least squared coefficient cost is at most

$$
\boxed{\quad 16KB_2^2.\quad}
\tag{51}
$$

For a positive finite Gram matrix this is the ordinary inverse-Gram cost. Eliminating any finite old feature block gives the corresponding Schur innovation cost, bounded by the same number because the block decomposition splits the total least cost into nonnegative terms. If the features are linearly dependent in the physical quotient, discard the redundant rows or use the Moore–Penrose inverse.

Thus (51) controls the actual force and actual changing chart simultaneously for every finite future angular block. It does not replace a random Gram matrix by its expectation.

## Charge comparison without an ordinary variance bound

Equations (8), (23), and (27) imply

$$
B_k\le e^{-\alpha_kdA+o(A)},
\qquad
L_2^*\le e^{-\alpha_2dA+o(A)}.
\tag{52}
$$

Polynomial factors from row counting and the tail integral only contribute \(o(A)\) to the logarithm. The fixed translation width in (8) changes the leading exponent by \(o(A)\).

If the actual centroid frame obeys \(K_A\le e^{k_{\rm frame}A+o(A)}\), then

$$
\begin{aligned}
2\sqrt{K_A}B_2
&\le e^{(k_{\rm frame}/2-\alpha_2d)A+o(A)},\\
\sqrt{K_A}D_3
&\le e^{(k_{\rm frame}/2-\alpha_3d)A+o(A)},\\
\sqrt{K_A}s_*^2L_2^*r
&\le e^{(k_{\rm frame}-2\alpha_2d)A+o(A)}.
\end{aligned}
\tag{53}
$$

Every strict \(k_{\rm frame}<2d\) permits a sufficiently large fixed \(M\) with \(k_{\rm frame}<2\alpha_3d\). Both hypotheses of Theorem 2 then hold for large \(A\).

The accepted shaped exponent is

$$
k(\kappa,\theta)=
4\pi\sqrt\kappa
\left(\sqrt{4\kappa+\theta^2}-\theta\right).
\tag{54}
$$

The inequality \(k(\kappa,\theta)<2d\) is equivalent to

$$
\sqrt{4\kappa+\theta^2}
<\theta\left(1+\frac1{\sqrt2}\right),
\tag{55}
$$

and hence to (2). The same comparison follows from Theorem 1, without constructing the intervening path.

This improves the earlier use of a uniform Cardy density in the collapse theorem: the density was used both to control ordinary variance and to supply a frame. The first use is unnecessary. Only the actual observation and motion-capacity problem remains.

## A discrete condition supplying the frame

The frame need not come from a continuous measure. The following formulation refers only to actual masses of the input.

Let \(g=\kappa A\), and use the accepted shaped exterior

$$
\Omega_g^c=
\{(E,J): E\ge |J|,\ S_J(E)>2\sqrt g\}.
\tag{56}
$$

Partition each exterior row into macro-cells \(I=[a_I,a_I+h_I]\), where

$$
h_I=e^{-u\sqrt{Aa_I}},
\qquad
W_I=\int_IW_J(E)\,dE,
\qquad u>0.
\tag{57}
$$

For a fixed sufficiently large integer \(n\), select \(n\) separated subintervals \(C_{I,k}\) in the upper half of each macro-cell. Their widths and pairwise separations are comparable to \(h_I\), with constants depending on \(n\). Assume

$$
\boxed{\quad
\nu_J(C_{I,k})
\ge 2+C_n\frac{W_I}{h_I^2}
\quad\hbox{for every }I,k,
\quad}
\tag{58}
$$

where \(C_n\) is a sufficiently large fixed constant.

At most two original ordered unit cells meet a subinterval boundary. The number of whole unit cells whose hulls lie inside \(C_{I,k}\) is therefore at least \(\nu_J(C_{I,k})-2\). Every such cell has its actual centroid inside that subinterval and its left endpoint a fixed multiple of \(h_I\) above the gap and spin boundaries. Its safe raw scale in (25) is at least \(c_nh_I\).

It follows from (58) that the aggregate raw squared movement capacity of those actual centroids is at least \(W_I/n\). Normalize their squared scales downward so that the total in each cluster is exactly \(W_I/n\), and set unused scales to zero. The actual cluster hypotheses in [source comparison, equations (32)–(36)](source-frame.md) now hold. For a sufficiently large fixed \(n\), that theorem gives

$$
K_A\le
\exp[(k(\kappa,\theta)+o(1))A]
\tag{59}
$$

and a bounded upper observation operator. The normalized scales remain below their safe raw values, so they are valid both in Theorem 1 and Theorem 2.

Thus (58), together with (2), integerizes an actual canonical real input directly. No smoothing or change of the polar source is performed. Atomic multiplicities can supply the required masses; absolute continuity is not assumed.

Condition (58) is still a substantial distribution requirement. A large mass at one point does not supply separated clusters elsewhere in a macro-cell. The accepted PQR corridor input supplies strong masses in its specified regions, but does not furnish (58) throughout this shaped exterior. The earlier [corridor frame obstruction](corridor-frame-barrier.md) prevents inferring the full angular frame from those corridor observations alone.

Consequently, a near-optimal real sequence satisfying the stated actual-capacity hypothesis would transfer its leading gap slope to the integral class. The range (2) with \(\theta\) close to one covers the existing relaxed universal upper benchmark in the [problem input](../input/59-integral-modular-extremal-gap.md). Proving the capacity hypothesis, replacing it by a source-specific motion estimate, or constructing a canonical regularizer that provides it remains necessary. The present result does not establish \(\gamma_{\mathbb Z}=\gamma_{\mathbb R}\).
