# Physical source on the trace quotient

The physical crossing space admits an all-angular sampling theorem after taking the quotient by functions whose traces vanish on every integer-spin row. The key input is the canonical modular completion of an uncensored seed. Differentiating its physical crossing identity removes both the continued arithmetic constant and the scalar threshold coefficient. The resulting reproducer controls the first two energy derivatives uniformly over every spin and every physical derivative order.

Combined with an exponential mesh on all sufficiently high rows, this gives a finite sampling constant for the actual cumulative-rounding source, with no angular cutoff. The [uniform row theorem](uniform-row.md) supplies the required mesh and movement weights for the positive part of every fixed positive-width Lorentz boost of any admissible real input. Aggregating many quantiles in each small cell handles the arbitrarily small movement slack near the spin edge.

This proves a finite-energy **linear** source representation on the complete physical crossing space. Normalizing the usable weights in each cell also gives a local nonlinear correction theorem on that complete space. Its radius is positive but not effective, and the actual defect has not been shown to lie inside it. The argument does not restore the canonical vacuum changed by the boost. The positive smoothing's gap loss can be made arbitrarily small, but its onset threshold and the frame constant are not controlled uniformly as the boost width tends to zero.

The [entry](../ENTRY.md) was read in full. The only completion input below is the canonical kernel and spectral identity in [the supplied local-repair section](../input/paper/sections/03-local-repair.tex), equations `canonical-spectral-measure`, `completion-threshold`, and `repair-Q-kernel`. The argument does not use an extension of an arbitrary growing measure to a Fourier distribution.

## Physical trace and norm

Let \(\mathcal F_{\mathrm{phys}}\) be the finite linear span of the spectral functions obtained from Taylor derivatives at \(\tau=i\) of the exact \(S\)-crossing difference of

$$
\sqrt y\,e^{-2\pi yE+2\pi ixJ}.
\tag{1}
$$

Real and imaginary parts may be treated separately. Every \(f\in\mathcal F_{\mathrm{phys}}\) has the form \(e^{-2\pi E}\) times a polynomial in \(E,J\). Every modular spectral measure with absolute thermal convergence annihilates \(f\), including the signed completed seeds used below.

Write \(j=|J|\), \(g_J(E)=\partial_E f(E,J)\), and define

$$
B(f)=\sum_{J\in\mathbb Z}
\int_j^\infty (1+E)^8|g_J(E)|^2\,dE.
\tag{2}
$$

This is a seminorm on physical functions and a norm on their energy-derivative traces. Its null space is exactly the physical trace-null space:

$$
B(f)=0
\quad\Longleftrightarrow\quad
f(E,J)=0
\quad(E\ge |J|,\ J\in\mathbb Z).
\tag{3}
$$

Indeed, a zero derivative trace is constant on each row, and the Gaussian decay makes this constant zero. Thus the nonzero ambient Fourier functions with identically zero integer-spin traces in [spinning innovation](spinning-innovation.md) have already been removed.

The row function is recovered by

$$
f(E,J)=-\int_E^\infty g_J(t)\,dt,
\qquad
|f(E,J)|\le
\frac{\sqrt{B(f)}}{\sqrt7(1+E)^{7/2}}.
\tag{4}
$$

For \(q=1,2\), put

$$
M_q(f)=
\sum_J\int_j^\infty
\frac{E^q|f(E,J)|}{\sqrt{E^2-j^2}}\,dE.
\tag{5}
$$

At \(j=0\), the measure in (5) is \(dE/E\). Fubini and (4) in integral form give

$$
M_1(f)\le\sum_J\int_j^\infty t|g_J(t)|\,dt,
\qquad
M_2(f)\le\sum_J\int_j^\infty t^2|g_J(t)|\,dt.
\tag{6}
$$

For the first inequality, the inner integral is
\(\int_j^t E(E^2-j^2)^{-1/2}\,dE=\sqrt{t^2-j^2}\le t\).
For the second, bound \(E^2\le tE\) in that same integral. Since there are at most \(2t+1\) integer rows at energy \(t\), Cauchy–Schwarz yields the explicit bounds

$$
\boxed{
M_1(f)\le\sqrt{\frac{B(f)}{42}},
\qquad
M_2(f)\le\sqrt{\frac{2B(f)}{35}}.
}
\tag{7}
$$

The elementary integrals used here are

