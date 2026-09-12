# Integer transform route

Date: 11 September 2026; extended 12 September 2026. Scope: the exact positive integer torus spectrum in the [authoritative Conjecture C](../input/source/notes/conjectures/conjectures.tex). This note gives a quadratic integer lower bound at every averaging scale, then tests exact diagonal modular upper envelopes and a directly transformed half-unit interval count. The optimized envelope has no exponential time suppression; the interval kernel has both tail signs and a divergent action on every eligible spectrum. Standard Fourier-quasicrystal classification also fails because the positive counting measure is not tempered. These results do not decide C.

## Setup

Write

$$
a=\frac{c-1}{12},\qquad
\Delta_\alpha=h_\alpha+\bar h_\alpha,\qquad
J_\alpha=h_\alpha-\bar h_\alpha\in\mathbb Z,
$$

and group identical weight pairs before assigning their multiplicity \(d_\alpha\in\mathbb Z_{>0}\). Thus \((\Delta_\alpha,J_\alpha)\) are distinct. For \(y>0\), set

$$
M(y)=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha},
\qquad
A_y(t,x)=\sum_\alpha d_\alpha e^{-2\pi y\Delta_\alpha}
e^{2\pi i(t\Delta_\alpha+xJ_\alpha)}.
\tag{1}
$$

The sum converges absolutely and uniformly for real \(t,x\), with \(|A_y(t,x)|\leq M(y)<\infty\). The variable \(x\) is periodic with period one. The variable \(t\) phases the dimension, and is not a physical angular chemical potential.

## An integer lower bound at every averaging scale

For \(T>0\), define the normalized triangular average

$$
\mathcal I_T(y)=\frac1T\int_{-T}^{T}
\left(1-\frac{|t|}{T}\right)
\int_{-1/2}^{1/2}|A_y(t,x)|^2\,dx\,dt.
\tag{2}
$$

The normalization makes the time weight integrate to one. Expanding the square is justified by the finite absolute sum \(M(y)^2\). Angular integration retains only equal spins. The time transform is

$$
\frac1T\int_{-T}^{T}
\left(1-\frac{|t|}{T}\right)e^{2\pi it\omega}\,dt
=\operatorname{sinc}^2(\pi T\omega),
\qquad \operatorname{sinc}z=\frac{\sin z}{z}.
\tag{3}
$$

Consequently

$$
\begin{aligned}
\mathcal I_T(y)
={}&\sum_{\alpha,\beta:J_\alpha=J_\beta}
d_\alpha d_\beta e^{-2\pi y(\Delta_\alpha+\Delta_\beta)}
\operatorname{sinc}^2\!\bigl(\pi T(\Delta_\alpha-\Delta_\beta)\bigr)\\
\geq{}&\sum_\alpha d_\alpha^2e^{-4\pi y\Delta_\alpha}\\
\geq{}&M(2y).
\end{aligned}
\tag{4}
$$

Every off-diagonal summand in the first line is nonnegative. The last inequality uses \(d_\alpha^2\geq d_\alpha\), hence the unit lower bound on a nonzero integer multiplicity. In particular,

$$
\boxed{\quad
\frac{\mathcal I_T(y)}{M(y)^2}
\geq\frac{M(2y)}{M(y)^2},
\qquad y,T>0.
\quad}
\tag{5}
$$

The estimate is valid for the complete infinite spectrum and needs no lower bound on energy spacings. It also holds for arbitrary real multiplicities bounded below by one; it uses this consequence of integrality rather than its full arithmetic content. For unrestricted positive real weights, the replacement of \(d_\alpha^2\) by \(d_\alpha\) is unavailable.

A Gaussian time average gives the same inequality. Replacing the time weight in (2) by

$$
\frac1T e^{-\pi t^2/T^2},\qquad t\in\mathbb R,
$$

replaces the last factor in the first line of (4) by
\(e^{-\pi T^2(\Delta_\alpha-\Delta_\beta)^2}\). This is again nonnegative and equals one on the diagonal. The triangular version requires an upper estimate only on the finite interval \([-T,T]\); the Gaussian version is sometimes simpler to transform.

Dominated convergence in (4) gives the exact plateau

$$
\lim_{T\to\infty}\mathcal I_T(y)
=\sum_\alpha d_\alpha^2e^{-4\pi y\Delta_\alpha}.
\tag{6}
$$

Distinct pairs with equal spin have distinct dimensions, so only the diagonal survives. A uniform rate of convergence in (6) would require further information about nearby same-spin dimensions. No such rate is needed in (4).

For a hypothetical violating sequence with fixed \(\varepsilon>0\),

$$
g\geq\left(\frac1{12}+\varepsilon\right)c,
\qquad c\longrightarrow\infty,
\tag{7}
$$

[thermal-control.md](thermal-control.md) gives, for fixed \(0<s<1\),

$$
\frac1c\log M(s)\longrightarrow
f(s)=\frac\pi6(s^{-1}-s).
\tag{8}
$$

Thus for fixed \(0<y<1/2\),

$$
\boxed{
\frac1c\log\frac{M(2y)}{M(y)^2}
\longrightarrow f(2y)-2f(y)=-\frac{\pi}{4y}.
}
\tag{9}
$$

Equation (5) therefore supplies an explicit exponential floor, uniform in any choice of \(T=T(c)>0\). It would contradict an independently proved upper bound with a strictly smaller exponential rate. No such upper bound is established here.

