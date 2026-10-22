# Threshold representer for the fixed anchor

The unit-origin window gives an exact negative Riesz representer for the threshold functional on seeds whose complete band response vanishes. Its squared energy is an intrinsic threshold capacity
\[
\mathfrak c_D=\exp[-8\pi D+o(D)].
\]
This endpoint statement concerns an anchor-independent quantity. For the specified fixed remote anchor, the observation normalization and anchor energy have the bounds in (15), with its original \(q>4\pi\) retained.

For the actual leading canonical source, the same identity separates the threshold coefficient into an explicitly positive term of attained rate \(R_0-4\pi\kappa\) and a Schur remainder whose available upper bound has that same rate. The remainder's sign and relative coefficient are not controlled. Thus neither a sign for the actual initialized density nor a bound for its weighted positive deficit follows here.

The [entry](../ENTRY.md) was reread in full. The inputs are the unit-origin completion identity and tail estimates in [threshold source reduction](threshold-source-reduction.md), the physical sign of that window in [monotone annulus cost](annulus-monotone-cost.md), and the full inverse and specified anchor of [shaped inversion](shaped-inverse.md). The actual canonical-source comparison is [screened vacuum deficit](screened-vacuum-deficit.md). No arithmetic term is removed from the operator, and no numerical producer is replayed.

## Form domain and exterior tail

Let \(I=\Omega_D\), \(P_I=I+R_I\), and let \(U=U_D\) be the order-\(32\) radial Bessel window on every integer-spin row. Its exact normalization and completion identity are

$$
U(0)=1,\qquad
U(z)+\int R(z,y)U(y)\,d\omega(y)=-c_{J_z},
\qquad
c_0=-1,\quad c_J=2d(|J|)\ (J\ne0).
\tag{1}
$$

Equation (1) is a convergent column-pairing identity. The function \(U\) is not a scalar Hilbert vector at the origin.

Its exterior tail

$$
W=\mathbf1_{I^c}U
\tag{2}
$$

is a Hilbert vector and has sufficiently many finite weighted moments. Indeed, \(I\) contains the disk \(E\le D\), and on its complement

$$
|W(E,J)|\le\operatorname{poly}(D)e^{-4\pi D}
\begin{cases}
1,&D\le E\le2D,\\
(E/D)^{-32/2-3/4},&E\ge2D.
\end{cases}
\tag{3}
$$

The all-spin shell measure is \(O(E)\). The full physical kernel bound therefore makes the quadratic form
\[
Q(v)=\int |v|^2\,d\omega+
      \iint v(x)R(x,y)v(y)\,d\omega(x)d\omega(y)
\]
absolutely convergent for \(W\) and for the compact-band corrections used below. Positivity extends to these vectors by truncating their exterior tails. In particular,

$$
0\le Q(W)\le\operatorname{poly}(D)e^{-8\pi D}.
\tag{4}
$$

These statements retain the scalar rank term of \(R\). Only the tail \(W\), not the unit-origin function \(U\), enters a Hilbert norm.

## Exact Schur identity

Define

$$
h=-P_I^{-1}R_{I,I^c}W,\qquad
\eta_U=W+h.
\tag{5}
$$

Here \(h\) is supported in \(I\). The complete band response vanishes:
\[
(I+R)\eta_U|_I=0.
\]
The Schur identity gives

$$
Q(\eta_U)
=Q(W)-\left\langle R_{I,I^c}W,
  P_I^{-1}R_{I,I^c}W\right\rangle
=Q(W)-Q(h).
\tag{6}
$$

Consequently both \(Q(h)\) and \(Q(\eta_U)\) lie between zero and \(Q(W)\).

For a physical input \(z\), retain the actual inverse column and threshold residual

$$
f_z=P_I^{-1}R_{Iz},\qquad
\zeta_D(z)=c_{J_z}-t(f_z\,d\omega).
\tag{7}
$$

Let \(K_D=R-R_{\cdot I}P_I^{-1}R_{I\cdot}\), and write \(S_D=I+K_D\) as an exterior Schur operator or form. Applying (1) to \(f_z\) gives, for \(z\notin I\),

$$
\begin{aligned}
\zeta_D(z)
&=-U(z)-R_{z,I^c}W
  +R_{zI}P_I^{-1}R_{I,I^c}W\\
&=-S_DW(z).
\end{aligned}
\tag{8}
$$

Thus the exact complete exterior response of \(\eta_U\) is \(-\zeta_D\). The equality is for the full arithmetic kernel. It does not approximate \(\zeta_D\) by \(-U\).

