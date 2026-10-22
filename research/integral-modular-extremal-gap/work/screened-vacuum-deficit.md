# Screened vacuum formula for the actual deficit

The specified small-band initializer has an exact representation by four screened vacuum columns and its protected gap column. The full MWK source can then be replaced by its exact denominator-one density in the **weighted positive deficit**, with an error of exponential rate below \(6.54\). The required cap is \(7.539822\ldots\). The inverse operator and the chosen remote anchor are unchanged in this replacement.

This isolates the remaining sign question in one explicit canonical source. It does not establish an upper bound below the cap, or a lower obstruction, for that source. In particular, positivity of the Schur operator does not imply positivity of the actual anchored columns: the prescribed anchor produces a generally non-symmetric correction.

The [entry](../ENTRY.md) was reread in full. The initializer and its fixed anchor choice are those of [annulus reservoir geometry](annulus-reservoir-geometry.md). The complete-column estimates are from [shaped inversion](shaped-inverse.md), and the target positive moment is from [causal deficit energy](causal-deficit-energy.md). The accepted [vacuum calculation](../input/paper/appendices/D-global-estimates.tex) supplies the four censored seeds and the arithmetic-denominator expansion. No old numerical producer is used here.

## Exact exterior formula

Put

$$
\kappa=.15,\qquad \beta=.36,\qquad
D=\kappa a,\qquad g=D,\qquad C=\beta a,
\qquad I=\Omega_D.
\tag{1}
$$

All kernels and densities below use the physical reference measure \(d\omega_J=dE/\sqrt{E^2-J^2}\). Write \(P_I=I+R_I\), and retain the full corrected kernel \(R\), including its scalar rank term. Let \(c_0=-1\), \(c_J=2d(|J|)\) for \(J\ne0\), so that \(t(\nu)=\int c_J\,d\nu\).

For a physical positive-energy input \(z\), define

$$
\begin{aligned}
K_D(x,z)&=R(x,z)-R_{xI}P_I^{-1}R_{Iz},\\
\zeta_D(z)&=c_{J_z}-t(P_I^{-1}R_{Iz}\,d\omega).
\end{aligned}
\tag{2}
$$

Use the same observation set \(O\), normalization \(I_D\), and seed \(\psi_D\) as the chosen anchor:

$$
\begin{aligned}
O&=\bigcup_{|J|\le2D}\{J\}\times[\tau_J,M_{\rm obs}\tau_J],
&\tau_J&=D+\frac{J^2}{4D},\\
I_D&=\int_O\zeta_D^2\,d\omega,
&\psi_D&=I_D^{-1}\mathbf1_O\zeta_D,\\
\theta_D&=\psi_D-P_I^{-1}R_{IO}\psi_D.
\end{aligned}
\tag{3}
$$

The fixed multiplier \(M_{\rm obs}\) is selected before \(a\to\infty\). For \(x\notin I\), the complete anchor density is

$$
A_D(x)=\psi_D(x)+\int_O K_D(x,z)\psi_D(z)\,d\omega(z).
\tag{4}
$$

Thus the direct anchor density is present even on the scalar interval \(g<E<.18a\): its observation interval starts at \(D\).

Set

$$
\widehat K_D(x,z)=K_D(x,z)-\zeta_D(z)A_D(x).
\tag{5}
$$

For the actual MWK density \(\rho_a\) and protected positive integer \(M_a\), direct substitution of the inverse and threshold correction gives

$$
\boxed{
r_{{\rm init},a}(x)
=\rho_a(x)-\int_I\widehat K_D(x,z)\rho_a(z)\,d\omega(z)
+M_a\widehat K_D(x,(g,0))+6A_D(x).
}
\tag{6}
$$

Every old spin row occurs in the integral. The gap atom itself is preserved separately; (6) is the continuous exterior density.

There is a useful exact simplification on band inputs:

$$
K_{D;xI}=R_{xI}P_I^{-1},
\qquad
\int_I\zeta_D(z)h(z)\,d\omega(z)
=t(P_I^{-1}h\,d\omega).
\tag{7}
$$

The first follows from \(I-P_I^{-1}R_I=P_I^{-1}\), and the second follows from the same identity under \(t\). All densities used here have the finite-measure regularity of the accepted inverse.

## Four real vacuum columns

The censored vacuum seed list is

$$
(z_v,\epsilon_v)=
\bigl((-a,0),1\bigr),\quad
\bigl((1-a,1),-1\bigr),\quad
\bigl((1-a,-1),-1\bigr),\quad
\bigl((2-a,0),1\bigr).
\tag{8}
$$

