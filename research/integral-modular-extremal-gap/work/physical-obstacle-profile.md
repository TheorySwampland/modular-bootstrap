# A physical positive annulus repair

At the fixed charge $a=17/5$, a continuous contact density supported only on spins $J=\pm1$ gives an admitted ordinary compact repair whose complete continuum is positive throughout $\Omega_C\setminus\Omega_D$. Here $D=51/100$, $C=153/125$, and the prescribed scalar unit remains at $D$. The certified repair energy is less than $1.5444777349706761\times10^{13}$.

The [producer](physical-obstacle-profile.py) and [record](physical-obstacle-profile.json) use the complete [screened physical model](physical-obstacle-model.md), including all arithmetic coefficients, the scalar rank correction, the full polar source, the protected-atom response, the inner inverse and the threshold projection. The [contact module](physical-obstacle-contact.py) isolates every switching-polynomial root and integrates full physical intervals. The [finite moment certificate](finite-moment-obstacle-certificate.md) supplies the actual lift and its error criterion. No accepted coefficient or inverse certificate was rerun.

This is a fixed-charge constructive result. The four zero-buffer contact profiles below are finite-model diagnostics, not certified enclosures of the actual minimizing obstacle or a charge-uniform estimate. The positive buffered candidate is certified directly and does not require identification of the minimizer. In particular, this result does not establish an asymptotic integral gap.

## Exact candidate and ordinary lift

Put $X=\Omega_C\setminus\Omega_D$ and $A=\Omega_B\setminus\Omega_D$ with $B=13/20$. Let $f=r_{D,C}$ be the actual complete regular continuum of the compact minimum initializer. The threshold-projected physical operator is

$$
T=I+\mathcal A=S_{D,C}-\frac{\zeta_D\otimes\zeta_D}{\Gamma},
\qquad \Gamma=\mathfrak c_D-\mathfrak c_C>0.
\tag{POP-1}
$$

The finite model has $\widehat T=I+\Psi H\Psi^*$ and $\widehat f=\Psi f_0$, where the 154 row features and the signed-spin measure factors are specified in the model note. The scalar row uses $dE/E$; each positive-spin representative uses $2dE/\sqrt{E^2-J^2}$ and therefore includes both signed rows.

Take the exact dyadic coefficient vector $g$ stored in `buffered_full_annulus_certificate.switching_exact_dyadic`, and define the ordinary density

$$
v(E,J)=(-\Psi(E,J)g)_+\mathbf1_A(E,J),
\quad m=\Psi^*v,
\quad R=g-f_0+b\mathbf1-Hm,
\quad b=10^{-8}.
\tag{POP-2}
$$

The vector $\mathbf1$ means the constant feature on each row. The exact identity is

$$
\widehat Tv+\widehat f
=b+(\Psi g)_+-\Psi R.
\tag{POP-3}
$$

Every zero of each row polynomial was accounted for by exact rational polynomial root isolation. Scalar energy is parametrized by $t=\sqrt{E/C}$, giving a polynomial of degree at most 100; the nonzero rows are degree-50 polynomials in $(E-J)/\delta_{C,J}$. The nonreal roots are separated from the real axis and every relevant real root is separated from the domain endpoints. Root balls are retained when integrating the interval moments. Polynomial extrema are enclosed by the complete derivative-root list, so positivity is checked over intervals rather than a sample grid.

The candidate has exactly one nonempty contact interval, shared by the two signed rows:

$$
\begin{aligned}
J&=\pm1,\qquad
1.000196078431372549\ldots\le E
\le1.012988473325837941\ldots,\\
\frac{E+\sqrt{E^2-1}}2
&\in[0.51,\,0.587342315012085511\ldots].
\end{aligned}
\tag{POP-4}
$$

There is no scalar or spin-$\pm2$ contact. Its physical mass and squared $L^2$ norm satisfy

$$
M=\int_Av\,d\omega
=2293161.74138565645\ldots,
\qquad
\|v\|_2^2=22332877397420.45968\ldots.
\tag{POP-5}
$$

The actual ordinary source correction is the exact lift

$$
\eta_v=\mathcal L_{D,C}v
-\frac{\langle\zeta_D,v\rangle}{\Gamma}
\mathcal L_{D,C}(\zeta_C|_X).
\tag{POP-6}
$$

It is supported in $\Omega_C$, preserves the zero inner continuum and protected unit atom, has threshold zero, and obeys $P\eta_v=Tv$ on $X$ and $Q(\eta_v)=\langle v,Tv\rangle$. The lift in (POP-6) uses the actual physical operator; replacing it by the truncated matrix is not part of the certificate.

## Actual positivity and energy

The uniform physical-versus-finite error bounds, including decimal-export radii, are

$$
\delta<2.619\times10^{-17},\qquad
\epsilon<4.982\times10^{-24},\qquad
\|\Psi R\|_{\infty,A}<1.645\times10^{-38}.
\tag{POP-7}
$$

The first two quantities bound $|f-\widehat f|$ and $|\mathcal A-\Psi H\Psi^*|$ on the full closed annulus and its square. Consequently

$$
\delta+\epsilon M<3.761\times10^{-17},
\qquad
f+Tv\ge b-\|\Psi R\|_\infty-\delta-\epsilon M
>9.9999999623\times10^{-9}
\quad\hbox{on }A.
\tag{POP-8}
$$

