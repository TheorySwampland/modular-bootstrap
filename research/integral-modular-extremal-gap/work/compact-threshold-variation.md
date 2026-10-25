# A compact threshold anchor at fixed support ratio

For every fixed outer-to-inner ratio \(\rho>2\), a unit-threshold anchor can be supported in \(\Omega_{\rho D}\), have exactly zero complete positive-energy response on \(\Omega_D\), and have total-variation rate at most \(8\pi D\). Its energy has the intrinsic optimal exponent \(8\pi D\). In particular the proposed ratio \(.36/.15=2.4\) is sufficient; a remote support multiplier is not needed for this variation bound.

The construction uses Bessel order \(n\) growing linearly with \(D\) to make the part beyond \(\Omega_{\rho D}\) negligible in the intrinsic threshold energy. It retains the full arithmetic kernel and its scalar rank term. The anchor is signed, and its annulus response is not proved nonnegative. This supplies an actual compact building block, not a complete positive initializer or a new spectral-gap bound.

The subsequent [nested capacity identity](intrinsic-initialization.md) gives the exact compact minimum anchor at every fixed ratio \(\rho>1\), with the same \(8\pi D\) variation-rate bound, through a difference of ordinary inverse prices. The proof below remains an explicit growing-order-window realization at \(\rho>2\); its support restriction is not a restriction on all compact threshold anchors.

The [entry](../ENTRY.md) was read in full. The exact odd-window transform is from [threshold source reduction](threshold-source-reduction.md). The full-kernel lift, intrinsic threshold capacity and independence of the window are from [threshold Schur representation](threshold-schur-representer.md). The sharp shaped inverse rate is [derivative-window energy](derivative-window-energy.md). The scalar integrability step uses the accepted ordinary-measure bounds in [Appendix B](../input/paper/appendices/B-inversion-repair.tex). New deductions await separate review.

## Statement

Write \(I=\Omega_D\), \(C=\rho D\), \(X=\Omega_C\setminus I\), and \(P=1+R\), with the accepted full completed kernel. Let \(Q\) be its global positive quadratic form on compact seeds and on the decaying tails used below. The intrinsic threshold capacity satisfies

$$
\mathfrak c_D=e^{-8\pi D+o(D)}.
\tag{CTV-1}
$$

For every \(\rho>2\) and every \(\eta>0\), there is an actual density anchor \(\theta_D\), for all sufficiently large \(D\), such that

$$
\begin{aligned}
\operatorname{supp}\theta_D&\subset\Omega_{\rho D},&
(P\theta_D)|_I&=0,&
t(\theta_Dd\omega)&=1,\\
Q(\theta_D)&=\mathfrak c_D^{-1}(1+o(1)),&
\|\theta_Dd\omega\|_{\rm TV}
&\le e^{(8\pi+\eta)D}.
\end{aligned}
\tag{CTV-2}
$$

It has no atoms, including at the scalar origin. A diagonal choice of the explicitly described window order yields one family with

$$
\limsup_{D\to\infty}D^{-1}
\log\|\theta_Dd\omega\|_{\rm TV}\le8\pi.
\tag{CTV-3}
$$

The finite-loss version (CTV-2) is sufficient whenever a later source estimate has a strict exponent margin. No uniform assertion for \(1<\rho\le2\) follows from this construction.

## A growing-order normalized window

Fix a sufficiently small \(\epsilon>0\), put

$$
\Lambda=4\pi D,\qquad
n=\lfloor\epsilon D\rfloor,\qquad \nu=n+1,
\qquad d_n(\Lambda)=I_n(\Lambda)-I_{n+1}(\Lambda).
\tag{CTV-4}
$$

For large \(D\), \(n\ge32\). Use the exact window

