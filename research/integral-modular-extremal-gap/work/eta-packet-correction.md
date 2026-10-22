# An explicit mean-zero scalar packet

Odd powers of \(\sqrt y\,|\eta(\tau)|^2\), followed by compact Lorentz smoothing, give homogeneous signed measures with a prescribed proportional scale for their gap. A bounded combination of two adjacent powers cancels the modular mean. The resulting measure has exactly one unit of positive scalar mass in an explicit narrow interval just above its gap, zero threshold, and a bound on its complete response in every spin row.

The construction avoids the low-band inverse. Its normalized response has the bound
\[
\left|\frac{d\mathscr K_{m,J}}{d\omega_J}(E)\right|
\le \operatorname{poly}_T(m)
\exp\left[
C_Tg_m+2\sqrt2\pi e^{2T}
\sqrt{g_{m+1}(E-g_m)}
\right],
\tag{1}
\]
where \(g_m=e^{-2T}(2m+1)/12\), \(0<T\le1/4\), and
\[
C_T=6e^{2T}\left[T^{-1}+\log(48eT)\right].
\tag{2}
\]
Against the canonical exponential reference, the uniform rate is strictly favorable whenever
\[
0<\kappa<\kappa_\eta(T):=
\frac{8\pi^2}{C_T^2+8\pi^2e^{4T}},
\qquad g_m/A\longrightarrow\kappa.
\tag{3}
\]
For example, \(T=1/4\) gives \(\kappa_\eta=0.013859334712\ldots\); at \(\kappa=.01\), the margin is \(0.135984884944\ldots A\).

This is an actual normalized signed perturbation with a positive scalar packet. It is not a solution of the arbitrary scalar deficit produced by capacity. Reference-envelope domination also does not supply a positive canonical density at spin edges, where the unmodified leading vacuum density vanishes. The precise positivity implication with an existing reserve is stated below.

The [entry](../ENTRY.md) was read in full. The accepted compact Lorentz action is from [asymptotic transfer](asymptotic-transfer.md); its extension to the finite-order distributions used here is proved below. The eta example in [the scalar gap obstruction](scalar-gap-obstruction.md) fixes the modular normalization. The `charge_difference` helper developed the power, smoothing, packet, and mean-cancellation construction. The complete response estimate, retained spectral onset, and explicit exponent comparison are assembled here. Only this new note is written.

## Power and spectral distribution

Let
\[
F_\eta(\tau)=\sqrt y\,|\eta(\tau)|^2,
\qquad
N=2m+1,
\qquad
e_0=\frac N{12},
\qquad m\ge1.
\tag{4}
\]
The function \(F_\eta\) is positive and modular, so \(F_\eta^N\) is modular and decays exponentially at the cusp. Write
\[
\eta(\tau)^N=
q^{N/24}\sum_{n\ge0}a_n^{(N)}q^n,
\qquad
\sum_{n\ge0}a_n^{(N)}q^n
=\prod_{r\ge1}(1-q^r)^N,
\quad a_0^{(N)}=1.
\tag{5}
\]
Its reduced thermal expansion is
\[
F_\eta^N
=\sqrt y\,y^m
\sum_{n,l\ge0}a_n^{(N)}a_l^{(N)}
e^{-2\pi y(e_0+n+l)+2\pi ix(n-l)}.
\tag{6}
\]
Thus its spectral object is the order-\(m\) distribution
\[
\mathscr D_m=
(2\pi)^{-m}\sum_{n,l\ge0}
a_n^{(N)}a_l^{(N)}
\delta^{(m)}_{(e_0+n+l,n-l)},
\tag{7}
\]
where differentiation is in the energy coordinate. Indeed the Laplace transform of \(\delta_e^{(m)}\) is \((2\pi y)^me^{-2\pi ye}\).

