# Actual capacity in a narrow hot band

At fixed charge, exact modularity forces substantial mass in every energy interval of width six sufficiently far out, separately on each relevant integer-spin row. An explicit bandlimited minorant proves this directly; no microscopic centroid mesh or joint-to-row inference is assumed.

Separated occupied windows then give an actual polynomial moment matrix on an energy band of width \(O(\sqrt R)\) near energy \(R\). Its degree grows like \(\sqrt{aR}\), and its conditioning costs only \(e^{O(\sqrt{aR})}\). The distributed thermal velocity from [thermal velocity capacity](thermal-velocity-capacity.md) therefore repairs fresh local unit-cell rounding, preserving a growing finite crossing block, with physical movements at most \(e^{-11\sqrt{aR}}\).

The occupied-window estimate survives arbitrary previous movements of at most one per node. It consequently gives a quantitative iteration criterion using the actual inherited crossing defect, with no additional unproved frame hypothesis. The inherited-defect budget is not established for an arbitrary rounded input, so this does not yet prove integral modular transfer.

The [entry](../ENTRY.md) was reread in full. The accepted analytic inputs are the independent-temperature identity and canonical cap from [input reserve](input-reserve.md), and the positive periodized S-vacuum reference used in [spectral input](spectral-input.md). The full row extraction and fixed-width estimate below are derived explicitly. The helper polar_lift supplied the minorant and initial separated-window argument. The stable-window formulation and crossing-only iteration criterion use those estimates. No previous certificate is replayed.

## A fixed-width minorant

Use the Fourier convention
\(\widehat\phi(s)=\int_{\mathbb R}\phi(t)e^{-2\pi ist}\,dt\).
Set

$$
\phi(t)=
\left[\frac{\sin(\pi t/8)}{\pi t/8}\right]^4
\left(1-\frac{t^2}{9}\right).
\tag{1}
$$

Then

$$
\phi\le\mathbf1_{[-3,3]},
\qquad
\operatorname{supp}\widehat\phi\subset[-1/4,1/4],
\qquad
\widehat\phi\in L^1(\mathbb R),
\tag{2}
$$

and

$$
\int_{\mathbb R}\phi(t)\,dt
=\frac{16}{3}-\frac{256}{9\pi^2}>0.
\tag{3}
$$

The first assertion follows from the sign of \(1-t^2/9\) and \(|\sin u/u|\le1\). The Fourier transform of the fourth sinc power is a compactly supported cubic spline; multiplication by \(t^2\) takes its second derivative, which remains integrable with the same support. The two elementary integrals are
\(\int\operatorname{sinc}(\pi bt)^4dt=2/(3b)\) and
\(\int t^2\operatorname{sinc}(\pi bt)^4dt=1/(2\pi^2b^3)\), with \(b=1/8\).
The second follows by expanding \(\sin^4u\) into \(1-\cos(2u)\) and \(1-\cos(4u)\).

## Direct extraction of a prescribed spin row

Fix \(a\ge4\) and a common shifted-gap lower bound \(g>1/(4\pi)\). Let \(\nu\) be any positive real canonical input with that gap. The exact first-jet normalization gives a bound for \(P_\nu(i)\) depending only on \(a,g\), and therefore the usual canonical cap is uniform over these inputs.

For small \(y>0\), energy frequency \(|s|\le1/4\), and angular variable \(|x|\le1/2\), put

$$
p=y-i(s+x),\qquad q=y-i(s-x).
\tag{4}
$$

The direct kernel is
\(e^{-2\pi yE+2\pi isE+2\pi ixJ}\).
Moreover

$$
\operatorname{Re}(1/p),\operatorname{Re}(1/q)
\ge\frac{y}{y^2+9/16},
\qquad
|pq|^{-1/2}\le y^{-1}.
\tag{5}
$$

Subtract the \(k=0\) S-vacuum term in the modular identity from the positive periodized S-vacuum reference \(\mu_a\). Positivity and the canonical cap bound the transformed primary term by a polynomial in \(y^{-1}\) times
\(\exp[2\pi a(y+9/(16y))]\).
The direct vacuum term is bounded. For the nonzero periodization translates, each imaginary denominator has magnitude at least \(|k|-3/4\); the two vacuum null factors and the square-root prefactor give a summable \(O((|k|-3/4)^{-3})\) bound.

Now integrate over \(x\in[-1/2,1/2]\) with the phase \(e^{-2\pi iJ_0x}\). Its modulus is one, irrespective of \(J_0\). Thus

$$
\left|
\int e^{-2\pi yE+2\pi isE}\,
d(\nu_{J_0}-\mu_{a,J_0})(E)
\right|
\le
C_{a,g}(1+y^{-1})^C
\exp\left[2\pi a\left(y+\frac9{16y}\right)\right]
\tag{6}
$$

