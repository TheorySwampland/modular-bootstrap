# A positive model of finitely many rational arcs

Date: 11 September 2026. Scope: a comparison construction outside the [full torus class](../input/statement.md). This note complements the exact finite-evaluation witnesses in [rational-cusp-route.md](rational-cusp-route.md); it does not change that result or claim exact crossing on an arc.

## Result

Fix a positive margin \(\varepsilon\) and an integer \(Q\geq2\). For sufficiently small fixed height \(y>0\), there is a positive continuous primary spectrum, and also a locally finite discrete primary spectrum with unit integer multiplicities, whose gap obeys

$$
\Delta\geq(1/12+\varepsilon)c.
$$

After adding the exact Virasoro vacuum, both comparison functions reproduce the exact principal vacuum profiles on every bounded arc

$$
x=\frac pq+\frac u{\sqrt c},\qquad
(p,q)=1,\quad 1\leq q\leq Q,\quad |u|\leq U,
\tag{1}
$$

with an exponentially small relative error as \(c\to\infty\). The case \(q=1\) denotes the central arc modulo one. The construction includes the full vacuum null factor. Both spectra have integer spin and no chiral primaries. The integer version has a unique vacuum, local finiteness, and convergence at every positive temperature.

The accuracy is relative to each principal vacuum profile. It is not asserted to reach the absolute transformed-heavy error required by full modular crossing. Indeed, both comparison functions are proved nonmodular below. The construction shows compatibility of these finitely many leading arc profiles with spectral positivity and integrality; it supplies no spectrum in \(\mathcal T_c\), no upper bound on the physical remainder rate, and no resolution of C.

Put

$$
a=\frac{c-1}{12},\qquad
E=\Delta-a,\qquad
E_0=\varepsilon c+\frac1{12},\qquad
R=\pi\sqrt{\varepsilon/3}.
$$

All choices \(Q,\varepsilon,y,U\) remain fixed throughout the central-charge limit. Write

$$
\ell=\operatorname{lcm}(1,\ldots,Q),\qquad
N_c=\lfloor\delta c\rfloor,
\qquad 0<\delta<\frac{\varepsilon}{\ell-1}.
\tag{2}
$$

Explicit sufficient height and packet conditions are

$$
\begin{gathered}
y<Q^{-2},\qquad y\sqrt{12\varepsilon}<1,\\
\frac{\pi}{6Q^2y}>
\Lambda_\varepsilon(y):=2R-2\pi\varepsilon y,
\qquad
\delta\log\ell<\frac{\pi}{8y}.
\end{gathered}
\tag{3}
$$

They can always be met by choosing a sufficiently small fixed \(y\), then a sufficiently small fixed \(\delta\). No parameter is sent to zero with \(c\), except the displayed arc width.

## The signed density with finitely many denominators

For \(b\in\mathbb R\), define

$$
C_{b,q}(v)=\cosh\frac{2\pi\sqrt{2bv}}q,
\qquad
s_{b,q}(v)=\sqrt2\,v^{-1/2}C_{b,q}(v).
$$

These expressions are entire in \(b\), using their power series. Their ordinary chiral Laplace transform is

$$
\int_0^\infty s_{b,q}(v)e^{-2\pi tv}\,dv
=t^{-1/2}e^{\pi b/(q^2t)},\qquad \Re t>0.
\tag{4}
$$

For \(b<0\), the hyperbolic cosine is a bounded cosine; no complex spectral weight is intended. Equation (4) follows by substituting \(v=w^2\) into the Gaussian integral.

Let

$$
\mathscr S(J,s;q)=\sum_{d\bmod q}^{*}
e^{2\pi i(Jd+s d^{-1})/q}
$$

be the Kloosterman sum. For \(J\in\mathbb Z\setminus\{0\}\), \(E>|J|\), and \(v_\pm=(E\pm J)/2\), set

