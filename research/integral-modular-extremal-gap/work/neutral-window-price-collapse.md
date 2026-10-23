# One-dimensional price space of odd thermal windows

Varying the order, cutoff, or tilt of the unit-origin Bessel window cannot produce new directions in the inverse-constraint cone. After the actual exterior response is eliminated, every admissible odd thermal window gives the same inverse threshold mode, multiplied by its value at zero. A zero-origin window gives zero. This is a structural restriction on the proposed window strategy; it does not establish a sign for that remaining mode or decide large-cutoff homogeneous barrier existence.

Use the full positive operator and ordinary-measure inverse from [the shaped inverse](shaped-inverse.md), and the inverse constraint modes in [the neutral annulus cone](neutral-annulus-cone.md). Fix an outer band $C$, and put

$$
\zeta_C(x)=t(\mathcal I_C\delta_x),\qquad
c_0=-1,\quad c_J=2d(|J|)\quad(J\ne0).
\tag{NWC-1}
$$

The threshold $t$ is a fixed linear combination of the row-mass constraints, so $\zeta_C|_X$ is one of the allowed inverse constraint modes.

An admissible window $U$ has the ordinary column-pairing identity

$$
\int_{\rm positive}U\,d\mathscr C[\lambda]
+U(0)t(\lambda)=0.
\tag{NWC-2}
$$

The unit-origin Bessel family satisfies this identity by [threshold source reduction](threshold-source-reduction.md). The parity-averaged tilted family satisfies it by [monotone annulus cost](annulus-monotone-cost.md). Their finite linear combinations, and the corresponding zero-origin odd thermal windows, satisfy the same identity with their actual value at zero. The required tails have convergent column pairings and the decay used in those notes.

Let $W=\mathbf1_{\Omega_C^c}U$. Applying (NWC-2) to the actual ordinary inverse column $\lambda_x=\mathcal I_C\delta_x$ retains its direct atom. Its complete positive-energy response is exactly $\delta_x$ in $\Omega_C$, while outside the band it is

$$
R(\cdot,x)-R_{\cdot C}P_C^{-1}R_{Cx}.
\tag{NWC-3}
$$

Symmetry and the absolutely convergent exterior pairing therefore give

$$
\begin{aligned}
U(0)\zeta_C(x)
&=-U(x)-R_{x,C^c}W
  +R_{xC}P_C^{-1}R_{C,C^c}W\\
&=-U(x)-\bigl(P_C^{-1}R_{C,C^c}W\bigr)(x).
\end{aligned}
\tag{NWC-4}
$$

The second equality uses $1-R_CP_C^{-1}=P_C^{-1}$ on the Hilbert vector $R_{C,C^c}W$. It does not apply $P_C^{-1}$ to the scalar constant or to $U|_{\Omega_C}$. In particular, the possible nonzero value of $U$ at the scalar origin causes no domain substitution.

Define the exactly projected price

$$
\mathcal J_CU=-U|_{\Omega_C}
-P_C^{-1}R_{C,C^c}(U|_{\Omega_C^c}).
\tag{NWC-5}
$$

Then the full family identity is

$$
\boxed{\mathcal J_CU=U(0)\zeta_C.}
\tag{NWC-6}
$$

Thus:

* Every normalized unit-origin window, including every admissible tilt, gives exactly $\zeta_C$ after projection.
* Every zero-origin odd window is canceled exactly by its projected exterior tail.
* Every finite linear combination, and every limit for which the column pairings converge, remains in the one-dimensional space spanned by $\zeta_C$.

Consequently these changes cannot be used to adjust a bad-sign portion of the exact price while retaining a good-sign portion. If $\zeta_C$ changes sign on the actual annulus, no nonzero combination from this entire window class is a nonnegative inverse constraint mode. If it has one sign, its corresponding orientation already supplies the obstruction in the cone theorem; additional windows do not strengthen that qualitative fact.

The known negative sign of a raw Bessel window on its cold interval is insufficient to infer the sign of $\zeta_C$. Equation (NWC-4) retains the exact inverse of its exterior tail, which must be compared with the window at each point. The ordinary inverse is positive as a quadratic form but is not assumed to preserve pointwise positivity. Small exterior window norms alone do not establish the required pointwise comparison after inversion.

The larger row-mass and square-root constraint cone may contain other nonnegative directions. Accessing those directions requires an adjoint family whose completed pairing is a genuinely different constraint functional, rather than the threshold functional in (NWC-2). No such sign-definite family, and no unbounded family with a trivial positive cone, was established in this follow-up. The large-cutoff barrier question remains unresolved.
