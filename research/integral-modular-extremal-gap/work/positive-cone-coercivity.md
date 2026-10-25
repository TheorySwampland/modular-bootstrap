# Positive-cone coercivity and the actual contact source

The finite-annulus obstacle operator has an exponentially soft nonnegative direction. At $D=.15a$, $C=.36a$, its best uniform coercivity constant on the positive cone has upper exponential rate $-6.9103613461\ldots$. Consequently a repair estimate using only the ordinary deficit norm and that cone constant cannot certify the exterior reserve: even its best such right-hand side has lower rate $8.6743863738\ldots$, above the reserve rate $7.5398223686\ldots$.

This soft direction is not an instability of the actual initializer. Its pairing with the actual source is eventually positive, with a computable attained rate. The source-sensitive obstacle problem can avoid paying the uniform loss. The exact inverse mode is the larger-band threshold price, and a minimizing correction consists of a nonnegative contact source plus one multiple of that price. These deductions do not prove a positive repair with an admissible variation bound.

The [entry](../ENTRY.md) was read in full. The inputs are the finite-annulus operator and obstacle identity in [positive annulus completion](annulus-positive-completion.md), the exact nested capacities in [intrinsic initialization](intrinsic-initialization.md), and the admitted source and negative-deficit estimates in [intrinsic annulus sign](intrinsic-annulus-sign.md). The window formulas and tail estimates come from [the positive-annulus dual window](neutral-dual-bound.md). No new inverse estimate or sampled sign test is assumed. The new deductions await independent review.

## Exact inverse mode

Write $I=\Omega_D$, $X=\Omega_C\setminus I$, and retain the full Schur operator $S$, lift $\mathcal L$, threshold price $\zeta_D$, and intrinsic capacities $\mathfrak c_D,\mathfrak c_C$. Set

$$
\Gamma=\mathfrak c_D-\mathfrak c_C,
\qquad
h=S^{-1}\zeta_D,
\qquad
T=S-\frac{\zeta_D\otimes\zeta_D}{\Gamma}.
\tag{PCC-1}
$$

The annulus density of the compact minimum anchor is both $h/\Gamma$ and $\zeta_C/\Gamma$. Therefore

$$
\boxed{h=\zeta_C|_X.}
\tag{PCC-2}
$$

This identifies the formerly abstract inverse mode with an actual ordinary inverse price. It does not establish its sign on $X$.

For $w\in L^2(X,d\omega)$, define the threshold-free compact lift

$$
\eta_w=\mathcal Lw-
\frac{\langle\zeta_D,w\rangle_X}{\Gamma}\mathcal Lh.
\tag{PCC-3}
$$

Its complete response on $X$ is $Tw$, and its energy is $Q(\eta_w)=\langle w,Tw\rangle$. Define the actual positive-cone Rayleigh constant by

$$
c_+(D,C)=
\inf_{0\ne w\ge0}
\frac{\langle w,Tw\rangle}{\|w\|_2^2}\ge0.
\tag{PCC-4}
$$

When $h$ has both signs, the earlier bound gives $c_+\ge\alpha\chi>0$. If $h$ has one sign, a signed multiple of $h$ is a nonnegative null vector and $c_+=0$. The following upper bound applies in either case, with $\log0=-\infty$.

## Explicit soft direction

Fix $\kappa<b<\beta$, where $D=\kappa a$ and $C=\beta a$. Let $U_{ba}$ be the admitted order-$32$ unit-origin odd window and put $W_a=-U_{ba}$. Its cold action is

$$
u_b(x)=4\pi\bigl[\sqrt{b(b-x)}-b\bigr],
\qquad 0<x<b.
\tag{PCC-5}
$$

The exact Bessel formula makes $W_a$ positive on $D\le E\le ba-1$ for all sufficiently large $a$. Choose a compact test $\widetilde w_a$ that agrees with $W_a$ below $ba-1$, is zero above $ba$, and is nonnegative for $E\ge D$. In the last unit interval, use a cutoff times $(W_a)_+$. Write

$$
\delta_a=W_a-\widetilde w_a,
\qquad w_a=\widetilde w_a|_X\ge0.
\tag{PCC-6}
$$

