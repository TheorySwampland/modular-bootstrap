# Fixed radial interval for the modified source

The fixed source from [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md), including its large integer gap multiplicity and actual compensator, satisfies

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\sup_{.28\le\gamma\le.3006}
\frac{|\langle G_{\gamma,a},R_{\Omega_{\beta a}}\widetilde\nu_a\rangle|}
     {\sqrt{Q_{\beta a}(G_{\gamma,a})}}
\le7.536
<4\pi\sqrt{.36},
\qquad
G_{\gamma,a}=\mathbf1_{\Omega_{\beta a}}V_{\gamma a}.
}
\tag{1}
$$

This is a corollary of the absolute contour estimate in [macroscopic radial source control](radial-contour-source.md). That estimate transfers to the modified source even though signed asymptotics for the original unit atom cannot be transferred merely from the common Cardy rate.

There is also a fixed positive interval adjacent to \(\beta\). A conservative explicit choice is

$$
\delta=\frac{e^{-13000}}{320000\pi}>0,
\qquad
\boxed{
\limsup_{a\to\infty}\frac1a\log
\sup_{\beta-\delta\le\gamma\le\beta}
\frac{|\langle G_{\gamma,a},R_{\Omega_{\beta a}}\widetilde\nu_a\rangle|}
     {\sqrt{Q_{\beta a}(G_{\gamma,a})}}
\le7.519654<4\pi\sqrt{.36}.
}
\tag{1a}
$$

The [entry](../ENTRY.md) was read in full. The argument below checks the denominator, projection degree, contour, source envelope, and actual-energy interface. It uses the existing contour certificate without rerunning it. The second bound retains the Taylor remainder from the existing module at a fixed displacement; the `critical_type` helper supplied its explicit constants.

## Fixed data

Keep the notation of [the augmented source module](augmented-source-module.md):

$$
\begin{gathered}
\beta=.36,\quad \kappa=.15,\quad s=.23,\quad z=.28,\quad
c=.255,\quad d=.025,\quad \epsilon_0=.001,\\
\xi(E)=\frac{E/a-c}{d},\\
D_{\rm new}(E)=E\,\mathcal P_\Lambda(t)D_{\rm old}(E),
\qquad n_{\rm new}=n_{\rm old}+140,\qquad t=E/(\beta a)-1,\\
\sigma_M=\mu^{\rm MWK}_{0<E\le\kappa a}
 -M(a)\delta_{(\kappa a,0)},\qquad
\widetilde\nu_a=-\sigma_M+\widetilde w_a\,d\omega .
\end{gathered}
\tag{2}
$$

Here \(\widetilde w_a\) is the actual transport constructed with \(q_{\beta,J}\), and \(M(a)\) is the specified integer from the scalar-cut residual. Its established upper bound is

$$
M(a)\le\operatorname{poly}(a)e^{4\pi\sqrt\kappa\,a}.
\tag{3}
$$

The Padé pair, its positive discrete spectral measure, and its root comparison are unchanged. Both projection degrees have the same limit \(n/a\to.2272\).

## Transfer of the contour estimate

Write

$$
\mathcal R_{\gamma,a}(\xi)=
\frac{\widetilde v_{\gamma a}(a(c+d\xi))}
     {\widetilde v_{\beta a}(a(c+d\xi))},
\qquad
\mathscr L_{\rm new}F
=F-\frac{\mathsf P_{n_{\rm new}}(D_{\rm new}F)}{D_{\rm new}},
\tag{4}
$$

where \(\mathsf P_n\) is ordinary Legendre projection. The exact contour identity in the earlier radial note remains valid after replacing \(D_{\rm old},n_{\rm old}\) by \(D_{\rm new},n_{\rm new}\).

Indeed, the multiplier has degree at most \(69\), while the projection degree increases by \(140\). Thus

$$
n_{\rm new}-\deg D_{\rm new}
\ge n_{\rm old}-\deg D_{\rm old}+71
\ge K+71.
\tag{5}
$$

All finite exceptional principal parts remain canceled, and the outer-circle integral still tends to zero. No new pole is introduced.

Use the same contour

$$
\zeta(y)=\frac72-\frac{y^2}{5}+iy,\qquad y\in\mathbb R.
\tag{6}
$$

