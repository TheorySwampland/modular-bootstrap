# Problem

## Spectral class

Use $c_L=c_R=c>1$ (total central charge $2c$), and set

$$
a=\frac{c-1}{12},\qquad \Delta=h+\bar h,\qquad J=h-\bar h,\qquad
\widehat E=\Delta-a.
$$

The physical cylinder energy is $E=\Delta-c/12=\widehat E-1/12$. For $q=e^{2\pi i\tau}$, use the complete Virasoro vacuum and nonvacuum characters

$$
\chi_0(\tau)=\frac{q^{-a/2}(1-q)}{\eta(\tau)},\qquad
\chi_h(\tau)=\frac{q^{h-a/2}}{\eta(\tau)}\quad(h>0).
$$

The class $\mathcal U_c$ consists of partition functions

$$
Z(\tau,\bar\tau)=|\chi_0(\tau)|^2+
\sum_\alpha d_\alpha\chi_{h_\alpha}(\tau)
\overline{\chi_{\bar h_\alpha}(\tau)}
$$

satisfying all of the following:

* The vacuum module has multiplicity one; every other primary obeys $h_\alpha,\bar h_\alpha\ge(c-1)/24=a/2$, equivalently $\widehat E_\alpha\ge|J_\alpha|$.
* Multiplicities are positive integers, and spins $J_\alpha=h_\alpha-\bar h_\alpha$ are integers.
* There are finitely many primaries below each finite dimension, counted with multiplicity, and $\sum_\alpha d_\alpha e^{-t\Delta_\alpha}<\infty$ for every $t>0$.
* The same partition function is invariant on the entire upper half-plane under $S:\tau\mapsto-1/\tau$ and $T:\tau\mapsto\tau+1$, acting on $\bar\tau$ by conjugation.

Define the gap over all nonvacuum primaries and all spins by

$$
\Delta_1(Z)=\inf_\alpha\Delta_\alpha,\qquad
\widehat E_1(Z)=\Delta_1(Z)-a.
$$

The finite gap required below is attained by a nonempty locally finite spectrum. This is a genus-one spectral problem: parity, OPE data, correlation functions and higher-genus amplitudes are not part of $\mathcal U_c$.

## Target

For $K>0$, let

$$
\begin{aligned}
\mathcal P(K):\quad&\forall\kappa\in(0,K)\ \exists a_0(\kappa)>0\\
&\forall a\in\mathbb R,\ a\ge a_0(\kappa),\quad
\exists Z\in\mathcal U_{12a+1}:\ \widehat E_1(Z)=\kappa a,\\
\kappa_*:=\;&\sup\{K>0:\mathcal P(K)\}.
\end{aligned}
$$

The main objective is a construction-independent upper bound on $\kappa_*$, ideally its exact value. The optimization ranges over all spectra in $\mathcal U_c$, with no prescribed construction.

An existence result must cover the entire open interval of fixed $\kappa$, every sufficiently large real $a$, and the exact equality $\widehat E_1=\kappa a$, or equivalently $\Delta_1=(1+\kappa)a$. A single feasible $\kappa$, a central-charge subsequence, a gap inequality or only an asymptotic slope does not alone establish $\mathcal P(K)$. The threshold and auxiliary parameters may depend on $\kappa$; uniformity as $\kappa\uparrow K$ is not required. Endpoint attainment is a separate question.

A universal gap estimate $\Delta_1/c\le\mu+o(1)$, uniform over the spectral class at sufficiently large $c$, implies $\kappa_*\le12\mu-1$, since

$$
\frac{\Delta_1}{c}=\frac{(1+\kappa)a}{12a+1}\longrightarrow\frac{1+\kappa}{12}.
$$

Other necessary conditions may also bound $\kappa_*$; a limitation on one repair method or estimate does not bound all of $\mathcal U_c$.

The first primary need not be scalar or have multiplicity one. The entropy profile, inverse, anchor, repair geometry and selector of an existing construction are optional features. This target concerns Theorem 2.2(i); the fixed-shift family in part (ii) has different quantifiers.

The source definitions and the confirmed research goal are linked in [Source](README.md#source).
