# One-sided sampling and analytic saturation

The actual atomic input obeys an all-angular one-sided sampling estimate against its positive boost. The estimate is homogeneous and uniform over the finite physical test family, but it is Hölder rather than linear:
\[
\boxed{
\int f_-\,d\nu
\le C
\left(\int |q_a||f|\,d\beta\right)^{1/2}
\left(\int Hf_-\,d\beta\right)^{1/2}.
}
\tag{1}
\]
Here \(q_a\beta\) is the accepted exact signed canonical representative, and \(H\) may be a strictly decaying envelope.

Consequently, failure of a common positive envelope forces an attained analytic saturation pattern. A normalized sequence of nearly nonnegative physical tests has a nonzero rowwise analytic limit that is nonnegative on the boosted support and vanishes at every original input level. The proof controls sampling on the singular input directly; it does not assume continuity of a vacuum evaluation at the boundary of a weighted function space.

This does not establish positive absolutely continuous feasibility. No argument below excludes the saturated analytic limit for every actual input, and the square root in (1) does not imply the linear capacity estimate. Gap or \(o(a)\) charge slack has not been shown to remove this remaining obstruction.

The [entry](../ENTRY.md) was reread in full. The signed representative and the capacity criterion are from [positive capacity](positive-capacity.md). The fixed-cutoff completion uses the accepted [local repair theorem](../input/paper/sections/03-local-repair.tex), including its direct threshold anchor. The `physical_cell` helper supplied the cleared-column estimate, analytic propagation argument, and independent-temperature cell count. The one-sided sampling estimate and saturation consequence were developed jointly in this batch. No independent review or numerical experiment was performed.

## Fixed input and envelope

Fix an admissible positive discrete real primary input \(\nu\) at \(a\ge100\), with shifted gap \(g>0\). Let
\[
\beta=\mathcal L_w\nu,\qquad
T_*=\operatorname*{ess\,sup}_w|t|>0,
\qquad
\Gamma=2\pi\sqrt a,
\tag{2}
\]
where \(w\) is an even smooth nonnegative compact boost density, positive near zero, satisfying the accepted actual-input inverse-measure theorem. Thus
\[
\operatorname{supp}\nu\subseteq\operatorname{supp}\beta.
\tag{3}
\]
For a physical point \(E\ge |J|\), write
\[
S(E,J)=\sqrt{E+J}+\sqrt{E-J}.
\tag{4}
\]
The signs of \(J\) cause no change in this expression.

Choose a boosted lower exponent \(\Gamma_b>\Gamma\) for which, above a fixed finite onset,
\[
r_{\beta,J}(E)\ge c e^{\Gamma_b S(E,J)}
\tag{5}
\]
uniformly in spin, in the \(d\omega_J=dE/\sqrt{E^2-J^2}\) numerator convention. Such an exponent is supplied by [positive capacity, equations (18)–(20)](positive-capacity.md): choose \(0<t_0<T_*\) sufficiently close to \(T_*\), and use \(\Gamma_b=\Gamma e^{t_0}\).

Fix
\[
0\le d<\Gamma_b-\Gamma,\qquad
H(E,J)=e^{-dS(E,J)},\qquad
\Gamma_H=\Gamma_b-d>\Gamma.
\tag{6}
\]
The choice \(d=0\) is the bounded-multiplier problem. Every \(d>0\) gives a uniformly decaying envelope. Its ordinary density satisfies
\[
\frac{d(H\beta)_J}{dE}
\ge c(1+E)^{-1}e^{\Gamma_H S(E,J)}
\tag{7}
\]
at sufficiently high energy. The edge singularity only improves this lower bound.

Use the exact signed representative
\[
\xi=q\beta,\qquad
\int f\,d\xi=b_a(f)=\int f\,d\nu
\tag{8}
\]
constructed in [positive capacity](positive-capacity.md), at the original charge. Here \(f\) ranges over the real span \(\mathcal V\) of all angular crossing kernels, modulo their identically zero combinations. The multiplier \(q\) is bounded, equals one on a sufficiently long initialized prefix, is eventually positive, and has compactly supported negative part. Its exponential tail bound and (6) give
\[
Q_H=\|q/H\|_{L^\infty(\beta)}<\infty.
\tag{9}
\]
Define the physical test norm
\[
\mathcal N(f)=\int |q||f|\,d\beta.
\tag{10}
\]
It is a norm on the dependency quotient: eventual positivity of \(\xi\) on every row and the finite-exponential-sum identity theorem imply that \(\mathcal N(f)=0\) only for the zero class.

