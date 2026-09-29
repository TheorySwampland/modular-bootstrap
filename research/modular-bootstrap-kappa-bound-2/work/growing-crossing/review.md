# Independent review of linear angular resolution

The review checked [the complete proof](linear-angular.md), the unit's [entry document](../../ENTRY.md), and the [target problem](../../input/problem.md). The mathematical checks were conducted independently before and after the proof was written. Only this review file was written by the reviewer; no commit was made.

The main finite-sample theorem is supported by the displayed estimates. It covers every sufficiently large real \(a\), uniformly over odd \(1\le M\le2\sigma a\), and retains integer multiplicities, a unit exact-gap atom, purity, all complex equations at the selected angular points, and the exact thermal anchor. It does not establish full modularity or a new κ existence interval.

The radial discussion now correctly distinguishes the fixed-window lower-bound rate from the actual saddle-point decay rate of the continuous Fourier density. This correction does not change the main proof. The subsequently added alternative-window corollary was also checked and is supported by the same argument.

## Fourier normalization

For \(a>2\), direct Gaussian integration gives

\[
\int_0^\infty\rho_a(x)e^{2\pi iwx}\,dx
=(-iw)^{-1/2}
\left[e^{\pi ia/w}-e^{\pi i(a-2)/w}\right].
\]

Consequently its squared modulus, multiplied by \(\sqrt v\), equals the exact S-transformed vacuum \(V_a(Sw)\). The change of variables \(E=x+\bar x\), \(J=x-\bar x\) has Jacobian \(1/2\), so the density in equation (13) has the correct normalization and the correct vacuum subtraction.

The continuous density is positive, integrable, and continuous. For fixed \(a,v\), its exponential bound in \(|J|\) and the cubic decay of \(H_{a,v}(u)\) justify Fourier inversion, periodization, and the absolutely convergent Fourier series. The continuous density is used to prove positivity of the sampled source; it is not asserted to be a target spectrum.

For every nonzero image of \(|u|\le1/2\),

\[
Q(Sw)\le4\pi^2/|w|^2,
\qquad
H_{a,v}(u+n)\le4\pi^2|u+n+iv|^{-3}e^{-\delta_ba}.
\]

The two-sided cubic sum is bounded by the constant used in equation (16). No unaccounted tail in the periodization remains.

## Positive source

On the energy window \([a/v^2,a/v^2+1]\), the two arguments of \(\rho_a\) stay between positive multiples of \(a\), uniformly for \(|J|\le\sigma a<a/v^2\). The inequality

\[
2\pi\sqrt{2ax}-2\pi\sqrt{2(a-2)x}
\ge2\pi\sqrt{v^{-2}-\sigma}
\]

and the exact factorization of the cosh difference prove the stated constant \(C_\rho\). The resulting lower bound is

\[
p_{a,v}(J)\ge C_p a^{-1}e^{-I_v(\sigma)a}.
\]

The alias sum in the cyclic DFT contains this coefficient with factor \(M\); all other aliases are nonnegative. The global periodization error, warm vacuum, and pinned atom are smaller than this lower bound under the strict rate condition. In particular,

\[
\delta_b-\delta_c
=\frac{2\pi}{v}\frac{(v^2-1/4)^2}{v^2+1/4}\ge0,
\quad
\delta_w-\delta_c=\frac{\pi}{2v}>0,
\quad
2\pi/v>\delta_c.
\]

An earlier proposed upper estimate \(O(M/\sqrt a)\) was not uniform over all allowed \(M\). At \(M=1\), aliases make the source approach the positive constant \(Q(i/v)/v\), while \(M/\sqrt a\to0\). The final proof correctly uses \(O(M)\). This polynomial upper bound suffices for every later step; no missing alias estimate is needed.

## Exact anchor and matrix

The cold angular operator satisfies the stated \(\ell^\infty\) bound \(O(Me^{-\delta_ca})\). The bound includes every matrix column after Fourier transformation.

For \(T=3/v\), the angular-to-anchor warm coupling has rate \(8\pi/(3v)\) and coefficient \(1/M\), so its full row sum has no additional factor \(M\). The reverse warm coupling has rate \(8\pi/v\); its DFT is exactly \(M\delta_{K0}\) times the scalar coefficient. Cold contributions decay faster because their heights exceed the corresponding warm heights.

The anchor diagonal is

\[
1-T e^{-2\pi aT(T^2-1)},
\]

and its source tends to \(TQ_T>0\). Both cross-coupling rates exceed \(\delta_c\). The augmented Neumann correction \(O(M^2e^{-\delta_ca})\) is negligible compared with the angular source minimum \(c(M/a)e^{-Ia}\), uniformly for \(M=O(a)\).

Conjugate observation rows at \(j,-j\) produce a real Fourier-transformed matrix. Reflection maps the coefficient with indices \((K,J)\) to that with \((-K,-J)\), and the source is even. Uniqueness therefore supplies real, even positive multiplicities.

## Integer correction

Signed multiplicities are rounded identically for opposite spins. The normalized errors are at most \((M/2)e^{-\Lambda a}\) for the angular coefficients and \(e^{-4\pi aT}/2\) for the anchor, where \(\Lambda=4\pi/v\). All rounded multiplicities are positive for large \(a\).

