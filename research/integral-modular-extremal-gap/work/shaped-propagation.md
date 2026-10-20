# Directional propagation on a long observation interval

The analytic response of the shaped positive compression satisfies the directional exponential estimate with coefficient $4\pi+\eta$ for every fixed $\eta>0$, including its scalar square-root term. An unspecified finite constant in the accepted rectangular inverse bound is sufficient for this conclusion: it is suppressed by choosing a sufficiently long, but fixed, observation interval. This proves a propagation ingredient of the shaped initialization premise. It does not prove its normalized anchor estimate or full spectral theorem.

The inputs are the positive kernel and rectangular inverse from [Appendix B](../input/paper/appendices/B-inversion-repair.tex), the cosine kernel in [Section 3](../input/paper/sections/03-local-repair.tex), and the joint arithmetic bound from [Appendix A](../input/paper/appendices/A-canonical-completion.tex). No quantitative value of the rectangular inverse constant is needed.

## Shaped compression

For $B\ge2$, write

$$
 \Omega_B=\left\{(e,j):e\ge |j|,\quad
       \sqrt{e+j}+\sqrt{e-j}\le2\sqrt B\right\}.
$$

Its nonempty spin rows have $|j|\le2B$, and their upper endpoint is

$$
 \tau_j=B+\frac{j^2}{4B},\qquad B\le\tau_j\le2B.
 \tag{1}
$$

Let $\mathcal H_{\Omega_B}$ have the paper's reference measures $d\omega_j=de/\sqrt{e^2-j^2}$, including $d\omega_0=de/e$. Write $P_{\Omega_B}=I+R_{\Omega_B}$ and

$$
 \mathfrak q(f)=\langle f,P_{\Omega_B}f\rangle.
$$

Extension by zero into the rectangular band of cutoff $2B$ shows that $P_{\Omega_B}$ is a positive compression. The accepted inverse estimate consequently supplies a finite absolute constant $C$ such that

$$
 \|f\|_{\mathcal H_{\Omega_B}}
       \le e^{CB}\sqrt{\mathfrak q(f)}.
 \tag{2}
$$

Constants have been enlarged to absorb the square root of the rectangular coercivity loss. For $J\ne0$, define the entire function

$$
 F_J(E)=\sum_{J'}\int_{\Omega_{B,J'}}
           Q_{J,J'}(E,e')f_{J'}(e')\,d\omega_{J'}(e').
 \tag{3}
$$

There is no scalar rank-one term in this output row. Entirety follows from the locally uniform cosine-series estimates, including integrability at scalar input zero. In the scalar row use the full response

