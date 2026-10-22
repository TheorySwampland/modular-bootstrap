# Exact exponential capacity of the weighted polynomial box

The full compensation box has a sharp degree threshold for the ordinary polynomial module weighted by the actual window column. At the current geometry, the threshold is

$$
\lambda_* = 0.213700864123925\ldots .
$$

For every fixed \(\lambda<\lambda_*\), the complete low MWK source, including the chosen large scalar atom, can be matched through degree \(\lfloor\lambda a\rfloor\) on every physical source row by a compensator exponentially inside the box. For every fixed \(\lambda>\lambda_*\), an explicit sequence of polynomial tests on the row \(J=1\) separates that source from the entire box. The latter result applies to every compensator in the box, independently of its construction.

This is a theorem about the module \(q_{\beta,J}(E)p(E/a)\). Although \(q_\beta=-RF_B\) is the actual complete dual column, multiplication by a rowwise polynomial does not automatically preserve the range of \(R\) with controlled inverse energy. No closure theorem identifying this module with the actual small spectral block is claimed. In particular, the result does not exclude a new source satisfying the complete inverse cap.

The [entry](../ENTRY.md) was read in full. The actual column, canonical box and full-source envelopes are those of [window transport](window-transport.md), with the current large atom from [the modified module](augmented-source-module.md). The new argument uses a disk outer function and a positive logarithmic-potential density. One new finite calculation below evaluates its constants with an explicit series tail; no previous certificate is rerun.

## Module and statement

Put

$$
\beta=.36,\quad \kappa=.15,\quad s=.23,\quad z=.28,
\quad c=.255,\quad d=.025,\quad I=[s,z],\quad B=\beta a,
\tag{1}
$$

and let

$$
q_J(E)=-(RF_B)_J(E),\qquad
\sigma_M=\mu^{\rm MWK}_{0<E\le\kappa a}
-M(a)\delta_{(\kappa a,0)}.
\tag{2}
$$

The chosen current multiplicity satisfies the bound needed here,

$$
0\le M(a)\le\operatorname{poly}(a)e^{4\pi\sqrt\kappa\,a}.
\tag{3}
$$

The theorem also permits any other multiplicity obeying (3). For \(j=J/a\), define

$$
A_j(x)=2\pi\bigl(\sqrt{x+j}+\sqrt{x-j}\bigr),\qquad
f_\beta(x)=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),
\qquad \Phi_j(x)=A_j(x)+f_\beta(x).
\tag{4}
$$

Write \(\Phi=\Phi_0\). The allowed density is

$$
H_{a,J}(E)=\epsilon(a+E+1)^{-10}e^{aA_j(E/a)},
\qquad \epsilon>0\text{ fixed}.
\tag{5}
$$

A compensator \(w\), supported on \(sa<E<za\) and \(|J|\le\kappa a\), matches the degree-\(N\) module if

$$
\int_{sa}^{za}q_J(E)p(E/a)w_J(E)\,d\omega_J(E)
=\int_{|J|}^{\kappa a}q_J(E)p(E/a)\,d\sigma_{M,J}(E)
\quad (p\in\Pi_N)
\tag{6}
$$

on every such row. Here \(d\omega_J=dE/\sqrt{E^2-J^2}\), including \(d\omega_0=dE/E\).

For \(x<s\), set

$$
g(x)=\operatorname{arcosh}\frac{c-x}{d},\qquad
r(x)=-e^{-g(x)},
\tag{7}
$$

and let the exterior harmonic continuation of the interval data be

$$
\widehat\Phi_j(x)=\frac1\pi\int_0^\pi
\Phi_j(c+d\cos\theta)
\frac{1-r(x)^2}{1-2r(x)\cos\theta+r(x)^2}\,d\theta.
\tag{8}
$$

The exact threshold and its useful margin are

$$
\boxed{\displaystyle
\lambda_*=
\frac{\widehat\Phi(\kappa)-\Phi(\kappa)}{g(\kappa)},
\qquad g(\kappa)=\operatorname{arcosh}(21/5),
\qquad \delta_\lambda=(\lambda_*-\lambda)g(\kappa).
}
\tag{9}
$$

**Capacity theorem.** Let \(N=\lfloor\lambda a\rfloor\).