The denominator window and its established separation from zero on (6) are unchanged. On the retained source, \(E/a\ge\epsilon_0\), and \(\mathcal P_\Lambda(t)\) is uniformly separated from zero on its fixed compact subinterval of \(-1<t<0\). The extra source denominator therefore has only polynomial cost. On (6), the multiplier has only fixed polynomial growth in \(a\) and \(1+|y|\); its possible zeros in the numerator cause no singularity. The fixed change of Legendre degree also changes only fixed contour powers. The existing linear decay at the contour ends absorbs all these factors.

The earlier source estimate used total variation and an increasing endpoint phase. The atom in (3) contributes at that same endpoint and has exactly the permitted exponential envelope. Consequently it leaves the contour rate unchanged. Every MWK spin row and the full arithmetic remainder remain included.

Define the complete raw retained pairing

$$
\widetilde{\mathcal B}_{\gamma,a}
=\sum_J\int_{E>\epsilon_0a}
v_{\beta a}(E)
\mathscr L_{\rm new}\mathcal R_{\gamma,a}(\xi(E))
\,d\sigma_{M,J}(E).
\tag{7}
$$

The already proved compact-contour bound and analytic tail estimate therefore give

$$
\boxed{
\sup_{.28\le\gamma\le.3006}
e^{4\pi\gamma a}|\widetilde{\mathcal B}_{\gamma,a}|
\le \exp[(7.536+o(1))a].
}
\tag{8}
$$

The comparison is uniform in \(\gamma\). In particular, at \(\gamma=.28\) the open target still lies below its turning point, as required by the original contour identity.

## Actual source

The fixed augmentation and (3) preserve the complete actual-to-raw error rate \(6.86875254902\ldots\), as established in scalar multiplicity cancellation. Replacing \(q_\gamma\) by its raw interior value has projected normalized rate at most \(6.66977487199\ldots\), by the same absolute calculation in the earlier radial note; the fixed factors and degree shift have zero exponential cost. The retained low block has rate below \(5\).

The genuine energy normalization is uniform on this fixed interval:

$$
Q_{\beta a}(G_{\gamma,a})
=e^{-8\pi\gamma a+O(\log a)}.
\tag{9}
$$

Thus the actual quotient is bounded by a polynomial times the left side of (8), plus terms of rates below \(6.869\) and \(5\). This proves (1) for the fixed modified source.

## Fixed interval adjacent to the base scale

Use the exact augmented Taylor module in [the source module](augmented-source-module.md), with \(K=\lfloor\rho a\rfloor\), \(\rho=10^{-4}\). Its ratio and coefficient functions are

$$
R(\Delta,E)
=\frac{\widetilde v_{B+\Delta/(4\pi)}(E)}{\widetilde v_B(E)},
\qquad
b(\Delta,E)=\sum_{k\ge0}\frac{\Delta^k}{k!}b_k(E).
\tag{10}
$$

For the complex disk \(|\Delta|\le a/10\), set \(B'=\beta+\Delta/(4\pi a)\). Then \(\operatorname{Re}B'>.352\), and the real source and target points \(\epsilon_0\le E/a\le z\) obey