uniformly in every integer row \(J_0\) and \(|s|\le1/4\).

This is a full row projection. It does not require frequencies growing with the selected spin, and it does not infer individual-row mass from a joint moment representation.

Fourier inversion against \(\widehat\phi\), justified by absolute thermal convergence, consequently gives the same bound for

$$
\int e^{-2\pi yE}\phi(E-z)\,
d(\nu_{J_0}-\mu_{a,J_0})(E),
\tag{7}
$$

uniformly in the real center \(z\).

## Actual mass in every local window

Set

$$
y=\sqrt{a/R},\qquad A=\sqrt{aR}=a/y.
\tag{8}
$$

Fix \(C_0<\infty\). The explicit positive reference density has, uniformly for
\(|J|\le C_0\sqrt R\), \(z=R+O_{C_0}(\sqrt R)\), and bounded \(t\),

$$
\frac{
e^{-2\pi y(z+t)}\rho_a(z+t,J)
}{
(2R)^{-1}e^{2\pi A}
}
\longrightarrow1.
\tag{9}
$$

Indeed, away from the physical edge its leading density is

$$
\rho_a(E,J)
=\frac{1+o(1)}{2\sqrt{E^2-J^2}}
\exp\!\left[
2\pi\sqrt a\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr)
\right].
\tag{10}
$$

The vacuum-null corrections are exponentially smaller at fixed \(a>2\). In the stated range, \(J^2/R^{3/2}\to0\) and \(z/R\to1\). The scalar exponent is

$$
4\pi\sqrt{aE}-2\pi yE
=2\pi A-2\pi y(\sqrt E-\sqrt R)^2.
\tag{11}
$$

The ratio in (9), extended by zero below the physical edge, also has a uniform global upper bound. For \(E\ge R/2\), use (11) and the reference prefactor. For \(E<R/2\), the positive action loss proportional to \(\sqrt R\) absorbs the polynomial prefactor in the global reference bound, including the spin edge. Dominated convergence against the integrable \(\phi\) therefore gives

$$
\int e^{-2\pi yE}\phi(E-z)\,d\mu_{a,J}(E)
=\frac{e^{2\pi A}}{2R}
\left[\int\phi+o(1)\right],
\tag{12}
$$

uniformly over these centers and rows.

The error (7) has exponential rate \((9/16)\,2\pi A\), strictly smaller than \(2\pi A\). Equations (2), (3), and (12) imply the actual lower bound

$$
\boxed{\qquad
\int_{z-3}^{z+3}e^{-2\pi yE}\,d\nu_J(E)
\ge \frac{c_{a,g,C_0}}{R}e^{2\pi A}.
\qquad}
\tag{13}
$$

It holds for every such center and every such integer row once \(R\) is sufficiently large, uniformly over the common-gap input class.

Let \(Q^0\) be an actual unit-cell quantization with row cumulative discrepancy at most one. Integration by parts, with both window endpoints retained, changes the left side of (13) by at most \(C e^{-2\pi y(z-3)}\). Thus (13), with a smaller constant, also holds for \(Q^0\).

In particular, each width-six window eventually has mass greater than two. In the stated local region, an ordered unit-cell hull cannot have length greater than six: otherwise it would contain a closed width-six interval strictly inside its hull, whose mass exceeds one. This gives a bounded local cell width, not an exponentially fine mesh.

## A growing actual polynomial matrix

Take

$$
N=\lfloor A/100\rfloor\ge1,
\qquad W=10N+8,
\qquad B_R=[R,R+W].
\tag{14}
$$

Select the \(N+1\) consecutive rows

$$
J_\ell=\ell-\lfloor N/2\rfloor,
\qquad 0\le\ell\le N,
\tag{15}
$$

and the original energy windows of radius three centered at

$$
z_k=R+4+10k,\qquad 0\le k\le N.
\tag{16}
$$

These rows and windows fall within the uniform regime of (13).

Allow every initial \(Q^0\) node to have undergone an arbitrary previous movement of absolute size at most one, without changing its row or unit multiplicity. Nodes originally in the window (16) then lie in its enlargement of radius four, still inside \(B_R\). Their aggregate thermal weight remains at least a fixed multiple of the lower bound in (13).

Write their current energies as \(X_i\), and use

$$
x=(E-R)/W,
\qquad
j=(J+\lfloor N/2\rfloor)/N.
\tag{17}
$$

Let \(v(x,j)\) contain all monomials of bidegree at most \((N,N)\). Define the actual matrix on the selected current nodes by

$$
\mathsf H_R=
\sum_i e^{-2\pi yX_i}
v((X_i-R)/W,j_i)
v((X_i-R)/W,j_i)^{\mathsf T}.
\tag{18}
$$

**Actual matrix bound.** For all sufficiently large \(R\),

