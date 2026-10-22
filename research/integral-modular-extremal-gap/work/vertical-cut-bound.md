# A vertical-transform bound for the actual turning cut

The actual all-spin leading MWK turning cut, including its endpoint distributions and every fixed genuine scale jet, has normalized exponential rate below \(8.19\). The proof retains the actual degree-\(m\) denominator and numerator, the growing turning power, the exact Legendre kernel, the finite physical cut endpoint, and the complete integer-spin density. It uses a uniform inverse Laplace estimate on a vertical line, with the whole frequency tail included.

This is an upper bound above the required cap \(2.4\pi=7.539822\ldots\). It neither certifies that cap nor proves an obstruction for the signed source. The signed nonleading MWK cut already has rate below \(7.17\), so the same \(8.19\) upper bound applies to the complete nonscalar turning-cut term. The selected scalar atom and the scalar row retain their separate ledger entries.

The [entry](../ENTRY.md) was read in full. The exact source is [specified-shifted-source.md](specified-shifted-source.md), the endpoint-complete transform is [turning-cut-distribution.md](turning-cut-distribution.md), and the actual denominator potential is [turning-cut-spin-transform.md](turning-cut-spin-transform.md). The positive numerator identity needed below is established in [paired-pade-contour.md](paired-pade-contour.md). No source or denominator is changed.

## Exact frozen family and normalization

Use

$$
\begin{gathered}
\beta=9/25,\quad \kappa=3/20,\quad d=1/40,\quad
p_0=21/5,\quad \lambda=.227,\quad \nu=.2272,\\
B=\beta a,\quad \Lambda=4\pi B,\quad
\chi=4\pi^2B=c_0a,\quad c_0=4\pi^2\beta,\\
m=\lfloor\lambda a\rfloor,\quad K=\lfloor .0001a\rfloor,
\quad N=m+k_a+2K+208,\\
\epsilon_0a<E\le\kappa a,\quad \epsilon_0=.001,
\quad \xi=\xi(E)=(E/a-.255)/d\le-p_0.
\end{gathered}
\tag{1}
$$

For a real row parameter \(0\le r\le5/8\), write \(Q_r=Q_{r,a}\) and \(A_r=A_{r,a}\). Put

$$
D_a=[(\beta-\kappa)a]^K=(.21a)^K,
\qquad K_0(E)=|\mathcal K_N(p_0,\xi(E))|.
\tag{2}
$$

Choose one smooth cutoff \(\vartheta_a(t)\), equal to one for \(0\le t\le .09a\), supported in \(0\le t\le .10a\), and obtained by scaling a fixed smooth function. This is inside the coefficient disk \(|t|<B/2=.18a\). Define

$$
f_X(t)=\mathbf1_{t\ge0}\vartheta_a(t)t^KF_X(t),
\qquad X\in\{Q,A\},
\tag{3}
$$

where \(F_Q,F_A\) are the exact analytic functions in (26) of the cut-distribution note. All physical cuts satisfy \(\delta\le a/64<.09a\), so this extension leaves their values unchanged.

Normalize the exact positive Legendre measure by its mass:

$$
d\mathbb P_E(\ell)=\frac{d\eta_{B,N,-\xi(E)}(\ell)}{K_0(E)},
\qquad \sigma=\frac{\ell}{ad}.
\tag{4}
$$

The frozen-real-\(r\) family \(\mathcal H_{r,a}(\Delta;E)\) from (40a) of that note then has the exact transform

$$
\begin{aligned}
\widehat{\mathcal H}_{r,a}(s;E)
=K_0(E)\,\mathbb E_E\Bigg[&
\widehat f_Q(s)\,
Q_r\!\left(p_0-\frac{\partial_S}{ad}\right)
\widehat{\mathcal M}_B(S)\\
&+\widehat f_A(s)\,
A_r\!\left(p_0-\frac{\partial_S}{ad}\right)
\widehat{\mathcal M}_B(S)
\Bigg]_{S=s+\sigma}.
\end{aligned}
\tag{5}
$$

The derivatives act only on the displayed target transform. In particular, they do not act on the base transform. The causal distribution \(\mathcal M_B\) includes all endpoint delta derivatives. Its transform is \(e^{-\chi/S}\) times a fixed Laurent polynomial, with powers between \(-34\) and \(33\), whose coefficients are bounded by a fixed power of \(a\) times \(e^{-\Lambda}\).

