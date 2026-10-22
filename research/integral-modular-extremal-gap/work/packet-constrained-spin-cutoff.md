# A constrained-norm spin cutoff for the complete packet

The complete positive-leading-MWK spectral packet with \(|J|\ge .118a\) has absolute exponential rate below \(7.522\). The estimate sums every actual positive spectral node, retains the actual row-dependent Padé denominator, and is uniform for fixed genuine jets and bounded moving-window grids \(H=B-t\sqrt a\). It therefore applies directly to the complete weighted packet, including the portion represented elsewhere by determinant poles and the turning cut.

Combining this with the absolute MWK-remainder and spectral-tail bounds leaves only the actual positive-leading packet with \(|J|<.118a\) on a fixed compact spectral interval. No cap or lower estimate for that remaining signed contraction is established. In particular, the high-spin row used to disprove global high-order convexity is now in an absolutely subcap portion of the source.

The [entry](../ENTRY.md) was read in full. The actual-node constrained-norm estimate is proved in [spectral-constrained-norm.md](spectral-constrained-norm.md). The complete packet and its actual sample normalization are [joint-spectral-packet.md](joint-spectral-packet.md); the compact spectral reduction and full MWK remainder below \(7.17\) are [compact-spectral-packet.md](compact-spectral-packet.md). No candidate parameter or source is changed.

## Actual finite-degree multiplier

Keep

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad d=.025,\quad p_0=4.2,
\quad \lambda=.227,\quad\rho=.0001,\quad\nu=.2272,\\
m=\lfloor\lambda a\rfloor,\quad K=\lfloor\rho a\rfloor,
\quad N=m+k_a+2K+208,\quad L=2m+1.
\end{gathered}
\tag{1}
$$

At a physical spin put \(j=|J|/a\), \(r=j^2/(4\beta d)\), and \(b=p_0+r\). For a retained energy \(E=ax\), define

$$
\xi=(x-.255)/d,\quad A=\sqrt{b-\xi},\quad
q_n=b+u_n,\quad u_n=p_{n,a}-p_0>0,
\quad \varphi(q)=q+\sqrt{q^2-1}.
\tag{2}
$$

Let \(x_1,\ldots,x_L\in(-1,1)\) be the actual target error zeros. The positive constrained norm, with one actual node retained, gives

$$
\left|\frac{Q_{r,a}(q_n)}{Q_{r,a}(\xi)}\right|
\le\operatorname{poly}(a,u_n)
\prod_{\ell=1}^{L}
\frac{\sqrt{q_n-x_\ell}}
{A+\sqrt{b-x_\ell}}.
\tag{3}
$$

This is an actual-node bound, valid even if \(Q_{r,a}(q_n)=0\). It uses the full positive measure and its unchanged target polynomial, rather than a boundary limit of an asymptotic zero distribution. The prefactor in (3) has fixed polynomial degree uniformly over the physical row and source ranges.

For \(u=q-b\ge0\), \(s_\pm=\sqrt{b\pm1}\), and \(v\in[s_-,s_+]\), consider

$$
\frac{u+v^2}{(A+v)^2}.
\tag{4}
$$

Its derivative has the sign of \(Av-u\), so its maximum is at an endpoint. After division by \(\varphi(q)\), the two endpoint bounds are controlled by

$$
\begin{aligned}
\frac{q-1}{\varphi(q)(A+s_-)^2}
&\le\frac1{2(A+s_-)^2},\\
\frac{q+1}{\varphi(q)(A+s_+)^2}
&\le\frac{b+1}{\varphi(b)(A+s_+)^2}.
\end{aligned}
\tag{5}
$$

Indeed \((q-1)/\varphi(q)=(1-\varphi(q)^{-1})^2/2\) increases to \(1/2\), while \((q+1)/\varphi(q)=(1+\varphi(q)^{-1})^2/2\) decreases.

The second right side in (5) dominates the first. To check this exactly, use
\(\varphi(b)=(s_++s_-)^2/2\); the comparison is equivalent to \(A\ge s_+\). It holds strictly because \(\xi<-1\). Define