All constants in this note depend on the fixed input, boost, signed construction, and envelope. No uniformity as \(a\to\infty\), \(T_*\downarrow0\), or \(d\uparrow\Gamma_b-\Gamma\) is asserted.

## Physical test control from a fixed exterior

The complete repair gives more than a bound on signed budgets. For every \(\gamma<\Gamma\), there are finite constants \(C_\gamma,p_\gamma,E_\gamma\), independent of the physical test and its family size, such that
\[
\boxed{
|f(E,J)|+|\partial_Ef(E,J)|
\le
C_\gamma\mathcal N(f)(1+E)^{p_\gamma}
e^{-\gamma S(E,J)}
}
\tag{11}
\]
for every physical \(E\ge E_\gamma\), uniformly in the integer spin, including the spin edge. On each fixed compact physical band bounded away from the scalar origin, the tests with \(\mathcal N(f)\le1\) form a normal family in the energy variable, row by row.

### Clearing a canonical point column at one fixed cutoff

Choose \(C\) above the compact negative part and the eventual positivity onset of \(\xi\). Its numerator has a uniform lower bound \(c e^{\sigma\sqrt E}\) on \(E>C\), for some \(\sigma>0\).

For a physical input point \(z=(E',J')\) with \(E'>C\), begin with the accepted corrected canonical completion of \(\delta_z\). Its spectrum is
\[
\delta_z+R_z\,d\omega+c_{J'}\delta_{(0,0)}.
\tag{12}
\]
Let
\[
\mu_z=[R_z\,d\omega]_{0<E\le C}.
\]
Subtract the complete repair \(\operatorname{Repair}_C[\mu_z]\) and \(c_{J'}\) times the unit-threshold modular anchor at \(C\). The resulting vacuum-free modular measure has spectrum
\[
\delta_z+K_z\,d\omega
\quad\hbox{on }E>C,
\tag{13}
\]
and zero low band and threshold. The direct density of the anchor is included in \(K_z\). Since every physical crossing test annihilates (13),
\[
f(E',J')=-\sum_J\int_{E>C}K_{z,J}(E)f(E,J)\,d\omega_J(E).
\tag{14}
\]

The accepted canonical kernel bound, fixed-cutoff inverse, and threshold-anchor estimate give
\[
|K_{z,J}(E)|
\le C_C\sqrt E\,\sqrt{E'}\log(2+E').
\tag{15}
\]
The bound \(c_{J'}=2d(|J'|)\le C\sqrt{E'}\) for nonzero spin, and \(c_0=-1\), is sufficient for the anchor term.

For an input point below \(C\), use \(\operatorname{Repair}_C[\delta_z]\) directly. Its prescribed low atom and complete exterior density give the analogous evaluation identity. In particular, all fixed compact physical evaluation norms are controlled by \(\mathcal N\).

### Derivatives and a uniform analytic radius

Differentiating the cosine-product kernel in its input energy removes the continued arithmetic constant. The even power-series or integral formula for a differentiated cosine gives, for \(k\ge1\),
\[
|\partial_{E'}^kQ_{J,J'}(E,E')|
\le
C\,\frac{k!L^k}{(2k)!}E^k,
\tag{16}
\]
uniformly in the physical input and output spins and energies. For the product, the factorial estimate follows from
\[
\sum_{\ell=0}^k
\frac1{(2\ell)!(2k-2\ell)!}
=\frac{2^{2k-1}}{(2k)!}.
\tag{17}
\]
The summation over denominators is bounded because \(k\ge1\). The scalar rank term is analytic with a fixed radius on \(E'>C>1\). Applying the fixed low-band inverse and threshold anchor to the differentiated columns preserves a bound of the form (16), plus \(C_C k!L_C^k\sqrt E\).

The positive exterior density of \(\xi\) gives
\[
\sum_J\int_{E>C}e^{\sigma'\sqrt E}|f(E,J)|\,d\omega_J(E)
\le C\mathcal N(f),
\qquad 0<\sigma'<\sigma.
\tag{18}
\]
Use
\[
E^k e^{-\sigma'\sqrt E}
\le (2k)!(\sigma')^{-2k}.
\tag{19}
\]
Differentiating (14) therefore proves
\[
|\partial_{E'}^kf(E',J')|
\le C\mathcal N(f)\,k!R^{-k},
\qquad k\ge1,\quad E'>C,
\tag{20}
\]
with one \(R>0\), independent of \(E'\), \(J'\), and the physical family. Equation (15) bounds the zeroth derivative by
\[
C\mathcal N(f)\sqrt{E'}\log(2+E').
\tag{21}
\]
The Taylor series consequently provides a uniform analytic radius at every high physical point, including an edge point. The cosine-of-square-root factors are entire in energy, so no spin-edge branch singularity is introduced. The fixed low-band evaluation identity gives local normality on lower compact bands. The scalar square-root term is kept on its analytic branch away from zero.

### Propagating the canonical tail rate back to the edge

Fix a small \(\delta>0\). On the interval
\[
I_{E,J}=[E+\delta,E+2\delta]
\tag{22}
\]
the energy is at least \(\delta\) above the spin edge. At sufficiently high energy this interval lies outside every exponentially shrinking edge replacement. The exact signed representative there equals the canonical reference plus polynomially bounded terms. Its ordinary density therefore obeys
\[
\rho_{\xi,J}(u)\ge
c_\delta(1+E)^{-p}
e^{\Gamma S(E,J)}
\qquad(u\in I_{E,J}).
\tag{23}
\]
Thus
\[
\int_{I_{E,J}}|f(u,J)|\,du
\le C_\delta\mathcal N(f)(1+E)^p
e^{-\Gamma S(E,J)}.
\tag{24}
\]

The following elementary analytic propagation makes the exponent loss arbitrarily small. Suppose \(h\) is holomorphic on \(|z|<R\), with \(|h|\le M\), and let \(I=[\delta,2\delta]\). A Taylor polynomial \(P_N\) and the usual polynomial evaluation bound outside \(I\) give
\[
|h(0)|
\le
K^N\delta^{-1}\int_I|h|
+CM(2K\delta/R)^N,
\tag{25}
\]
where \(K>1\) is absolute. One way to obtain the polynomial bound is to use a Legendre expansion on \(I\), followed by its estimate at the rescaled point \(-3\); the polynomial factors in \(N\) can be absorbed into \(K^N\).

For \(\delta<R/(4K)\), optimizing \(N\) proves
\[
|h(0)|
\le C
M^{1-\alpha}
\left(\delta^{-1}\int_I|h|\right)^\alpha,
\qquad
\alpha=
\frac{\log(R/(2K\delta))}{\log(R/(2\delta))}.
\tag{26}
\]
If the integral is comparable to or larger than \(M\delta\), the same estimate follows directly after adjusting the constant. In particular, \(\alpha\uparrow1\) as \(\delta\downarrow0\).

Apply (26) using (20)–(24). The analytic bound \(M\) is only polynomial in \(E\), so
\[
|f(E,J)|
\le C_\alpha\mathcal N(f)(1+E)^{p_\alpha}
e^{-\alpha\Gamma S(E,J)}.
\tag{27}
\]
To obtain the first derivative, use one-sided finite-difference interpolation at \(k\) nearby outward points. A local supremum \(m\) and a bound \(M_k\) on the \(k\)-th derivative give
\[
|f'(E,J)|
\le C_k\bigl(m^{1-1/k}M_k^{1/k}+m\bigr).
\tag{28}
\]
This follows by expanding at the interpolation points and choosing their spacing proportional to \((m/M_k)^{1/k}\), when that spacing is small. Equation (20) bounds \(M_k\), while (27) bounds \(m\). Choose \(\alpha\) close to one and then \(k\) large. This proves (11) for any \(\gamma<\Gamma\).

## Counting the actual input in one row

The actual input satisfies a uniform-in-cell counting bound at its own canonical exponential rate:
\[
\boxed{
\nu_J([E,E+1])
\le C_a(1+E)^p e^{\Gamma S(E,J)}.
}
\tag{29}
\]
The constant may depend on the fixed input through its finite thermal mass.

Indeed, put \(X=E+J\), \(Z=E-J\), and use independent positive temperatures
\[
\mathcal P(p,q)
=\int e^{-\pi p(E'+J')-\pi q(E'-J')}\,d\nu.
\]
The continued modular identity from [input reserve, equation (9)](input-reserve.md) and positivity give, for \(0<p,q\le1\),
\[
\mathcal P(p,q)
\le
(pq)^{-1/2}
\left[
\mathcal P(1,1)+e^{\pi a(p^{-1}+q^{-1})}
\right].
\tag{30}
\]
Here both inverse temperatures are at least one, and the subtracted hot vacuum is positive.

Choose
\[
p=\min\!\left(1,\sqrt{\frac a{X+1}}\right),
\qquad
q=\min\!\left(1,\sqrt{\frac a{Z+1}}\right).
\tag{31}
\]
Multiplying (30) by \(e^{\pi p(X+1)+\pi q(Z+1)}\) bounds the cell mass. When \(X+1\ge a\), the corresponding exponent is \(2\pi\sqrt{a(X+1)}\le\Gamma\sqrt X+\Gamma\); when \(X+1<a\), it is bounded by a constant depending on \(a\). The same argument applies to \(Z\), and the prefactor is polynomial. This proves (29), including cells at a spin edge. The number of relevant rows in an energy band of length one is \(O(1+E)\).

## The one-sided atomic sampling estimate

Choose
\[
\max(0,2\Gamma-\Gamma_H)<\gamma<\Gamma,
\qquad
\gamma_*=\frac{\Gamma_H+\gamma}{2}>\Gamma.
\tag{32}
\]
Let
\[
N=\mathcal N(f),\qquad
\varepsilon=\int Hf_-\,d\beta.
\]
The zero-norm case is trivial. For \(N>0\), (11) bounds both \(|f|\) and its first energy derivative on a fixed outward interval by
\[
D(E,J)=CN(1+E)^p e^{-\gamma S(E,J)}.
\tag{33}
\]
Monotonicity of \(S\) in energy absorbs the shift over that interval into the fixed polynomial and constant.

Suppose \(f(E,J)=-u<0\). Since \(u\le D(E,J)\), on an outward interval of length
\[
\ell=\frac{u}{2D(E,J)}\le\frac12
\tag{34}
\]
the function remains at most \(-u/2\). Using (7) on that interval yields
\[
\varepsilon
\ge
c(1+E)^{-1}e^{\Gamma_H S(E,J)}
\frac{u^2}{D(E,J)}.
\tag{35}
\]
Consequently, at every sufficiently high physical point,
\[
f_-(E,J)
\le
C\sqrt{N\varepsilon}\,
(1+E)^{p'}
e^{-\gamma_*S(E,J)}.
\tag{36}
\]
This argument is one-sided in energy and therefore also applies to an atom exactly at \(E=|J|\).

Integrate (36) against the original discrete input. Equation (29) and \(\gamma_*>\Gamma\) give a convergent sum over unit energy cells and all spin rows:
\[
\int_{E\ge E_0}f_-\,d\nu
\le C\sqrt{N\varepsilon}.
\tag{37}
\]

The remaining compact band contains finitely many input levels. At each such level \((E_i,J_i)\), the positivity of \(w\) near zero and its positive input mass give an ordinary-density lower bound for \(H\beta\) on a short outward interval from \(E_i\). At an edge the pushed density has an integrable inverse-square-root singularity, which again supplies a positive lower bound. The compact evaluation and derivative estimates bound \(|f|\) and \(|f'|\) there by a constant times \(N\). Applying the same negative-peak argument on that shorter interval gives
\[
f_-(E_i,J_i)\le C_i\sqrt{N\varepsilon}.
\tag{38}
\]
Summing the finitely many weighted values and combining with (37) proves (1).

In particular,
\[
b_a(f)=\int f\,d\nu
\ge -C\sqrt{\mathcal N(f)\int Hf_-\,d\beta}.
\tag{39}
\]
This is an all-family bound on nearly nonnegative tests, despite the singularity of \(\nu\). It does not give \(b_a(f)\ge-M\int Hf_-\,d\beta\) with one \(M\), which is the common-envelope requirement.

## Capacity failure forces analytic saturation

Let \(K\) be a compact annulus supporting \(q_-\). Suppose there is no finite \(M\) and no positive canonical measure
\[
\eta=h\beta,\qquad 0\le h\le MH.
\tag{40}
\]
Then there is a sequence \(f_n\in\mathcal V\) and a subsequence, still indexed by \(n\), with the following properties:
\[
\begin{aligned}
&\int_Kq_-f_{n,+}\,d\beta=1,
&&\int Hf_{n,-}\,d\beta\longrightarrow0,\\
&b_a(f_n)\longrightarrow0^-,
&&\int|f_n|\,d\nu\longrightarrow0,\\
&f_n\longrightarrow f
&&\text{locally analytically in each physical row}.
\end{aligned}
\tag{41}
\]
The limit obeys
\[
\boxed{
f\ge0\text{ on }\operatorname{supp}\beta,\qquad
\int_Kq_-f\,d\beta=1,\qquad
\int|f|\,d\nu=0.
}
\tag{42}
\]
It also inherits (11), with a fixed bound in place of \(\mathcal N(f)\), for every \(\gamma<\Gamma\).

To prove this, use failure of [positive capacity, equation (38)](positive-capacity.md) with constant \(n+Q_H\). Rescale its witness so that
\[
A_n=\int_Kq_-f_{n,+}\,d\beta=1.
\]
Writing
\[
B_n=\int q_+f_{n,+}\,d\beta,
\qquad
\varepsilon_n=\int Hf_{n,-}\,d\beta,
\]
the failure gives
\[
B_n+(n+Q_H)\varepsilon_n<1.
\tag{43}
\]
Since \(|\int qf_{n,-}\,d\beta|\le Q_H\varepsilon_n\),
\[
b_a(f_n)
=B_n-1-\int qf_{n,-}\,d\beta<0,
\tag{44}
\]
and
\[
\varepsilon_n\to0,\qquad
\mathcal N(f_n)
=A_n+B_n+\int|q|f_{n,-}\,d\beta
\le2+Q_H\varepsilon_n.
\tag{45}
\]
The new sampling estimate gives
\[
\nu(f_{n,-})\to0.
\]
Positivity of the original measure and (44) then imply
\[
0\le\nu(f_{n,+})
=b_a(f_n)+\nu(f_{n,-})
\le\nu(f_{n,-})\to0.
\tag{46}
\]
This proves the budget and actual-input conclusions in (41).

The normal-family bound gives a diagonal locally analytic subsequence over the countably many rows. A negative value of the limit at a point of \(\operatorname{supp}\beta\) would give a neighborhood with nonzero \(H\beta\) mass and a negative lower bound for \(f_n\), contradicting \(\varepsilon_n\to0\). Uniform convergence on the compact \(K\) preserves its normalization. Fatou's lemma applied to \(\nu|f_n|\), or convergence at each original atom, gives the last assertion in (42).

Thus the limit is nonzero in at least one of the finitely many rows meeting \(K\), yet vanishes at every actual input level in that row. The actual row support is unbounded, as proved in [positive capacity](positive-capacity.md). Every interior input level is surrounded by boosted support, so a nonzero row function has an even-order zero there. Consequently capacity failure requires infinitely many such analytic zeros in at least one of those fixed spin rows.

There is a specific remaining tail issue. Equations (44)–(46) imply \(B_n\to1\), but only
\[
\int q_+f\,d\beta\le1
\tag{47}
\]
follows automatically. Positive canonical-weighted test mass may escape to infinity. No equality \(b_a(f)=\int qf\,d\beta\) is inferred for the limiting function, and no value at the polar vacuum is inferred by boundary analytic continuation. The saturation statement uses the well-defined actual-input integral in (42) and the approximating physical tests.

## Consequence and remaining step

The result gives a concrete sufficient route to a positive envelope: exclude the nonzero analytic saturation pattern (42) in the function class controlled by (11), (20), and the physical approximation (41). If it is excluded for the actual input, the exact capacity theorem produces a positive canonical measure dominated by \(MH\), with the boosted support and gap.

The present argument does not exclude that pattern. An analytic function may have infinitely many isolated double zeros on a discrete set. The finite-exponential-sum uniqueness used for a fixed angular family is therefore insufficient after taking this analytic limit. Nor does a vanishing negative integral alone provide a linear bound on its value at an atom: the local model \(x^2-t\) has negative value \(t\) at the origin but negative area of order \(t^{3/2}\).

The new information is the uniform one-sided sampling estimate and the forced saturation of an actual infinite set of levels. A proof that allowable gap or charge slack destroys this saturation, or an explicit actual input that realizes it, is still needed to decide the common-envelope construction.