$$
\begin{aligned}
f_{n,D}(E)
&=\mathbf1_{[0,D]}(E)(1-E/D)^{n/2}
I_n\!\left(\Lambda\sqrt{1-E/D}\right),\\
U_{n,D}&=(f_{n,D}-\mathcal Hf_{n,D})/d_n(\Lambda),\\
(\mathcal Hf)(E)
&=2\pi\int_0^\infty J_0(4\pi\sqrt{EE'})f(E')\,dE'.
\end{aligned}
\tag{CTV-5}
$$

For each \(D\), this is one admissible integer-order window: it is Hankel odd, \(U_{n,D}(0)=1\), and obeys the exact ordinary completion identity

$$
\int_{\rm positive}U_{n,D}\,d\mathscr C[\lambda]
+t(\lambda)=0
\tag{CTV-6}
$$

for every admitted compact source. No uniform Laguerre approximation in the order is assumed: at each fixed \(D\), the order is finite and at least \(32\), so the accepted approximation and tail argument apply. The estimates below provide the needed bounds as \(D\) grows.

For \(E\ge D\), the exact transform gives

$$
U_{n,D}(E)
=-\frac{J_\nu(\Lambda\sqrt s)}
{s^{\nu/2}d_n(\Lambda)},\qquad s=E/D-1,
\tag{CTV-7}
$$

with its entire quotient at \(s=0\).

## Normalization and tail estimate

The elementary Bessel ratio bounds suffice; no fixed-order asymptotic is used at order \(n\asymp D\). Write \(r_k(z)=I_{k+1}(z)/I_k(z)\). The positive series and Jensen inequality used in the fixed-window sign proof give

$$
r_k(z)\ge
\frac{z}{\sqrt{z^2+(k+1)^2}+k+1}
=e^{-\operatorname{arsinh}((k+1)/z)}.
\tag{CTV-8}
$$

Multiplying (CTV-8), using \(\operatorname{arsinh}u\le u\), and applying the elementary integral lower bound \(I_0(z)\ge c e^z/\sqrt z\) yields

$$
I_n(\Lambda)\ge
\frac{c}{\sqrt\Lambda}
\exp\!\left[\Lambda-\frac{n(n+1)}{2\Lambda}\right].
\tag{CTV-9}
$$

The needed lower bound for the difference follows from a separate ratio upper bound. The Riccati equation

$$
r_n'=1-\frac{2n+1}{z}r_n-r_n^2
\tag{CTV-10}
$$

and its positive root give

$$
r_n(z)<
\frac{\sqrt{z^2+(n+\tfrac12)^2}-(n+\tfrac12)}z.
\tag{CTV-11}
$$

Indeed the right side is increasing in \(z\), while \(r_n\) begins strictly below it at zero; at a first contact its derivative would be zero and smaller than the root's derivative. If \((n+1/2)/\Lambda\le1\), then (CTV-11) implies \(1-r_n(\Lambda)\ge(n+1/2)/(2\Lambda)\). Thus

$$
d_n(\Lambda)\ge
\frac{c(n+1/2)}{\Lambda^{3/2}}
\exp\!\left[\Lambda-\frac{n(n+1)}{2\Lambda}\right].
\tag{CTV-12}
$$

For integer \(\nu\ge1\) and real \(z\),

$$
|J_\nu(z)|\le
\min\!\left\{1,\frac{(|z|/2)^\nu}{\Gamma(\nu+1)}\right\}.
\tag{CTV-13}
$$

The first bound follows from the integer Fourier integral; the second follows by taking absolute values in the Poisson integral, whose beta integral gives the stated coefficient. In particular, for \(E\ge D\),

$$
|U_{n,D}(E)|\le
d_n(\Lambda)^{-1}
\min\!\left\{s^{-\nu/2},
\frac{(\Lambda/2)^\nu}{\Gamma(\nu+1)}\right\}.
\tag{CTV-14}
$$

Define

$$
F(\epsilon)=
\epsilon\left[1+\log\frac{2\pi}{\epsilon}\right]
+\frac{\epsilon^2}{8\pi}.
\tag{CTV-15}
$$

For small positive \(\epsilon\), \(F(\epsilon)>0\) and \(F(\epsilon)\to0\). The factorial lower bound \(\Gamma(\nu+1)\ge(\nu/e)^\nu\), (CTV-12), and (CTV-14) show that the supremum of \(U_{n,D}\) on \(E\ge D\) has exponent at most \(-4\pi+F(\epsilon)\) per unit \(D\).

For a row-independent tail \(W\) supported in \(E\ge D\), use the finite weighted norm

$$
\|W\|_*=
\|W\|_{L^2(d\omega)}
+\sum_J\int |W(E)|\,[1+\sqrt E\log(2+E)]\,d\omega_J(E).
\tag{CTV-16}
$$

The full physical kernel bound gives \(0\le Q(W)\le K\|W\|_*^2\), after increasing an absolute constant. Positivity follows by truncating the tail. The physical measure of each dyadic energy shell is polynomial in its endpoint. Applying (CTV-14) on the first shell and its decaying \(s^{-\nu/2}\) branch afterwards therefore gives

$$
\|\mathbf1_{I^c}U_{n,D}\|_*
\le \exp\{[-4\pi+F(\epsilon)]D+o(D)\}.
\tag{CTV-17}
$$

All constants here may depend on fixed \(\epsilon\). The logarithmic kernel factor and all output spin rows are included in (CTV-16).

Now put \(s_0=\rho-1>1\). Outside \(\Omega_C\), \(E\ge C=\rho D\), so \(s\ge s_0\). Also \(s\ge s_0 E/C\) for \(E\ge C\). Using the first branch of (CTV-14) throughout this far region gives

$$
\|\mathbf1_{\Omega_C^c}U_{n,D}\|_*
\le\exp\{[-4\pi-\delta(\epsilon,\rho)]D+o(D)\},
\quad
\delta(\epsilon,\rho)=
\frac{\epsilon}{2}\log(\rho-1)-\frac{\epsilon^2}{8\pi}.
\tag{CTV-18}
$$

Choose

$$
0<\epsilon<\min\{4\pi,\,4\pi\log(\rho-1)\}.
\tag{CTV-19}
$$

Then \(\delta>0\). The important distinction is that the total exterior window pays \(F(\epsilon)\), whereas its far tail gains the strictly positive \(\delta\). Assuming only an \(O(\epsilon^2)\) loss for the total exterior window would omit its turning-point factor in (CTV-14).

## Truncation in the intrinsic energy

Let

$$
W=\mathbf1_{I^c}U_{n,D},\qquad
W_N=\mathbf1_XU_{n,D},\qquad
W_F=\mathbf1_{\Omega_C^c}U_{n,D},
\qquad W=W_N+W_F.
\tag{CTV-20}
$$

For an exterior density \(\psi\), define the exact interior-clearing lift

$$
\Theta\psi=\psi-P_I^{-1}R_{I,I^c}\psi.
\tag{CTV-21}
$$

The subtracted term is supported in \(I\). Write \(\eta=\Theta W\), \(\eta_N=\Theta W_N\), and \(\eta_F=\Theta W_F\). All integrals and quadratic forms converge by (CTV-16). The full Schur identity gives

$$
0\le Q(\Theta\psi)\le Q(\psi).
\tag{CTV-22}
$$

The threshold representer is independent, in the energy quotient, of the choice of admissible unit-origin window. This applies to the present finite order at each \(D\), even though that order varies along the family. Consequently

$$
Q(\eta)=\mathfrak c_D,\qquad
t(\Theta\psi\,d\omega)=-Q(\eta,\Theta\psi).
\tag{CTV-23}
$$

In contrast, (CTV-18) and (CTV-22) give

$$
Q(\eta_F)\le
\exp\{[-8\pi-2\delta]D+o(D)\}
=o(\mathfrak c_D).
\tag{CTV-24}
$$

Since \(\eta_N=\eta-\eta_F\), Cauchy--Schwarz in the positive form now proves the actual relative estimates

$$
\frac{Q(\eta_N)}{\mathfrak c_D}\longrightarrow1,
\qquad
\frac{t(\eta_Nd\omega)}{-\mathfrak c_D}\longrightarrow1.
\tag{CTV-25}
$$

Thus \(t(\eta_Nd\omega)\ne0\) for all large \(D\). Define

$$
\theta_D=
\frac{\eta_N}{t(\eta_Nd\omega)}.
\tag{CTV-26}
$$

It has support in \(\Omega_C\), zero complete response on \(I\), and exactly unit threshold. Equations (CTV-25)--(CTV-26) give \(Q(\theta_D)=\mathfrak c_D^{-1}(1+o(1))\), as claimed.

The direct annulus density is retained exactly:

$$
\theta_D(E,J)=
\frac{U_{n,D}(E)}{t(\eta_Nd\omega)}
\qquad ((E,J)\in X).
\tag{CTV-27}
$$

Its complete annulus response is \(R\theta_D+\theta_D\), not \(R\theta_D\) alone. The expression (CTV-27) is the entire oscillatory quotient (CTV-7) on every open annulus row, restricted at the outer shaped endpoint. Any later pointwise estimate must retain this direct term and its boundary cutoff.

## Ordinary variation

Write \(\eta_N=W_N+h_N\), with

$$
h_N=-P_I^{-1}R_{I,X}W_N.
$$

Its Schur identity gives \(Q(h_N)\le Q(W_N)\). For every fixed \(q>4\pi\), the sharp shaped estimate therefore yields

$$
\|h_N\|_{L^2(I,d\omega)}
\le\operatorname{poly}_q(D)e^{qD}\sqrt{Q(W_N)}
\le
\exp\{[q-4\pi+F(\epsilon)]D+o(D)\}.
\tag{CTV-28}
$$

This Hilbert norm alone does not control scalar ordinary mass. Use the exact equation

$$
h_N=-R_{I,X}W_N-R_{I,I}h_N.
\tag{CTV-29}
$$

The first term has ordinary \(L^1\) norm at most a polynomial in \(D\) times \(\|W_N\|_*\). For the second, the full physical kernel bound followed by Cauchy--Schwarz against \(\sqrt E\) gives an ordinary \(L^1\) bound polynomial in \(D\) times \(\|h_N\|_2\). The scalar output factor is \(\sqrt E\), integrable against \(dE/E\). Thus (CTV-17), (CTV-28), and (CTV-29) imply

$$
\|\eta_Nd\omega\|_{\rm TV}
\le
\exp\{[q-4\pi+F(\epsilon)]D+o(D)\}.
\tag{CTV-30}
$$

This step deliberately uses the energy of the interior correction \(h_N\), bounded by the unprojected near window. Small energy of the full lift \(\eta_N\) alone would not justify the same interior norm estimate, since its interior and annulus pieces can cancel in that quadratic form.

Divide (CTV-30) by the actual threshold in (CTV-25), and use (CTV-1):

$$
\limsup_{D\to\infty}D^{-1}
\log\|\theta_Dd\omega\|_{\rm TV}
\le8\pi+(q-4\pi)+F(\epsilon).
\tag{CTV-31}
$$

For a prescribed \(\eta>0\), first choose a fixed \(\epsilon\) satisfying (CTV-19) and \(F(\epsilon)<\eta/3\), then a fixed \(q>4\pi\) with \(q-4\pi<\eta/3\), and finally take \(D\) sufficiently large. This proves (CTV-2). Choosing these fixed parameters on successive sufficiently large \(D\)-intervals proves the diagonal statement (CTV-3). No quantitative convergence rate for the intrinsic \(o(D)\) in (CTV-1) is needed.

## Scope

The restriction \(\rho>2\) is used explicitly in \(s_0=\rho-1>1\). For \(1<\rho\le2\), the present far-tail bound does not acquire the linear-order gain in (CTV-18); this proof makes no assertion there. At the required ratio \(2.4\), the construction is valid for arbitrarily small fixed \(\epsilon\), with a positive far-energy margin.

The result provides a compact unit-threshold anchor whose energy is asymptotically intrinsic and whose variation has the stated upper rate. It does not prove a sign for \(P\theta_D\) on the annulus, nor does it make the complete vacuum-cleared density positive. It can be combined with a source-dependent clearing estimate without paying for a remote support multiplier, but the actual annulus sign remains a separate requirement.

No numerical scan or earlier certificate was rerun. The proof uses exact Bessel identities, elementary ratio estimates, and the full accepted positive operator.
