# Finite radial jets of the exact integer-row repair

The exact integer-row construction extends to every prescribed finite order of radial window constraints. At fixed reference cutoff \(C\), an explicit annihilator for all \(C\)-derivatives through order \(\ell\) is
\[
Q_\ell=K^{98+3\ell}R^{65+2\ell}.
\]
Each fixed \(\ell\) changes only fixed propagation ranges and polynomial factors. The actual scalar deficit, finite gap, protected atom, and donor reserve margin are retained.

For the order-\(32\) compact window, derivatives through order \(32\) are ordinary bounded kernels. Higher derivatives are interpreted as distributions in the tilt parameter. This distinction is needed for an actual bounded deficit with no additional regularity. No bound uniform in \(\ell\) growing with the charge is proved.

The [entry](../ENTRY.md) was reread in full. The exact lattice operator, its causal inverse, actual source, and donor reserve are established in [integer window repair](integer-window-repair.md). The two Fourier channels are from [integer window transform](integer-window-transform.md). This note records the finite additional constraints and the ordinary inverse/complete-anchor interface.

## Radial parameter at fixed physical point

Fix the reference \(C\), and use
\[
R^2=C^2-CE+z^2,\qquad z=J/2,\qquad
E=C+\frac{z^2-R^2}{C}.
\]
When differentiating a window in a separate cutoff \(c\), hold the physical variables \((E,J)\) and the tilt \(\theta\) fixed. Put
\[
u=\tanh\theta,\qquad
p_c=c^2-cE+z^2,\qquad
A_\xi=\frac{\lambda^2-\xi^2}{4},
\qquad \lambda=4\pi.
\]
At \(c=C\),
\[
p_c'=2C-E=C+\frac{R^2-z^2}{C},\qquad
p_c''=2,\qquad p_c^{(r)}=0\quad(r\ge3).
\tag{1}
\]

Apart from factors depending only on \(c,u,\xi\), the two Fourier kernels are

$$
e^{i\xi(z+cu)}G_q(p_cA_\xi),
\qquad
e^{i\xi(z+cu)}p_c^{q-1}G_q(p_cA_\xi),
\qquad q=n+\tfrac32,\quad n=32.
\tag{2}
$$

The first is the entire channel. The second is the Fourier transform of the compact channel. The normalization factors \(B^{-n}\), \(B^{n+1}\), and the unit-origin denominator depend only on \(c,u\), so their derivatives do not increase any polynomial degree in \(R,z\).

## Total polynomial degree

Let \(h=1/2\), and use the exact operator

$$
K=S+S^{-1}
-2\cos\!\left(h\sqrt{\lambda^2-\partial_R^2}\right),
\tag{3}
$$

where \(S\) shifts the integer spin by one. For \(\alpha^2=\lambda^2-\xi^2\), the operator \(K\) kills \(e^{\pm\alpha R+i\xi z}\). More generally, if \(P(R,z)\) is a polynomial of total degree \(d\), then

$$
K\bigl(e^{\pm\alpha R+i\xi z}P(R,z)\bigr)
=e^{\pm\alpha R+i\xi z}\widetilde P(R,z),
\qquad \deg\widetilde P\le d-1.
\tag{4}
$$

Indeed, the row shifts translate \(z\) by \(\pm h\), and the radial cosine convolves \(R\) with a fixed finite measure. The leading homogeneous part of \(P\) is unchanged by either translation. Its total coefficient is
\[
2\cos(h\xi)
-2\cos\!\left(h\sqrt{\lambda^2-\alpha^2}\right)=0.
\]
All surviving terms contain at least one translation increment, which lowers the total degree. This proof includes polynomial factors in both variables.

Fix an integer \(\ell\ge0\), and put

$$
m_\ell=2n+1+2\ell,\qquad
N_\ell=3n+2+3\ell,\qquad
M_\ell f=R^{m_\ell}f,\qquad
Q_\ell=K^{N_\ell}M_\ell.
\tag{5}
$$

