# Coupled integer tail

The accepted construction already implies nonzero signed integer homogeneous spectra with arbitrarily large absolute gap: subtract two admissible spectra at the same sufficiently large charge. That observation alone gives only a Cardy bound on the variation of the difference. It neither controls its negative atoms relative to a separately chosen spectrum nor circumvents the small-gap initialization problem.

This note gives a stronger coupling of the integer tail. Two initialized functions with the same canonical vacuum and polynomially different tails can be discretized using a common large packet of unit nodes in each cell. Only polynomially many residual nodes differ. The resulting homogeneous spectrum has integer weights and polynomial total variation over **all** spins. Its negative part is supported on, and dominated by, the exact atoms of the simultaneously constructed positive base spectrum.

The finite initialization remains a hypothesis of the coupling theorem. In particular, this is not a way to initialize an arbitrary higher-gap positive spectrum. The established small-gap initialization supplies actual examples, with an arbitrarily large absolute gap as the charge increases. No bound on the sharp slope changes.

## Accepted interface

Use the notation and accepted results of [tail transfer](quantitative-lower.md), [local repair](../input/paper/sections/03-local-repair.tex), and [integer moments](../input/paper/appendices/C-integer-moments.tex). Write

$$
A_{a,j}(e)=2\pi\sqrt a\bigl(\sqrt{e+j}+\sqrt{e-j}\bigr),
\qquad
H_{a,j}(e)=\epsilon(a+e+1)^{-10}e^{A_{a,j}(e)}.
\tag{1}
$$

The positive reference is \(\rho^{(1)}_{a,j}\), with density measured relative to \(d\omega_j=de/\sqrt{e^2-j^2}\). The accepted tail invariant is \(|\rho_j-\rho^{(1)}_{a,j}|\le H_{a,j}\). It does not require the density itself to be pointwise positive arbitrarily close to a spin opening.

The unit-weight theorem applies to a possibly signed functional on polynomials of degree at most \(k\). An integer mass \(M>0\) and the inequality

$$
\Lambda(p)\ge\beta\operatorname{Var}_I p
\quad\text{for every }p\ge0\text{ on }I,
\qquad \beta>\tfrac12,
\tag{2}
$$

give a representation by exactly \(M\) unit nodes, with a positive inset available. Constants cause no ambiguity: (2) is imposed only on nonnegative polynomials, and their variation is zero when they are constant. When comparing two equal-mass functionals, subtracting the minimum of a polynomial leaves their difference unchanged.

For a cell residual \(\nu\) with its first \(k+1\) moments zero in \(u=\sqrt{e-|j|}\), separate the raw kernel term from the inverse and anchor terms. The accepted proof of `moment-exterior-bound`, together with the physical kernel bound, gives

$$
\begin{aligned}
|r_{C,J}[\nu](e)|
&\le C\|\nu\|_{\rm TV}\operatorname{poly}(C)\sqrt e
\left\{\min\!\left(1,2^{-k}e^{c\sqrt e}\right)
+2^{-k}e^{c_1C}\right\},\\
&\hspace{37mm}e>C,\qquad |J|<e .
\end{aligned}
\tag{3}
$$

Constants in this note can increase from line to line. Equation (3) is a combination of two accepted estimates, rather than a claim that the usual complete moment bound is polynomial in output energy. The raw term has both its physical bound and its complex moment bound. The nonraw term has a physical square-root output bound, multiplied by the small **low-band** moment norm. Polynomial factors and \(e^{O(\sqrt C)}\) are absorbed into \(e^{c_1C}\). The direct threshold anchor is included.

Every finite repair has zero threshold and a polynomial exterior tail. In particular, two finite initializations obtained from the same vacuum reference by bounded-support repairs have

$$
|\rho^+_{0,j}(e)-\rho^-_{0,j}(e)|
\le K_0(1+e)^{q_0}
\tag{4}
$$

outside their finite protected region, uniformly in spin. The constants can depend on the charge and on the initialization.

## Common packet lemma

Let \(\Lambda_\pm\) be real functionals on \(\Pi_k(I)\), both of integer mass \(M\). Suppose

$$
\frac{\Lambda_-(p)}M\ge\alpha\operatorname{Var}_I p
\quad(p\ge0),\qquad
\|\Lambda_+-\Lambda_-\|_{\rm TV}\le D.
\tag{5}
$$

The total variation in (5) may be any upper bound furnished by representing signed measures. Choose an integer \(r\) such that

$$
r\alpha\ge D+2,\qquad
(M-r)\alpha\ge2,\qquad 0<r<M.
\tag{6}
$$

Define three functionals:

$$
\Lambda_{\rm common}=\frac{M-r}{M}\Lambda_-,
\qquad
\Lambda_{\rm old}=\frac rM\Lambda_-,
\qquad
\Lambda_{\rm new}=\Lambda_+-\frac{M-r}{M}\Lambda_-.
\tag{7}
$$

