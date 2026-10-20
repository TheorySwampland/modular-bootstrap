# An all-order radial physical source estimate

There is a genuine all-order sampling theorem for the radial physical crossing space. If the **distinct** energy nodes become exponentially dense, with mesh at most $Ce^{-c\sqrt E}$ for $c>\sqrt2\pi$, then their energy derivatives control a fixed weighted norm of every finite odd thermal-jet combination. The constant is finite and independent of the jet order. This gives a finite all-order source norm for cumulative quantile rounding of a positive exactly modular input whenever its quantile nodes meet that mesh hypothesis.

The proof uses the Fourier symmetry of the physical crossing space, rather than a polynomial-degree estimate. Exponential oversampling supplies compactness; Fourier symmetry then turns a hypothetical unsampled limit into a bounded analytic function with too many critical zeros. This is a constructive sufficient condition of the type left open in the [movable cascade](movable-cascade.md).

The result does not yet give a small Newton decrement, a nonlinear all-order solve, or control of the spin-sensitive crossing space. The required mesh is a property of distinct support locations, not a consequence of large multiplicities at sparse locations. The entry was read in full. The argument below was developed with the delegated `polar_lift` analysis.

## Exact physical space

On the imaginary axis put $y=e^u$. A primary contributes

$$
k_E(u)=e^{u/2}e^{-2\pi Ee^u}.
\tag{1}
$$

The reduced partition function is invariant under $u\mapsto-u$. Its odd derivatives at $u=0$ are therefore physical crossing constraints. Define

$$
\phi_m(E)=e^{-2\pi E}L_m(4\pi E),
\qquad
\mathcal V_-=\operatorname{span}\{\phi_1,\phi_3,\ldots\},
\tag{2}
$$

where the span means finite linear combinations. The Laguerre generating function gives the exact identity

$$
k_E(u)=\operatorname{sech}(u/2)
\sum_{m\ge0}\phi_m(E)\tanh(u/2)^m.
\tag{3}
$$

Consequently,

$$
\operatorname{span}\{\partial_u^{2j+1}k_E(0):0\le j\le n\}
=\operatorname{span}\{\phi_1,\phi_3,\ldots,\phi_{2n+1}\}.
\tag{4}
$$

The triangular diagonal coefficient for the last term is $(2n+1)!/2^{2n+1}$. Thus this is precisely the radial physical sector, not the space of all polynomial times Gaussian functions.

For $F(x)=f(|x|^2/2)$ on $\mathbb R^2$, use the Fourier convention

$$
\widehat F(\xi)=\int_{\mathbb R^2}e^{-2\pi ix\cdot\xi}F(x)\,dx.
\tag{5}
$$

In energy coordinates the radial transform is