$$
\boxed{\qquad
\lambda_{\min}(\mathsf H_R)
\ge
\frac{c_{a,g}}{R(N+1)^2}
e^{2\pi A-14N}.
\qquad}
\tag{19}
$$

Here is the interpolation argument, which uses mass rather than pointwise density. In one row choose an arbitrary point in each enlarged window. Their normalized separation is at least

$$
|x_k-x_l|\ge\frac{|k-l|}{9N}.
\tag{20}
$$

The product formula for Lagrange interpolation, with \(N!\ge(N/e)^N\), bounds the sum of coefficient norms of the energy cardinal polynomials by \((36e)^N\). The spin grid \(j_\ell=\ell/N\) gives the corresponding bound \((4e)^N\).

For a polynomial \(p(x,j)\), choose in each window a point minimizing its absolute value in that row. Tensor interpolation gives

$$
\|p\|_{\rm coeff}
\le (144e^2)^N
\max_{k,\ell}
\min_{\text{enlarged window }k}
|p(x,j_\ell)|.
\tag{21}
$$

At least one entire window therefore has \(|p|\) bounded below by the right coefficient norm times \((144e^2)^{-N}\). Apply the actual thermal mass bound in that window. Since \(2\log(144e^2)<14\), this proves (19), with the harmless displayed polynomial slack.

No particular atom is assumed to carry a specified weight. The argument allows arbitrarily many distinct atoms in a window and arbitrarily large repeated multiplicities. Equation (19) also remains valid after all earlier node movements, provided their cumulative absolute size per label is at most one.

## Fresh local integerization with finite protection

Fix a physical thermal rate

$$
1\le\lambda\le2\pi.
\tag{22}
$$

The self-dual germ uses \(\lambda=2\pi\), and the order-three elliptic germ uses \(\lambda=\pi\sqrt3\).

Consider any fresh quantization of complete original unit cells in the selected rows, whose hulls intersect \(B_R\). Include enough fresh cells that every required control node in (16) is integral; previously processed control labels may also be used. The bounded local cell width puts the new source in
\([R-6,R+W+6]\).
Its row cumulative discrepancy has absolute value at most one, even if some cells were already processed and are omitted.

Let \(b_R\) be its vector of thermal moments in the coordinates (17):

$$
b_R=\int e^{-\lambda E}v(x,j)\,d\sigma_R.
\tag{23}
$$

On the source hull, the polynomial evaluation norm is at most
\((N+1)(1+6/W)^N\le C(N+1)\).
The energy derivative matrix is

$$
T_R=-\lambda I+W^{-1}D_x,
\qquad
\|D_x\|\le N,\qquad N/W\le1/10.
\tag{24}
$$

Thus \(\|T_R\|\) and \(\|T_R^{-1}\|\) are bounded uniformly in \(R,N,\lambda\) in (22). Rowwise integration by parts gives the actual source estimate

$$
\|b_R\|\le C(N+1)^2e^{-\lambda R}.
\tag{25}
$$

The constant absorbs the fixed six-unit enlargement.

Use the actual matrix (18) and the velocity

$$
\alpha_i=e^{(\lambda-2\pi y)X_i},
\qquad
\psi_i=\mathsf H_R^{-1/2}v_i,
\qquad
\delta_i(z)=\alpha_i\psi_i^{\mathsf T}z.
\tag{26}
$$

The exact whitening and Hessian identity of thermal-velocity-capacity apply with \(T_R\) and \(\lambda\) in place of \(T\) and \(2\pi\). The normalized Hessian is bounded by \(e^{\lambda r}\Lambda_1(r)\); the frame identity is still
\(\sum_i e^{-2\pi yX_i}\psi_i\psi_i^{\mathsf T}=I\).

For \(r=1\), (19), (25), and (26) bound both nonlinear control products by

$$
\Lambda_0s,\ \Lambda_1(1)s
\le
\operatorname{poly}_{a,g}(R,N)
\exp[-4\pi A+\lambda W+14N].
\tag{27}
$$

Here \(s=\|\mathsf H_R^{-1/2}T_R^{-1}b_R\|\). The exponential \(e^{\lambda R}\) in the velocity is canceled by the actual local source \(e^{-\lambda R}\). The two thermal factors give \(e^{-4\pi A}\), and only one reserve loss appears.

For \(\lambda\le2\pi\),

$$
\lambda W+14N
\le77N+16\pi
\le0.77A+16\pi.
\tag{28}
$$

The nonlinear contraction therefore closes for all sufficiently large \(R\), yielding an exact correction with

$$
\boxed{\qquad
\max_i|\delta_i|\le e^{-11\sqrt{aR}}.
\qquad}
\tag{29}
$$

The corrected increment annihilates every thermal polynomial of bidegree at most \((N,N)\) on the selected rows. Its unit multiplicities and integer spins are preserved. All movements occur far above the original gap and spin edge.