The full test may have a sign inside $I$, where it will pair only with zero continuum response. Its removed tail is an admitted form vector, with

$$
Q(\delta_a)\le e^{-8\pi ba+o(a)}.
\tag{PCC-7}
$$

This is the same tail estimate as for the derivative window: the turning interval has amplitude $e^{-4\pi ba+o(a)}$, and the oscillatory tail has enough decay for the Hilbert norm and the ordinary weighted kernel pairings. No Hilbert norm is assigned to $W_a$ at the scalar origin.

If $v$ is any admitted compact density with zero complete response on $I$ and threshold zero, the exact odd-window identity gives

$$
\langle w_a,(Pv)|_X\rangle
=-Q(\delta_a,v).
\tag{PCC-8}
$$

Apply this with $v=\eta_{w_a}$. Equations (PCC-3) and form Cauchy--Schwarz prove

$$
0\le\langle w_a,Tw_a\rangle
\le Q(\delta_a)
\le e^{-8\pi ba+o(a)}.
\tag{PCC-9}
$$

The ordinary $L^2$ norm has an attained rate. Its upper bound follows from the decreasing cold action and the polynomial physical volume. A fixed-length scalar interval just above $E=D$ gives the lower bound:

$$
\lim_{a\to\infty}\frac1a\log\|w_a\|_2=u_b(\kappa).
\tag{PCC-10}
$$

Consequently, taking the charge limit first and then $b\uparrow\beta$,

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log c_+(\kappa a,\beta a)
\le-8\pi\sqrt{\beta(\beta-\kappa)}.
}
\tag{PCC-11}
$$

Only the support condition $b<\beta$ is needed. The stronger restriction $b<\kappa/(1-\kappa)$ used in the signed vacuum dual test is absent: this section estimates a cone Rayleigh quotient, not a negative source pairing.

## Failure of the uniform deficit estimate

Let $r_a$ be the actual compact minimum-energy initializer on $X$, and fix a floor $f_*=\varepsilon\rho_a^{(1)}$, $0\le\varepsilon<1$. Write $d_a=(f_*-r_a)_+$. The local energy estimate and the actual negative-collar theorem give

$$
\lim_{a\to\infty}\frac1a\log\|d_a\|_{L^2(X)}
=R_\kappa,
\qquad R_\kappa=4\pi\sqrt{\kappa(1+\kappa)}
\tag{PCC-12}
$$

at $\kappa=.15$, $\beta=.36$. The lower bound uses a fixed cold collar. For the upper bound, $d_a\le|r_a-\rho_a^{(1)}|$, the complete correction has local $L^2$ rate at most $R_\kappa$, and the shaped-band vacuum remainder has smaller rate $2\pi\sqrt\beta$.

Whenever $c_+>0$, the best estimate using only this cone constant has the form $\sqrt{Q(\eta)}\le\|d_a\|_2/\sqrt{c_+}$. Its right-hand side satisfies

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\frac{\|d_a\|_2}{\sqrt{c_+}}
\ge R_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}
=8.6743863738\ldots.
}
\tag{PCC-13}
$$

Replacing $c_+$ by the earlier lower bound $\alpha\chi\le c_+$ can only enlarge this right-hand side. Its rate already exceeds $4\pi\sqrt\beta=7.5398223686\ldots$. Thus no sharpening of a uniform positive-cone coercivity constant, by itself, can make this ordinary-deficit estimate fit the stated reserve. If $c_+=0$, this uniform estimate is unavailable altogether. Equation (PCC-13) is a lower bound on an estimate's right-hand side, not a lower bound on the actual optimal repair energy or variation.

## Positive actual pairing of the soft mode

The actual source distinguishes the soft direction from a useful negative dual witness. Let $\chi_a=\nu_a+q_a\,d\omega$, where $\nu_a=\delta_{(D,0)}$, $t(\chi_a)=6$, the complete continuum vanishes on $I$, and $\sqrt{Q(q_a)}$ has upper rate $R_\kappa$. These hypotheses include the intrinsic and compact minimum initializers.