For \(k\le\ell\),
\[
\partial_p^kG_q(pA_\xi)
=\frac{A_\xi^k}{(q)_k}G_{q+k}(pA_\xi).
\]
The half-integer Bessel expansion therefore writes
\[
R^{m_\ell}\partial_p^kG_q(R^2A_\xi)
\]
as a sum of free exponentials \(e^{\pm\alpha R}\) times polynomials in \(R\) of degree at most \(n+2\ell-k\). Derivatives in \(c\) that produce \(k\) derivatives in \(p\) have polynomial coefficients in \((R,z)\) of degree at most \(2k\), by (1). Derivatives of \(e^{i\xi cu}\) add only parameter factors. Consequently all entire-channel radial derivatives through order \(\ell\), after multiplication by \(R^{m_\ell}\), have total polynomial degree at most

$$
n+3\ell.
\tag{6}
$$

For the compact channel, a Leibniz term in
\[
\partial_p^k[p^{q-1}G_q(pA_\xi)]
\]
with \(j\) derivatives on \(p^{q-1}\) has, after the same multiplication, polynomial degree at most \(3n+1+2\ell-k-j\) before inserting the \(c\)-derivative coefficient. Its final total degree is at most

$$
3n+1+3\ell.
\tag{7}
$$

Equations (4)–(7) prove that \(Q_\ell\) annihilates both channel kernels and all their \(c\)-derivatives through order \(\ell\), evaluated at \(c=C\). The half-integer expansions may have coefficients singular at \(\alpha=0\), but the original kernels are entire there; continuation supplies the identity at \(\xi=\pm\lambda\).

## Ordinary and weak jet

For the actual compact window, the turning-point factor is \(v_+^{\,n}\) times an analytic nonzero factor. Thus its \(c\)-derivatives through order \(n=32\) are bounded, piecewise smooth kernels. The response constructed below has ordinary bounded row densities, so these derivatives are legitimate ordinary pairings, including the moving turning boundary.

For any higher fixed derivative order, use a distribution in \(u\). On the turning set
\[
v=p_c-(cu+z)^2=0,
\]
at the reference cutoff,
\[
\partial_u v=\mp2CR\ne0.
\tag{8}
\]
All response supports stay away from \(R=0\). Therefore integration against a smooth compactly supported test function of \(u\) converts every fixed turning distribution into a smooth radial kernel. It can be paired with the actual bounded density. The Fourier and annihilator argument then proves vanishing of the radial jet as a distribution in \(u\).

In particular, with \(V_\theta^{(c)}\) denoting the original normalized window at cutoff \(c\),

$$
\boxed{
\left.
\int \partial_c^r V_\theta^{(c)}\,dy_\ell
\right|_{c=C}=0,
\qquad 0\le r\le\ell.
}
\tag{9}
$$

For \(r\le32\), this is an ordinary pairing for every finite real \(\theta\). For higher \(r\), it has the weak meaning just specified; wherever the ordinary derivative pairing exists, it has the same value. Alternatively, choosing a larger fixed Bessel order \(n\ge\max(32,\ell)\) gives ordinary kernels for the prescribed number of derivatives, with the corresponding constants in (5).

## Actual source and reserve

Let \(\mu=d_a(E)dE/E\) be the actual bounded scalar deficit of the specified initializer, supported in \(g<E<.18a\), and transform it to ordinary radial density on row \(J=0\). Use the same causal inverse \(G_1\) of \(K\) as in the main note, and define

$$
W_\ell=G_1^{*N_\ell}*(M_\ell^{-1}\mu),
\qquad
y_\ell=M_\ell K^{N_\ell}(\chi W_\ell)
=\mu-\nu_\ell,
\qquad
\nu_\ell=-M_\ell[K^{N_\ell},\chi]W_\ell.
\tag{10}
$$

