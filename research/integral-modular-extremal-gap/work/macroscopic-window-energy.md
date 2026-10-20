# Energy normalization of a lower macroscopic window

Every genuine window of fixed scale below the compression scale has its expected energy, up to polynomial factors. More precisely, fix

$$
 0<\gamma_1\le\gamma_2<\beta,\qquad
 G_{\gamma,a}=\mathbf1_{\Omega_{\beta a}}V_{\gamma a},
 \qquad
 Q_{\beta a}(f)=\langle f,P_{\Omega_{\beta a}}f\rangle.
 \tag{1}
$$

There are constants \(c,C>0\), independent of \(a\) and \(\gamma\in[\gamma_1,\gamma_2]\), such that

$$
 \boxed{
 c\,a^{-C}e^{-8\pi\gamma a}
 \le Q_{\beta a}(G_{\gamma,a})
 \le C\,a^C e^{-8\pi\gamma a}.
 }
 \tag{2}
$$

The lower bound uses the jump of the compressed window across a shaped row boundary. Positivity controls the response on both sides; local analytic approximation converts those integral bounds into boundary values. Integer spins of size \(O(\sqrt a)\) sample enough boundary energies to avoid zeros of the oscillatory Bessel factor. This proves an actual all-spin energy estimate, with the full scalar rank correction retained in the operator.

For the geometry of [window-block-transport.md](window-block-transport.md),

$$
 \kappa=.15,\qquad \beta=.36,\qquad s=.23,\qquad z=.28,
 \tag{3}
$$

equation (2) has a useful consequence. Every individual window whose turning point crosses or lies below the target is uniformly subcap:

$$
 \boxed{
 \limsup_{a\to\infty}\frac1a\log
 \sup_{\kappa\le\gamma\le z}
 \frac{|\langle G_{\gamma,a},R_\Omega\nu^{\mathrm B}\rangle|}
 {\sqrt{Q_{\beta a}(G_{\gamma,a})}}
 \le
 4\pi\left[\sqrt s+\sqrt{z(z-s)}\right]
 =7.51349265536\ldots .
 }
 \tag{4}
$$

This is below \(4\pi\sqrt\beta=7.53982236861\ldots\) by \(0.02632971324\ldots\). In fact, (4) uses only the full target box \(|w|\le H_a/4\); it does not need the extra exponential slack of the new compensator. No signed rational-projection analysis in this parameter interval is required to bound an individual normalized observable.

