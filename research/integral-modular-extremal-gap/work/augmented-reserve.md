# A distant reserve for each fixed finite feature space

At fixed charge and fixed repair cutoff, exact modularity supplies arbitrarily strong finite reservoirs for the analytic repair features. The reservoir may lie arbitrarily far above the cutoff. The fixed-family proof below does not bound its location uniformly as the cutoff or feature dimension grows, and does not construct an integral modular spectrum. The later [two-row compatibility theorem](feature-compatibility.md), proved by [endpoint observation](endpoint-reserve.md), removes the row-mass compatibility condition for the full near-null and threshold-response features using only the fixed reservoir rows $J=0,1$ when $C\ge2$. The [quantitative endpoint-jet bound](quantitative-reservoir.md) and [finite-window observation theorem](endpoint-gram.md) now give these particular functions and their radius derivatives a lower Lebesgue Gram $\exp[-O(C\log(CR))]$ for every $R\ge A(C+2)^P$ at integer cutoff. Uniform actual-input thermal comparison and the cascade budget remain separate steps.

The [entry](../ENTRY.md) was read in full. This note uses the positive reference in [relative crossing](relative-crossing.md), the actual-input canonical cap in [input reserve](input-reserve.md), the convergent Gaussian identity in [spectral input](spectral-input.md), and the finite-measure inverse in [Appendix B](../input/paper/appendices/B-inversion-repair.tex). The argument below is derived here and has not received separate independent review.

## Fixed-parameter statement

Fix $a>2$, $C<\infty$, a finite set of integer rows $\mathcal J$, and a positive exactly modular real input $\nu$ with vacuum multiplicity one and a positive shifted gap. All constants in this note may depend on these fixed data and the finite feature family. In particular, $C$ does not grow in any limit below.

Let $\mathcal F$ be a finite-dimensional real space of row functions. For each $f\in\mathcal F$, write

$$
F_J(r)=f_J(r^2),\qquad J\in\mathcal J.
\tag{1}
$$

Assume the following properties.

* The $F_J$ extend to entire functions and satisfy a common bound $|F_J(z)|\le A(1+|z|)^M e^{\sigma|\operatorname{Im}z|}\|f\|$.
* The space is invariant under $r\mapsto-r$. Thus it has a basis of definite parity. Enlarging a space by its reflected image and then removing linear dependencies is allowed.
* The actual-reference thermal Gram discrepancy satisfies, as $y\downarrow0$,

    $$
    \left|\sum_{J\in\mathcal J}\int e^{-2\pi yE}f_J(E)g_J(E)\,d(\nu_J-\mu_{a,J})(E)\right|
    \le A y^{-M}\exp\!\left(\frac{\pi a}{2y}\right)\|f\|\|g\|.
    \tag{2}
    $$

Here $\|\cdot\|$ is any fixed coefficient norm on $\mathcal F$. The constants $A,M$ may change between estimates. All full-row integrals begin at the physical row edge.

These hypotheses hold for finite families of compact-band $Q$-kernel extensions, row constants, and $\mathbf1_{J=0}\sqrt E$, with their parity closure. They also hold for energy derivatives after the common multiplication by $\sqrt E$ described below. The scalar square-root factor in (2) is justified by a convergent fractional thermal derivative; it is not inserted into an otherwise divergent Fourier pairing.

**Theorem.** For every $0<\epsilon<1$ and $\delta>0$, there are arbitrarily large $R$ for which, on the finite band

$$
I_R=[(1-\epsilon)R^2,(1+\epsilon)R^2],
\qquad y_R=\frac{\sqrt a}{R},
\tag{3}
$$

the actual-input Gram obeys

$$
\boxed{\quad
\sum_{J\in\mathcal J}\int_{I_R}e^{-2\pi y_RE}|f_J(E)|^2\,d\nu_J(E)
\ge e^{(2\pi\sqrt a-\delta)R}\|f\|^2
\quad(f\in\mathcal F).
\quad}
\tag{4}
$$