$$
(\mathcal Hf)(E')
=2\pi\int_0^\infty J_0(4\pi\sqrt{EE'})f(E)\,dE.
\tag{6}
$$

The Gaussian transform gives $\mathcal Hk(u)=k(-u)$, or equivalently $\mathcal H\phi_m=(-1)^m\phi_m$. Hence

$$
f\in\mathcal V_-\quad\Longrightarrow\quad \widehat F=-F.
\tag{7}
$$

All functions used before taking limits are Schwartz functions.

## Fourier control of the energy derivative

Write $g=f'$ and set

$$
B(g)=\int_0^\infty E^4|g(E)|^2\,dE,
\qquad K=\frac{64\pi^4}{9}.
\tag{8}
$$

**Lemma 1.** Every $f\in\mathcal V_-$ satisfies

$$
\int_0^\infty E^2|g'(E)|^2\,dE
=16\pi^4\int_0^\infty E^2|f(E)|^2\,dE
\le K B(g).
\tag{9}
$$

Indeed, $\Delta F=2g+2Eg'$. Fourier anti-invariance and Plancherel identify the squared Laplacian norm with the squared norm of $4\pi^2|x|^2F$. After canceling the radial measure factor this says

$$
\int_0^\infty |g+Eg'|^2\,dE
=16\pi^4\int_0^\infty E^2|f|^2\,dE.
\tag{10}
$$

Integration by parts cancels the $|g|^2$ term against the cross term. A second integration by parts gives the weighted Hardy inequality

$$
\int_0^\infty E^2|f|^2\,dE
\le\frac49\int_0^\infty E^4|f'|^2\,dE.
\tag{11}
$$

These identities prove (9).

The same argument supplies two elementary bounds that will also handle the origin:

$$
|f(E)|\le\frac{\sqrt{B(g)}}{\sqrt3 E^{3/2}}
\quad(E>0),
\qquad
\sup_{E\ge0}|f(E)|\le C_0\sqrt{B(g)}
\tag{12}
$$

for an absolute finite $C_0$. For the second bound, the $H^1([1,2])$ norm of $g$ is bounded by a constant times $\sqrt{B(g)}$, using (9). Thus

$$
|g(E)|\le C(1+E^{-1/2})\sqrt{B(g)}
\quad(0<E\le1).
\tag{13}
$$

Integrate this from $E$ to $1$ and use the first bound in (12) at $1$. In particular, finite signed measures at nonnegative low energy, including an atom at the threshold, act continuously on this norm.

## Exponential-mesh frame

Let $x_i$ be a strictly increasing sequence of distinct positive energies tending to infinity. It is enough to specify a tail of this sequence. Put

$$
h_i=x_{i+1}-x_i,\qquad
w_i=\int_{x_i}^{x_{i+1}}E^4\,dE.
\tag{14}
$$

Let $A_i>0$ be derivative sampling weights. In a movable-node application,

$$
A_i=\sum_{\text{nodes at energy }x_i}m_i s_i^2,
\tag{15}
$$

where $m_i$ is multiplicity and $s_i$ is the movement scale. Coincident nodes add weight in (15), but count only once in (14).

**Theorem 2.** Suppose that for some $C,\lambda>0$ and $c>\sqrt2\pi$,

$$
h_i\le Ce^{-c\sqrt{x_i}},
\qquad
A_i\ge\lambda w_i
\tag{16}
$$

for all sufficiently large $i$. Then there is a finite constant $K_Q$, depending on the specified node tail and weights but not on the jet order, such that

$$
\boxed{\quad
B(f')\le K_Q\sum_iA_i|f'(x_i)|^2
\qquad(f\in\mathcal V_-).
\quad}
\tag{17}
$$

No effective upper bound for $K_Q$ is asserted.

### Compactness

On a cell $[x_i,x_{i+1}]$, the fundamental theorem of calculus and Cauchy–Schwarz give

$$
\int_{x_i}^{x_{i+1}}E^4|g(E)|^2\,dE
\le2w_i|g(x_i)|^2
+\frac{2h_iw_i}{x_i^2}
\int_{x_i}^{x_{i+1}}E^2|g'(E)|^2\,dE.
\tag{18}
$$

For large $i$, $h_i\le x_i/2$ and $h_iw_i/x_i^2\le C_1x_i^2h_i^2$. Hence (9), (16), and (18) imply, for sufficiently large $L$,

$$
\int_L^\infty E^4|g(E)|^2\,dE
\le \frac{C_2}{\lambda}\sum_{x_i\ge L-o(1)}A_i|g(x_i)|^2
+C_3L^2e^{-2c\sqrt L}B(g).
\tag{19}
$$

A boundary cell changes only the constants.

If (17) failed, there would be $f_n\in\mathcal V_-$ with

$$
B(g_n)=1,\qquad
\sum_iA_i|g_n(x_i)|^2\longrightarrow0.
\tag{20}
$$

Equation (19) prevents weighted mass from escaping to infinity. Equation (13) gives

$$
\sup_n\int_0^\varepsilon E^4|g_n(E)|^2\,dE
\le C\varepsilon^4,
\tag{21}
$$

so it cannot escape to zero either. On every $[\varepsilon,L]$, (9) bounds the ordinary $H^1$ norm. Local compactness, followed by a diagonal subsequence and (19)–(21), gives

$$
g_n\longrightarrow g
\quad\hbox{strongly in }L^2(E^4dE),
\qquad B(g)=1.
\tag{22}
$$

The local convergence can also be taken uniform. Therefore $g(x_i)=0$ at every tail sample.

Recover

$$
f_n(E)=-\int_E^\infty g_n(t)\,dt.
\tag{23}
$$

Strong weighted convergence gives pointwise convergence of these integrals for every $E>0$. The bounds (12) give an ordinary $L^2(dE)$ majorant, including at zero. Thus $f_n\to f$ in $L^2(dE)$ and the closed Fourier eigenspace relation passes to the limit:

$$
\widehat F=-F,\qquad F(x)=f(|x|^2/2).
\tag{24}
$$

The derivative bound (9) passes by weak lower semicontinuity.

### Analytic uniqueness

Apply (18) directly to this limit, using $g(x_i)=0$. It follows that

$$
\int_L^\infty E^4|g(E)|^2\,dE
\le C L^2e^{-2c\sqrt L}.
\tag{25}
$$

Equation (23) and Cauchy–Schwarz now give the stronger decay

$$
|f(E)|\le C E^{-1/2}e^{-c\sqrt E}.
\tag{26}
$$

Set $b=c/\sqrt2$. In radial coordinates,

$$
|F(r)|\le C r^{-1}e^{-br}.
\tag{27}
$$

Together with (24), the Fourier integral therefore extends

$$
G(z)=F(z,0)
\tag{28}
$$

to a bounded holomorphic function on every strip $|\operatorname{Im}z|<s<b/(2\pi)$. Its derivative is bounded on any slightly smaller strip. The critical zeros

$$
r_i=\sqrt{2x_i},\qquad
G'(r_i)=r_i g(x_i)=0
\tag{29}
$$

are distinct. Equation (16) supplies at least $C^{-1}R e^{bR}$ of them in every sufficiently large radial interval $[R,R+1]$.

For completeness, the required strip zero condition follows from the disk condition without an additional sampling theorem. The map

$$
\zeta=\tanh\left(\frac{\pi z}{4s}\right)
\tag{30}
$$

maps $|\operatorname{Im}z|<s$ conformally to the unit disk. Jensen's formula for a nonzero bounded analytic function gives $\sum_i(1-|\zeta_i|)<\infty$ for its zeros. Since $1-\tanh(\pi r/(4s))\asymp e^{-\pi r/(2s)}$ as $r\to\infty$, a nonzero bounded analytic function on the strip must obey

$$
\sum_i e^{-\pi r_i/(2s)}<\infty.
\tag{31}
$$

For $G'$, the zero count following (29) contradicts (31) whenever $s>\pi/(2b)$. We can choose

$$
\frac{\pi}{2b}<s<\frac{b}{2\pi}
\tag{32}
$$

precisely because $b>\pi$, which is the hypothesis $c>\sqrt2\pi$. Therefore $G'\equiv0$. Decay forces $G=0$, radiality forces $F=0$, and this contradicts $B(g)=1$. Theorem 2 follows.

The proof establishes sufficiency of the strict threshold in (16); it does not claim that this threshold is sharp.

## Actual quantile source

Let $\nu$ be a positive exactly modular real spectrum with integer spin, purity $E\ge|J|$, and gap at least $g_*>0$. In each spin row let $Q^0$ be its cumulative floor rounding:

$$
Q^0_J([g_*,E])=\lfloor\nu_J([g_*,E])\rfloor.
\tag{33}
$$

Define the aggregate cumulative discrepancy

$$
H(E)=\sum_J\left(Q^0_J([g_*,E])-\nu_J([g_*,E])\right).
\tag{34}
$$

Then $H=0$ below $g_*$ and $|H(E)|\le2E+1$. Integration by parts gives

$$
\int f(E)\,d(Q^0-\nu)(E,J)
=-\int_{g_*}^\infty H(E)f'(E)\,dE.
\tag{35}
$$

Consequently,

$$
\left|\int f\,d(Q^0-\nu)\right|^2
\le B(f')\,C_H(g_*),
\qquad
C_H(g_*)=\frac4{g_*}+\frac2{g_*^2}+\frac1{3g_*^3}.
\tag{36}
$$

Here the source is the actual rounding discrepancy, not an independently chosen vector of desired moments.

**Corollary 3.** If the distinct energies and movement weights of $Q^0$ satisfy (16), then

$$
\left|\int f\,d(Q^0-\nu)\right|^2
\le C_H(g_*)K_Q
\sum_i m_i s_i^2|f'(E_i)|^2
\qquad(f\in\mathcal V_-).
\tag{37}
$$

This is an all-order radial physical source inequality. Exact modularity of $\nu$ identifies its left side with the full radial defect of $Q^0$, including the prescribed vacuum: the vacuum cancels when the two spectra are subtracted. There is no omitted vacuum residual in this application.

The corresponding finite radial source norms satisfy

$$
\sup_N b_N^{\mathsf T}G_N^{-1}b_N<\infty.
\tag{38}
$$

Equivalently, their orthogonal linear source innovations are square summable, by the fixed-base criterion in the movable-cascade note. This is a finite-norm assertion; it supplies neither a small value for (38) nor the summable nonlinear movement estimates required there.

A finite modification of the spectrum in a bounded energy interval preserves the mesh hypothesis and the finiteness conclusion. Its cumulative source correction has finite $\int |H|^2E^{-4}dE$ as long as the modified spectrum retains a positive gap. This includes the finite initialization through order proportional to $a$ already constructed in the movable-cascade note, conditional on the original tail mesh.

## A low signed source and a continuous tail

The origin can also be handled without dividing a cumulative discrepancy by $E^4$. Suppose an exactly modular signed reference $\nu$ has the desired vacuum, finite total variation on $[0,L]$, and a positive tail on $(L,\infty)$. Choose any finite integral low spectrum and cumulatively floor the positive tail row by row. Decompose

$$
Q-\nu=\sigma_{\rm low}+\sigma_{\rm tail},
\qquad
M_{\rm low}=|\sigma_{\rm low}|([0,L])<\infty.
\tag{39}
$$

The tail discrepancy has a cumulative function bounded by $2E+1$, starting at $L$. Equations (12) and (36) give

$$
\left|\int f\,d(Q-\nu)\right|
\le
\left(C_0M_{\rm low}+\sqrt{C_H(L)}\right)\sqrt{B(f')}.
\tag{40}
$$

Thus Theorem 2 yields the same finite all-order radial source conclusion whenever this tail quantile has the required mesh. A threshold atom is allowed in $\sigma_{\rm low}$; no artificial positive-energy cutoff is needed for that atom. Negative-energy polar atoms are not covered by (12) or (40). They must already cancel through the common vacuum.

A useful sufficient condition for the mesh is elementary. Suppose the positive tail marginal has a density satisfying, for all sufficiently large $E$,

$$
\rho(E)\ge K_0e^{c_0\sqrt E}
\quad\hbox{with }c_0>\sqrt2\pi.
\tag{41}
$$

For any $\sqrt2\pi<c<c_0$, an interval of length $e^{-c\sqrt X}$ starting at $X$ has input mass at least

$$
K_0e^{(c_0-c)\sqrt X}.
\tag{42}
$$

Per-row cumulative floor rounding loses at most one count on that interval per active row, hence at most $2(X+1)+1$ counts for large $X$. The lower bound in (42) eventually exceeds this loss. Every such interval therefore contains an integer node. This proves an eventual distinct-energy mesh of the form (16). In particular, a lower density estimate, rather than a degeneracy estimate at existing atoms, is sufficient.

The weight condition is automatic for a selected sequence of such tail nodes whose movement scales are bounded below by a positive constant: $w_i\asymp x_i^4h_i\to0$, while each selected node has weight bounded below. If the selected nodes approach the purity boundary and their scales vanish, the weight condition must instead be checked explicitly.

These observations apply conditionally to a positive continuous tail obtained from a signed modular completion and finite low clearing, provided the stated positivity, density, and common-vacuum hypotheses have been proved for that particular completion. They do not establish those hypotheses for an arbitrary real input.

## Actual scalar mesh after a positive boost

There is an actual-input version of the dense-mesh hypothesis after positive Lorentz smoothing. Keep the hypotheses of [spectral input](spectral-input.md): an exactly modular positive real spectrum, the canonical vacuum at $a\ge4$, and shifted gap at least $\kappa a$ for some fixed $\kappa>0$. Fix $a$, the input, and a spin row $J$. The variable-temperature estimate there, equations (29)–(30) at zero frequency, gives

$$
\left|P_{\nu,J}(y)-P_{\mu_a,J}(y)\right|
\le \operatorname{poly}(y^{-1})
\exp\left[2\pi a\left(y+\frac1{4y}\right)\right],
\qquad y\downarrow0.
\tag{43}
$$

Here $P_{\nu,J}(y)=\int e^{-2\pi yE}\,d\nu_J(E)$ and $\mu_a$ is the positive periodized S-vacuum reference. The fixed-row density estimate in [augmented reserve](augmented-reserve.md), equation (15), gives

$$
\log P_{\mu_a,J}(y)=\frac{2\pi a}{y}+O(\log(1/y)).
\tag{44}
$$

Its leading exponent exceeds the error exponent in (43). Thus (44) also holds with $\nu$ in place of $\mu_a$. For the constant feature there is no determinant or nondecay subsequence: the estimate holds for every sufficiently small $y$.

The canonical Chernoff truncation in augmented-reserve equations (19)–(21) now gives, for every fixed $0<\alpha<\beta$,

$$
\lim_{X\to\infty}
\frac{\log\nu_J([\alpha X,\beta X])}{\sqrt X}
=4\pi\sqrt{a\beta}.
\tag{45}
$$

To spell out the lower bound, choose $\alpha<z<\beta$ and a small $\delta>0$ with $[z-\delta,z+\delta]\subset(\alpha,\beta)$. At $y=\sqrt{a/(zX)}$, the thermal mass in this smaller interval retains the full exponent $2\pi\sqrt{azX}$; the two exterior tails lose a positive multiple of $\sqrt X$. Removing the Boltzmann weight gives a count exponent at least

$$
2\pi\sqrt a
\left(2\sqrt z-\frac{\delta}{\sqrt z}\right)\sqrt X
+o(\sqrt X).
$$

Let $\delta\downarrow0$ and $z\uparrow\beta$. The opposite bound follows from $N_J(\beta X)\le e^{2\pi y\beta X}P_{\nu,J}(y)$ with $y=\sqrt{a/(\beta X)}$. All thresholds may depend on $a,J,\nu,\alpha,\beta$. No assertion uniform in a growing spin is used.

Now let $w$ be an even continuous probability density supported on $[-T,T]$, with $T>0$ and $w(t)>0$ for $|t|<T$. On the scalar row a boost sends $e$ to $e\,e^{\pm2t}$. Evenness of $w$ therefore gives the exact smoothed scalar density

$$
\rho_T(E)
=\frac1{2E}\int
w\left(\frac12\log\frac E e\right)\,d\nu_0(e).
\tag{46}
$$

In particular,

$$
\boxed{\quad
\lim_{E\to\infty}\frac{\log\rho_T(E)}{\sqrt E}
=4\pi\sqrt a\,e^T.
\quad}
\tag{47}
$$

For the upper bound, (46) is at most

$$
\frac{\|w\|_\infty}{2E}
N_{\nu,0}(e^{2T}E),
$$

and the cumulative version of (45) gives the stated upper rate. For the lower bound fix $0<\epsilon<T$. Restrict the source integral to

$$
e^{2(T-\epsilon)}E
\le e\le
e^{2(T-\epsilon/2)}E.
$$

Its arguments of $w$ lie in the compact interior interval $[-T+\epsilon/2,-T+\epsilon]$, where $w$ has a strictly positive minimum. Equation (45) therefore gives lower rate $4\pi\sqrt a\,e^{T-\epsilon/2}$. Let $\epsilon\downarrow0$.

Every $c<4\pi\sqrt a\,e^T$ consequently gives an eventual lower density bound of the form (41). The scalar-row floor quantiles alone have exponentially dense **distinct** energies. Their tail movement scales can be chosen as $1/2$, so they satisfy both hypotheses of Theorem 2 whenever $\sqrt2\pi<c<4\pi\sqrt a\,e^T$. This remains true for arbitrarily small fixed $T>0$; the onset energy need not be uniform as $T\downarrow0$.

Thus the radial derivative frame and the bounded-CDF estimate for rounding the smoothed positive measure are actual-input results. The full boosted solution has the boosted polar vacuum. Replacing that polar part by a canonical single vacuum adds a separate source, which is not controlled by (36), (40), or this argument. The new dense-mesh conclusion therefore does not give a same-vacuum nonlinear completion.

## Scope of the remaining construction

The theorem concerns a proper physical subspace: the odd thermal derivatives at $x=0$. The full two-variable crossing space includes spin-sensitive polynomials. Its energy derivative samples lie on the integer-spin rows. Neither the radial Fourier estimate (9) nor the strip argument above controls that entire space.

For an arbitrary atomic exactly modular input, the existing counting estimates do not by themselves imply (16) for its unmodified floor rounding. Large multiplicities at sparse energies do not create new sample locations. Positive Lorentz smoothing can create dense continuous tails, but it also changes the polar vacuum, as explained in [asymptotic transfer](asymptotic-transfer.md). Applying (37) to its rounded positive part while keeping the original vacuum would omit that polar source. No such application is made here.

Even when (37) holds, three distinct requirements remain for an exact integral modular construction:

* A source estimate for all independent spin-sensitive physical jets.
* Quantitative smallness of the actual inherited source after initialization, rather than only finiteness of its norm.
* Nonlinear curvature and movement control throughout the infinite cascade.

The new result resolves the all-order radial sampling question under an explicit dense-support hypothesis and treats both bounded-CDF rounding error and compact low signed error. It does not change the established bound on the extremal gap.