Every input point satisfies
\[
e=e_0+n+l,
\qquad J=n-l\in\mathbb Z,
\qquad e-|J|\ge e_0.
\tag{8}
\]
The distribution (7) is not itself an admissible spectral measure. The next step turns it into one.

## Compact smoothing and complete density

Fix \(0<T\le1/4\), put \(M=m+2\), and use the even probability density
\[
w_m(t)=c_m(1-t^2/T^2)_+^M,
\qquad
\int_{-T}^T w_m(t)\,dt=1.
\tag{9}
\]
It belongs to \(C^{m+1}(\mathbb R)\), with derivatives through order \(m+1\) vanishing at the support endpoints. Simple integral bounds give
\[
\frac1{2T}\le c_m\le\frac{\sqrt{2M}}T.
\tag{10}
\]

Apply the accepted Lorentz action to distributions by dual differentiation. Denote the resulting measure by \(\rho_m=L_{w_m}\mathscr D_m\), and its modular function by \(H_m\). For an input \((e,J)\), its two image energies are
\[
e_t^\pm=e\cosh(2t)
\pm\sqrt{e^2-J^2}\sinh(2t).
\tag{11}
\]
The complete averaged output kernel relative to \(d\omega_J=dE/\sqrt{E^2-J^2}\), for \(j=|J|>0\), is
\[
K_{w_m}(E,e;J)
=\frac12\left[
w_m\left(\frac{u-r}{2}\right)
+w_m\left(\frac{u+r}{2}\right)
\right],
\quad
u=\operatorname{arcosh}(e/j),
\quad
r=\operatorname{arcosh}(E/j).
\tag{12}
\]
At scalar output it is
\[
K_{w_m}(E,e;0)
=\frac12w_m\left(\frac12\log(E/e)\right),
\qquad d\omega_0=dE/E.
\tag{13}
\]
The exact row numerator is therefore
\[
\frac{d\rho_{m,J}}{d\omega_J}(E)
=
(2\pi)^{-m}(-1)^m
\sum_{n-l=J}a_n^{(N)}a_l^{(N)}
\left.\partial_e^mK_{w_m}(E,e;J)
\right|_{e=e_0+n+l}.
\tag{14}
\]

The derivative in (14) is an ordinary bounded function, including at a fold. The reference measure in (12) contains the integrable square-root singularity at \(E=j\); no output endpoint is differentiated with respect to \(e\). The regularity of (9) excludes atoms or derivative distributions at the moving support boundary.

The measure has no threshold atom and obeys
\[
\operatorname{supp}\rho_{m,J}
\subseteq\{E\ge|J|,\ E\ge g_m\},
\qquad
g_m=e^{-2T}e_0.
\tag{15}
\]
Indeed \(e_t^\pm\ge e^{-2T}e\), and differentiating an input distribution does not enlarge the closed support of its averaged kernel.

### Uniform derivative estimate

For \(j>0\), put \(d=e-j\). On the complex disk \(|z-e|\le d/2\), the branch of \(u(z)=\operatorname{arcosh}(z/j)\) extending its real value satisfies
\[
|u'(z)|\le\frac2{\sqrt{d(e+j)}}\le\frac2d,
\qquad
\left|\frac{u(z)-u(e)}2\right|\le\frac12.
\tag{16}
\]
Consequently the Taylor coefficients \(A_\ell\) of \((u(z)-u(e))/2\) satisfy
\[
|A_\ell|\le\tfrac12(2/d)^\ell,
\qquad
\sum_{\ell\ge1}|A_\ell|(d/4)^\ell\le\tfrac12.
\tag{17}
\]
The scalar logarithm has the same bounds with \(d=e\).

