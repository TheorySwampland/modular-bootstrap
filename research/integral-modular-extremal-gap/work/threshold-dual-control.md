# Compact signed initialization within the exterior budget

There is an actual compact signed initializer at \(D=.15a\), \(C=.36a\) that clears the complete interior, retains one protected scalar atom, cancels the scalar threshold, and has total-variation rate strictly below \(4\pi\sqrt{.36}\). Its construction uses the source-dependent interior inverse and a new threshold anchor supported inside the specified outer band. A remote support multiplier and affine row neutrality are unnecessary.

The complete correction has a smaller energy rate than its source variation rate. Retaining its direct annulus density and using local analytic estimates controls the full response outside every shaped radius \(\gamma a\) with \(\gamma>.1725\). The subsequent [negative-collar theorem](intrinsic-annulus-sign.md) settles the remaining inner sign negatively: the actual source constructed here has negative mass of exact rate \(R_\kappa\) in every sufficiently small fixed collar above the gap. Its weighted deficit exceeds the proposed fill budget. The usual thin spinning edge layers are still treated by moment methods rather than pointwise positivity. This is not an upper bound for the positivity-constrained full dual and does not produce an admissible higher-gap spectrum.

The [entry](../ENTRY.md) was read in full. The exact source class is [one-threshold compact-source variation](threshold-source-variation.md). The new compact anchor is [fixed-ratio threshold variation](compact-threshold-variation.md). The inverse energy estimates are [threshold Schur representation](threshold-schur-representer.md) and [derivative-window energy](derivative-window-energy.md). The local analytic passage uses the same positive quadratic-form argument as [shaped inversion](shaped-inverse.md), applied below to this actual direct density. New deductions await separate review.

## Statement and fixed family

Set

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
D=\kappa a,\quad C=\beta a,\qquad
R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}.
\tag{TDC-1}
$$

Fix the growing-order parameter \(\epsilon=1/100\) in the compact-anchor construction, and define

$$
F(\epsilon)=
\epsilon\left(1+\log\frac{2\pi}{\epsilon}\right)
+\frac{\epsilon^2}{8\pi},
\qquad
S_\epsilon=R_\kappa+4\pi\kappa+\kappa F(\epsilon).
\tag{TDC-2}
$$

The exact quantities satisfy

$$
S_{1/100}=7.1153264606\ldots
<4\pi\sqrt\beta=7.5398223686\ldots.
\tag{TDC-3}
$$

The strict comparison also follows without these decimals: \(F(1/100)<.081\), while the difference between \(4\pi\sqrt\beta\) and \(R_\kappa+4\pi\kappa\) exceeds \(.43\).

For all sufficiently large real charges there is an explicitly defined ordinary signed source

$$
\chi_a=\delta_{(D,0)}+q_a\,d\omega,\qquad
\operatorname{supp}\chi_a\subset\Omega_C,
\tag{TDC-4}
$$

such that

$$
\begin{aligned}
t(\chi_a)&=6,\\
\bigl[\chi_a+(\rho_a^{\rm MWK}+R\chi_a)d\omega\bigr]|_{\Omega_D}
&=\delta_{(D,0)},\\
\limsup_{a\to\infty}a^{-1}\log\|\chi_a\|_{\rm TV}
&\le S_{1/100},\\
\limsup_{a\to\infty}a^{-1}\log\sqrt{Q(q_a)}
&\le R_\kappa.
\end{aligned}
\tag{TDC-5}
$$

Here \(Q\) is the full positive quadratic form on the density \(q_a\); the protected atom is not assigned a Hilbert norm. The canonical vacuum is retained exactly, all source spins are integer, and its completed signed function is exactly modular.

For the additional uniform response estimate, take the permissible sparse sequence

$$
a_N=\frac{2000}{3}N,\qquad
D_N=100N,\qquad C_N=240N,\qquad
c_N=12a_N+1=8000N+1.
\tag{TDC-6}
$$