There is no cutoff in \(u\) in (5). At each fixed \(a\), multiplication by the actual polynomials gives a causal distribution of polynomial growth, and the Legendre factor decays on the positive real \(u\)-axis. Thus its transform exists for \(\Re s>0\). The finite base extension is retained exactly. The physical value is recovered only after inversion, by

$$
\mathscr C_{B,\delta}(E)
=-\frac{(-1)^N\Pi_B(E-\delta)}{ad\,P_\delta(E)}
\mathcal H_{\delta/(ad),a}(\delta;E).
\tag{6}
$$

No complex continuation of the row parameter is used.

## Gaussian estimate for a growing polynomial operator

Let \(P\) be a degree-\(m\) polynomial with all roots \(\zeta_i>p_0\). Its leading coefficient need not be one. Fix an integer Laurent power \(n\). Choose a positive integer \(h\) with \(k=n+h\ge0\). The exact Gaussian representation is

$$
s^{-h}e^{-\chi/s}
=\pi^{-h}\int_{\mathbb R^{2h}}
e^{-s|y|^2+2i\sqrt\chi\,y_1}\,dy,
\qquad \Re s>0.
\tag{7}
$$

Write \(s=R e^{i\theta}\), \(|\theta|<\pi/2\). Complete the square, shift the first contour by \(i\sqrt\chi/s\), and rotate all Gaussian coordinates by \(-\theta/2\). These are finite-degree entire Gaussian integrals. For each fixed \(a\), the deformation is justified by Gaussian decay on the intervening rays. The resulting real-coordinate polynomial argument is

$$
z(x)=p_0+\frac{e^{-i\theta}}{ad}
\left[(x_1+iB_s)^2+\sum_{j>1}x_j^2\right],
\qquad B_s=\frac{\sqrt\chi}{R}e^{-i\theta/2}.
\tag{8}
$$

Define

$$
A_0=\frac{\chi}{adR^2},\quad z_*=p_0-A_0,\quad
T=\sum_i\frac1{\zeta_i-z_*},\quad \Gamma=T/(ad).
\tag{9}
$$

For \(X=|x|^2\), the triangle inequality gives

$$
\begin{aligned}
|\zeta_i-z(x)|
&\le\zeta_i-p_0+
\frac{X+|B_s|^2-2\Im(B_s)x_1}{ad}\\
&=(\zeta_i-z_*)+
\frac{X-2\Im(B_s)x_1}{ad}.
\end{aligned}
\tag{10}
$$

The right side is positive: before the final rearrangement it is \(\zeta_i-p_0\) plus a sum of squares. Thus \(\log(1+t)\le t\), including negative \(t>-1\), yields

$$
|P(z(x))|
\le |P(z_*)|
\exp\{\Gamma[X-2\Im(B_s)x_1]\}.
\tag{11}
$$

For \(P^{(j)}\), use its sum over deleted root factors. Each remaining product satisfies (11) with its own trace \(\Gamma_{\rm sub}\le\Gamma\). After Gaussian integration, both \((R-\Gamma_{\rm sub})^{-h}\) and \(\exp[\Gamma_{\rm sub}^2(\Im B_s)^2/(R-\Gamma_{\rm sub})]\) increase with that nonnegative trace. The sum of its virtual-value coefficients is at most \(|P(z_*)|T^j\). These integrated bounds avoid a constant raised to the growing degree. One must keep the individual trace until integration: the linear expression in the exponent of (11) need not be positive pointwise.

The fixed Leibniz expansion of
\(P(p_0-\partial_s/(ad))[s^k(s^{-h}e^{-\chi/s})]\), followed by Gaussian integration, proves the finite-degree inequality

$$
\boxed{
\begin{aligned}
\left|P\!\left(p_0-\frac{\partial_s}{ad}\right)
[s^ne^{-\chi/s}]\right|
\le{}& e^{-\chi\Re(1/s)}|P(z_*)|
\frac{(R+\Gamma)^k}{(R-\Gamma)^h}\\
&\times\exp\!\left[
\frac{\chi\Gamma^2\sin^2(\theta/2)}
{R^2(R-\Gamma)}\right],
\qquad \Gamma<R.
\end{aligned}}
\tag{12}
$$

