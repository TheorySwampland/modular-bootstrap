# Thermal mean rounding and self-dual reserve

Every admissible real input with a positive shifted gap has an integer quantization which preserves its first radial crossing equation exactly, row by row. The quantization uses the mean of the first thermal test on each consecutive unit-mass cell. Its actual source has a positive Peano kernel. That kernel also proves that freezing this quantization fails the next independent radial crossing equation unless the input was already integral.

There is a complementary positive result for the actual input near the self-dual thermal saddle. As $a\to\infty$ with gap at least $\kappa a$, the primary thermal measure, in the variables

$$
u=\frac{E-a}{\sqrt a},\qquad v=\frac J{\sqrt a},
$$

converges to the Gaussian law with density $\frac12e^{-\pi(u^2+v^2)/2}$. Thus its covariance is $\pi^{-1}I_2$. The integer quantization has the same limit. Its actual nodes in a fixed box of width $O(\sqrt a)$ supply a derivative Gram bounded below by $e^{-O(\sqrt a)}$ for every fixed polynomial degree. Their actual rounding defect is only $e^{-2\pi\kappa a+o(a)}$. Consequently, every fixed finite block of full crossing jets can be repaired by exponentially small movements of integer nodes while retaining the original gap.

Theorem 4 of [movable cascade](movable-cascade.md) already corrects full crossing jets through an order proportional to $a$, using actual input nodes in a fixed macroscopic energy band. The fixed-degree consequence here independently recovers its finite-block property and is not stronger in jet order. The new information is the joint Gaussian concentration and the more localized actual Gram and source comparison in an $O(\sqrt a)$ node band.

These statements do not give an integral modular spectrum at a fixed charge. The finite-block threshold may depend arbitrarily on its degree, and no all-order source or cumulative-motion bound is proved.

The [entry](../ENTRY.md) was reread in full. This note uses the independent-temperature modular identity and infinite row mass from [uniform row](uniform-row.md), and the existing anisotropic norm from [source frame](source-frame.md). The `polar_lift` helper derived the thermal mean and Peano formula. The joint thermal limit and the more localized actual-node reserve are new deductions below; the finite-block construction records their consequence. No numerical experiment or independent review was performed.

## Actual thermal mean

Let $\nu$ be the positive primary measure of an admissible real spectrum with canonical parameter $a$, supported on integer $J$ and

$$
E\ge \max(g,|J|),\qquad g>\frac3{4\pi}.
\tag{1}
$$

Set

$$
\psi(E)=(1-4\pi E)e^{-2\pi E},
\qquad
\psi'(E)=2\pi(4\pi E-3)e^{-2\pi E}>0.
\tag{2}
$$

The established fixed-row asymptotic implies $\nu_J([|J|,\infty))=\infty$ for every integer row. Partition each row consecutively into probability measures $\mu_i$, using its generalized quantile function. This splits a noninteger atomic weight between adjacent cells when necessary. Every cell has bounded support, because the cumulative mass is locally finite and tends to infinity.

For each cell choose the unique energy

$$
x_i=\psi^{-1}\left(\int\psi(E)\,d\mu_i(E)\right)
\tag{3}
$$

and put

$$
Q=\sum_i\delta_{(x_i,J_i)},\qquad \sigma=Q-\nu.
\tag{4}
$$

The point $x_i$ is in the convex hull of its cell. Hence $Q$ retains the original gap and integer spins. Equal nodes can be merged into a positive integer multiplicity. Its rowwise cumulative discrepancy satisfies

$$
H_J(E)=\sigma_J([|J|,E]),\qquad |H_J(E)|\le1.
\tag{5}
$$

In particular,

$$
N_Q(X)\le N_\nu(X)+2\lfloor X\rfloor+1.
\tag{6}
$$

For every $s>0$, integration by parts gives

$$
\left|\int e^{-sE}\,d\sigma_J(E)\right|
\le e^{-s\max(g,|J|)}.
\tag{7}
$$

