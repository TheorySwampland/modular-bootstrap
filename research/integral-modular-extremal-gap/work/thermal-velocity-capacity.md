# Actual thermal velocity capacity

The actual thermal moment matrix supplies both the correction source and its nonlinear movement budget when a polynomial velocity is distributed over all selected unit nodes. Whitening this matrix gives an exact frame identity. It removes any dependence on the number of selected atoms and avoids a second inverse-reserve loss.

Applied to the existing actual-input reserve, this proves an unconditional finite-order result. For every fixed \(\kappa>0\), every sufficiently large positive real canonical input with shifted gap \(g\ge\kappa a\) admits an integral quantization matching all its thermal moments through a universal linear order \(d=c_*a+O(1)\), where \(c_*>0\) is independent of \(\kappa\). Only actual quantized nodes in

$$
1.025a\le E\le1.075a,\qquad |J|\le0.025a
$$

move, and each movement is at most \(e^{-(6+2\pi\kappa)a}\). The original gap and purity are preserved.

For any prescribed sublinear order \(d(a)=o(a)\), the same construction uses actual nodes with \(E=a+o(a)\), \(|J|=o(a)\), and movements bounded by \(e^{-2\pi(1+\kappa)a+o(a)}\). This is a quantitative growing-order localization statement, not an unspecified fixed-degree limit.

Neither result solves all crossing equations at one fixed charge. No integral-versus-real slope equality is claimed.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the [joint moment reserve](joint-reserve.md), the canonical cap in [input reserve](input-reserve.md), and the actual Gaussian limit in [thermal mean rounding](thermal-mean-rounding.md). The bounded-scale actual-node argument in [movable cascade](movable-cascade.md) is the comparison point. The helper polar_lift developed the spin-tail truncation and source estimate and checked the distributed-velocity identity. No old calculation is rerun.

## Actual quantization and moment coordinate

Let \(\nu\) be the input. Choose one unit atom in the hull of every actual consecutive unit-mass cell, and call the resulting integral measure \(Q^0\). Ordinary centroids, thermal means, and cumulative quantile choices are allowed. The only rounding properties needed below are

$$
\bigl|N_{Q^0,J}(E)-N_{\nu,J}(E)\bigr|\le1,
\qquad
\operatorname{supp}Q^0\subset\{E\ge g,\ E\ge|J|\}.
\tag{1}
$$

This quantization is locally finite and thermally summable. All multiplicities are expanded into unit copies when defining the moving nodes.

Let \(v(e,j)\) be the column of all monomials of total degree at most \(d\), in the raw normalized coordinates

$$
e=E/a,\qquad j=J/a.
\tag{2}
$$

Equip its coefficient space with the Euclidean norm. If \(\partial_ev=D_ev\), define

$$
T=-2\pi I+a^{-1}D_e.
\tag{3}
$$

Then

$$
\partial_E\bigl(e^{-2\pi E}v(E/a,J/a)\bigr)
=e^{-2\pi E}Tv(E/a,J/a).
\tag{4}
$$

The derivative matrix satisfies \(\|D_e\|\le d\). In particular, for \(d\le\pi a\),

$$
\|T\|\le3\pi,\qquad \|T^{-1}\|\le1/\pi.
\tag{5}
$$

The actual full thermal moment discrepancy is

$$
b=\int e^{-2\pi E}v(E/a,J/a)\,d(Q^0-\nu).
\tag{6}
$$

Matching (6) to zero is stronger than matching only the physical crossing subspace of these polynomials.

## Distributed velocity and exact whitening

Select finitely many actual unit nodes \((E_i,J_i)\) of \(Q^0\), and fix \(0<y<1\). Put

$$
\omega_i=e^{-2\pi yE_i},
\qquad
\alpha_i=e^{2\pi(1-y)E_i},
\qquad
v_i=v(E_i/a,J_i/a),
\qquad
\mathsf H=\sum_i\omega_i v_iv_i^{\mathsf T}.
\tag{7}
$$

Assume \(\mathsf H\) is positive definite; the canonical application below proves a quantitative bound for this actual matrix. Define

$$
\psi_i=\mathsf H^{-1/2}v_i,
\qquad
\delta_i(z)=\alpha_i\psi_i^{\mathsf T}z.
\tag{8}
$$

The multipliers and polynomial evaluations in (8) are frozen at the original selected nodes. The output energy is \(E_i+\delta_i(z)\). No reference atoms are inserted.

Let \(F(z)\) be the complete thermal moment discrepancy after these movements, with every unselected node fixed. Then

$$
F(0)=b,\qquad
DF(0)=T\mathsf H^{1/2}.
\tag{9}
$$