The Bessel order is then exactly \(N\), and \(2C_N\) is integral. This last fact ensures a polynomial lower bound on the length of every nonempty annulus row. Along this sequence, for every fixed \(\gamma>\kappa(1+\kappa)=.1725\) and every fixed \(\xi>0\), the complete continuum \(r_a\) obeys

$$
\limsup_{N\to\infty}a_N^{-1}\log
\sup_{\Omega_{\gamma a_N}^{\,c}}
\frac{|r_{a_N}-\rho_{a_N}^{(1)}|}
{\xi(a_N+E+1)^{-10}e^{A_{a_N}(E,J)}}
\le
\max\{R_\kappa-4\pi\sqrt\gamma,\,-2\pi\sqrt\gamma\}<0,
\tag{TDC-7}
$$

where \(A_a(E,J)=2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})\). The supremum may use the continuous one-sided representatives at direct-density cutoffs; changing their values at those finitely many endpoints does not alter the measure.

## Interior clearing and its actual energy

Write \(I=\Omega_D\), \(P_I=1+R_I\), and \(\nu=\delta_{(D,0)}\). Define

$$
u_a=P_I^{-1}\rho_a^{\rm MWK}|_I,\qquad
f_a=P_I^{-1}R_{I,D}(\cdot,0),\qquad
\chi_a^0=\nu-(u_a+f_a)d\omega.
\tag{TDC-8}
$$

These are the accepted ordinary inverse expressions. Their scalar densities are integrable by their exact equations. The complete positive-energy band response of \(\chi_a^0\), after adding the canonical vacuum, is exactly \(\nu\) on \(I\).

The existing source-dependent leading-vacuum calculation gives

$$
\limsup a^{-1}\log
\|P_I^{-1/2}\rho_a^{(1)}\|_2
\le R_\kappa.
\tag{TDC-9}
$$

The complete vacuum remainder fits the same bound with room. On the shaped band its all-denominator cosine estimate has action at most \(2\pi\sqrt\kappa\), and its continued term is polynomial. Its scalar numerator vanishes sufficiently at zero for the Hilbert norm. The sharp inverse estimate

$$
\|P_I^{-1/2}\|\le e^{(4\pi+o(1))D}
\tag{TDC-10}
$$

therefore gives a remainder inverse-energy rate at most

$$
2\pi\sqrt\kappa+4\pi\kappa
=4.3184227977\ldots<R_\kappa.
\tag{TDC-11}
$$

This uses the shaped action, not the weaker replacement \(E\le2D\) in a spin-independent error bound. It retains the full MWK continuum.

The protected scalar input lies at its shaped row endpoint. The complete directional column estimate gives \(\sqrt{Q(f_a)}\le e^{o(a)}\). Consequently

$$
\sqrt{Q(u_a+f_a)}
\le e^{R_\kappa a+o(a)}.
\tag{TDC-12}
$$

For ordinary variation, use the sharp estimate
\(\|v\|_2\le e^{(4\pi+o(1))D}\sqrt{Q(v)}\)
on the actual interior density. The equation
\(u_a+f_a=\rho_a^{\rm MWK}+R\nu-R_I(u_a+f_a)\)
then turns its Hilbert bound into an ordinary \(L^1(d\omega)\) bound. The full physical kernel supplies an integrable scalar output factor \(\sqrt E\); the remaining factors are polynomial. Hence

$$
\limsup a^{-1}\log\|\chi_a^0\|_{\rm TV}
\le R_\kappa+4\pi\kappa.
\tag{TDC-13}
$$

## Threshold correction within the prescribed outer band

Put \(\tau_a=6-t(\chi_a^0)\). Its size is smaller than the preceding variation estimate. Apply the fixed-order unit-origin window \(U_D\) to the actual inverse density \(u_a\). The exact window identity gives

$$
t(u_a d\omega)
=-\int_IU_D\rho_a^{\rm MWK}d\omega
-\int_{I^c}U_D R u_a\,d\omega.
\tag{TDC-14}
$$