This proves local finiteness and all-temperature convergence after summing the geometric row bound. The construction also gives

$$
\int\psi(E)\,d\sigma_J(E)=0
\tag{8}
$$

on every row. Consequently, $\sigma$ annihilates $\psi(E)c(J)$ for every spin coefficient for which the thermal sum converges. In particular, it preserves the first radial crossing equation exactly.

The bounded-CDF estimate in [source frame](source-frame.md) applies without alteration. In its notation, if $g\ge\kappa a$ and

$$
\mathcal B_\theta(f)
=\sum_J\int_{|J|}^{\infty}
(1+E)^s
e^{2\pi\theta\sqrt a(\sqrt{E+J}+\sqrt{E-J})}
|\partial_Ef(E,J)|^2\,dE,
\tag{9}
$$

then

$$
\|\sigma\|_{\mathcal B_\theta^*}
\le \exp[-\pi\theta\sqrt{2\kappa}\,a+o(a)].
\tag{10}
$$

Thus exact first-jet cancellation costs nothing in that previously established bound.

## Positive Peano source

For one cell with convex hull $I=[l,r]$, define

$$
\begin{aligned}
\delta_i&=\delta_{x_i}-\mu_i,\\
H_i(E)&=\delta_i([l,E]),\\
K_i(E)&=\int_l^E H_i(t)\psi'(t)\,dt,\\
P_i(E)&=-\frac{K_i(E)}{\psi'(E)}.
\end{aligned}
\tag{11}
$$

Before $x_i$ the function $H_i$ is nonpositive; after $x_i$ it is nonnegative. Equation (8) says $K_i(l)=K_i(r)=0$. Therefore $K_i\le0$ and $P_i\ge0$. Two integrations by parts yield the exact formula

$$
\boxed{
\delta_i(F)
=-\int_I P_i(E)
\left[
\partial_E^2F(E,J_i)
-\frac{\psi''(E)}{\psi'(E)}\partial_EF(E,J_i)
\right]\,dE.
}
\tag{12}
$$

This formula remains valid for atomic cells. It concerns their cumulative functions and ordinary one-dimensional integrals, with no density assumption.

The Peano kernel has a global bound independent of the cell width:

$$
0\le P_i(E)
\le-\frac{\psi(E)}{\psi'(E)}
=\frac{4\pi E-1}{2\pi(4\pi E-3)}
\le C_\psi(g).
\tag{13}
$$

For $E\ge x_i$, use $-K_i(E)=\int_E^rH_i\psi'$ and $H_i\le1$. For $E<x_i$, discard the negative part of that integral first, obtaining $-K_i(E)\le-\psi(x_i)\le-\psi(E)$. If $g\ge5/(4\pi)$, then $C_\psi(g)\le1/\pi$.

Cell interiors on one row are disjoint. Thus their summed kernel has the same bound, and (12) sums absolutely for every finite physical test. Such a test and all its derivatives are exponential polynomials.

The kernel measures actual cell variance:

$$
\int_I P_i(E)\psi'(E)^2\,dE
=\frac12\operatorname{Var}_{\mu_i}(\psi).
\tag{14}
$$

Indeed, apply (12) to $F=\psi^2/2$. If $m_i=\min_I\psi'$ and $M_i=\max_I\psi'$, then

$$
\frac12\left(\frac{m_i}{M_i}\right)^2
\operatorname{Var}_{\mu_i}(E)
\le\int_I P_i
\le
\frac12\left(\frac{M_i}{m_i}\right)^2
\operatorname{Var}_{\mu_i}(E).
\tag{15}
$$

For $g\ge5/(4\pi)$, one has $|(\log\psi')'|\le2\pi$. A cell of width $h_i$ consequently satisfies

$$
\frac12e^{-4\pi h_i}\operatorname{Var}_{\mu_i}(E)
\le\int_I P_i
\le
\frac12e^{4\pi h_i}\operatorname{Var}_{\mu_i}(E).
\tag{16}
$$

For wide cells, (13) is preferable. No universal improvement of the exponential rate in (10) follows from (13) alone; (14)--(16) record the additional information available from actual short cells.

## Next physical jet

Write $x=4\pi E$ and

$$
\Phi_3(E)=e^{-x/2}L_3(x),
\qquad
L_3(x)=1-3x+\frac32x^2-\frac16x^3.
\tag{17}
$$

This is a physical odd radial test. More explicitly, for
$k_E(t)=e^{t/2}e^{-2\pi Ee^t}$,

$$
\psi(E)=2k_E'(0),\qquad
\Phi_3(E)=\frac43k_E'''(0)+\frac53k_E'(0).
\tag{18}
$$

Direct differentiation gives

$$
\left(
\partial_E^2-\frac{\psi''}{\psi'}\partial_E
\right)\Phi_3
=(4\pi)^2e^{-x/2}
\frac{x^3-12x^2+45x-60}{6(x-3)}.
\tag{19}
$$

The numerator has value $10$ at $x=7$, and derivative $3(x-3)(x-5)$. It is positive for $x\ge7$. Therefore, if $g\ge7/(4\pi)$, every non-Dirac cell contributes strictly negatively to $\sigma(\Phi_3)$:

$$
\sigma(\Phi_3)<0
\quad\text{unless every unit cell is Dirac}.
\tag{20}
$$

All unit cells are Dirac precisely when $\nu=Q$ already has integer atomic weights. Thus thermal mean rounding of a nonintegral input cannot itself be exactly modular. The first physical defect is removed, but an actual common-sign defect remains at the next independent radial jet.

The same formula quantifies a surviving low-energy source. If one cell lies in $[\xi a,\xi a+1]$ and has variance at least $e^{-o(a)}$, then (16) and (19) give

$$
|\sigma(\Phi_3)|\ge e^{-2\pi\xi a+o(a)}.
\tag{21}
$$

There is no cancellation from other cells. The late-tail capacity obstruction in [onset comparison](onset-comparison.md) can therefore be applied to this actual third-jet source, just as its first-jet argument applied to cumulative-floor rounding. This does not preclude correction using nodes near the self-dual thermal saddle.

## Joint thermal limit

Now consider any family of admissible real inputs with $a\to\infty$ and

$$
g_a\ge\kappa a,\qquad \kappa>0
\tag{22}
$$

fixed. All conclusions in this section are uniform over such inputs.

Put

$$
q_0=e^{-2\pi},\qquad
c_0=(1-q_0)^2,\qquad
r_0=\frac1{4\pi}.
\tag{23}
$$

For positive independent temperatures,

$$
\begin{aligned}
P_a(p,q)
&=\int e^{-\pi p(E+J)-\pi q(E-J)}\,d\nu_a(E,J),\\
V_a(p,q)
&=e^{\pi a(p+q)}
(1-e^{-2\pi p})(1-e^{-2\pi q}),
\end{aligned}
\tag{24}
$$

and exact modularity is

$$
P_a(p,q)+V_a(p,q)
=(pq)^{-1/2}
\{P_a(p^{-1},q^{-1})+V_a(p^{-1},q^{-1})\}.
\tag{25}
$$

Differentiating the radial identity at $p=q=1$ gives the exact first-moment normalization

$$
\begin{aligned}
C_a
&:=\int(E-r_0)e^{-2\pi E}\,d\nu_a(E,J)\\
&=e^{2\pi a}
\left[(a+r_0)c_0+2q_0(1-q_0)\right].
\end{aligned}
\tag{26}
$$

For large $a$, the measure

$$
d\Lambda_a
=C_a^{-1}(E-r_0)e^{-2\pi E}\,d\nu_a
\tag{27}
$$

is therefore a probability measure. The gap gives, for $p',q'\ge1$ and $m=\min(p'-1,q'-1)$,

$$
\begin{aligned}
P_a(p',q')
&\le\frac{C_a}{g_a-r_0}e^{-2\pi m g_a},\\
\int E e^{-\pi p'(E+J)-\pi q'(E-J)}\,d\nu_a
&\le C_a\left(1+\frac{r_0}{g_a-r_0}\right)
e^{-2\pi m g_a}.
\end{aligned}
\tag{28}
$$

These two estimates control both the transformed primary term and its first radial derivative. They depend only on $\kappa$ and $a$.

Fix real $t,s$ with $t>|s|$, and set

$$
p_a=1-\frac{t+s}{2\pi\sqrt a},\qquad
q_a=1-\frac{t-s}{2\pi\sqrt a}.
\tag{29}
$$

For sufficiently large $a$, both temperatures are in $(0,1)$. In (25), the transformed primary contribution and direct vacuum contribution are exponentially smaller, by $e^{-c_{t,s,\kappa}\sqrt a}$, than

$$
(p_aq_a)^{-1/2}V_a(p_a^{-1},q_a^{-1}).
\tag{30}
$$

For the transformed primary, use (28). For the direct vacuum, the logarithmic ratio to (30) is $-2t\sqrt a+O(1)$. The same relative error holds after applying
$-(\partial_p+\partial_q)/(2\pi)-r_0$, because (28) also bounds the energy-weighted transformed primary. On the leading term, this differential operator multiplies by $a(1+O_{t,s}(a^{-1/2}))$.

Expansion of its exponential part gives

$$
\pi a(p_a^{-1}+q_a^{-1})-2\pi a-t\sqrt a
=\frac{t^2+s^2}{2\pi}+O_{t,s}(a^{-1/2}).
\tag{31}
$$

Its two null factors tend to $c_0$. Consequently the moment generating function of $(u,v)=((E-a)/\sqrt a,J/\sqrt a)$ under $\Lambda_a$ satisfies

$$
\boxed{
\int e^{tu+sv}\,d\Lambda_a
\longrightarrow
\exp\left(\frac{t^2+s^2}{2\pi}\right),
\qquad t>|s|.
}
\tag{32}
$$

Convergence is uniform on compact subsets of that open cone, uniformly over the input family.

Only one side of the $u$ moment generating function is directly available in (32), so an escape of unweighted mass to the left must be excluded. The exact probability normalization in (27) does this. Fix $t_0>0$ and exponentially tilt:

$$
d\widetilde\Lambda_a
=\frac{e^{t_0u}\,d\Lambda_a}
{\int e^{t_0u}\,d\Lambda_a}.
\tag{33}
$$

Equation (32) supplies the moment generating function of this probability measure in a full neighborhood of $(0,0)$. The limits are those of a Gaussian with mean $(t_0/\pi,0)$ and covariance $\pi^{-1}I_2$. For completeness, uniform bounds at small positive and negative coordinate parameters imply tightness of the tilted measures. A slightly larger such neighborhood gives uniform integrability of the smaller exponential tests. Every subsequential limit therefore has the stated local moment generating function, which uniquely determines that Gaussian.

Undoing the tilt proves vague convergence of $\Lambda_a$ to the centered Gaussian. The limit has total mass one, so vague convergence is weak convergence and no probability mass escapes. This reasoning is uniform by applying it to any proposed sequence of counterexamples.

Finally define the original normalized thermal measure

$$
dM_a
=\frac{e^{-2\pi E}}{c_0e^{2\pi a}}\,d\nu_a.
\tag{34}
$$

It satisfies

$$
dM_a
=\frac{C_a}{c_0ae^{2\pi a}}
\frac a{E-r_0}\,d\Lambda_a.
\tag{35}
$$

The first factor tends to one. The second tends to one on every compact $(u,v)$ set and is bounded by a constant depending only on $\kappa$. Tightness therefore transfers from $\Lambda_a$ to $M_a$. We obtain

$$
\boxed{
(u,v)_*M_a
\ \Longrightarrow\
\Gamma(du\,dv)
=\frac12e^{-\pi(u^2+v^2)/2}\,du\,dv.
}
\tag{36}
$$

In particular, $P_a(1,1)\sim c_0e^{2\pi a}$, and the limit has covariance $\pi^{-1}I_2$. No parity condition, density assumption, or integrality assumption entered the proof.

The bounded-CDF integer quantization $Q_a$ has the same limit:

$$
\frac{e^{-2\pi E}}{c_0e^{2\pi a}}\,dQ_a
\ \Longrightarrow\ \Gamma
\quad\text{in the same coordinates}.
\tag{37}
$$

For a compactly supported smooth function of $(u,v)$, integrate by parts in $E$ on each row and use (5). The resulting discrepancy, divided by $e^{2\pi a}$, tends to zero. Equation (7), summed over the rows, also gives convergence of total masses. Positivity then extends the conclusion to all bounded continuous tests.

## Actual fixed-degree reserve

Fix a polynomial degree $d$, independently of $a$. Let $\mathcal P_d$ be the real polynomials in $(u,v)$ of total degree at most $d$, equipped with the Euclidean norm of their monomial coefficients. Choose the fixed rectangle

$$
B=\{1\le u\le2,\ |v|\le1\}.
\tag{38}
$$

Its Gaussian polynomial Gram is positive definite. Equations (36)--(37), whose boundary has zero Gaussian measure, imply constants $c_d>0$ and a threshold $a_d$ such that, for all $a\ge a_d$,

$$
\int_B e^{-2\pi E}|P(u,v)|^2\,dQ_a
\ge c_de^{2\pi a}\|P\|_{\rm coeff}^2
\qquad(P\in\mathcal P_d).
\tag{39}
$$

The same is true with $\nu_a$ in place of $Q_a$. This is a reserve of the actual input and actual integer nodes in an $O(\sqrt a)$ band. It does not assume pointwise density or a microscopic mesh.

Consider the energy derivative of

$$
f_P(E,J)=e^{-2\pi E}P(u,v).
\tag{40}
$$

It is

$$
\partial_Ef_P
=e^{-2\pi E}\mathcal D_aP,\qquad
\mathcal D_a=-2\pi+a^{-1/2}\partial_u.
\tag{41}
$$

On fixed $\mathcal P_d$, the coefficient map $\mathcal D_a$ and its inverse have uniformly bounded norms for large $a$. As $E\le a+2\sqrt a$ on $B$, (39) gives the actual integer-node derivative estimate

$$
\boxed{
\sum_{(E_i,J_i)\in B}
|\partial_Ef_P(E_i,J_i)|^2
\ge c_d e^{-4\pi\sqrt a}\|P\|_{\rm coeff}^2.
}
\tag{42}
$$

Repeated unit nodes are counted with their multiplicity. Equation (42) controls all polynomial tests of degree at most $d$, and hence any fixed finite physical crossing-jet block whose primary kernels lie in that polynomial space.

The actual source obeys a much smaller bound. From (5), integration by parts, and $|J|\le E$,

$$
\sup_{\|P\|_{\rm coeff}\le1}
|\sigma(f_P)|
\le C_da^{m_d}e^{-2\pi g_a}.
\tag{43}
$$

Indeed, $f_P'$ is bounded by $e^{-2\pi E}$ times a fixed-degree polynomial in $a+E$. The number of allowed rows at an integration energy $E$ is at most $2E+1$. Its integral above $g_a$ is bounded as displayed. The constants and the fixed power $m_d$ are independent of the actual input.

To apply this to crossing, take a coefficient-orthonormal basis $f_1,\ldots,f_m$ of the primary kernels of the chosen finite physical block, after eliminating linear dependencies. Finite derivatives at the self-dual point are exponential polynomials, so their degree is bounded by some fixed $d$. Their initial canonical crossing residual equals

$$
b=(\sigma(f_1),\ldots,\sigma(f_m)),
\tag{44}
$$

because the original $\nu_a$ satisfies all the exact equations.

Let $A$ be the matrix whose columns are $(\partial_Ef_\ell(E_i,J_i))_{\ell\le m}$ for integer nodes in $B$, and set $G=AA^{\mathsf T}$. By (42)--(43),

$$
\begin{aligned}
G&\ge c_de^{-4\pi\sqrt a}I,\\
\delta_a:=|G^{-1/2}b|
&\le C_da^{m_d}e^{-2\pi g_a+2\pi\sqrt a}.
\end{aligned}
\tag{45}
$$

This is an actual source estimate in the actual node Gram, with no unspecified capacity.

For clarity, a direct nonlinear correction follows. Put

$$
B_0=G^{-1/2}A,\qquad B_0B_0^{\mathsf T}=I,
\qquad
E_i(z)=E_i+(B_0^{\mathsf T}z)_i.
\tag{46}
$$

Normalize the finite crossing map by $G^{-1/2}$. It has value $G^{-1/2}b$ and derivative $I$ at $z=0$. On $|z|\le1/2$, all selected nodes remain within distance $1/2$ of $B$. Their second derivatives satisfy

$$
\max_i\sup_{|h|\le1/2}
\left|
G^{-1/2}
(\partial_E^2f_\ell(E_i+h,J_i))_{\ell\le m}
\right|
\le C_de^{-2\pi a}.
\tag{47}
$$

Here $G^{-1/2}$ costs at most $C_de^{2\pi\sqrt a}$, while $E_i+h\ge a+\sqrt a-1/2$. Polynomial factors stay bounded on this enlarged fixed box. The frame identity in (46) transfers (47) to the Hessian norm of the normalized nonlinear map.

Since $\delta_a\to0$ exponentially, the elementary contraction equation for this map has a zero with

$$
|z|\le2\delta_a,\qquad
\left(\sum_i|E_i(z)-E_i|^2\right)^{1/2}
\le2\delta_a.
\tag{48}
$$

Every selected node keeps its unit integer multiplicity and integer spin. Only finitely many nodes move. Local finiteness and all-temperature convergence are preserved.

The original gap is preserved as well. The Gaussian limit puts positive primary mass in the box $-2<u<-1$, $|v|<1$, so the original gap is below $a-\sqrt a$ for all sufficiently large $a$. The correcting nodes have $E\ge a+\sqrt a$ and $|J|\le\sqrt a$ before their exponentially small movements. They therefore stay above the original gap and inside the physical cone.

We have proved:

> For every fixed finite collection of full physical crossing jets and every fixed $\kappa>0$, all sufficiently large admissible real inputs with shifted gap at least $\kappa a$ admit a discrete positive integer spectrum at the same canonical parameter and with at least the original gap, satisfying that finite collection exactly. It is obtained by thermal mean quantization followed by the actual node movements (46)--(48).

The assertion includes arbitrary fixed real and imaginary angular derivatives, because their primary kernels are among the exponential polynomials used above.

## Remaining all-order condition

The thermal mean removes one actual source direction exactly and gives a positive variance formula for the remaining source. The joint thermal limit supplies an actual reserve and automatic integer-node correction for every fixed finite block. Neither statement is an all-order theorem at a fixed $a$.

In (39)--(48), $d$ is fixed before $a\to\infty$. The constants, the Gaussian polynomial Gram, and the onset $a_d$ may deteriorate with $d$. No estimate here permits fixing one charge and sending $d\to\infty$, nor does it bound a summable sequence of innovations at that charge. A diagonal choice $d(a)\to\infty$ would still produce spectra satisfying only finitely many equations at each finite $a$.

The third-jet sign in (20) also prevents treating the original thermal-mean nodes as a frozen exact solution. Their correction is essential. The fixed-block correction above revisits a genuine actual band near $E=a$, and so is compatible with that obstruction.

This route uses the original canonical modular input directly. It does not supply the separate positive canonical restoration needed after nontrivial Lorentz smoothing. In particular, it does not evade the all-annulus restoration issue analyzed in [boost prefix](boost-prefix.md). No integral asymptotic gap bound or equality of the real and integral optima is claimed.