The statement is useful for small $\delta$; a larger requested $\delta$ follows from a smaller one. The same conclusion, with a polynomial loss, holds for an original family contained in such a parity-invariant space.

The input measure need not have a density. Formula (4) is a reserve for the actual input, including an atomic input with real weights. It does not by itself turn those weights into integers.

## Thermal comparison

The general-height row identity from [spectral input](spectral-input.md) uses $p_x=y-ix$, $q_x=y+ix$, and $|x|\le1/2$. Its shifted-Gaussian estimate is

$$
\left|\int e^{-2\pi yE}C_U(E,J)\,d(\nu_J-\mu_{a,J})(E)\right|
\le P(a,|U|,y^{-1})
\exp\!\left[2\pi a\left(y+\frac1{4y}\right)+2\pi\sqrt{2a}|U|\right],
\tag{5}
$$

for $0<y\le1/2$. Fixed-order frequency derivatives have the same exponential rate. The exterior angular vacuum integral required by periodization is included in this estimate.

For a compact-band $Q$ extension, each frequency has norm at most $\sqrt{2C}$; products have norm at most $2\sqrt{2C}$. Keeping the subtracted constants in the kernel makes both denominator sums absolutely convergent. Thus, at fixed $a,C$, (5) gives (2) for products of $Q$ extensions and row constants. Multiplication by $E$ follows by frequency differentiation because $2E=r_+^2+r_-^2$.

For completeness, let $q$ be one such analytic feature on a fixed row and set

$$
D_q(\beta)=\int e^{-\beta E}q(E)\,d(\nu_J-\mu_{a,J})(E).
$$

Ordinary thermal convergence and polynomial growth justify

$$
\int e^{-\beta E}\sqrt E\,q(E)\,d(\nu_J-\mu_{a,J})(E)
=\frac1{2\sqrt\pi}\int_0^\infty
\frac{D_q(\beta)-D_q(\beta+t)}{t^{3/2}}\,dt.
\tag{6}
$$

This is the identity $\sqrt E=(2\sqrt\pi)^{-1}\int_0^\infty(1-e^{-tE})t^{-3/2}dt$, applied separately to the two positive measures. Absolute integrability follows after replacing $q$ by a polynomial majorant.

For $0<t<\beta$, use the derivative bound on $D_q$ supplied by frequency differentiation. For $t\ge\beta$ with $\beta+t$ below a fixed small constant, use (5) and the fact that $\pi^2a/(\beta+t)\le\pi^2a/\beta$. Above that constant, ordinary absolute thermal convergence bounds $D_q$ uniformly. These three pieces give

$$
\left|\int e^{-\beta E}\sqrt E\,q(E)\,d(\nu_J-\mu_{a,J})(E)\right|
\le A\beta^{-M}e^{\pi^2a/\beta}.
\tag{7}
$$

Since $\beta=2\pi y$, this is precisely the exponent in (2). Products of two square-root features reduce to an $E$ moment. This establishes the scalar rank extension without assuming that a Gaussian times $|r|$ has an integrable Fourier transform against the growing spectrum.

## A finite-jet observation lemma

Choose a coefficient-orthonormal basis $F_1,\ldots,F_d$ of definite parity. Independence as row-vector-valued entire functions implies that, at any fixed real point $r_0$, the functionals

$$
F\longmapsto F_J^{(k)}(r_0),\qquad J\in\mathcal J,\quad k\ge0,
$$

span the full dual space. Otherwise a nonzero linear combination would have every derivative zero on every row and hence would vanish identically. Select $d$ of these functionals and put

$$
D(r)=\det\left(F_{l,J_i}^{(k_i)}(r)\right)_{1\le i,l\le d}.
\tag{8}
$$

Then $D(r_0)\ne0$. Every determinant term has the same parity: the product of the column parities times $(-1)^{\sum_i k_i}$. Consequently $D(-r)=\pm D(r)$. Cauchy's estimate applied in fixed-radius disks also gives

$$
|D(z)|\le A(1+|z|)^M e^{\sigma_D|\operatorname{Im}z|}.
\tag{9}
$$

For every $b>0$, there are arbitrarily large $R$ with