Its continuous density is \(\rho_a=\sum_v\epsilon_vQ(\cdot,z_v)\), and \(\sum_v\epsilon_vc_{J_v}=-6\). Use the entire-energy kernel \(Q\) in these censored input columns, while keeping \(R\) inside the inverse:

$$
\begin{aligned}
Q_D(x,z)&=Q(x,z)-R_{xI}P_I^{-1}Q_{Iz},\\
\zeta_D^Q(z)&=c_{J_z}-t(P_I^{-1}Q_{Iz}\,d\omega).
\end{aligned}
\tag{9}
$$

Equations (6)–(9) imply the exact source-specific identity

$$
\boxed{
r_{{\rm init},a}(x)
=\sum_v\epsilon_v
 \left[Q_D(x,z_v)-\zeta_D^Q(z_v)A_D(x)\right]
+M_a\widehat K_D(x,(g,0)).
}
\tag{10}
$$

The explicit six-anchor term is absorbed by the four threshold coefficients. All quantities in (10) are real. Substituting negative-energy arguments directly into the square-root rank term of \(R\) would introduce an irrelevant imaginary branch and would not give this identity.

## Removing the arithmetic source tail below the deficit cap

Keep the exact denominator-one density

$$
\begin{aligned}
\rho_a^{(1)}(E,J)&=2D_a(E+J)D_a(E-J),\\
D_a(z)&=\cosh(2\pi\sqrt{az})-
        \cosh(2\pi\sqrt{(a-2)z}).
\end{aligned}
\tag{11}
$$

Define its screened exterior density, with the protected atom retained, by

$$
r_a^{[1]}(x)
=\rho_a^{(1)}(x)
-\int_I\widehat K_D(x,z)\rho_a^{(1)}(z)\,d\omega(z)
+M_a\widehat K_D(x,(g,0)).
\tag{12}
$$

This is a comparison function for the actual scalar density; no independent modularity or positivity is asserted for (12). In particular, the inverse in (12) still contains every arithmetic term of \(R\), and \(A_D\) is still the original anchor.

The accepted remainder proof gives the slightly sharper spin-dependent estimate

$$
|\rho_a-\rho_a^{(1)}|(E,J)
\le \operatorname{poly}(a,E)
\exp\!\left[\pi\sqrt a
 \left(\sqrt{E+J}+\sqrt{E-J}\right)\right].
\tag{13}
$$

For completeness, each denominator \(m\ge2\) has nonnegative hyperbolic arguments with sum at most
\(2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})/m\).
Keeping the subtraction of one gives an additional \(CaE/m^2\), and the Kloosterman bound \(|S|/m\le1\) makes the sum converge. The separate energy-independent arithmetic term has polynomial size. On the scalar row the same argument gives an \(O(aE)\) prefactor down to zero, so the remainder measure is integrable there.

Fix the actual propagation coefficient \(q>4\pi\) used for the chosen anchor. The complete column estimate bounds the nonraw part of (5), uniformly on the exterior, by

$$
\operatorname{poly}(a,E_x)
\exp\!\left[q\sqrt D\sqrt{\tau_{J_z}-E_z}+o(a)\right].
\tag{14}
$$

The physical raw kernel contributes only polynomial factors. To integrate (13) against (14), put \(E_z=ax\), \(J_z=aj\), and

$$
r=\frac{x+\sqrt{x^2-j^2}}2\le\kappa.
\tag{15}
$$

The remainder action is \(2\pi\sqrt r\), while

$$
\kappa\left(\kappa+\frac{j^2}{4\kappa}-x\right)
\le\kappa(\kappa-r).
\tag{16}
$$

Hence the actual screened remainder is bounded using

$$
R_{\rm rem}(q)
=\max_{0\le r\le\kappa}
\left\{2\pi\sqrt r+q\sqrt{\kappa(\kappa-r)}\right\}
=\sqrt\kappa\sqrt{(2\pi)^2+q^2\kappa}.
\tag{17}
$$

The scalar-origin integral, spin-edge measures, and the \(O(a)\) spin rows add only polynomial factors. On \(g<E<.18a\), the direct remainder has rate at most \(2\pi\sqrt{.18}\), and the complete six-anchor contribution has rate at most \(q\kappa\). Consequently

