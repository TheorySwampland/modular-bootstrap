# Variation forced by a positive annulus

Positivity on the annulus strengthens the universal compact-source variation obstruction. A derivative of the odd Bessel window has a controlled sign change before the inner gap boundary. After removing only its exponentially small turning region and tail, it is a valid positive-annulus dual test. Its full vacuum pairing has a fixed positive sign and a computable exponent.

The result needs only cancellation of the scalar threshold. It applies to the full completed kernel, without row-mass neutrality or a vanishing scalar square-root moment. For the proposed ratios \(D=.15a\), \(C=.36a\), every exact compact initializer with a nonnegative annulus has final source variation rate at least

$$
\boxed{\frac{4\pi\sqrt{.15}}{1-.15}
=5.7258051896\ldots.}
\tag{NDB-1}
$$

This improves the \(5.2192057007\ldots\) necessary rate from [neutral interior clearing](neutral-universal-variation.md) by using the annulus sign. It applies also to the larger [one-threshold source class](threshold-source-variation.md), whose sufficient exterior cap remains \(4\pi\sqrt{.36}=7.5398223686\ldots\). No uniform upper bound on the full variation dual, no initializer family, and no improved spectral gap are established here.

The [entry](../ENTRY.md) was read in full. The inputs are the ordinary completion and full physical kernel bound in [the accepted local-repair section](../input/paper/sections/03-local-repair.tex), the odd-window identity in [threshold source reduction](threshold-source-reduction.md), the explicit Bessel formula in [monotone annulus cost](annulus-monotone-cost.md), and the complete MWK remainder bound recorded in [quantitative lower transfer](quantitative-lower.md). The [variation dual](neutral-source-minimization.md) motivated the sign condition; the argument below works directly with actual complete measures and does not assume any unproved estimate for that dual.

## Actual initializer

Fix \(0<\kappa<1\), \(\beta>\kappa\), and an unbounded set of charges. Let \(\chi_a\) be an ordinary finite signed physical measure supported in \(\Omega_{\beta a}\), with no origin atom and

$$
t(\chi_a)=6,\qquad
V_a=\|\chi_a\|_{\rm TV}.
\tag{NDB-2}
$$

Use the full corrected completion \(P\chi=\chi+(R\chi)d\omega\), including its scalar rank term, and let \(\rho_a^{\rm MWK}d\omega\) be the complete positive-energy MWK continuum. Suppose

$$
\Phi_a=\chi_a+(R\chi_a+\rho_a^{\rm MWK})d\omega
\tag{NDB-3}
$$

vanishes on the strict shaped interior \(\Omega_{\kappa a}\), apart from any prescribed nonnegative boundary atom, and is nonnegative on \(\Omega_{\beta a}\setminus\Omega_{\kappa a}\). The full scalar threshold is zero by (NDB-2). No density, parity, integer multiplicity or positive floor assumption is needed for this necessary bound.

For every fixed

$$
\kappa<b<
b_*:=\min\!\left\{\beta,\frac{\kappa}{1-\kappa}\right\},
\tag{NDB-4}
$$

the theorem is

$$
\boxed{
\liminf_{a\to\infty}\frac{\log V_a}{a}
\ge 4\pi\sqrt{b(1+b)}.
}
\tag{NDB-5}
$$

Taking \(b\uparrow b_*\) gives the same bound with \(b_*\). In particular, whenever \(\beta\ge\kappa/(1-\kappa)\), its value is \(4\pi\sqrt\kappa/(1-\kappa)\).

## A window with the required sign

Let \(U_{ba}\) be the order-\(32\) unit-origin odd window. With the energy scaled as \(E=ax\), define its cold action and vacuum action by

$$
u_b(x)=4\pi\left[\sqrt{b(b-x)}-b\right],
\qquad
L(b)=4\pi\left[\sqrt{b(b+1)}-b\right].
\tag{NDB-6}
$$

