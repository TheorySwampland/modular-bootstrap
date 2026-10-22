# Full-window cancellation forces stronger edge regularity

The full coupled-window condition does not permit a finite-Hilbert band response to fill a negative nonzero-spin edge trace. This obstruction uses the actual complete window, including its compact and entire components. It assumes neither separate channel vanishing nor a canonical bound on the removal.

Precisely, a parity-even ordinary response with finite band Hilbert norm, a positive ordinary energy gap, and zero pairing with every full tilted window must have an ordinary energy density in \(L^2\) near each nonzero edge. A positive fill of a negative initializer trace has density at least a constant times \((E-|J|)^{-1/2}\), violating that condition.

The conclusion is conditional on a negative trace of the actual initializer. A modular repair with nonzero band-window moments remains possible: its exterior must carry a specific compensating tilt singularity. The [actual spin-edge note](actual-spin-edge.md) gives the earlier fixed anchor's trace formula; a changed anchor requires its own trace calculation.

The [entry](../ENTRY.md) was reread in full. The normalization is from [angular window moment](angular-window-moment.md), and the full endpoint coupling is from [actual spin edge](actual-spin-edge.md), equation (12). The new argument examines an interior tilt where one row enters the compact window.

## Hilbert response and coupled identity

Fix \(C>0\), a positive ordinary gap \(g>0\), and \(n=32\), \(\lambda=4\pi\), \(q=n+3/2\). Let a real, parity-even, ordinary response \(y\) be supported in \(\Omega_C\). Write

$$
dy_J(E)=Y_J(E)\,d\omega_J(E)=f_J(E)\,dE,
\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}},
\tag{1}
$$

and assume \(Y\in L^2(d\omega)\), with \(Y=0\) for \(E<g\). There are finitely many rows, \(|J|<2C\), and bounded energies. The reference volume above \(g\) is finite. Hence every \(f_J\) is \(L^1(dE)\). Away from its physical edge it is also ordinary \(L^2\), including up to the outer shaped boundary.

Set

$$
\begin{aligned}
u&=\tanh\theta,& B(u)&=C\sqrt{1-u^2},\\
E_J(u)&=C(1-u^2)-uJ,&
v_u(E,J)&=C(E_J(u)-E).
\end{aligned}
\tag{2}
$$

Define
\[
\begin{aligned}
H_y(u)&=\sum_J\int\mathbf1_{v_u\ge0}
v_u^{n/2}I_n(\lambda\sqrt{v_u})\,dy_J,\\
D_y(u)&=\sum_J\int F_{n+1}(v_u)\,dy_J,
\qquad F_{n+1}(v)=v^{-(n+1)/2}I_{n+1}(\lambda\sqrt v).
\end{aligned}
\]
Finite total variation and compact band closure make \(D_y\) entire. The exact full-window condition is

$$
\int V_\theta\,dy=0\ \text{for every finite real }\theta
\quad\Longleftrightarrow\quad
H_y(u)=B(u)^{2n+1}D_y(u),\qquad -1<u<1.
\tag{3}
$$

The right side is real analytic at every interior tilt. Neither component is assumed to vanish separately.

## Differentiating the compact component

Extend \(f_J\) by zero outside its physical band interval, and put

$$
k_C(t)=\mathbf1_{t\ge0}(Ct)^{n/2}I_n(\lambda\sqrt{Ct}),
\qquad
F_J(s)=\int k_C(s-E)f_J(E)\,dE.
\tag{4}
$$

Then \(H_y(u)=\sum_JF_J(E_J(u))\). The series begins with
\[
k_C(t)=\frac{(\lambda C/2)^n}{n!}\,t_+^n+O(t_+^{n+1}),
\]
so, distributionally,

$$
k_C^{(n+1)}=A_C\delta_0+L_C,
\qquad A_C=(\lambda C/2)^n>0,
\tag{5}
$$

where \(L_C\) is locally bounded. Every lower derivative of \(k_C\) is locally bounded too. Since \(f_J\in L^1\), all \(F_J^{(k)}\), \(0\le k\le n\), are bounded on the relevant compact intervals, while \(F_J^{(n+1)}=A_Cf_J+\text{bounded}\). The composition rule gives

