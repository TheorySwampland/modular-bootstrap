# Energy cost of a monotone annulus repair

A threshold-free correction that preserves a smaller shaped band and increases the complete numerator everywhere on a finite annulus must pay the full shaped propagation exponent for its local positive mass. The bound applies to the actual signed seed and its complete response, including the direct density. It does not use a coefficient norm, a lower bound on an absolute envelope, or an estimate for an isolated inverse term.

For \(D=.15a\) and \(C=.36a\), a scalar deficit near the inner boundary of size \(e^{-\delta a}\) times the canonical density forces the square-root energy of any such monotone repair to have rate at least \(8.32211508423\ldots-\delta\). A strict margin below the remote canonical cap \(7.53982236861\ldots\) therefore requires \(\delta>.78229271562\ldots\). The later [actual signed-repair theorem](actual-signed-annulus-repair.md) supplies the attained all-spin negative deficit for the intrinsic and compact minimum initializers and strengthens their monotone-repair lower rate to \(8.6743863738\ldots\), for both root energy and compact source variation. A repair that also lowers existing positive parts of the annulus is outside these monotone obstructions.

The [entry](../ENTRY.md) was read in full. The input is the real unit-origin Bessel test in [threshold source reduction](threshold-source-reduction.md), the complete positive-operator estimates in [shaped inversion](shaped-inverse.md), and the parity-even thermal continuation used in [thermal test cancellation](thermal-test-cancellation.md). The correction class is precisely the Hilbert-space annulus lift from [positive annulus completion](annulus-positive-completion.md). No earlier numerical certificate is repeated.

## Actual correction and local mass

Let

$$
\begin{aligned}
\Omega_b&=\{(E,J):E>0,\ E\ge|J|,\
 \sqrt{E+J}+\sqrt{E-J}\le2\sqrt b\},\\
D&=\kappa a,\qquad C=\beta a,\qquad
0<\kappa<\beta,\qquad
X=\Omega_C\setminus\Omega_D .
\end{aligned}
\tag{1}
$$

Let \(\eta\) be a Hilbert seed supported in \(\Omega_C\), with the ordinary-measure regularity needed for its threshold. Suppose

$$
t(\eta\,d\omega)=0,\qquad
(P_C\eta)|_{\Omega_D}=0,\qquad
y:=(P_C\eta)|_X\ge0.
\tag{2}
$$

The direct seed is included in \(P_C\eta=\eta+R\eta\). Its energy is

$$
Q(\eta)=\langle\eta,P_C\eta\rangle.
\tag{3}
$$

Fix a scaled physical point \((\lambda,\xi)\) strictly between the shaped boundaries:

$$
\kappa<
\frac{\lambda+\sqrt{\lambda^2-\xi^2}}2
<\beta,
\qquad
\lambda\ge|\xi|.
\tag{4}
$$

Let \(A_a\) be a physical energy cell of fixed positive length on the integer row \(J_a=\xi a+O(1)\), centered at energy \(\lambda a+O(1)\). At a spin edge, take the cell a fixed distance above the edge. Define its added ordinary mass by

$$
m_a=\int_{A_a}y\,d\omega.
\tag{5}
$$

The theorem is

$$
\boxed{
m_a\le
\operatorname{poly}(a)
\exp\!\left[
-4\pi a\sqrt{\beta^2-\beta\lambda+\xi^2/4}
\right]\sqrt{Q(\eta)}.
}
\tag{6}
$$

Constants may depend on the fixed scaled point and the cell length. The same conclusion holds for cells approaching the inner boundary by \(O(1)\), provided they remain in \(X\). It is uniform on fixed compact subsets separated from the outer shaped boundary.

## The sign of the real unit-origin test

For \(n=32\), \(\Lambda=4\pi b\), and \(0\le E<b\), the accepted exact test is

$$
U_b(E)=
\frac{
t^{n/2}I_n(\Lambda\sqrt t)
-t^{-(n+1)/2}I_{n+1}(\Lambda\sqrt t)
}{I_n(\Lambda)-I_{n+1}(\Lambda)},
\qquad t=1-E/b.
\tag{7}
$$

Its continuous value is used at \(E=b\). It satisfies \(U_b(0)=1\), is Hankel-odd, and has the accepted oscillatory Bessel formula for \(E>b\).

For each fixed \(r\in(0,1)\), and all sufficiently large \(b\),

$$
\boxed{U_b(E)<0\qquad(rb\le E\le b).}
\tag{8}
$$

Here the origin value does not determine the sign on a macroscopic interval. To prove (8), set \(z=\Lambda\sqrt t\) and
\(R_n(z)=I_{n+1}(z)/I_n(z)\). The positive power series for \(I_n\) and Jensen's inequality give