$$
D(b,A)=\frac{b+1}{(A+\sqrt{b+1})^2}.
\tag{6}
$$

Every individual factor in the actual product (3) therefore satisfies

$$
\boxed{
\frac{\sqrt{q-x_\ell}}{A+\sqrt{b-x_\ell}}
\le\sqrt{D(b,A)}
\sqrt{\frac{\varphi(q)}{\varphi(b)}}.
}
\tag{7}
$$

No replacement or averaged location of the actual target zeros is required.

## Complete node sum

The exact turning ratio is \((u/A^2)^K\). Since \(A^2>b\), \(\varphi(b)<2b\), and \(\varphi(b+u)>2u\),

$$
\frac{u}{A^2}\le\frac{\varphi(b+u)}{\varphi(b)}.
\tag{8}
$$

The exterior Legendre bound, with all source-dependent factors retained, is

$$
|\mathcal K_N(q,\xi)|
\le\operatorname{poly}(a,q)
e^{Ng(x)}\varphi(q)^{-N},
\qquad g(x)=\operatorname{arcosh}\frac{.255-x}{d}.
\tag{9}
$$

This follows directly from the positive Rodrigues integral. The maximum over \(-1\le y\le1\) of \((1-y^2)/[2(q-y)]\) is \(\varphi(q)^{-1}\), attained at \(y=\varphi(q)^{-1}\). Hence \(Q_N^{\rm Leg}(q)\le\varphi(q)^{-N}Q_0^{\rm Leg}(q)\), uniformly for \(q>1\). The exact Christoffel–Darboux bracket supplies the remaining \(e^{Ng(x)}\) and polynomial factors in (9).

Combining (3), (7), (8), and (9) gives the entire polynomial-and-kernel multiplier at an actual node:

$$
\begin{aligned}
\left|\frac{P_J(\lambda_{J,n})}{P_J(E)}
\mathcal K_N(q_n,\xi)\right|
\le{}&\operatorname{poly}(a,u_n)
D(b,A)^{m+1/2}
e^{N[g(x)-\log\varphi(b)]}\\
&\times\left[\frac{\varphi(b+u_n)}{\varphi(b)}\right]^{-s_a},
\qquad
s_a=N-m-K-\frac12.
\end{aligned}
\tag{10}
$$