$$
|D(R)|\ge e^{-bR}.
\tag{10}
$$

Here is a direct proof of the needed nondecay fact. If (10) failed, parity would imply $|D(x)|\le e^{-b|x|}$ for all sufficiently large positive and negative $x$. In the upper half-plane, the function

$$
H(z)=e^{i\sigma_Dz}\frac{D(z)}{(z+i)^{M+1}}
$$

is bounded and analytic by (9), and is not identically zero. Map the upper half-plane to the disk with a point where $H\ne0$ sent to its center. Jensen's formula gives a uniform lower bound for the means of $\log|H|$ on concentric circles. Its positive part is bounded; Fatou's lemma applied to the negative part therefore gives

$$
\int_{\mathbb R}\frac{\log^-|H(x)|}{1+x^2}\,dx<\infty.
\tag{11}
$$

The putative two-sided exponential decay makes this integral diverge. This proves (10). The proof is the elementary bounded-half-plane argument behind the relevant Paley–Wiener nondecay principle; no unproved quantitative Paley–Wiener estimate is needed.

Let $K=\max_i k_i$. The entries in (8) are polynomially bounded for real $R$, so (10) and the product formula for singular values imply

$$
\min_{\|v\|=1}\max_i
\left|\partial_r^{k_i}F_{v,J_i}(R)\right|
\ge e^{-bR}R^{-M}
\tag{12}
$$

after changing $M,A$ and, if necessary, increasing $R$. The harmless fixed multiplicative constant can be absorbed by taking a slightly larger $b$.

To pass from (12) to values, use finite differences of order $k_i$ with spacing $h$. On $[R-1,R+1]$, every derivative through order $K+1$ is bounded by $A R^M$, uniformly for unit $v$. If the derivative in (12) has size at least $d_R$, choose $h=c_Kd_R/(AR^M)$. Taylor's formula for the finite difference shows that at least one of its values has magnitude at least $c_Kd_Rh^{k_i}$. The first-derivative bound then preserves half that magnitude on an interval of length at least that magnitude divided by $2AR^M$. All these intervals lie in $[R-2,R+2]$ for large $R$. Integrating the square proves a bound of the form

$$
\sum_{J\in\mathcal J}\int_{R-2}^{R+2}|F_{v,J}(r)|^2\,dr
\ge A^{-1}R^{-M}d_R^{3(K+1)}.
\tag{13}
$$

For $k_i=0$, the same conclusion follows directly from the value and first-derivative bound. Since $b$ in (10) is arbitrary, (13) proves: for every $\xi>0$, there are arbitrarily large $R$ such that

$$
\sum_{J\in\mathcal J}\int_{R-2}^{R+2}|F_J(r)|^2\,dr
\ge e^{-\xi R}\|F\|^2
\quad(F\in\mathcal F).
\tag{14}
$$

The same $R$ works for every vector in the finite space. This uniformity is why a determinant, rather than a separate nondecay sequence for each feature, is used.

## Reference mass and finite-band truncation

For fixed $a>2$ and fixed integer $J$, the explicit positive S-vacuum density gives

$$
\log\left(\frac{d\mu_{a,J}(r^2)}{dr}\right)
=4\pi\sqrt a\,r+O(\log r),\qquad r\longrightarrow\infty.
\tag{15}
$$

The leading cosh product dominates the null-subtraction terms because $\sqrt a>\sqrt{a-2}$. The estimate is uniform over the finite row set. At $y_R=\sqrt a/R$,

$$
-2\pi y_Rr^2+4\pi\sqrt a\,r
=2\pi\sqrt a\,R-2\pi y_R(r-R)^2.
\tag{16}
$$

Combining (14)–(16) gives, along its sequence of $R$,

$$
G_{\mu_a}(y_R)\succeq
\exp[(2\pi\sqrt a-\xi-o(1))R]I.
\tag{17}
$$

Meanwhile (2) gives

$$
\|G_\nu(y_R)-G_{\mu_a}(y_R)\|
\le\exp[(\pi\sqrt a/2+o(1))R].
\tag{18}
$$