Since $W_a=-U_{ba}$, the exact odd identity is $\int W_a\,d[P\chi_a]=6$. Therefore

$$
\langle w_a,r_a\rangle_X
=\int\widetilde w_a\rho_a^{\rm MWK}\,d\omega
+6-\int\delta_a\,d[P\chi_a]-\widetilde w_a(D,0).
\tag{PCC-14}
$$

The tail term has upper rate $R_\kappa-4\pi b$ by (PCC-7) and the separate protected-column estimate. The atom term has rate $u_b(\kappa)$. The full compact vacuum pairing is eventually positive, with attained rate

$$
L(b)=4\pi\bigl[\sqrt{b(1+b)}-b\bigr].
\tag{PCC-15}
$$

Indeed the canonical scalar saddle is $x_b=b/(1+b)$; the full denominator remainder has strictly smaller action, and the small region where $-U_{ba}$ can be negative is exponentially negligible. Both error rates in (PCC-14) are strictly below $L(b)$ for $b>\kappa$.

The same sign and rate survive the fixed floor. On $X$, subtracting $\varepsilon\rho_a^{(1)}$ removes at most an $\varepsilon$ fraction of the positive canonical pairing; the negligible negative part is inside the origin neighborhood. The remaining fraction $1-\varepsilon>0$ preserves the saddle rate. Hence, for $f_a=r_a-\varepsilon\rho_a^{(1)}$,

$$
\boxed{
\langle f_a,w_a\rangle_X>0\quad\hbox{eventually},
\qquad
\lim_{a\to\infty}\frac1a\log\langle f_a,w_a\rangle_X=L(b).
}
\tag{PCC-16}
$$

The obstacle objective along this ray is $\frac12t^2\langle w_a,Tw_a\rangle+t\langle f_a,w_a\rangle$, and is minimized at $t=0$ for $t\ge0$. Thus the direction responsible for the bad uniform constant is disfavored by the actual source. A source-sensitive contact estimate can still be substantially smaller than (PCC-13).

## Contact form of a minimizing source

Assume the actual $h$ has both signs, so the existing obstacle theorem supplies a minimizer $w\ge0$ for

$$
\frac12\langle w,Tw\rangle+\langle f_a,w\rangle.
\tag{PCC-17}
$$

Put $A=T-1$ and $F=f_a+Aw$. Complementarity gives the concrete pointwise equations

$$
\boxed{w=(-F)_+,\qquad p=(F)_+,\qquad
F=f_a+A(-F)_+.}
\tag{PCC-18}
$$

Here $p=r_{\rm final}-f_*$ is the final excess above the chosen floor. The correction density on $X$ is exactly

$$
(\eta_w)|_X
=w-\frac{\langle\zeta_D,w\rangle_X}{\Gamma}\zeta_C.
\tag{PCC-19}
$$

Thus the unresolved leading redistribution is a nonnegative contact source together with one threshold-price component; the interior density is its explicit clearing lift. For the compact minimum initializer, the final annulus seed itself is

$$
q_{\rm final}|_X
=w+\frac{\tau-\langle\zeta_D,w\rangle_X}{\Gamma}\zeta_C.
\tag{PCC-20}
$$

The admitted analytic kernel makes $Aw$, and hence $F$, real analytic on the interior of each physical spin interval. The formulas for the minimum initializer and kernel extend this analytic function beyond the annulus on each row. Its vacuum term has positive exponential growth for fixed $\varepsilon<1$, while its compact-kernel and price terms have polynomial growth; therefore it is not identically zero. The contact boundary is consequently locally finite on each open spin interval, and (PCC-18) describes ordinary intervals on which the final numerator equals its floor.

Since the actual initializer has a negative deficit of positive measure, $w$ cannot vanish identically. Continuity in at least one of the finitely many physical rows then forces a nonempty open interval on which $w>0$ and $p=0$. In particular, minimizing energy with zero floor produces an actual extra interval of zero continuum. A positive floor avoids that loss of local reserve. None of these contact identities controls the large-charge size of $w$ or the ordinary variation of (PCC-19); that source-sensitive estimate remains the necessary next step.