Indeed, \(e^{-2\pi E_i}\alpha_i=\omega_i\). Consequently the normalized map

$$
\widetilde F(z)=\mathsf H^{-1/2}T^{-1}F(z)
\tag{10}
$$

satisfies \(D\widetilde F(0)=I\). Write

$$
s=\|\widetilde F(0)\|
=\|\mathsf H^{-1/2}T^{-1}b\|,
\qquad
\Lambda_0=\max_i\alpha_i\|\psi_i\|,
\tag{11}
$$

and, for \(r>0\),

$$
\Lambda_1(r)=
\max_i\alpha_i
\sup_{|h|\le r}
\left\|
\mathsf H^{-1/2}T
v((E_i+h)/a,J_i/a)
\right\|.
\tag{12}
$$

These are actual source and evaluation quantities for the same thermal matrix.

**Nonlinear lemma.** Suppose every selected node can move by \(r\) while retaining the desired gap and purity. If

$$
2\Lambda_0s\le r,\qquad
4e^{2\pi r}\Lambda_1(r)s<1,
\tag{13}
$$

then there is an exact solution \(F(z)=0\) with

$$
\|z\|\le2s,\qquad
\max_i|\delta_i(z)|\le2\Lambda_0s.
\tag{14}
$$

The proof controls the actual Hessian without summing an absolute bound over all atoms. The key frame identity is

$$
\sum_i\omega_i\psi_i\psi_i^{\mathsf T}=I.
\tag{15}
$$

Since \(T\) is constant and commutes with energy differentiation, the second derivative of the normalized map is exactly

$$
\begin{aligned}
D^2\widetilde F(z)[u,w]
=\sum_i&
\omega_i\alpha_i e^{-2\pi\delta_i(z)}
\mathsf H^{-1/2}T
v((E_i+\delta_i(z))/a,J_i/a)\\
&\hspace{10mm}\cdot
(\psi_i^{\mathsf T}u)(\psi_i^{\mathsf T}w).
\end{aligned}
\tag{16}
$$

The normalization cancels one factor of \(T\) from the second derivative. When \(\max|\delta_i|\le r\), Cauchy--Schwarz and (15) imply

$$
\|D^2\widetilde F(z)\|
\le e^{2\pi r}\Lambda_1(r).
\tag{17}
$$

On \(\|z\|\le2s\), the first condition in (13) ensures that this bound applies. The fixed-point map
\(-\widetilde F(0)-[\widetilde F(z)-\widetilde F(0)-z]\)
maps that ball into itself and has Lipschitz constant at most
\(2e^{2\pi r}\Lambda_1(r)s<1/2\). This proves (14).

There is no maximum eigenvalue of \(\mathsf H\) in (17), and no factor equal to the number of selected nodes. Their multiplicities enter through the exact identity (15).

## A source bound without exponential degree loss

For a coefficient-unit polynomial \(P\) of total degree at most \(d\), purity gives

$$
|T_aP(E/a,J/a)|
\le3\pi(d+1)\max(1,E/a)^d,
\qquad |J|\le E,
\tag{18}
$$

where \(T_aP=a^{-1}\partial_eP-2\pi P\). Sum rowwise integration by parts against the bounded cumulative discrepancy in (1). The norm of the actual source (6) obeys

$$
\|b\|
\le3\pi(d+1)
\int_g^\infty(2E+1)e^{-2\pi E}\max(1,E/a)^d\,dE.
\tag{19}
$$

If \(g\le a\) and \(d\le\pi a\), split the integral at \(a\). Above \(a\),
\((E/a)^d\le e^{\pi(E-a)}\). Hence an absolute constant \(C\) gives

$$
\boxed{\qquad
\|b\|\le C(a+1)(d+1)e^{-2\pi g}.
\qquad}
\tag{20}
$$

No exponential factor in \(d\) is needed. For a family with fixed \(\kappa>0\), the accepted actual Gaussian limit puts input mass below \(a-\sqrt a\), so its actual gap satisfies \(g\le a-\sqrt a\) for all sufficiently large \(a\).

## Actual reserve in a joint box

Retain the parameters of the accepted joint-reserve theorem:

$$
\begin{gathered}
0<\eta\le1/10,\qquad
e_0=1+\eta/2,\qquad y=e_0^{-1/2},\qquad
\mathfrak h=2\pi\sqrt{e_0},\\
e_-=1+\eta/4,\qquad e_+=1+3\eta/4,\qquad
\rho=\eta/1000,\qquad C_\eta=200/\rho^2,\\
N=\left\lfloor
\frac{\eta^2a}{10^6\log(10^6/\eta)}
\right\rfloor,\qquad
Q_a=
\frac{\rho e^{(\mathfrak h-\eta^2/1000)a}}
{256(N+1)^2C_\eta^N}.
\end{gathered}
\tag{21}
$$

