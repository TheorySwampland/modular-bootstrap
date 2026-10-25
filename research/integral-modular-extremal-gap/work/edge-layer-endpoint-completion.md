# Completing the outer annulus from a strict obstacle entry

A strict entry bound for the actual obstacle now suffices for a full-annulus positive ordinary repair. The conditional plateau need not be continued through its singular outer endpoint. Freeze it at a fixed cutoff sufficiently close to the outer support, fill its remaining thin physical-edge deficit, and cancel the resulting threshold with a small signed change of the available canonical density. The threshold price can have either sign.

At the fixed parameters $\kappa=.15$, $\beta=.36$, a strict entry root-energy rate below $2\pi$ consequently gives a full compact initializer with that same upper rate, strictly below the integer-transfer reserve $T=4\pi\sqrt\beta$. The entry estimate itself is still open.

The [entry](../ENTRY.md) was reread in full. The inputs are the [actual obstacle plateau](edge-driven-obstacle-plateau.md), the [complete warm-response estimate](canonical-comparison-obstacle-envelope.md), the [full inverse and price bounds](homogeneous-canonical-obstacle-reduction.md), the [threshold Schur identity](threshold-bracket-annulus-repair.md), and the [ordinary repair transfer](nonnegative-annulus-integer-transfer.md) with its [energy-only exterior estimate](energy-floor-integer-transfer.md). This is a new deduction with the full physical operator, every spin row, the scalar rank term and exact threshold retained; it awaits independent review. No numerical certificate is used.

## Statement

Keep $D=\kappa a$, $C=\beta a$, and the actual protected unit at $(D,0)$. Let $\mathcal E_a(B)$ be the restricted obstacle energy. Suppose

$$
\limsup_{a\to\infty}\frac1a\log\sqrt{\mathcal E_a(a/4)}<2\pi.
\tag{EEC-1}
$$

Choose $H$ strictly between that upper rate and $2\pi$, also with $H>R_{\rm pos}>R_\kappa$. The plateau supplies, for every fixed $b\in(1/4,\beta)$, an actual ordinary correction $\eta_B$ with zero inner response and zero threshold such that

$$
B=ba,\qquad Q(\eta_B)^{1/2}\le e^{Ha+o(a)},\qquad
 g_B\ge0\ \text{on }\Omega_B\setminus\Omega_D.
\tag{EEC-2}
$$

Here $g_B$ is the full initialized continuum. On $Y=\Omega_C\setminus\Omega_B$, the complete response estimate and the strictly smaller original-source rate give

$$
|g_B-\rho_a^{(1)}|\le e^{Ha+o(a)}.
\tag{EEC-3}
$$

Every $o(a)$ below is uniform on its stated region after the fixed parameters are chosen. We prove that, for $b$ sufficiently close to $\beta$, there is an ordinary source $\xi_a$ supported in $\Omega_C$, with zero threshold and zero response on $\Omega_B$, for which

$$
g_B+P\xi_a\ge0\quad\text{on }Y,
\qquad Q(\xi_a)^{1/2}\le e^{(H-\epsilon)a+o(a)}
\tag{EEC-4}
$$

for some fixed $\epsilon>0$. Thus the total root-energy upper rate remains at most $H<T$. The protected atom is never assigned a Hilbert norm.

## Warm price capacity

Write $\rho=\rho_a^{(1)}$, $h=\zeta_C|_Y$, and

$$
\begin{aligned}
 S_b&=4\pi\sqrt b,& T&=4\pi\sqrt\beta,\\
 I_b&=4\pi\sqrt{\beta(\beta-b)},& e_b&=4\pi(\beta-b),\\
 P_b&=-4\pi\beta+I_b,& p_b&=-4\pi\beta+e_b.
\end{aligned}
\tag{EEC-5}
$$

The complete directional inverse and normalized price estimates imply

$$
\sup_Y|h|\le e^{P_ba+o(a)},\qquad
\sup_{x\in Y}Q(P_C^{-1}R_{\cdot x})^{1/2}
\le e^{I_ba+o(a)}.
\tag{EEC-6}
$$

Indeed, with shaped radius $r=(E+\sqrt{E^2-J^2})/2$, one has
$C(\tau_J(C)-E)=(C-r)(C-J^2/(4r))\le C(C-B)$.
The accepted bounds hold with any fixed coefficient $q>4\pi$; all subsequent inequalities have strict margins, so $q$ can be chosen sufficiently close to $4\pi$. This justifies the endpoint action notation in (EEC-5)--(EEC-6).

Let $S_{B,C}$ be the unprojected Schur operator on $Y$. Its exact price identity and positivity give

$$
\langle h,S_{B,C}h\rangle
=\mathfrak c_B-\mathfrak c_C=e^{-8\pi ba+o(a)},
\qquad 0<S_{B,C}\le P_Y\le\operatorname{poly}(a)I.
\tag{EEC-7}
$$

Consequently $\|h\|_{L^2(Y)}^2\ge e^{-8\pi ba+o(a)}$. This is a lower capacity estimate for the actual price, independent of its sign.

Choose a fixed $\lambda>0$, and remove only a physical-edge layer:

$$
Z=\{(E,J)\in Y:E-|J|\ge e^{-\lambda a}\}.
\tag{EEC-8}
$$

The scalar row already satisfies this condition. The ordinary measure of the removed nonzero-spin layer is at most $\operatorname{poly}(a)e^{-\lambda a/2}$. By (EEC-6), its price-square integral has rate at most $2P_b-\lambda/2$. Therefore, if

$$
\lambda>4(P_b+4\pi b),
\tag{EEC-9}
$$

at least half of the lower price-square capacity in (EEC-7) remains on $Z$, for all large charges.