The first term has upper rate \(R_\kappa-4\pi\kappa\), including the full vacuum remainder. Positivity on successive exterior bands bounds the second by \(e^{-4\pi D+o(a)}\sqrt{Q(u_a)}\), giving the same rate. This is the full ordinary-measure identity; \(U_D\) is never treated as a scalar Hilbert vector.

The protected inverse column has variation rate at most \(4\pi\kappa\) by its subexponential energy and the same scalar integrability argument. Since \(4\pi\kappa<R_\kappa-4\pi\kappa\) at the stated \(\kappa\), the fixed threshold \(6\) and the protected column are smaller. Thus

$$
\limsup a^{-1}\log|\tau_a|
\le R_\kappa-4\pi\kappa.
\tag{TDC-15}
$$

Use the exact compact anchor \(\theta_D\) with ratio \(C/D=12/5>2\), order \(n=\lfloor D/100\rfloor\), zero band response, and unit threshold. Its fixed-order-parameter estimates are

$$
\begin{aligned}
\limsup D^{-1}\log\|\theta_Dd\omega\|_{\rm TV}
&\le8\pi+F(1/100),\\
Q(\theta_D)&=\mathfrak c_D^{-1}(1+o(1)),
\qquad \mathfrak c_D=e^{-8\pi D+o(D)}.
\end{aligned}
\tag{TDC-16}
$$

The term \(F(1/100)\) includes the actual turning-point cost of the growing-order Bessel quotient. It is not replaced by an \(O(\epsilon^2)\) normalization loss. The positive far-tail exponent is guaranteed by
\(\epsilon\log(C/D-1)/2-\epsilon^2/(8\pi)>0\).

Define the source, without any feasibility optimization, by

$$
\boxed{
\chi_a=\chi_a^0+\tau_a\theta_Dd\omega,\qquad
q_a=-(u_a+f_a)+\tau_a\theta_D.
}
\tag{TDC-17}
$$

Its exact threshold and band identities follow immediately. Combining (TDC-13), (TDC-15), and (TDC-16) proves its variation bound in (TDC-5).

The two density components in (TDC-17) are exactly orthogonal in the full quadratic form: the first is supported in \(I\), and \(P\theta_D=0\) there. Therefore

$$
Q(q_a)=Q(u_a+f_a)+\tau_a^2Q(\theta_D).
\tag{TDC-18}
$$

The two terms have upper exponent \(2R_\kappa a\), proving the claimed complete density-energy bound. No norm of the protected atom and no cancellation between unsigned norm bounds has been inserted.

## Complete response outside the cleared band

The direct annulus part must be retained. In the compact-anchor notation, let \(\eta_{N,D}\) be its unnormalized near lift. On \(X=\Omega_C\setminus I\),

$$
q_a(E,J)=
\frac{\tau_a}{t(\eta_{N,D}d\omega)}U_{n,D}(E).
\tag{TDC-19}
$$

The window here is its entire oscillatory quotient on \(E\ge D\). Outside \(\Omega_C\), the direct density vanishes. Thus on each open annulus row the complete correction is the single analytic branch

$$
(Pq_a)_J(E)
=(Rq_a)_J(E)
+\frac{\tau_a}{t(\eta_{N,D}d\omega)}U_{n,D}(E),
\tag{TDC-20}
$$

and on each exterior row phase it is just \(Rq_a\). The protected column adds \(R\nu\), which is polynomially bounded on physical output. Formula (TDC-20) is not estimated by adding separate large pointwise bounds for its two terms.

Here are the uniform ingredients for the complete branch estimate along (TDC-6). On any rectangular band of cutoff \(W\) containing the source, positivity gives

$$
\|P_Wq_a\|_2
\le \operatorname{poly}(W)\sqrt{Q(q_a)}
\le\operatorname{poly}(W)e^{R_\kappa a+o(a)}.
\tag{TDC-21}
$$

Every old annulus row has length of order \(a\). A newly opened nonempty row has length

$$
\tau_j(C)-|j|=\frac{(2C-|j|)^2}{4C}
\ge\frac1{4C},
\tag{TDC-22}
$$