* If \(0\le\lambda<\lambda_*\), then for every fixed \(0<\eta<\delta_\lambda\) and all sufficiently large \(a\), there is a real measurable compensator satisfying (6) on every physical source row and
  $$
  |w_J(E)|\le e^{-\eta a}H_{a,J}(E).
  \tag{10}
  $$
* If \(\lambda>\lambda_*\), no compensator with \(|w_J|\le H_{a,J}\) satisfies (6) for all sufficiently large \(a\). The obstruction already occurs on \(J=1\), so it is independent of the scalar multiplicity.

The threshold concerns fixed degree rates. The equality case \(\lambda=\lambda_*\), where polynomial prefactors matter, is not included.

## Exact weighted extrapolation

Let

$$
\Phi_j(c+d\cos\theta)
=\phi_{j,0}+2\sum_{n\ge1}\phi_{j,n}\cos(n\theta).
\tag{11}
$$

These series are analytic in a common neighborhood of the interval, uniformly for \(|j|\le\kappa\), since every target point stays a fixed distance from the square-root branch points. Define the analytic function in the unit disk

$$
\mathcal F_j(w)=\phi_{j,0}+2\sum_{n\ge1}\phi_{j,n}w^n.
\tag{12}
$$

Its boundary real part is exactly \(\Phi_j(c+d\cos\theta)\), and \(\mathcal F_j(r(x))=\widehat\Phi_j(x)\) for real \(x<s\).

For any polynomial \(p\) of degree at most \(N\),

$$
G(w)=w^N p\left(c+\frac d2(w+w^{-1})\right)
\exp\bigl(a\mathcal F_j(w)\bigr)
\tag{13}
$$

is analytic at \(w=0\). The polynomial factor has no negative power because \(\deg p\le N\). On the unit circle,

$$
|G(e^{i\theta})|
=e^{a\Phi_j(c+d\cos\theta)}|p(c+d\cos\theta)|.
$$

The ordinary maximum-modulus principle in the disk therefore gives the exact bound

$$
\boxed{\displaystyle
|p(x)|\le
\|e^{a\Phi_j}p\|_{L^\infty(I)}
\exp\bigl(Ng(x)-a\widehat\Phi_j(x)\bigr),
\qquad x<s.
}
\tag{14}
$$

There is no omitted normalization at infinity. Under the inverse Joukowski map, infinity corresponds to \(w=0\), where (13) is already analytic and is bounded by the same boundary norm. Its value there explicitly contains the leading coefficient times \((d/2)^N e^{a\phi_{j,0}}\) when \(\deg p=N\). Thus no separately assumed leading-coefficient bound enters (14).

## Endpoint control and spin uniformity

For \(t>x\ge|j|\), the accepted entropy comparison is

$$
A_j(t)-A_j(x)\ge A_0(t)-A_0(x).
\tag{15}
$$

The Poisson kernel in (8) is a positive probability density. Averaging (15) over target points gives

$$
\widehat\Phi_j(x)-\Phi_j(x)
\ge\widehat\Phi(x)-\Phi(x).
\tag{16}
$$

Consequently every source row is controlled by the scalar phase

$$
\Psi_\lambda(x)=\Phi(x)-\widehat\Phi(x)+\lambda g(x).
\tag{17}
$$

This phase is strictly increasing on \(0<x\le\kappa\) for \(0\le\lambda\le1/4\). Here is a coarse estimate sufficient for that assertion. Put

$$
D(x)=\sqrt{(s-x)(z-x)}.
$$

Then \(g'=-1/D\), \(|r'|=|r|/D\), and, on the source interval,

$$
D>.1,\qquad |r|<1/8,\qquad
\operatorname{osc}_I\Phi<.05,\qquad
\Phi'(x)\ge\Phi'(\kappa)>7.9.
\tag{18}
$$

The last inequality uses the strict concavity of \(\Phi\). Subtracting a constant from the Fourier series in (11) gives \(|\phi_{0,n}|\le\operatorname{osc}_I\Phi\) for \(n\ge1\). Hence

$$
|\widehat\Phi'(x)|
\le\frac{2\operatorname{osc}_I\Phi\,|r|}{D(1-|r|)^2}
<.17.
\tag{19}
$$

It follows that

$$
\Psi_\lambda'(x)>7.9-.17-2.5>5,
\qquad
\sup_{0\le x\le\kappa}\Psi_\lambda(x)
=\Psi_\lambda(\kappa)=-\delta_\lambda.
\tag{20}
$$