$$
\int_0^\infty\frac{(2t+1)t^2}{(1+t)^8}\,dt=\frac1{42},
\qquad
\int_0^\infty\frac{(2t+1)t^4}{(1+t)^8}\,dt=\frac2{35}.
\tag{8}
$$

## Differentiated modular reproducer

For an input seed \((E',J')\), \(E'\ge |J'|\), \(E'>0\), the supplied canonical completion has spectral measure

$$
\delta_{(E',J')}
+\sum_J Q_{J,J'}(E,E')\,d\omega_J(E)
+c_{J'}\delta_{(0,0)},
\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}},
\tag{9}
$$

where \(c_0=-1\), \(c_{J'}=2d(|J'|)\) for \(J'\ne0\), and \(c_{J'}\) is independent of \(E'\). Its physical crossing identity is

$$
f(E',J')
+\sum_J\int_j^\infty
Q_{J,J'}(E,E')f(E,J)\,d\omega_J(E)
+c_{J'}f(0,0)=0.
\tag{10}
$$

Use the canonical kernel \(Q\), rather than the rank-one-modified inversion kernel \(R\). The latter adds an input-energy-dependent scalar term.

The energy-dependent part of \(Q\) is

$$
2\sum_{m=1}^\infty\frac{S(J,J';m)}m
\left[
\cos\!\left(\frac{2\pi}{m}\sqrt{(E'+J')(E+J)}\right)
\cos\!\left(\frac{2\pi}{m}\sqrt{(E'-J')(E-J)}\right)-1
\right].
\tag{11}
$$

Its remaining continued arithmetic term is independent of \(E'\). The elementary estimate \(|S(J,J';m)|\le m\) suffices after differentiation.

For \(C_A(x)=\cos(A\sqrt x)\), \(x\ge0\), the entire interpretation at zero gives

$$
|C_A'(x)|\le\frac{A^2}{2},
\qquad
|C_A''(x)|\le\frac{A^4}{12}.
\tag{12}
$$

For example, \(C_A'=-(A^2/2)\operatorname{sinc}(A\sqrt x)\); the second bound follows by differentiating the integral representation of this sinc. With
\(A=(2\pi/m)\sqrt{E+J}\) and \(D=(2\pi/m)\sqrt{E-J}\), the first derivative of the cosine product is at most \((A^2+D^2)/2\), and its second derivative is at most

$$
\frac{A^4+D^4}{12}+\frac{A^2D^2}{2}
\le\frac{(A^2+D^2)^2}{6}.
\tag{13}
$$

Consequently, uniformly over both physical input and output cones,

$$
\begin{aligned}
|\partial_{E'}Q_{J,J'}(E,E')|
&\le C_1 E,
&
C_1&=8\pi^2\zeta(2)=\frac{4\pi^4}{3},\\
|\partial_{E'}^2Q_{J,J'}(E,E')|
&\le C_2 E^2,
&
C_2&=\frac{64\pi^4}{3}\zeta(4)=\frac{32\pi^8}{135}.
\end{aligned}
\tag{14}
$$

The differentiated \(m\)-series converge absolutely. Equations (7) and (14) justify differentiating (10), including by limits at nonzero-spin edges and the scalar origin. This yields the exact reproducer

$$
\boxed{
\begin{aligned}
g_{J'}(E')
&=-\sum_J\int_j^\infty
\partial_{E'}Q_{J,J'}(E,E')f(E,J)\,d\omega_J(E),\\
g_{J'}'(E')
&=-\sum_J\int_j^\infty
\partial_{E'}^2Q_{J,J'}(E,E')f(E,J)\,d\omega_J(E).
\end{aligned}
}
\tag{15}
$$

Both the arithmetic constant and the threshold atom have disappeared. In particular,

$$
\boxed{
\sup_{J,E\ge j}|g_J(E)|
\le C_1\sqrt{\frac{B(f)}{42}},
\qquad
\sup_{J,E\ge j}|g_J'(E)|
\le C_2\sqrt{\frac{2B(f)}{35}}.
}
\tag{16}
$$

There is no dependence on an angular cutoff, a radial cutoff, or the charge. At the scalar origin these estimates also give uniform tightness, since the contribution of \(0\le E\le\varepsilon<1\) to (2) is \(O(\varepsilon B(f))\).

## All-row sampling theorem

Consider a locally finite collection of nodes \((x_i,J_i)\) in the physical cone, with positive weights \(a_i\). Set

$$
S_Q(f)=\sum_i a_i|g_{J_i}(x_i)|^2,
\tag{17}
$$

and assume this sum is finite for each \(f\in\mathcal F_{\mathrm{phys}}\). In the application, \(a_i=m_i s_i^2\), where \(m_i\) is the integer multiplicity and \(s_i\) is an allowed energy-movement scale.

Fix \(E_*\). For every integer \(J\), partition
\([\max(E_*,|J|),\infty)\) into finite half-open intervals \(I\), of widths \(h_I\), and assign each node to at most one interval. Define

$$
W_I=\int_I(1+E)^8\,dE,
\qquad
A_I=\sum_{i:\,(x_i,J_i)\in I\times\{J\}}a_i.
\tag{18}
$$

**Theorem 1.** Suppose there are constants \(\lambda>0\), \(C<\infty\), and \(c>\sqrt2\,\pi\) such that every partition interval satisfies

$$
A_I\ge\lambda W_I,
\qquad
h_I\le C e^{-c\sqrt{\inf I}},
\qquad
h_I\le1.
\tag{19}
$$

Then there is a finite \(K_Q\), independent of all physical derivative orders, such that

$$
\boxed{B(f)\le K_Q S_Q(f)
\qquad(f\in\mathcal F_{\mathrm{phys}}).}
\tag{20}
$$

Only the sufficiently high part of the node set is needed. Changing or removing finitely many lower nodes does not invalidate the conclusion. No numerical upper bound on \(K_Q\) is claimed.

### Tail control

For \(E,x_i\in I\), equation (16) gives

$$
|g_J(E)|^2
\le2|g_J(x_i)|^2
+2h_I^2 C_2^2\frac{2B(f)}{35}.
\tag{21}
$$

Average this over the node weights in \(I\), then integrate with weight \((1+E)^8\):

$$
\int_I(1+E)^8|g_J(E)|^2\,dE
\le\frac{2}{\lambda}\sum_{i\in I}a_i|g_J(x_i)|^2
+C_3 h_I^2W_I B(f).
\tag{22}
$$

The mesh bound and the count of rows imply

$$
\sum_{\inf I\ge L}h_I^2W_I
\le P(L)e^{-2c\sqrt L},
\tag{23}
$$

for a fixed polynomial \(P\), after increasing its constant. One can see this by comparing the sum with
\(\int_L^\infty(2E+1)(1+E)^8e^{-2c\sqrt E}\,dE\); the variation of \(\sqrt E\) within a cell of width at most one is harmless.

Writing \(B_{\ge L}\) for the restriction of (2) to \(E\ge L\), all cells meeting \(E\ge L+1\) have lower endpoint at least \(L\). Hence

$$
B_{\ge L+1}(f)
\le\frac{2}{\lambda}S_Q(f)
+C_4P(L)e^{-2c\sqrt L}B(f).
\tag{24}
$$

### Compactness on the quotient

If (20) fails, choose \(f_n\) with \(B(f_n)=1\) and \(S_Q(f_n)\to0\). The uniform bounds in (16) and Arzelà–Ascoli give a subsequence for which \(g_{n,J}\) converges uniformly on every compact interval of every fixed row. There are only finitely many rows below each energy cutoff. Equation (24), followed by \(L\to\infty\), gives strong convergence in the norm (2) to a trace \(g\) with \(B(g)=1\).

Define \(f(E,J)=-\int_E^\infty g_J(t)\,dt\). Equations (7) show that \(M_1(f_n-f)\) and \(M_2(f_n-f)\) tend to zero. Therefore (15) passes to the limit. In particular, \(g\) has the same reproducer and derivative bounds. At every node of positive weight,

$$
g_{J_i}(x_i)=0.
\tag{25}
$$

Passing to the limit in (24) gives

$$
B_{\ge L}(g)\le P_1(L)e^{-2c\sqrt L}.
\tag{26}
$$

No ambient Fourier closure is used in this passage. The closed object is the derivative trace norm and its explicit modular reproducer.

### Analytic uniqueness from the mesh

For each \(0<\rho<c\), (26), a decomposition into unit intervals of \(\sqrt E\), and weighted Cauchy–Schwarz imply

$$
\sum_J\int_j^\infty
E\,e^{\rho\sqrt E}|f(E,J)|\,d\omega_J(E)<\infty.
\tag{27}
$$

Indeed, Fubini bounds the left side by
\(\sum_J\int_j^\infty t e^{\rho\sqrt t}|g_J(t)|\,dt\).
An exponentially weighted version of (26), with exponent strictly between \(\rho\) and \(c\), makes this last integral finite. The same argument applies with \(E^2\) in place of \(E\).

Fix the input row \(J'\) and consider

$$
G_{J'}(z)=g_{J'}(z^2/2).
\tag{28}
$$

For any \(s<c/(2\pi\sqrt2)\), this function has a bounded holomorphic extension to a sufficiently far right half-strip

$$
\operatorname{Re}z>R_{J',s},
\qquad |\operatorname{Im}z|<s.
\tag{29}
$$

To prove the claim directly from (15), choose \(\rho<c\) and \(\epsilon>0\) such that \(2\pi\sqrt2(1+\epsilon)s<\rho\), and increase \(R_{J',s}\) until

$$
\left|\operatorname{Im}\sqrt{z^2/2\pm J'}\right|
\le\frac{(1+\epsilon)|\operatorname{Im}z|}{\sqrt2}
\tag{30}
$$

throughout (29). The cosine and sinc bounds in the complex plane give

$$
\left|
\partial_{E'}Q_{J,J'}(E,z^2/2)
\right|
\le C_1 E
\exp\!\left[2\pi\sqrt2(1+\epsilon)s\sqrt E\right].
\tag{31}
$$

Here \(\sqrt{E+J}+\sqrt{E-J}\le2\sqrt E\), and the \(m\)-series retains its summable \(m^{-2}\) factor. Equation (27) proves both boundedness and locally uniform holomorphic convergence.

Every cell in a fixed row contains a node because \(A_I>0\). Assigning cells half-open prevents a boundary node from being counted twice. The mesh condition implies that the distinct radii \(r_i=\sqrt{2x_i}\) on that row satisfy, for all sufficiently large \(R\),

$$
\#\{i:r_i\in[R,R+1]\}
\ge C_{J'}^{-1}R\,e^{cR/\sqrt2}.
\tag{32}
$$

All these radii are zeros of \(G_{J'}\). A nonzero bounded holomorphic function on the half-strip (29) must have real zeros satisfying

$$
\sum_i e^{-\pi r_i/(2s)}<\infty.
\tag{33}
$$

For completeness, \(w=\sinh(\pi(z-R_{J',s})/(2s))\) maps the half-strip conformally onto the right half-plane, and \((w-1)/(w+1)\) maps that half-plane to the unit disk. For large positive real \(z=r\), the distance of the disk image from the unit circle is comparable to \(e^{-\pi r/(2s)}\). Jensen's formula for a nonzero bounded disk function gives (33), after factoring out any zero at the disk center.

Choose

$$
\frac{\pi}{\sqrt2\,c}<s<
\frac{c}{2\pi\sqrt2}.
\tag{34}
$$

Such an \(s\) exists precisely because \(c^2>2\pi^2\). Equation (32) contradicts (33). Thus \(G_{J'}\) vanishes identically on (29), for every fixed integer \(J'\).

The same reproducer and (27) extend \(g_{J'}(E')\) holomorphically to a small complex neighborhood of each real \(E'>|J'|\): choose the neighborhood so that the imaginary parts of \(\sqrt{E'\pm J'}\) are sufficiently small. Analytic continuation therefore makes \(g_{J'}\) zero on the entire row interior, and continuity gives zero at its edge. This contradicts \(B(g)=1\) and proves Theorem 1.

The proof also permits different exponents: a tail bound \(B_{\ge L}\lesssim\operatorname{poly}(L)e^{-2c_{\rm tail}\sqrt L}\) and a distinct-node mesh exponent \(c_{\rm node}\) suffice when \(c_{\rm tail}c_{\rm node}>2\pi^2\).

## Actual cumulative-rounding source

Let \(\nu\) be a positive primary measure on the physical cone with gap at least \(g_*\ge0\) and finite thermal sums at every positive temperature. Define its global rowwise cumulative-floor integer measure \(Q_0\) by

$$
Q_{0,J}([0,E])=\lfloor \nu_J([0,E])\rfloor.
\tag{35}
$$

Put \(\sigma=Q_0-\nu\) and
\(H_J(E)=\sigma_J([0,E])\). Then \(-1<H_J(E)\le0\), and \(H_J(E)=0\) below \(\max(g_*,|J|)\). Stieltjes integration by parts, on the entire real line with each row measure extended by zero, gives

$$
\sigma(f)=-\sum_J\int_j^\infty H_J(E)g_J(E)\,dE.
\tag{36}
$$

This convention includes atoms on the spin edge or at the scalar origin; no additional endpoint term is dropped.

Cauchy–Schwarz gives the angular-order-independent estimate

$$
\boxed{
|\sigma(f)|^2\le C_H(g_*) B(f),
\qquad
C_H(g_*)=
\frac{1}{3(1+g_*)^6}
-\frac{1}{7(1+g_*)^7}.
}
\tag{37}
$$

The constant is simply
\(\int_{g_*}^\infty(2E+1)(1+E)^{-8}\,dE\).
It remains finite at zero gap.

If the node set and movement weights satisfy Theorem 1, then

$$
\boxed{
|\sigma(f)|^2
\le C_H(g_*)K_Q
\sum_i m_i s_i^2|\partial_E f(x_i,J_i)|^2
\quad(f\in\mathcal F_{\mathrm{phys}}).
}
\tag{38}
$$

If \(\nu\), together with its prescribed vacuum, is exactly modular, (38) bounds the actual physical crossing defect of \(Q_0\) with that same vacuum. It is not a bound for an unrelated residual. Any finite-total-variation modification \(\eta\) supported on the physical cone, including a finite initialization, satisfies by (4)

$$
|(\sigma+\eta)(f)|
\le
\left(\sqrt{C_H(g_*)}+\frac{\|\eta\|_{\mathrm{TV}}}{\sqrt7}\right)
\sqrt{B(f)}.
\tag{39}
$$

Thus finite lower-energy initialization preserves finiteness of the complete physical source norm when the high-energy mesh is retained.
Equation (39) does not cover a finite polar source at negative energy or outside the physical cone.

By Hilbert-space duality, (38) is equivalent to the existence of coefficients \(v_i\) such that

$$
\sigma(f)=\sum_i v_i\partial_E f(x_i,J_i),
\qquad
\sum_i\frac{|v_i|^2}{m_i s_i^2}
\le C_H(g_*)K_Q.
\tag{40}
$$

The series converges by Cauchy–Schwarz for every physical test. Interpreting \(v_i/m_i\) as a common linear displacement of the \(m_i\) units at a location gives finite squared scaled movement energy. Multiplicity changes the weight \(m_i s_i^2\); it does not create new sample locations. The mesh condition explicitly concerns distinct locations.

## Actual boosted node and edge weight

Now let \(\nu\) be the positive primary part of an admissible real spectrum at fixed \(a\ge4\), with positive shifted gap \(g>0\). Let \(w\) be an even continuous probability density supported on \([-T,T]\), positive in its interior, and let \(\nu_w\) be its positive Lorentz smoothing.

The [uniform row theorem](uniform-row.md), Theorem 2, proves that for every fixed

$$
T>0,
\tag{41}
$$

and every sufficiently small \(\epsilon>0\) there is one energy threshold, independent of \(J\), above which

$$
\rho_{w,J}(E)\ge e^{S\sqrt E},
\qquad
S=2\pi\sqrt{2a}\,e^T-\epsilon,
\qquad E>|J|.
\tag{42}
$$

This lower bound holds arbitrarily close to the spin edge. The boosted positive gap is at least \(g_w=e^{-2T}g\).

Take the cumulative-floor measure \(Q_w\) of \(\nu_w\). Its high-energy unit quantiles are distinct: the boosted measure is absolutely continuous there, with positive density. Assign each such node the movement scale

$$
s_i=\frac12\min\{1,x_i-g_w,x_i-|J_i|\}.
\tag{43}
$$

Choose

$$
\sqrt2\,\pi<c<\frac S2.
\tag{44}
$$

This interval is nonempty for \(a\ge4\) and every \(T>0\), after choosing \(\epsilon\) small. Above a common large threshold \(E_*>g_w+1\), partition each row from \(\max(E_*,|J|)\) by the recurrence

$$
I=[\ell,\ell+h),\qquad h=e^{-c\sqrt\ell}.
\tag{45}
$$

Use only nodes in the upper half of each cell when estimating \(A_I\). The cumulative-floor discrepancy on an interval is less than one in absolute value. Equation (42) therefore gives, uniformly over all these cells,

$$
\#\{i:J_i=J,\ x_i\in[\ell+h/2,\ell+h)\}
\ge\frac h2e^{S\sqrt\ell}-1
\ge\frac h4e^{S\sqrt\ell}
\tag{46}
$$

once \(E_*\) is large enough. Every selected node has
\(x_i-|J|\ge h/2\), \(x_i-g_w\ge1\), and \(h\le1\), hence \(s_i\ge h/4\). Consequently

$$
A_I=\sum_{i\in I}s_i^2
\ge\frac{h^3}{64}e^{S\sqrt\ell},
\qquad
W_I\le h(2+\ell)^8.
\tag{47}
$$

Thus

$$
\frac{A_I}{W_I}
\ge
\frac{e^{(S-2c)\sqrt\ell}}{64(2+\ell)^8}
\longrightarrow\infty
\tag{48}
$$

uniformly in the row, including the first cell at \(E=|J|\) for every high-spin row. Increasing \(E_*\) makes \(A_I\ge W_I\). This proves all assumptions of Theorem 1 with \(\lambda=1\). The sample sum is finite because \(s_i\le1/2\), the floor count is bounded by the positive boosted count, and all positive-temperature thermal sums converge.

The use of cells containing many quantiles is essential near the edge. An individual first quantile can have arbitrarily small \(s_i\), so a uniform comparison between its squared movement scale and an individual quantile-cell weight is not justified. Equation (48) supplies the correct aggregate comparison.

**Corollary 2.** For every admissible real input at fixed \(a\ge4\), every boost satisfying (41), and the actual cumulative-floor nodes of its boosted positive measure, there is a finite constant \(K_{\nu,w}\) such that

$$
\left|(Q_w-\nu_w)(f)\right|^2
\le K_{\nu,w}
\sum_i s_i^2|\partial_Ef(x_i,J_i)|^2
\tag{49}
$$

for every finite physical crossing test, with no angular or radial order cutoff. The same assertion holds after any finite modification of the lower spectrum, provided the high quantile nodes remain available.

The exact Lorentz transform applies to the entire signed numerator, so \(\nu_w\) is modular together with the transformed polar data. Accordingly, (49) bounds its actual rounding defect relative to those transformed polar data.

## Local simultaneous correction

The preceding frame can be made bounded above as well as below without violating any movement constraint. This gives a local nonlinear theorem for all physical equations at once.

Use the actual high-energy cells, for which \(A_I\ge W_I\), and replace each usable weight \(a_i=m_i s_i^2\) by

$$
\widetilde a_i=\frac{W_I}{A_I}a_i
\quad(i\in I).
\tag{50}
$$

Then \(\sum_{i\in I}\widetilde a_i=W_I\) and
\(\widetilde a_i\le m_i s_i^2\le m_i/4\). Theorem 1 still applies with \(\lambda=1\). Set

$$
L=C_2\sqrt{\frac2{35}},
\qquad
\mathcal M=\sum_I W_Ih_I^2<\infty.
\tag{51}
$$

The reverse version of (21), integrated over \(E\in I\) and averaged with the normalized weights, gives

$$
\sum_{i\in I}\widetilde a_i|g_J(x_i)|^2
\le2\int_I(1+E)^8|g_J(E)|^2\,dE
+2L^2W_Ih_I^2B(f).
\tag{52}
$$

Thus, for some finite \(K\),

$$
\frac1K B(f)
\le\sum_i\widetilde a_i|g_{J_i}(x_i)|^2
\le(2+2L^2\mathcal M)B(f).
\tag{53}
$$

Let \(\mathcal H\) be the real Hilbert completion of the physical trace quotient in norm \(\|f\|_{\mathcal H}=\sqrt{B(f)}\). Real and imaginary crossing equations are included in this real space. Equations (4), (7), and (15) show that row evaluations of \(f,g,g'\) extend continuously to \(\mathcal H\). In particular, its elements have twice continuously differentiable row representatives on the physical half-line.

The analysis operator

$$
T:\mathcal H\longrightarrow\ell^2,
\qquad
(Tf)_i=\sqrt{\widetilde a_i}\,g_{J_i}(x_i)
\tag{54}
$$

is bounded and bounded below. Its adjoint
\(T^*:\ell^2\to\mathcal H^*\) is therefore onto and has a bounded right inverse \(R\) with \(\|R\|\le\sqrt K\).

For \(u\in\ell^2\), move every unit at node \(i\) by the common displacement

$$
\delta_i(u)=\frac{\sqrt{\widetilde a_i}}{m_i}u_i.
\tag{55}
$$

If \(\|u\|_2\le1\), then
\(|\delta_i(u)|\le s_i/\sqrt{m_i}\le s_i\).
The segment of this motion remains above the required gap and inside the spin cone. Define the nonlinear spectral change by

$$
\mathcal A(u)(f)
=\sum_i m_i\left[
f(x_i+\delta_i(u),J_i)-f(x_i,J_i)
\right]
=T^*u(f)+\mathcal N(u)(f).
\tag{56}
$$

The linear series converges absolutely by the upper frame bound and Cauchy–Schwarz. Equation (16) bounds the Taylor remainder by

$$
\|\mathcal N(u)\|_{\mathcal H^*}
\le\frac L2\sum_i m_i|\delta_i(u)|^2
\le\frac L8\|u\|_2^2.
\tag{57}
$$

Likewise, for \(\|u\|_2,\|v\|_2\le1\),

$$
\|\mathcal N(u)-\mathcal N(v)\|_{\mathcal H^*}
\le\frac L8(\|u\|_2+\|v\|_2)\|u-v\|_2.
\tag{58}
$$

These estimates justify the infinite sum as a continuous \(\mathcal H^*\)-valued map, not merely as separate finite-order equations.

**Theorem 3.** Put

$$
r=\min\left\{\frac12,\frac1{L\sqrt K}\right\}.
\tag{59}
$$

Every prescribed correction \(b\in\mathcal H^*\) satisfying

$$
\|b\|_{\mathcal H^*}\le\frac{r}{2\sqrt K}
\tag{60}
$$

is realized by an actual integer-node motion with \(\|u\|_2\le r\), and \(\mathcal A(u)=b\) on every physical crossing equation.

Indeed, the map

$$
u\longmapsto R\bigl(b-\mathcal N(u)\bigr)
\tag{61}
$$

preserves the radius-\(r\) ball: its norm is at most
\(r/2+\sqrt K Lr^2/8\le5r/8\).
Its Lipschitz constant there is at most
\(\sqrt K Lr/4\le1/4\).
The contraction theorem gives a fixed point, and applying \(T^*\) proves (56) equals \(b\).

The moved spectrum retains positive integer multiplicities and the specified gap. Its cumulative count below \(X\) is bounded by the original count below \(X+1/2\), so every positive-temperature thermal sum remains finite. If \(b\) is minus the actual crossing defect with a fixed analytic polar datum, the resulting spectrum has all \(S\)-crossing Taylor coefficients zero at \(\tau=i\). Analytic uniqueness gives exact \(S\)-invariance, and integer spin gives \(T\)-invariance.

Thus the infinite nonlinear formulation is locally well posed. The unresolved quantitative condition is whether the actual source, including any necessary vacuum restoration, satisfies (60). For pure cumulative rounding, (37) supplies
\(\|b\|_{\mathcal H^*}\le\sqrt{C_H(g_w)}\), but the non-effective \(K\) prevents comparing this bound with the radius in (60).

## Remaining constructive step

The result is stronger than finite-rank invertibility or a source condition postulated for an unknown sequence. It proves the actual all-order source inequality on an explicit class of nodes obtained from the given real input, using a single trace-quotient norm and a single finite constant.

Two gaps remain before this can give a canonical-vacuum integral spectrum:

* The compactness argument supplies no useful upper bound on the frame constant. Theorem 3 proves nonlinear convergence for a positive neighborhood, but the actual defect has not been shown small enough to enter it.
* The boost changes the polar vacuum. A change of polar data is not covered by the physical-cone estimate (39); its defect must first belong to \(\mathcal H^*\) before Theorem 3 can apply. The companion [polar obstruction](polar-trace.md) proves that canonical restoration at \(A>ae^{2T}\) fails this membership condition for the boosted quantiles, even after every bounded-CDF or finite physical initialization. That restoration requires an infinite background change or a different correction space. The gap factor \(e^{-2T}\) approaches one as \(T\downarrow0\), but the density onset and frame constant are nonuniform in that limit. Canonical-vacuum restoration with the required functional and nonlinear control remains unproved.

The trace-null obstruction from unbounded angular degree is resolved at the level appropriate to the actual source: both source and sampling are evaluated on the same quotient, and the modular reproducer controls that quotient uniformly. The remaining issue is quantitative nonlinear construction and vacuum control.