Their masses are \(M-r,r,r\). The first two satisfy (2) with coefficient at least two. For the last, put \(m=\min_I p\). Equal masses imply

$$
(\Lambda_+-\Lambda_-)(p)
=(\Lambda_+-\Lambda_-)(p-m)
\ge-D\operatorname{Var}_I p.
\tag{8}
$$

Consequently \(\Lambda_{\rm new}(p)\ge2\operatorname{Var}_I p\). Apply the accepted unit-weight theorem separately to the three functionals and use the **same** representation of \(\Lambda_{\rm common}\) in both spectra. Each spectrum has \(M\) unit nodes, but their difference consists of two packets of \(r\) unit nodes:

$$
\nu_{\rm atom}=\nu_{\rm new}-\nu_{\rm old},
\qquad
\|\nu_{\rm atom}\|_{\rm TV}\le2r .
\tag{9}
$$

Every negative atom in (9) is an atom actually present in the old spectrum. Coincidences only reduce variation.

This lemma uses exact functionals and integer masses. It is not a rounding of real quadrature weights.

There is also a useful unconditional fallback when both original cell functionals satisfy the accepted design criterion. Try \(r=\lceil(D+2)/\alpha\rceil\). If the common packet fails the second inequality in (6), use two independent \(M\)-node designs and no common packet. In that case \(M<r+2/\alpha\). In either case the number of nodes left in the difference is at most \(C(D+4)/\alpha+C\). This bound avoids a circular assumption that the polynomial reserve estimate has already made the common packet nonempty.

## Polynomial reserve

The normalized reserve in a tail cell is polynomial, even though its mass is exponentially large. This requires retaining the row-dependent action when normalizing the accepted variation estimate.

For a cell of bounded energy length at \(L\), uniformly in its spin,

$$
\sup_{\text{cell}}A_{a,j}-\inf_{\text{cell}}A_{a,j}
\le C\sqrt a .
\tag{10}
$$

Indeed \(|\sqrt{x+h}-\sqrt x|\le\sqrt{|h|}\). Thus, at each **fixed** charge, the ratio of the largest and smallest exponential weights on a cell is bounded independently of \(L\) and \(j\). The accepted weighted polynomial estimate, the cell length in \(u\), and \(k\asymp a+L\) give

$$
\frac{\Lambda(p)}{\Lambda(1)}
\ge c_a(a+L+1)^{-d}\operatorname{Var}p,
\qquad p\ge0,
\tag{11}
$$

for some fixed finite \(d\). Increasing \(d\), for example to \(20\), is harmless. One obtains this directly by dividing the row-specific version of equations (9)–(10) of tail transfer by
\(\Lambda(1)\le C L^{-1/2}e^{\sup A_{a,j}}\). The degree costs are polynomial. The constant \(c_a\) can be very small; no charge-uniform polynomial constant is asserted.