Continuity handles the source endpoint at zero. The constants in (18) and the interval calculation below put \(\lambda_*<1/4\), so (20) applies throughout the constructive range.

## Realizing all rows below the threshold

On the target interval the actual column is positive and has the uniform asymptotic

$$
q_J(ax)=a\,c_\beta(x)e^{af_\beta(x)}(1+o(1)),
\qquad \min_I c_\beta>0,
\tag{21}
$$

uniformly in the used integer-spin rows. The full arithmetic kernel and scalar rank correction are included in \(q_J\). The exponentially small exterior-window correction in [window transport](window-transport.md) proves (21) for the actual column.

As a consequence, the target measure has two-sided polynomial comparison

$$
\operatorname{poly}(a)^{-1}e^{a\Phi_j(x)}\,dx
\le q_J(ax)H_{a,J}(ax)\,d\omega_J(ax)
\le\operatorname{poly}(a)e^{a\Phi_j(x)}\,dx.
\tag{22}
$$

The constants are uniform because \(x\ge s>|j|\). The factor \(\epsilon\) in (5) is fixed.

The full-source envelopes used in the cited transport give, for every polynomial \(p\),

$$
\left|\int q_J(E)p(E/a)\,d\sigma_{M,J}(E)\right|
\le\operatorname{poly}(a)
\sup_{|j|\le x\le\kappa}
 e^{a\Phi_j(x)}|p(x)|.
\tag{23}
$$

This retains the full MWK remainder. At a nonzero spin edge its possible square-root density singularity is integrable. On the scalar row, the actual column vanishes at the origin and supplies the factor needed for integrability against \(dE/E\). The atom satisfies the same endpoint envelope by (3). These facts give uniform polynomial factors in (23); no norm of the atomic measure in the band Hilbert space is used.

Equations (14), (16), and (20) imply

$$
\left|\int q_Jp\,d\sigma_{M,J}\right|
\le\operatorname{poly}(a)e^{-\delta_\lambda a}
\|e^{a\Phi_j}p\|_{L^\infty(I)}.
\tag{24}
$$

One can replace the weighted supremum norm by the weighted integral with only a polynomial loss:

$$
\|e^{a\Phi_j}p\|_{L^\infty(I)}
\le C a(N+1)^2\int_I e^{a\Phi_j(x)}|p(x)|\,dx.
\tag{25}
$$

For completeness, take a point of weighted maximum and an interval of length \(1/a\) containing it inside \(I\). The derivatives of every \(\Phi_j\) on \(I\) are bounded uniformly in \(|j|\le\kappa\), so the weight varies by a fixed factor on this small interval. Markov's polynomial derivative estimate there is at most \(C aN^2\) times the local supremum. On a one-sided interval of length \(c/[a(N+1)^2]\) from the maximum point, the polynomial and weight therefore retain a fixed fraction of their product maximum. Integration proves (25). This local argument avoids an exponential loss from comparing the maximum and minimum of the weight on all of \(I\).

Combining (22), (24), and (25),

$$
\left|\int q_Jp\,d\sigma_{M,J}\right|
\le\operatorname{poly}(a)e^{-\delta_\lambda a}
\int_{sa}^{za}q_J(E)|p(E/a)|H_{a,J}(E)\,d\omega_J(E).
\tag{26}
$$

Apply the real Hahn–Banach theorem to this functional on the finite-dimensional subspace \(\{q_Jp:p\in\Pi_N\}\) of \(L^1(H_{a,J}d\omega_J)\). Its extension is represented by a real function \(u_J\) with

$$
\|u_J\|_\infty\le\operatorname{poly}(a)e^{-\delta_\lambda a}.
$$

Set \(w_J=H_{a,J}u_J\). This gives (6) exactly. All preceding estimates are uniform in the \(O(a)\) physical source rows; each row is realized independently with the same bound. Absorbing the polynomial factor into any \(e^{(\delta_\lambda-\eta)a}\) proves (10). The result is an explicit exponential capacity bound for finite moment synthesis, not merely the abstract dual feasibility condition.

## A positive root density above the threshold

Write \(\phi_n=\phi_{0,n}\). For \(\lambda\) near \(\lambda_*\), introduce a measure on the target by pushing forward