For a real positive \(s\), the last exponential is exactly one. On a vertical line, it is a controlled additional cost. The dimensions \(2h\), the Leibniz order \(k\), and all powers outside the last exponential are fixed independently of \(m\).

The actual numerator has the positive formula

$$
\frac{A_r(z)}{Q_r(z)}
=h_{m,r}+\sum_{i=1}^m\frac{w_{i,r}}{\zeta_{i,r}-z},
\qquad h_{m,r},w_{i,r}>0.
\tag{13}
$$

Its roots lie to the right of the corresponding denominator roots. Hence its \(\Gamma\) is at most the denominator's \(\Gamma\). Also, uniformly for \(1<z\le p_0\),

$$
0<\frac{A_r(z)}{Q_r(z)}\le F_a(p_0)\le\operatorname{poly}(a).
\tag{14}
$$

Therefore (12) applies to both actual blocks in (5), with the same denominator virtual value and only a polynomial loss for the numerator.

## Uniform compact-frequency reserve

Fix the vertical line and the auxiliary split point

$$
\Re s=q=30,\qquad M=1000.
\tag{15}
$$

For \(S=s+\sigma\), \(\sigma\ge0\), and \(|S|\le M\), the actual off-support denominator potential gives

$$
\begin{aligned}
\frac{\Gamma_Q}{|S|}
&\le\frac{\lambda}
{\sqrt{c_0d}\sqrt{p_0-1}}+o(1)\\
&=0.212887\ldots+o(1)<\eta:=.22.
\end{aligned}
\tag{16}
$$

This follows by differentiating the actual denominator potential at \(z_*=p_0-\chi/(ad|S|^2)\). The virtual point stays a fixed positive distance from the spectral edge on this compact \(S\)-set. More explicitly, with \(b=p_0+r\), its derivative is

$$
\frac{\Gamma_Q}{|S|}
=\frac{\lambda}{d|S|\sqrt{r+A_0}}
\int_{-1}^1
\frac{d\tau_b(y)}{\sqrt{r+A_0}+\sqrt{b-y}}+o(1).
\tag{17}
$$

The inequality in (16) uses \(r+A_0\ge c_0/(d|S|^2)\) and \(b-y\ge p_0-1\). All errors are uniform in real \(r\), retained \(E\), and this compact set.

For \(\Re S\ge q\),

$$
\frac{\sin^2(\arg S/2)}{|S|}
\le\frac1{8q}.
\tag{18}
$$

Consequently the last exponential in (12) costs at most

$$
\exp(c_Va),\qquad
c_V=\frac{c_0\eta^2}{8q(1-\eta)}
=0.0036745296\ldots .
\tag{19}
$$

The actual virtual denominator has a strict source-normalized gain. Put

$$
h_0=\frac{c_0}{dq^2}=0.6316546816\ldots,
\qquad
R_Q=
\frac{\sqrt{5/8+h_0}+\sqrt{233/40}}
{\sqrt{42/5}+\sqrt{233/40}},
\qquad c_Q=-2\lambda\log R_Q.
\tag{20}
$$

The potential formula, including its established uniform edge limit, gives

$$
\boxed{
\left|\frac{Q_r(p_0-\chi/(ad|S|^2))}{Q_r(\xi)}\right|
\le\exp[-c_Qa+o(a)],
\qquad c_Q=0.1849378982\ldots .
}
\tag{21}
$$

Indeed, the integrand ratio in the potential is
\((\sqrt{r+A_0}+\sqrt{b-y})/(\sqrt{b-\xi}+\sqrt{b-y})\). It increases with its common square-root term and with its numerator's first term. Use \(r\le5/8\), \(A_0\le h_0\), \(b-y\le233/40\), and \(b-\xi\ge42/5\). This gives precisely \(R_Q<1\), rather than a separate norm estimate for each polynomial coefficient.

The exact Legendre probability satisfies, for every fixed \(h<p_0-1\),

$$
\mathbb E_E[e^{h\ell}]
=\frac{|\mathcal K_N(p_0-h,\xi)|}{K_0(E)},
\qquad
\frac1a\log\mathbb E_E[e^{h\ell}]
=\nu[\operatorname{arcosh}p_0-
\operatorname{arcosh}(p_0-h)]+o(1).
\tag{22}
$$

The error is uniform in retained \(E\). Fixed moments of \(\sigma=\ell/(ad)\), including after any fixed such tilt, are bounded by a fixed power of \(a\). This follows either from the positive Legendre integral or from fixed derivatives of (22) before taking the limit.