The cutoff \(\chi\) changes from zero to one within distance \(1\) of
\[
R_d=.7R_*a,\qquad
R_*=\sqrt{\beta(\beta-\kappa)},\qquad
(\kappa,\beta)=(.15,.36).
\]
For each fixed \(\ell\), the convolution power is fixed. Its sign may change with the parity of \(N_\ell\), but its total-variation bound remains

$$
\sum_J |(G_1^{*N_\ell})_J|([0,T])
\le \operatorname{poly}_\ell(T)e^{4\pi T}.
\tag{11}
$$

No derivative of \(d_a\) is taken. Convolution with locally finite measures and application of a fixed finite-total-variation operator preserve ordinary bounded row densities. The donor slab is

$$
|R-R_d|\le 1+\frac{N_\ell}{2}.
\tag{12}
$$

The inverse's causal delay and the forward operator's diamond support cancel exactly in the support estimate:
\[
R+\frac{|J|}{2}\le R_s^+\le R_*a<C.
\]
Thus the physical region is preserved. The source is unchanged, the donor remains above the finite gap \(g\) for sufficiently large \(a\), and the protected scalar atom is untouched.

The fixed added slab width changes limiting support coordinates only by \(O_\ell(a^{-1})\). The same density calculation as in the main note gives

$$
\|\nu_\ell\|_\infty
\le\operatorname{poly}_\ell(a)
\exp\!\left[(R_0+\eta+4\pi\cdot .3R_*)a+o(a)\right],
\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}.
\tag{13}
$$

The least canonical action on the limiting donor support remains \(6.266002854734\ldots\), whereas the rate before \(\eta\) in (13) is \(6.255759902696\ldots\). Hence the reserve margin

$$
.010242952037\ldots
\tag{14}
$$

is unchanged by every fixed jet order. Choose the fixed anchor loss \(\eta\) smaller than this margin. Negative donor density is then absorbed by the actual available reserve after the prescribed fixed floor is retained.

This constructs one response for each prescribed fixed \(\ell\). It is not one response satisfying all orders simultaneously, and (11)–(13) are not estimates for \(\ell=\ell(a)\to\infty\).

## Complete modular interface

Each \(y_\ell\) is bounded, has finitely many integer rows, and is supported in a compact physical-interior subset of \(\Omega_C\). The accepted ordinary inverse therefore gives a finite-energy seed
\[
\lambda_\ell=P_C^{-1}y_\ell,
\qquad
\mathcal E_\ell^2
=Q(\lambda_\ell)
=\langle y_\ell,P_C^{-1}y_\ell\rangle,
\]
whose complete band response is exactly \(y_\ell\). The seed energy is finite at each charge; no useful asymptotic rate is asserted.

Set \(z_\ell=t(\lambda_\ell\,d\omega)\). The zeroth radial constraint in (9), at \(\theta=0\), and the complete unit-origin identity give

$$
z_\ell=-\int_{\Omega_C^c}U_C\,R\lambda_\ell\,d\omega,
\qquad
|z_\ell|\le\operatorname{poly}(a)e^{-4\pi C}\mathcal E_\ell.
\tag{15}
$$

Take an accepted complete remote unit-threshold anchor \(\theta_C\) whose band response vanishes, and use
\[
\eta_\ell=\lambda_\ell-z_\ell\theta_C.
\]
This preserves the exact band response, the vacuum, the protected scalar atom, and the actual zero threshold. The anchor's direct density is part of the exterior response. For a fixed allowed anchor parameter \(q_C>4\pi\),

$$
\sqrt{Q(\eta_\ell)}
\le\operatorname{poly}(a)e^{(q_C-4\pi)C}\mathcal E_\ell.
\tag{16}
$$

Thus the construction has a formal exact modular realization of its repaired scalar band. A strict useful bound on \(\mathcal E_\ell\), the exterior reserve, and the remaining nonzero-spin deficits is still required. Finite radial-jet cancellation does not supply those bounds by itself.
