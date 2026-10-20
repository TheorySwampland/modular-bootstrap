# Sharp energy of the genuine derivative window

The genuine first parameter derivative has the matching energy rate on the unchanged shaped domain:

$$
 \boxed{\displaystyle
 \lim_{a\to\infty}\frac1a\log Q(\dot G_\beta)
 =-8\pi\beta.}
 \tag{1}
$$

Here

$$
 \begin{aligned}
 B&=\beta a,\qquad
 P_B=I+R_{\Omega_B},\qquad Q(f)=\langle f,P_Bf\rangle,\\
 \dot G_\beta
 &=\mathbf1_{\Omega_B}
   \left.\partial_\gamma V_{\gamma a}\right|_{\gamma=\beta}
 =a\,\mathbf1_{\Omega_B}\partial_BV_B .
 \end{aligned}
 \tag{2}
$$

The derivative is taken before compression to the fixed domain. The operator is the full all-spin kernel, including its scalar rank correction. No anchor parameter occurs in (1).

The lower bound follows from the sharp upper rate for the shaped inverse and a nonexponentially small interior norm. The inverse upper rate is derived below from the already proved [directional propagation estimate](shaped-propagation.md), so an additional upstream inverse premise is unnecessary. The [exact derivative calculation](window-derivative.md) supplies the genuine null identity, differentiated Bessel asymptotic, and exterior bound.

The [entry](../ENTRY.md) was read in full. This note uses the accepted kernel positivity and rectangular inverse from the paper, as in [shaped-inverse.md](shaped-inverse.md). No numerical computation or independent review was performed.

## Sharp upper rate for the shaped inverse

Write

$$
 \Omega_B=
 \left\{(E,J):E\ge |J|,\quad
    \sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\right\},
 \qquad
 \tau_J=B+\frac{J^2}{4B}.
 \tag{3}
$$

The nonempty rows have \(|J|\le2B\) and \(|J|\le E\le\tau_J\). Their measures are

$$
 d\omega_0=\frac{dE}{E},\qquad
 d\omega_J=\frac{dE}{\sqrt{E^2-J^2}}\quad(J\ne0).
 \tag{4}
$$

For every fixed \(q>4\pi\), the propagation theorem gives a fixed polynomial \(P_q\) such that

$$
 |(Rf)_J(E)|
 \le P_q(B)
 \exp\!\left(q\sqrt B\,\operatorname{Re}\sqrt{\tau_J-E}\right)
 \sqrt{Q(f)}.
 \tag{5}
$$

The estimate holds on the full physical low interval and on a fixed bounded scaled complex neighborhood. In the scalar row it holds on the principal square-root sheet and its two negative-ray banks. On the physical interval,

$$
 B(\tau_J-E)
 =B^2-BE+\frac{J^2}{4}
 \le\left(B-\frac{|J|}{2}\right)^2
 \le B^2.
 \tag{6}
$$

Thus (5) is at most \(P_q(B)e^{qB}\sqrt{Q(f)}\) in every row. The scalar weight in (4) requires retaining the zero at its origin before integrating this estimate.

Write the scalar response exactly as

$$
 F(E):=(Rf)_0(E)=A(E)+c\sqrt E,
 \qquad A\ \text{entire},\qquad A(0)=0.
 \tag{7}
$$

The last equality follows directly from the cosine bracket at scalar output energy zero; the energy-independent arithmetic term vanishes in this row. The explicit rank correction is the term \(c\sqrt E\).

At \(E=-2\), the two banks of (7) differ by \(2i\sqrt2\,c\). Applying (5) to both banks gives

$$
 |c|\le P_q(B)e^{qB}\sqrt{Q(f)},
 \tag{8}
$$

after changing the fixed polynomial and prefactor: indeed,
\(\sqrt B\sqrt{B+2}=B+O(1)\).
On \(|E|=2\), (5), (7), and (8) likewise give

$$
 \sup_{|E|=2}|A(E)|
 \le P_q(B)e^{qB}\sqrt{Q(f)}.
 \tag{9}
$$

Although \(F\) has a cut, \(A\) is entire; its two boundary values agree. Applying the maximum principle to the analytic function \(A(E)/E\) yields

$$
 |F(E)|\le P_q(B)\sqrt E\,e^{qB}\sqrt{Q(f)}
 \qquad(0<E\le1).
 \tag{10}