$$
R_n(z)\ge
\frac{z}{\sqrt{z^2+(n+1)^2}+n+1}
\ge\frac{z}{z+2(n+1)}.
\tag{9}
$$

For completeness, normalize the series weights proportional to
\((z^2/4)^k/[k!(k+n)!]\). Their mean satisfies
\(\mathbb E k=zR_n(z)/2\), while
\(R_n(z)=(z/2)\mathbb E[(k+n+1)^{-1}]\).
Jensen gives the quadratic inequality
\(zR_n^2+2(n+1)R_n-z\ge0\), which is (9).

On \(0<t\le1-r\), the lower bound in (9) exceeds \(\sqrt t\) once

$$
\Lambda(1-\sqrt{1-r})>2(n+1).
\tag{10}
$$

Since \(t^{n+1/2}\le\sqrt t\), the numerator in (7) is negative. Its limiting value at \(t=0\) is also negative. This proves the sign uniformly to the turning point.

On a fixed compact subset of \(0<E/b<1\), the positive factor in this difference is separated from zero. The fixed-order modified Bessel asymptotic and the accepted denominator normalization imply

$$
-U_b(E)
\asymp\operatorname{poly}(b)\,
\exp\!\left[4\pi\sqrt{b(b-E)}-4\pi b\right],
\tag{11}
$$

where the notation means two-sided bounds with possibly different fixed polynomial powers. Shifting \(E\) or \(b\) by a bounded amount changes only such factors. For \(E\ge b\), the turning-point and oscillatory bounds instead give

$$
|U_b(E)|\le
\operatorname{poly}(b)e^{-4\pi b}
\begin{cases}
1,&b\le E\le2b,\\
(E/b)^{-n/2-3/4},&E\ge2b.
\end{cases}
\tag{12}
$$

## A tilted threshold test

For fixed real \(\theta\), put

$$
E_{\pm\theta}=E\cosh\theta\pm J\sinh\theta,
\qquad
b_\theta=\frac C{\cosh\theta},
\qquad
V_\theta(E,J)=
\frac{U_{b_\theta}(E_\theta)+U_{b_\theta}(E_{-\theta})}{2}.
\tag{13}
$$

The parity-even thermal identity and the normalized odd-Laguerre approximation to \(U_b\) give, for every admitted compact completion,

$$
\int_{\rm positive}V_\theta\,d\mathscr C[\eta\,d\omega]
+t(\eta\,d\omega)=0.
\tag{14}
$$

The normalization at the scalar threshold remains one. This follows by first applying the independent-temperature crossing identity to every odd-Laguerre approximant, then averaging \(\theta\) and \(-\theta\). For fixed \(\theta\), \(E_{\pm\theta}\) is bounded above and below by positive constant multiples of \(E\), so the same scalar-origin and polynomial-tail estimates justify the limit. No parity assumption on the seed is needed.

The shaped geometry is exactly compatible with this test. With
\(u=\sqrt{E+J}\), \(v=\sqrt{E-J}\), weighted Cauchy–Schwarz gives

$$
E_{\pm\theta}
=\frac{e^{\pm\theta}u^2+e^{\mp\theta}v^2}{2}
\ge\frac{(u+v)^2}{4\cosh\theta}.
\tag{15}
$$

Consequently

$$
\begin{aligned}
(E,J)\notin\Omega_C
&\Longrightarrow E_{\pm\theta}\ge b_\theta,\\
(E,J)\in X
&\Longrightarrow E_{\pm\theta}\ge
\frac D{\cosh\theta}
=\frac DC\,b_\theta.
\end{aligned}
\tag{16}
$$

By (8), any positive part of \(V_\theta\) on \(X\) comes only from the small oscillatory portions in (12). Since \(X\) has polynomial reference mass,

$$
\|(V_\theta)_+\|_{L^2(X,d\omega)}
\le\operatorname{poly}_\theta(C)e^{-4\pi b_\theta}.
\tag{17}
$$

This estimate does not assert that \(V_\theta\) has one sign on the entire annulus.

## Pairing with the complete response

The polynomial band norm and positivity give

$$
\|P_C\eta\|_{L^2(\Omega_C)}
\le\operatorname{poly}(C)\sqrt{Q(\eta)}.
\tag{18}
$$

The full response equals \(R\eta\) outside \(\Omega_C\). The same dyadic-shell argument as for the real unit-origin test, using (12), (15), and the polynomial exterior observation estimate, gives

$$
\left|
\int_{\Omega_C^c}V_\theta R\eta\,d\omega
\right|
\le\operatorname{poly}_\theta(C)e^{-4\pi b_\theta}
\sqrt{Q(\eta)}.
\tag{19}
$$