$$
H_y^{(n+1)}(u)
=A_C\sum_J(E_J'(u))^{n+1}f_J(E_J(u))+B_y(u),
\tag{6}
$$

with \(B_y\) locally bounded. This holds distributionally and almost everywhere. It follows by approximating each row density in \(L^1\), applying the chain rule, and passing to the limit. The highest term is locally integrable; its derivative factor controls a stationary quadratic pullback.

If \(f_J\) is ordinary \(L^2\) near the image interval, its leading term in (6) is \(L^2\), even at \(E_J'=0\). On each monotone side,

$$
\int |E_J'(u)|^{2n+2}|f_J(E_J(u))|^2\,du
=\int |E_J'(u(E))|^{2n+1}|f_J(E)|^2\,dE
\le C_{C,J}\int |f_J(E)|^2\,dE.
\tag{7}
$$

All lower chain-rule terms are bounded. Thus an outer-boundary stationary point causes no uncontrolled term.

## One interior tilt isolates each edge

Fix \(j\in\mathbb Z\), \(0<j<2C\). The compact window on row \(J=-j\) first opens at

$$
u_j=\frac jC-1\in(-1,1),\qquad
E_{-j}(u)-j=(1-u)\bigl(C(1+u)-j\bigr),\qquad
E_{-j}'(u_j)=2C-j>0.
\tag{8}
$$

Choose a small interval immediately to the right of \(u_j\). Every other negative-spin row is either inactive or evaluated strictly inside its physical energy interval. The same holds for positive-spin rows, except possibly \(k=2C-j\) when that is an integer. That row's compact window closes at \(u_j\), so it is inactive on the chosen right interval. The scalar row is evaluated at strictly positive energy.

There are finitely many rows. The interval can therefore be chosen so that all other active rows stay away from their physical edges. Their terms in (6) are \(L^2\), by the Hilbert assumption and (7). Equation (3) makes the left side analytic, hence \(L^2\). The remaining row \(-j\) must also contribute an \(L^2\) term. Its derivative factor is nonzero, and the change of variable \(E=E_{-j}(u)\) proves

$$
\boxed{
f_{-j}\in L^2((j,j+\delta_j),dE)
\quad\text{for some }\delta_j>0.
}
\tag{9}
$$

The corresponding left interval proves the positive-spin case. Thus every nonzero edge has the stronger necessary regularity

$$
\boxed{
\int_{|J|}^{|J|+\delta_J}
\frac{|Y_J(E)|^2}{E^2-J^2}\,dE<\infty.
}
\tag{10}
$$

The original Hilbert norm has only a square-root denominator. Equation (10) is a consequence of full-window cancellation.

Without parity symmetry, the conclusion applies to the parity-even part of \(y\), which is all that \(V_\theta\) tests. An odd response can have invisible edge data. The initializer under consideration is parity even, and symmetrizing a positivity repair preserves positivity, its gap, and its Hilbert bound.

## Consequence for an actual negative trace

Suppose the actual initializer, with whichever anchor has been fixed, has
\[
r_{{\rm init},\pm j}(j+x)=T_j+O(x),\qquad T_j<0.
\]
To make the final measure nonnegative, the correcting numerator must satisfy \(Y_{\pm j}(j+x)\ge-T_j/2>0\) for sufficiently small \(x>0\), up to null sets. Its parity-even part then has ordinary density at least \(c_jx^{-1/2}\), contradicting (9). Hence

$$
\boxed{
\begin{gathered}
\text{A negative actual nonzero-spin edge trace cannot be filled}\\
\text{by a finite-Hilbert band response with all full-window moments zero.}
\end{gathered}
}
\tag{11}
$$

No sign or size restriction on the correction elsewhere was used. Removal from other actual positive edge traces does not avoid this obstruction: their distinct interior turn-on tilts isolate them separately.

At fixed \(C\), the actual band operator is bounded and strictly coercive. A finite-energy Hilbert lift therefore has a band response in the space above. Changing the inverse or using a complete threshold anchor cannot evade (11) while retaining zero band-window moments. This does not establish a negative trace for either the old or minimum-energy-anchor initializer.

## Required exterior tilt singularity

Suppose the parity-even response has the stronger edge expansion
\[
Y_{-j}(j+x)=t_{-j}+O(x^\alpha),\qquad \alpha>0.
\]
Set \(d_j=2C-j\) and \(\mathcal F_y=H_y-B^{2n+1}D_y\). Equation (6) gives, to the right of \(u_j\),

$$
\mathcal F_y^{(n+1)}(u)
=c_j(u-u_j)^{-1/2}+g_j(u),\quad g_j\in L^2,
\qquad
c_j=\frac{(\lambda C/2)^n t_{-j}d_j^{n+1/2}}{\sqrt{2j}}.
\tag{12}
$$

Consequently,
\[
\int_{u_j+\epsilon}^{u_j+\epsilon_0}
|\mathcal F_y^{(n+1)}(u)|^2\,du
=c_j^2\log(1/\epsilon)+o(\log(1/\epsilon)).
\]
For the actual normalized band pairing, multiply \(c_j\) by
\[
\frac{B_j^{-n}}{I_n(\lambda B_j)-I_{n+1}(\lambda B_j)},
\qquad B_j=\sqrt{j(2C-j)}.
\]
Lower derivatives of this analytic normalization contribute only \(L^2\) terms.

An exactly modular completion that fills this trace must thus have a nonzero exterior window pairing carrying the opposite singularity. The scalar threshold contributes a constant window value and cannot supply this derivative. This identifies the required exterior coupling; it is not an inverse-energy lower bound. An exterior response may have finite physical energy while lacking this high tilt regularity, so no contradiction with unrestricted modular completion is asserted.