$$

This estimate is square-integrable against \(dE/E\). On \(1\le E\le B\), the scalar reference mass is \(O(\log B)\). In a nonzero row,

$$
 \int_{|J|}^{\tau_J}\frac{dE}{\sqrt{E^2-J^2}}
 =\operatorname{arcosh}\frac{\tau_J}{|J|}
 \le\log(4B).
 \tag{11}
$$

There are \(O(B)\) rows. Equations (5), (6), and (10) therefore prove the full Hilbert estimate

$$
 \|R_{\Omega_B}f\|
 \le P_q(B)e^{qB}\sqrt{Q(f)}.
 \tag{12}
$$

The accepted positive compression has polynomial operator norm, so

$$
 \|P_Bf\|^2\le\|P_B\|Q(f)\le P(B)Q(f).
 \tag{13}
$$

Using \(f=P_Bf-R_{\Omega_B}f\), one obtains

$$
 \|f\|\le P_q(B)e^{qB}\sqrt{Q(f)},
 \qquad
 \|P_B^{-1}\|\le P_q(B)^2e^{2qB}.
 \tag{14}
$$

Since this holds for every fixed \(q>4\pi\),

$$
 \boxed{\displaystyle
 \limsup_{B\to\infty}\frac1B\log\|P_B^{-1}\|
 \le8\pi.}
 \tag{15}
$$

The observation length used to prove (5) may depend on \(q\). It is an auxiliary choice in a bound for the same operator \(P_B\); neither \(\Omega_B\) nor any threshold anchor changes when \(q\) is varied. Consequently taking the infimum over \(q>4\pi\) in (15) does not require one fixed anchor to satisfy a family of endpoint estimates.

## Interior mass of the derivative

Fix \(0<t<1\). The exact fixed-order Bessel window has

$$
 v_B(tB)
 =4\pi B\,(1-t)^{-1/4}
 e^{-4\pi B(1-\sqrt{1-t})}
 \bigl(G_{32}(1-t)+O_t(B^{-1})\bigr),
 \tag{16}
$$

where \(G_{32}(1-t)>0\). This is the explicit interior formula in the [upstream window construction](../../modular-bootstrap-kappa-bound/output/inverse-rate.md). Its parameter derivative, taken at fixed \(E\), obeys

$$
 \partial_Bv_B(E)\big|_{E=tB}
 =v_B(tB)\bigl(p(t)+O_t(B^{-1})\bigr),
 \qquad
 p(t)=2\pi\left(\frac{2-t}{\sqrt{1-t}}-2\right)>0 .
 \tag{17}
$$

The strict sign follows from
\((2-t)^2-4(1-t)=t^2>0\).
The finite Bessel recurrences in [window-derivative.md](window-derivative.md) justify (17), including its uniformity on compact subintervals of \(0<t<1\); no differentiation of an uncontrolled remainder is used.

A fixed-width interval immediately above \(tB\) lies inside \(\Omega_B\) in the spin rows \(J=\pm1\) for all sufficiently large \(B\), and its reference mass is bounded below by \(c_t/B\). On this interval, (16) and (17) have the same exponential rate as at \(tB\). The factor \(a\) in (2) is polynomial. It follows that

$$
 \liminf_{a\to\infty}\frac1a\log\|\dot G_\beta\|^2
 \ge-8\pi\beta(1-\sqrt{1-t}).
 \tag{18}
$$

Taking \(t\downarrow0\) after the large-\(a\) limit proves

$$
 \liminf_{a\to\infty}\frac1a\log\|\dot G_\beta\|^2
 \ge0.
 \tag{19}
$$

The proof uses a nonzero spin row, so no fixed-energy scalar expansion or treatment of the window's two small positive scalar zeros is needed.

## Matching energy rate

Positivity and invertibility give, for every Hilbert vector,

$$
 Q(f)\ge\frac{\|f\|^2}{\|P_B^{-1}\|}.
 \tag{20}
$$

Combining (15), (19), and \(B=\beta a\) gives

$$
 \liminf_{a\to\infty}\frac1a\log Q(\dot G_\beta)
 \ge-8\pi\beta.
 \tag{21}
$$

For clarity, the equivalent bound with the choices still visible is