Thus the full-row actual Gram retains (17) for sufficiently small $\xi$.

It remains to locate that reserve in a finite band. The canonical cap is $P_\nu(it)\le A t^{-1}e^{2\pi a/t}$ for small $t$. With $u=1+\epsilon$, applying it at $t=y_R/\sqrt u$ gives

$$
\int_{E\ge uR^2}e^{-2\pi y_RE}\,d\nu
\le\operatorname{poly}(R)
\exp\left\{2\pi\sqrt a\,R[2\sqrt u-u]\right\}.
\tag{19}
$$

For $u=1-\epsilon$, the same expression bounds the lower tail by taking $t=y_R/\sqrt u>y_R$. Since

$$
2\sqrt u-u=1-(\sqrt u-1)^2,
$$

both tails lose a strictly positive multiple of $R$ from the peak. Polynomially growing features cause only a polynomial prefactor and an $o(R)$ exponent correction: absorb a fixed power of $E$ using a temperature displacement $y_R/R$ and repeat the same cap estimate. Uniformly on the unit coefficient sphere,

$$
G_{\nu,\mathbb R_+\setminus I_R}(y_R)
\preceq\exp[(2\pi\sqrt a-c_\epsilon+o(1))R]I,
\tag{20}
$$

where any fixed constant strictly smaller than

$$
2\pi\sqrt a\min\{(\sqrt{1+\epsilon}-1)^2,(1-\sqrt{1-\epsilon})^2\}
\tag{21}
$$

is valid for all sufficiently large $R$. Choose $\xi$ smaller than $\delta$, $c_\epsilon$, and $3\pi\sqrt a/2$, with a strict margin. Subtract (18) and (20) from (17). After increasing $R$ again, this proves (4).

## Repair and threshold feature

For a near-null vector $f\in\mathcal D_{C,\eta}$, $h=(P_C-I)^{-1}f$ has bounded norm and the extended feature is

$$
\widetilde f_J(E)=q_{h,J}(E)+12\mathbf1_{J=0}\sqrt E\,\langle g,h\rangle.
\tag{22}
$$

The cosine kernel gives the required entire bound in $r$. Indeed $|\operatorname{Im}\sqrt{z^2\pm J}|\le|\operatorname{Im}z|+\sqrt{|J|}$; the subtraction in each denominator term supplies its summable quadratic factor. The remaining dependence on $z$ is polynomial. The parity closure consists of the even $Q$ components and at most one odd scalar function $\mathbf1_{J=0}r$.

The even $Q$ map itself is injective on the near-null space. If $q_h$ vanished on every band row, then

$$
\langle h,R_Ch\rangle=12|\langle g,h\rangle|^2\ge0,
$$

whereas $h\in\mathcal D_{C,\eta}$ implies $\langle h,R_Ch\rangle\le-(1-\eta)\|h\|^2$. Thus $h=0$. This confirms that the finite-family statement is not empty after restricting to the band rows.

The threshold feature also has the needed structure. Let $\mathcal I_C$ be the bounded finite-measure inverse and define, for a fixed input row,

$$
\eta_J(E)=[R_{\cdot,J}(\cdot,E)\,d\omega]_{\le C},
\qquad
z_{C,J}(E)=c_J-t(\mathcal I_C\eta_J(E)).
\tag{23}
$$

For input inside the band, this equals $t(\mathcal I_C\delta_{(E,J)})$ by the inverse identity; (23) gives its exterior extension. The map $\eta_J(r^2)$ is entire in total variation and is an even analytic kernel contribution plus $r$ times a scalar coefficient in row $J=0$. The scalar output edge is integrable because these contributions vanish there at least as $E_{\mathrm{out}}$ and $\sqrt{E_{\mathrm{out}}}$, respectively.