Leibniz's rule applied to \((1-t/T)^M(1+t/T)^M\), including the zero extension, gives the safe estimate
\[
\|w_m^{(k)}\|_\infty
\le c_m4^M(2M/T)^k,
\qquad 0\le k\le m.
\tag{18}
\]
Use the finite Taylor jet of \(w_m\) in the composition with (17). Bounding its degree-\(m\) coefficient by the sum of absolute coefficients on radius \(d/4\) proves
\[
(2\pi)^{-m}|\partial_e^mK_{w_m}(E,e;J)|
\le
c_m4^Mm!\left(\frac2{\pi d}\right)^m e^{M/T}.
\tag{19}
\]
This argument only requires the derivatives in (18), not a holomorphic extension of the compactly supported window. By (8), \(d\ge N/12\ge m/6\). Thus, uniformly in every input and output spin and energy,
\[
(2\pi)^{-m}|\partial_e^mK_{w_m}|
\le D_m,
\qquad
D_m:=c_m4^{m+2}(12/\pi)^m e^{(m+2)/T}.
\tag{20}
\]

### Actual coefficient sum and onset

The integer power in (5) has the elementary absolute majorant
\[
\sum_{n\ge0}|a_n^{(N)}|e^{-tn}
\le\prod_{r\ge1}(1+e^{-tr})^N
\le\exp\left(\frac{N\pi^2}{12t}\right),
\qquad t>0.
\tag{21}
\]
The last estimate integrates the decreasing function \(\log(1+e^{-tx})\). Hence, for every \(K\ge0\),
\[
\sum_{n+l\le K}|a_n^{(N)}a_l^{(N)}|
\le
\exp\left(2\pi\sqrt{NK/6}\right),
\tag{22}
\]
by optimizing \(tK+N\pi^2/(6t)\). At \(K=0\), the same statement follows directly from \(a_0=1\).

Only inputs with \(e\le e^{2T}E\) contribute to (14). Keeping the shift \(e_0\) in (8), rather than discarding it, gives
\[
\left|\frac{d\rho_{m,J}}{d\omega_J}(E)\right|
\le D_m
\exp\left[
2\sqrt2\pi e^{2T}
\sqrt{g_m(E-g_m)}
\right]
\qquad(E\ge g_m).
\tag{23}
\]
This proves joint absolute thermal convergence after summing all physical integer spins.

### Exact modularity

The distributional expansion (7), and all derivatives of a fixed order, converge thermally. The boosted thermal function is holomorphic in the same fixed complex strip in the boost parameter as in the accepted Lorentz proof. It satisfies
\[
\partial_t^2F_t=4(\Delta_{\mathbb H}+\tfrac14)F_t,
\qquad F_0=F_\eta^N,
\qquad \partial_tF_t|_{t=0}=0.
\tag{24}
\]
The equation is unchanged by differentiation of the input energy. Modular pullback commutes with the Laplacian; holomorphic uniqueness with zero initial data therefore proves modularity for every real boost. Integrating against (9) proves exact modularity of \(H_m\). Together with (14), (15), and (23), this establishes an ordinary homogeneous spectral measure with the complete stated support and threshold.

## A positive scalar packet

Put
\[
a_m=\frac{T}{64mM},
\qquad
I_m=
\left[e_0e^{-2T+2a_m},\ e_0e^{-2T+4a_m}\right].
\tag{25}
\]
Only the leading scalar input \((e_0,0)\) contributes on this interval. Every other scalar input begins at energy at least \(e_0+2\), and every nonzero-spin input begins at least at \(e_0+1\), before the common support loss in (15).

For \(u=\tfrac12\log(E/e_0)\), the scalar density on \(I_m\) is
\[
\frac{d\rho_{m,0}}{dE}(E)=
\frac{(4\pi e_0)^{-m}}{2E}
\prod_{r=0}^{m-1}(\partial_u+2r)w_m(u).
\tag{26}
\]
On this interval \(u=-T+s\), with \(a_m\le s\le2a_m\), and
\[
w_m(-T+s)=c_mT^{-2M}s^M(2T-s)^M.
\tag{27}
\]
Every derivative of (27) through order \(m\) is strictly positive there. To see this, compare the Leibniz term that differentiates only \(s^M\) with all remaining terms. For order \(k\le m\), the absolute relative contribution of the terms differentiating the second factor is at most
\[
\exp\left(\frac{mMs}{3(2T-s)}\right)-1<\frac12.
\tag{28}
\]
The factor \(3\) uses \(M-k+1\ge3\). All coefficients in the product in (26) are nonnegative, and its top derivative has coefficient one. This proves strict positivity on \(I_m\).