For \(s=q+i\omega\),

$$
\Re\left(\frac1s-\frac1{s+\sigma}\right)
\le\frac{\sigma}{q^2}.
\tag{23}
$$

Thus the exact Legendre average of the remaining \(I/J\) exponential costs at most \(\mathbb E_E[e^{h_0\ell}]\), with rate

$$
c_L=\nu[\operatorname{arcosh}p_0-
\operatorname{arcosh}(p_0-h_0)]
=0.0383372248\ldots .
\tag{24}
$$

Combining these terms leaves the positive reserve

$$
\boxed{
c_*=c_Q-c_L-c_V
=0.1429261437\ldots>.142.
}
\tag{25}
$$

The Legendre factor has been averaged exactly. Treating it as a rate-zero multiplier would lose the term \(c_L\).

## Base transform with the actual turning power

On \(|t|\le .10a\), the fixed determinant denominator is uniformly separated from zero. The exact fixed-order Bessel expressions for \(F_Q,F_A\) give

$$
|F_X(t)|
\le\operatorname{poly}(a)e^\Lambda
\exp[2\sqrt\chi\,|\Re\sqrt t|],
\qquad X\in\{Q,A\}.
\tag{26}
$$

Their apparent square roots combine to analytic functions at zero. For example, the normalized integer-order \(I\)-integral bounds \(I_n(z)/z^n\) by a fixed constant times \(e^{|\Re z|}\). The extra coefficient powers have fixed degree. Also

$$
\frac{|t|^K}{D_a}\le1
\qquad (|t|\le .10a).
\tag{27}
$$

This retains the growing turning power; it does not replace \(K\) by a fixed order.

Write \(s=R e^{i\theta}\). In the analytic integral from \(0\) to \(.09a\), rotate the radial segment to \(t=e^{-2i\theta}v\), and retain the connecting circle arc. On that segment,

$$
\Re[-st+2\sqrt{\chi t}]
=\cos\theta[-Rv+2\sqrt{\chi v}]
\le\chi\Re(1/s).
\tag{28}
$$

On the connecting arc \(|t|=.09a\), its angles lie between \(-2\theta\) and zero, so \(\Re(st)\ge q(.09a)\). The smooth real tail from \(.09a\) to \(.10a\) obeys the same bound because its real phase is decreasing there. Their action is at most

$$
a[-.09q+4\pi\sqrt{.09\beta}]
=-0.438053289\ldots a.
\tag{29}
$$

The entire deformed contour stays in the zero-free coefficient disk. Equations (26)–(29), including the arc and the real cutoff tail, prove the uniform vertical bound

$$
\boxed{
\frac{|\widehat f_X(q+i\omega)|}{D_a}
\le\operatorname{poly}(a)e^\Lambda
e^{\chi\Re[1/(q+i\omega)]},
\qquad \omega\in\mathbb R.
}
\tag{30}
$$

The exponentially small arc and real-tail terms are absorbed because the last displayed exponential is at least one. No future part of the chosen finite transform is discarded.

Together with (12)–(25), this bounds the portion of (5) with \(|S|\le M\) by its normalization times \(e^{-c_*a+o(a)}\), up to a fixed polynomial in frequency.

## Complete large-frequency and large-tilt tail

For \(F_n(S)=S^ne^{-\chi/S}\), Cauchy's derivative estimate on the circle of radius \(|S|/2\) gives

$$
|F_n^{(j)}(S)|
\le j!\left(\frac2{|S|}\right)^j
C_n|S|^n e^{2\chi/|S|}.
\tag{31}
$$

The root coefficients of \(Q_r\) at \(p_0\) have alternating signs. Applying (31) termwise and using \(j!\le m^j\) gives

$$
\boxed{
\left|Q_r\!\left(p_0-\frac{\partial_S}{ad}\right)F_n(S)\right|
\le C_n|S|^n e^{2\chi/|S|}
\left|Q_r\!\left(p_0-\frac{2m}{ad|S|}\right)\right|.
}
\tag{32}
$$

The numerator satisfies the same bound with a polynomial prefactor, by (13)–(14). Since \(|S|\ge q\), its virtual point is always greater than \(1\). In particular, its denominator virtual value is at most \(|Q_r(\xi)|\), exactly, even before an asymptotic estimate is applied.

