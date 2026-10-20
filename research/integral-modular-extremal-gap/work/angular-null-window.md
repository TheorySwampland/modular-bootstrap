# A scalar-blind angular window for the actual repair form

There is an explicit nonradial Fourier-odd window whose physical trace vanishes identically on the scalar row and is exactly null for the full corrected completion kernel. Its compression to the unchanged shaped domain has the sharp energy rate

$$
 \boxed{\displaystyle
 Q_{\Omega_B}(F_B)=\exp[-8\pi B+o(B)].}
 \tag{1}
$$

The null identity below follows from the accepted modular completion, including its scalar constant and threshold atom. It is not an assumption that arbitrary Fourier-odd traces lie in the kernel. All nonzero-spin edges are retained.

For the untransported MWK clearing source at \(\kappa=3/20\), \(\beta=9/25\), the actual unit-energy angular response has rate \(8.32211508423\ldots\), above \(4\pi\sqrt\beta=7.53982236861\ldots\). This is a diagnostic of the source before compensation. The current all-spin Padé compensator covers this fixed angular mode through its finite Bessel module; it is not excluded by this calculation.

The [entry](../ENTRY.md) was read in full. The inputs are the corrected completion and kernel bounds in [Section 3 of the accepted paper](../input/paper/sections/03-local-repair.tex), the exact fixed-order Bessel transform in [the upstream inverse-rate note](../../modular-bootstrap-kappa-bound/output/inverse-rate.md), and the shaped inverse estimate proved in [derivative-window-energy.md](derivative-window-energy.md). The new ingredients are the angular construction, its full-kernel domain argument, its energy, and its untransported source saddle.

## Null identity from the modular completion

Write

$$
 E=\frac{p_L^2+p_R^2}{2},\qquad
 J=\frac{p_L^2-p_R^2}{2},\qquad
 d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}.
 \tag{2}
$$

Let \(\mathcal F\) be the Euclidean Fourier transform with kernel \(e^{-2\pi i p\cdot q}\). A physical spectral measure is lifted to \(\mathbb R^2\) by averaging equally over the independent signs of \(p_L=\sqrt{E+J}\) and \(p_R=\sqrt{E-J}\). Thus the lift is separately even and has the same pairing with any separately even function restricted by (2).

For a physical atom \(z=(E',J')\ne(0,0)\), the accepted corrected completion has the full measure

