# Actual boost donor capacity at the transport endpoint

Positive Lorentz averaging supplies an exact, charge-independent \(L^1\) test estimate for the entire polar-restoration source, using the actual smoothed input as donor. It does not require a canonical density floor or a tail-onset theorem. The estimate controls velocity amplitude. Literal reversal of the averaging loses the continuous reserve through a singular collapse, and an actual fractional pilot gives a separate obstruction to integerizing isolated donor components by bounded mass-preserving transport.

The [entry](../ENTRY.md) was read in full. The exact boost and its modular action are from [asymptotic transfer](asymptotic-transfer.md). Actual fractional pilots below an old gap follow from the finite-block theorem in [global integer tail surgery](global-integer-tail-surgery.md). The physical test convention and odd Laguerre subspace are those of [trace quotient](trace-quotient.md) and [positive Laguerre truncation](positive-laguerre-truncation.md). The derivation below is new; it does not establish arbitrary-input integer transfer or a new gap slope.

## Exact relative source estimate

Let \(\nu\) be any actual positive real primary spectrum with unit canonical vacuum \(v_a\), positive shifted gap \(g\), integer spins, and all-temperature convergence. Fix \(T>0\), use the uniform probability density on \([-T,T]\), and write

$$
\beta=\mathcal L_w\nu,\qquad L=2T,
\qquad
\sigma_{\mathrm{pol}}(f)
=(v_a-\mathcal L_wv_a)(f).
\tag{AET-1}
$$

Exact modularity gives, on every finite physical crossing test,

$$
\sigma_{\mathrm{pol}}(f)=\beta(f)-\nu(f).
\tag{AET-2}
$$

Both vacuum null states and the last scalar vacuum term are included. The positive donor has gap at least \(e^{-2T}g\).

For a nonzero row, write \(E=j\cosh u\), \(j=|J|\), and extend \(F_J(u)=f(j\cosh u,J)\) evenly to the whole real line. For the scalar row use \(u=\log E\). The image of each labelled input atom is uniform in the lifted interval \(u_0+[-L,L]\), followed by folding in a nonzero row. For any differentiable \(F\),

$$
\left|\frac1{2L}\int_{-L}^{L}F(u_0+s)\,ds-F(u_0)\right|
\le\int_{-L}^{L}\frac{L-|r|}{2L}|F'(u_0+r)|\,dr
\le L\frac1{2L}\int_{-L}^{L}|F'(u_0+r)|\,dr.
\tag{AET-3}
$$