For each fixed \(0<x<b\), \(U_{ba}(ax)\) is eventually negative and has magnitude \(e^{a u_b(x)+O(\log a)}\). Write \(A_a(b,x)=-U_{ba}(ax)>0\) on that region. Differentiation below holds \(a\) and the unscaled input energy \(E\) fixed, so \(x=E/a\) is also fixed.

The complete denominator-one vacuum has action \(4\pi\sqrt r\), where

$$
r=\frac{x+\sqrt{x^2-j^2}}2\le x,\qquad j=J/a.
$$

Consequently

$$
\max_{0\le x\le b}\{4\pi\sqrt x+u_b(x)\}=L(b),
\qquad x_b=\frac b{1+b}.
\tag{NDB-7}
$$

The maximum is unique, and the scalar row realizes it. Condition (NDB-4) says \(x_b<\kappa\): the vacuum saddle lies strictly inside the desired empty band.

The cutoff derivative satisfies

$$
\begin{aligned}
\partial_bu_b(x)
&=4\pi\left[\frac{2b-x}{2\sqrt{b(b-x)}}-1\right],\\
L'(b)&=\partial_bu_b(x_b),\\
\partial_x\partial_bu_b(x)
&=\frac{\pi x}{\sqrt b\,(b-x)^{3/2}}>0.
\end{aligned}
\tag{NDB-8}
$$

Choose a fixed number \(q\) with

$$
L'(b)<q<\partial_bu_b(\kappa),
\qquad
W_a(E)=a q\,U_{ba}(E)-\partial_bU_{ba}(E).
\tag{NDB-9}
$$

Every \(W_a\) is still an odd window. Its origin value is \(W_a(0)=a q\).

On compact subintervals of \(0<x<b\),

$$
W_a(ax)
=aA_a(b,x)
\left[\partial_bu_b(x)-q+O(a^{-1})\right].
\tag{NDB-10}
$$

Hence \(W_a\) is negative near \(x_b\) and positive on every fixed cold interval with \(x\ge\kappa\). This sign is an actual effect of the cutoff derivative; multiplying an odd window by an energy polynomial would not preserve its exact completion identity.

The sign extends uniformly up to a fixed energy distance from the turning point:

$$
W_a(E)>0
\qquad(\kappa a\le E\le ba-1)
\quad\text{for all sufficiently large }a.
\tag{NDB-11}
$$

To justify the uniformity, use the exact formula

$$
U_{ba}(E)=
\frac{t^{n/2}I_n(z)-t^{-(n+1)/2}I_{n+1}(z)}
{I_n(4\pi ba)-I_{n+1}(4\pi ba)},
\quad
t=1-\frac{E}{ba},\quad
z=4\pi ba\sqrt t,\quad n=32.
\tag{NDB-12}
$$

On \(\kappa\le x\le b-a^{-1}\), \(z\ge c_b\sqrt a\) and \(t\le1-\kappa/b<1\). Factoring out the negative second term gives

$$
A_a=
\frac{t^{-(n+1)/2}I_{n+1}(z)}
{I_n(4\pi ba)-I_{n+1}(4\pi ba)}
\left[1-t^{n+1/2}\frac{I_n(z)}{I_{n+1}(z)}\right].
\tag{NDB-13}
$$