Here \(s_a=K+k_a+207.5\to\infty\). Also
\(\varphi(b+u)/\varphi(b)\ge1+u/b\), because \(\varphi(q)/q\) increases. The actual node count is at most \(Ca\sqrt u+C\). Thus the last line of (10), including every fixed polynomial in \(u_n\), is summable over the complete infinite sequence at polynomial cost in \(a\). The uniform bound for \(V(\lambda_{J,n})/\Pi'_B(E_n)\) adds only such a polynomial and \(e^{O(\sqrt a)}\) on a bounded moving-window grid.

This step is a bound for the full spectral sum. It does not leave an unestimated far-node complement or divide by a small actual Padé value.

## Physical energy and spin profile

The exact positive leading density has exponential action
\(2\pi(\sqrt{x+j}+\sqrt{x-j})\), with its null factors and physical endpoint retained. The shifted positive-zero product contributes
\(4\pi\sqrt{\beta(\beta-x+j^2/(4\beta))}\) after the prescribed \(e^\Lambda\) normalization. Consequently (10) bounds the source-integrated packet by the supremum of

$$
\begin{aligned}
\mathcal F(x,j)
={}&2\pi(\sqrt{x+j}+\sqrt{x-j})
+4\pi\sqrt{\beta(\beta-x+j^2/(4\beta))}\\
&+\nu[g(x)-\operatorname{arcosh}b]
+\lambda\log D(b,A),
\qquad A^2=b-\frac{x-.255}{d}.
\end{aligned}
\tag{11}
$$

All prefactors, the physical energy interval, and the number of integer spins are polynomial in \(a\). The same conclusion follows using the integrated leading edge envelope, so no pointwise ratio is taken at \(x=j\).

For a fixed physical \(j\), \(D(b,A)\) increases with \(x\). The derivative of the remaining terms in (11) is at least

$$
\frac{2\pi}{\sqrt\kappa}
-2\pi\sqrt{\frac\beta{\beta-\kappa}}
-\frac{\nu}{d\sqrt{p_0^2-1}}>5.7.
\tag{12}
$$

Hence the exact endpoint \(x=\kappa\) maximizes the action. Put

$$
\begin{gathered}
b(j)=p_0+\frac{j^2}{4\beta d},\qquad
D(j)=\frac{b(j)+1}
{[\sqrt{b(j)+p_0}+\sqrt{b(j)+1}]^2},\\
F(j)=2\pi(\sqrt{\kappa+j}+\sqrt{\kappa-j})
+4\pi\sqrt{\beta(\beta-\kappa)+j^2/4}
+\nu[\operatorname{arcosh}p_0-\operatorname{arcosh}b(j)]
+\lambda\log D(j).
\end{gathered}
\tag{13}
$$

The complete leading packet restricted to any fixed physical spin range has absolute rate at most the supremum of this explicit profile on that range. In particular, every actual root and every physical spin in the range has already been included.

## A subcap high-spin region

Set \(j_*=59/500=.118\). For \(j\ge j_*\), the derivative of the entropy term is at most
\(\pi[(\kappa+j_*)^{-1/2}-(\kappa-j_*)^{-1/2}]<-11.46\).
The derivative of the positive-zero term is less than \(1.72\). Writing \(A=\sqrt{b+p_0}\) and \(s=\sqrt{b+1}\), one has

$$
\frac{d}{db}\log D
=\frac1{s^2}-\frac1{As},
\qquad
0<\lambda\frac{d}{dj}\log D<.08
\quad(j_*\le j<\kappa).
\tag{14}
$$

The Legendre derivative is negative. Thus \(F'(j)<-9\) throughout this interval.

The endpoint expression is

$$
F(.118)=7.5209808967\ldots<7.522.
\tag{15}
$$

A conservative elementary verification of the strict bound does not require optimizing a numerical profile. At \(j=.118\),
\(b=41281/9000\), the first two terms in (13) sum to less than \(7.910565\), and
\(\sqrt{(b+p_0)/(b+1)}>1.254\). Since \(e^{13/16}<2.254\), this gives \(\log D<-1.625\). Finally
\(\operatorname{arcosh}b-\operatorname{arcosh}p_0>
\log(b/p_0)\ge2(b-p_0)/(b+p_0)>.088\).
Therefore
\(F(.118)<7.910565-.227(1.625)-.2272(.088)
=7.5216964<7.522\).

If \(\mathfrak H_a^{(1)}[V]\) denotes the complete actual leading packet over \(|J|\ge .118a\), its absolute majorant consequently satisfies

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log|\mathfrak H_a^{(1)}[V]|_{\rm abs}
\le F(.118)<7.522<2.4\pi.
}
\tag{16}
$$

The bound is uniform for every fixed genuine jet and every bounded moving-window grid. In particular, the actual \(J=\lfloor .14a\rfloor\) row used in the high-order convexity obstruction lies in this absolutely controlled region.

Choose the fixed spectral cutoffs \(\varepsilon,R\) from the compact-packet note so that their absolute tails are below \(7.522\). With the full MWK remainder, scalar row, and selected atom kept in their proved error terms, the complete diagnostic is

$$
\boxed{
\mathfrak b_a[V]
=e^\Lambda
\sum_{0<|J|<.118a}
\sum_{\varepsilon\le p_{n,a}-p_0<R}
\mathcal A^{(1)}_{J,n}[V]
+\mathfrak E_a[V],
\qquad
\limsup_{a\to\infty}a^{-1}\log|\mathfrak E_a[V]|<7.522.
}
\tag{17}
$$

The remaining coefficients are precisely the actual positive-leading-source coefficients of the prescribed transport. Their Padé values and Bessel phases remain signed. Equation (17) identifies the smaller physical packet requiring a signed estimate; it does not imply a cap bound or a lower obstruction for that packet.