Both $\mathcal I_C$ and $t$ are bounded on the finite-measure space. Applying them preserves the entire bound and parity decomposition. This does not assume that $t$ is bounded on the Hilbert space. On the absolutely continuous subspace, the bounded functional $t\mathcal I_C$ is represented by an $L^\infty(d\omega)$ function. Its scalar $d\omega_0$ mass need not be finite, but its first and square-root weighted moments are finite. Those are exactly the moments needed for the subtracted $Q$ representation and rank term. Therefore the convergent frequency proof of (2), including (6), applies to (23). Adding this one feature and row constants to (22), then removing dependencies, is covered by (4).

For node-motion applications, differentiate the desired constraints in energy. An energy derivative of $\cos(A\sqrt{E\pm J})$ has the convergent representation

$$
\frac{d}{dE}\cos(A\sqrt{E\pm J})
=-\frac{A^2}{2}\int_0^1\cos(tA\sqrt{E\pm J})\,dt.
\tag{24}
$$

Hence energy derivatives of the even analytic pieces remain in the same compact-frequency class. Multiplication of all derivatives by $r=\sqrt E$ removes the possible scalar $1/r$ term. This enlarged derivative family consists of odd entire analytic pieces and row constants, and (6) controls its Gram comparison. Apply (4) after removing derivative dependencies. Since $E\asymp R^2$ on $I_R$, dividing back by $r$ costs only $O(R^2)$ in the Gram lower bound. Directions that are constant in each row have zero energy derivative and must be handled as mass constraints; they cannot be declared movable by this argument.

## Exact finite integer design

The derivative reserve has a concrete consequence. Fix a finite vector of constraints $\Phi=(\phi_1,\ldots,\phi_d)$ from the class above, and suppose that its derivatives are linearly independent as row functions. Equivalently, no nonzero linear combination of the constraints is constant in energy on every selected row. If such relations exist, first choose a basis modulo row constants and retain the resulting compatibility conditions explicitly.

There is a sequence of finite intervals $I_n=I_{R_n}$, with $R_n\to\infty$ and relative widths $\epsilon_n\downarrow0$, on which the unweighted derivative Gram satisfies

$$
G_n=\sum_J\int_{I_n}\Phi'_J(E)\Phi'_J(E)^T\,d\nu_J(E),
\qquad
\lambda_{\min}(G_n)\ge e^{4\pi\sqrt a R_n-o(R_n)}.
\tag{25}
$$

Indeed, apply (4) to the multiplied derivative family, divide by $E\le(1+\epsilon_n)R_n^2$, and remove the thermal weight by its minimum inverse value $e^{2\pi y_{R_n}(1-\epsilon_n)R_n^2}$. Take the determinant sequence sufficiently far out for each $n$. The polynomial loss and the successive small exponential losses combine into $o(R_n)$.

Write $m_{n,J}=\nu_J(I_n)$ and choose $M_{n,J}$ to be a nearest nonnegative integer. The canonical cap optimized at the upper endpoint gives

$$
\sum_JM_{n,J}\le e^{4\pi\sqrt a R_n+o(R_n)}.
\tag{26}
$$

For each row of positive mass, scale its restricted measure to the integer mass $M_{n,J}$ and place $M_{n,J}$ unit atoms at cumulative quantiles. Rows with $M_{n,J}=0$ contribute nothing. The resulting integer measure $\rho_n^0$ has cumulative discrepancy at most one from the scaled measure. Scaling changes any polynomially bounded test integral by at most half its supremum. Integration by parts therefore gives, for every fixed feature and every entry of its derivative Gram,

$$
\left|\int H\,d(\rho_n^0-\nu|_{I_n})\right|
\le\operatorname{poly}(R_n),
\quad
H=\phi_l\ \text{or}\ H=\phi'_l\phi'_k.
\tag{27}
$$

All variation bounds are polynomial because the family is fixed and its real derivatives have polynomial growth. Consequently the unit-node Gram

$$
\widehat G_n=\sum_i g_i g_i^T,
\qquad g_i=\Phi'_{J_i}(E_i),
\tag{28}
$$

retains (25).

Let a target vector $T_n$ satisfy

$$
\left|T_n-\sum_J\int_{I_n}\Phi_J(E)\,d\nu_J(E)\right|
\le\operatorname{poly}(R_n).
\tag{29}
$$