The accepted theorem supplies a perturbation reserve of \(Q_a/2\) for every raw moment of bidegree at most \((N,N)\) in the energy band \([e_-a,e_+a]\).

The actual reserve can be restricted to the joint box

$$
B_\eta=
\{e_-a\le E\le e_+a,\quad |J|\le\eta a/4\}.
\tag{22}
$$

Here is the additional spin-tail estimate. Set \(t=\eta/100\). Both \(y-t\) and \(y+t\) lie in \((0,1)\), and the independent-temperature identity and canonical cap imply

$$
P_\nu(y-t,y+t)
\le C_\kappa
\exp\left[
\pi a\left(\frac1{y-t}+\frac1{y+t}\right)
\right],
\tag{23}
$$

with a constant uniform for \(0<\eta\le1/10\). The exponent above \(\mathfrak h a\) is

$$
\frac{2\pi t^2a}{y(y^2-t^2)}\le7t^2a.
\tag{24}
$$

Markov's inequality on \(J\ge\eta a/4\), and its counterpart on the negative side, therefore give

$$
\int_{|J|>\eta a/4}e^{-2\pi yE}\,d\nu
\le C_\kappa e^{(\mathfrak h-\eta^2/100)a}.
\tag{25}
$$

Indeed, the spin penalty is \(2\pi t\eta a/4\), which exceeds \(7t^2a+\eta^2a/100\).

For \(2d\le N\), the accepted moment perturbation argument gives

$$
\int_{e_-a\le E\le e_+a}
e^{-2\pi yE}|P(E/a,J/a)|^2\,d\nu
\ge\frac{Q_a}{2}\|P\|_{\rm coeff}^2.
\tag{26}
$$

To obtain (26), choose the allowed perturbation with signs opposite the coefficients of \(P^2\); its coefficient \(\ell^1\) norm is at least \(\|P\|_{\rm coeff}^2\), by evaluation on the complex unit torus.

On the entire energy band, purity implies
\(|P|\le(d+1)e_+^d\|P\|_{\rm coeff}\).
The discarded part in (25) is therefore smaller than
\(Q_a\|P\|_{\rm coeff}^2/4\) for sufficiently large \(a\). Here the margin \(\eta^2/100-\eta^2/1000\) dominates
\(N\log C_\eta/a+2d\log e_+/a\).
Thus (26), with \(Q_a/4\), holds on \(B_\eta\).

It also holds on the actual quantization. On each selected row integrate the function
\(e^{-2\pi yE}P(E/a,J/a)^2\)
against the discrepancy in (1), retaining both energy-band endpoints. The error is at most

$$
C(a+1)(d+1)^C
e^{-2\pi y e_-a}
(e_++1/a)^{2d}\|P\|_{\rm coeff}^2,
\tag{27}
$$

which is exponentially smaller than \(Q_a\). Consequently the actual matrix (7), using all \(Q^0\) nodes in \(B_\eta\), satisfies

$$
\boxed{\quad
\lambda_{\min}(\mathsf H)\ge Q_a/8
=e^{\mathfrak h a-L_a},
\quad}
\tag{28}
$$

where one can take

$$
L_a=
\frac{\eta^2a}{1000}
+N\log C_\eta
+\log\frac{2048(N+1)^2}{\rho}.
\tag{29}
$$

The statements hold uniformly when \(\eta\) varies with \(a\), provided
\(\eta^2a\gg\log(a/\eta)\).
The local analytic comparison stays in a fixed compact temperature region; its constants can be bounded by \(C_\kappa\). The remaining prefactors in the accepted reserve proof and in (25)--(27) are powers of \(a,N,\eta^{-1}\), and are absorbed by this condition.

## Source and curvature use the same reserve once

For the nodes in (22),

$$
\alpha_{\max}=e^{2\pi(1-y)e_+a},
\qquad
\|v((E_i+h)/a,J_i/a)\|
\le(d+1)(e_++1/a)^d
\quad(|h|\le1).
\tag{30}
$$

Combine (5), (20), (28), and (30). Both products governing the nonlinear lemma satisfy

$$
\begin{aligned}
\Lambda_0s,\ \Lambda_1(1)s
\le C(a+1)(d+1)^2
\exp\bigl[
&-\mathcal A_\eta a+L_a\\
&+d\log(e_++1/a)-2\pi g
\bigr],
\end{aligned}
\tag{31}
$$

where