The same conclusion holds on the union of two cells whose endpoints differ by at most \(c/k^2\) times their length. To see this, apply a polynomial \(L^1\)-to-sup estimate to \(p'\), and the Chebyshev extension bound to the slightly enlarged interval. The variation on the added collars is at most a fixed multiple of the variation on the original cell. This changes \(c_a\), not the polynomial nature of (11).

## Paired endpoint

Use a common nominal row schedule with energy cells of length one. The actual endpoints for the two spectra are allowed to move in small neighborhoods of the nominal endpoints. Both functionals in a paired cell can be given the **same** positive integer mass.

Here is the quantitative reason. At a nominal right endpoint \(x\), away from the spin opening by at least \(1/2\), the reference ordinary density has the lower bound

$$
\frac{\rho^{(1)}_{a,j}(x)}{\sqrt{x^2-j^2}}
\ge c\sqrt x\,(a+x+1)^{-4}e^{A_{a,j}(x)}.
\tag{12}
$$

Both current densities are positive in a sufficiently small neighborhood of \(x\). Pick the integer \(M\) nearest the old cell mass ending at \(x\); its endpoint displacement has size at most a constant divided by (12).

For the new spectrum, the mass discrepancy at \(x\) is the previous endpoint-collar discrepancy plus the integral of the difference over the common portion of the current cell. Since every earlier paired cell had equal total mass, the collar discrepancies obey this additive recurrence. Corrections to later tails vanish below their repair cutoffs and therefore do not change an already formed collar. Summing the recurrence and using the two tail invariants gives

$$
|\text{mass discrepancy at }x|
\le C_\kappa\epsilon(a+x+1)^{-10}e^{A_{a,j}(x)} .
\tag{13}
$$

The elementary cumulative estimate used here is

$$
\int_{\max\{b,|j|\}}^x
(a+t+1)^{-10}e^{A_{a,j}(t)}\,d\omega_j(t)
\le C_\kappa(a+x+1)^{-10}e^{A_{a,j}(x)},
\qquad b\ge\kappa a.
\tag{14}
$$

For \(t\in[x/2,x]\), the reference-measure integral is bounded uniformly, including a spin opening, and the polynomial weights are comparable. For \(t\le x/2\), the action loses at least \(c\sqrt{ax}\); this absorbs the polynomial ratio and the logarithmic scalar integral. The case \(x<2b\) uses the first argument throughout. Summing over nominal cells changes only the constant, because their overlap is bounded.

By (12)–(13), the new endpoint has the same integer cell mass at displacement

$$
O_\kappa\!\left(\epsilon(a+x+1)^{-6}x^{-1/2}\right)
+O\!\left(e^{-A_{a,j}(x)}\operatorname{poly}(a+x)\right).
\tag{15}
$$

For sufficiently large charge this is much smaller than \(k^{-2}\). The action changes by \(o(1)\) on this displacement, so using the endpoint value in (12) is legitimate. These estimates also hold in the \(u\) coordinate relative to the cell length. The first endpoint is common and is the prescribed front, including when that front is a spin opening.

The common-packet lemma is applied on the union interval. Some new nodes can lie in the tiny collar behind one spectrum's own front. This is permitted: they are positive new atoms, lie in the current nominal cell, and do not alter previously inserted atoms. Every bounded energy region still receives nodes in only finitely many steps. A common repair cutoff above both cell endpoints protects all earlier atoms.

More explicitly, start the nominal grid in row \(j\) at \(\max\{b,|j|\}\), and always choose a row of least nominal left endpoint \(L\). Actual endpoints stay within \(o(1)\) of their nominal values. The cutoff \(C=L+3\) therefore contains both current cells and every earlier atom. Each residual is supported on the common union interval of length less than two. The accepted moment and repair estimates continue to hold with fixed changed constants on these intervals. Each individual spectrum still has its full cell mass represented by positive unit nodes, so its ordinary Cardy-sized repair budget is unchanged up to those constants.

## Polynomial closure

The preceding endpoint construction also gives a different, polynomial estimate when the difference of the two pending densities obeys

$$
|\rho^+_j(e)-\rho^-_j(e)|\le K(1+e)^q
\tag{16}
$$

where both continua remain unprocessed. Summing the polynomial difference over preceding cells in the same row bounds the endpoint-collar mass polynomially. A deliberately loose bound for the total variation of the two current cell functionals is

$$
D_L\le C_aK(1+L)^{q+2}.
\tag{17}
$$

Combined with (11), the common-packet lemma needs

$$
r_L\le C_a(K+1)(1+L)^{q+d+2}.
\tag{18}
$$

Use the fallback after (9) if the common packet is not yet large enough. Its difference has the same polynomial bound (18), so no advance choice of an energy where coupling begins is needed. Once the uniform polynomial estimate is established, exponential cell growth implies that the common packet is nonempty in every sufficiently late cell. The equal-mass endpoint rule is retained throughout.

Let \(\delta\nu_L\) be the difference of the two complete cell residuals, before modular repair. Common atomic nodes cancel exactly, so

$$
\|\delta\nu_L\|_{\rm TV}\le2r_L+D_L,
\qquad
\int u^\ell\,d\delta\nu_L=0\quad(0\le\ell\le k_L).
\tag{19}
$$

The second assertion follows because each individual residual has those zero moments on the same union interval. Both repairs use the same cutoff, so their difference is exactly the repair of \(\delta\nu_L\). No Cardy-sized common packet occurs on the right of (19).

Choose \(k_L=\lceil A(a+L+1)\rceil\), increasing the fixed degree multiplier as needed. Equation (3) closes a polynomial bound by splitting at \(L=\eta\sqrt e\):

* For \(L\ge\eta\sqrt e\), choose \(A\) so that \(2^{-k_L}e^{c\sqrt e}\le e^{-c'L}\). The nonraw term is also exponentially summable after increasing \(A\).
* For \(L<\eta\sqrt e\), use the physical raw bound. There are \(O(L+1)\) cells across all spins in a unit interval of nominal left endpoints. Summing their polynomial variations only up to \(O(\sqrt e)\) yields a bound of the form

$$
C_a(K+1)(1+e)^{(q+d+C_*)/2},
\tag{20}
$$

where \(C_*\) is an absolute finite exponent accounting for the kernel, spin count and the deliberately loose bound (17). For the raw physical estimate one may use \(\sqrt{C}\log(2+C)\le C'(1+L)\), so \(C_*=6\) is sufficient with the displayed loose powers.

Take \(q>\max\{q_0,d+C_*\}\). The exponent in (20) is strictly below \(q\). At sufficiently large output energy its coefficient is therefore absorbed into \(K(1+e)^q/4\). For \(K\ge1\), the ratio \((K+1)/K\le2\), so this energy cutoff can be chosen independently of \(K\). The exponentially summable terms can also be made smaller than \(K(1+e)^q/4\) by increasing \(A\) and the starting cutoff. Construct the finitely many earlier cells using the fallback if necessary. Their finite signed response remains polynomial; increase \(K\) so that this response together with the initial difference is bounded by \(K(1+e)^q/4\), and so that it covers all smaller energies. These three contributions leave slack in (16). This is a strong induction over the common nominal schedule: repairs vanish in their low band, so an output energy receives changes only from finitely many earlier cells.

Thus (16) holds uniformly throughout the recursion for some finite \(q,K\). This argument is the reason polynomial total variation is possible. Using the physical bound for every earlier cell without the square-root split would not close the exponent.

Equation (18) and the \(O(L)\) count of row cells now give

$$
|\mu^+-\mu^-|(\{0<E\le H\})
\le C_{a,\mathrm{init}}(1+H)^P
\tag{21}
$$

for some finite \(P\), after including the finite protected prefix. The constants and exponent need not be efficient.

## Coupling theorem and scope

Suppose two exactly modular initialized functions at one fixed sufficiently large charge satisfy the following conditions:

* They have the same prescribed multiplicity-one canonical vacuum and zero threshold.
* Their finite protected primary prefixes are positive integral measures supported above the same \(g>0\). Their unprocessed continua start above a common positive front \(b\ge\kappa a\).
* Each pending density satisfies the accepted tail invariant with spare budget, and their difference is polynomial as in (4).

Then the coupled construction above produces two admissible positive integral spectra \(\mu^\pm\), preserving both prefixes, whose difference is a modular homogeneous integer atomic spectrum satisfying (21). It has no vacuum or threshold, is uncensored, has gap at least \(g\), and is absolutely thermally convergent. Most importantly,

$$
(\mu^+-\mu^-)_-\le\mu^-,
\qquad
\mu^-+(\mu^+-\mu^-)=\mu^+,
\tag{22}
$$

as measures at their **exact atom locations**. The large common packets cancel in the difference. This supplies more than an upper bound by the two full Cardy spectra.

The accepted finite initialization permits different fixed positive integral first-level data at the same \(b=\kappa a\), for \(0<\kappa\le0.142351\). For example, take scalar first-level multiplicities one and two. Their vacuum reference is identical, their finite initialization difference has a polynomial tail, and the stated reserve holds at sufficiently large charge. The resulting homogeneous difference has exactly one scalar atom at \(b\) in its protected first level and therefore is nonzero. Taking \(a\) large gives arbitrarily large absolute gap.

More generally, a prescribed finite integral change can be used whenever two nonnegative protected prefixes differing by that change pass the same finite initialization or resumable-stage reserve condition. A completed finite change has the inverse-aware exterior cost furnished by the shaped column, but this note does not establish that an exponentially populated unwanted low prefix satisfies that cost.

The base spectrum in (22) is constructed jointly with the new spectrum. The theorem does **not** claim that its small residual negative packets lie in an independently supplied integral spectrum. Nor does it say that removing one protected first-level atom removes the later atoms near the old gap. The unresolved extremal problem remains a positive finite-band initialization above the established sufficient range, or a surgery estimate for a particular higher-gap input with its full low spectrum.

## Bounded Fourier datum obstruction

There is a useful separate obstruction to extending the previous periodic theta family. Let
\(A_+=\sum_{\lambda\in S}a_\lambda\delta_\lambda\), where \(S\) is locally finite, bounded away from zero, and \(|a_\lambda|\le C\). The primitive radius coefficient is

$$
w_R=\frac1R\sum_{k\ge1}\mu_{\rm ar}(k)a_{R/k},
\tag{23}
$$

with absent coefficients interpreted as zero. For every fixed \(L\), split \(R/k\le L\) from \(R/k>L\). The first part has at most \(N_S(L)\) terms and the second at most \(R/L\), so

$$
|w_R|\le C\left(\frac{N_S(L)}R+\frac1L\right).
\tag{24}
$$

First let \(R\to\infty\), then \(L\to\infty\). Thus \(w_R\to0\). If all primitive coefficients belong to a fixed discrete subgroup of the real numbers, only finitely many can be nonzero. Their possible radii form a locally finite set because \(S\) is bounded away from zero.

This argument includes nonperiodic bounded-weight Fourier data and nonsquare finite Fourier data whenever primitive-radius integrality is required. For the old square-grid family, spin one isolates every sufficiently large radius, so all-spin integrality enforces precisely that requirement. General radius coincidences must be checked before applying it elsewhere.

The coupled construction escapes this hypothesis: its residual integer packets have polynomially growing local mass, and its support is chosen by exact moment designs. No bounded Fourier-comb representation is asserted.