because \(2C\) is integral. Around any annulus point, a one-sided observation interval of length at least \(c/a\), and at most one, therefore lies in the same analytic phase and contains the point in its closure. On an exterior phase a unit interval suffices. Conversion of (TDC-21) to ordinary-energy \(L^2\) on this interval costs only a polynomial factor.

Continue the relevant branch to a complex disk of radius \(a^{1/2}\) about that observation interval. The full cosine kernel has imaginary square-root growth at most \(e^{O(a^{3/4})}\), uniformly even near a spin opening, times a fixed polynomial in \(a+E+1\). Its arithmetic term is polynomial by the accepted joint estimate. The scalar rank branch is separated from zero because the observation energy is at least \(D\).

For the direct term in (TDC-20), the exact formula
\(J_{n+1}(4\pi D\sqrt{E/D-1})/(E/D-1)^{(n+1)/2}\)
is entire in \(E\). Its series, Stirling bound and \(n=O(a)\) give an \(e^{O(a)}\) bound on these disks for the compact annulus, including the turning point. The actual coefficient in (TDC-19) is also at most \(e^{O(a)}\). Together with the proved source variation bound, both analytic branches have a rough bound

$$
\operatorname{poly}(a+E+1)e^{K a}
\tag{TDC-23}
$$

for a fixed finite \(K\), uniformly in the output row and energy.

A polynomial of degree \(O(a/\log a)\) approximates each branch on the observation interval and its endpoint with error at most
\(\operatorname{poly}(a+E+1)e^{-a}\).
Indeed the available complex radius divided by interval length is at least a fixed multiple of \(a^{1/2}\), so its Bernstein parameter grows polynomially in \(a\), while (TDC-23) has only a fixed exponential rate. The degree may be chosen once for all rows and output energies after factoring out the fixed polynomial.

The elementary polynomial \(L^2\)-to-point bound on an interval costs its degree divided by the square root of its length. By (TDC-22) this is polynomial in \(a\). Combining the approximation with (TDC-21) gives

$$
|(Pq_a)_J(E)|+|R\nu(E,J)|
\le\operatorname{poly}(a+E+1)e^{R_\kappa a+o(a)}
\qquad ((E,J)\notin I).
\tag{TDC-24}
$$

This controls the full sum (TDC-20), including its direct annulus density, and all physical exterior outputs. It does not estimate the two terms separately by the smaller exponent.

Finally,
\(r_a-\rho_a^{\rm MWK}=Pq_a+R\nu\)
outside \(I\). On \(\Omega_{\gamma a}^c\), \(A_a\ge4\pi\sqrt\gamma\,a\). The full vacuum remainder has at most half that action, plus polynomial terms. Dividing (TDC-24) and that remainder by the envelope in (TDC-7), and absorbing all output polynomials with the increasing action, proves (TDC-7).

## Actual sign obstruction

The construction proves exact inner clearing, exact threshold cancellation, compact support, and a strict source variation budget for an actual family. Its complete response is canonically controlled outside every fixed \(\gamma>.1725\), even though the source extends to \(.36a\). The negative-collar theorem now proves that this particular low-energy family cannot have the required positive floor. Its negative ordinary mass and negative-part Hilbert norm have exact rate \(R_\kappa\) in every sufficiently small fixed exterior collar. Its actual weighted annulus deficit has rate \(8.6743863738\ldots\), exceeding the proposed \(7.5398223686\ldots\) reserve. This failure concerns the specified family and deficit criterion.

The same window argument requires density root-energy rate at least \(5.7258051896\ldots\) for a nonnegative annulus, strictly above this family's \(R_\kappa\). A positive repair must change its leading complete response and pay that higher energy cost. The thin spinning edges outside \(\gamma a\) retain the standard signed-error envelope; pointwise positivity at a canonical zero is not inferred.

An admissible improvement still requires a sign-compatible change of this actual compact source, or an upper bound for the complete one-threshold positive-response dual that retains the same strict budget. No such change is made here. The physical bracket is unchanged. No numerical scan or old interval certificate was rerun.
