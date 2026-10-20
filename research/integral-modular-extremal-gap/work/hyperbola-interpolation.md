# Hyperbola interpolation and phase quantization

Integer quantile nodes on the physical spin hyperbolas admit a useful Fourier description after subtracting a common modular vacuum completion. Their cumulative rounding error is bounded, so its rapidity derivative is tempered even though the original Cardy measure is not. This gives an exact Gaussian regularization and permits selected Maass cusp coefficients to be inserted by changing the quantile phase.

The remaining modularity condition is concrete: the continuous rapidity discrepancy on row \(J\) must be a finite sum of divisor translates of the discrepancy on row one, and the scalar row must satisfy the accompanying Eisenstein scattering equation. These conditions are not solved here. This note constructs integral nodes with prescribed cusp spectral atoms, not an admissible modular seed or a new bound on \(\gamma_{\mathbb Z}\).

The [entry](../ENTRY.md) was read in full. The bounded-cumulative heat lemma, phase construction, and their combination below are new deductions in this exploration. The automorphic Fourier normalization is taken from primary sources cited where used. No separate independent review was commissioned.

## Common vacuum subtraction

Write \(a=(c-1)/12\), \(\tau=x+iy\), and use the reduced weight-zero partition function. Its full vacuum is

$$
V_a(x,y)=\sqrt y\left[
e^{2\pi ay}-2\cos(2\pi x)e^{2\pi(a-1)y}
+e^{2\pi(a-2)y}\right].
\tag{1}
$$

Fix a modular reference with this vacuum,

$$
P_a(\tau)=V_a(\tau)+\sqrt y
\sum_{J\in\mathbb Z}e^{2\pi iJx}
\int_{|J|}^{\infty}e^{-2\pi yE}\,dR_J(E).
\tag{2}
$$

The reference primary measures may be signed. Their weighted absolute sum must converge at every \(y>0\). Any regularized Poincaré construction used for (2) must supply these properties; they are not consequences of the formal notation. In particular, no positive reference with the desired gap is assumed.

Let \(\mu_J\) be prospective positive integral atomic measures supported on

$$
E\ge\max\{g,|J|\},
\tag{3}
$$

where \(g>0\) is the desired shifted gap. Suppose they have finite counts on bounded energy intervals and a convergent total thermal sum. Set

$$
D_J=\mu_J-R_J,\qquad
B_J(E)=D_J([|J|,E]),\qquad
C_J=\sup_{E\ge|J|}|B_J(E)|.
\tag{4}
$$

The construction below requires \(C_J<\infty\). The candidate minus its reference is the vacuum-free function

$$
F(\tau)=\sqrt y\sum_{J\in\mathbb Z}e^{2\pi iJx}
\int_{|J|}^{\infty}e^{-2\pi yE}\,dD_J(E).
\tag{5}
$$

Modularity of the candidate is precisely modularity of \(F\). The full four-term vacuum in (1) has already cancelled before any subsequent operation.

Stieltjes integration by parts, including an atom at \(E=|J|\), gives

$$
\int_{|J|}^{\infty}e^{-2\pi yE}\,dD_J(E)
=2\pi y\int_{|J|}^{\infty}B_J(E)e^{-2\pi yE}\,dE,
\qquad
\left|\int e^{-2\pi yE}\,dD_J\right|
\le C_Je^{-2\pi |J|y}.
\tag{6}
$$

Thus a bounded cumulative error controls the entire thermal row, independently of the very large positive and negative variations of its two summands.

## Rapidity heat

For \(J\ne0\), put \(j=|J|\) and

$$
E=j\cosh u,\quad u\ge0,\qquad
\mathcal B_J(u)=B_J(j\cosh u).
\tag{7}
$$

The signed rapidity distribution is \(d\mathcal B_J\), with its endpoint jump included. It is tempered: on a rapidly decreasing even test function its action is

$$
\langle d\mathcal B_J,\varphi\rangle
=-\int_0^\infty \mathcal B_J(u)\varphi'(u)\,du.
\tag{8}
$$

This formula remains meaningful when integrating the two raw Cardy measures against a Schwartz function separately would diverge.

Let \(G_\epsilon(u)=(4\pi\epsilon)^{-1/2}e^{-u^2/(4\epsilon)}\). Define

$$
\mathcal B_{J,\epsilon}(u)
=\int_0^\infty
\left[G_\epsilon(u-v)-G_\epsilon(u+v)\right]\mathcal B_J(v)\,dv.
\tag{9}
$$