$$
\frac1\pi\left[\lambda+2\sum_{n\ge1}n\phi_n\cos(n\theta)\right]d\theta,
\qquad 0\le\theta\le\pi,
\qquad t=c+d\cos\theta.
\tag{27}
$$

Call the resulting measure \(\mu_\lambda\); its mass is \(\lambda\). It is strictly positive because

$$
2\sum_{n\ge1}n|\phi_n|<.08<\lambda_*.
\tag{28}
$$

An elementary bound establishes (28) without truncating the Fourier series. Expand \(\Phi(c+du)=\sum_{k\ge0}a_ku^k\), and put

$$
r_1=d/c=5/51,\qquad r_2=d/(\beta-c)=5/21.
$$

The cosine coefficients of \(\cos^k\theta\) are nonnegative and have total mass one. Their frequency-weighted mass is at most \(k\), giving

$$
2\sum_{n\ge1}n|\phi_n|\le\sum_{k\ge1}k|a_k|.
$$

Keeping the cancellation in the linear coefficient and bounding the remaining binomial coefficients gives

$$
\begin{aligned}
\sum_{k\ge1}k|a_k|
\le{}&2\pi d\left|\frac1{\sqrt c}
-\frac{\sqrt\beta}{\sqrt{\beta-c}}\right|\\
&+2\pi\sqrt c\,r_1\left[(1-r_1)^{-1/2}-1\right]\\
&+2\pi\sqrt{\beta(\beta-c)}\,r_2
\left[(1-r_2)^{-1/2}-1\right]\\
<&\ .079040<.08.
\end{aligned}
\tag{29}
$$

The identity used in the tail is
\(\sum_{k\ge2}k|\binom{1/2}{k}|r^k
=\tfrac r2[(1-r)^{-1/2}-1]\).

Let \(U_\lambda(x)=\int_I\log|x-t|\,d\mu_\lambda(t)\). The Fourier series of the interval logarithmic kernel now gives exactly

$$
\Phi(t)+U_\lambda(t)=C_\lambda
\quad(t\in I),\qquad
C_\lambda=\phi_0+\lambda\log(d/2),
\tag{30}
$$

and, for \(x<s\),

$$
\Phi(x)+U_\lambda(x)=C_\lambda+\Psi_\lambda(x).
\tag{31}
$$

Indeed,
\(\log|c+d\cos\theta-c-d\cos\varphi|
=\log(d/2)-2\sum_{n\ge1}\cos(n\theta)\cos(n\varphi)/n\),
while outside the interval the corresponding series is
\(\log(d/2)+g(x)-2\sum_{n\ge1}r(x)^n\cos(n\varphi)/n\).
The moments of (27) are \(\int\cos(n\theta)d\mu_\lambda=n\phi_n\), which proves both formulas.

## A polynomial separating the entire box

Fix \(\lambda_*<\lambda<1/4\), put \(N=\lfloor\lambda a\rfloor\), and use (27) with mass \(\lambda_a=N/a\). Choose its \(N\) midpoint quantiles \(\theta_{k,a}\), each quantile cell having mass \(1/a\). Set

$$
p_a(x)=\prod_{k=1}^N\bigl(x-c-d\cos\theta_{k,a}\bigr).
\tag{32}
$$

The angular density in (27) is analytic and bounded above and below by positive constants. The elementary quantile Riemann-sum estimates for the logarithmic kernel therefore give

$$
\log|p_a(t)|\le aU_{\lambda_a}(t)+O(\log a)
\quad(t\in I),
\tag{33}
$$

uniformly, and

$$
\log|p_a(x)|=aU_{\lambda_a}(x)+O(1)
\quad(0\le x\le\kappa).
\tag{34}
$$

One way to verify the uniform upper estimate is to factor the kernel into the two sine factors for \(\theta-\varphi\) and \(\theta+\varphi\). Quantile cells have angular length comparable to \(1/a\). On cells away from a sine zero, the derivative bound by inverse distance gives a harmonic-sum error \(O(\log a)\). The bounded number of adjacent cells has logarithmic integrals of size \(O((\log a)/a)\), while evaluation at a root can only decrease the discrete potential. This proves (33). On the separated source interval the kernel has a uniformly bounded derivative, giving (34). Replacing \(\lambda_a\) by \(\lambda\) changes these formulas only by \(O(1)\).

By (22), (30), and (33), every compensator in the box satisfies, on \(J=1\),