Integrate this inequality against the actual input measure. Since
\(|F'_J(u)|=\sqrt{E^2-J^2}\,|\partial_Ef(E,J)|\), including the scalar case, it proves

$$
\boxed{
|\sigma_{\mathrm{pol}}(f)|
\le2T\int
\sqrt{E^2-J^2}\,|\partial_E f(E,J)|\,d\beta(E,J).
}
\tag{AET-4}
$$

This is a full-family estimate on the actual donor, with no angular cutoff. It includes spin-opening atoms through the even rapidity lift. All exchanges of integrals are justified by compact boost support and thermal convergence, since every finite physical test is an exponential times a polynomial. Thus no infinite total mass is inserted into a Cauchy–Schwarz estimate.

An additional motion of at most \(R\) in rapidity, or in scalar log energy, guarantees a shifted gap at least \(e^{-(2T+R)}g\). Choosing \(R>2T\) creates numerical slack in the linear amplitude comparison (AET-4). It does not control a nonlinear flow's spatial derivative or its integer counts.

## What the endpoint velocity does

For one unit atom at lifted coordinate \(u_0\), the cumulative difference between the atom and its uniform average is, with \(-L<s<L\),

$$
H(s)=
\begin{cases}
-(s+L)/(2L),&s<0,\\
(L-s)/(2L),&s>0.
\end{cases}
\tag{AET-5}
$$

It is zero outside the interval. The source in (AET-2) is \(\int H(s)F'(u_0+s)\,ds\), and its current-to-density ratio has magnitude \(L-|s|\). Aggregating these labelled currents gives (AET-4). This is a linear divergence representation, not an assertion that one Euler step of its velocity restores the spectrum.

There is an explicit exact reversal: contract each labelled interval by

$$
u_t=u_0+(1-t)(u-u_0),\qquad 0\le t<1.
\tag{AET-6}
$$

On its moving support the velocity is \(v_t(u)=-(u-u_0)/(1-t)\). It satisfies

$$
\|v_t\|_\infty\le L,
\qquad
\|\partial_uv_t\|_\infty=(1-t)^{-1},
\qquad
\int_0^1\|\partial_uv_t\|_\infty\,dt=\infty.
\tag{AET-7}
$$

The endpoint is the original atom. Its continuous donor interval has disappeared. More generally, a one-dimensional flow with finite integrated spatial Lipschitz norm is bi-Lipschitz: its Jacobian is bounded below by the exponential of minus that integral. Such a flow cannot collapse an absolutely continuous measure to a discrete one. The amplitude estimate therefore leaves precisely the regularity needed to retain a quantitative continuous reserve uncontrolled.

For a fixed full-measure restoration on an isolated interval, a divergence-free change in the current with zero boundary flux is zero. There is no freedom of this kind to avoid the collapse while retaining the same endpoint measure. A velocity annihilating only the physical crossing tests is a different matter: its divergence may be a nonzero homogeneous modular change. Such a genuinely crossing-null redistribution is the relevant possible escape.

## An actual noninteger component

Fix any finite \(T,R>0\). Start from a framed canonical integer spectrum supplied by the established construction, with old gap \(g_0\), retaining its protected gap atom. Choose

$$
0<x<g_0e^{-4T-2R}.
\tag{AET-8}
$$

Apply the finite-block replacement theorem with \(P=0\), \(P'=\varepsilon\delta_{(x,0)}\), and required gap \(x\). Its source bound is \(\varepsilon e_0(x,0)\), so a sufficiently small \(0<\varepsilon<1\), including an irrational choice, satisfies its explicit radius conditions. Use the old, stricter motion radii for the tail controls. The resulting actual canonical spectrum is

$$
\nu_\varepsilon
=\varepsilon\delta_{(x,0)}+\nu_{\mathrm{int}},
\qquad
\operatorname{supp}\nu_{\mathrm{int}}\subset\{E\ge g_0\},
\tag{AET-9}
$$

where every multiplicity in \(\nu_{\mathrm{int}}\) is integral. Its gap is \(x\), and the vacuum remains exactly the unit canonical vacuum. This argument can be applied along the known proportional-gap family with a fixed ratio \(x/g_0\); the permitted \(\varepsilon\) may depend on the charge and has no asserted uniform positive lower bound. It is not a new high-gap or extremal construction.

Uniform boosting turns the first atom into a scalar component of total mass \(\varepsilon\), supported on

$$
I_0=[xe^{-2T},xe^{2T}].
\tag{AET-10}
$$

Every other scalar donor begins at or above \(g_0e^{-2T}\). After any mass-preserving, spin-preserving transport or coupling of log-energy distance at most \(R\), all mass from this first component remains in

$$
I_0^{R}=[xe^{-2T-R},xe^{2T+R}],
\tag{AET-11}
$$

and no other scalar donor can enter that interval, by (AET-8). Consequently the transported measure has mass exactly \(\varepsilon\) in \(I_0^R\). A locally finite positive integer counting measure has integer mass in this bounded interval. Such a literal mass-preserving transport therefore cannot produce an integer endpoint.

This is a component-mass obstruction for the specified transport class. Initial cumulative rounding can delete the fractional component, but then its crossing source must be compensated by a change outside that literal local transport. The original framed integer spectrum is itself an available integer endpoint after removing the pilot and changing the tail. The example therefore neither obstructs arbitrary modular transformations nor proves failure of integer completion. It identifies the count transfer that the per-atom argument does not supply.

## A necessary diagnostic for a finite-p frame

The endpoint in (AET-4) is substantive. In this section fix \(a>2\), so all four vacuum columns lie in the ordinary negative cone under the Lorentz boost. A raw finite-\(p\) donor frame, for \(p>1\), cannot control the full polar source even at this fixed charge. Put \(A_*=ae^{2T}\). For any fixed finite \(m\ge0\), define

$$
D_{p,m}(f)^p
=\int(1+E)^m
\bigl(|f(E,J)|^p+|\partial_Ef(E,J)|^p\bigr)\,d\beta.
\tag{AET-12}
$$

There is no finite constant \(C\), even depending on this actual input and charge, such that \(|\sigma_{\mathrm{pol}}(f)|\le C D_{p,m}(f)\) on the full physical test space.

Here is a direct diagnostic. Take genuine odd thermal tests \(f_n(E)=e^{-2\pi E}L_n(4\pi E)\), with \(n\to\infty\) through odd integers. The positive coefficient series for \(L_n(-z)\), bounded above by \(\sum_k(nz)^k/(k!)^2\) and below by its term at \(k=\lfloor\sqrt{nz}\rfloor\), gives
\(\log f_n(-r)=4\sqrt{\pi r n}+O_r(\log n)\), uniformly on compact positive \(r\)-intervals. In the complete boosted vacuum quartet, the largest negative-energy magnitude is \(ae^{2|t|}\). Both null-state magnitudes are strictly smaller, uniformly on the compact boost interval. Laplace's principle in \(t\), followed by subtraction of the unboosted quartet, therefore gives

$$
\lim_{n\to\infty\atop n\ \mathrm{odd}}
\frac{\log|\sigma_{\mathrm{pol}}(f_n)|}{\sqrt n}
=4\sqrt{\pi A_*}.
\tag{AET-13}
$$

On the donor side, the actual thermal cap and \(E_t\ge e^{-2T}E\) imply \(\beta(E\le X)\le\operatorname{poly}(X)e^{4\pi\sqrt{A_*X}}\). The elementary Fejér bound gives \(|f_n|\le1\), while \(L_n'=-\sum_{k<n}L_k\) gives \(|f_n'|\le C(n+1)\). The Laguerre generating function also gives, for each \(0<r<1\),

$$
|f_n(E)|+n^{-1}|f_n'(E)|
\le C_r r^{-n}
\exp\!\left[-\frac{2\pi(1-r)}{1+r}E\right].
\tag{AET-14}
$$

For any fixed \(\eta>0\), choose \(r\) close enough to one to make this tail exponentially small beyond \(E=(1+\eta)n/\pi\). The cumulative donor bound controls the remaining interval. Letting \(\eta\downarrow0\) proves

$$
\limsup_{n\to\infty\atop n\ \mathrm{odd}}
\frac{\log D_{p,m}(f_n)}{\sqrt n}
\le\frac4p\sqrt{\pi A_*}.
\tag{AET-15}
$$

Equations (AET-13)–(AET-15) prove the claimed failure. Polynomial movement slack is included in \(m\), and restricting the donor can only weaken the frame. A rowwise bounded-CDF rounding source cannot cancel this diagnostic: integration by parts bounds its value by \(C\int_0^\infty(2E+1)|f_n'(E)|\,dE=O(n^3)\), using the same tail estimate. This does not exclude the \(L^1\) endpoint or a different signed source with additional cancellations.

## Remaining constructive interface

The exact inequality (AET-4) supplies actual donor capacity immediately around every actual atom, with the explicit gap loss stated above. It avoids a canonical pointwise floor. Its literal nonlinear reversal, however, spends that reserve by collapsing back to the input, and local count conservation can retain a fractional component. Finite-\(p\) raw frames do not resolve this endpoint issue.

A successful continuation needs a genuinely crossing-null redistribution that can change isolated component masses while leaving a quantitative continuous or integer donor reserve, together with a controlled all-level nonlinear realization. No such uniform redistribution for an arbitrary positive real input is proved here. The local onset and complete correction budget required for integer transfer remain open.

Validation consisted of the per-atom integral identity, the explicit contraction, the finite-block insertion hypotheses, the separated-component inequality, and the elementary Laguerre growth estimates. No additional independent audit or numerical calculation was used.