$$
\limsup_{a\to\infty}\frac1a\log
\sup_{g<E<.18a}
|r_{{\rm init},a}(E,0)-r_a^{[1]}(E,0)|
\le L_{\rm err}(q),
\tag{18}
$$

where

$$
L_{\rm err}(q)
=\max\{R_{\rm rem}(q),\ 2\pi\sqrt{.18},\ q\kappa\}.
\tag{19}
$$

No size assumption on \(M_a\) is needed in this difference, because the same protected column occurs on both sides.

Let

$$
W_a(E)=e^{4\pi\sqrt{C(C-E)}},\qquad
T_\beta=4\pi\sqrt\beta=7.539822368615\ldots,
\tag{20}
$$

and define the actual and comparison positive moments

$$
\begin{aligned}
\mathcal M_a&=\int_g^{.18a}W_a(E)
 \left(\varepsilon\rho_a^{(1)}(E,0)-r_{{\rm init},a}(E,0)\right)_+
 \frac{dE}{E},\\
\mathcal M_a^{[1]}&=\int_g^{.18a}W_a(E)
 \left(\varepsilon\rho_a^{(1)}(E,0)-r_a^{[1]}(E,0)\right)_+
 \frac{dE}{E}.
\end{aligned}
\tag{21}
$$

Positive part is 1-Lipschitz, so (18) proves

$$
\boxed{
\limsup\frac1a\log|\mathcal M_a-\mathcal M_a^{[1]}|
\le 4\pi\sqrt{\beta(\beta-\kappa)}+L_{\rm err}(q).
}
\tag{22}
$$

At \(q\downarrow4\pi\), the three contributions on the right are respectively

$$
6.533300265458\ldots,\qquad
6.120910435965\ldots,\qquad
5.340136265224\ldots .
\tag{23}
$$

These endpoint values are not substituted for the chosen anchor's fixed \(q\). More precisely, the stipulated choice

$$
\sqrt\kappa\sqrt{(4\pi)^2+q^2\kappa}
<4\pi\sqrt{\kappa(1+\kappa)}+.001
\tag{24}
$$

already makes the right side of (22) less than \(6.54\). Thus the fixed initializer in use satisfies

$$
\boxed{
\limsup a^{-1}\log\mathcal M_a<T_\beta
\quad\Longleftrightarrow\quad
\limsup a^{-1}\log\mathcal M_a^{[1]}<T_\beta.
}
\tag{25}
$$

Any attained rate at or above \(T_\beta\) also transfers between the two moments. The arithmetic **source** tail and the restoring six anchors therefore cannot decide this cap question. The sign of the full screened canonical source in (12) can.

## Why Schur positivity does not settle the sign

On the exterior observation space, let \(S_D=I+K_D\). Positivity of the original operator gives \(S_D\ge0\), and \(A_D=S_D\psi_D\). Nevertheless

$$
\widehat K_D(x,z)-\widehat K_D(z,x)
=\zeta_D(x)A_D(z)-A_D(x)\zeta_D(z).
\tag{26}
$$

The symmetric positive form is instead the Gram of threshold-corrected inputs:

$$
\begin{aligned}
&(I-\zeta_D\otimes\psi_D)S_D
 (I-\psi_D\otimes\zeta_D)\\
&\quad=S_D-A_D\otimes\zeta_D-\zeta_D\otimes A_D
 +Q(\theta_D)\zeta_D\otimes\zeta_D\ge0,
\qquad Q(\theta_D)=\langle\psi_D,S_D\psi_D\rangle.
\end{aligned}
\tag{27}
$$

Equation (27) concerns uncensored Hilbert densities on the observation set; no Hilbert norm is assigned to a censored column or a bare atom. Even here it is positivity of a quadratic form, not a pointwise sign theorem. A minimum-energy anchor would have \(S_D\psi\) proportional to \(\zeta_D\), when its variational inverse is defined, but the specified \(L^2\)-normalized anchor in (3) is different and is retained throughout this note.

Equations (10), (12), and (25) give an exact source formula and a quantitative removal of subcritical terms. They leave the sign-resolved scalar response of (12) unestimated. Neither an attained deficit rate nor a new gap bound is claimed.

## All-spin moment on the polynomial collar

The same replacement applies to the actual all-spin source of [curved window edge-collar repair](curved-window-edge-collar.md). Fix \(L>0\), retain the same floor fraction \(0\le\varepsilon<1\), and define

$$
\begin{aligned}
\mathcal A_{a,L}
&=(\Omega_C\setminus\Omega_D)
  \cap\{E-|J|\ge a^{-L}\},\\