The kernel is nonnegative for \(u,v\ge0\) and has integral at most one. Consequently

$$
\|\mathcal B_{J,\epsilon}\|_\infty\le C_J.
\tag{10}
$$

The derivative \(d\mathcal B_{J,\epsilon}\) is the Neumann heat evolution of the signed rapidity distribution. Formula (9) handles an edge atom correctly: \(m\delta_{E=j}\), whose cumulative function is \(m\), evolves to \(m\,\operatorname{erf}(u/(2\sqrt\epsilon))\).

For \(J=0\), let \(m_0=D_0(\{0\})\) and use \(u=\log E\) on \(E>0\). Convolve the bounded function \(B_0(e^u)\) with the full-line Gaussian. Its limit at \(u=-\infty\) remains \(m_0\); its derivative describes the positive-energy part, while the atom \(m_0\delta_0\) stays fixed. This also contracts the norm in (4).

Let \(F_\epsilon\) be (5) with these evolved residuals. Equation (6) remains valid uniformly in \(\epsilon\). With the positive hyperbolic Laplacian

$$
\Delta_{\mathbb H}=-y^2(\partial_x^2+\partial_y^2),
\tag{11}
$$

the elementary kernel satisfies

$$
\left(\Delta_{\mathbb H}-\frac14\right)
\left[\sqrt y\,e^{2\pi iJx-2\pi jy\cosh u}\right]
=-\partial_u^2
\left[\sqrt y\,e^{2\pi iJx-2\pi jy\cosh u}\right].
\tag{12}
$$

For \(J=0\), replace \(j\cosh u\) by \(e^u\); the same identity holds. The threshold term \(\sqrt y\) has eigenvalue \(1/4\). Integration by parts therefore proves

$$
\partial_\epsilon F_\epsilon
=-\left(\Delta_{\mathbb H}-\frac14\right)F_\epsilon.
\tag{13}
$$

There are two distinct global scopes.

* If
    \[
    \sum_{J\in\mathbb Z}C_Je^{-s|J|}<\infty
    \quad\text{for every }s>0,
    \tag{14}
    \]
    then \(F_\epsilon\to F\) locally uniformly as \(\epsilon\downarrow0\). Hence modularity of \(F_{\epsilon_n}\) along any sequence \(\epsilon_n\downarrow0\) is sufficient for modularity of \(F\).
* If the stronger bound
    \[
    C_J\le C(1+|J|)^p,\qquad p\ge0,
    \tag{15}
    \]
    holds, then \(F\) is modular if and only if every \(F_\epsilon\) is modular.

For the second assertion, (6) and (10) give, uniformly in \(\epsilon\ge0\),

$$
|F_\epsilon(x+iy)|
\le C'\left(\sqrt y+y^{-p-1/2}\right).
\tag{16}
$$

The row formula is a classical solution of (13) for \(\epsilon>0\), with locally uniform initial limit. For any modular transformation \(\gamma\), both \(F_\epsilon(\gamma\tau)\) and \(F_\epsilon(\tau)\) solve the same equation because \(\Delta_{\mathbb H}\) is isometry invariant. Their growth is at most exponential in hyperbolic distance, uniformly on bounded heat-time intervals. Uniqueness in this class follows from the maximum principle using a barrier \(e^{L\epsilon}\cosh^k d_{\mathbb H}(i,\tau)\), with \(k\) larger than the growth exponent and \(L\) sufficiently large. If \(F\) is modular, the difference has zero initial value, so it vanishes. The converse follows by the local limit.

The polynomial hypothesis in this equivalence matters. Merely subexponential growth of \(C_J\) can yield growth such as \(e^{A/y}\) near the real boundary, outside this uniqueness argument. Under (14) alone, the sufficient limiting test remains valid; an unconditional identification with the global automorphic heat semigroup is not asserted.

Heat must act on the signed residual after (2) has been subtracted. A raw positive Cardy density grows roughly as \(\exp(Ae^{u/2})\) in rapidity, whose Gaussian convolution diverges for every positive heat time. Applying (9) separately to the positive candidate, reference, or polar vacuum would invalidate the construction.

## Integral node with a prescribed phase