The bracket is bounded below by a positive constant. The fixed-order Bessel estimates, and their derivative version obtained from \(2I_n'=I_{n-1}+I_{n+1}\), give

$$
\partial_b\log A_a(b,x)
=a\,\partial_bu_b(x)
+O_{\kappa,b}\!\left(1+\frac1{b-x}\right).
\tag{NDB-14}
$$

Away from the turning point the error is \(o(a)\), so the strict upper inequality in (NDB-9) pays it. Near the turning point, \(\partial_bu_b(x)\) grows as \((b-x)^{-1/2}\); the error divided by \(a\,\partial_bu_b(x)\) is \(O(a^{-1}(b-x)^{-1/2})=O(a^{-1/2})\) on the stated interval. This proves (NDB-11).

## Removal of the turning region and tail

Choose a continuous cutoff \(\zeta_a(E)\) equal to one for \(E\le ba-1\), zero for \(E\ge ba\), and between zero and one otherwise. Define the continuous compact test

$$
w_a(E,J)=
\begin{cases}
W_a(E),&0\le E\le\kappa a,\\
\zeta_a(E)\max\{W_a(E),0\},&E\ge\kappa a.
\end{cases}
\qquad \delta_a=W_a-w_a.
\tag{NDB-15}
$$

For large \(a\), (NDB-11) makes the definitions agree at \(\kappa a\). Its support lies in \(E\le ba\), hence in \(\Omega_{\beta a}\). Every point of the shaped annulus has \(E\ge\kappa a\), so \(w_a\ge0\) on that entire annulus. Moreover \(\delta_a=0\) for \(E\le ba-1\).

Differentiating the exact turning-point and oscillatory formula for \(U_{ba}\) yields

$$
\begin{aligned}
\sup_{E\ge ba-1}|\delta_a(E)|
&\le e^{-4\pi ba+o(a)},\\
\sum_J\int_{E\ge|J|}
|\delta_a(E)|\sqrt E\,d\omega_J(E)
&\le e^{-4\pi ba+o(a)}.
\end{aligned}
\tag{NDB-16}
$$

Here is the exponent and integrability accounting. On \(|E-ba|\le1\), the modified Bessel argument is \(O(\sqrt a)\), so \(U_{ba}\) and one cutoff derivative are bounded by a polynomial times \(e^{-4\pi ba+O(\sqrt a)}\). On \(ba\le E\le2ba\), the entire Bessel quotient and its first derivative give a polynomial times \(e^{-4\pi ba}\). For \(E\ge2ba\), the original order-\(32\) window has power \((E/(ba))^{-16-3/4}\). One cutoff derivative loses at most a factor \(O(\sqrt{E/(ba)})\), leaving power \(-16-1/4\), with polynomial charge factors. Summing the physical row measure over a dyadic energy shell costs only a polynomial in the shell endpoint. Thus both tail bounds in (NDB-16) converge. The \(o(a)\) allows the explicitly displayed \(O(\sqrt a)\) turning loss.

For a compact physical seed with source energy at most \(2\beta a\), the accepted full-kernel estimate gives

$$
|(R\chi_a)(E,J)|
\le C\log(2+2\beta a)\sqrt{2\beta a\,E}\,V_a.
\tag{NDB-17}
$$

It includes the continued arithmetic coefficient and scalar rank term. Combining (NDB-16) and (NDB-17) proves

$$
\left|\int\delta_a\,d\bigl[\chi_a+(R\chi_a)d\omega\bigr]\right|
\le e^{-4\pi ba+o(a)}V_a.
\tag{NDB-18}
$$

The integral here is over the full positive physical cone, not just a bounded output set. Only the compact source has been bounded; every induced output row and the infinite tail are retained.

## Full vacuum pairing

The compact test has the eventually positive pairing

$$
\boxed{
\mathcal L_a:=-\int w_a\,\rho_a^{\rm MWK}\,d\omega>0,
\qquad
\lim_{a\to\infty}\frac{\log\mathcal L_a}{a}=L(b).
}
\tag{NDB-19}
$$

For the leading canonical numerator, the negative part of \(W_a\) includes a fixed neighborhood of the unique saddle \(x_b\). Its coefficient in (NDB-10) is bounded away from zero there because \(q>L'(b)\). The scalar row on a fixed energy-length interval around \(a x_b\) supplies a lower bound with exponent \(L(b)\); both exact vacuum null factors have positive relative size at this point.

For the upper bound, \(r\le x\) gives the action in (NDB-7), and the \(O(a)\) available rows, integrable edge factors and fixed-order Bessel prefactors cost only \(e^{o(a)}\). Possible positive values of \(w_a\), which contribute with the opposite sign in (NDB-19), are separated from the saddle. Indeed \(\partial_bu_b(x)\) is strictly increasing, so the limiting sign-change point \(x_q\) lies in \((x_b,\kappa)\). On any compact cold interval, the positive part is confined to \(x\ge x_q-o(1)\), where the leading action is strictly below \(L(b)\). A sufficiently small neighborhood of the scalar origin also has a smaller action; its \(E\le a^{-1}\) part is polynomial by the actual integrable vacuum bound.

The modified turning region has combined canonical action at most

$$
4\pi\sqrt b-4\pi b+o(1)<L(b).
\tag{NDB-20}
$$

Thus its clipping and truncation cannot cancel the main pairing. The complete MWK remainder is controlled by the accepted estimate

$$
|\rho_a^{\rm MWK}(E,J)-\rho_a^{(1)}(E,J)|
\le C a E\,e^{2\pi\sqrt{aE}}.
\tag{NDB-21}
$$

After multiplication by the cold window and its cutoff derivative, its largest possible action is

$$
\max_{0\le x\le b}
\{2\pi\sqrt x+u_b(x)\}
=4\pi\left[\sqrt{b(b+1/4)}-b\right]
<L(b).
\tag{NDB-22}
$$

Its turning region is smaller as well. This proves (NDB-19) for the complete MWK continuum, not only its first denominator. The exponentially growing vacuum is never paired with \(W_a\) over the infinite exterior; its pairing uses only compactly supported \(w_a\).

## Exact completion identity and consequence

The ordinary odd-window identity and its cutoff derivative give

$$
\int W_a\,d\bigl[\chi_a+(R\chi_a)d\omega\bigr]
+W_a(0)t(\chi_a)=0.
\tag{NDB-23}
$$

Differentiation under the integral is justified by the derivative tail estimate used in (NDB-16), uniformly for \(b\) in a fixed compact interval. Thus the left integral in (NDB-23) is exactly \(-6a q\), not an unknown exponential source term.

The band conditions and \(w_a\ge0\) on the annulus give

$$
\int w_a\,d\bigl[\chi_a+(R\chi_a)d\omega\bigr]
=\int w_a\,d\Phi_a-\int w_a\rho_a^{\rm MWK}d\omega
\ge\mathcal L_a.
\tag{NDB-24}
$$

Any prescribed nonnegative boundary atom contributes with the correct sign because \(w_a(\kappa a)>0\). Subtracting the removed tail from (NDB-23) and using (NDB-18) therefore yields

$$
e^{aL(b)+o(a)}
\le 6a|q|+e^{-4\pi ba+o(a)}V_a.
\tag{NDB-25}
$$

Since \(L(b)>0\), this proves (NDB-5). It also displays an actual family of sign-valid tests in the full-kernel, threshold-only variation dual: the unnormalized dual constraint has size \(e^{-4\pi ba+o(a)}\), while the signed vacuum objective has size \(e^{aL(b)+o(a)}\).

For a construction requiring \(V_a\) to have rate strictly below \(4\pi\sqrt\beta\), the consequence is

$$
\boxed{\beta>\frac{\kappa}{(1-\kappa)^2}.}
\tag{NDB-26}
$$

If \(\beta\le\kappa/(1-\kappa)\), taking \(b\uparrow\beta\) in (NDB-5) already gives the larger rate \(4\pi\sqrt{\beta(1+\beta)}>4\pi\sqrt\beta\). Otherwise the limiting necessary rate is \(4\pi\sqrt\kappa/(1-\kappa)\), and strict comparison with the cap gives (NDB-26). At \(\kappa=.15\), the necessary outer ratio is \(60/289=.2076124567\ldots\); the proposed \(\beta=.36\) remains allowed.

This is a restriction on the compact-source variation construction, not a universal spectral-gap upper bound. It concerns the final source after every cancellation and remains valid after the stronger affine-neutral constraints are removed. The new ingredient is the sign-compatible cutoff derivative, which uses annulus positivity to move the active vacuum saddle beyond the single-window clearing test. No numerical parameter scan or old certificate was rerun.
