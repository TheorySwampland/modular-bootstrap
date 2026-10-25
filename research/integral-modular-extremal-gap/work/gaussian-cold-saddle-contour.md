# Dominant complex saddle for the scalar Gaussian cold phase

The scalar Gaussian error phase at quadrature degree $n=.66a$ has a conjugate pair of nondegenerate dominant saddles with real action $8.1014197206\ldots$. The pair is the unique maximum on its conformal circle, by a strict concavity identity. Extending that ellipse to enclose the entire canonical source interval adds only smaller actions. The compact term of the actual cold window does not vanish at either saddle.

This is a contour lemma, not an asserted asymptotic for the actual Gaussian error or an inverse-energy obstruction. Applying it requires strong orthogonal-polynomial asymptotics for the actual weight, with suitable error control on the contour. The [entry](../ENTRY.md) was read in full. The actual source and cold-window distinction are [positive quadrature source](positive-quadrature-source.md). The finite algebraic inequalities below are reproduced by [the contour calculation](verify-gaussian-cold-saddle-contour.py).

## Phase and critical equation

Set

$$
L=\frac35,\qquad \beta=L^2,\qquad
\alpha=\frac{33}{50},\qquad \lambda=4\pi,\qquad
c=\frac\alpha\lambda,\qquad d=L-4c.
\tag{GSC-1}
$$

The conformal variable and the candidate Gaussian resolvent exponent are

$$
z(w)=L-c(w+2+w^{-1}),\qquad
W(w)=\lambda L-2\alpha(1+w^{-1}+\log w),\qquad |w|>1.
\tag{GSC-2}
$$

Use the square-root branch with positive real part near the cold interval. The combined phase is

$$
\Phi(w)=W(w)+\lambda L\sqrt{L^2-z(w)^2},
\qquad
\Phi'(w)=\frac{\alpha(w-1)}{w^2}
\left[-2+\frac{Lz(w)(w+1)}{\sqrt{L^2-z(w)^2}}\right].
\tag{GSC-3}
$$

Squaring the nontrivial critical equation gives

$$
[Lw-c(w+1)^2]^2[L^2(w+1)^2+4]-4L^2w^2
=(w+1)^2P_4(w),
\tag{GSC-4}
$$

where

$$
\begin{aligned}
P_4(w)={}&L^2c^2w^4+(-2L^3c+4L^2c^2)w^3\\
&+(L^4-4L^3c+6L^2c^2+4c^2)w^2\\
&+(-2L^3c+4L^2c^2-8Lc+8c^2)w+(L^2+4)c^2.
\end{aligned}
\tag{GSC-5}
$$

The discriminant of $P_4'$ is strictly negative, between $-2.96\times10^{-6}$ and $-2.95\times10^{-6}$. Thus $P_4'$ has exactly one real zero. Since $P_4(0)>0$, $P_4(1)<0$, and the leading coefficient is positive, $P_4$ has exactly two real roots. Direct sign brackets locate them in

$$
\begin{aligned}
.0493304864843&<r_0<.0493304864844,\\
12.1489116172668&<r_1<12.1489116172670.
\end{aligned}
\tag{GSC-6}
$$

The remaining roots are a conjugate pair. Vieta's identities determine their real part and modulus from (GSC-6); substitution into the unsquared equation selects the positive square-root branch. Both positive real roots fail that branch equation. For the upper-half-plane root $w_*$, the resulting enclosures and descriptive values are

$$
\begin{aligned}
w_*&=3.3248522339\ldots+3.0255122687\ldots i,\\
r:=|w_*|&=4.4953717160\ldots,\\
z_*:=z(w_*)&=.3116915143\ldots-.1510400825\ldots i,\\
\Phi(w_*)&=G+i\omega,\qquad
8.10141972063<G<8.10141972064,\\
-.12141208114&<\omega<-.12141208112.
\end{aligned}
\tag{GSC-7}
$$

In particular $G>8.10>4\pi\sqrt\beta$. This is an action comparison for the scalar phase, not yet an attained source cost.

## Strict concavity on the conformal circle

On $w=re^{i\theta}$, put

$$
t=\cos\theta,\quad M=L-2c,\quad
A=c(r+r^{-1}),\quad B=c(r-r^{-1}),\quad
z=M-At-iB\sqrt{1-t^2}.
\tag{GSC-8}
$$

The real part of the square root is the same on both semicircles. Write it as $H(t)$. The identity $A^2-B^2=4c^2$ gives

$$
\begin{aligned}
K(t)^2&=(2L-2c)^2+B^2-2(2L-2c)At+4c^2t^2,\\
H(t)^2&=\frac12\left[(A+2ct)K(t)+L^2-M^2+B^2
 +2MAt-(A^2+B^2)t^2\right].
\end{aligned}
\tag{GSC-9}
$$

Indeed, $|L-z|=A+2ct$ and $|L+z|=K(t)$. On $-1<t<1$, all square roots in (GSC-9) are positive. Since $M>0$ and $A>2c$,

$$
K'(t)<0,\qquad K''(t)=-\frac{4LMB^2}{K(t)^3}<0,
\qquad
(H^2)''=\frac{A+2ct}{2}K''+2cK'-(A^2+B^2)<0.
\tag{GSC-10}
$$

Consequently $H''<0$. The full real phase on the circle is