$$
\frac15<\left|\frac{E/a}{B'}-1\right|\le1.
\tag{11}
$$

The balanced Bessel matrix in [window block transport](window-block-transport.md), equation (6), consequently has maximum row-sum norm at most \(6\) for all sufficiently large \(a\). The logarithmic derivative of its scalar prefactor has absolute value at most \(2\), by the fixed-order modified-Bessel expansion on this disk. The base determinant is uniformly separated from zero on the compact real source and target. The evolution and its decomposition into the base two rows therefore give

$$
|b(\Delta,E)|+|R(\Delta,E)|
\le C_0 e^{8|\Delta|},
\qquad |\Delta|\le a/10,
\tag{12}
$$

where \(C_0\) is independent of \(a,\Delta,E\).

Set

$$
r=\frac{\rho}{8}=\frac1{80000},
\qquad h=r e^{-13000},
\qquad \delta=\frac{h}{4\pi}.
\tag{13}
$$

Cauchy's estimate on the circle of radius \(2ha\) bounds the partial coefficient sum by \(2C_0e^{16ha}\). Cauchy's estimate on the circle of radius \(ra\) bounds the ratio remainder, uniformly for \(|\Delta|\le ha\), by

$$
\begin{aligned}
\left|\sum_{k=0}^K\frac{\Delta^k}{k!}b_k(E)\right|
&\le2C_0e^{16ha},\\
\left|R(\Delta,E)
-\sum_{k=0}^K\frac{\Delta^k}{k!}r_k(E)\right|
&\le
\exp\!\left\{
\left[8r+\rho\log(h/r)+o(1)\right]a
\right\},\\
8r+\rho\log(h/r)&=-1.2999 .
\end{aligned}
\tag{14}
$$

For the first line, the ratio of the evaluation radius to its Cauchy radius is \(1/2\), so the finite geometric sum is at most \(2\). The second line follows by summing the tail on the larger circle. The integer part in \(K\) changes only a fixed prefactor.

The exact augmented module identifies the projected Taylor-polynomial residual with
\(\mathcal E_a(4\pi a)^{-1}\sum_{k\le K}\Delta^k b_k/k!\).
The complete modified-source Padé estimate has normalized rate
\(R_{\rm act}<7.519653\), including the multiplicity (3). Thus this part has \(e^{4\pi\beta a}\)-normalized rate at most

$$
R_{\rm act}+16h<7.519654.
\tag{15}
$$

For the remainder, every growing right-root or turning factor has target/source modulus ratio at most one. The finite multiplier contributes only a bounded ratio, and Legendre extrapolation contributes \(e^{n h_\kappa}\), where \(h_\kappa=\operatorname{arcosh}(4.2)\). The increasing source phase therefore gives the explicit amplification rate

$$
\begin{aligned}
L&=
4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
+.2272\,\operatorname{arcosh}(4.2)\\
&=8.802358682304336\ldots .
\end{aligned}
\tag{16}
$$

This includes source integration, projection, and the larger normalization \(e^{4\pi\beta a}\). Hence the remainder rate is at most

$$
L-1.2999=7.502458682304336\ldots<7.519654.
\tag{17}
$$

The actual-column replacements remain smaller with explicit margins. On the retained source and target,
\(q_{\beta,J}/v_{\beta a}=1+\operatorname{poly}(a)e^{-D_*a}\), where

$$
D_*=4\pi\sqrt{\beta(\beta-z)}
=2.132583810316015\ldots .
\tag{18}
$$

Using (12), the \(e^{4\pi\beta a}\)-normalized weight-replacement rate is at most

$$
L-D_*+8h
=6.66977487198832\ldots+8h.
\tag{19}
$$

The direct \(q_\gamma-v_{\gamma a}\) tail paired with the full source and actual target has rate at most \(4\pi\sqrt z+h<6.65+h\). The low block remains below \(5\). These estimates retain (3) and use the established full target box; no new sign assumption is needed.

## Uniform energy at the endpoint

For completeness, the conversion to the actual quotient in (1a) is uniform even at \(\gamma=\beta\). The fixed-compact theorem in [macroscopic window energy](macroscopic-window-energy.md) gives
\(Q_B(G_{\gamma,a})=e^{-8\pi\gamma a+o(a)}\)
uniformly on every compact scale interval strictly below \(\beta\). The final normalization argument of window block transport gives
\(Q_B(G_{\gamma,a})=e^{-8\pi\beta a+o(a)}\)
uniformly in every shrinking neighborhood \([\beta-\delta_a,\beta]\), \(\delta_a\to0\).

These two statements imply

$$
Q_B(G_{\gamma,a})=e^{-8\pi\gamma a+o(a)}
\quad\text{uniformly for }\gamma\in[\beta-\delta,\beta].
\tag{20}
$$

Indeed, a sequence contradicting uniformity has a subsequence with \(\gamma_a\to\gamma_\infty\). If \(\gamma_\infty<\beta\), it contradicts the fixed-compact theorem. If \(\gamma_\infty=\beta\), enclose that subsequence in a shrinking neighborhood and use its theorem; \(8\pi(\beta-\gamma_a)\to0\), so the two normalized logarithmic rates agree. This proves (20).

The overlap bounds (15), (17), and (19) used \(e^{4\pi\beta a}\). Replacing it by the required \(e^{4\pi\gamma a}\) only decreases them. Equation (20) therefore proves (1a).

## Scope

Both results control individual radial windows on their stated intervals. They supply no Gram bound for arbitrary linear combinations and no bound for the full Schur complement or inverse norm. These upper estimates alone leave the fixed radial interval between the two controlled intervals untreated.

The subsequent [actual radial obstruction](radial-window-obstruction.md) supplies a lower bound greater than \(7.88\) on the larger interval \([\beta-10^{-6},\beta]\), for this same source. It therefore rejects the full inverse estimate while retaining both upper bounds proved here. The maximizing scale may depend on \(a\).