For an exterior Hilbert input \(\psi\) with the same weighted regularity, its band-cleared seed is
\[
\Theta\psi=\psi-P_I^{-1}R_{I,I^c}\psi,
\qquad
t(\Theta\psi\,d\omega)=\langle\zeta_D,\psi\rangle.
\]
Inserting \(\psi=W\) into this identity and using (8) proves

$$
\boxed{
t(\eta_U\,d\omega)=-Q(\eta_U).
}
\tag{9}
$$

The threshold pairing converges absolutely. In particular, the non-Hilbert constant \(c_0=-1\) is never treated as a vector to which \(P_I^{-1}\) is applied.

## Intrinsic threshold capacity

Set

$$
\mathfrak c_D=Q(\eta_U).
\tag{10}
$$

For any admitted unit-threshold seed \(\theta\) with zero complete response on \(I\), write its exterior part as \(\psi\). Then \(\theta=\Theta\psi\), \(\langle\zeta_D,\psi\rangle=1\), and symmetry gives

$$
\boxed{
Q(\eta_U,\theta)
=\langle S_DW,\psi\rangle=-1.
}
\tag{11}
$$

Here \(Q(v,w)=\langle v,(I+R)w\rangle\). Hence \(\mathfrak c_D>0\), and

$$
Q(\theta)\ge\mathfrak c_D^{-1}.
\tag{12}
$$

The vector \(-\eta_U/\mathfrak c_D\) has unit threshold and attains equality in the energy space that admits these decaying tails. Compact anchors approximate that infimum: truncate \(W\), clear the band by \(P_I^{-1}\), and normalize its threshold. At fixed \(D\), the energies converge to \(\mathfrak c_D^{-1}\). This approximation does not assert a uniform fixed support multiplier as \(D\to\infty\), and it does not replace the specified anchor.

If a different unit-origin window with the same weighted regularity is used, the difference of the two full windows has zero origin value and obeys \((I+R)V=0\). Its band-cleared exterior tail equals \(V\) and has zero energy. Therefore \(\eta_U\) is independent of the chosen window in the energy quotient, and \(\mathfrak c_D\) is intrinsic to the band.