$$
\operatorname{Re}\Phi(re^{i\theta})
=\lambda L-2\alpha(1+\log r)-\frac{2\alpha}{r}t+\lambda LH(t),
\tag{GSC-11}
$$

which is a strictly concave function of $t$. The critical point $w_*$ has $-1<t_*<1$, so it supplies the unique maximum in $t$. The only angular maximizers are $w_*$ and $\overline{w_*}$. Thus every fixed complement of neighborhoods of this pair has a strict action gap below $G$.

Let $\phi(\theta)=\Phi(re^{i\theta})$. At the upper-half-plane critical point,

$$
\phi''(\theta_*)
=-\alpha L(w_*-1)
\left[\frac{z_*}{s_*}
 +\frac{L^2(w_*+1)z'(w_*)}{s_*^3}\right],
\qquad s_*=\sqrt{L^2-z_*^2}.
\tag{GSC-12}
$$

Its real part lies between $-.50$ and $-.49$, and its imaginary part between $.52$ and $.53$. The conjugate saddle has the conjugate second derivative. In particular both saddles are nondegenerate, with strictly decaying Gaussian modulus along the circle. A local stationary-phase calculation along this circle needs no further steepest-path deformation.

## Extension around the source interval

The ellipse's leftmost point is

$$
z_0=L-c(r+2+r^{-1})=.2471723508\ldots>0.
\tag{GSC-13}
$$

The ellipse alone therefore encloses the active zero interval $[d,L]$, but not the whole original source interval $[0,L]$. A contour for the latter can be formed by opening a small neighborhood of $z_0$ and attaching two narrow paths along $[0,z_0]$, joined to the left of zero.

On the real void $0\le z\le z_0$, take the real solution $w\ge r$ of (GSC-2). The bracket in (GSC-3) is negative. For an explicit check, the quantity

$$
\mathcal R(z)=\frac{Lz(w+1)}{\sqrt{L^2-z^2}}
=\frac{Lz\sqrt w}{\sqrt{c(L+z)}}
\tag{GSC-14}
$$

increases with $z$ on this interval. Its logarithmic-square derivative is
$2/z-w/[c(w^2-1)]-1/(L+z)>0$:
the bounds $z_0<1/4$, $r>4.49$, and $c>.0525$ give respectively $2/z>8$, $w/[c(w^2-1)]<4.5$, and $1/(L+z)\le5/3$.
At $z_0$, direct substitution gives $1.49<\mathcal R(z_0)<1.50<2$.
Since $z'(w)<0$, the real phase increases with $z$, and hence

$$
\max_{0\le z\le z_0}\Phi(w(z))
=\Phi(r)=8.0643560525\ldots<G.
\tag{GSC-15}
$$

The exact Gaussian resolvent error has a jump equal to that of the original Cauchy transform on a node-free part of the interval. Its scalar canonical weight times the cold-window magnitude has the elementary action

$$
J(z)=\lambda z+\lambda L\sqrt{L^2-z^2}.
\tag{GSC-16}
$$

This function increases on $[0,z_0]$, because $z_0<L/\sqrt{1+L^2}$. Its maximum is
$J(z_0)=7.2282522248\ldots<G$.
Thus both the candidate analytic resolvent phase and the actual weight jump have strictly smaller action on this extension. Small fixed displacements of the extension preserve these strict inequalities by continuity. This contour statement does not supply an orthogonal-polynomial error bound on the extension; such a bound is a separate input to the proposed saddle argument.

## The actual window and the conditional consequence

For the fixed cold-window order $m=32$, set $s(z)=1-z^2/\beta$. At the saddle $\operatorname{Re}\sqrt{s}>0$, so the fixed-order Bessel asymptotic for the complete difference $Hf-f$ has a nonzero prefactor proportional to

$$
s(z)^{-(m+1)/2}\left[1-s(z)^{m+1/2}\right].
\tag{GSC-17}
$$

The enclosure of $z_*$ gives $|s(z_*)|<.85$, so the bracket in (GSC-17) cannot vanish. This retains the compact $f$ term; it does not replace the actual window by $Hf$.

Suppose the actual Gaussian resolvent error has the required nonzero analytic prefactor times $e^{aW}$ near the saddle pair, with a uniform smaller remainder, and has the corresponding contour upper bounds away from the pair and on the extension. Then (GSC-7)--(GSC-17) imply a scalar quadrature-error expansion of the form

$$
\Delta_a=a^\gamma e^{Ga}
\left[B e^{i\omega a}+\overline B e^{-i\omega a}+o(1)\right],
\qquad B\ne0,
\tag{GSC-18}
$$

for the complete actual cold window, with the polynomial power $\gamma$ determined by the remaining prefactors. On the real charge family $a_n=n/\alpha$, the Gaussian degree is exactly $n$. The phase increment $\omega/\alpha$ lies strictly between $-.19$ and $-.18$, away from $\pi\mathbb Z$. Two consecutive cosine values cannot both tend to zero. Thus the conditional expansion implies
$\limsup_n a_n^{-1}\log|\Delta_{a_n}|=G$,
without an irrationality assumption on the phase increment.

The strong resolvent asymptotic and its uniform error bounds are not proved here. Nor does this scalar statement exclude cancellation with other spin rows in the physical cold moment. Those are the remaining analytic obligations before this contour mechanism yields an actual inverse-energy obstruction.