$$
\begin{aligned}
\nu_{q,a,J}(E)=\frac{2}{q\sqrt{E^2-J^2}}\big\{&
\mathscr S(J,0;q)
[C_{a,q}(v_+)C_{a,q}(v_-)
+C_{a-2,q}(v_+)C_{a-2,q}(v_-)]\\
&-\mathscr S(J,1;q)C_{a-2,q}(v_+)C_{a,q}(v_-)\\
&-\mathscr S(J,-1;q)C_{a,q}(v_+)C_{a-2,q}(v_-)
\big\}.
\end{aligned}
\tag{5}
$$

Set it to zero for \(E\leq|J|\). The sum is real; changing \(J\) to \(-J\) exchanges its two chiral variables and the two spinning terms. Thus the comparison may have parity symmetry, although physical parity is not assumed elsewhere in the research unit.

For spin zero, use the ordinary scalar continuum from [physical-overlap-route.md](physical-overlap-route.md):

$$
\begin{aligned}
\rho_{q,a}(E)=\frac1{qE}\bigg\{&
\varphi_{\rm E}(q)
\left[\cosh\frac{4\pi\sqrt{aE}}q
+\cosh\frac{4\pi\sqrt{(a-2)E}}q-2\right]\\
&-2\mu(q)
\left[\cosh\frac{4\pi\sqrt{A_+E}}q
+\cosh\frac{4\pi\sqrt{A_-E}}q-2\right]
\bigg\},\\
A_\pm&=\frac{a-1\pm\sqrt{a(a-2)}}2.
\end{aligned}
\tag{6}
$$

Here \(\varphi_{\rm E}\) is Euler's totient and \(\mu\) is the Möbius function. Each \(\rho_{q,a}\) is positive for \(a>2,E>0\), by the coefficient majorization proved in that note. Define

$$
\nu_{Q,a,J}=
\begin{cases}
\displaystyle\sum_{q=1}^Q\nu_{q,a,J},&J\ne0,\\[4pt]
\displaystyle\sum_{q=1}^Q\rho_{q,a},&J=0,
\end{cases}
\qquad
\Theta_{Q,a}(x,y)=
\sum_{J\in\mathbb Z}e^{2\pi iJx}
\int_{|J|}^\infty\nu_{Q,a,J}(E)e^{-2\pi yE}\,dE.
\tag{7}
$$

This is initially a signed spectrum. The scalar and spinning definitions in (7) deliberately differ at the order-zero term. Substituting \(J=0\) directly into the raw expression (5) would instead give

$$
\nu^{\rm raw}_{q,a,0}(E)
=\rho_{q,a}(E)+\frac{4[\varphi_{\rm E}(q)-\mu(q)]}{qE}.
\tag{8}
$$

For example, the extra term is \(4/E\) at \(q=2\). It is independent of \(a\), but its Laplace integral diverges at zero. It must not be included in (7).

## Ordinary orbit bookkeeping

Write

$$
V^{[a]}(\tau)=\sqrt{\Im\tau}\,
e^{2\pi a\Im\tau}|1-e^{2\pi i\tau}|^2.
$$

The parameter-zero objects below are mathematical baselines, not admissible \(c=1\) spectra. For a primitive bottom row \((q,d)\), choose a top-left entry \(\alpha\) with \(\alpha d\equiv1\pmod q\). Then

$$
\gamma_{q,d}\tau=\frac\alpha q-
\frac1{q^2(\tau+d/q)}.
$$

Writing \(X=x+d/q\) and \(t_\pm=y\mp iX\), its vacuum contribution divided by \(\sqrt y\) factors as

$$
\begin{aligned}
\frac{V^{[a]}(\gamma_{q,d}\tau)}{\sqrt y}
=\frac1{q\sqrt{t_+t_-}}
&\left[e^{\pi a/(q^2t_+)}
-e^{2\pi i\alpha/q}e^{\pi(a-2)/(q^2t_+)}\right]\\
\times&\left[e^{\pi a/(q^2t_-)}
-e^{-2\pi i\alpha/q}e^{\pi(a-2)/(q^2t_-)}\right].
\end{aligned}
\tag{9}
$$

