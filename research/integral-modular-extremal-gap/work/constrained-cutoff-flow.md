# Cutoff flow with the threshold constraint

The intrinsic minimum initializer has an exact positive boundary-energy flow after its threshold is imposed. The boundary value in this flow is the complete initialized continuum itself. The threshold feedback changes the screened kernel by a rank-one term; it cannot be omitted from the evolution.

Initializers at nested cutoffs have orthogonal increments in the full positive form. Consequently a signed mixture has an exact Stieltjes energy formula, with the square of its cumulative cutoff weight. Cancellation between the coefficients is retained in that cumulative weight, but distinct cutoff increments cannot cancel each other's energy. These identities support the exploration of signed cutoff mixtures; they do not supply positivity of such a mixture.

The [entry](../ENTRY.md) was reread in full. The ordinary screened flow is [shaped cutoff flow](shaped-cutoff-flow.md), and the intrinsic capacity and compact Schur identities are [nested threshold capacity](intrinsic-initialization.md). The fixed-window tail estimates and complete canonical pairing are in [threshold Schur representation](threshold-schur-representer.md) and [negative intrinsic annulus](intrinsic-annulus-sign.md). All kernels below are the full completed kernels. The new deductions await independent review.

## Fixed datum and actual profile

Fix a charge $a$, a protected unit atom $\nu=\delta_{(D,0)}$, and let the cleared cutoff $B$ vary over $B\ge D>0$. Keep this same atom at every cutoff. Put

$$
f=\rho_a^{\rm MWK}+R\nu,\qquad
u_B=P_B^{-1}f|_{\Omega_B},\qquad
h_B=f-R(u_Bd\omega),\qquad
\sigma=6-t(\nu).
\tag{CCF-1}
$$

The density $u_B$ is extended by zero. The function $h_B$ is defined by the displayed kernel formula, including at the shaped boundary. It equals $u_B$ on the band as a Hilbert vector. Let $\zeta_B,\eta_B,\mathfrak c_B$ be the intrinsic threshold price, representer, and capacity. Define

$$
\tau_B=\sigma+t(u_Bd\omega),\qquad
q_B=-u_B-\frac{\tau_B}{\mathfrak c_B}\eta_B,\qquad
\mathcal J(B)=Q(q_B).
\tag{CCF-2}
$$

This is the intrinsic minimum-energy density for the affine constraints

$$
(Pq_B)|_{\Omega_B}=-f|_{\Omega_B},\qquad
t(q_Bd\omega)=\sigma.
\tag{CCF-3}
$$

The complete positive-energy measure retains the single atom $\nu$, has zero continuum in $\Omega_B$, and has exterior continuum

$$
r_B=h_B+\frac{\tau_B}{\mathfrak c_B}\zeta_B
\qquad\text{on }\Omega_B^c.
\tag{CCF-4}
$$

Whenever a boundary value of $r_B$ occurs below, it means the exterior trace of (CCF-4). It need not equal the zero interior continuum. The prescribed atom is never assigned a Hilbert norm. Orthogonality of the interior inverse and threshold anchor gives

$$
\mathcal J(B)=
\langle f,P_B^{-1}f\rangle_{\Omega_B}
+\frac{\tau_B^2}{\mathfrak c_B}.
\tag{CCF-5}
$$

## Capacity derivative and finite constrained Schur operator

For $D<B<C$, set $X=\Omega_C\setminus\Omega_B$,

$$
S=I_X+K_B|_{X\times X},\qquad
\Gamma=\langle\zeta_B,S^{-1}\zeta_B\rangle_X
=\mathfrak c_B-\mathfrak c_C.
\tag{CCF-6}
$$

The same identities are valid with $B=D$. On a fixed compact interval of positive cutoffs, the complete screened kernel is bounded on the finite shell and $S^{-1}=I_X+O(C-B)$. The boundary measure is $dB/B$ on each active integer-spin row. Thus (CCF-6) gives

$$
\boxed{\mathfrak c'_B
=-\frac1B\sum_{|J|<2B}\zeta_B(x_J(B))^2,\qquad
x_J(B)=\left(B+\frac{J^2}{4B},J\right).}
\tag{CCF-7}
$$

The formula holds almost everywhere. Capacity is absolutely continuous across a spin-row birth, which has no point mass. A right derivative, when used at a birth, includes the newly active rows. This is an identity for the intrinsic capacity, not a derivative of a nonintegrable scalar constant.

Define the threshold-constrained screened kernel and its finite shell operator by

$$
\widehat K_B(x,y)
=K_B(x,y)-\frac{\zeta_B(x)\zeta_B(y)}{\mathfrak c_B},\qquad
\widehat S=I_X+\widehat K_B|_{X\times X}.
\tag{CCF-8}
$$

Since $\Gamma<\mathfrak c_B$, this operator is strictly positive and invertible on the finite shell. The rank-one inverse formula is exact:

$$
\boxed{\widehat S^{-1}
=S^{-1}+\frac{(S^{-1}\zeta_B)\otimes(S^{-1}\zeta_B)}{\mathfrak c_C}.}
\tag{CCF-9}
$$

In fact $S^{-1}\zeta_B=\zeta_C|_X$, by the density formula for the compact minimum anchor. The small remaining capacity $\mathfrak c_C$ is therefore an explicit part of the new inverse. Replacing $\widehat S$ by $S$ would omit the cost of holding the threshold fixed.

For clarity, let $\mathcal L_Bw=w-P_B^{-1}R_{\Omega_B,X}w$ be the ordinary inner-clearing lift and let $\theta_B^*=-\eta_B/\mathfrak c_B$. Its threshold-free version is

$$
\mathcal M_Bw
=\mathcal L_Bw-\langle\zeta_B,w\rangle_X\theta_B^*.
\tag{CCF-10}
$$

Its complete response on $X$ is $\widehat Sw$, and

$$
Q(\mathcal M_Bw)=\langle w,\widehat Sw\rangle_X.
\tag{CCF-11}
$$

The direct tail of $\theta_B^*$ is included. Thus this lift is generally not compactly supported, although its added response constraint is on a finite shell.

## Exact enlargement and boundary flow

Clearing the additional shell requires response $-r_B|_X$. The minimum change is therefore

$$
q_C-q_B=-\mathcal M_B(\widehat S^{-1}r_B|_X)
\quad\text{in the positive-form quotient},
\tag{CCF-12}
$$

and

$$
\boxed{\mathcal J(C)-\mathcal J(B)
=Q(q_C-q_B)
=\langle r_B,\widehat S^{-1}r_B\rangle_X.}
\tag{CCF-13}
$$

One way to justify minimality is to use the nested affine constraint spaces in (CCF-3). Their minimum-norm vectors are orthogonal to all homogeneous variations at their own cutoff. The difference $q_C-q_B$ is homogeneous at $B$, giving orthogonality to $q_B$. The lift in (CCF-12) is also orthogonal to all homogeneous variations at $C$; its pairing with such a variation is the pairing of $w$ with that variation's zero response on $X$. Hence it gives the same minimum vector modulo null directions. This argument also proves (CCF-13) without a formal differentiation of the source.

For fixed exterior arguments outside $\Omega_C$, finite elimination yields

$$
\begin{aligned}
r_C(x)&=r_B(x)
-\langle\widehat K_B(x,\cdot),\widehat S^{-1}r_B\rangle_X,\\
\widehat K_C(x,y)&=\widehat K_B(x,y)
-\langle\widehat K_B(x,\cdot),
\widehat S^{-1}\widehat K_B(\cdot,y)\rangle_X.
\end{aligned}
\tag{CCF-14}
$$

The second identity also follows by inserting (CCF-9) into the ordinary Schur update and the capacity difference identity. As in the ordinary cutoff flow, these are identities of continuous exterior kernel representatives; an identity kernel on the shell is not evaluated as a pointwise function.

Taking a thin shell in (CCF-13)--(CCF-14) proves

$$
\boxed{
\begin{aligned}
\mathcal J'(B)
&=\frac1B\sum_{|J|<2B}|r_B(x_J(B))|^2,\\
\partial_Br_B(x)
&=-\frac1B\sum_{|J|<2B}
\widehat K_B(x,x_J(B))r_B(x_J(B)),\\
\partial_B\widehat K_B(x,y)
&=-\frac1B\sum_{|J|<2B}
\widehat K_B(x,x_J(B))\widehat K_B(x_J(B),y).
\end{aligned}}
\tag{CCF-15}
$$

The external arguments are fixed while the cutoff moves below their shaped radii. Boundary motion would add the ordinary energy derivative. Each formula holds almost everywhere and integrates across the row births.

The threshold feedback can also be seen directly. The ordinary inverse flow gives

$$
\tau'_B=\frac1B\sum_{|J|<2B}\zeta_B(x_J(B))h_B(x_J(B)).
\tag{CCF-16}
$$

Combining this with (CCF-7), the ordinary flows of $h_B$ and $\zeta_B$, and (CCF-4), changes every occurrence of $K_B$ in the final profile evolution to $\widehat K_B$. Differentiating (CCF-5) similarly completes the square to the first line of (CCF-15).

In particular, for any finite $D<C$,

$$
\boxed{Q(q_C-q_D)
=\int_D^C\frac{dB}{B}
\sum_{|J|<2B}|r_B(x_J(B))|^2.}
\tag{CCF-17}
$$

This is the energy of the actual threshold-preserving enlargement, including all spin rows and the full initialized response. The integrand is nonnegative, but neither kernel flow is an entrywise positive evolution.

## Orthogonal cutoff mixture

Take $D=B_0<B_1<\cdots<B_m$. Distinct increments $q_{B_i}-q_{B_{i-1}}$ are pairwise orthogonal in $Q$. Indeed, an earlier increment is the difference of two minimum vectors at cutoffs at most $B_{j-1}$, while a later increment is a homogeneous variation at both of those cutoffs. Both minimum vectors are orthogonal to it. The first minimum vector $q_D$ is orthogonal to every increment.