$$
 F_0(E)=A(E)+c\sqrt E,\qquad
 A(E)=\sum_{J'}\int_{\Omega_{B,J'}}
           Q_{0,J'}(E,e')f_{J'}(e')\,d\omega_{J'},\qquad
 c=12\int_{\Omega_{B,0}}\sqrt{e'}f_0(e')\,d\omega_0.
 \tag{3a}
$$

Here $A$ is entire, while $\sqrt E$ is its principal branch on $\mathbb C\setminus(-\infty,0]$ and has the usual two limiting values on the negative ray.

## Proposition

Fix $\eta>0$ and $R_0<\infty$. There are constants $C_{\eta,R_0}$ and $p_{\eta,R_0}<\infty$, independent of $B$, $J$, $f$, and $E$, such that, for every $B\ge2$, $|J|\le2B$, and

$$
 |\tau_J-E|\le R_0\tau_J,
 \qquad E\notin[\tau_J,\infty),
$$

one has

$$
 |F_J(E)|\le C_{\eta,R_0}(1+B)^{p_{\eta,R_0}}
    \exp\!\left((4\pi+\eta)\sqrt B\,
                    \operatorname{Re}\sqrt{\tau_J-E}\right)
       \sqrt{\mathfrak q(f)}.
 \tag{4}
$$

The square root in the exponent is the branch with positive real part off the stated ray. The estimate extends continuously to either bank of that ray within the stated bounded scaled target set. For $J=0$, the left side uses the branch in (3a); the estimate is uniform up to either bank of its negative-real branch cut and at $E=0$. It is not an estimate on the other sheet over positive real energies.

## Observation estimate

Choose a number $M>1$, fixed independently of $B$, and set

$$
 \tau=\tau_J,\qquad L=(M-1)\tau,\qquad I=[\tau,M\tau].
$$

Extend $f$ by zero into the rectangular band of cutoff $2MB$. Positivity and the paper's polynomial operator-norm bound give

$$
 \|P_{2MB}f\|^2\le \|P_{2MB}\|\,\mathfrak q(f)
       \le C(1+MB)^3\mathfrak q(f).
$$

On the $J$ row above $\tau_J$, the direct term $f$ vanishes. Also $d\omega_J\ge dE/(M\tau)$ on $I$. Hence

$$
 \|F_J\|_{L^2(I,dE)}
       \le C_M(1+B)^2\sqrt{\mathfrak q(f)}.
 \tag{5}
$$

The exact power $2$ is immaterial, but no exponential loss occurs in this observation bound.

## Growth on the ellipse

Let $t>0$ and $\rho=e^t$. The Bernstein ellipse of $I$ is

$$
 E(\theta)=\tau+\frac L2+\frac L2\cosh(t+i\theta),
       \qquad 0\le\theta\le2\pi.
 \tag{6}
$$

For an input in $\Omega_B$, put $a=\sqrt{e'+J'}$ and $b=\sqrt{e'-J'}$. Then $a+b\le2\sqrt B$, so the $m$th cosine product has exponential growth at most

$$
 \exp\!\left[\frac{2\pi}{m}
    \left(a|\operatorname{Im}\sqrt{E+J}|
             +b|\operatorname{Im}\sqrt{E-J}|\right)\right]
 \le
 \exp\!\left[\frac{4\pi\sqrt B}{m}
             |\operatorname{Im}\sqrt{E-|J|}|\right].
 \tag{7}
$$

The last step uses that $|\operatorname{Im}\sqrt{x+iy}|^2=(\sqrt{x^2+y^2}-x)/2$ decreases with $x$.

Since $d=\tau-|J|\ge0$, the same monotonicity and the identity

$$
 \frac L2+\frac L2\cosh(t+i\theta)
       =L\cosh^2\!\left(\frac{t+i\theta}{2}\right)
$$

give the sharp uniform ellipse bound

$$
 \max_\theta|\operatorname{Im}\sqrt{E(\theta)-|J|}|
       \le\sqrt L\sinh(t/2).
 \tag{8}
$$

It is attained when $d=0$ at the left endpoint of the ellipse. For completeness, the exact maximum for arbitrary $d\ge0$ is

$$
 V(d,L,t)=
 \begin{cases}
  \sqrt{L\sinh^2(t/2)-d},
    &\displaystyle \frac dL\le
        \frac{\sinh^4(t/2)}{\cosh t},\\[6pt]
  \displaystyle\frac{\sinh t}{2}
       \bigl(\sqrt{d+L}-\sqrt d\bigr),
    &\displaystyle \frac dL\ge
        \frac{\sinh^4(t/2)}{\cosh t}.
 \end{cases}
 \tag{9}
$$

To verify (9), write the ellipse as $x=c+a_0\cos\theta$, $y=b_0\sin\theta$, where $c=d+L/2$, $a_0=(L/2)\cosh t$, and $b_0=(L/2)\sinh t$. Maximize $v^2=(\sqrt{x^2+y^2}-x)/2$. At an interior critical point, $\cos\theta=-2a_0v^2/b_0^2$, which gives the second expression. This point belongs to the ellipse precisely in the second range; otherwise the maximum is the left endpoint. The two formulas agree at their common boundary.

The subtraction of $1$ in the full cosine bracket preserves summability. Specifically,

$$
 |\cos u\cos v-1|
       \le\frac{|u|^2+|v|^2}{2}
                    e^{|\operatorname{Im}u|+|\operatorname{Im}v|}.
$$

Together with $|S(J,J';m)|\le m$, this bounds the whole sum by a polynomial in $B$, $|E|$, and $e'$, times the exponential in (7) with $m=1$. The arithmetic term is bounded by $C|JJ'|\le C|J|e'$. Thus there is an integrable factor $e'$ even at scalar input zero. Cauchy–Schwarz and the paper's band-integral estimate give

$$
 \sum_{J'}\int_{\Omega_{B,J'}}e'|f_{J'}(e')|\,d\omega_{J'}
       \le CB^{3/2}\|f\|.
$$

Using (2), the ellipse maximum of (3) therefore satisfies

$$
 A:=\max_{\mathcal E_\rho(I)}|F_J|
  \le C_{M,t}(1+B)^p
       \exp\!\left(CB+4\pi\sqrt{BL}\sinh(t/2)\right)
             \sqrt{\mathfrak q(f)}.
 \tag{10}
$$

The shape condition is what gives $4\pi$ in (10). For example, the $m=1$ product with scalar input $(e',J')=(B,0)$ has growth approaching $\exp(4\pi\sqrt B\,|\operatorname{Im}\sqrt E|)$ in the long negative-energy direction, including any fixed nonzero output spin. Thus the coefficient in the raw cosine envelope cannot be decreased uniformly by this growth estimate alone.