Apply (4), then change the two chiral energies to their sum and difference. The Jacobian is \(1/2\). Summing the residue classes of \(d\) gives exactly (5), including its factor \(2/[q\sqrt{E^2-J^2}]\).

The raw vacuum sums at \(q\geq2\) are not ordinary convergent periodizations. The required identity uses the difference between \(a\) and zero:

$$
\boxed{
\sqrt y\,[\Theta_{Q,a}(x,y)-\Theta_{Q,0}(x,y)]
=\sum_{\substack{1\leq q\leq Q\\d\in\mathbb Z,\ (q,d)=1}}
\left[V^{[a]}(\gamma_{q,d}\tau)
-V^{[0]}(\gamma_{q,d}\tau)\right].
}
\tag{10}
$$

The summands are nonnegative and are bounded at image height \(t\) by \(8\pi a t^{3/2}e^{2\pi at}\). For each fixed \(q\), the difference in (9) has an integrable \(|X|^{-3}\) tail. Consequently the right side converges absolutely and locally uniformly.

Here is a justification of Fourier extraction that does not assume an unqualified Poisson formula. The two chiral transforms express each unperiodized term as the Fourier transform of a finite continuous-spin complex measure after thermal weighting. Subtracting the parameter-zero term gives an integrable function of \(X\). Its Fourier density is continuous away from spin zero. Near zero, the difference of its raw joint densities is \(O_{a,Q}(E)/\sqrt{E^2-J^2}\), so the low-energy integral is uniformly \(O_{a,Q}(b)\) for \(|J|<b\); dominated convergence handles the rest. The Fourier density difference therefore extends continuously to zero. The term in (8) cancels exactly, leaving the difference of (6). Fourier coefficients of the absolutely convergent periodization are now ordinary real-line integrals. This proves (10).

The fixed baseline in (10) is well defined and smooth at positive height. For \(J\ne0\),

$$
|\nu_{q,0,J}(E)|\leq\frac{C_Q}{\sqrt{E^2-J^2}},
$$

because all its chiral factors are bounded cosines. The scalar density is \(O_Q(1)\) at zero and \(O_Q(E^{-1})\) at infinity. In particular, \(\Theta_{Q,0}(0,y)=O_Q(y^{-1})\) as \(y\downarrow0\). No individually regularized Poincaré series or threshold atom is needed in (10).

## Absolute mass estimate

For \(a>2\), the Kloosterman bound and \(\sqrt{v_+}+\sqrt{v_-}\leq\sqrt{2E}\) give

$$
|\nu_{q,a,J}(E)|\leq
\frac{C_Q e^{4\pi\sqrt{aE}/q}}{\sqrt{E^2-J^2}}
\quad(J\ne0),\qquad
0\leq\rho_{q,a}(E)\leq C_Qa e^{4\pi\sqrt{aE}/q}.
\tag{11}
$$

The square-root singularities at integer-spin thresholds must be integrated, not bounded pointwise after summing spins. For \(s>0\),

$$
2\sum_{n\geq1}\int_n^\infty
\frac{e^{-sE}}{\sqrt{E^2-n^2}}\,dE
\leq\frac{\sqrt2\pi}{s}.
\tag{12}
$$

Indeed, put \(E=n+t\), use \(\sqrt{E^2-n^2}\geq\sqrt{2nt}\), and bound \(\sum n^{-1/2}e^{-sn}\leq\sqrt{\pi/s}\). With \(\kappa=y/(a+1)\),

$$
\frac{4\pi\sqrt{aE}}q-2\pi yE
\leq\frac{2\pi(a+1)}{q^2y}-2\pi\kappa E.
$$

Consequently the total variation at temperature \(y\) of each denominator is at most

$$
\operatorname{TV}_{q,a}(y)
\leq\frac{C_Q(a+1)^2}{y}
e^{2\pi(a+1)/(q^2y)}.
\tag{13}
$$

This proves absolute all-spin convergence of (7) at every positive temperature.