The [entry](../ENTRY.md) was read in full. The fixed-order window and its exact null identity are those in the [upstream construction](../../modular-bootstrap-kappa-bound/output/inverse-rate.md). The accepted positive kernel and rough inverse are recorded in [shaped-inverse.md](shaped-inverse.md). The special-function input is the fixed-order expansion of \(J_\nu\), including its complex-sector bounds, in [DLMF §10.17](https://dlmf.nist.gov/10.17), and the fixed-order expansion of \(I_\nu\) in [DLMF §10.40](https://dlmf.nist.gov/10.40). No scan or independent review was performed.

## Upper energy and actual dual error

Set \(B_\gamma=\gamma a\), and write

$$
 W_{\gamma,a}=V_{\gamma a}-G_{\gamma,a},\qquad
 q_{\gamma,J}=-(RG_{\gamma,a})_J
 =v_{\gamma a}+(RW_{\gamma,a})_J.
 \tag{5}
$$

The last equality is the genuine all-spin null relation. Every point outside \(\Omega_{\beta a}\) has \(E\ge\beta a>\gamma a\). Thus the whole discarded window lies beyond its compact seed, and the oscillatory tail bounds give, uniformly on the compact parameter interval in (1),

$$
 \begin{aligned}
 Q_{\beta a}(G_{\gamma,a})
 &=\langle W_{\gamma,a},(I+R)W_{\gamma,a}\rangle
 \le C a^C e^{-8\pi\gamma a},\\
 |q_{\gamma,J}(E)-v_{\gamma a}(E)|
 &\le C a^C\sqrt E\,e^{-4\pi\gamma a}
 \qquad(0<E\le za,\ |J|\le E).
 \end{aligned}
 \tag{6}
$$

These estimates use the cumulative all-spin reference measure and the actual polynomial kernel bound. They do not replace the source by an \(L^2\) atom or omit spin-edge singularities.

## A boundary-value consequence of positivity

The row boundary of the fixed shaped domain is

$$
 \tau_J=\beta a+\frac{J^2}{4\beta a}.
 \tag{7}
$$

Fix a constant \(L>1\), and consider nonzero integer rows with

$$
 1\le\tau_J-\beta a\le L+1.
 \tag{8}
$$

These have \(J=O(\sqrt a)\). They are far from their physical spin edge, and their boundary energy is a fixed macroscopic distance beyond every seed \(\gamma a\) in (1).

Extend \(G=G_{\gamma,a}\) by zero into a rectangular band of cutoff \(T=3\beta a\). For large \(a\), this band contains its support and both unit intervals

$$
 I_J^-=[\tau_J-1,\tau_J],\qquad
 I_J^+=[\tau_J,\tau_J+1].
 \tag{9}
$$

The full positive rectangular form agrees with \(Q_{\beta a}(G)\) on this extension. Since \(\|P_T\|\le C T^3\),

$$
 \|P_TG\|^2\le C a^3Q_{\beta a}(G).
 \tag{10}
$$

On the selected row, the ordinary energy measure is at most \(Ca\) times the reference measure over (9). Define the two analytic branches

$$
 F_J^+(E)=(RG)_J(E),\qquad
 F_J^-(E)=v_{\gamma a}^{\mathrm{osc}}(E)+(RG)_J(E),
 \tag{11}
$$

where \(v_{\gamma a}^{\mathrm{osc}}\) is the entire continuation of the oscillatory formula valid for \(E>\gamma a\). On \(I_J^+\), \(P_TG=F_J^+\); on \(I_J^-\), \(P_TG=F_J^-\), up to endpoint values of no measure-theoretic significance. Equation (10) gives

$$
 \|F_J^\pm\|_{L^2(I_J^\pm,dE)}
 \le C a^2\sqrt{Q_{\beta a}(G)}.
 \tag{12}
$$

Both functions in (11) are holomorphic on the disk

$$
 |E-\tau_J|\le\sqrt a.
 \tag{13}
$$

For the response, this follows from the full cosine kernel: the selected output row is nonzero, so there is no output square-root rank term. That term remains present in the operator and in (10). The complex cosine estimate, the polynomial arithmetic bound, and the accepted rough coercivity give

$$
 \sup_{(13)}|(RG)_J(E)|
 \le e^{Ca}\sqrt{Q_{\beta a}(G)}.
 \tag{14}
$$

Here it is enough to use \(\|G\|\le e^{Ca}\sqrt{Q_{\beta a}(G)}\); no sharp inverse coefficient is needed. In this disk the input energies are \(O(a)\), and the output imaginary square roots are \(O(1)\), so their additional growth is at most \(e^{C\sqrt a}\).

The oscillatory Bessel continuation in (11) also has a bound \(e^{Ca}\) on (13), uniformly over (1). To express this with the normalization in (14), first restrict the interior window to a fixed-width interval near \(E=\gamma a/2\) in the row \(J=1\). The positive fixed-order interior asymptotic gives \(\|G\|\ge e^{-Ca}\) uniformly in \(\gamma\). Rough coercivity then gives \(\sqrt{Q_{\beta a}(G)}\ge e^{-Ca}\). After enlarging \(C\),

$$
 \sup_{(13)}|F_J^\pm(E)|
 \le e^{Ca}\sqrt{Q_{\beta a}(G)}.
 \tag{15}
$$

This preliminary exponential estimate has no sharp constant; it is used only for local approximation.

Expand each branch about \(\tau_J\) and truncate at

$$
 N=\left\lceil\frac{C_1a}{\log a}\right\rceil,
 \tag{16}
$$

with \(C_1\) sufficiently large and fixed. Cauchy's coefficient bound on (13) shows that the Taylor polynomial \(p_J^\pm\) satisfies

$$
 \sup_{I_J^\pm}|F_J^\pm-p_J^\pm|
 \le\sqrt{Q_{\beta a}(G)}.
 \tag{17}
$$

Indeed, the remainder is at most
\(2e^{Ca}a^{-(N+1)/2}\sqrt{Q_{\beta a}(G)}\).
For a polynomial of degree at most \(N\) on a unit interval, expansion in the orthonormal Legendre basis gives the endpoint estimate

$$
 |p(\text{endpoint})|\le(N+1)\|p\|_{L^2}.
 \tag{18}
$$

Using (12), (17), and \(N\le Ca\), one obtains

$$
 |F_J^\pm(\tau_J)|\le C a^3\sqrt{Q_{\beta a}(G)}.
 \tag{19}
$$

Their difference is the actual boundary jump:

$$
 \boxed{
 |v_{\gamma a}(\tau_J)|
 \le C a^3\sqrt{Q_{\beta a}(G_{\gamma,a})}.
 }
 \tag{20}
$$

The endpoint in (18) belongs to the closure of its observation interval. There is no extrapolation factor. This is why the rough exponential bound in (15) leaves only a polynomial in (20).

## Integer spins avoid the oscillatory zero

Let \(\nu=32\), \(\lambda_\gamma=4\pi\gamma a\), and, for \(E>\gamma a\), put

$$
 r=\frac{E}{\gamma a}-1,\qquad
 \vartheta=\lambda_\gamma\sqrt r
 -\frac{(\nu+1)\pi}{2}-\frac\pi4.
 \tag{21}
$$

The exact exterior formula and the fixed-order Bessel expansions give

$$
 \begin{aligned}
 v_{\gamma a}(E)
 ={}&2\lambda_\gamma r^{-(2\nu+3)/4}e^{-\lambda_\gamma}\\
 &\quad{}\times
 \left[
 -\frac{\cos\vartheta}{\nu+1/2}
 +\frac{r^{-1/2}\sin\vartheta}{\nu+3/2}
 +O(a^{-1})
 \right].
 \end{aligned}
 \tag{22}
$$

This expansion is uniform for \(E=\beta a+u\), \(1\le u\le L+1\), and \(\gamma\) in (1). Its sine-cosine amplitude is bounded above and below by positive constants depending only on the fixed parameter interval.

At these energies,

$$
 \vartheta
 =4\pi a\sqrt{\gamma(\beta-\gamma)}
 +2\pi u\sqrt{\frac{\gamma}{\beta-\gamma}}
 -\frac{(\nu+1)\pi}{2}-\frac\pi4
 +O(a^{-1}).
 \tag{23}
$$

The coefficient of \(u\) is bounded away from zero and infinity uniformly in (1). Choose \(L\) large enough that the phase traverses more than a full period for every permitted \(\gamma\). There is then a point \(u\in[1,L+1]\) at which the bracket in (22) has absolute value bounded below by a uniform positive constant.

The allowed boundary offsets are

$$
 u_J=\frac{J^2}{4\beta a},\qquad
 u_{J+1}-u_J=\frac{2J+1}{4\beta a}=O(a^{-1/2})
 \tag{24}
$$

over the rows in (8). They form an \(O(a^{-1/2})\) mesh of the fixed interval, up to equally small endpoint errors. The phase and amplitude in (22) have bounded derivatives with respect to \(u\). Consequently, for every sufficiently large \(a\) and every permitted \(\gamma\), at least one of these actual integer-spin rows satisfies

$$
 |v_{\gamma a}(\tau_J)|
 \ge c a e^{-4\pi\gamma a}.
 \tag{25}
$$

Combining (20) and (25) yields, for example,

$$
 Q_{\beta a}(G_{\gamma,a})
 \ge c a^{-4}e^{-8\pi\gamma a}.
 \tag{26}
$$

Together with (6), this proves (2). A weaker unspecified polynomial power would give the same conclusion. The use of several integer-spin boundaries is essential to the uniform statement: one fixed scalar boundary can coincide with zeros of the oscillatory window as \(a\) varies.

## The physical envelope across the turning point

For \(x\ge0\), define

$$
 F_\gamma(x)=
 4\pi\left[\sqrt{\gamma(\gamma-x)_+}-\gamma\right],
 \qquad (u)_+=\max\{u,0\}.
 \tag{27}
$$

The fixed-order Bessel quotient bounds imply, uniformly for \(\gamma\) in a compact positive interval and \(x\) in a fixed compact physical interval,

$$
 |v_{\gamma a}(ax)|+|q_{\gamma,J}(ax)|
 \le \operatorname{poly}(a)e^{aF_\gamma(x)}.
 \tag{28}
$$

For \(x<\gamma\), this is the usual modified-Bessel envelope. For \(x\ge\gamma\), both compact seeds vanish and the entire \(J\)-quotient bound gives a polynomial times \(e^{-4\pi\gamma a}\), including at the turning point. Equation (6) is absorbed by the same envelope. Scalar-origin integrability is retained through \(v_{\gamma a}(0)=0\), the \(\sqrt E\) bound for the dual error, and the accepted \(CaE\) factor in the scalar MWK numerator.

Keep the complete signed source

$$
 \sigma=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
 -\delta_{(\kappa a,0)},\qquad
 \nu=-\sigma+w\,d\omega.
 \tag{29}
$$

Suppose \(w\) is supported on \(sa<E<za\), in the source spin rows, and obeys \(|w|\le H_a/4\). The new \(w^{\mathrm B}\) has these properties. The all-spin entropy is bounded by its scalar value \(4\pi\sqrt x\), and all reference volumes and prefactors have polynomial cost. Thus, for \(\gamma\ge\kappa\),

$$
 \begin{aligned}
 e^{4\pi\gamma a}\int|q_\gamma|\,d|\sigma|
 &\le\operatorname{poly}(a)e^{aS_\gamma},\\
 e^{4\pi\gamma a}\int_T|q_\gamma w|\,d\omega
 &\le\operatorname{poly}(a)e^{aT_\gamma},
 \end{aligned}
 \tag{30}
$$

where

$$
 \begin{aligned}
 S_\gamma
 &=4\pi\max_{0\le x\le\kappa}
       \left[\sqrt x+\sqrt{\gamma(\gamma-x)}\right],\\
 T_\gamma
 &=4\pi\max_{s\le x\le z}
       \left[\sqrt x+\sqrt{\gamma(\gamma-x)_+}\right].
 \end{aligned}
 \tag{31}
$$

The complete MWK remainder and the prescribed unit atom lie below the source bound in (30). The actual-to-raw error in (6) has normalized rate at most

$$
 \max\{4\pi\sqrt\kappa,\ 4\pi\sqrt z\}
 =4\pi\sqrt z=6.64949830565\ldots .
 \tag{32}
$$

In particular the tail correction cannot create an extra normalization factor at a target turning point.

## Uniform subcap bound for the crossing family

The quantities in the square roots in (31) increase with \(\gamma\). For \(\kappa\le\gamma\le z\), the source maximum is therefore bounded by its value at \(z\). Since \(\kappa<z/(1+z)\),

$$
 S_\gamma\le S_z
 =4\pi\left[\sqrt\kappa+\sqrt{z(z-\kappa)}\right]
 =7.26444512088\ldots .
 \tag{33}
$$

Likewise,

$$
 \sqrt x+\sqrt{\gamma(\gamma-x)_+}
 \le\sqrt x+\sqrt{z(z-x)}
 \qquad(s\le x\le z).
 \tag{34}
$$

The right side is decreasing for \(x>z/(1+z)\). Here
\(z/(1+z)=7/32<s=23/100\).
Therefore

$$
 T_\gamma\le T_z
 =4\pi\left[\sqrt s+\sqrt{z(z-s)}\right]
 =7.51349265536\ldots .
 \tag{35}
$$

The strict cap comparison is elementary:

$$
 \sqrt{.23}+\sqrt{.014}<.6.
 \tag{36}
$$

Indeed, after squaring, it is equivalent to
\(\sqrt{.00322}<.058\), whose square is the rational inequality
\(.00322<.003364\).
The numerical gap quoted after (4) is descriptive; (36) proves its strict sign exactly.

Kernel symmetry gives

$$
 \langle G_{\gamma,a},R_\Omega\nu\rangle
 =\int q_\gamma\,d\sigma-\int_Tq_\gamma w\,d\omega.
 \tag{37}
$$

Equations (2), (30), (33), and (35) prove (4), uniformly over all \(\gamma\in[\kappa,z]\) and over every such box-admissible compensator. No cancellation between spin rows, the MWK remainder, or the two sides of a turning point is assumed.

## A surviving but subcap source direction

The raw low-source overlap has a positive leading term and a precise rate. For every fixed \(\gamma>\kappa\),

$$
 \int q_\gamma\,d\sigma
 =\exp[(S_\gamma-4\pi\gamma+o(1))a]>0
 \quad\text{eventually}.
 \tag{38}
$$

To see this, use the positive denominator-one scalar MWK term near a maximizer of the first expression in (31). The window is uniformly positive there and has its fixed-order interior asymptotic. All leading spin rows have the same sign near that maximizer. Contributions away from it have a strict phase deficit. The full MWK remainder loses \(2\pi\sqrt x\) from the exponent, the prescribed unit atom has no vacuum entropy, and the actual dual correction has the smaller rate in (32) restricted to the source. These terms cannot cancel the leading contribution. The possible small fixed-energy zeros of the raw window are also away from its macroscopic maximizing interval.

The source maximizer need not be the endpoint for the smallest parameters:

$$
 S_\gamma=
 \begin{cases}
 4\pi\sqrt{\gamma(1+\gamma)},
 &\displaystyle \kappa\le\gamma\le\frac{\kappa}{1-\kappa},\\[4pt]
 4\pi\left[\sqrt\kappa+\sqrt{\gamma(\gamma-\kappa)}\right],
 &\displaystyle \gamma\ge\frac{\kappa}{1-\kappa}.
 \end{cases}
 \tag{39}
$$

Here \(\kappa/(1-\kappa)=3/17=.17647058823\ldots\).

A useful sufficient source-dominance condition is

$$
 S_\gamma>T_\gamma .
 \tag{40}
$$

For any compensator in the full box, (30), (37), and (38) then imply

$$
 \lim_{a\to\infty}\frac1a\log
 \frac{|\langle G_{\gamma,a},R_\Omega\nu\rangle|}
 {\sqrt{Q_{\beta a}(G_{\gamma,a})}}
 =S_\gamma.
 \tag{41}
$$

For example, the single rational choice \(\gamma=6/25=.24\) has

$$
 \begin{aligned}
 S_{.24}&=6.71380616660\ldots,\\
 T_{.24}
 &=\max\!\left\{
 4\pi[\sqrt{.23}+\sqrt{.24(.24-.23)}],
 4\pi\sqrt{.28}\right\}\\
 &=\max\{6.64224355107\ldots,6.64949830565\ldots\}.
 \end{aligned}
 \tag{42}
$$

The two target endpoints suffice because the nonoscillatory phase decreases on \([s,\gamma]\), whereas the oscillatory envelope increases on \([\gamma,z]\). Thus this lower window survives every compensator in the full box, with an exponent gap \(0.06430786094\ldots\) over its target capacity. Its actual normalized rate nevertheless remains well below the sufficient cap.

## Conditional extension to an angular window

The boundary argument does not require spin independence. Let \(\mathcal V_a=(v_{a,J})\) be any genuine all-spin null family, and put \(\mathcal G_a=\mathbf1_{\Omega_{\beta a}}\mathcal V_a\). Suppose its discarded-tail estimate gives

$$
 Q_{\beta a}(\mathcal G_a)\le C a^C e^{-2\sigma a}.
 \tag{42a}
$$

Assume there is a physical row \(J_a\), whose boundary \(\tau_{J_a}\) is at least two above its spin edge, with the following properties:

* Both branches \(R\mathcal G_a\) and \(v_{a,J_a}+R\mathcal G_a\) are holomorphic on a disk of radius at least \(a^\delta\) about that boundary, for some fixed \(\delta>0\).
* Their disk maxima are at most \(e^{Ca}\sqrt{Q_{\beta a}(\mathcal G_a)}\).
* Their boundary jump satisfies
  \(\left|v_{a,J_a}(\tau_{J_a})\right|\ge a^{-C}e^{-\sigma a}\).

Then the same positivity estimate on two unit intervals and degree-\(O(a/\log a)\) approximation prove

$$
 \boxed{
 a^{-C'}e^{-2\sigma a}
 \le Q_{\beta a}(\mathcal G_a)
 \le C'a^{C'}e^{-2\sigma a}.
 }
 \tag{42b}
$$

For fixed polynomial-Bessel expressions, the second condition can be checked without knowing their sharp energy: a rough lower bound \(\|\mathcal G_a\|\ge e^{-Ca}\), a disk bound \(\sup|v_{a,J_a}|\le e^{Ca}\), the accepted rough coercivity, and the complex kernel estimate suffice, exactly as in (14)–(15). Multiplication by fixed-degree energy or spin polynomials changes only polynomial factors when their coefficients have polynomial size. The required nonzero boundary jump must still be proved for the chosen angular window; nonvanishing somewhere in the interior alone does not establish it.

In particular, a fixed nonzero angular polynomial-Bessel window with the stated boundary conditions and \(\sigma=4\pi\beta\) has the actual energy rate \(-8\pi\beta\). This is a criterion for such a window, not a claim that every angular expression automatically satisfies its jump condition.

## Low block, anchor, and remaining scope

All formulas (29)–(42) retain the omitted low block \(E\le10^{-3}a\) in the complete source. They do not silently replace it by the source used in the transport integral. For the fixed compensator \(w^{\mathrm B}\), the independently proved augmented-norm estimate for that block remains below \(5\), and the fixed six-anchor term remains below \(4.524\), as recorded in [window-block-transport.md](window-block-transport.md).

The full objective has the form

$$
 \mathcal J_{\beta a}(w)
 =\|P_{\Omega_{\beta a}}^{-1/2}R_\Omega\nu\|^2
 +Q(\theta)|6-z_\nu|^2 .
 \tag{43}
$$

Its second term is nonnegative, so the surviving source direction in (41) gives a valid lower bound for the full objective. That lower bound is subcap. Conversely, the individual upper bound (4) does not control the full inverse norm or the anchor coordinate.

For a source-dominated endpoint test to exceed the cap, (39) requires

$$
 \gamma>
 \frac{\kappa+
 \sqrt{\kappa^2+4(\sqrt\beta-\sqrt\kappa)^2}}2
 =.30053713320\ldots>z .
 \tag{44}
$$

Equation (2) shows that a fixed lower macroscopic window has no hidden stronger energy normalization that would circumvent this threshold. A remaining obstruction must use the signed transport contribution at a larger fixed scale, a signed combination of windows with its own energy estimate, or a different direction. No upper bound on the complete objective and no improved gap is inferred here.