b(E,J)&=\frac{E+\sqrt{E^2-J^2}}2,
&R_C(E,J)&=\sqrt{C^2-CE+J^2/4}.
\end{aligned}
\tag{28}
$$

The moment in the companion's inverse estimate is

$$
\begin{aligned}
\mathcal M_{a,L}^{\rm all}
&=\sum_J\int_{\mathcal A_{a,L}\cap\{J\}}
 e^{4\pi R_C(E,J)}
 \left(\varepsilon\rho_a^{(1)}(E,J)
       -r_{{\rm init},a}(E,J)\right)_+\,d\omega_J(E),\\
\mathcal M_{a,L}^{[1],{\rm all}}
&=\sum_J\int_{\mathcal A_{a,L}\cap\{J\}}
 e^{4\pi R_C(E,J)}
 \left(\varepsilon\rho_a^{(1)}(E,J)
       -r_a^{[1]}(E,J)\right)_+\,d\omega_J(E).
\end{aligned}
\tag{29}
$$

The second line uses precisely (12) on every row. The full arithmetic inverse, the same anchor with its direct density, and the same protected gap column are retained. These are continuous-density moments; the protected atom is not included as a deficit.

**Corollary.** For the fixed anchor satisfying (24),

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\left|\mathcal M_{a,L}^{\rm all}
          -\mathcal M_{a,L}^{[1],{\rm all}}\right|
\le
4\pi\sqrt{\beta(\beta-\kappa)}+R_{\rm rem}(q)
<6.54.
}
\tag{30}
$$

Consequently,

$$
\boxed{
\limsup a^{-1}\log\mathcal M_{a,L}^{\rm all}<T_\beta
\quad\Longleftrightarrow\quad
\limsup a^{-1}\log\mathcal M_{a,L}^{[1],{\rm all}}<T_\beta.
}
\tag{31}
$$

To prove the comparison, write \(z=J/2\). The exact identity

$$
E=b+\frac{z^2}{b},\qquad
R_C^2=(C-b)\left(C-\frac{z^2}{b}\right)
\le C(C-b)
\tag{32}
$$

gives \(R_C\le a\sqrt{\beta(\beta-\kappa)}\) throughout the annulus. The screened source-remainder estimate (17) is uniform in every physical exterior output row. Since \(E\le2C=O(a)\), its polynomial output factors are uniform here. After multiplication by the weight in (29), this term has rate at most the right side of (30). The complete six-anchor term similarly has rate at most
\[
4\pi\sqrt{\beta(\beta-\kappa)}+q\kappa,
\]
which is smaller because \(R_{\rm rem}(q)>q\kappa\).

For the direct MWK remainder, (13) gives the action \(2\pi\sqrt{ab}\). With \(t=b/a\in[\kappa,\beta]\), its combined weighted action is at most

$$
\Phi_{\rm rem}(t)
=2\pi\sqrt t+4\pi\sqrt{\beta(\beta-t)}.
\tag{33}
$$

Its stationary point is
\[
t_*=\frac{\beta}{1+4\beta}
=\frac9{61}<\frac3{20}=\kappa.
\]
Differentiation shows that (33) decreases for \(t\ge\kappa\). Therefore its maximum on the annulus is
\[
2\pi\sqrt\kappa+4\pi\sqrt{\beta(\beta-\kappa)},
\]
again strictly smaller than the right side of (30), since \(R_{\rm rem}(q)>2\pi\sqrt\kappa\). This controls the direct remainder on the entire annulus, without assuming that either deficit already vanishes above height \(.18a\).

There are \(O(a)\) rows and \(O(a)\) energy length per row. On \(\mathcal A_{a,L}\), \(E\ge b\ge D\), and
\[
\sqrt{E^2-J^2}
=\sqrt{(E-|J|)(E+|J|)}
\ge\sqrt D\,a^{-L/2}.
\]
Thus the total reference volume is bounded by a power of \(a\), for example \(O_L(a^{(L+3)/2})\). Integrating the preceding pointwise estimates costs no charge exponent. Applying the 1-Lipschitz property of positive part proves (30), and the strict separation \(6.54<T_\beta\) proves (31).

This corollary makes the canonical-source moment in (29) interchangeable with the actual moment for the companion's sufficient inverse-energy cap. It does not prove that either moment has that cap, does not give a converse for the curved repair's energy, and does not control the omitted region \(0<E-|J|<a^{-L}\).