For the mass below \(E_0\), assume \(E_0<a/y^2\), which follows eventually from (3). The exponent \(4\pi\sqrt{aE}-2\pi yE\) increases up to \(E_0\). Also,

$$
2\sum_{1\leq n\leq E_0}\int_n^{E_0}
\frac{dE}{\sqrt{E^2-n^2}}
=2\sum_{1\leq n\leq E_0}\operatorname{arcosh}(E_0/n)
\leq\pi E_0.
$$

Together with the scalar bound, this gives

$$
\operatorname{TV}_{Q,a}(E<E_0;y)
\leq C_Q(a+1)E_0
e^{4\pi\sqrt{aE_0}-2\pi yE_0}.
\tag{14}
$$

Its central-charge rate is at most \(\Lambda_\varepsilon(y)\) in (3).

## Where a negative density can remain

Denominator one is positive in every spin sector. It factors into the two positive chiral differences

$$
\nu_{1,a,J}(E)=\frac{2}{\sqrt{E^2-J^2}}
[C_{a,1}(v_+)-C_{a-2,1}(v_+)]
[C_{a,1}(v_-)-C_{a-2,1}(v_-)].
\tag{15}
$$

If \(v\geq E_0/4\), put \(X=2\pi\sqrt{2av}\) and \(X_-=2\pi\sqrt{2(a-2)v}\). Since \(E_0/a>12\varepsilon\),

$$
X\geq2\pi a\sqrt{6\varepsilon},\qquad
X-X_-\geq2\pi\sqrt{6\varepsilon}.
$$

The identity

$$
\cosh X-\cosh X_-=
\frac{e^X}{2}(1-e^{-(X-X_-)})
(1-e^{-2X+(X-X_-)})
$$

therefore gives a lower bound \(k_\varepsilon e^X\), uniformly for these unbounded \(v\), once \(c\) is large enough. Each \(q\geq2\) contribution in (5) has the same threshold denominator but an exponential at most \(e^{(X_++X_-)/q}\), where now \(X_\pm=2\pi\sqrt{2av_\pm}\). Thus

$$
\nu_{Q,a,J}(E)>0
\quad\text{if}\quad
E\geq E_0,\qquad v_+,v_-\geq E_0/4,
\tag{16}
$$

uniformly in all spins and all energies. The scalar density is already positive. Every negative part left after gap truncation must consequently satisfy

$$
|J|>E_0/2.
\tag{17}
$$

Define the truncated density and its defect by

$$
\widehat\nu_J(E)=\mathbf1_{E\geq E_0}\nu_{Q,a,J}(E),
\qquad d_J(E)=(-\widehat\nu_J(E))_+.
$$

Because denominator one is positive, the thermal mass of the total defect is bounded by the total variation of denominators \(2,\ldots,Q\). Equation (13) gives

$$
\limsup_{c\to\infty}\frac1c
\log\left(\sum_J\int d_J(E)e^{-2\pi yE}\,dE\right)
\leq\frac{\pi}{24y}.
\tag{18}
$$

## A positive spin packet

Let \(z=e^{2\pi ix}\). For each defect at spin \(J\ne0\), add at the same energy the positive polynomial packet

$$
d_J(E)z^J
\left(1+z^{-\operatorname{sgn}J}
+\cdots+z^{-(\ell-1)\operatorname{sgn}J}\right)^{N_c}.
\tag{19}
$$

The Laurent polynomial multiplying \(d_J(E)\) has nonnegative integer coefficients, and its coefficient at the original spin is one. The packet's spectral weights are those integers times \(d_J(E)\). Thus adding all packets makes every density nonnegative. The packet degree is independent of \(J\); letting it grow with unbounded spin would not provide the all-temperature convergence argument used here.

The spin support remains physical. By (2) and (17),

$$
N_c(\ell-1)<E_0<2|J|.
$$