The angular energy derivative is diagonal before the cold and anchor terms are added. The inverse, residual, and Hessian estimates are consistent:

\[
\|J_a^{-1}\|_\infty\le C(a/M)e^{Ia},
\qquad
\|R_a(0)\|_\infty\le CM e^{-\Lambda a},
\qquad
K_a\le CM.
\]

The contraction radius is at most \(Ca e^{-(\Lambda-I)a}\), and its contraction parameter is \(O(a^2e^{-(\Lambda-2I)a})\). The required positive exponent follows from \(I<\delta_c<2\pi/v\).

For every real energy vector, the raw residual at \(-j\) is the conjugate of that at \(j\), so its DFT is real. Thus the nonlinear contraction is a real system, not a projection discarding imaginary equations. Its reflection-equivariance and uniqueness force equal corrected energies at opposite spins. Equivalently, the contraction can be restricted to the real even subspace. The inverse DFT then recovers every original complex sampled equation.

All estimates are uniform in the permitted \(M\). Integer-rounding jumps as a function of real \(a\) do not affect the pointwise existence argument or its common threshold.

## Spectral condition and rate boundary

The strict gaps \(v^{-2}-\sigma>0\) and \(v^{-2}-1>0\) dominate the exponentially small energy corrections. Purity and the exact unit gap survive, including at \(\kappa=1\). The anchor remains higher than the angular bulk.

Exact crossing at \(i/T\leftrightarrow iT\) gives the canonical cap. It is strict because the positive bulk lies strictly above \(b=\kappa a\): equality in the thermal comparison would require all primary mass to have energy \(b\).

The algebraic rate boundary in equations (35)–(37) is correct. Setting \(z=v^2\) and \(s=\sigma v^2\), the strict condition becomes

\[
\sqrt{1+s}+\sqrt{1-s}>z+5/4.
\]

For \(z+5/4>\sqrt2\), squaring with positive sides gives exactly

\[
s<\frac{z+5/4}{2}\sqrt{4-(z+5/4)^2}.
\]

At \(v=1/2\), this is \(\sigma<\sqrt{63}/2\), hence every fixed angular-count slope below \(\sqrt{63}\) is covered. This is a sufficient rate boundary for the displayed construction, not a sharp feasibility threshold.

## Alternative Fourier window

The lower-bound window can be moved to \([ae,ae+1]\), with any fixed \(e>\sigma\), without moving the candidate's physical energy \(a/v^2\). The same cosh estimate, with \(A_\pm=e\pm\sigma\), gives

\[
p_{a,v}(J)\ge c_e a^{-1}e^{-I(v,\sigma;e)a},
\qquad
I(v,\sigma;e)=2\pi\left[
ve+v^{-1}-\sqrt{e+\sigma}-\sqrt{e-\sigma}
\right].
\]

This rate is nonnegative by the concavity of the square root and \(ve+v^{-1}\ge2\sqrt e\). Every subsequent source, matrix, rounding, and contraction estimate uses only this lower bound and the strict inequality \(I<\delta_c\). The substitution in equations (38)–(39) is therefore valid.

At \(v=1/2\), choose \(e=6\). The rate increases with \(\sigma\ge0\), and for every \(0<\sigma<4\),

\[
I(1/2,\sigma;6)
\le 2\pi(5-\sqrt{10}-\sqrt2)
<2\pi=\delta_c(1/2).
\]

The factor is \(2\pi\). Its strict comparison follows from \(\sqrt{10}+\sqrt2>4\). Thus the alternative-window corollary proves every fixed angular-count slope below \(8\), while retaining the exact anchor and all the original spectral conditions. The physical purity assumption remains \(\sigma<4\); this review does not claim an endpoint extension.

## Radial discussion caveat

The rate \(I_v(\rho)\) comes from restricting the continuous density integral to energy \(E=a/v^2+O(1)\). For \(0<|\rho|<v^{-2}\), the exponent

\[
\Phi_v(e,\rho)=2\pi\left[
\sqrt{e+\rho}+\sqrt{e-\rho}-ve-1/v\right]
\]

has positive derivative at \(e=v^{-2}\), because the strict convexity of \(x\mapsto x^{-1/2}\) gives

\[
\frac1{2\sqrt{v^{-2}+\rho}}
+\frac1{2\sqrt{v^{-2}-\rho}}>v.
\]

Its unique maximum therefore occurs at a larger energy. In particular, the true saddle decay rate is smaller than the fixed-window rate \(I_v(\rho)\). The latter must not be identified with an exact asymptotic rate for the Fourier coefficient. The valid conclusion is that the available positivity lower bound is exponentially small, so an absolute radial mixing estimate independent of \(a\) does not provide the relative control needed by the present Neumann argument. This identifies a limitation of that proof, not radial infeasibility.

## Scope

For each fixed \(a\), the constructed measure has finite support. Its reduced primary contribution is \(O(\sqrt y)\) as \(y\downarrow0\), and the original vacuum is \(O(y^{5/2})\), while the S-transformed vacuum grows exponentially in \(1/y\). Full S invariance is therefore impossible.

The theorem certifies selected crossing equations for the exact vacuum under their stated quantifiers. It does not furnish an infinite sample hierarchy at one fixed \(a\), an entire angular curve, an arbitrary radial grid, or a member of the target modular spectrum class.