$$
 \liminf_{a\to\infty}\frac1a\log Q(\dot G_\beta)
 \ge-2q\beta-8\pi\beta(1-\sqrt{1-t})
 \qquad(q>4\pi,\ 0<t<1).
 \tag{22}
$$

First take \(a\to\infty\) at fixed \(q,t\), and then take
\(q\downarrow4\pi\) and \(t\downarrow0\).

On the other hand, the genuine differentiated null identity and the discarded-tail estimate give

$$
 Q(\dot G_\beta)
 \le\operatorname{poly}(a)e^{-8\pi\beta a}.
 \tag{23}
$$

The polynomial absorbs the factor \(a^2\) from (2). This is the actual all-spin form estimate already proved in [window-derivative.md](window-derivative.md), obtained by pairing the discarded derivative tail with \(I+R\). Equations (21) and (23) prove (1).

In particular,

$$
 \sqrt{Q(\dot G_\beta)}
 =\exp[-4\pi\beta a+o(a)],
 \qquad
 \|\dot G_\beta\|=\exp[o(a)].
 \tag{24}
$$

The second equality follows from (19), (14), and (23). This argument does not assert polynomial two-sided bounds for \(Q(\dot G_\beta)e^{8\pi\beta a}\).

## Fixed derivative span

There is also a uniform version for any fixed \(M\le8\). Let

$$
 G_m=\mathbf1_{\Omega_B}\partial_B^mV_B,\qquad
 \mathsf E_B=(\langle G_j,P_BG_k\rangle)_{0\le j,k\le M}.
 \tag{25}
$$

For every \(\epsilon>0\), all sufficiently large \(B\) satisfy

$$
 e^{-(8\pi+\epsilon)B}\|c\|_2^2
 \le c^*\mathsf E_Bc
 \le e^{-(8\pi-\epsilon)B}\|c\|_2^2
 \qquad(c\in\mathbb C^{M+1}).
 \tag{26}
$$

To prove the lower bound uniformly in \(c\), fix a small \(t>0\) with \(2t<1\) and use one nonzero spin row over \(E/B\in[t,2t]\). The fixed derivative ratios converge uniformly there:

$$
 \frac{\partial_B^mv_B(Bu)}{v_B(Bu)}
 =p(u)^m+O_t(B^{-1}),\qquad 0\le m\le M.
 \tag{27}
$$

Since \(p\) is strictly increasing, the Gram matrix of
\(1,p,\ldots,p^M\) in \(L^2([t,2t],du/u)\) is positive definite. Uniform convergence preserves a positive smallest eigenvalue. Equation (16), uniformly on this interval, therefore yields

$$
 \left\|\sum_{m=0}^M c_mG_m\right\|^2
 \ge c_t B^2
 e^{-8\pi B(1-\sqrt{1-2t})}\|c\|_2^2.
 \tag{28}
$$

Combine this with (14), choose \(q-4\pi\) and then \(t\) sufficiently small, and absorb fixed polynomial factors to obtain the lower inequality in (26). The upper inequality follows from (23) for each fixed derivative and Cauchy–Schwarz for the positive form.

Thus every eigenvalue of this fixed-size energy Gram has rate \(-8\pi B\), and its condition number is \(e^{o(B)}\). Multiplying the \(m\)-th vector by \(a^m\), to use \(\gamma\)-derivatives instead, changes these conclusions only by polynomial factors. This statement has fixed \(M\); it gives no estimate for a derivative order or span dimension growing with \(a\).

## Consequence for the Padé observable

For any actual source vector \(h_a\), (24) gives the exact exponential-scale identity

$$
 \frac{|\langle\dot G_\beta,h_a\rangle|}
 {\sqrt{Q(\dot G_\beta)}}
 =
 \exp[o(a)]\,e^{4\pi\beta a}
 |\langle\dot G_\beta,h_a\rangle|.
 \tag{29}
$$

Consequently the strict upper rate in [pade-error-rate.md](pade-error-rate.md) transfers to its actual unit-energy derivative observable. In particular, its proved margin below \(4\pi\sqrt\beta\), exceeding \(0.0006\), remains strict after energy normalization.

This resolves that note's missing denominator estimate. It does not bound the complete inverse energy, other macroscopic window directions, ordinary row moments, or the normalized threshold-anchor term. No improved \(\kappa\) or \(\gamma_{\mathbb Z}\) is claimed from this one observable.