For arbitrary real coefficients $\alpha_i$ with $\sum_{i=0}^m\alpha_i=1$, define

$$
q_\alpha=\sum_{i=0}^m\alpha_iq_{B_i},\qquad
H_i=\sum_{k=i}^m\alpha_k.
\tag{CCF-18}
$$

Then

$$
\boxed{Q(q_\alpha)
=\mathcal J(D)+\sum_{i=1}^m H_i^2
\bigl[\mathcal J(B_i)-\mathcal J(B_{i-1})\bigr].}
\tag{CCF-19}
$$

The coefficients may depend on charge and may be exponentially large. Equation (CCF-19) remains exact. It is the cumulative weights, rather than the individual coefficient squares, that enter the energy.

More generally, for a finite signed cutoff measure $\alpha$ on $[D,C]$ of total mass one, take its Bochner mixture of the continuous minimum vectors in the positive-form Hilbert completion. With $H(B)=\alpha([B,C])$, approximation by finite mixtures gives

$$
Q\!\left(\int_{[D,C]}q_B\,d\alpha(B)\right)
=\mathcal J(D)+\int_{(D,C]}H(B)^2\,d\mathcal J(B).
\tag{CCF-20}
$$

There is no ambiguity at an atom of $\alpha$, since $\mathcal J$ is continuous. Ordinary measure and threshold regularity of the mixture must additionally hold if it is used as a physical source; the Hilbert identity alone does not assert those properties. Finite mixtures already have them.

## Attained energy scale of the actual family

For $D=\kappa a$, a fixed $\kappa>0$, and $B=ba$ with fixed $b\ge\kappa$, the actual family has

$$
\boxed{\lim_{a\to\infty}\frac1a\log\sqrt{\mathcal J(ba)}
=R(b),\qquad R(b)=4\pi\sqrt{b(1+b)}.}
\tag{CCF-21}
$$

The upper bound is the accepted full-source bound with $b$ as the cleared-cutoff ratio. The protected unit atom stays at $\kappa a$; its inverse-column rate is no larger than $4\pi\sqrt{b(b-\kappa)}<R(b)$. The full MWK remainder and the constant threshold contribution also have smaller rates. The interior/anchor orthogonality in (CCF-5) gives the stated upper bound for this same initializer, rather than for separately optimized choices.

For the matching lower bound, use the fixed-order unit-origin odd window $U_B$. Cut it smoothly to $w_B$ below energy $B$, with a transition of bounded width, and write $\delta_B=U_B-w_B$. The support of $w_B$ lies in $\Omega_B$, its complete vacuum pairing satisfies

$$
-\int w_B\rho_a^{\rm MWK}\,d\omega
=\exp\{[R(b)-4\pi b]a+o(a)\},
\qquad Q(\delta_B)\le e^{-8\pi ba+o(a)}.
\tag{CCF-22}
$$

The first expression is eventually positive. Its scalar saddle is $E/a=b/(1+b)<b$; all other spin rows and denominators are retained in the existing window estimate. Since the continuum vanishes on the support of $w_B$, its pairing with the complete spectrum is just the protected atom's value $w_B(D)$, which has at most polynomial size. The exact full-window source identity, with threshold six, therefore gives

$$
\exp\{[R(b)-4\pi b]a+o(a)\}
\le e^{-4\pi ba+o(a)}\bigl(1+\sqrt{Q(q_B)}\bigr)
+\operatorname{poly}(a).
\tag{CCF-23}
$$

Here the protected atom's induced tail is estimated separately by its physical kernel column. The exponentially growing vacuum is paired only with the compact test. Since $R(b)-4\pi b>0$, (CCF-23) proves the lower bound in (CCF-21). The same lower bound applies to any admitted source with the specified cleared continuum, unit protected atom, and threshold.

For fixed $b_1<b_2$, (CCF-21) and (CCF-13) now give

$$
\lim_{a\to\infty}\frac1a
\log\sqrt{Q(q_{b_2a}-q_{b_1a})}=R(b_2).
\tag{CCF-24}
$$

Thus moving the cleared cutoff across a fixed macroscopic shell has an attained cost, and the exact mixture formula retains those costs without an absolute coefficient bound. Dense cutoff distributions may still exploit their cumulative weights. Whether they, or more general signed annulus redistributions, produce a positive response within the exterior variation budget remains unresolved.

The corresponding formulas with one fixed compact outer support use capacity $\mathfrak c_B-\mathfrak c_{\rm outer}$ and are recorded in [nested cutoff mixture](nested-cutoff-mixture.md). The [ordinary boundary derivative](cutoff-derivative-cost.md) explains why collapsing cutoff differences can have bounded variation but divergent Hilbert energy, and supplies a separate necessary transport cost for dense mixtures. Those ordinary-measure statements are not consequences of assigning a Hilbert norm to the derivative's boundary atoms.