First suppose \(|s|\ge M/2\). Since \(\sigma\ge0\), also \(|S|\ge|s|\). Set

$$
R_T=
\frac{\sqrt{5/8+4\lambda/(dM)}+\sqrt{233/40}}
{\sqrt{42/5}+\sqrt{233/40}},
\qquad c_T=-2\lambda\log R_T.
\tag{33}
$$

Uniform edge potential control gives the normalized bound \(e^{-c_Ta+o(a)}\) for the virtual denominator in (32), uniformly even as \(|S|\to\infty\). Using (30), the total exponential rate on this whole frequency region is at most

$$
-c_T+\frac{4c_0}{M}+\frac{4c_0q}{M^2}
=-0.167746823\ldots<-.16.
\tag{34}
$$

The fixed powers of \(|S|\) are integrable against the exact Legendre measure using its fixed moments, leaving only a fixed polynomial in \(1+|\omega|\).

Next suppose \(|s|<M/2\) and \(|S|>M\). Then \(\sigma>M/2\). Tilt the exact Legendre measure from \(p_0\) to \(p_1=2\). Its tail, with any fixed polynomial moment included, has rate at most

$$
\nu[\operatorname{arcosh}p_0-\operatorname{arcosh}2]
-(p_0-2)dM/2.
\tag{35}
$$

Indeed, under that tilt the tail indicator supplies the factor \(e^{-(p_0-2)adM/2}\), and the remaining tilted fixed moments have only polynomial cost. The base transform contributes at most \(c_0/q\), while (32) contributes at most \(2c_0/M\); the virtual denominator ratio is at most one. The sum of these rates is less than \(-20\). This accounts for every large \(\sigma\) value omitted from the compact-frequency region.

Consequently there is a fixed integer \(b\), independent of \(a,r,E\), such that

$$
\boxed{
\frac{|\widehat{\mathcal H}_{r,a}(q+i\omega;E)|}
{D_a|Q_r(\xi)|K_0(E)}
\le \operatorname{poly}(a)
e^{-c_*a+o(a)}(1+|\omega|)^b,
\qquad \omega\in\mathbb R.
}
\tag{36}
$$

Every region of the vertical line and every value of the positive Legendre variable has been retained. The error in (36) is uniform in the complete real row interval and retained energy range.

## Inversion including the whole frequency tail

The polynomial frequency bound (36) alone is insufficient for pointwise inversion. The finite base extension provides the needed independent decay estimate.

For every fixed integer \(L\), the functions \(f_X\) vanish at zero to order at least \(K+35\), and their smooth cutoff vanishes at the other endpoint. For sufficiently large \(a\), \(L\) integrations by parts have no boundary term. Fixed derivatives of \(t^K/D_a\), the rational coefficients, and the fixed-order Bessel expressions have only polynomial losses in \(a\). The real Laplace maximum is \(\chi/q\). Hence

$$
\frac{|\widehat f_X(q+i\omega)|}{D_a}
\le \operatorname{poly}_L(a)e^{\Lambda+\chi/q}
(1+|\omega|)^{-L}.
\tag{37}
$$

Using the global estimate (32) and the exact fixed Legendre moments gives, with the same normalization as (36),

$$
\frac{|\widehat{\mathcal H}_{r,a}(q+i\omega;E)|}
{D_a|Q_r(\xi)|K_0(E)}
\le\operatorname{poly}_L(a)e^{Ca}
(1+|\omega|)^{b-L},
\qquad C=3c_0/q.
\tag{38}
$$

An increase of the fixed polynomial powers or of \(C\) would not affect the argument. The essential facts are that \(C\) is finite and independent of \(L\), while \(L\) can be any fixed integer.

For completeness, combine the two bounds over the entire line. Fix \(\gamma<c_*\), choose \(\gamma_1\) strictly between them, and choose \(\varepsilon>0\) so small that
\(-\gamma_1+(b+1)\varepsilon<-\gamma\). Integrating (36) over \(|\omega|\le e^{\varepsilon a}\) has that exponent. Choose a fixed \(L>b+1\) large enough that
\(C-(L-b-1)\varepsilon<-\gamma\). Integrating (38) over the complete complementary region then has exponent below \(-\gamma\) as well. Thus