Define its actual positive mass
\[
q_m:=\rho_{m,0}(I_m)>0.
\tag{29}
\]
Keeping half of the top derivative in (28), integrating \(s^2\) on \([a_m,2a_m]\), and using (10) gives
\[
q_m\ge
\frac{7(m+2)!}{24\cdot64^3m^3M^3}
\frac{T^{-m}}{(4\pi e_0)^m}.
\]
Since \(M\le3m\), \(e_0\le m/4\), and \(m!\ge(m/e)^m\),
\[
\boxed{\displaystyle
q_m\ge Q_*m^{-4}(\pi eT)^{-m},
\qquad
Q_*:=\frac7{648\cdot64^3}.}
\tag{30}
\]
The packet has width \(O_T(m^{-1})\). Its small width incurs only an exponential normalization cost, because the derivative order and the input energy both grow linearly with \(m\).

## Mean cancellation with bounded coefficient

Let
\[
I_p=\int_{\mathcal F}F_\eta^p\,d\mu>0,
\qquad
b_m=\int_{\mathcal F}H_m\,d\mu.
\tag{31}
\]
These are ordinary convergent integrals. Integrating the boost equation (24) over the fundamental domain gives \(I_t''=I_t\): the integral of the Laplacian vanishes by cancellation of the modular sides and exponential cusp decay. Thus
\[
b_m=v_m I_{2m+1},
\qquad
v_m=\int w_m(t)\cosh t\,dt\in[1,\cosh T].
\tag{32}
\]
Hölder's inequality makes \(p\mapsto I_p\) log-convex. Therefore \(I_{p+2}/I_p\) is nondecreasing, and
\[
0<\lambda_m:=\frac{b_m}{b_{m+1}}
\le\cosh T\,\frac{I_1}{I_3}.
\tag{33}
\]

Define the normalized measure
\[
\boxed{\displaystyle
\mathscr K_m=
\frac{\rho_m-\lambda_m\rho_{m+1}}{q_m}.}
\tag{34}
\]
It is exactly homogeneous modular, has zero threshold, and its modular integral is exactly zero. Its full gap is at least \(g_m\).

Moreover,
\[
g_{m+1}-g_m=\frac{e^{-2T}}6
\]
exceeds the width and offset of \(I_m\) above \(g_m\). Hence \(\rho_{m+1}\) vanishes on \(I_m\). On that interval, \(\mathscr K_m\) has only a scalar row, this row is positive, and
\[
\mathscr K_{m,0}(I_m)=1.
\tag{35}
\]
No assertion of nonnegativity is made on the rest of its scalar row or on its spinning rows.

Combining (20), (23), (30), and (33), with \(g_m\le g_{m+1}\), gives
\[
\left|\frac{d\mathscr K_{m,J}}{d\omega_J}(E)\right|
\le C(T)(m+1)^5
\left[48eT\,e^{1/T}\right]^m
\exp\left[
2\sqrt2\pi e^{2T}\sqrt{g_{m+1}(E-g_m)}
\right].
\tag{36}
\]
The bound is uniform on the full physical cone. Since \(m=6e^{2T}g_m-1/2\), it implies (1)–(2). The adjacent gap \(g_{m+1}\) is retained inside the square root: its difference from \(g_m\) cannot be absorbed into an energy-independent constant when \(E\) is unbounded.

## Uniform comparison at a proportional gap