On $Y=X\setminus A$, the finite incoming continuum $\widehat f+\Psi Hm$ has the following whole-row lower bounds. The table has been rounded downward.

| Signed row | Finite continuum lower bound on $Y$ |
| --- | ---: |
| $0$ | $34881999.70322048$ |
| $\pm1$ | $30754172.11171294$ |
| $\pm2$ | $9379677.67500904$ |

Subtracting the same comparison error proves

$$
f+P\eta_v>9379677.67500903
\quad\hbox{throughout }Y.
\tag{POP-9}
$$

Thus the repaired complete continuum is positive on the entire annulus. The exact source remains zero in the protected inner band except for the prescribed separate unit atom. This is the successful finite-charge instance of the full-annulus condition in the finite moment certificate.

The interval moment calculation gives

$$
\langle v,\widehat Tv\rangle
=15444777349706.7604007\ldots,
\qquad \epsilon M^2<2.620\times10^{-11}.
\tag{POP-10}
$$

Therefore

$$
\boxed{Q(\eta_v)<15444777349706.761,
\qquad \sqrt{Q(\eta_v)}<3929984.396.}
\tag{POP-11}
$$

No coercivity estimate for the restricted obstacle is needed for (POP-8)--(POP-11). They apply to the concrete positive-part density, even if its contact set differs from the actual minimizing one.

The [saved-data energy addendum](physical-obstacle-initial-energy.py) and its [interval record](physical-obstacle-initial-energy.json) also recover the original initializer's density energy without a new inverse. The saved screened-source polynomial, restricted to $\Omega_D$, is the finite $P_D^{-1}h_D$ solution; only the original source polynomial and its exact physical Gram integrals are assembled. The accepted operator and source errors bound its quadratic residual. The minimum-anchor orthogonality gives

$$
\begin{aligned}
Q(p_D)&=\langle h_D,P_D^{-1}h_D\rangle+\frac{\tau^2}{\Gamma}
\in[362899032281755.953722369\;\pm\;4.31\times10^{-10}],\\
Q(p_D+\eta_v)&=Q(p_D)+Q(\eta_v)<378343809631462.715,\\
\sqrt{Q(p_D+\eta_v)}&<19451061.915264748.
\end{aligned}
\tag{POP-12}
$$

These are energies of the ordinary source density; the protected unit atom is kept separate throughout.

## Continuous profile diagnostic

Before the buffered solve, four substantially different cutoffs were solved in the same finite screened model with zero buffer. Candidate generation used damped Newton updates of the continuous moment equations. A diagnostic root search was used only during the iteration; the final contact list and its residual used complete polynomial root isolation. All four solves converged without a quadrature discretization or a change of charge.

| $B$ | Candidate repair energy | Finite full-clearing energy | Ratio |
| --- | ---: | ---: | ---: |
| $0.65$ | $1.544477735\times10^{13}$ | $7.317736395\times10^{16}$ | $2.110594932\times10^{-4}$ |
| $0.85$ | $1.544477735\times10^{13}$ | $7.095321926\times10^{19}$ | $2.176754982\times10^{-7}$ |
| $1.05$ | $1.544477735\times10^{13}$ | $3.968696138\times10^{22}$ | $3.891650258\times10^{-10}$ |
| $1.18$ | $1.544477735\times10^{13}$ | $3.009412933\times10^{24}$ | $5.132156236\times10^{-12}$ |

Every computed contact set is confined to $J=\pm1$ and ends at $E=1.01298847332583793\ldots$. Their sampled iteration residuals were subsequently replaced by certified polynomial suprema: less than $1.645\times10^{-38}$ at the first two cutoffs and less than $9.255\times10^{-16}$ at the last two. The stopping criterion was relative to the largest source value on the respective annulus, which explains the different final residuals. All incoming boundary values are positive in the finite model, so its computed negative-boundary flux is zero at the four cutoffs.

The table displays a strong observed localization and energy plateau, while complete clearing becomes much more costly. A physical-minimizer error bound or an interval-in-$B$ boundary certificate was not computed; neither is necessary for the positive ordinary candidate above. The four sampled cutoffs do not themselves prove an exact physical plateau.

## Threshold price sign

Two saved evaluations also certify that the actual full-annulus null mode $h=\zeta_C|_X$ has both signs:

$$
\begin{aligned}
h(D,0)&\in[-0.00342256626381060987662\;\pm\;9.07\times10^{-24}],\\
h(D+1/(4D),1)&\in[3.99642330707521435\times10^{-5}\;\pm\;2.72\times10^{-23}].
\end{aligned}
\tag{POP-13}
$$

Row continuity extends these signs to nonempty right neighborhoods inside $X$. These actual witnesses support the separate threshold-bracket feasibility mechanism. The present construction directly certifies a localized positive repair and does not require a bracket solve.

## Scope and reproduction

Run `uv run --with python-flint research/integral-modular-extremal-gap/work/physical-obstacle-profile.py` to regenerate the four diagnostic profiles and the one buffered candidate from the saved model. The working precision is 300 decimal digits. The actual run first saved the four profiles and then used `--buffered-only` to append the one certificate without repeating them. The exact dyadic switching coefficients are included so the admitted ordinary density is unambiguous.

The result supplies one actual positive compact annulus initializer after adding the certified repair to the saved minimum initializer. It leaves the charge-uniform energy estimate, exterior discrete completion and determination of the sharp integral gap unresolved.
