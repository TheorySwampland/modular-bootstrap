# A delayed-repair obstruction from an actual projected shell step

Status: derived on 2026-09-29 and passed full proof review by the parent and an independent reviewer; see the [review record](review.md). The explicit projection, inherited moment, and sharp tail-capacity estimate also received independent derivation checks. The finite-jet seed premise was checked against its proof and independent review.

The [crossing-only Laguerre lift](../observation-geometry/jet-frame.md#crossing-only-projection) can create a higher crossing derivative that cannot be repaired after a sufficiently long delay. Here this happens for a specified fractional-atom rounding, starting from a positive seed that already satisfies all vacuum-crossing derivatives through order three. At one fixed sufficiently large central charge, the seeds have a common thermal cap, an exact gap, and integer prefixes.

The first step preserves the full first jet and the exact thermal value, but creates an explicit nonzero third derivative. If a later positive replacement must preserve that thermal value and freeze the core through \(K\), a Cardy-sized old tail limits the permissible delay \(K-H\) to order \(\sqrt H\). No bound on the replacement's density is assumed.

This is a family of finite-order examples, not a nested failed iteration. It does not exclude bounded-delay schemes, cancellation with subsequent rounding errors, or methods that change the thermal value within a common upper cap.

## Specified projected step

Set
\[
\lambda=2\pi,\qquad s=\frac13,\qquad
\sigma=\lambda s,\qquad h=2\lambda H.
\tag{1}
\]
Use a scalar source atom at the outer endpoint \(E=H\) of a shell \((H-\ell,H]\), where \(\ell>0\) and \(H-\ell>b>0\). For derivative order \(d=1\), the Laguerre coefficient space consists of
\[
\eta_H(H+u)=2\lambda e^{-\lambda u}
\sum_{k=0}^2c_kL_k(2\lambda u),\qquad u\ge0.
\tag{2}
\]
The unprojected coefficient vector for this atom is
\[
c=(1,1,2/3).
\tag{3}
\]
Indeed \(v=0\), \(L_k(0)=1\), and the cap coefficient is \(b_1(0;q_s)=1/(1-q_s)=2/3\), with \(q_s=-1/2\).

At order one, scalar crossing has only one nonzero mixed-jet row: its value at \(i\) vanishes identically, and its \(x\) derivative vanishes. Up to nonzero row factors, the first thermal derivative and the cap have rows
\[
r=(-h,1,0),\qquad a=(1,-1/2,1/4).
\tag{4}
\]
The first row follows by integrating \(L_1(x+h)\) against the orthonormal polynomials \(L_k(x)\) with weight \(e^{-x}\).

A common null vector is \(n=(1,h,2h-4)\). Hence the prescribed Euclidean projection onto the row space is
\[
c'=c-\frac{c\cdot n}{n\cdot n}n,\qquad
c\cdot n=\frac{7h-5}{3},\qquad
n\cdot n=5h^2-16h+17>0.
\tag{5}
\]
Explicitly,
\[
\boxed{
c'=\frac{
(15h^2-55h+56,\;
8h^2-43h+51,\;
-4h^2+6h+14)}
{3(5h^2-16h+17)}.
}
\tag{6}
\]
Let \(\eta'_H\) be (2) with these coefficients. It reproduces the source atom's first full crossing jet and its thermal value at \(s\).

## Inherited third moment

For a signed measure on energy and integer spin, define
\[
\mathcal M_j(\zeta)=\int e^{-\lambda E}L_j(2\lambda E)\,d\zeta(E,J).
\tag{7}
\]
The imaginary-axis phase is one at every spin. For
\[
\Delta_H=\eta'_H(E)\,dE-\delta_{(H,0)},
\]
the first moment and signed cap vanish. The third-moment row on the coefficients of (2), after removing the common factor \(e^{-\lambda H}\), is
\[
p=\left(-h+h^2-\frac{h^3}{6},\;
-h+\frac{h^2}{2},\;-h\right).
\tag{8}
\]
Expanding \(L_3(x+h)\) in the orthonormal Laguerre basis gives this row. Direct substitution yields
\[
\boxed{
\mathcal M_3(\Delta_H)=e^{-\lambda H}D(h),\qquad
D(h)=-
\frac{(h-3)(7h^3-41h^2+63h-51)}
{9(5h^2-16h+17)}.
}
\tag{9}
\]
For example,
\[
p\cdot n=\frac{h(h-3)^2}{3},\qquad
p\cdot c-L_3(h)=\frac h3-1,
\]
which verify (9) using (5). Moreover,
\[
\boxed{|D(h)|\ge h^2/90\qquad(h\ge6).}
\tag{10}
\]
To check this, put \(h=x+6\). Then
\[
(7h^3-41h^2+63h-51)-h^3
=6x^3+67x^2+219x+147\ge0.
\]
Also \(h-3\ge h/2\) and \(5h^2-16h+17\le5h^2\).

This moment is an actual crossing derivative. In the Cayley coordinate \(t=(1+z)/(1-z)\),
\[
\frac{R_{\Delta_H}(it(z))}{\sqrt{1-z^2}}
=2\mathcal M_3(\Delta_H)z^3+O(z^5).
\tag{11}
\]
The first odd moment vanishes. Thus the third derivative in \(z\) is \(12\mathcal M_3(\Delta_H)\), while the third derivative in the original thermal variable \(t\) at \(1\) is \(3\mathcal M_3(\Delta_H)/2\). More generally the latter derivative is \(3\mathcal M_1/4+3\mathcal M_3/2\); preserving the old first jet matters when using the third derivative as a constraint.

## Uniform density control

The projection is a Euclidean contraction:
\[
\|c'\|_2\le\|c\|_2=\sqrt{22}/3.
\]
The established Laguerre bound \(|e^{-x/2}L_k(x)|\le1\) therefore gives
\[
C_*:=2\lambda\sqrt{22/3},\qquad
\|\eta'_H\|_\infty\le C_*.
\tag{12}
\]
This bound is independent of \(H\). The actual density is an exponential times a polynomial, so it has finite absolute mass and finite transforms at every positive temperature.

Fix \(0<\alpha<1\) and a reserve parameter \(\gamma\ge0\). Put
\[
\rho_H=\alpha C_*e^{\gamma\sqrt H}.
\tag{13}
\]
A source having fractional scalar atom \(\alpha\delta_{(H,0)}\) and constant scalar tail density \(\rho_H\) above \(H\) can undergo the specified cumulative floor rounding: the atom is removed, and the projected correction adds \(\alpha\eta'_H\). Its new tail density is
\[
\rho_H+\alpha\eta'_H(E),
\qquad
0\le\rho_H+\alpha\eta'_H(E)\le2\rho_H.
\tag{14}
\]
For \(\gamma>0\), this tail also retains density at least \(\rho_H/2\) for all sufficiently large \(H\). Thus the example does not consume the Cardy-sized reserve entirely.

## An actual vacuum-feasible source at fixed \(a\)

The seed premise is supplied by the proved [finite-jet theorem](../universal-obstruction/finite-jet-barrier.md) and its [independent review](../universal-obstruction/finite-jet-review.md), rather than assumed as a new existence statement.

Fix \(0<\kappa<1\). Choose and then hold fixed any sufficiently large real \(a\) in that theorem with \(N=3\), and set \(b=\kappa a\). Its finite integer primary measure \(\mu_*\), together with the prescribed vacuum, has zero full crossing jet through order three and a fixed unit scalar atom at the exact gap. Its bulk nodes have strict pure-cone and gap margins.

The proof also supplies a local rank statement. Among the bulk nodes, ten independent total-energy variables have an invertible Jacobian for the ten primary moments of total degree at most three in the independent left and right energies. The Jacobian is invertible before the small integer-rounding correction and remains invertible at the corrected solution: the correction tends to zero and the proof gives uniform second-derivative and inverse bounds. Passing between the proof's normalized affine moments and raw primary moments is an invertible linear transformation at this fixed \(a\).

Add the scalar measure
\[
\alpha\delta_{(H,0)}
+\rho_H\,\mathbf1_{(H,\infty)}(E)\,dE
\tag{15}
\]
to \(\mu_*\). Its raw primary-jet vector through order three at \(i\) has norm
\[
O_{a,\kappa}\!\left((\alpha+\rho_H)(1+H)^3e^{-\lambda H}\right)
\longrightarrow0.
\tag{16}
\]
Indeed scalar left and right energies both equal \(E/2\), so every coordinate is a polynomial of degree at most three times \(e^{-\lambda E}\); integrating the constant density gives the same exponential scale.

The ordinary local inverse function theorem now moves those ten bulk energies, at fixed integer spins and multiplicities, to cancel exactly the added primary-jet vector. Denote the shifted finite integer bulk plus the untouched gap atom by \(\mu_{{\rm bulk},H}\). The shifts have the order in (16). Consequently
\[
\mu_H^{\rm pre}
=\mu_{{\rm bulk},H}
+\alpha\delta_{(H,0)}
+\rho_H\,\mathbf1_{(H,\infty)}(E)\,dE
\tag{17}
\]
has the following properties for every sufficiently large \(H\):

* The fixed vacuum and \(\mu_H^{\rm pre}\) satisfy every full mixed crossing equation through order three at \(i\).
* The gap is exactly \(b\), with the original unit scalar pin.
* Every finite bulk multiplicity and spin is integer; the finite bulk stays in one fixed bounded energy region.
* The restriction below the rounding shell is integer, and all support is pure.
* Thermal convergence holds at every positive temperature.

There is also one finite upper cap at \(s=1/3\), independent of \(H\). The shifted finite bulk converges to \(\mu_*\), while the added thermal mass is
\[
\left(\alpha+\frac{\rho_H}{\sigma}\right)e^{-\sigma H}
\longrightarrow0.
\tag{18}
\]
Thus choose any sufficiently large fixed \(M\) with \(P_{\mu_H^{\rm pre}}(s)\le M\) eventually. No claim that this arbitrary common cap equals the canonical anchor-derived cap is needed.

The lower integer bulk depends on \(H\) through its tiny energy shifts. The family is not a nested sequence of prefixes.

## The post-step family

Apply the order-one floor-and-projection step to (17). Its shell contains only the fractional atom at \(H\). The resulting primary measure is
\[
\boxed{
\mu_H^{\rm post}
=\mu_{{\rm bulk},H}
+\bigl[\rho_H+\alpha\eta'_H(E)\bigr]
\mathbf1_{(H,\infty)}(E)\,dE.
}
\tag{19}
\]
It is positive by (14), retains the exact gap and an integer restriction through \(H\), and has exactly the same thermal value and full first crossing jet as \(\mu_H^{\rm pre}\). In particular its first jet is vacuum-feasible, and its cap is at most \(M\).

Before this step the third crossing derivative was zero. After it, the third odd moment of the crossing change is exactly
\[
\alpha e^{-\lambda H}D(h),
\qquad
|\alpha e^{-\lambda H}D(h)|
\ge\frac{\alpha h^2}{90}e^{-\lambda H}.
\tag{20}
\]
This is an inherited vacuum residual generated by the specified projected step. All statements hold at the same fixed \(a\), \(\kappa\), \(\alpha\), and \(\gamma\) while \(H\to\infty\).

## Sharp capacity of a delayed positive replacement

Suppose a positive replacement agrees with \(\mu_H^{\rm post}\) through \(K\ge H\), preserves its exact thermal value at \(s\), preserves its first crossing jet, and restores its third crossing derivative. Let \(\zeta\) be new minus old. Its support is above \(K\), and
\[
\mathcal M_1(\zeta)=0,\qquad
|\mathcal M_3(\zeta)|
\ge\frac{\alpha h^2}{90}e^{-\lambda H}.
\tag{21}
\]
The correction may be atomic or continuous and may use arbitrary integer spins.

Exact preservation of the thermal value is stronger than sharing an upper cap. The positive and negative thermal masses of \(\zeta\) agree, and its negative part is bounded by the old positive tail. Therefore
\[
\|\zeta\|_s:=\int e^{-\sigma E}\,d|\zeta|
\le2P_{\mu_H^{\rm post}|_{E>K}}(s)
\le\frac{4\rho_H}{\sigma}e^{-\sigma K}.
\tag{22}
\]

Use the preserved first moment to improve the third-moment bound. Put
\[
k=\lambda K\ge1,\qquad
\ell(z)=L_3(2z)=1-6z+6z^2-\frac43z^3,
\qquad
\beta_k=\frac{\ell(k)}{1-2k}.
\tag{23}
\]
Then \(\mathcal M_3(\zeta)=\mathcal M_3(\zeta)-\beta_k\mathcal M_1(\zeta)\). The polynomial in this integrand vanishes exactly at the cutoff. For \(k\ge1\),
\[
|\beta_k|\le\frac23k^2,\qquad
|\ell'(z)|\le4z^2\quad(z\ge k).
\tag{24}
\]
For the first inequality, division gives
\[
\beta_k=\frac23k^2-\frac83k+\frac53
+\frac{2}{3(2k-1)}.
\]
The upper bound follows from \(-8k+5+2/(2k-1)\le0\). For the lower bound,
\[
3\left(\beta_k+\frac23k^2\right)
=4(k-1)^2+1+\frac2{2k-1}>0.
\]
The derivative bound follows from \(\ell'(z)=3-4(z-3/2)^2\).

For \(w\ge0\), integrating this derivative bound gives
\[
|\ell(k+w)-\beta_k[1-2(k+w)]|
\le\frac{16}{3}k^2w+4kw^2+\frac43w^3.
\tag{25}
\]
Since \(1-s=2/3\) and \(w^j e^{-2w/3}\le j!(3/2)^j\),
\[
\sup_{w\ge0}e^{-2w/3}
|\ell(k+w)-\beta_k[1-2(k+w)]|
\le8k^2+18k+27\le53k^2.
\tag{26}
\]
Consequently
\[
|\mathcal M_3(\zeta)|
\le53k^2e^{-(\lambda-\sigma)K}\|\zeta\|_s
\le\frac{212\rho_H}{\sigma}k^2e^{-\lambda K}.
\tag{27}
\]
Combining (13), (21), and (27) proves the necessary condition
\[
\boxed{
e^{\lambda(K-H)-\gamma\sqrt H}
\le \frac{4770C_*}{\sigma}\left(\frac KH\right)^2.
}
\tag{28}
\]

## Delay consequence

For every fixed \(\varepsilon>0\), choosing
\[
K=H+\left(\frac{\gamma}{\lambda}+\varepsilon\right)\sqrt H
\tag{29}
\]
violates (28) for all sufficiently large \(H\). The left side is \(e^{\lambda\varepsilon\sqrt H}\), whereas \(K/H\to1\). Any larger cutoff also fails eventually, since the logarithm of the left-to-right ratio has derivative \(\lambda-2/K>0\).

Thus even though the projected step is cheap and leaves a positive Cardy-sized tail, preserving the same thermal value and postponing the newly required third jet beyond this scale is impossible for this family. The statement permits arbitrary positive replacement tails, not only Laguerre corrections.

When \(\gamma=0\), the delay actually has a uniform finite ceiling independent of \(H\). Writing \(\Delta=K-H\) and using \(h\ge6\), hence \(H\ge3/\lambda\), (28) implies
\[
e^{\lambda\Delta}
\le\frac{4770C_*}{\sigma}
(1+\lambda\Delta/3)^2.
\tag{30}
\]
An exponential eventually exceeds this fixed polynomial. Bounded delays below that ceiling are not ruled out.

Concretely, when \(\gamma=0\), a delay of two already fails for every \(H\ge4\) for which the source family exists. At \(K=H+2\), the right side of (28) is at most \((9/4)28620\sqrt{22/3}<193185\), whereas its left side is \(e^{4\pi}>200000\). The last inequality follows from \(\pi>25/8\) and the Taylor sum through degree sixteen for \(e^{25/2}\).

## Shared cap without exact preservation

If a proposed replacement only obeys the common upper cap \(M\), (22) need not hold. The weaker bound \(\|\zeta\|_s\le2M\) is always valid. Let
\[
p_3(z)=1+6z+6z^2+\frac43z^3.
\]
For \(K\ge3/(\lambda-\sigma)\), the function \(p_3(\lambda E)e^{-(\lambda-\sigma)E}\) decreases on \(E\ge K\). Thus even without subtracting the first-moment row, restoring (20) requires
\[
\boxed{
\|\zeta\|_s\ge
\frac{\alpha h^2}{90p_3(\lambda K)}
e^{(\lambda-\sigma)K-\lambda H}.
}
\tag{31}
\]
A uniformly capped repair is therefore impossible for \(K\ge(3/2+\varepsilon)H\) at this choice \(s=1/3\), for all sufficiently large \(H\). The sharper square-root delay obstruction uses exact thermal preservation and must not be inferred from a common cap alone.

## Scope

This example supplies an actual finite-jet vacuum source, a specified cumulative floor rounding, the exact crossing-only projection, and an inherited third vacuum residual. Its decisive premise comes from the existing finite-jet theorem, including the full-rank bulk energy map proved there. It is not an arbitrary residual-ball argument.

Several freedoms remain outside the exclusion.

* The source already satisfies the third jet, but the first step deliberately preserves only order one. Using a higher-order first lift changes the construction.
* A later shell rounding can create an additional third-jet change. Its cancellation with the inherited residual is not excluded here. The theorem freezes the intermediate core and asks a later tail to repair the identified defect.
* The family has a common \(a\) and cap, but its finite integer bulk depends on \(H\). It is not one nested infinite iteration.
* After increasing the frozen cutoff to \(K>H\), the core on \((H,K]\) need not be integer. The result does not contradict the all-stage integer-prefix existence criterion.
* The sharp bound assumes exact thermal preservation. Under a shared upper cap alone, only the weaker delayed exclusion (31) has been established.
* No full modular spectrum, all-stage construction, or new κ bound is supplied.

The result isolates a concrete inherited-error obligation for the projected method: positivity, a large reserve, and inexpensive current shell rounding do not make a previously unpreserved derivative freely repairable after moving the reserve upward.