$$
\left|\int_{sa}^{za}q_1(E)p_a(E/a)w_1(E)\,d\omega_1(E)\right|
\le\operatorname{poly}(a)e^{aC_\lambda}.
\tag{35}
$$

The source pairing has the strictly larger rate

$$
\left|\int_{1}^{\kappa a}q_1(E)p_a(E/a)\,d\mu^{\rm MWK}_1(E)\right|
\ge\operatorname{poly}(a)^{-1}
 e^{a[C_\lambda+(\lambda-\lambda_*)g(\kappa)]}.
\tag{36}
$$

Here the full signed MWK density does not create an unproved cancellation. On any retained interval \(\epsilon_0a\le E\le\kappa a\), with \(\epsilon_0=.001\), the denominator-one MWK density and the actual column are positive for large \(a\). All roots of \(p_a\) lie above the source, so its sign on that interval is constant. Equations (20), (31), and (34) show that the positive main phase increases to \(\kappa\); integrating over the physical endpoint interval \([\kappa a-1,\kappa a]\) gives the lower bound in (36). The fixed-spin MWK remainder has entropy at most \(2\pi\sqrt x\), instead of \(4\pi\sqrt x\), and thus has a fixed exponential deficit on the retained source. The omitted low interval has upper phase \(C_\lambda+\Psi_\lambda(\epsilon_0)\), strictly below the endpoint phase by (20). Its edge singularity is integrable. These two strictly smaller terms cannot cancel the endpoint contribution. The replacement of \(A_{1/a}\) by \(A_0\) near the positive endpoint changes the exponent by \(o(1)\).

The scalar atom has no component on \(J=1\). Comparing (35) and (36) excludes (6), and proves an exponential separation ratio of at least

$$
\operatorname{poly}(a)^{-1}
 e^{a(\lambda-\lambda_*)g(\kappa)}.
\tag{37}
$$

For an arbitrary \(\lambda>\lambda_*\), apply the same construction with any fixed \(\lambda'\in(\lambda_*,\min(\lambda,1/4))\). Its polynomial degree is allowed in the larger module, completing the exclusion part of the theorem.

## Finite evaluation of the constant

The exact definition (9) is independent of decimal evaluation. A single new interval calculation gives

$$
\begin{gathered}
4.2499314865579831444
<\widehat\Phi(\kappa)
<4.2499314865579848266,\\
\boxed{\displaystyle
.213700864123925
<\lambda_*<.213700864123927.
}
\end{gathered}
\tag{38}
$$

The calculation used the binomial series through degree \(K=24\). For \(r=r(\kappa)\), the exact Poisson moment is

$$
m_k(r)=2^{-k}\sum_{\ell=0}^k
\binom{k}{\ell}r^{|k-2\ell|}.
\tag{39}
$$

Insert (39) into the two Taylor series for \(\sqrt{c+d\cos\theta}\) and \(\sqrt{\beta(\beta-c-d\cos\theta)}\). Since \(|m_k(r)|\le1\) and \(|\binom{1/2}{k}|\le1\), the absolute tail is bounded by

$$
\mathcal T_K=
4\pi\left[
\frac{\sqrt c\,r_1^{K+1}}{1-r_1}
+\frac{\sqrt{\beta(\beta-c)}\,r_2^{K+1}}{1-r_2}
\right]
<8.411\times10^{-16}.
\tag{40}
$$

All finite arithmetic used 65-digit outward interval arithmetic; the [preserved calculation](weighted-box-capacity-check.py) records that single execution without a rerun. The interval for \(\pi\) came from Machin's formula with 48 terms for \(\arctan(1/5)\) and 16 terms for \(\arctan(1/239)\), with the alternating-series next-term enclosure. The same calculation bounded the right side of (29) below \(.079040\), \(\operatorname{osc}_I\Phi\) below \(.05\), and \(\Phi'(\kappa)\) above \(7.9\), as used above. The remaining inequalities in (18) follow directly by squaring rational numbers.

For a conservative design choice, \(\lambda=.213\) has an exponential reserve margin greater than \(.00148\). Any demand to match the full ordinary weighted polynomial module at \(\lambda=.214\) already exceeds the box capacity. The existing Padé construction matches a different rational module \(q_\beta p/D\), so its degree near \(.227a\) does not contradict this theorem. Connecting an admissible module of the new source to the actual dangerous spectral coordinates remains the substantive missing step.
