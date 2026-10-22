# Actual nodal sign and Bessel phase in the spectral packet

The alternating derivative sign of the positive-zero product cancels exactly against the phase of the genuine Bessel window at every actual sample. What remains is the actual Padé nodal value times the sine of a difference of Bessel phases, with a positive amplitude. The Padé factor has exactly its degree many discrete sign changes. On a fixed macroscopic spectral interval away from the turning point, the sine has only $O(\sqrt a)$ sign changes on the moving scale $H=B-\tau\sqrt a$, provided $\tau$ stays in a compact subset of $(0,\infty)$ and the physical spin shift is at most $c_0\log a$.

In particular, the existing actual-root brackets put more than one third of the degree's worth of Padé roots in the fixed normalized-energy interval $[.4,1]$. The product of the Padé and sine factors therefore still has at least $m/3-O(\sqrt a)$ nodal sign changes there. This identifies the signed structure of the remaining packet. It supplies neither an absolute cancellation estimate nor a nonvanishing lower bound for its full contraction.

The [entry](../ENTRY.md) was read in full. The packet and its complete source transform are those of [joint spectral packet](joint-spectral-packet.md). The exact positive orthogonality is from [resolvent orthogonality](resolvent-orthogonality.md), the Bessel equation and its positive polynomial are from [the real-zero theorem](real-zero.md), and the actual discrete root brackets are recorded in [the Padé moment calculation](pade-complex-moment.md). No source, row denominator, sample sequence, or projection degree is changed. This new deduction awaits independent review.

## Exact discrete sign

Fix a physical row with translation $\delta=J^2/(4B)$, and write

$$
q_n=p_{n,a}+\frac{\delta}{ad},\qquad
Q=Q_{r,a},\qquad r=\frac{\delta}{ad},\qquad
\deg Q=m.
\tag{1}
$$

The exact weighted Padé theorem gives a monic polynomial $W_r$ of degree $2m+1$, all of whose roots are in $(-1,1)$, such that

$$
\sum_{n\ge1}Q(q_n)R(q_n)
\frac{h_{n,a}}{W_r(q_n)}=0,
\qquad \deg R\le m-1,
\qquad h_{n,a}>0.
\tag{2}
$$

All the integrals used below converge by that theorem. Let $\zeta_1<\cdots<\zeta_m$ be the actual simple roots of $Q$. They are strictly above the first support point $q_1$.

Every two consecutive roots of $Q$ have a support point strictly between them. Otherwise, taking

$$
R(x)=\frac{Q(x)}{(x-\zeta_i)(x-\zeta_{i+1})}
\tag{3}
$$

in (2) gives a strictly positive sum: the quadratic denominator is nonnegative on the support, and its apparent values at a coincident endpoint are interpreted by the polynomial expression in (3). This contradicts orthogonality. Consequently each closed interval $[q_n,q_{n+1}]$ contains at most one root of $Q$. If $Q(q_n)=0$, neither adjacent open support gap contains another root. These statements include exact root-node collisions.

For a node which is not a root, put $L_n=\#\{i:\zeta_i<q_n\}$. Then

$$
\boxed{
\operatorname{sgn}Q(q_n)=(-1)^{m-L_n},\qquad
\operatorname{sgn}Q(q_1)=(-1)^m.
}
\tag{4}
$$

After zero entries are deleted, the entire sequence $Q(q_n)$ has exactly $m$ sign changes. For completeness, fewer than $m$ changes would allow a polynomial $R$ of that smaller degree with one root between each pair of consecutive nonzero nodal values of opposite sign. Its overall sign can be chosen so that $Q(q_n)R(q_n)\ge0$ on every node and is positive on some node. Equation (2) gives a contradiction. There cannot be more than $m$ changes because each requires a distinct real polynomial root.

On any finite interval whose endpoints are not necessarily nodes, the number of sign changes of the restricted nonzero sequence differs from the number of roots in the interval by at most a fixed endpoint error. This follows from the support point between consecutive polynomial roots. In particular the discrepancy is at most two after the first and last partial support gaps are removed.

Independently, normalization of the positive-zero product gives