This permits any fixed preceding moment defect. If the original family has row-constant relations, $T_n$ must satisfy those relations with the selected integer counts $M_{n,J}$. Energy movements cannot repair a failure of that compatibility condition.

Put $b_n=T_n-\int\Phi\,d\rho_n^0$ and parameterize the node movements by

$$
\Delta_i(z)=g_i^T\widehat G_n^{-1}z.
\tag{30}
$$

The map

$$
\mathcal M_n(z)=\sum_i\bigl[\Phi_{J_i}(E_i+\Delta_i(z))-\Phi_{J_i}(E_i)\bigr]
$$

has derivative equal to the identity at zero. Let $L_n=\lambda_{\min}(\widehat G_n)$ and let $B_n,H_n$ be polynomial bounds for $|\Phi'|$ and $|\Phi''|$ on a unit enlargement of the interval. Then

$$
\max_i|\Delta_i(z)|\le B_nL_n^{-1}|z|,
\qquad
\sum_i|\Delta_i(z)|^2=z^T\widehat G_n^{-1}z\le L_n^{-1}|z|^2.
\tag{31}
$$

Cauchy–Schwarz in the derivative formula gives

$$
\|D\mathcal M_n(z)-I\|\le H_nL_n^{-1}|z|.
\tag{32}
$$

For large $n$, the map $z\mapsto b_n-[\mathcal M_n(z)-z]$ is a contraction of the ball $|z|\le2|b_n|$ into itself; the zero-target case is immediate. Its fixed point yields an integer measure $\rho_n$ with the same row counts and

$$
\boxed{\quad
\int\Phi\,d\rho_n=T_n,
\qquad
\max_i|\Delta_i|\le e^{-4\pi\sqrt a R_n+o(R_n)}.
\quad}
\tag{33}
$$

Every node remains in a vanishing enlargement of the remote interval and far above every spin edge. Combining (26) and (31) also gives

$$
\sum_i|\Delta_i|\le2|b_n|\sqrt{\frac{\sum_JM_{n,J}}{L_n}}
\le e^{o(R_n)}.
\tag{34}
$$

The total node movement need not tend to zero; only the displayed subexponential bound is proved. The cumulative-quantile part costs at most a polynomial in $R_n$ in one-dimensional transport after the row mass defects are placed at an endpoint. Thus the entire balanced reservoir discrepancy has transport cost at most $e^{o(R_n)}$.

This is an exact integer design for an arbitrary fixed compatible set of the specified feature moments. It uses the actual modular input and can absorb a fixed defect from a lower block. It makes no assertion that nearest integer row counts automatically satisfy all row-constant relations in a particular deflation problem.

## Remaining step

The theorem supplies arbitrarily large reserves for every fixed finite collection of full near-null and threshold features. With row-constant compatibility made explicit, (33) turns the derivative reserve into an exact finite integer design. For $C\ge2$, [endpoint observation](endpoint-reserve.md) proves that the derivatives of these particular response features are independent already on the fixed rows $J=0,1$. As explained in [feature compatibility](feature-compatibility.md), no mass compatibility condition remains in that application, provided ordinary row masses are not imposed as extra moments. This removes the specific objection that a distant actual-input reservoir might have no quantitatively usable mass in those directions.

For the actual near-null and threshold family, the later [finite-window theorem](endpoint-gram.md) removes the ineffective Lebesgue observation step: at integer $C$, every $R\ge A(C+2)^P$ works on a fixed relative interval, with lower normalized Gram $\exp[-O(C\log(CR))]$, including the derivative Gram needed for node movements. A uniform bound for the full actual-input reservoir still requires this estimate to be carried through the thermal comparison and finite-band tail truncation, with the charge and preceding defect tracked. Its inverse loss alone is too large for the current cascade budget. Neither result shows that an infinite sequence of integer node corrections converges while preserving the gap, local finiteness, all-temperature convergence, and exact modularity. A construction that moves its unresolved defect to progressively higher unfrozen reservoirs must still establish those properties. No value or new lower bound for $\gamma_{\mathbb Z}$ is asserted here.