For \(\lambda=2\pi\), it preserves every full self-dual crossing jet of total order at most \(N\). For \(\lambda=\pi\sqrt3\), it also preserves the elliptic forbidden jets of that order: the factor \((-1)^J\) and every spin polynomial can be interpolated exactly on the \(N+1\) selected rows by a polynomial of degree at most \(N\). Outside these rows the increment is zero.

This is a genuine local integerization statement for the actual canonical input. It remains valid when the control nodes have already undergone uniformly bounded movements. It supplies summably small corrections for fresh sources in a sequence of hot bands, rather than only a conditional rank assertion.

## Crossing-only inherited innovation

There is a structural reason not to iterate the stronger target of matching all thermal moments of the original input. If those moments agree at every order and thermal convergence is retained, the joint Laplace transforms have the same analytic germ and hence identify the same measure. A genuinely nonintegral \(\nu\) cannot then have an integral replacement.

An all-order iteration must instead target only the physical crossing subspace. The actual matrix above gives a quantitative criterion for that task.

At a band \(R_n\), let \(\mathcal V_{N_n}\) be the physical crossing kernels through order \(N_n\), using either of the two germs just described. Restrict each kernel to the selected rows and write it uniquely as

$$
f(E,J_\ell)=e^{-\lambda E}p_{n,f}(x,\ell/N_n),
\qquad p_{n,f}\in\Pi_{N_n,N_n}.
\tag{30}
$$

For the elliptic germ, this includes interpolation of \((-1)^J\). The restriction is injective after universal jet relations are removed: a polynomial of degree at most \(N_n\) in spin cannot vanish identically in energy on \(N_n+1\) distinct rows unless it is zero.

Let \(\mathcal D_{n-1}(f)\) be the actual current canonical crossing defect, including the vacuum. Define \(r_n\) as the minimum Euclidean-norm extension of this functional from the coefficient subspace of the \(p_{n,f}\) to all of \(\Pi_{N_n,N_n}\):

$$
\langle r_n,\operatorname{coeff}p_{n,f}\rangle
=\mathcal D_{n-1}(f),
\qquad
\|r_n\|
=
\sup_{\substack{f\in\mathcal V_{N_n}\\
\|p_{n,f}\|_{\rm coeff}\le1}}
|\mathcal D_{n-1}(f)|.
\tag{31}
$$

This is a source norm in explicit local coordinates. It does not replace the current defect by an unrelated reference source.

The same calculation as (27) gives, for this inherited source,

$$
\Lambda_0s_n,\ \Lambda_1(1)s_n
\le
\operatorname{poly}_{a,g}(R_n,N_n)
\exp[\lambda R_n-4\pi A_n+\lambda W_n+14N_n]
\|r_n\|.
\tag{32}
$$

In particular, the concrete sufficient budget

$$
\boxed{\qquad
\|r_n\|\le e^{-\lambda R_n+A_n}
\qquad}
\tag{33}
$$

gives exact correction of all physical jets through \(N_n\), with physical movement at most \(e^{-10A_n}\), for large \(R_n\). Previously solved physical jets are included in this system and remain exactly solved. The extension \(r_n\) does not force the complementary thermal moments to equal those of the original input.

For example, take disjoint bands with

$$
R_n=a(n+n_0)^2,
\qquad
A_n=a(n+n_0),
\qquad
N_n=\lfloor A_n/100\rfloor.
\tag{34}
$$

For sufficiently large \(n_0\), the energy bands are disjoint, \(N_n\to\infty\), and \(\sum_n e^{-10A_n}<1/2\). Starting from an actual unit-cell quantization, possibly after the earlier finite-jet correction, the occupied-window estimate remains valid throughout. If the actual innovations satisfy (33) at every stage, the movements converge, preserve positive integral multiplicities and the gap, and retain every thermal count bound. Every fixed physical jet is eventually zero and stays zero, so the limiting spectrum is exactly modular by analytic continuation of its complete germ.

The new content of this criterion is that the actual reserve and its nonlinear cost are proved on each band, including specific spin rows and growing degree. Its unresolved hypothesis is precisely the inherited-source estimate (33).

## What remains

Fresh local rounding satisfies a stronger bound than (33), by (25), and can be repaired with the summable movements (29). This establishes useful capacity in narrow hot bands and avoids the exponential variation across a fixed-relative-width band.

It does not show that new higher-order defects created by earlier low-energy replacements satisfy (33). Preserving all earlier jets does not by itself give that estimate. The [elliptic turning-band bounds](elliptic-turning-band.md) supply a separate upper bound for old-jet leakage near a Laguerre turning region; a lower matrix estimate for the corresponding new oscillatory block could help relate that triangular structure to the occupied windows proved here. That additional comparison is not assumed in this note.