The distinction from the physical angular theorem matters. In chiral variables, the phase in (1) assigns real parts \(x+t\) and \(x-t\) to the left and right variables. Except at \(t=0\), they do not describe conjugate torus moduli. Analytic continuation of crossing is available, but the positive physical-temperature bounds do not automatically give small values of this average. Bohr almost periodicity of (1) at fixed \(y\) also supplies no uniform large-\(c\) recurrence scale.

## The coherent peak limits the integer estimate

There is a stronger lower bound at moderate averaging times which uses arbitrary positive weights. It shows why (5) does not add an exponential obstruction in that regime.

Let \(\varphi(y)=\log M(y)\) and denote the canonical mean dimension by \(\langle\Delta\rangle_y\). Convexity gives

$$
\langle\Delta\rangle_y=-\frac{\varphi'(y)}{2\pi}
\leq\frac{\varphi(y/2)-\varphi(y)}{\pi y}
=O_{\varepsilon,y}(c),
\qquad 0<y<1,
\tag{9a}
$$

where the last estimate follows from (8). Because \(|J_\alpha|\leq\Delta_\alpha\),

$$
|A_y(t,x)-M(y)|
\leq2\pi(|t|+|x|)M(y)\langle\Delta\rangle_y.
\tag{9b}
$$

For all sufficiently large \(c\), choose a fixed \(\kappa>0\), depending on \(y,\varepsilon\), small enough that \(|A_y(t,x)|\geq M(y)/2\) on the square \(|t|,|x|\leq\kappa/c\). For \(T\geq2\kappa/c\), both normalized time weights are bounded below by a fixed positive multiple of \(T^{-1}\) on that square. Integrating over it proves

$$
\boxed{
\frac{\mathcal I_T(y)}{M(y)^2}
\geq\frac{C_{\varepsilon,y}}{c^2T},
\qquad T\geq2\kappa/c.
}
\tag{9c}
$$

For \(0<T<2\kappa/c\), restrict the time integral instead to \(|t|\leq T/2\) and retain \(|x|\leq\kappa/c\). This rectangle remains inside the coherent square. The normalized triangular or Gaussian weight assigns it a fixed positive time mass, so the average is at least \(C_{\varepsilon,y}/c\). Combining the two cases, both windows satisfy

$$
\boxed{
\frac{\mathcal I_T(y)}{M(y)^2}
\geq C_{\varepsilon,y}
\min\!\left(\frac1c,\frac1{c^2T}\right),
\qquad T>0.
}
\tag{9d}
$$

Together with the upper bound one, this implies a zero exponential rate whenever \(\log T=o(c)\). For \(0<y<1/2\), the resulting lower bound is exponentially larger than the integer floor (9). More generally, the coherent peak still dominates that floor if
\(\limsup c^{-1}\log T<\pi/(4y)\).

Thus these window inequalities do not add a leading exponential restriction at subexponential averaging scales. To make the integer floor stronger than this elementary positive-weight peak bound would require exponentially long averaging, at least at the displayed rate. No sufficient upper bound at that scale is available here.

## Complex time and diagonal modular reduction

Date: 12 September 2026. The following test gives a precise limitation of a proposed upper-bound mechanism for the quadratic average. Even after retaining exact cancellation of the two vacuum terms, optimizing a diagonal modular transformation and then taking absolute values of the transformed nonvacuum terms gives an upper envelope of order \(M(y)\) at every sufficiently large real time. This is a theorem about that envelope, not a lower bound on the actual amplitude or a general obstruction to cancellation methods.

### Exact complexified action

Use the normally convergent two-character extension \(\mathcal Z(z,w)\) on \(\mathbb H^2\), with the second variable in the upper half-plane. Put

$$
z=t+x+iy,\qquad w=t-x+iy,
\qquad V(z,w)=(1-e^{2\pi iz})(1-e^{2\pi iw}).
$$

Then

$$
B(z,w):=e^{\pi ia(z+w)}\eta(z)\eta(w)\mathcal Z(z,w)
=V(z,w)+A_y(t,x).
\tag{CT1}
$$

Normal convergence follows from thermal convergence at a lower bound for \(\min(\Im z,\Im w)\) on each compact set. The physical modular identity extends to this holomorphic function by uniqueness from the physical slice \(w=-\bar z\), as in the [rotating construction](rotating-route.md). For

$$
\gamma=\begin{pmatrix}m&n\\r&s\end{pmatrix}\in SL_2(\mathbb Z),
$$

the exact action is

$$
z'=\frac{mz+n}{rz+s},\qquad
w'=\frac{mw-n}{-rw+s},\qquad
\mathcal Z(z,w)=\mathcal Z(z',w').
\tag{CT2}
$$

In particular, \(T\) sends \(x\) to \(x+1\) and leaves \(t\) fixed. It does not make the dimension phase periodic. Independent left and right modular transformations are not supplied by the torus axioms.

The equal-temperature three-parameter slice is generally not preserved by \(S\). Set

$$
\mathscr D=[(t+x)^2+y^2][(t-x)^2+y^2]
$$

and write \(z'=t'+x'+i(y'+b')\), \(w'=t'-x'+i(y'-b')\). Direct inversion gives

$$
\begin{aligned}
t'&=-\frac{t(t^2-x^2+y^2)}{\mathscr D},&
x'&=\frac{x(t^2-x^2-y^2)}{\mathscr D},\\
y'&=\frac{y(t^2+x^2+y^2)}{\mathscr D},&
b'&=-\frac{2txy}{\mathscr D}.
\end{aligned}
\tag{CT3}
$$

Thus \(b'=0\) only when \(tx=0\). More invariantly, \(u=-\bar w=x-t+iy\) transforms as \(u'=\gamma u\), and

$$
\cosh d_{\mathbb H}(z,u)=1+\frac{2t^2}{y^2}.
\tag{CT4}
$$

A nonzero complex time cannot be mapped to a physical conjugate pair by the diagonal group.

### Simultaneous temperature bound

Write

$$
\begin{aligned}
U&=rx+s,\\
D_L&=(U+rt)^2+r^2y^2,\qquad
D_R=(U-rt)^2+r^2y^2,\\
Y_L&=\Im z'=y/D_L,\qquad
Y_R=\Im w'=y/D_R,\qquad
D=\sqrt{D_LD_R}.
\end{aligned}
$$

For \(r=0\), unimodularity gives \(Y_L=Y_R=y\) and \(D=1\). For \(r\ne0\),

$$
\min(Y_L,Y_R)
=\frac{y}{(|rx+s|+|rt|)^2+r^2y^2}
\leq\frac{y}{r^2(t^2+y^2)}.
\tag{CT5}
$$

The product has the exact identity

$$
D_LD_R
=[U^2-r^2t^2+r^2y^2]^2+4r^4t^2y^2.
$$

Consequently,

$$
Y_LY_R\leq\frac1{4r^4t^2}
\quad(r\ne0,\ t\ne0).
\tag{CT6}
$$

For \(y<1\) and \(|t|>1/2\), no actual diagonal modular image has \(Y_LY_R\geq1\). In particular it cannot lie in a cold rotating domain of the established vacuum-dominance theorem. Choosing different representatives at different \(x\) does not evade this pointwise statement. Taking absolute values, discarding real parts, and then applying thermal \(S\) changes the pair and is a different operation; the quantitative test below includes that thermal operation.

### Optimized envelope with exact vacuum cancellation

For positive real temperatures define

$$
M(s_L,s_R)=\sum_\alpha d_\alpha
e^{-2\pi(s_Lh_\alpha+s_R\bar h_\alpha)},\qquad
v(s_L,s_R)=\prod_{j=L,R}(1-e^{-2\pi s_j}).
$$

Let

$$
C_\gamma
=e^{\pi ia(z+w-z'-w')}
\frac{\eta(z)\eta(w)}{\eta(z')\eta(w')},
\qquad
P_\gamma=|C_\gamma|
=D^{-1/2}e^{\pi a(Y_L+Y_R-2y)}.
\tag{CT7}
$$

The last equality uses only the absolute value of the eta transformation law; all multiplier phases are retained in \(C_\gamma\). If \(A'\) denotes the transformed nonvacuum sum, (CT1)–(CT2) give

$$
A_y(t,x)=C_\gamma A'+C_\gamma V(z',w')-V(z,w).
$$

Taking absolute values of the transformed primary terms, while preserving the exact vacuum difference, produces

$$
\begin{aligned}
|A_y(t,x)|&\leq Q_\gamma(t,x;y),\\
Q_\gamma(t,x;y)
&:=P_\gamma M(Y_L,Y_R)
+|C_\gamma V(z',w')-V(z,w)|.
\end{aligned}
\tag{CT8}
$$

For the identity transformation, \(Q_I=M(y)\) exactly. Thus this definition already includes any benefit from cancellation of the vacuum terms before applying the triangle inequality to the nonvacuum spectrum.

**Envelope theorem.** Fix \(0<y<1/2\) and a violating-gap margin \(\varepsilon>0\). There are \(K_{\varepsilon,y}>0\) and \(c_0\) such that every member with \(c\geq c_0\) of the full positive torus class satisfying \(g\geq(1/12+\varepsilon)c\) obeys

$$
\boxed{
K_{\varepsilon,y}M(y)
\leq\inf_{\gamma\in SL_2(\mathbb Z)}Q_\gamma(t,x;y)
\leq M(y),
\qquad |t|\geq t_0:=\sqrt{1-y^2}.
}
\tag{CT9}
$$

The constants are uniform in every real \(x\), all stated \(t\), and every \(\gamma\). In particular, the matrix and time may depend on \(c\) without any bound on their growth. Integer multiplicities are not used in this theorem.

To prove it, put \(p=Y_LY_R\), \(S_Y=Y_L+Y_R\), \(S_{\rm inv}=Y_L^{-1}+Y_R^{-1}\), and \(v_y=(1-e^{-2\pi y})^2\). For \(r\ne0\), the exact height formulas imply

$$
\begin{aligned}
Y_j^{-1}&\geq r^2y\geq y,\\
S_{\rm inv}
&=\frac{2[(rx+s)^2+r^2(t^2+y^2)]}{y}\geq\frac2y,\\
p&\leq p_0:=\frac1{4t_0^2}<1,
\qquad D\geq2r^2|t|y\geq2t_0y.
\end{aligned}
\tag{CT10}
$$

Since \(S_Y=pS_{\rm inv}\),

$$
S_{\rm inv}-S_Y\geq G_0:=\frac{2(1-p_0)}y>0.
$$

Exact thermal \(S\) gives

$$
M(Y_L,Y_R)
=p^{-1/2}e^{\pi a(S_{\rm inv}-S_Y)}
[v(Y_L^{-1},Y_R^{-1})+M(Y_L^{-1},Y_R^{-1})]
-v(Y_L,Y_R).
\tag{CT11}
$$

Here \(v(Y_L^{-1},Y_R^{-1})\geq v_y\), \(v(Y_L,Y_R)\leq1\), and \(p^{-1/2}\geq2t_0\). Therefore, uniformly in the entire region and all \(r\ne0\), the transformed vacuum term is at least \(2t_0v_y e^{\pi aG_0}\). Once this exceeds two, positivity in (CT11) proves

$$
M(Y_L,Y_R)
\geq\frac12p^{-1/2}e^{\pi a(S_{\rm inv}-S_Y)}
v(Y_L^{-1},Y_R^{-1}).
\tag{CT12}
$$

Multiplying by \(P_\gamma\), and using \(p=y^2/D^2\), gives the uniform bound

$$
\begin{aligned}
P_\gamma M(Y_L,Y_R)
&\geq\frac{\sqrt D}{2y}
e^{\pi a(S_{\rm inv}-2y)}v_y\\
&\geq\frac12\sqrt{\frac{2t_0}{y}}\,v_y
e^{2\pi a(1/y-y)}.
\end{aligned}
\tag{CT13}
$$

The violating-gap thermal law is

$$
M(y)=\frac{v(1/y,1/y)}y
e^{2\pi a(1/y-y)}[1+O(e^{-\kappa_{\varepsilon,y}c})].
$$

It converts (CT13) into the lower bound in (CT9). For \(r=0\), \(P_\gamma M(Y_L,Y_R)=M(y)\) directly. The identity gives the upper bound. This proof retains the determinant factor \(\sqrt D\) as a lower bound; it never treats a factor depending on \(t\) or \(\gamma\) as subexponential. There is consequently no uncontrolled polynomial prefactor when \(t\) or matrix entries are exponentially large.

### Consequence for the time average

Let \(q(t,x;y)=\inf_\gamma Q_\gamma(t,x;y)\) and define the normalized upper envelope obtained by integrating this pointwise bound,

$$
\mathcal U_T(y)
=\frac1{TM(y)^2}\int_{-T}^T
\left(1-\frac{|t|}T\right)
\int_{-1/2}^{1/2}q(t,x;y)^2\,dx\,dt.
$$

The group is countable, so the infimum is measurable. Then

$$
\frac{\mathcal I_T(y)}{M(y)^2}\leq\mathcal U_T(y)\leq1,
\qquad
\mathcal U_T(y)\geq K_{\varepsilon,y}^2
\left(1-\frac{t_0}T\right)^2
\quad(T>t_0).
\tag{CT14}
$$

The last factor is exactly the triangular time mass of \(|t|\geq t_0\). Hence \(c^{-1}\log\mathcal U_{T(c)}(y)\to0\) whenever \(T(c)\to\infty\), including every exponentially long schedule relevant to the integer floor \(-\pi/(4y)\). This bounds the size of this particular upper envelope from below. It does not infer a constant lower bound on \(\mathcal I_T/M(y)^2\).

There is a better actual upper estimate after angular integration, but it supplies no time rate. Parseval and positivity at each original spin give, for every real \(t\),

$$
\int_{-1/2}^{1/2}|A_y(t,x)|^2\,dx
\leq\sum_JM_J(y)^2
=\int_{-1/2}^{1/2}|A_y(0,x)|^2\,dx.
$$

Using the reviewed [unit-prefactor angular bound](growing-modulus-route.md#an-exact-gaussian-bound-with-unit-prefactor), \(|A_y(0,x)|/M(y)\leq e^{-\lambda ax^2}\), gives

$$
\boxed{
\frac{\mathcal I_T(y)}{M(y)^2}
\leq\sqrt{\frac{\pi}{2\lambda a}},
\qquad T>0,
}
\tag{CT15}
$$

at sufficiently large \(c\). This polynomial upper bound remains exponentially above the integer floor.

The geometry does not exclude a new correlation estimate obtained by averaging before taking absolute values. It does identify two missing steps in a proposed mixing argument. Varying \(t\) changes the diagonal-invariant distance (CT4), so this complex-time path cannot simply be replaced by a fixed-distance diagonal horocycle or geodesic orbit. Also, at each fixed spectrum, the already proved pure-point plateau is strictly positive; an asserted mixing estimate driving \(\mathcal I_T\) to zero as \(T\to\infty\) would contradict that exact identity. Any useful averaging theorem must identify the correct observable and retain its atomic contribution, with a large-\(c\) quantitative bound. Subtracting the bare vacuum does not preserve modularity, and subtracting a modular vacuum completion does not establish positivity of the remainder measure. No mixing theorem or uniform Bohr recurrence rate is invoked here.

An independent reviewer checked (CT2)–(CT15), including every \(S\)-coordinate sign, eta modulus, product identity, exact vacuum cancellation, uniformity in unbounded matrix entries and time, the triangular outside mass, and the spin-Parseval consequence. No new external source theorem or numerical approximation is used. The result closes this specific modular-reduction-plus-termwise-positivity attempt; a cancellation estimate with exponential rate below \(-\pi/(4y)\), or another complete-class mechanism, remains unproved.

## The counting measure is not tempered

This obstruction is already forced at each fixed \(c>1\), without a violating gap or integer multiplicities. Let

$$
v(y)=(1-e^{-2\pi y})^2.
$$

Exact thermal \(S\) invariance gives

$$
M(y)=y^{-1}e^{2\pi a(1/y-y)}
[v(1/y)+M(1/y)]-v(y).
\tag{10}
$$

Since each nonvacuum dimension is positive, dominated convergence using one finite thermal moment gives \(M(1/y)\to0\) as \(y\downarrow0\). Since \(a>0\),

$$
\boxed{
M(y)\sim y^{-1}e^{2\pi a/y},
\qquad y\downarrow0,\quad c>1\text{ fixed}.
}
\tag{11}
$$

Consider the positive counting measure on the dimension line,

$$
\nu_\Delta=\sum_\alpha d_\alpha\delta_{\Delta_\alpha}.
$$

A positive tempered measure has polynomial mass on balls. If
\(\nu_\Delta([0,R])\leq C(1+R)^N\), integration by parts would give a polynomial bound in \(y^{-1}\) on
\(\int e^{-2\pi y\Delta}\,d\nu_\Delta=M(y)\). This contradicts (11). Therefore \(\nu_\Delta\) is not a tempered distribution.

The same argument applies to the real two-dimensional pushforward

$$
\nu_{\sqrt h}=\sum_\alpha d_\alpha
\delta_{(\sqrt{h_\alpha},\sqrt{\bar h_\alpha})}.
\tag{12}
$$

Its Gaussian transform is \(M(y)\). Polynomial ball mass in (12) would again imply only polynomial growth as \(y\downarrow0\). Under the additional assumption \(g>a\), even the real radial measure

$$
\nu_{\mathrm{rad}}=\sum_\alpha d_\alpha
\delta_{\sqrt{\Delta_\alpha-a}}
\tag{13}
$$

is not tempered: its Gaussian transform is \(e^{2\pi ay}M(y)\), with the same obstruction.

These conclusions concern multiplicity-weighted measures. Uniform separation of distinct support points, even if separately proved, would not bound their integer multiplicities and would not remove the obstruction. Conversely, splitting a large multiplicity into coincident unit atoms does not produce a uniformly discrete set of distinct points.

## The Virasoro transform is not an ordinary positive Fourier comb

Put \(\xi=(c-1)/24=a/2\) and \(P^2=h-\xi\). For the nondegenerate character continued in \(P\),

$$
\chi_P(\tau)=\frac{e^{2\pi i\tau P^2}}{\eta(\tau)}.
$$

The Gaussian integral and the eta transformation give

$$
\chi_P(-1/\tau)
=\sqrt2\int_{\mathbb R}e^{4\pi iPP'}\chi_{P'}(\tau)\,dP'
=2\sqrt2\int_0^\infty
\cos(4\pi PP')\chi_{P'}(\tau)\,dP'.
\tag{14}
$$

For each fixed complex \(P\), these integrals converge when \(\operatorname{Im}\tau>0\). This character identity is not yet a Fourier identity for an infinite counting measure.

The vacuum lies off the real momentum axis:

$$
\chi_{\mathrm{vac}}
=\chi_{P_0}-\chi_{P_1},
\qquad
P_0=i\sqrt\xi,\quad P_1^2=1-\xi.
\tag{15}
$$

Eventually \(c>25\), and both displayed momenta can be chosen imaginary. Their kernel difference is

$$
2\sqrt2\left[
\cosh(4\pi\sqrt\xi\,P')
-\cosh(4\pi\sqrt{\xi-1}\,P')
\right].
\tag{16}
$$

It grows exponentially along real \(P'\), precisely the kind of growth incompatible with tempered Fourier theory. An evaluation at an imaginary momentum is not a Dirac measure on the real momentum line.

Moreover, an all-spin gap \(\Delta>a\) says only \(P^2+\bar P^2>0\). It does not require \(P^2,\bar P^2\geq0\) separately. Nonvacuum states with \(h<\xi\) and large \(\bar h\) are not excluded by that gap. The unit's exclusion of chiral primaries does not add this separate momentum condition.

There are two common attempted repairs, each with a concrete cost.

* Thermal weighting makes a real counting measure finite. Its ordinary Fourier transform is then a bounded continuous function, regarded as an absolutely continuous distribution. It cannot also be a nonzero pure-point measure: its value at the origin is the positive total mass. Thus weighting fixes growth while losing the discrete Fourier support required by the classification.
* Subtracting a modular vacuum completion produces a signed correction and need not produce a tempered spectral measure. The polynomial control needed for that latter claim is precisely an additional assumption encountered in [scalar-crossing-route.md](scalar-crossing-route.md). The subtraction also loses positive integer coefficients. Ordinary square integrability of a modular function is a different property from temperedness of its inverse-Laplace counting measure.

Multiplying by enough eta factors is another change of representation, but it does not preserve the positive Virasoro primary coefficients; the explicit negative-coefficient mechanism is recorded in the scalar note.

## What the Fourier classification actually requires

The following versioned primary statements were inspected on the date above. Their scope distinguishes a missing hypothesis from one contradicted by (11).

* [Lev–Olevskii, arXiv:1512.08735v2, 31 May 2017](https://arxiv.org/html/1512.08735v2), Theorem 2.1, together with Theorem 1.1: a positive-definite measure with uniformly discrete support and discrete closed Fourier support has a finite translated and modulated lattice-comb representation. Positive-definite here concerns positivity of the Fourier transform; positivity of the original atomic coefficients alone is not this condition.
* [Olevskii–Ulanovskii, arXiv:2009.12810v1, 27 September 2020](https://arxiv.org/html/2009.12810v1), Theorem 1 and Remark 1: one-dimensional Fourier quasicrystals with positive integer masses arise from real zeros of an exponential polynomial. Their definition requires the measure, its atomic Fourier transform, and their total variations to be tempered. Proposition 1 derives a translation-uniform bound \(\mu((u,v))\leq C(1+v-u)\). Uniform separation is therefore not a necessary input to every integer-mass theorem; the tempered Fourier assumptions already do essential work.
* [Dudko–Favorov, arXiv:2510.11061v1, 13 October 2025](https://arxiv.org/html/2510.11061v1), §5, Theorem 6 and its following paragraph: the support multiset of a positive integer Fourier quasicrystal is a bounded displacement of a lattice and has polynomial ball counts with a surface-order discrepancy. This newer statement retains the tempered-measure definition. It does not extend the class to Cardy-growing counting measures.
* [Kurasov–Sarnak, arXiv:2004.05678v1, 12 April 2020](https://arxiv.org/html/2004.05678v1), §3: positive unit-mass aperiodic examples show that integer masses do not by themselves imply an ordinary periodic comb. Their Fourier-side coefficients are not a substitute for a positive self-Fourier torus spectrum.

For the unweighted primary measures considered here, temperedness is false, not merely unproved. Local finiteness also does not mean uniform discreteness. For example, the spin-zero unit atoms at dimensions \(n\) and \(n+e^{-n^2}\), for integers \(n\) above any chosen threshold, obey local finiteness and every thermal convergence condition while their separations approach zero. This example is not modular invariant; it demonstrates only that the spectrum's kinematic and integer conditions do not supply uniform separation. No transfer theorem establishing the needed Fourier hypotheses from full torus crossing was found.

## A counting certificate that does transfer

There is a valid way to use exact integrality without a Fourier-comb hypothesis. Let

$$
F_{\mathrm{vac}}+\sum_\alpha d_\alpha F_{\Delta_\alpha,J_\alpha}=0
\tag{17}
$$

be any exact convergent crossing-vector identity. Fix a finite interval \([u,v]\) and an integer spin \(s\), and put

$$
I(\Delta,J)=\mathbf1_{[u,v]}(\Delta)\mathbf1_{\{s\}}(J),
\qquad
K=\sum_\alpha d_\alpha I(\Delta_\alpha,J_\alpha)\in\mathbb Z_{\geq0}.
\tag{18}
$$

Suppose functionals obey, on every allowed dimension and spin,

$$
\alpha_LF_{\Delta,J}\geq-I(\Delta,J),
\qquad
\alpha_UF_{\Delta,J}\geq I(\Delta,J),
\tag{19}
$$

with justified action on the full sum. Applying them to (17) gives

$$
\boxed{
\alpha_LF_{\mathrm{vac}}\leq K
\leq-\alpha_UF_{\mathrm{vac}}.
}
\tag{20}
$$

If

$$
\max\!\left(0,\left\lceil\alpha_LF_{\mathrm{vac}}\right\rceil\right)
>
\left\lfloor-\alpha_UF_{\mathrm{vac}}\right\rfloor,
\tag{21}
$$

the complete integer spectrum is excluded. This is the interval-count mechanism of [Fitzpatrick–Li, arXiv:2308.08725v1, 17 August 2023, (2.18)–(2.22)](https://arxiv.org/html/2308.08725v1#S2.SS3), written with an interval indicator to avoid reversed Heaviside arguments in the v1 display. Unlike (4), this mechanism detects the integer lattice of allowed counts rather than only the unit lower bound on a weight.

The implication (19)–(21) applies to the full class if its hypotheses are certified globally. The remaining work would be to construct such functionals uniformly at large \(c\), with a count interval containing no integer under the fixed violating-gap assumption. A finite spin or dimension grid does not certify (19). Leading exponential asymptotics alone generally do not locate a count to absolute accuracy below one.

## Direct interval transform and its physical tail

The following test concerns a concrete attempt to obtain an integer count from the exact thermal character transform. It does not exclude arbitrary globally certified crossing functionals. The all-spin count is already a legitimate integer count: a bounded dimension window contains only finitely many primary pairs, and the physical condition \(|J|<\Delta\) automatically bounds their spins.

Put \(a=(c-1)/12\), \(E=\Delta-a\), and

$$
k_y(E)=\sqrt y\,e^{-2\pi yE}.
$$

For every \(y>0\) and \(E'>0\), the elementary Laplace–Bessel integral gives the exact single-character identity

$$
k_{1/y}(E')
=\int_0^\infty 2\pi J_0(4\pi\sqrt{EE'})\,k_y(E)\,dE.
\tag{22}
$$

Indeed, \(\int_0^\infty e^{-sE}J_0(2\sqrt{bE})\,dE=s^{-1}e^{-b/s}\), with \(s=2\pi y\) and \(b=4\pi^2E'\). Analytic continuation also gives the identity at each fixed negative \(E'\). Equation (22) is an identity for one character; applying its transpose to the complete spectral measure requires a separate convergence argument.

Fix \(0<u<v\). The transformed indicator of the shifted-energy interval is

$$
\begin{aligned}
H_{u,v}(E')
&=\int_u^v2\pi J_0(4\pi\sqrt{EE'})\,dE\\
&=\frac{\sqrt v\,J_1(4\pi\sqrt{vE'})
-\sqrt u\,J_1(4\pi\sqrt{uE'})}{\sqrt{E'}}.
\end{aligned}
\tag{23}
$$

This is an entire function of \(E'\), with the value at zero given by continuity. For positive \(E'\) tending to infinity,

$$
H_{u,v}(E')
=\frac{E'^{-3/4}}{\pi\sqrt2}
\left[
v^{1/4}\cos(4\pi\sqrt{vE'}-3\pi/4)
-u^{1/4}\cos(4\pi\sqrt{uE'}-3\pi/4)
\right]
+O_{u,v}(E'^{-5/4}).
\tag{24}
$$

At

$$
E_{n,+}=\frac{(8n+3)^2}{256v},\qquad
E_{n,-}=\frac{(8n+7)^2}{256v},
\tag{25}
$$

the first cosine is respectively \(+1\) and \(-1\). Its amplitude exceeds that of the second cosine by the fixed positive number \(v^{1/4}-u^{1/4}\). Consequently \(H_{u,v}(E_{n,+})>0\) and \(H_{u,v}(E_{n,-})<0\) for every sufficiently large \(n\). Both sequences consist of allowed physical labels by taking \(J=0\) and \(h=\bar h=(a+E_{n,\pm})/2\). Thus the direct interval transform has neither eventual sign on the complete physical primary tail. This conclusion does not use a dimension or spin grid.

The obstruction is stronger than a missing absolute-convergence estimate. For each fixed \(c>1\) and \(Z\in\mathcal T_c\), the all-spin primary result of [Mukhametzhanov–Pal, arXiv:2003.14316v3, 22 May 2020, Section 7, (116)–(128)](https://arxiv.org/html/2003.14316v3#S7) supplies, after weakening the asymptotic constant, constants \(C_c>0\) and a spectrum-dependent onset \(D_{c,Z}\) such that

$$
\sum_{|\Delta_\alpha-D|\leq1}d_\alpha
\geq C_c D^{-1/4}\exp(4\pi\sqrt{aD}),
\qquad D\geq D_{c,Z}.
\tag{26}
$$

The source applies thermal positivity and exact modular crossing to the primary partition function with its vacuum null subtraction. Its all-spin conclusion requires no parity, positive uniform twist gap, or OPE assumption. Here the limit is \(D\to\infty\) at one fixed \(c\); no uniform onset in central charge is claimed or needed.

For \(E'\) in any fixed-width window about \(E_{n,\pm}\), the phase variation in (24) is \(O(E_{n,\pm}^{-1/2})\). Thus there is \(\kappa_{u,v}>0\) such that, for all sufficiently large \(n\),

$$
\pm H_{u,v}(E')\geq\kappa_{u,v}E_{n,\pm}^{-3/4},
\qquad |E'-E_{n,\pm}|\leq2.
\tag{27}
$$

Apply (26) at the physical center \(D=E_{n,\pm}+a\). The signed contribution of the central window of width two is at least

$$
C_{c,u,v} E_{n,\pm}^{-1}
\exp(4\pi\sqrt{aE_{n,\pm}})
\longrightarrow\infty.
\tag{28}
$$

Consecutive centers of either sequence eventually have disjoint windows. It follows that, on every actual spectrum in \(\mathcal T_c\), both sums

$$
\sum_\alpha d_\alpha\max(H_{u,v}(E_\alpha),0),
\qquad
\sum_\alpha d_\alpha\max(-H_{u,v}(E_\alpha),0)
\tag{29}
$$

diverge. Even ordering by increasing dimension does not give a convergent signed sum. To see this without any endpoint convention, let \(S(T)=\sum_{E_\alpha\leq T}d_\alpha H_{u,v}(E_\alpha)\), which is finite at each \(T\) by local finiteness. The difference \(S(E_{n,\pm}+2)-S(E_{n,\pm}-2)\) has one sign on its entire half-open window and contains the closed central window used in (28). Its magnitude tends to infinity, so the cutoff sums fail the Cauchy condition.

The exact vacuum does supply a positive formal count signal. For \(a>2\), all three vacuum numerator energies lie below \([u,v]\), and the transformed vacuum action is

$$
\begin{aligned}
Q_{a;u,v}
&=H_{u,v}(-a)-2H_{u,v}(1-a)+H_{u,v}(2-a)\\
&=\int_u^v2\pi\left[
I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})
+I_0(4\pi\sqrt{(a-2)E})
\right]dE
>0.
\end{aligned}
\tag{30}
$$

This keeps the full \((1-q)(1-\bar q)\) null factor; the two level-one terms have total thermal coefficient \(-2\), irrespective of parity of the spectrum. Positivity follows from \(I_0(4\pi\sqrt{AE})=\sum_{k\geq0}(4\pi^2AE)^k/(k!)^2\): the second backward difference in \(A\) kills \(k=0,1\) and is strictly positive for every \(k\geq2\) when \(a>2\).

For each fixed \(a>2,u>0\), this positive density allows a unique \(v>u\) with \(Q_{a;u,v}=1/2\). If \(c\to\infty\) and \(u=\eta c\), with fixed \(\eta>0\), this choice satisfies

$$
\log(v-u)
=-4\pi\sqrt{\eta/12}\,c+o(c).
\tag{31}
$$

To verify (31), the standard positive-real \(I_0\) asymptotic makes the density in (30), uniformly for \(E\in[u,u+1]\), have logarithm \(4\pi\sqrt{\eta/12}\,c+o(c)\). The ratios of its three Bessel terms tend to \(1,e^{-2\pi\sqrt{12\eta}},e^{-4\pi\sqrt{12\eta}}\); their combined leading factor is strictly positive. The integral over this unit interval eventually exceeds \(1/2\), so the selected \(v\) lies inside it, and the upper and lower density bounds prove the displayed width rate. The Bessel asymptotics used in (24) and here were checked in [DLMF 10.17.2–3](https://dlmf.nist.gov/10.17) and [10.40.1](https://dlmf.nist.gov/10.40), version 1.2.7, accessed 12 September 2026.

Thus even an exactly tuned sub-unit vacuum signal is available. It does not become an interval-count certificate: at each fixed \(c\), the same indicator has both tail signs and both divergences (29), however small \(v-u\) is. The onset in (25)–(29) may depend on this small width, which is harmless because the physical tail is unbounded. No equality between the finite integer count and the formal vacuum signal plus the divergent transformed primary series has been asserted.

In particular, a regulated transform must establish a different, convergent crossing action, its pointwise primary inequalities on every spin and dimension, and an error below the distance to the nearest integer before it can use such a signal. The direct transform (23), by itself, supplies none of these. This test closes that concrete half-unit count proposal, while leaving the general globally certified interval-count mechanism (19)–(21) open.

The single-character normalization, Bessel asymptotic sign sequence, and the implication from (26) to both divergences and cutoff nonconvergence were independently checked. The source version and applicability of its all-spin primary count were separately audited by the lead investigator on 12 September 2026.

## Recent integer optimization

The current primary version of [Benjamin–Fitzpatrick–Li–Thaler, arXiv:2604.01275v3, 2 August 2026](https://arxiv.org/html/2604.01275v3), was published as [JHEP09(2026)029 on 2 September 2026](https://doi.org/10.1007/JHEP09(2026)029). It implements integer weights through repeated unit-mass atoms, optimizes finite spectra and modular residuals, and studies small central charges. Section 2.1 additionally assumes parity and a positive infimum twist. The model-tail estimate (71) is not a uniform bound on every admissible tail. The paper leaves definitive exclusion and persistence with increasing cutoff unresolved. These are useful diagnostics, but they supply neither (19) for the full class nor an unbounded-\(c\) theorem.

A related warning comes from [Kaidi–Perlmutter, arXiv:2008.02190v3, 23 October 2020](https://arxiv.org/html/2008.02190v3). Theorem 5.1 excludes a nonzero cuspidal modular function with discrete, integral, nonnegative coefficients; the nonnegative-coefficient argument does not need integrality. It cannot be applied to a vacuum-subtracted torus remainder: subtracting the bare vacuum breaks modularity, while a modular completion introduces signed coefficients. Claim 6.2 is a spectral-uniqueness statement with a qualification about fine tuning, not an unconditional state-existence bound below \((c-1)/12\).

## Verification and remaining question

An independent checker accepted the complete-spectrum expansion (4), the plateau limit, the rate (9), and the non-temperedness and thermal-weighting arguments. The counting-certificate signs in (19)–(20) were independently verified against the primary source. The Gaussian variant follows from the displayed elementary Fourier transform. The coherent-peak limitation (9a)–(9d) was independently proposed by the root investigator and checked through convexity and the phase-difference bound above.

The continuation's complex-time proof received independent review of the exact diagonal action, eta multiplier, vacuum cancellation, height product and uniform envelope bound. The lead read the complete derivation and independently checked the reciprocal-height argument, including matrix entries and times growing without restriction, and the distinction between the envelope and the actual average. Spin Parseval gives only the stated polynomial actual upper estimate.

The direct interval proof received separate checks of its Bessel normalization, exact sign sequences, full vacuum action and the applicability of the fixed-charge primary window theorem. The lead and synthesis reviewer verified both actual spectral divergences and the failure of energy-cutoff convergence. The count onset remains spectrum-dependent. The lead supplied the uniform density estimate establishing the narrow half-unit window's width rate; no large-central-charge count theorem or numerical grid is used.

The remaining possibilities are a cancellation estimate on the actual quadratic average strong enough to contradict (5), or a different globally valid interval-count certificate satisfying (21). Optimizing the exact modular transform followed by primary absolute values gives no exponential suppression at long times, and the direct interval transform does not define the required positive convergent action, even with an exactly tuned vacuum signal. The inspected Fourier classifications cannot repair these steps through the unweighted Virasoro counting measure. Neither the published integer calculations nor these tests supply the missing large-\(c\) certificate.