## Polynomial propagation from an unweighted integral norm

Let $F$ be holomorphic on a neighborhood of the filled ellipse (6), and put $A=\max|F|$ there. For $E$ inside the ellipse, let $g_I(E)$ be the Green function of $\mathbb C\setminus I$ with pole at infinity, zero on $I$.

The degree-$N$ truncated Chebyshev expansion $p_N$ obeys

$$
 \|F-p_N\|_{L^\infty(I)}
       \le C_tAe^{-tN},
 \qquad
 |F(E)-p_N(E)|
       \le C_tAe^{-N(t-g_I(E))}
       \quad\text{if }g_I(E)\le t/2.
 \tag{11}
$$

These follow directly from the coefficient bound $|a_n|\le2Ae^{-nt}$ and $|T_n(x(E))|\le e^{ng_I(E)}$, where $x(E)=2(E-\tau)/L-1$.

For any degree-$N$ polynomial $p$, expansion in the orthonormal Legendre basis on $I$ gives

$$
 |p(E)|\le\frac{N+1}{\sqrt L}
                  e^{Ng_I(E)}\|p\|_{L^2(I)}.
 \tag{12}
$$

Indeed, the normalized basis elements are $\sqrt{(2n+1)/L}P_n(x(E))$. The elementary integral representation of $P_n$ gives $|P_n(x)|\le e^{ng_I(E)}$: its integrand is $(x+\sqrt{x^2-1}\cos\theta)^n$, and the factor is a convex combination of $x\pm\sqrt{x^2-1}$, whose moduli are $e^{\pm g_I(E)}$. Cauchy–Schwarz and $\sum_{n=0}^N(2n+1)=(N+1)^2$ prove (12).

Take $N$ large enough that the right side of (10), multiplied by $e^{-tN}$, is at most $\sqrt{\mathfrak q(f)}$. Explicitly, one may choose