$$
\Pi_B(E)=\prod_{n\ge1}\left(1-\frac E{E_n(B)}\right),
\qquad
\boxed{\operatorname{sgn}\Pi'_B(E_n)=(-1)^n.}
\tag{5}
$$

There are $n-1$ negative factors and one negative differentiated factor. Thus the Padé sign in (4) is a different sign sequence from the universal alternating sign in (5).

## Exact Bessel phase

For $E>H$, define

$$
\begin{gathered}
L=4\pi H,\qquad v=\sqrt{E/H-1},\qquad z=Lv,
\qquad d_{33}(L)=I_{33}(L)-I_{34}(L)>0,\\
\alpha(L)=\frac{d_{33}(L)}{I_{32}(L)-I_{33}(L)},\\
A_L(s)=1-\alpha(L)s^{33},\qquad
N_L(s)=\alpha(L)-s^{33}-\frac{66\alpha(L)}L s^{32}.
\end{gathered}
\tag{6}
$$

The entire physical window on this real oscillatory side is exactly

$$
V_H(E)=\frac{v^{-34}}{d_{33}(L)}
\left[A_L(v^2)J_{34}(z)-vN_L(v^2)J_{33}(z)\right].
\tag{7}
$$

Neither of the following complex numbers vanishes for positive arguments:

$$
J_{33}(z)+iJ_{34}(z),\qquad
A_L(v^2)+ivN_L(v^2).
\tag{8}
$$

For the Bessel pair this follows from its recurrence and uniqueness for the Bessel equation. For the coefficient pair it is the established positive lower bound for $A_L^2+sN_L^2$. Choose continuous arguments $\chi(z)$ and $\theta_H(E)$ starting at zero as $z,v\downarrow0$, and put

$$
\begin{aligned}
\Phi_H(E)&=\chi(z)-\theta_H(E),\\
\mathcal A_H(E)&=
\frac{v^{-34}}{d_{33}(L)}
\sqrt{A_L(v^2)^2+v^2N_L(v^2)^2}
\sqrt{J_{33}(z)^2+J_{34}(z)^2}>0.
\end{aligned}
\tag{9}
$$

Then

$$
\boxed{V_H(E)=\mathcal A_H(E)\sin\Phi_H(E).}
\tag{10}
$$

This is an exact identity, including a zero of the coefficient $A_L$. The separate amplitude may diverge as $E\downarrow H$, but all positive sample arguments are strictly above $H$, so no limiting amplitude convention is required here.

At a base node set $s_n=E_n/B-1$, $z_n=\Lambda\sqrt{s_n}$, and $\Lambda=4\pi B$. Denote the positive polynomial from the resolvent calculation by

$$
\mathcal H_\Lambda(s)
=A_\Lambda(s)^2+sN_\Lambda(s)^2
-\frac{68N_\Lambda(s)A_\Lambda(s)
+2s\bigl(N'_\Lambda(s)A_\Lambda(s)-N_\Lambda(s)A'_\Lambda(s)\bigr)}{\Lambda}.
\tag{11}
$$

Here primes in (11) mean $s$ derivatives. The exact quotient equation at a node gives

$$
\boxed{
\Phi'_B(E_n)
=\frac{2\pi}{\sqrt{s_n}}
\frac{\mathcal H_\Lambda(s_n)}
{A_\Lambda(s_n)^2+s_nN_\Lambda(s_n)^2}>0.
}
\tag{12}
$$

Indeed, write $m(w)=j_{34}(w)/j_{33}(w)$, $R(w)=N_\Lambda(s)/(\Lambda A_\Lambda(s))$, and $w=z^2=\Lambda^2s$. At a generic node $m=R$, so

$$
\partial_w\Phi_B
=\frac{z(m'-R')}{1+wR^2}
=\frac{\mathcal H_\Lambda(s)}
{2z(A_\Lambda(s)^2+sN_\Lambda(s)^2)}.
\tag{13}
$$

Multiplying by $\partial_Ew=16\pi^2B$ proves (12). Its positive continuous expression extends through the possible simultaneous event $A_\Lambda=J_{33}=0$; (8) and simplicity ensure that the phase itself stays regular there.

Near the turning point,

$$
\Phi_B(E)=z\left(\frac1{68}-\frac{\alpha(\Lambda)}\Lambda\right)+O(z^3)>0
\tag{14}
$$

for sufficiently small positive $z$ and large $B$. Every later zero crossing has positive phase derivative by (12), and all positive window zeros are the ordered simple sequence $E_n$. Continuity therefore fixes the phase integers exactly:

$$
\boxed{\Phi_B(E_n)=n\pi.}
\tag{15}
$$

## Exact window contraction

The finite entire factor

$$
\mathscr F_B(E)=\frac{V_B(E)}{\Pi_B(E)}
\tag{16}
$$

is positive for $E>B$, including its values at the removed simple zeros. It has no zero on this half-line and is positive immediately to the right of $B$, by (14) and $\Pi_B(B)>0$. Differentiating (10) at an actual node and using (15) gives the exact identity

$$
\boxed{
\frac{V_H(E_n+\delta)}{\Pi'_B(E_n)}
=\frac{\mathscr F_B(E_n)\mathcal A_H(E_n+\delta)}
{\mathcal A_B(E_n)\Phi'_B(E_n)}
\sin\Delta_{n,a}(\tau,\delta),
\quad
\Delta_{n,a}=\Phi_H(E_n+\delta)-\Phi_B(E_n).
}
\tag{17}
$$

Every factor outside the sine is positive. Equation (17) holds for every node, every physical $0\le\delta\le a/64$, and $H=B-\tau\sqrt a>0$. It also holds at a Padé root-node collision. At $H=B,\delta=0$, it states the exact zero of the original window at its own sample.

Retain the full signed source transform $S_J(q)$ of the joint packet. Since

$$
P_J(E_n+\delta)=(-1)^K(E_n-B)^KQ_{r,a}(q_n),
\tag{18}
$$

its moving-window summand takes the exact form

$$
\boxed{
\mathcal A_{J,n}^{(H)}
=(-1)^K\mathcal D_{J,n}^{(H)}
Q_{r,a}(q_n)S_J(q_n)\sin\Delta_{n,a},
\qquad
\mathcal D_{J,n}^{(H)}
=\frac{(E_n-B)^K}{ad}
\frac{\mathscr F_B(E_n)\mathcal A_H(E_n+\delta)}
{\mathcal A_B(E_n)\Phi'_B(E_n)}>0.
}
\tag{19}
$$

In particular no extra alternating nodal sign remains outside the sine. The full MWK measure remains inside $S_J$. A separate leading-source positivity statement can fix the sign of its leading component, but (19) makes no blanket sign assertion for the full signed source on rows near the physical spin edge.

## Macroscopic phase variation

Fix $I=[x_-,x_+]\Subset(\beta,\infty)$, $0<\tau_0\le\tau\le T$, and $0\le\delta\le c_0\log a$. Extend the difference in (17) to every $x\in I$ by

$$
\Delta_a(x;\tau,\delta)
=\Phi_{B-\tau\sqrt a}(ax+\delta)-\Phi_B(ax).
\tag{20}
$$

The fixed-order real Bessel expansion gives

$$
\chi(z)=z-\frac{67\pi}{4}+2\pi k+O(z^{-1}),
\qquad \chi'(z)=1+O(z^{-1}),
\tag{21}
$$

with a fixed integer $k$. The integer cancels between the two arguments. The derivative bound in (21), rather than an incorrectly differentiated $O(z^{-1})$ remainder of order $O(z^{-2})$, is sufficient below. The coefficient arguments in (9) are smooth with uniformly bounded derivatives in $E/H$ on the compact range in use. Expanding only the real oscillatory phase $4\pi\sqrt{H(E-H)}$ therefore gives

$$
\boxed{
\Delta_a(x;\tau,\delta)
=\omega(x)\tau\sqrt a-\varkappa(x)\tau^2
+\ell(x)\delta
+O_I\!\left(\frac{1+\delta}{\sqrt a}+\frac{\delta^2}{a}\right),
}
\tag{22}
$$

where

$$
\begin{aligned}
\omega(x)&=\frac{2\pi(2\beta-x)}{\sqrt{\beta(x-\beta)}},\\
\varkappa(x)&=\frac{\pi x^2}{2[\beta(x-\beta)]^{3/2}},\\
\ell(x)&=2\pi\sqrt{\frac\beta{x-\beta}},\\
\omega'(x)&=-\frac{\pi x}{\sqrt\beta(x-\beta)^{3/2}}<0.
\end{aligned}
\tag{23}
$$

The phase remainder in (22) is uniform at the actual nodes. For its derivative one uses (21) directly, obtaining the weaker but adequate uniform estimate

$$
\boxed{
\partial_x\Delta_a(x;\tau,\delta)
=\omega'(x)\tau\sqrt a+O_I(1+\delta)<0
}
\tag{24}
$$

for sufficiently large $a$. Differentiating the real phase expansion is legitimate with its uniform smooth remainder; differentiating the Bessel phase error costs $O(1)$, already allowed in (24).

It follows that the exact function $\sin\Delta_a$ has at most $C_{I,T,c_0}\sqrt a+C_{I,T,c_0}$ zeros on $I$. Thus its values on any subsequence of actual nodes have only $O(\sqrt a)$ sign changes. This conclusion uses exact monotonicity after the uniform derivative bound, rather than inferring sign changes from an additive approximation near a sine zero.

On the same macroscopic interval,

$$
\frac{\mathcal A_{B-\tau\sqrt a}(ax+\delta)}{\mathcal A_B(ax)}
=e^{4\pi\tau\sqrt a}
\left[1+O_I\!\left(\frac{1+\delta}{\sqrt a}\right)\right].
\tag{25}
$$

For all physical $\delta\le a/64$ the corresponding ratio lies between two fixed positive multiples of $e^{4\pi\tau\sqrt a}$. This follows directly from (9), the positive compact coefficient norm, $d_{33}(L)\asymp e^L L^{-3/2}$, and $J_{33}(z)^2+J_{34}(z)^2\asymp z^{-1}$. Equation (17), with its exact phase, consequently remains the uniform full-spin identity even where the logarithmic-shift expansion is not used.

## Linear Padé sign count on a fixed interval

Let $r_{i,J}=c+d\zeta_i$ be the normalized-energy roots of the actual translated denominator. For the central shifts in (20), $b=\beta+\delta/a=\beta+o(1)$, uniformly. The proved discrete comparison brackets their ordered roots between the two actual reference problems whose limiting reciprocal quantiles are

$$
r_-(t)=z+\frac{b-z}{t},\qquad
r_+(t)=s+\frac{b-s}{t},\qquad
s=.23,\quad z=.28,\qquad
d\omega(t)=\frac{dt}{\pi\sqrt{t(1-t)}}.
\tag{26}
$$

These are consequences of the actual discrete norm theorem, not a substitution of a continuous spectral measure. Root comparison and their uniform counting laws show that the number of base-coordinate roots $r_{i,J}-\delta/a$ in $[.4,1]$ is at least

$$
\begin{aligned}
(\gamma+o(1))m,\qquad
\gamma
&=\omega\!\left(\left[\frac{\beta-s}{1-s},
\frac{\beta-z}{.4-z}\right]\right)\\
&=\frac2\pi\left[
\arcsin\sqrt{\frac23}-\arcsin\sqrt{\frac{13}{77}}
\right]>\frac13.
\end{aligned}
\tag{27}
$$

For example, the lower count of actual roots below $1$ comes from the upper reference; the upper count below $.4$ comes from the lower reference. Subtracting yields (27). The $o(1)$ shift of the two endpoints causes no problem because the reference limiting laws have no atom there. The final elementary inequality follows from

$$
\sin\left(\arcsin\sqrt{\frac23}-\frac\pi6\right)
=\frac1{\sqrt2}-\frac1{2\sqrt3}
>\sqrt{\frac{13}{77}}.
\tag{28}
$$

By (4), the nodal Padé sequence on this interval therefore has at least $m/3-O(1)$ sign changes for all sufficiently large $a$. Multiplying by the sine in (20) can remove at most $O(\sqrt a)$ of them: away from a sine zero its sign is fixed, and there are only $O(\sqrt a)$ zero crossings and nodal deletions caused by exact sine zeros. Hence, after all zero entries are deleted,

$$
\boxed{
\operatorname{VarSign}_{\{n:E_n/a\in[.4,1]\}}
\left[Q_{r,a}(q_n)\sin\Delta_{n,a}\right]
\ge\frac m3-O(\sqrt a).
}
\tag{29}
$$

All constants are uniform for $\tau\in[\tau_0,T]$ and $\delta\le c_0\log a$. The exact formula (19) applies to the entire finite packet and all physical shifts, while (24) and (29) are the stated central-shift, away-from-turning variation estimates. They do not control the sum of the signed terms, its turning region, or its full signed source remainder.