For a fixed \(p\ge0\), introduce the positive reference numerator
\[
\mathcal H_{A,J}(E)=
\frac{\exp[2\pi\sqrt A\,S_J(E)]}{(1+A+E)^p},
\qquad
S_J(E)=\sqrt{E+J}+\sqrt{E-J}.
\tag{37}
\]
This records the canonical exponential scale; it is not being identified with an actual canonical spectral density at an edge.

Let \(A\to\infty\), with \(g_m/A\to\kappa>0\). Since \(S_J(E)\ge\sqrt{2E}\), the worst exponential comparison in (36) is controlled by
\[
\inf_{E\ge g_m}
\left[
\sqrt E-e^{2T}\sqrt{g_{m+1}/A}\sqrt{E-g_m}
\right].
\]
For \(0\le z<1\), the elementary exact minimum is
\[
\inf_{E\ge g}\,[\sqrt E-z\sqrt{E-g}]
=\sqrt{g(1-z^2)}.
\tag{38}
\]
It occurs at \(E=g/(1-z^2)\). Consequently
\[
\limsup_{A\to\infty}\frac1A
\log\sup_{J,E\ge\max\{g_m,|J|\}}
\frac{|d\mathscr K_{m,J}/d\omega_J|(E)}
{\mathcal H_{A,J}(E)}
\le-\Delta_T(\kappa),
\tag{39}
\]
where
\[
\Delta_T(\kappa)=
2\sqrt2\pi\sqrt\kappa\sqrt{1-e^{4T}\kappa}
-C_T\kappa.
\tag{40}
\]
The fixed polynomial in (37) and the polynomial in \(m\) contribute \(o(A)\) uniformly: for \(E\ge\kappa A/2\), their logarithms divided by \(\sqrt{AE}\) tend uniformly to zero. Thus (39) controls arbitrarily large energy as well as energies of order \(A\).

Equation (40) is positive precisely in the interval (3). With the conservative constants proved above,
\[
\begin{aligned}
T&=1/4,&
C_T&=74.043148816262\ldots,\\
\kappa_\eta(T)&=0.013859334712\ldots,&
\Delta_T(.01)&=0.135984884944\ldots.
\end{aligned}
\tag{41}
\]
No optimization of the smoothing window or of these constants is claimed.

## Positivity implication and unresolved initialization

There is a direct positivity consequence whenever an actual canonical measure \(\mu_A\) has a reserve
\[
d\mu_{A,J}(E)\ge r_A\mathcal H_{A,J}(E)\,d\omega_J(E)
\quad\hbox{on the support of }\mathscr K_m,
\qquad
\log r_A=o(A).
\tag{42}
\]
If \(\Delta_T(\kappa)>0\), then, for every fixed \(0<\epsilon<\Delta_T(\kappa)\) and all sufficiently large \(A\),
\[
\mu_A+t_A\mathscr K_m\ge0,
\qquad
0\le t_A\le e^{(\Delta_T(\kappa)-\epsilon)A}r_A.
\tag{43}
\]
The measure in (43) is exactly canonical, has gap at least \(\min\{\operatorname{gap}(\mu_A),g_m\}\), and receives positive scalar mass \(t_A\) on \(I_m\). This follows from the full absolute bound (39), so every negative angular and scalar response is paid simultaneously.

The construction supplies the perturbation and its exponent in (43); it does not supply (42). In particular, the unmodified leading canonical numerator vanishes at \(E=|J|\), while a nontrivial compact boost can produce an integrable density there. A positive reserve which includes those edge regions is required before (43) is applied.

The packet also does not coincide with a general scalar deficit from \(\nu=\eta-cH_g\). Its positive part is controlled on a narrow interval, and its remaining scalar part is signed. No bound on that deficit or on a normalized capacity selection has been proved here. The new constructive output is the explicit mean-zero unit packet, its complete density formula, and the favorable full-response rate (39), all without a low-band inverse or a nonintrinsic capacity coefficient.