$$
 N=\max\!\left\{1,
      \left\lceil\frac{CB+4\pi\sqrt{BL}\sinh(t/2)
                  +p\log(1+B)+C_{M,t}'}{t}\right\rceil\right\}.
 \tag{13}
$$

For fixed $M,t$, this degree is $O(B)$. In a nonzero-spin row, apply (12) to $p_N$ and use (5) and (11). The result is

$$
 |F_J(E)|\le C_{M,t}(1+B)^{p'}
  \exp\!\left[\frac{g_I(E)}t
       \left(CB+4\pi\sqrt{BL}\sinh(t/2)\right)\right]
       \sqrt{\mathfrak q(f)},
 \qquad g_I(E)\le t/2.
 \tag{14}
$$

The ceiling and logarithmic terms in (13) contribute only a fixed polynomial. This argument retains the exact factor $\sqrt{\mathfrak q(f)}$; it does not take a fractional power of that quantity. If $\mathfrak q(f)=0$, (2) gives $f=0$ and there is nothing to prove.

## Scalar annihilation

For $F_0=A+c\sqrt E$, positivity gives (5) for the full $F_0$, and the bound (10) holds for its entire part $A$. Approximate $A$ alone by its degree-$N$ Chebyshev truncation $p_N$, with $N$ from (13), and retain the scalar term exactly:

$$
 q_N(E)=p_N(E)+c\sqrt E,\qquad
 B_N(E)=(2E\partial_E-1)q_N(E)
        =(2E\partial_E-1)p_N(E).
 \tag{14a}
$$

Thus $B_N$ is a polynomial of degree at most $N$. The function $q_N(\tau s^2)$ is a polynomial of degree at most $2N$ on $s\in[1,\sqrt M]$. The ordinary polynomial $L^2$-to-sup estimate and Markov's inequality on this fixed interval give

$$
 |q_N(\tau)|+\sup_I|B_N|
       \le C_M(N+1)^3\|q_N\|_{L^2(I,dE/E)}.
 \tag{14b}
$$

Indeed, $2E\partial_E-1$ becomes $s\partial_s-1$, the $L^2$-to-sup cost is $O_M(N+1)$, and one derivative costs $O_M((N+1)^2)$. The weights $dE/E=2\,ds/s$ and $ds$ are equivalent on the fixed interval. Applying Markov once more, now to the degree-$N$ polynomial $B_N$ on $I$, gives

$$
 \sup_I|B_N'|\le\frac{2N^2}{L}\sup_I|B_N|.
 \tag{14c}
$$

For any polynomial $b$ of degree at most $N$, the polynomial maximum principle gives $|b(w)|\le e^{Ng_I(w)}\sup_I|b|$. One direct proof applies the maximum principle outside the unit disk to $z^{-N}b(\tau+L/2+(L/4)(z+z^{-1}))$. Apply this inequality to $B_N$ and $B_N'$. Since the filled Green sublevel sets are convex ellipses, every point $w$ on the straight segment from $\tau$ to $E$ satisfies $g_I(w)\le g_I(E)$.

Solving the first-order equation in (14a), then integrating by parts, yields

$$
 \begin{aligned}
 q_N(E)
  &=-B_N(E)+\sqrt{E/\tau}\,[q_N(\tau)+B_N(\tau)]\\
  &\quad+\sqrt E\int_\tau^E B_N'(w)w^{-1/2}\,dw.
 \end{aligned}
 \tag{14d}
$$

For the principal branch this identity is valid along the straight segment whenever the segment avoids zero, and extends to the negative-ray boundary by limits. Its singularity at zero is integrable. In fact, for every straight segment of length $\ell$,

$$
 \int_{\rm segment}|w|^{-1/2}|dw|\le2\sqrt{2\ell}.
 \tag{14e}
$$

To see this, project zero onto the supporting line. Distance to zero is at least the absolute value of the signed arclength from that projection. The integral of this latter inverse square root is largest when the projection lies at the segment midpoint, giving the displayed bound. If the projection lies outside the segment the estimate is stronger.

On $|\tau-E|\le R_0\tau$, equations (14b)–(14e) therefore imply

$$
 |q_N(E)|\le C_{M,R_0}(N+1)^5
     e^{Ng_I(E)}\|q_N\|_{L^2(I,dE/E)}.
 \tag{14f}
$$

This bound is uniform at $E=0$, where the exact value is $q_N(0)=-B_N(0)$, and at both limiting banks of the negative ray. The key point is that the propagation degree is $N$, not $2N$: degree $2N$ entered only the real-interval polynomial estimates, whereas the propagated polynomial is $B_N$.

The observation estimate and the approximation error give $\|q_N\|_{L^2(I,dE/E)}\le C_M(1+B)^p\sqrt{\mathfrak q(f)}$. Finally, $F_0-q_N=A-p_N$ has the same target error bound as in (11). Consequently the scalar response satisfies (14), with a changed fixed polynomial. The remainder of the proof applies unchanged.

## Directional limit

Set $h(E)=\operatorname{Re}\sqrt{\tau-E}$. On the bounded target set in the proposition, and for $M-1>R_0$,

$$
 g_I(E)=2\operatorname{Re}\operatorname{arsinh}
                 \sqrt{\frac{\tau-E}{L}}
       \le \frac{2K_M}{\sqrt L}\,h(E),
 \qquad
 K_M=\left(1-\frac{R_0}{M-1}\right)^{-1/2}.
 \tag{15}
$$

For the inequality, put $z=\sqrt{(\tau-E)/L}=u+iv$, so $u\ge0$ and $|z|\le r=\sqrt{R_0/(M-1)}<1$. Since $\operatorname{Re}\operatorname{arsinh}(iv)=0$, integration along the horizontal segment from $iv$ to $u+iv$ gives

$$
 \operatorname{Re}\operatorname{arsinh}z
  =\int_0^u\operatorname{Re}(1+(s+iv)^2)^{-1/2}\,ds
  \le\frac u{\sqrt{1-r^2}}.
$$

Taking $M$ sufficiently large also ensures $g_I(E)\le t/2$ throughout the target set. Since $\tau\ge B$, substitution in (14) gives the coefficient

$$
 q(t,M)=K_M\left[
      4\pi\frac{\sinh(t/2)}{t/2}
        +\frac{2C}{t\sqrt{M-1}}\right]
 \tag{16}
$$

in front of $\sqrt B\,h(E)$. First choose $t>0$ sufficiently small, then choose a sufficiently large fixed $M$. This makes $q(t,M)\le4\pi+\eta$ and proves (4).

Both choices are made before $B\to\infty$. The size of the resulting fixed polynomial and prefactor is unrestricted. There is no need to know the numerical value of $C$ when proving existence of these choices. If an effective charge threshold is required, an effective value of $C$ would be needed for that additional purpose.

## Scope

The argument proves that an unknown finite rectangular inverse constant is not, by itself, an obstruction to the directional shaped-response estimate. The long observation interval suppresses that loss while the exact ellipse growth recovers the coefficient $4\pi$. The scalar differential annihilator removes the square-root term before complex polynomial propagation, retaining the same exponential coefficient.

The complete shaped initialization also needs a normalized scalar anchor and cancellation of its normalization loss in the relevant full column. Those are separate tasks, and no unconditional lower-bound improvement follows from this note alone.