The finite first shell has cutoff \(O_\theta(C)\); on later shells \(E_{\pm\theta}\asymp_\theta E\), and \(n=32\) makes the series summable. All integer rows and their edge measures are included.

Equations (2) and (14) now imply the exact signed relation

$$
\int_X(V_\theta)_-y\,d\omega
=
\int_X(V_\theta)_+y\,d\omega
+\int_{\Omega_C^c}V_\theta R\eta\,d\omega.
\tag{20}
$$

Use \(y\ge0\), (17)–(19), and Cauchy–Schwarz on the first term. This yields

$$
\boxed{
\int_X(V_\theta)_-y\,d\omega
\le\operatorname{poly}_\theta(C)e^{-4\pi b_\theta}
\sqrt{Q(\eta)}.
}
\tag{21}
$$

The negative contribution from a cold cell therefore cannot be cancelled by increasing the numerator elsewhere in the cold region. The only positive test budget on the annulus is exponentially small.

## Optimization over the tilt

Suppose \(E_\theta<b_\theta\) at the chosen cell, with a fixed scaled margin. Its first term in (13) then has the negative size in (11); the other term is either negative or has the smaller bound (12). Thus (21) gives

$$
m_a\le\operatorname{poly}_\theta(a)
\exp\!\left[-4\pi\sqrt{b_\theta(b_\theta-E_\theta)}\right]
\sqrt{Q(\eta)}.
\tag{22}
$$

On the macroscopic point, set \(t=\tanh\theta\). The squared exponent divided by \(16\pi^2a^2\) is

$$
\frac{b_\theta(b_\theta-E_\theta)}{a^2}
=\beta^2-\beta\lambda-\beta^2t^2-\beta\xi t+O(a^{-1}).
\tag{23}
$$

Its maximum is attained at

$$
t=-\frac{\xi}{2\beta},
\qquad
\max_t\bigl(\beta^2-\beta\lambda-\beta^2t^2-\beta\xi t\bigr)
=\beta^2-\beta\lambda+\frac{\xi^2}{4}.
\tag{24}
$$

The shaped interior condition in (4) makes this maximum strictly positive and ensures \(|\xi|<2\beta\), so the maximizing tilt is finite. The fixed parity average covers either sign of \(\xi\). Substitution proves (6).

## Consequence for an actual deficit

Suppose a repair is required to raise a preexisting numerator to a floor and does so monotonically on \(X\). If its actual negative deficit has ordinary mass \(d_a\) on \(A_a\), then \(m_a\ge d_a\), so

$$
\liminf_{a\to\infty}\frac1a\log\sqrt{Q(\eta)}
\ge
\liminf_{a\to\infty}\frac1a\log d_a
+4\pi\sqrt{\beta^2-\beta\lambda+\xi^2/4}.
\tag{25}
$$

This remains useful when a lower mass rate is known only along a subsequence, with the corresponding subsequential statement.

For a canonical-order deficit times \(e^{-\delta a+o(a)}\), the physical cell entropy is

$$
S(\lambda,\xi)=
2\pi\bigl(\sqrt{\lambda+\xi}+\sqrt{\lambda-\xi}\bigr),
\tag{26}
$$

and (25) has lower rate
\(S(\lambda,\xi)-\delta+
4\pi\sqrt{\beta^2-\beta\lambda+\xi^2/4}\).
At the scalar inner boundary \(\lambda=\kappa=.15\), \(\beta=.36\),

$$
\begin{aligned}
S(\kappa,0)+4\pi\sqrt{\beta(\beta-\kappa)}
&=8.32211508423\ldots,\\
4\pi\sqrt\beta&=7.53982236861\ldots .
\end{aligned}
\tag{27}
$$

Therefore any monotone annulus repair with a strict complete-energy margin below the exterior reserve cap requires

$$
\delta>
4\pi\left[
\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}-\sqrt\beta
\right]
=.78229271562\ldots .
\tag{28}
$$

The earlier sufficient bound involving the Schur coercivity and sign-balance factor cannot remove this actual response cost. The deficit premise for the intrinsic and compact minimum initializers is now supplied by the later actual negative-collar and signed-repair theorems linked above. The pointwise-cell statement here remains useful for other initializers with separately established deficits.

The least-energy obstacle problem permits reductions where the original numerator already lies above the floor. Such signed changes contribute both signs in (20) and can use the existing positive mass to pay the cold test budget. They are not ruled out by (6). The new conclusion is a sharp propagation lower bound for the specific monotone repair mechanism, with its dependence on energy and spin derived from the real threshold test.