For positive \(J\), all shifted spins lie in \([J-N_c(\ell-1),J]\subset[-J,J]\); the negative case is its reflection. Every added state therefore has \(|J'|\leq|J|<E\) and retains \(E\geq E_0\). Its physical chiral weights obey

$$
h=\frac{a+E+J'}2>\frac a2,
\qquad
\bar h=\frac{a+E-J'}2>\frac a2.
\tag{20}
$$

At fixed \(c\), a packet multiplies total positive mass by only the finite constant \(\ell^{N_c}\). Equation (13) therefore proves convergence at every positive temperature after the repair.

Denote the repaired densities by \(\widetilde\nu_J\). Their primary Fourier–Laplace sum and reduced function are

$$
K^{\rm cont}_{c,Q}(x,y)=
\sum_J e^{2\pi iJx}\int_{|J|}^\infty
\widetilde\nu_J(E)e^{-2\pi yE}\,dE,
\qquad
F^{\rm cont}_{c,Q}(x+iy)=V^{[a]}(x+iy)+\sqrt y\,K^{\rm cont}_{c,Q}(x,y).
$$

At a nonzero selected rational \(p/q\), \(2\leq q\leq Q\), the polynomial \(1+z+\cdots+z^{\ell-1}\) vanishes. On (1), for bounded \(u\), its absolute value is \(O_{Q,U}(c^{-1/2})\). Equations (18)–(19) bound the total repair there by

$$
\exp\left[-\frac\delta2c\log c+O_{\varepsilon,Q,y,U,\delta}(c)\right].
\tag{21}
$$

On the central arc use instead the absolute bound \(\ell^{N_c}\). Its repair rate is at most

$$
\frac{\pi}{24y}+\delta\log\ell,
\tag{22}
$$

strictly below the central principal-vacuum rate by (3). The large positive central cost has not been omitted.

## The exact principal arc profile

Write \(v_\xi(t)=|1-e^{2\pi i\xi-2\pi t}|^2\).

Let \(r=p/q\) be reduced, \(q\leq Q\), and write \(h=u/\sqrt c\). The principal row \((q,-p)\) has image coordinates

$$
Y_c=\frac{y}{q^2(h^2+y^2)},\qquad
X_c=\frac\alpha q-\frac{h}{q^2(h^2+y^2)},
\qquad \alpha p\equiv-1\pmod q.
$$

The profile being compared is the exact expression

$$
\mathcal V_{r,c}(u;y)=
\sqrt{Y_c}\,e^{2\pi aY_c}
|1-e^{2\pi iX_c-2\pi Y_c}|^2.
\tag{23}
$$

Its central-charge rate is \(\pi/(6q^2y)\), uniformly on bounded \(u\). For orientation, its Gaussian expansion is

$$
\mathcal V_{r,c}(u;y)=
\frac{v_{\alpha/q}(1/(q^2y))}{q\sqrt y}
e^{2\pi a/(q^2y)}
e^{-\pi u^2/(6q^2y^3)}[1+O_{Q,y,U}(c^{-1/2})].
\tag{24}
$$

The relative accuracy below refers to (23), not to the less accurate Gaussian replacement (24). Its vacuum null factor is uniformly bounded away from zero on these fixed arcs.

Every other primitive row \((q',d)\), \(q'\leq Q\), satisfies \(|q'r+d|\geq1/q\). Hence, uniformly on (1), its image height is at most \(q^2y[1+O_{Q,U}(c^{-1/2})]\). The sum of its height powers \(t^{3/2}\) is uniformly bounded. Applying (10) and the bound on its summands shows that all nonprincipal terms, together with the direct vacuum, have rate at most \(\pi Q^2y/6\). The parameter-zero baseline and the subtracted principal parameter-zero term have rate zero.

Let \(F^{\rm cont}_{c,Q}\) be the reduced function obtained after gap truncation and packet repair, with the exact vacuum added. The errors relative to (23) are now explicitly accounted for:

* The nonprincipal orbit terms have rate at most \(\pi Q^2y/6\).
* Gap deletion has absolute rate at most \(\Lambda_\varepsilon(y)\).
* Nonzero selected arcs have the superexponential repair bound (21).
* The central repair has rate (22).

Every listed rate is strictly below the relevant principal rate under (3). There is therefore a \(\kappa>0\) such that

$$
\sup_{\substack{(p,q)=1,\ q\leq Q\\|u|\leq U}}
\left|
\frac{F^{\rm cont}_{c,Q}(p/q+u/\sqrt c+iy)}
{\mathcal V_{p/q,c}(u;y)}-1
\right|
\leq e^{-\kappa c+o(c)}.
\tag{25}
$$

The finitely many fractions are taken modulo one. Polynomial prefactors and the \(O(\sqrt c)\) correction in the nonprincipal exponent are included in \(o(c)\).

## Integer multiplicity

For each spin let \(\widetilde\nu_J\geq0\) denote the repaired density, \(b_J=\max(E_0,|J|)\), and

$$
\mathcal C_J(E)=\int_{b_J}^E\widetilde\nu_J(t)\,dt,
\qquad
E_{J,n}=\inf\{E\geq b_J:\mathcal C_J(E)\geq n\},
\quad n=1,2,\ldots.
\tag{26}
$$

At fixed \(J,c\), denominator one eventually dominates at large energy, so \(\mathcal C_J(E)\to\infty\). The cumulative functions are continuous, although they need not be strictly increasing everywhere; the generalized inverse in (26) covers possible flat intervals. Give each state \((E_{J,n},J)\) multiplicity one. Its cumulative count is \(\lfloor\mathcal C_J(E)\rfloor\).

Define

$$
K^{\rm int}_{c,Q}(x,y)=\sum_{J,n}e^{2\pi iJx-2\pi yE_{J,n}},
\qquad
F^{\rm int}_{c,Q}(x+iy)=V^{[a]}(x+iy)+\sqrt y\,K^{\rm int}_{c,Q}(x,y).
$$

Integration by parts gives

$$
0\leq\int_{b_J}^\infty\widetilde\nu_J(E)e^{-2\pi yE}\,dE
-\sum_n e^{-2\pi yE_{J,n}}
\leq e^{-2\pi yb_J}.
\tag{27}
$$

The boundary at infinity vanishes by thermal convergence at a smaller positive temperature. Summing (27) proves all-temperature convergence of the discrete model and the uniform angular error

$$
\sup_x|K^{\rm cont}_{c,Q}(x,y)-K^{\rm int}_{c,Q}(x,y)|
\leq C_y(1+E_0)e^{-2\pi yE_0}.
\tag{28}
$$

Its rate \(-2\pi\varepsilon y\) is strictly below every principal rate in (25). Thus (25) also holds for the integer model.

On a bounded energy interval there are only finitely many spins, since \(|J|<E\), and finitely many quantiles in each spin. The spectrum is locally finite. Every quantile has \(E\geq E_0\) and \(E>|J|\), so (20), the prescribed gap, and strict chiral exclusion survive. Adding the exact vacuum gives a unique vacuum; no other state has vanishing chiral weight.

## Both models are nonmodular

This statement concerns the separate limit \(y\downarrow0\) at any fixed sufficiently large constructed \(c\). It does not exchange that limit with the large-charge arc estimate.

For odd positive \(J\), denominator two has \(\mathscr S(J,0;2)=-1\) and \(\mathscr S(J,\pm1;2)=1\). Put \(X=2\pi\sqrt{2aJ}\) and \(s=E-J\). At fixed \(a>2\), as \(J\to\infty\), the edge terms have the leading forms

$$
\nu_{1,a,J}(J+s)\sim
\frac{2\sqrt2\pi^2}{\sqrt J}e^X\sqrt s,
\qquad
\nu_{2,a,J}(J+s)\sim
-\frac{e^{X/2}}{\sqrt{2J}\sqrt s}.
\tag{29}
$$

These estimates are uniform after writing \(s=\sigma_Jt\), \(\sigma_J=e^{-X/2}/(4\pi^2)\), with \(t\) in a fixed compact subinterval of \((0,\infty)\). The \(a-2\) large-energy exponential is strictly smaller at fixed \(a\); the small chiral difference in denominator one is \(4\pi^2s+O_a(s^2)\). Every fixed \(q\geq3\) is exponentially smaller than denominator two on this scale. In particular, an interval with \(0<t<1\) gives a negative mass bounded below by

$$
\int_{J+\sigma_J/4}^{J+\sigma_J/2}d_J(E)\,dE\geq
\frac{c_{a,Q}}{\sqrt J}e^{X/4}
\tag{30}
$$

for all sufficiently large odd \(J\). Gap truncation does not remove these spins. The packet has value \(\ell^{N_c}>0\) at the thermal axis. Choosing the nearest odd \(J=a/(32y^2)+O(1)\) in (30) proves a positive contribution to the reduced repair of at least

$$
C_{a,Q,\varepsilon,\delta}\,y^{3/2}
\exp\left[\frac{\pi a}{16y}+o(y^{-1})\right].
\tag{31}
$$

The comparison with the unmodified orbit is only polynomial. In (10) at \(x=0\), the principal row is \((1,0)\). Every other row has \(d\ne0\), image height at most \(y/d^2\), and total difference \(O_{a,Q}(y^{3/2})\). The baseline obeys \(\Theta_{Q,0}(0,y)=O_Q(y^{-1})\), while \(V^{[0]}(i/y)=O(y^{-1/2})\). The direct vacuum is \(O_a(y^{5/2})\), and deletion below \(E_0\) changes the reduced function by only \(O_{a,Q,E_0}(\sqrt y)\). Thus, before the positive repair,

$$
F^{\rm signed}_{c,Q}(iy)-V^{[a]}(i/y)
=O_{a,Q,E_0}(y^{-1/2}).
\tag{32}
$$

The repair in (31) overwhelms this polynomial error. Exact \(S\) crossing would instead require the difference to equal the cold primary contribution, bounded by

$$
y^{-1/2}K^{\rm cont}_{c,Q}(0,1)
e^{-2\pi E_0(1/y-1)},
\tag{33}
$$

which decays exponentially. The continuum model is therefore nonmodular.

For the integer model, summing (27) at fixed \(c\) gives an error at most \(\sum_J e^{-2\pi y|J|}=O(y^{-1})\) in \(K\), hence \(O(y^{-1/2})\) in the reduced function. It cannot cancel (31). The integer model is explicitly nonmodular as well.

## Precision and remaining scope

The principal amplitude in (23) grows at rate \(\pi/(6q^2y)\). By contrast, actual modular crossing with the given gap bounds its transformed-heavy absolute error at rate

$$
\frac\pi6-2\pi\varepsilon\left(\frac1{q^2y}-1\right),
\tag{34}
$$

up to fixed-height prefactors. The error bounds used in (25) are not claimed to be as small as (34). Taking \(y\) small can make this distinction particularly large. The proof of nonmodularity establishes that full crossing cannot be recovered from the stated comparison.

This note concerns fixed \(Q\), fixed positive height, bounded scaled arcs, and exponential relative accuracy to their exact principal vacuum profiles. It does not control a growing denominator set, the absolute physical heavy-error precision, derivatives of increasing order, or unknown modular remainder coefficients. The positive models satisfy the spectral gap matrix inequalities term by term because they are positive measures with \(E\geq E_0\); that fact does not upgrade (25) to exact modular crossing.

## Verification

The finite-denominator density, ordinary parameter-zero subtraction, integrated all-spin bounds, uniform localization of the negative part, positive packet support, principal null factor, error comparison, quantile construction, and fixed-charge nonmodularity argument were independently derived and checked before this note was written. An additional independent review of the complete note accepted the mathematics, including the spin-zero subtraction, unbounded-spin estimates, quantile construction, and fixed-charge nonmodularity proof. Its requested notation clarifications were incorporated. No numerical optimization or claim of a physical modular spectrum is used.