$$
\mathcal A_\eta
=\mathfrak h-2\pi(1-y)e_+
=2\pi\left[
\sqrt{e_0}-(1-e_0^{-1/2})e_+
\right]
=2\pi+O(\eta^2).
\tag{32}
$$

There is no linear loss in \(\eta\) in (32). More importantly, (31) contains one \(L_a\), not two. The same bound controls the physical displacement and the normalized nonlinear curvature times the actual source.

The large multiplicities are essential to this estimate, but their distinct locations need no mesh bound. Every quantity in (7)--(31) comes from actual input quantization and its canonical moment reserve.

## A universal linear order

Take \(\eta=1/10\), so

$$
N=\left\lfloor\frac{a}{10^8\log(10^7)}\right\rfloor,
\qquad
d=\lfloor N/2\rfloor-2.
\tag{33}
$$

For sufficiently large \(a\), \(d\ge1\), \(L_a\le0.00002a\), and
\(d\log(e_++1/a)<0.000001a\).
Also \(\mathcal A_{1/10}>6.1\). A coarse elementary bound suffices: \(y>39/40\), \(\sqrt{e_0}>1\), and \(e_+=43/40\) give
\(\mathcal A_{1/10}>2\pi(1557/1600)>6.1\).

The right side of (31), including all polynomial prefactors, is therefore smaller than \(e^{-6a-2\pi g}\), with room for the constant factors in (13), for all sufficiently large \(a\). Use the nonlinear lemma with \(r=1\).

**Theorem.** Fix \(\kappa>0\). For every sufficiently large \(a\), every admissible real canonical input with actual shifted gap \(g\ge\kappa a\) has a positive integral spectrum \(Q\) at the same canonical parameter such that

$$
\int e^{-2\pi E}P(E/a,J/a)\,dQ
=
\int e^{-2\pi E}P(E/a,J/a)\,d\nu
\qquad(\deg P\le d),
\tag{34}
$$

with \(d\) as in (33). It is obtained from \(Q^0\) by moving only its actual unit nodes in \(B_{1/10}\), with

$$
\boxed{\qquad
\max_i|E_i^{\rm new}-E_i|
\le e^{-6a-2\pi g}
\le e^{-(6+2\pi\kappa)a}.
\qquad}
\tag{35}
$$

These nodes start at least \(1.025a\), while the input has \(g\le a-\sqrt a\) for large \(a\). Their purity margin is at least \(a\). The movements therefore preserve the original gap and purity. Their multiplicities and spins remain integral, and only finitely many nodes move, so local finiteness and every thermal sum remain valid.

Every physical crossing derivative through total order \(d\) is among the exponential polynomials matched in (34), after the usual removal of linear relations. Since \(\nu\) is canonical, the resulting full physical jet vanishes exactly. The limiting coefficient
\(d/a=1/[2\cdot10^8\log(10^7)]+o(1)\)
is independent of \(\kappa\).

## A sublinear order in a shrinking relative band

Let a prescribed integer degree satisfy \(d(a)=o(a)\), and put

$$
m_a=d(a)+\log^2(a+2),
\qquad
\eta_a^2=
10^8\frac{m_a}{a}
\log\frac{e\,a}{m_a},
\tag{36}
$$

once \(m_a<a\). Then \(\eta_a\to0\),
\(\eta_a^2a\gg\log(a/\eta_a)\),
and the degree \(N\) in (21) exceeds \(2d(a)+4\) eventually. Moreover
\(L_a=o(a)\).

The same actual source and nonlinear estimates apply. Equations (31)--(32) give an exact solution of (34) through degree \(d(a)\), using only

$$
E=a+O(\eta_a a)=a+o(a),
\qquad
|J|\le\eta_a a/4=o(a),
\tag{37}
$$

and with physical movements bounded by

$$
\max_i|E_i^{\rm new}-E_i|
\le e^{-2\pi a-2\pi g+o(a)}
\le e^{-2\pi(1+\kappa)a+o(a)}.
\tag{38}
$$

The explicit choice (36) controls the degree dependence and the onset conditions; no qualitative diagonal choice is used.

## Limitation

The earlier bounded-scale argument paid for a worst inverse derivative Gram in a fixed node-coordinate norm, and chose the thermal band width in proportion to the assumed gap ratio. The distributed velocity above instead uses the actual thermal mass and the identity (15); source and curvature share a single reserve loss. This yields the stronger physical movement estimate and a linear degree coefficient independent of \(\kappa\).

At each fixed charge, however, (33) and (36) still match only finitely many equations. The accepted actual reserve has not been extended through an unbounded degree sequence at that charge, and no summable sequence of later innovations is supplied here. The result establishes quantitative actual input capacity at growing finite order, not an exact modular integral endpoint or equality of asymptotic slopes.