Equation (4) gives the upper bound
\[
\mathfrak c_D\le\operatorname{poly}(D)e^{-8\pi D}.
\]
For every fixed \(q'>4\pi\), the accepted remote-anchor construction supplies some compact unit-threshold anchor with
\[
Q(\theta_{D,q'})\le\operatorname{poly}_{q'}(D)e^{2q'D}.
\]
Using it only as a competitor in (12) gives
\[
\mathfrak c_D\ge
\operatorname{poly}_{q'}(D)^{-1}e^{-2q'D}.
\]
The capacity is independent of that competitor's observation multiplier. Taking the charge limit first and then \(q'\downarrow4\pi\) therefore proves

$$
\boxed{
\lim_{D\to\infty}\frac1D\log\mathfrak c_D=-8\pi.
}
\tag{13}
$$

This limiting comparison is legitimate for \(\mathfrak c_D\). It would not justify an endpoint claim for one preselected observation normalization.

## The same fixed remote anchor

Now return to the original fixed \(q>4\pi\), observation set \(O_D\), and normalization
\[
I_D=\|\zeta_D\|_{L^2(O_D,d\omega)}^2,\qquad
\psi_D=\mathbf1_{O_D}\zeta_D/I_D,\qquad
\theta_D=\Theta\psi_D.
\]
The observation set lies in a band of cutoff \(O_q(D)\). Positivity and the polynomial band norm give, by Cauchy–Schwarz against compact observation vectors,

$$
\|\zeta_D\|_{L^2(O_D)}^2
=\|(I+R)\eta_U\|_{L^2(O_D)}^2
\le\operatorname{poly}_q(D)Q(\eta_U)
\le\operatorname{poly}_q(D)e^{-8\pi D}.
\tag{14}
$$

No compact-support assumption is imposed on \(\eta_U\) in this step: truncate its tail in the quadratic form and pass to the limit. The test vectors on the observation set are compactly supported.

Combining (14) with the accepted lower normalization bound, (12), and the accepted upper anchor energy bound yields

$$
\boxed{
\begin{aligned}
\operatorname{poly}_q(D)^{-1}e^{-2qD}
&\le I_D
\le\operatorname{poly}_q(D)e^{-8\pi D},\\
\operatorname{poly}(D)^{-1}e^{8\pi D}
&\le Q(\theta_D)
\le\operatorname{poly}_q(D)e^{2qD}.
\end{aligned}
}
\tag{15}
$$

The lower anchor-energy bound shows that the unit-threshold correction has an intrinsic exponential cost. The upper normalization bound does not make its pointwise response small, because the specified seed divides by \(I_D\). Neither line of (15) asserts equality of the two endpoint rates for the same fixed \(q\).

## Actual canonical-source cancellation

Put \(D=\kappa a\), \(\kappa=.15\), and retain the exact canonical density
\[
\rho_a^{(1)}(E,J)=2D_a(E+J)D_a(E-J).
\]
It is the exact four-vacuum-seed combination of the denominator-one cosine kernel \(Q^{(1)}\): the four subtraction constants cancel. Thus the source is elementary, but the inverse below remains the full \(P_I^{-1}\).

Define

$$
u_a=P_I^{-1}\rho_a^{(1)}|_I,\qquad
\tau_a=t(u_a\,d\omega),\qquad
F_a=\sqrt{\langle\rho_a^{(1)},P_I^{-1}\rho_a^{(1)}\rangle_I}.
\tag{16}
$$

The actual comparison density from the screened-source note is

$$
r_a^{[1]}(x)
=\rho_a^{(1)}(x)-R_{xI}u_a
 +\tau_a A_D(x)
 +M_a\widehat K_D(x,(D,0)).
\tag{17}
$$

The same complete anchor \(A_D\), including its direct density, and the protected integer \(M_a\) occur here.

Apply (1) to \(u_a\), whose complete band response is \(\rho_a^{(1)}\). Together with (5), this gives the exact source identity

$$
\boxed{
\tau_a=L_a+E_a,\qquad
L_a=-\int_I U_D\,\rho_a^{(1)}\,d\omega,\qquad
E_a=\langle h,\rho_a^{(1)}\rangle
    =-\int_{I^c}U_D\,R u_a\,d\omega.
}
\tag{18}
$$

The explicit term is eventually strictly positive and has attained rate

$$
\lim_{a\to\infty}\frac1a\log L_a
=R_0-4\pi\kappa,
\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}.
\tag{19}
$$

To see this while retaining all integer rows, let \(E=ax\), \(J=aj\), and
\[
r=\frac{x+\sqrt{x^2-j^2}}2.
\]
For \(E<D\), the canonical action is \(4\pi\sqrt r\), and the macroscopic negative window has action \(4\pi\sqrt{\kappa(\kappa-x)}-4\pi\kappa\). Since \(r\le x\), their sum is at most
\[
4\pi\sqrt x+4\pi\sqrt{\kappa(\kappa-x)}-4\pi\kappa.
\]
Its maximum is (19), attained at
\[
x_*=\frac{\kappa}{1+\kappa},\qquad j=0.
\]
The exact vacuum null factors remain strictly positive at this point. A fixed-length interval on the scalar row alone gives the matching exponential lower bound, and the other \(O(a)\) rows cost only polynomial factors in the upper bound. The possible positive part of \(U_D\) near the origin has strictly smaller action. On the portion of \(I\) with \(E>D\), the window tail instead gives rate at most \(4\pi\sqrt\kappa-4\pi\kappa<R_0-4\pi\kappa\). Thus it cannot change the eventual sign or rate in (19).

The full inverse-column bound, integrated against this canonical source, gives
\[
\limsup_{a\to\infty}a^{-1}\log F_a\le R_0.
\]
For this estimate the inverse is independent of a remote-anchor choice, so each \(q'>4\pi\) may be used and then \(q'\downarrow4\pi\). Equivalently, use
\[
P_I^{-1/2}\rho_a^{(1)}
=P_I^{1/2}\rho_a^{(1)}
 -P_I^{-1/2}R_I\rho_a^{(1)};
\]
the first term has the smaller canonical rate \(4\pi\sqrt\kappa\), and the second has rate at most \(R_\kappa(q')\).

Equations (4)–(6) and energy Cauchy–Schwarz now imply

$$
|E_a|\le\sqrt{Q(h)}\,F_a,
\qquad
\boxed{
\limsup_{a\to\infty}\frac1a\log|E_a|
\le R_0-4\pi\kappa.
}
\tag{20}
$$

The bound in (20) has the same rate as the positive term in (19). It is an upper bound, not an attained error rate. It provides neither a smaller relative error nor a sign for \(E_a\), so cancellation in (18) is still possible. The sign of the full response (17) also requires its non-threshold inverse term and protected column. The new representer and normalization results therefore identify an unavoidable threshold scale without claiming that the actual canonical positive-deficit moment is below, or above, \(7.539822\ldots\).