The exact canonical null factors give
$\rho\ge e^{(S_b-\lambda)a+o(a)}$ on $Z$ and $\rho\le e^{Ta+o(a)}$ on all of $Y$. If also $\lambda<S_b-H$, then (EEC-3) gives $g_B\ge\rho/2$ on $Z$. Hence the weighted price-square capacity

$$
K_a:=\int_Z\rho h^2\,d\omega
\ge e^{k_ba+o(a)},\qquad k_b=S_b-\lambda-8\pi b
\tag{EEC-10}
$$

is available in a region where both signs of a sufficiently small relative density change preserve positivity. No pointwise lower bound for $|h|$ is used.

## Filling the edge deficit

Set $v=(g_B)_-\mathbf1_Y$. The canonical lower bound and (EEC-3) confine its support to
$E-|J|\le e^{-(S_b-H)a+o(a)}$; it is absent on the scalar row for large charge. The same physical-edge measure estimate gives

$$
\begin{aligned}
\|v\|_{L^1(d\omega)}&\le e^{Ma+o(a)},
& M&=\tfrac32H-\tfrac12S_b,\\
\|v\|_{L^2(d\omega)}&\le e^{Aa+o(a)},
& A&=\tfrac54H-\tfrac14S_b.
\end{aligned}
\tag{EEC-11}
$$

For a point in this layer, $|J|/2\ge B-o(1)$ and
$C(\tau_J(C)-E)=(C-|J|/2)^2-C(E-|J|)$.
Thus (EEC-6) improves on its support to inverse-column rate $e_b$ and price rate $p_b$. Put

$$
q_a=\int_Y h v\,d\omega.
\qquad |q_a|\le e^{(M+p_b)a+o(a)}.
\tag{EEC-12}
$$

For every ordinary density $d$ supported in $Y$, the full identity $P_C^{-1}d=d-P_C^{-1}R_Cd$, the polynomial norm of $P_C$, and the directional column bound give

$$
Q(P_C^{-1}d)^{1/2}
\le\operatorname{poly}(a)\|d\|_2+
\int_Y |d(x)|Q(P_C^{-1}R_{\cdot x})^{1/2}\,d\omega(x).
\tag{EEC-13}
$$

In particular, $P_C^{-1}v$ has upper root-energy rate $\max\{A,M+e_b\}$. It fills the deficit exactly inside the support but generally has threshold $q_a$.

## Exact threshold correction from the warm density

Use the available square capacity rather than selecting a price sign. Define

$$
d_a=-\frac{q_a}{K_a}\rho h\mathbf1_Z,
\qquad \delta_a=v+d_a,
\qquad \xi_a=P_C^{-1}\delta_a.
\tag{EEC-14}
$$

Every density is ordinary and Hilbert on its compact support. The exact threshold identity is

$$
t(\xi_a)=\int_{\Omega_C}\zeta_C\delta_a\,d\omega
=q_a-\frac{q_a}{K_a}\int_Z\rho h^2\,d\omega=0.
\tag{EEC-15}
$$

Also $P\xi_a=\delta_a$ on $\Omega_C$, so the old inner response is unchanged. The relative donor change satisfies

$$
\frac{|d_a|}{\rho}\le
 e^{Ja+o(a)},\qquad
J=M+p_b-k_b+P_b.
\tag{EEC-16}
$$

When $J<0$, it is eventually below $1/2$. On $Z$, where $v=0$ and $g_B\ge\rho/2$, this preserves nonnegativity. Outside $Z$, the donor is absent and $v$ fills the entire negative part. Thus the whole annulus is nonnegative.

The volume of $Y$ is subexponential. From $\rho\le e^{Ta+o(a)}$, both the ordinary $L^1$ and $L^2$ norms of $d_a$ have upper rate $J+T$. Equation (EEC-13) therefore bounds its inverse root energy by $J+T+I_b$. In total,

$$
Q(\xi_a)^{1/2}
\le e^{La+o(a)},\qquad
L=\max\{A,M+e_b,J+T+I_b\}.
\tag{EEC-17}
$$

## Choosing a fixed outer collar

All needed inequalities have room. First choose
$0<\lambda<(T-H)/4$ and then take the fixed $b<\beta$ sufficiently close to $\beta$. As $b\uparrow\beta$,

$$
\begin{aligned}
4(P_b+4\pi b)&\longrightarrow0,& S_b-H&\longrightarrow T-H,\\
J&\longrightarrow\tfrac32(H-T)+\lambda<0,\\
A&\longrightarrow\tfrac54H-\tfrac14T<H,\\
M+e_b&\longrightarrow\tfrac32H-\tfrac12T<H,\\
J+T+I_b&\longrightarrow\tfrac32H-\tfrac12T+\lambda<H.
\end{aligned}
\tag{EEC-18}
$$

Hence (EEC-9), $\lambda<S_b-H$, $J<0$ and $L<H$ all hold for one fixed collar, with a strictly positive margin. All choices are made before the charge limit; there is no unproved uniform passage of the obstacle minimizer to $C$.

The triangle inequality in the full positive energy form now gives the rate $H$ for the completed compact initializer. The original compact minimum has the smaller rate $R_\kappa$, the frozen obstacle correction has rate at most $H$, and the new completion costs strictly less. Full-annulus positivity, the protected unit and threshold zero hold exactly. Since $H<T$, the accepted ordinary-source transfer applies.

This closes the outer endpoint conditional on (EEC-1), without assuming a threshold-price sign or a positive lower floor at physical edges. Together with the homogeneous canonical reduction, the unresolved annulus construction is now concentrated on a positive retained profile for the reduced problem with root-energy rate strictly below $2\pi$ at $B=a/4$. No such profile is constructed here, and the main spectral bound is unchanged.