$$
 M_z=\delta_z+R_{\cdot,z}\,d\omega+c_{J'}\delta_{(0,0)},
 \qquad
 c_0=-1,\quad c_{J'}=2d(|J'|)\quad(J'\ne0).
 \tag{3}
$$

Here \(R=Q+12g\otimes g\), \(g_J(E)=\mathbf1_{J=0}\sqrt E\). In particular the modular constant in the corrected completion is already included in (3).

The fixed-column kernel bound, summed over physical spins, makes the lift of (3) a tempered distribution. Local integrability at scalar output follows from the accepted origin estimate for \(Q\), together with the explicit \(\sqrt E\) rank term; nonzero-spin edges have only the integrable reference singularity.

Set

$$
 \psi_\tau(p)=
 \exp[-\pi y(p_L^2+p_R^2)+\pi ix(p_L^2-p_R^2)],
 \qquad \tau=x+iy.
 \tag{4}
$$

The two one-dimensional Gaussian transforms give

$$
 \mathcal F\psi_\tau=|\tau|^{-1}\psi_{-1/\tau}.
 \tag{5}
$$

Exact \(S\)-invariance of the reduced function \(\sqrt y\langle M_z,\psi_\tau\rangle\) says that the lifted distribution \(M_z-\mathcal FM_z\) kills every \(\psi_\tau\). Differentiating at \(\tau=i\) shows that it kills

$$
 E^mJ^n e^{-\pi(p_L^2+p_R^2)}
 \qquad(m,n\ge0).
 \tag{6}
$$

Since \(E,J\) are an invertible linear change of \(p_L^2,p_R^2\), these are all separately even polynomial Gaussians. Their Hermite span is dense in the separately even Schwartz space. The distribution itself is separately even, so

$$
 \mathcal FM_z=M_z.
 \tag{7}
$$

Consequently, every separately even Schwartz function \(V\) with \(\mathcal FV=-V\) obeys

$$
 V(z)+\sum_J\int R_{J,J'}(E,E')V_J(E)\,d\omega_J(E)
       +c_{J'}V(0)=0.
 \tag{8}
$$

Kernel symmetry and \(V(0)=0\) give the exact trace identity

$$
 \boxed{(I+R)V=0.}
 \tag{9}
$$

This proof initially concerns Schwartz tests. The finite-smoothness window used below is admitted by an explicit approximation after its construction.

## Angular construction

Rotate the momentum coordinates:

$$
 u=\frac{p_L+p_R}{\sqrt2},\qquad
 v=\frac{p_L-p_R}{\sqrt2},\qquad
 E=\frac{u^2+v^2}{2},\qquad J=uv.
 \tag{10}
$$

The shaped domain is exactly the square

$$
 \begin{aligned}
 \Omega_B
 &=\{E\ge |J|:\sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\}\\
 &=\{|u|\le\sqrt{2B},\ |v|\le\sqrt{2B}\}.
 \end{aligned}
 \tag{11}
$$

Its complement therefore has \(E\ge B\).

Fix \(\nu=32\), put \(\Lambda=4\pi B\), and define

$$
 \begin{aligned}
 f_{\nu,B}(E)
 &=\mathbf1_{E\le B}(1-E/B)^{\nu/2}
       I_\nu(\Lambda\sqrt{1-E/B}),\\
 d_\nu&=I_\nu(\Lambda)-I_{\nu+1}(\Lambda),\\
 h_B(E)&=f_{\nu,B}(E)/d_\nu,\qquad T_B=\mathcal Hh_B.
 \end{aligned}
 \tag{12}
$$

Here \(\mathcal H\) is the radial Fourier transform in two dimensions. The denominator is positive for sufficiently large \(B\). The exact transform is

$$
 T_B(E)=\frac{\Lambda^{\nu+1}}{d_\nu}
 \frac{J_{\nu+1}(s)}{s^{\nu+1}},
 \qquad s=\Lambda\sqrt{E/B-1},
 \tag{13}
$$

where the quotient is entire in \(s^2\). For \(E<B\), putting \(t=1-E/B\) gives the real formula

$$
 T_B(E)=\frac{t^{-(\nu+1)/2}I_{\nu+1}(\Lambda\sqrt t)}{d_\nu}.
 \tag{14}
$$

Now set

$$
 G_B(u,v)=u^2v^2\partial_u^4\partial_v^4h_B(E),
 \qquad
 V_B=G_B-\mathcal FG_B.
 \tag{15}
$$

The function \(G_B\) is compactly supported in the disk \(E\le B\), separately even in \(u,v\), and symmetric under \(u\leftrightarrow v\). These symmetries imply separate evenness in \(p_L,p_R\), and also spin symmetry. They are preserved by Fourier transformation. Since \(\mathcal F^2G_B=G_B\), one has \(\mathcal FV_B=-V_B\).

Both \(G_B\) and its Fourier transform vanish on the two axes \(uv=0\). The first claim is immediate from the multiplier in (15). For the second,

$$
 \int_{\mathbb R}G_B(u,v)\,dv
 =u^2\partial_u^4\int_{\mathbb R}v^2\partial_v^4h_B(E)\,dv=0,
 \tag{16}
$$

by integration by parts; the other marginal vanishes similarly. The Fourier slice identity then proves the second claim. Thus

$$
 \boxed{(V_B)_0(E)=0\quad\text{for every }E\ge0.}
 \tag{17}
$$

In particular the origin term in (8), the scalar Hilbert singularity, and the rank-one contribution to the quadratic form vanish exactly for this vector.

For explicit calculation, primes denote energy derivatives. Repeated differentiation of (15) gives

$$
 \begin{aligned}
 G_B={}&J^6h_B^{(8)}+12EJ^4h_B^{(7)}
 +(12E^2J^2+30J^4)h_B^{(6)}\\
 &+36EJ^2h_B^{(5)}+9J^2h_B^{(4)}.
 \end{aligned}
 \tag{18}
$$

The Fourier multiplication and differentiation identities give

$$
 \mathcal FG_B=(2\pi)^4\partial_u^2\partial_v^2[u^4v^4T_B(E)],
 \tag{19}
$$

or explicitly

$$
 \begin{aligned}
 \mathcal FG_B=(2\pi)^4\big[
 &J^6T_B^{(4)}+18EJ^4T_B^{(3)}
 +(48E^2J^2+57J^4)T_B''\\
 &+216EJ^2T_B'+144J^2T_B\big].
 \end{aligned}
 \tag{20}
$$

Every term in (18) and (20) contains \(J^2\). These formulas are smooth at nonzero-spin edges and make no division by \(E^2-J^2\).

## Domain and exterior estimate

The seed \(f_{\nu,B}\) vanishes to order \(\nu\) at \(E=B\), so \(h_B\) is \(C^{31}\) as a compactly supported radial function and \(G_B\) is \(C^{23}\). There are no boundary distributions in (18).

For fixed \(B\), approximate \(h_B\) by compactly supported smooth radial functions in \(C^{30}\), and apply the same operator \(u^2v^2\partial_u^4\partial_v^4\). The resulting \(G_{B,\epsilon}\) converge to \(G_B\) in \(W^{20,1}\), with support in a common disk. Their differences from their Fourier transforms are separately even Schwartz functions, are Fourier odd, and still vanish on \(uv=0\) by (16).

Integration by parts in the Fourier integral shows convergence with the weight \((1+|p|)^{20}\). Thus the traces converge in the weighted \(L^1(d\omega)\) and \(L^2(d\omega)\) norms needed below. The scalar traces vanish identically throughout the approximation, and the remaining row-edge singularities are integrable. The compact-column kernel estimate permits passage to the limit in (8). This proves (9) for the actual \(V_B\) of (15).

The derivative identities are particularly simple:

$$
 h_B^{(k)}=(-2\pi)^k\frac{f_{\nu-k,B}}{d_\nu},
 \qquad
 T_B^{(k)}=(-2\pi)^k\frac{\mathcal Hf_{\nu+k,B}}{d_\nu}.
 \tag{21}
$$

Only \(0\le k\le8\) in the first identity and \(0\le k\le4\) in the second are used. On \(E\ge B\), the compact part vanishes and \(V_B=-\mathcal FG_B\). The fixed-order bounds

$$
 |J_m(s)|\le1,\qquad
 \left|\frac{J_m(s)}{s^m}\right|\le\frac1{2^m m!},
 \qquad
 d_\nu^{-1}\le\operatorname{poly}(B)e^{-4\pi B}
 \tag{22}
$$

therefore imply

$$
 |V_B(E,J)|\le
 \begin{cases}
 \operatorname{poly}(B)e^{-4\pi B},&B\le E\le2B,\\
 \operatorname{poly}(B)e^{-4\pi B}E^{-25/2},&E\ge2B,
 \end{cases}
 \qquad |J|\le E.
 \tag{23}
$$

For example, the slowest term is \(J^6T_B^{(4)}\), bounded by \(E^6(E/B-1)^{-37/2}\); all the other terms in (20) decay faster. The exponent \(25/2\) in (23) uses only \(|J_m|\le1\).

The physical reference measure on an annulus has total mass at most \(CR\):

$$
 \sum_J\int_{\max(R,|J|)}^{2R}d\omega_J(E)\le CR
 \qquad(R\ge1).
 \tag{24}
$$

Consequently, for \(W_B=\mathbf1_{\Omega_B^c}V_B\), dyadic summation gives, in particular,

$$
 \sum_J\int(1+E)^2|W_{B,J}(E)|\,d\omega_J(E)
 \le\operatorname{poly}(B)e^{-4\pi B},
 \qquad
 \|W_B\|^2\le\operatorname{poly}(B)e^{-8\pi B}.
 \tag{25}
$$

The compact-column kernel bound can be used globally by taking its input cutoff equal to the input energy:

$$
 |R_{J,J'}(E,E')|
 \le C\log(2+E')\sqrt{EE'}.
 \tag{26}
$$

Together with (25), this gives absolute convergence of the exterior quadratic integral and

$$
 |Q(W_B)|\le\operatorname{poly}(B)e^{-8\pi B}.
 \tag{27}
$$

The positive form on bounded bands extends to this exterior vector by truncation. There is no assertion that \(R\) is a bounded operator on the unrestricted all-energy Hilbert space.

## Sharp compressed energy

Let

$$
 F_B=\mathbf1_{\Omega_B}V_B,\qquad
 P_{\Omega_B}=I+R_{\Omega_B},\qquad
 Q_{\Omega_B}(F_B)=\langle F_B,P_{\Omega_B}F_B\rangle.
 \tag{28}
$$

The exact null identity and the absolute pairings just established imply

$$
 Q_{\Omega_B}(F_B)=Q(W_B)
 \le\operatorname{poly}(B)e^{-8\pi B}.
 \tag{29}
$$

Indeed, \(V_B=F_B+W_B\) is null, and symmetry gives
\(Q(F_B)=-\langle F_B,PW_B\rangle=Q(W_B)\).

A matching lower rate follows from a concrete nonzero interior value. For fixed \(E\), uniformly on compact energy intervals, the fixed-order expansion in (12)–(14) and the exact recurrences (21) give

$$
 h_B^{(k)}(E),\ T_B^{(k)}(E)
 =\frac{2\Lambda}{65}e^{-2\pi E}(-2\pi)^k+O(1).
 \tag{30}
$$

Here each occurrence has its own bounded remainder; only finitely many orders occur. Substitution in (18) and (20) yields

$$
 V_B(E,J)=\frac{2\Lambda}{65}e^{-2\pi E}\mathcal P(E,J)+O(1),
 \tag{31}
$$

with the explicit polynomial

$$
 \mathcal P(E,J)=48J^2\pi^4
 \big[-48E^2\pi^2+16EJ^2\pi^3
       +120E\pi-36J^2\pi^2-45\big].
 \tag{32}
$$

At \((E,J)=(2,1)\), the bracket is
\(32\pi^3-228\pi^2+240\pi-45<0\); the elementary bounds \(3<\pi<22/7\) already prove the strict inequality. A fixed interval around \(E=2\) on row \(J=1\) lies inside \(\Omega_B\) for large \(B\), and (31) gives

$$
 \|F_B\|\ge cB.
 \tag{33}
$$

The [shaped inverse estimate](derivative-window-energy.md) proves

$$
 \limsup_{B\to\infty}B^{-1}\log\|P_{\Omega_B}^{-1}\|
 \le8\pi.
 \tag{34}
$$

Positivity now gives

$$
 Q_{\Omega_B}(F_B)
 \ge\frac{\|F_B\|^2}{\|P_{\Omega_B}^{-1}\|}
 \ge\exp[-8\pi B-o(B)].
 \tag{35}
$$

Equations (29) and (35) prove (1). In particular the normalization \(e^{4\pi B}\) is the true root-energy normalization to exponential accuracy for this angular vector.

## Untransported source response

Set \(B=\beta a\), \(b=\kappa a\), \(\beta=9/25\), \(\kappa=3/20\), and let

$$
 \sigma_a=\mu_L^{\mathrm{MWK}}-\delta_{(b,0)}.
 \tag{36}
$$

Here \(\mu_L^{\mathrm{MWK}}\) is the complete signed MWK continuous measure restricted to the physical band \(E\le b\); its scalar threshold is handled separately as in the existing initialization. The leading numerator is exactly

$$
 \rho^{(1)}_{a,J}(E)
 =2D_a(E+J)D_a(E-J),\qquad
 D_a(z)=\cosh(2\pi\sqrt{az})
        -\cosh(2\pi\sqrt{(a-2)z}).
 \tag{37}
$$

The central-spin saddle retains this vacuum null factor. At \(E=ax\), write \(J=\sqrt{2ax}\,v+o(\sqrt a)\), and define

$$
 t=1-x/\beta,\qquad
 \alpha=\frac{\pi}{\sqrt x},\qquad
 q=-\frac{2\pi}{\sqrt t},\qquad
 r=-\frac{q}{2\alpha}=\sqrt{\frac{\beta x}{\beta-x}}.
 \tag{38}
$$

The leading source density has, up to a positive polynomial factor, the Gaussian dependence

$$
 e^{4\pi a\sqrt x}e^{-\alpha v^2}
 (1-e^{-2\pi\sqrt x})^2.
 \tag{39}
$$

Both \(h_B\) and \(T_B\) have exponential factor
\(\exp[4\pi a(\sqrt{\beta(\beta-x)}-\beta)]\); their leading amplitudes are positive. Their energy derivatives multiply those amplitudes by \(q^k(1+O(a^{-1}))\).

Keeping the leading \(u^6\) terms in (18) and (20), where \(u^2=2ax+O(1)\), gives

$$
 \begin{aligned}
 G_B&\sim u^6q^6h_B\,v^2(q^2v^4+6qv^2+3),\\
 \mathcal FG_B&\sim
 (2\pi)^4u^6q^2T_B\,v^2(q^2v^4+9qv^2+12).
 \end{aligned}
 \tag{40}
$$

Gaussian averaging of the two displayed polynomials gives, after removal of the common positive Gaussian mass,

$$
 \begin{aligned}
 G_B&:\quad \frac{3}{2\alpha}u^6q^6h_B(1-r)(1-5r),\\
 \mathcal FG_B&:\quad
 \frac{3}{2\alpha}(2\pi)^4u^6q^2T_B(1-r)(4-5r).
 \end{aligned}
 \tag{41}
$$

At the source endpoint,

$$
 r(\kappa)=\frac3{\sqrt{35}},\qquad
 \frac15<r(\kappa)<\frac45<1.
 \tag{42}
$$

Thus the first line of (41) is negative and the second positive. Their difference is strictly negative; summation over the full central-spin saddle does not cancel the leading coefficient.

The exponential phase

$$
 \Phi(x)=4\pi\big[\sqrt x+\sqrt{\beta(\beta-x)}-\beta\big]
 \tag{43}
$$

is increasing through \(x=\kappa\), since \(\kappa<\beta/(1+\beta)\). The endpoint Laplace estimate and the central-spin Gaussian sum therefore give

$$
 \lim_{a\to\infty}\frac1a
 \log|\langle V_B,\mu_L^{(1)}\rangle|
 =S:=4\pi\big[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}-\beta\big]
 =3.79822166306\ldots .
 \tag{44}
$$

For completeness, the Gaussian sum is a Riemann sum with mesh \(O(a^{-1/2})\); compact \(v\)-intervals give its signed coefficient in (41). The uniform fixed-order Bessel bounds and the strictly concave spin exponent control its Gaussian tails. Energies a fixed distance below \(x=\kappa\) have strictly smaller phase. The square-root row-edge singularity is integrable and occurs away from the maximizing spin. These observations justify the endpoint estimate with the full physical spin sum.

The prescribed scalar atom pairs to zero by (17). The accepted MWK remainder bound has exponential factor at most \(e^{2\pi\sqrt{aE}}\), so its pairing has rate at most \(2\pi\sqrt\kappa<S\); all omitted factors are polynomial. Hence (44) remains true with \(\sigma_a\) in place of \(\mu_L^{(1)}\).

To convert this into the actual repair-source response, use the exact dual field

$$
 q^{\mathrm{ang}}_B=-RF_B=V_B+RW_B.
 \tag{45}
$$

Kernel symmetry and (25) imply, uniformly on the compact source band,

$$
 |(RW_B)_J(E)|
 \le\operatorname{poly}(a)\sqrt E\,e^{-4\pi\beta a}.
 \tag{46}
$$

The weighted total variation of \(\sigma_a\) has rate at most \(4\pi\sqrt\kappa\), so the correction in (46) has rate at most \(4\pi(\sqrt\kappa-\beta)<S\). For the untransported initialized source \(\nu_a=-\sigma_a\), symmetry gives

$$
 \langle F_B,(R\nu_a)_{\Omega_B}\rangle
 =\langle q^{\mathrm{ang}}_B,\sigma_a\rangle.
 \tag{47}
$$

Combining (1), (44), and (47) proves

$$
 \boxed{\displaystyle
 \lim_{a\to\infty}\frac1a
 \log\frac{|\langle F_B,(R\nu_a)_{\Omega_B}\rangle|}
 {\sqrt{Q_{\Omega_B}(F_B)}}
 =S+4\pi\beta
 =8.32211508423\ldots .}
 \tag{48}
$$

The scalar row is absent from the test, but the source in (47) is the complete untransported all-spin source.

## Scope for the current compensation

Equations (18), (20), and (21) put this angular window in a fixed finite differential module generated by the same Bessel orders as the current all-spin Padé construction. Polynomial dependence on \(J\) changes only polynomial factors on the used rows \(|J|\le\kappa a\). Thus scalar blindness is not a mechanism for evading that compensator.

The separate [angular module transport](angular-module-transport.md) covers the exact \(V_B\), including the tail correction (45). It proves a compensated pairing upper rate \(7.53921761558\ldots<4\pi\sqrt\beta\) after multiplication by \(e^{4\pi\beta a}\). Equation (1) transfers that bound to the actual unit-energy quotient. The untransported value (48) is useful for checking the cancellation, but is not an obstruction to the compensated source.

This note constructs and controls a genuine angular near-null direction for the full operator. It does not bound the complete inverse energy, a growing angular module, or the separate threshold-anchor coordinate, and it changes no bound on \(\gamma_{\mathbb Z}\).