$$
\limsup_{a\to\infty}\frac1a\log
\int_{\mathbb R}
\frac{|\widehat{\mathcal H}_{r,a}(q+i\omega;E)|}
{D_a|Q_r(\xi)|K_0(E)}\,d\omega
\le-\gamma,
\tag{39}
$$

uniformly in \(r,E\). This is a bound on the full Fourier integral, not a frequency truncation asserted to be negligible without an estimate.

The causal convolution is continuous once \(K\) exceeds its fixed distributional endpoint order. Ordinary vertical inversion therefore yields, choosing \(\gamma=.135\),

$$
\boxed{
|\mathcal H_{r,a}(\Delta;E)|
\le D_a|Q_r(\xi)|K_0(E)
\exp[q\Delta-.135a+o(a)]
}
\tag{40}
$$

uniformly for real \(r\in[0,5/8]\), retained \(E\), and physical \(0\le\Delta\le a/64\).

All fixed genuine scale jets satisfy the same exponential estimate. Differentiating the exact moving-cut formula introduces only finitely many additional Laurent powers, fixed derivatives of \(Q_r,A_r\), fixed moments of \(\ell\), and fixed powers of the inversion variable. The base turning zero removes the moving upper-endpoint terms for sufficiently large \(K\). The target endpoint distributions are differentiated as part of the exact formula. Root deletion in (11) preserves the Gaussian bound, and increasing the arbitrary fixed \(L\) in (37) absorbs every additional frequency power. No derivative of a complex row family is required.

## Physical diagonal and the full integer-spin integral

For the actual nonscalar denominator,

$$
|P_\delta(E)|
=(B+\delta-E)^K|Q_{\delta/(ad)}(\xi(E))|
\ge D_a|Q_{\delta/(ad)}(\xi(E))|.
\tag{41}
$$

Insert (40) into the exact diagonal identity (6). For every fixed genuine jet order \(j\), this gives

$$
|\mathscr C_{j,a}(E,\delta_J)|
\le\operatorname{poly}_j(a)
\Pi_B(E-\delta_J)K_0(E)
e^{30\delta_J-.135a+o(a)}.
\tag{42}
$$

The [translated stability estimate](translated-pade-stability.md) supplies the full physical-shift bounds

$$
\begin{gathered}
\Pi_B(E-\delta_J)\le C\Pi_B(E)e^{8.227\delta_J},\\
\rho^{(1)}_{a,J}(ax)
\le C\rho^{(1)}_{a,0}(ax)e^{-q_x\delta_J},
\qquad q_x=\frac{2\pi\beta}{x^{3/2}}
\ge q_\kappa=38.935475\ldots .
\end{gathered}
\tag{43}
$$

These bounds retain the exact leading density and its null factors through the spin edge. Since \(30+8.227<q_\kappa\), integer Gaussian summation gives

$$
\sum_{0<|J|\le E}
e^{(30+8.227)\delta_J}\rho^{(1)}_{a,J}(E)
\le C\sqrt a\,\rho^{(1)}_{a,0}(E).
\tag{44}
$$

No Poisson alias or continuum approximation is used in this final estimate.

After the prescribed normalization \(e^\Lambda\), the remaining unshifted energy action is

$$
\begin{aligned}
R(x)&=4\pi[\sqrt x+\sqrt{\beta(\beta-x)}]
+\nu[g(x)-g(\kappa)],\\
g(x)&=\operatorname{arcosh}\frac{.255-x}{d}.
\end{aligned}
\tag{45}
$$

On \(\epsilon_0\le x\le\kappa\), it is increasing. Its derivative is bounded below by its endpoint derivative, which exceeds \(5.7\). Thus

$$
\max R(x)=R(\kappa)
=4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}]
=8.3221150842\ldots .
\tag{46}
$$

The finite energy interval, the remaining prefactors, and every fixed jet contribute only powers of \(a\). Consequently the actual leading all-spin cut satisfies

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log|\mathfrak C^{(1)}_{j,a}|
\le R(\kappa)-.135
=8.1871150842\ldots<8.19.
}
\tag{47}
$$

The signed nonleading cut has rate below \(7.17\) by the spin-transform note. Therefore (47) also bounds the complete nonscalar cut. The argument is a genuine uniform estimate for the specified source and the entire inverse transform. Its remaining deficit is quantitative: the resulting bound is above the source cap. The paired whole-error identity may retain additional cancellation, but no such improvement is asserted here.