Fix one nonzero row. On a sufficiently high tail suppose the reference has a positive smooth rapidity density \(N'_J(u)\), with \(N_J(u)\to\infty\). A finite initial segment may be treated separately. Choose a bounded smooth phase \(\theta_J\) so that

$$
q_J(u)=N_J(u)+\theta_J(u)
\tag{17}
$$

is strictly increasing on the tail. Place one atom at every solution of \(q_J(u)\in\mathbb Z\), counting only successive crossings after a chosen starting point. The resulting counting function is

$$
Q_J(u)=\lfloor q_J(u)\rfloor-\lfloor q_J(u_*)\rfloor.
\tag{18}
$$

It has exact positive integer jumps and locally finite support. The associated energy nodes are \(E=j\cosh u\), so their spin is exactly the prescribed integer \(J\). Starting above the desired gap enforces (3).

Let \(\psi(s)=\{s\}-1/2\), regarded as a periodic integrable function. On the tail the cumulative discrepancy has the form

$$
\mathcal B_J(u)
=\theta_J(u)-\frac12-\psi(q_J(u))+c_J,
\tag{19}
$$

where \(c_J\) depends on the initial segment. In particular, it is bounded. Finite initial modifications add compactly supported distributions and constants to this formula. Their cosine transforms are smooth and do not add nonzero-frequency spectral atoms.

Here is a condition that separates the phase from the rapid oscillations of the rounding noise:

$$
\int_{u_*}^{\infty}(1+u)^m
\left[
\frac1{q'_J(u)}
+\frac{|q''_J(u)|}{q'_J(u)^2}
\right]du<\infty
\quad\text{for every integer }m\ge0.
\tag{20}
$$

It holds for the usual smooth Cardy tails and any bounded phase with bounded first two derivatives, once monotonicity begins. It is an explicit hypothesis on the reference density; a coarse lower bound on interval masses alone does not imply it.

To prove its consequence, choose a bounded periodic primitive \(\Psi'=\psi\). Then, in distributions,

$$
\psi(q_J(u))
=\left(\frac{\Psi(q_J(u))}{q'_J(u)}\right)'
+\frac{\Psi(q_J(u))q''_J(u)}{q'_J(u)^2}.
\tag{21}
$$

After a smooth tail cutoff, both functions on the right have all polynomially weighted \(L^1\) norms finite by (20). Their Fourier transforms are smooth. Differentiating (19) multiplies that transform by a frequency, so the noise contributes a smooth, polynomially bounded function, rather than a delta mass. Finite-segment corrections have the same smooth-transform property.

Choose finitely many positive frequencies and real amplitudes,

$$
\theta_J(u)=\frac12+\chi_J(u)
\sum_r c_J(r)\frac{\sin(ru)}r,
\tag{22}
$$

where \(\chi_J=1\) on the tail and the starting point is chosen so that (17) is increasing. The cosine transform of the resulting signed rapidity discrepancy is then

$$
\beta_J(t):=\frac2\pi\,\mathcal C(d\mathcal B_J)(t)
=\sum_r c_J(r)\delta(t-r)+R_J^{\mathrm{sp}}(t),
\qquad t>0,
\tag{23}
$$

with \(R_J^{\mathrm{sp}}\) smooth and polynomially bounded. Superscript “sp” distinguishes this spectral remainder from the reference measure \(R_J\) in (2). The delta coefficients in (23) are exact; they are not a finite-jet approximation.

The cosine-transform convention is fixed by

$$
K_{it}(z)=\int_0^\infty e^{-z\cosh u}\cos(tu)\,du,
\qquad
\int e^{-2\pi yE}\,dD_J(E)
=\left\langle\beta_J(t),K_{it}(2\pi jy)\right\rangle.
\tag{24}
$$

The first identity is the [DLMF Bessel representation](https://dlmf.nist.gov/10.32.E9). For bounded-cumulative distributions, the second follows by cosine inversion against the even Schwartz function \(e^{-2\pi jy\cosh u}\), with the endpoint convention inherited from (8). Heat multiplies \(\beta_J(t)\) by \(e^{-\epsilon t^2}\).

For a phase chosen from finitely many actual even Maass cusp forms \(u_n\), write

$$
u_n(x+iy)=\sqrt y\sum_{J\ne0}
a_n(J)K_{ir_n}(2\pi|J|y)e^{2\pi iJx},
\quad a_n(1)=1,\quad a_n(-J)=a_n(J),
\tag{25}
$$

and set

$$
c_J(r)=\sum_{n:r_n=r}b_n a_n(J).
\tag{26}
$$

Equations (22)–(23) then insert genuine common cusp columns into every row while preserving exact integrality of the nodes. This is a parity-even construction subclass, which is permitted by the original problem; parity is not being imposed as a necessary property of all spectra. Frequencies shared by several cusp forms retain the aggregate vector in (26). No assumption of simple Laplace spectrum is used, and the spin-one row alone cannot distinguish such a degeneracy.

For each fixed row, finite phase amplitudes are dominated by the Cardy derivative on a sufficiently high tail. This does not by itself give the uniform polynomial bound (15), because removing the initial reference mass can make \(C_J\) large. Global thermal convergence, (14), and any stronger uniform estimates must be checked for the selected tails and reference.

## Common continuous coefficient

For an explicit parity-even sufficient construction, define

$$
\Xi(s)=\pi^{-s/2}\Gamma(s/2)\zeta(s),\qquad
\mathcal E_t(\tau)=\frac{\Xi(1+2it)}2
E(\tau,\tfrac12+it),
\tag{27}
$$

where \(E(\tau,s)\) is the ordinary Eisenstein series normalized to have leading constant term \(y^s\). Its expansion is

$$
\begin{aligned}
\mathcal E_t(x+iy)
={}&\frac{\sqrt y}{2}
\left[\Xi(1+2it)y^{it}+\Xi(1-2it)y^{-it}\right]\\
&+\sqrt y\sum_{J\ne0}
\tau_{it}(|J|)K_{it}(2\pi|J|y)e^{2\pi iJx},\\
\tau_{it}(j)
={}&\sum_{d\mid j}e^{it\log(j/d^2)}.
\end{aligned}
\tag{28}
$$

The divisor set pairs \(d\) with \(j/d\), so \(\tau_{it}(j)\) is real and even in \(t\), and \(\tau_{it}(1)=1\). This normalization follows from equation (1.2) of [Goldfeld–Stade–Woodbury](https://www.math.columbia.edu/~goldfeld/EisensteinSeries_FirstCoefficient.pdf). Its use for reduced CFT partition functions is consistent with the cusp and Eisenstein decomposition in [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, section 4 and appendix A](https://arxiv.org/html/2107.10744v2).

The exact condition for the smooth remainders in (23) to come from one continuous Eisenstein coefficient is

$$
\boxed{
R_J^{\mathrm{sp}}(t)
=\tau_{it}(|J|)A(t),\qquad
A(t)=R_1^{\mathrm{sp}}(t),\qquad
R_{-J}^{\mathrm{sp}}=R_J^{\mathrm{sp}}.
}
\tag{29}
$$

No division by a potentially vanishing higher-spin coefficient is required.

There is an equivalent condition retaining the actual staircase atoms. Let \(D_J^{\mathrm e}\) be the probability-normalized even extension of the rapidity discrepancy:

$$
\langle D_J^{\mathrm e},\varphi\rangle
=\frac12\int_0^\infty
[\varphi(u)+\varphi(-u)]\,d\mathcal B_J(u),
\qquad
W_J=D_J^{\mathrm e}
-\frac12\sum_r c_J(r)\cos(ru)\,du.
\tag{30}
$$

An edge atom is left as a single atom at zero by this convention. Fourier transformation of (29) gives

$$
\boxed{
W_J(u)=\sum_{d\mid |J|}
W_1\!\left(u+\log\frac{|J|}{d^2}\right)
}
\tag{31}
$$

as an identity of tempered distributions on the whole rapidity line. For a prime \(p\), it reads

$$
W_p(u)=W_1(u+\log p)+W_1(u-\log p).
\tag{32}
$$

Indeed, translation multiplies the Fourier transform by \(e^{it\log(j/d^2)}\); the divisor sum is (28). Formula (31) is a coupled equation for the quantile phases and the locations of every integer atom. Matching a finite set of moments, smoothing the rows independently, or inserting the common cusp atoms does not enforce it.

The scalar row is an additional equation. For the cusp-plus-Eisenstein ansatz with no extra constant or exceptional component, it is

$$
\boxed{
\int_0^\infty e^{-2\pi yE}\,dD_0(E)
=\frac12\int_0^\infty A(t)
\left[\Xi(1+2it)y^{it}
+\Xi(1-2it)y^{-it}\right]dt.
}
\tag{33}
$$

The bracket must be combined before taking \(t\to0\); its two apparent poles cancel. When \(A\) extends smoothly to \(t=0\) and has polynomial growth, this also implies the useful endpoint constraint

$$
D_0(\{0\})=\frac{\pi}{4}A(0).
\tag{34}
$$

To see it, divide the scalar Fourier coefficient by \(\sqrt y\) and let \(L=\log y\to\infty\). Since \(\Xi(1+2it)=1/(2it)+O(1)\), the singular part of (33) is \(\tfrac12\int_0^\infty A(t)\sin(tL)/t\,dt\). Its limit is \(\pi A(0)/4\); the remaining combined integrand has an integrable Fourier amplitude and tends to zero. The left side tends to the threshold atom by (6) and local finiteness. For a positive target gap, \(\mu_0(\{0\})=0\), so (34) fixes \(A(0)=-4R_0(\{0\})/\pi\).

An extra automorphic constant or another spectral component requires its own scalar term and the corresponding heat multiplier. It cannot be silently absorbed into (33). This note uses the displayed ansatz as a sufficient interface, not an assertion that every admissible residual has precisely this spectral class.

## Sufficient construction criterion

Suppose the integral nodes satisfy (3)–(4) and (14), their nonzero-row transforms have (23), and the common coefficients satisfy (26) and (29). Impose the scalar identity (33) with the same coefficients. In addition, require that for every \(\epsilon>0\) the expansion

$$
F_\epsilon(\tau)
=\sum_n b_ne^{-\epsilon r_n^2}u_n(\tau)
+\int_0^\infty e^{-\epsilon t^2}A(t)\mathcal E_t(\tau)\,dt
\tag{35}
$$

converges locally normally and has the scalar coefficient of the scalar residual heat evolution. This last condition is automatic if (33) can be differentiated and evolved under (13) with justified convergence; it is otherwise part of the required scalar check.

Then (24) and (28) identify every Fourier row of the rowwise heat evolution with (35). The right side is modular, so each \(F_\epsilon\) is modular. The local limit under (14) proves that \(F\), and hence \(V_a+\mu\), is modular. Positivity, integrality, uncensored support, the gap, and thermal convergence were enforced before this final step. This is an exact sufficient criterion with the canonical vacuum unchanged.

For the finite cusp phase construction, the unresolved part is therefore the coupled distributional equation (31), together with (33), its endpoint constraint, and the stated convergence. A freely chosen phase on each row generally fails these equations. Extending (22) to infinitely many cusp frequencies would require new control of phase regularity, monotonicity, the transformed noise, and spectral convergence; none of those follows from the finite construction.

The all-row density estimate in [uniform row mass](uniform-row.md) may help supply smooth positive tails with fine quantile spacing after a positive Lorentz smoothing. It does not alone supply the derivative condition (20), and that smoothing changes the polar vacuum. It therefore cannot be substituted directly for the canonical reference in (2) without a separate vacuum restoration.

## Atomic consequence and scalar limit

There is a substantial rigidity in (31) when every nonzero reference row is locally absolutely continuous in rapidity and only finitely many cusp columns have been inserted. Write \(\mu_J^{\mathrm e}\) and \(R_J^{\mathrm e}\) for their probability-normalized even extensions. Taking the atomic and absolutely continuous parts of (31) separately gives the exact identities

$$
\boxed{
\mu_J^{\mathrm e}(u)
=\sum_{d\mid j}
\mu_1^{\mathrm e}\!\left(u+\log\frac{j}{d^2}\right),
\qquad j=|J|,
}
\tag{36}
$$

and

$$
R_J^{\mathrm e}(u)
=\sum_{d\mid j}
R_1^{\mathrm e}\!\left(u+\log\frac{j}{d^2}\right)
+\frac12\sum_n b_n
\left[\tau_{ir_n}(j)-a_n(J)\right]\cos(r_nu)\,du.
\tag{37}
$$

These statements use uniqueness of the atomic and absolutely continuous parts of locally finite signed measures; only finitely many translations occur for each row. Thus (37) is already a restrictive identity for the chosen reference, before any quantile phase is solved.

A row-one atom of multiplicity \(w\) at rapidity \(v\ge0\) consequently generates, on every positive or negative row of absolute spin \(j\), the divisor family

$$
E_{j,d}(v)
=\frac12\left[
\left(\frac jd\right)^2e^v+d^2e^{-v}
\right],\qquad d\mid j,
\tag{38}
$$

with multiplicity \(w\) for each divisor; coincident energies have their multiplicities added. This is the nonzero-spin part of a Narain lattice of radius \(e^{v/2}\), multiplied by \(w/2\). The assertion includes \(v=0\) and coincident divisor pairs, using the endpoint convention in (30). Finite smooth cusp phases do not release the atomic spectrum from this structure.

It is tempting to complete each such lattice by its scalar atoms and infer a contradiction from arbitrarily light states. The primitive calculation supports that inference for a finite number of generators, but the infinite Cardy sum is not interchangeable with scalar completion under the present hypotheses.

The exact scalar kernel makes the problem visible. Define

$$
\vartheta(s)=\sum_{n\ge1}e^{-\pi n^2s},
\qquad
K_y(u)=\vartheta(ye^u)+\vartheta(ye^{-u})
-\frac{\cosh(u/2)}{\sqrt y}+\frac12.
\tag{39}
$$

For every fixed \(y>0\), this is an even Schwartz function. The theta transformation gives, as \(u\to+\infty\),

$$
K_y(u)
=-\frac{e^{-u/2}}{2\sqrt y}
+O_y\!\left(e^{u/2-c_y e^u}\right),
\qquad c_y>0,
\tag{40}
$$

and the same decay holds after any fixed number of derivatives. Mellin transformation, or the theta transformation followed by an absolutely convergent integral on \(e^u\ge1\), gives

$$
\widehat K_y(t)
=\Xi(1+2it)y^{it}+\Xi(1-2it)y^{-it},
\quad
\widehat f(t)=\int_{\mathbb R}e^{-itu}f(u)\,du.
\tag{41}
$$

The pole cancellation at \(t=0\) is the one in (33). With the normalized even distribution \(W_1\) from (30), equation (33) is therefore precisely

$$
\int_0^\infty e^{-2\pi yE}\,dD_0(E)
=\langle W_1,K_y\rangle.
\tag{42}
$$

This pairing is well defined because \(W_1\) is tempered. It provides the scalar equation directly without separating its rapidly growing summands.

For one row-one atom of weight \(w\), its contribution would instead be \(wK_y(v)\). The inverse Laplace transform is the locally finite signed measure

$$
\frac w2\delta_0
+w\sum_{n\ge1}
\left[\delta_{\frac12n^2e^v}
+\delta_{\frac12n^2e^{-v}}\right]
-\sqrt2\,w\cosh(v/2)\,E^{-1/2}\,dE.
\tag{43}
$$

Equivalently, its full automorphic lift is \(w\Theta_{e^{v/2}}/2-w\cosh(v/2)\), where \(\Theta_R\) is the reduced Narain theta function including its origin. Formula (43) proves the light scalar statement for a primitive generator, with the continuous and threshold terms retained.

For the intended Cardy row, however, both pairings
\(\langle\mu_1^{\mathrm e},K_y\rangle\) and
\(\langle R_1^{\mathrm e},K_y\rangle\) diverge separately. Indeed, (40) decays only as \(e^{-|u|/2}\), whereas the positive counting mass grows on the scale \(\exp(Ae^{|u|/2})\). Their bounded-cumulative difference has a finite action through (8), but it cannot be evaluated by subtracting two ordinary convergent integrals. Finite cusp subtraction does not cure this divergence.

The scalar tower map also is not proper: \(v\to\infty\) sends the \(n=1\) atom in (43) to zero, while the higher \(n\) give an increasingly dense array in every fixed positive energy interval. Taking the atomic part does not commute with such a distributional limit. Smoothness of \(R_1\) at finite rapidity gives no locally finite, absolutely continuous scalar correction after this infinite transform. In particular, it does not prove that every primitive scalar atom in (43) survives separately in (42).

There is a clear conditional exclusion. If an additional result justified componentwise scalar inversion and showed that all reference and cusp corrections were locally finite and nonatomic on \(E>0\), each row-one atom would force a scalar atom at \(\tfrac12e^{-v}\le\tfrac12\). Infinitely many generators with \(v\to\infty\), as in the Cardy quantile construction, would then violate local finiteness. Those additional hypotheses are not established here; they cannot be inferred from bounded cumulative error or smooth nonzero reference rows.

Thus the proved finite-cusp consequence is the exact divisor atomic structure (36)–(38) and the reference restriction (37). The proposed light-scalar exclusion remains conditional because the scalar transform acts on the cancelled residual, with a nonproper infinite tower map. The phase construction does not establish an escape from Narain-type atomic support. No solution of the full compatibility equation, admissible integral seed, or improved value of \(\gamma_{\mathbb Z}\) is claimed.
