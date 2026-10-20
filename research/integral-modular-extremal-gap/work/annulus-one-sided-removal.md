# Energy cost of one-sided annulus removal

A signed annulus repair that fills a lower deficit by removing existing positive density only above it can still pay the full shaped propagation exponent. Two actual Bessel windows prove this without replacing the complete response by a coefficient envelope. The positive and negative parts of this repair contribute with the same sign to a suitable linear combination of the windows.

If a nonexponentially small fraction of the demand stays a nonexponentially small physical distance below the removal region, the square-root energy has the same leading lower bound as for a monotone repair. Even if the two regions touch, a local upper bound on removable density gives a quantitative lower bound. At \(\kappa=.15,\ \beta=.36\), a demand of canonical size has cost rate at least \(8.32211508423\ldots\), exceeding the remote canonical reserve rate \(7.53982236861\ldots\). Thus the favorable single-window reservoir at \(x_*=.26470588\ldots\) does not by itself make this class of signed repair cheap.

This is a restriction on a class of repairs with one sign change in energy. Additional positive response above the removal region, changes on the higher-energy part of the shaped annulus, or a more general alternating response are outside the result. No larger integral primary gap is established.

The [entry](../ENTRY.md) was reread in full. The inputs are the exact normalized Bessel window in [monotone annulus cost](annulus-monotone-cost.md), the enlarged-cutoff exterior estimate in [annulus threshold budget](annulus-threshold-budget.md), and the complete-response energy and threshold convention in [positive annulus completion](annulus-positive-completion.md). The local canonical cap uses the leading density and full remainder estimate in [quantitative lower bound](quantitative-lower.md). The deductions below await independent review.

## Actual correction and removal class

Write

$$
D=\kappa a,\qquad C=\beta a,\qquad
0<\kappa<\beta,\qquad
X=\Omega_C\setminus\Omega_D.
\tag{1}
$$

Let \(\eta\) be an admitted Hilbert seed supported in \(\Omega_C\). Impose its actual threshold and complete interior response:

$$
t(\eta\,d\omega)=0,\qquad
(P_C\eta)|_{\Omega_D}=0,\qquad
Q(\eta)=\langle\eta,P_C\eta\rangle,\qquad
F_a=\sqrt{Q(\eta)}.
\tag{2}
$$

In particular, the direct seed is included in \(P_C\eta=\eta+R\eta\). On \(X\), suppose its complete signed response has the form

$$
(P_C\eta)\,d\omega=\mu_a-\nu_a,
\qquad \mu_a,\nu_a\ge0.
\tag{3}
$$

Choose an interface \(g_a=\kappa a+O(1)\). Assume that, for a fixed \(K\),

$$
\begin{aligned}
\operatorname{supp}\mu_a
&\subset X\cap\{\kappa a\le E\le g_a\},
&g_a-\kappa a&\le K,\\
\operatorname{supp}\nu_a
&\subset X\cap\{g_a\le E\le C\}.
\end{aligned}
\tag{4}
$$

The measures may use several spin rows; only their energy ordering matters. Equation (3) specifies the whole annulus response. In particular, it excludes additional positive lobes above \(g_a\), and the part of \(X\) with \(E>C\) has zero response. The scalar row is the simplest application.

Suppose the ordinary demand mass obeys

$$
m_a:=\mu_a(X),\qquad
\liminf_{a\to\infty}\frac{\log m_a}{a}\ge s.
\tag{5}
$$

There are two useful conclusions.

First, if the low-side first moment has the same exponential rate,

$$
\liminf_{a\to\infty}\frac1a
\log\int_X\min\{g_a-E,1\}\,d\mu_a
\ge s,
\tag{6}
$$

then

$$
\boxed{
\liminf_{a\to\infty}\frac{\log F_a}{a}
\ge s+4\pi\sqrt{\beta(\beta-\kappa)}.
}
\tag{7}
$$

For example, (6) holds if at least an \(e^{-o(a)}\) fraction of the demand lies a physical distance at least \(e^{-o(a)}\) below \(g_a\). A fixed separation, a polynomially small separation, or a demand spread over a fixed-width cell all suffice. If the removal begins at \((\kappa+\varepsilon)a\), the interface can be chosen a fixed distance above the demand, so (7) applies without any cap on the removal mass.

Second, do not assume (6). Instead suppose the removable mass satisfies a local cap, uniformly even on exponentially short intervals:

$$
\nu_a\{g_a\le E\le g_a+r\}
\le e^{Ha+o(a)}r,
\qquad 0<r\le1.
\tag{8}
$$

The \(o(a)\) is independent of \(r\). Then

$$
\boxed{
\liminf_{a\to\infty}\frac{\log F_a}{a}
\ge
\min\{s,\,2s-H\}
+4\pi\sqrt{\beta(\beta-\kappa)}.
}
\tag{9}
$$

No cap is needed beyond one physical unit above the interface. Moving the removed mass farther away only increases the two-window separation used in the proof.

## Two exact windows

Fix scaled cutoffs

$$
\beta<\ell_1<\ell_2
\tag{10}
$$

before taking \(a\to\infty\), and define

$$
w_i(E)=-U_{\ell_i a}(E),\qquad
W_\ell(x)=4\pi\bigl(\sqrt{\ell(\ell-x)}-\ell\bigr).
\tag{11}
$$

Both windows are positive on \([\kappa a,C]\) for large \(a\). Taking both cutoffs strictly above \(C\) keeps the whole interval away from their turning points. The exact fixed-order modified Bessel formula and its differentiated asymptotic give, uniformly there,

$$
\begin{aligned}
w_i(ax)&=a\,c_i(x)e^{aW_{\ell_i}(x)}
\bigl(1+O(a^{-1})\bigr),\\
\frac{d}{dE}\log\frac{w_2(E)}{w_1(E)}
&=
2\pi\left[
\sqrt{\frac{\ell_1}{\ell_1-E/a}}
-\sqrt{\frac{\ell_2}{\ell_2-E/a}}
\right]+O(a^{-1})>c>0,
\end{aligned}
\tag{12}
$$

where \(c_i\) are smooth and positive on this compact interval. The derivative estimate follows by differentiating the usual fixed-order \(I_n\) expansion; all arguments are bounded below by a positive multiple of \(a\). The positivity of its leading term uses \(\ell_2>\ell_1\) and \(E/a\ge\kappa>0\).

Put

$$
q(E)=\frac{w_2(E)}{w_1(E)},\qquad
q_g=q(g_a),\qquad
V(E)=w_2(E)-q_gw_1(E).
\tag{13}
$$

The ratio is strictly increasing. Consequently

$$
V\le0\quad(E\le g_a),\qquad
V\ge0\quad(E\ge g_a).
\tag{14}
$$

The complete annulus pairing has no cancellation between the two parts of (3):

$$
-\int_X V(P_C\eta)\,d\omega
=
\int_X(q_g-q)w_1\,d\mu_a
+\int_X(q-q_g)w_1\,d\nu_a.
\tag{15}
$$

Each term on the right is nonnegative. This is the feature absent from the single-window budget.

## Threshold and exterior cost

The accepted complete modular identity is

$$
\int_{\rm positive}U_{\ell_i a}\,
d\mathscr C[\eta\,d\omega]+t(\eta\,d\omega)=0.
\tag{16}
$$

Thus the identity for \(V\) has threshold term \((1-q_g)t(\eta\,d\omega)\). It vanishes here because (2) imposes the actual zero threshold. Declaring a source variant to be threshold-free, or dropping a direct anchor density, would not justify this step.

Outside \(\Omega_C\), the complete response is \(R\eta\). The enlarged-cutoff exterior estimate gives

$$
\left|
\int_{\Omega_C^c}w_i R\eta\,d\omega
\right|
\le
e^{aW_{\ell_i}(\beta)+o(a)}F_a.
\tag{17}
$$

This is the cutoff-dependent rate

$$
W_{\ell_i}(\beta)
=-4\pi\left[
\ell_i-\sqrt{\ell_i(\ell_i-\beta)}
\right].
\tag{18}
$$

It is not \(-4\pi\ell_i\): the physical exterior contains the region \(C<E<\ell_i a\).

Let \(\Delta W=W_{\ell_2}-W_{\ell_1}\). Its derivative is positive, by (12), and

$$
\log q_g=a\Delta W(\kappa)+o(a),\qquad
\Delta W(\beta)>\Delta W(\kappa).
\tag{19}
$$

Therefore the second window controls the exterior cost of the combination:

$$
\left|
\int_{\Omega_C^c}V R\eta\,d\omega
\right|
\le e^{aW_{\ell_2}(\beta)+o(a)}F_a.
\tag{20}
$$

Equations (2), (15), and (16) identify the nonnegative expression in (15) with the absolute exterior pairing in (20).

## Separated or spread demand

On the fixed physical neighborhood of \(g_a\), equation (12) implies

$$
q_g-q(E)\ge
cq_g\min\{g_a-E,1\},\qquad E\le g_a.
\tag{21}
$$

Also \(q_gw_1(E)=e^{aW_{\ell_2}(\kappa)+o(a)}\), uniformly on the demand support. Keeping only the first term of (15), equations (6) and (20) give

$$
\liminf\frac{\log F_a}{a}
\ge
s+W_{\ell_2}(\kappa)-W_{\ell_2}(\beta).
\tag{22}
$$

The fixed cutoffs can be taken arbitrarily close to \(\beta\), after the asymptotic estimate has been established. Since

$$
\lim_{\ell\downarrow\beta}
\bigl[W_\ell(\kappa)-W_\ell(\beta)\bigr]
=4\pi\sqrt{\beta(\beta-\kappa)},
\tag{23}
$$

this proves (7). Neither the removal cap nor a separate evaluation of the inverse threshold mode is used.

## Contact with a density cap

Set

$$
A_a=\int_Xw_1\,d\mu_a,\qquad
B_a=\int_Xw_1\,d\nu_a.
\tag{24}
$$

The first-window identity and (17) imply

$$
|A_a-B_a|
\le e^{aW_{\ell_1}(\beta)+o(a)}F_a,\qquad
A_a\ge e^{a[s+W_{\ell_1}(\kappa)]+o(a)}.
\tag{25}
$$

If \(B_a<A_a/2\), this already bounds \(F_a\) at rate
\(s+W_{\ell_1}(\kappa)-W_{\ell_1}(\beta)\).
Otherwise \(B_a\ge A_a/2\).

In the second case, regard \(w_1\,d\nu_a\) as a measure on the energy axis. On \([g_a,g_a+1]\), the local cap (8) and the smooth positive window imply

$$
\int_{\{g_a\le E\le g_a+r\}}w_1\,d\nu_a
\le K_a r,\qquad
K_a=e^{a[H+W_{\ell_1}(\kappa)]+o(a)}.
\tag{26}
$$

For \(E\ge g_a\), monotonicity and the uniform local derivative give

$$
q(E)-q_g\ge cq_g\min\{E-g_a,1\}.
\tag{27}
$$

For any positive measure of total mass \(B\) with cumulative cap \(Kr\) on the first unit interval,

$$
\int\min\{E-g,1\}\,d\lambda
\ge c\min\{B,B^2/K\}.
\tag{28}
$$

One proof takes \(r=\min\{1/2,B/(2K)\}\); at least \(B/2\) lies beyond \(r\), and contributes at least \(rB/2\). No regularity beyond the stated cumulative cap is needed.

Apply (28) to \(w_1\,d\nu_a\), use \(B_a\ge A_a/2\), and keep the second term of (15). Its lower exponential rate is at least

$$
\Delta W(\kappa)
+\min\left\{
s+W_{\ell_1}(\kappa),\,
2s-H+W_{\ell_1}(\kappa)
\right\}
=\min\{s,2s-H\}+W_{\ell_2}(\kappa).
\tag{29}
$$

Together with (20), this yields the second branch of the lower bound. Combining it with the first branch of (25), then taking \(\ell_1,\ell_2\downarrow\beta\), proves (9). If the two branches occur along different subsequences, their minimum gives the same conclusion.

## Canonical removal resource and limitation

On a fixed scalar energy neighborhood of \(g_a=\kappa a+O(1)\), the complete MWK density has the ordinary-density upper bound

$$
\frac{d\mu^{\rm MWK}_0}{dE}
\le \operatorname{poly}(a)\,
e^{4\pi\sqrt\kappa\,a}.
\tag{30}
$$

This follows from its leading canonical density and the strictly smaller full-remainder rate. Hence a removal capped by the positive scalar MWK density satisfies (8) with

$$
H=S_\kappa:=4\pi\sqrt\kappa.
\tag{31}
$$

A fixed retained fraction changes no exponent. This is a specified reservoir model, not an assertion that the coherent initializer \(r_0\) has precisely the MWK positive part. If removal is allowed from a different actual initializer, its available positive density must supply the cap \(H\) separately.

For a demand of rate \(s=S_\kappa-\delta\), \(\delta\ge0\), the bounds become

$$
\begin{array}{ll}
\text{separated or spread demand:}
&
\displaystyle
\liminf a^{-1}\log F_a
\ge S_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}-\delta,
\\[4pt]
\text{contact, using only the canonical cap:}
&
\displaystyle
\liminf a^{-1}\log F_a
\ge S_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}-2\delta.
\end{array}
\tag{32}
$$

The extra loss in the contact bound has a concrete cause: a mass \(e^{-\delta a}\) times the local canonical mass can be removed from a width \(e^{-\delta a+o(a)}\). Its first separation moment can therefore lose another factor \(e^{-\delta a}\). A uniform density cap alone does not rule this out. For a deficit spread over a fixed or polynomially shrinking physical interval, condition (6) instead retains the stronger first line.

At the working pair \((\kappa,\beta)=(.15,.36)\),

$$
\begin{aligned}
S_\kappa+4\pi\sqrt{\beta(\beta-\kappa)}
&=8.3221150842385\ldots,\\
4\pi\sqrt\beta&=7.5398223686155\ldots.
\end{aligned}
\tag{33}
$$

Consequently, a strict energy margin below that remote reserve requires
\(\delta>.7822927156230\ldots\) in the separated or spread class. Even the weaker contact estimate requires
\(\delta>.3911463578115\ldots\).
These are necessary conditions for these repair classes, not sufficient construction criteria.

The exact window-budget saddle supplies substantial positive mass that can cancel one window moment. The combination (13) shows why a one-sided transfer to that saddle cannot generally cancel the nearby family of window constraints at low energy. A potentially useful escape is an alternating response with additional positive lobes at higher energy, where \(V\) has the opposite contribution. The unrestricted least-energy obstacle problem permits such responses, so its feasibility and cost remain open.

The same lower bounds allow the seed to be supported in \(\Omega_{MC}\) for any fixed \(M\ge1\), while the complete response still satisfies (2)–(4) on \(\Omega_C\) and has actual threshold zero. Define \(Q\) on a band containing this larger support, and replace the exterior \(R\eta\) in (17) and (20) by the complete response \(\mathcal A\eta=\eta+R\eta\). To prove the same estimates, choose the first exterior shell with upper energy cutoff large enough to contain all of \(\Omega_{MC}\) and both window cutoffs. Positivity on that containing band gives \(\|\mathcal A\eta\|_{L^2}\le\operatorname{poly}_M(a)F_a\); on its portion outside \(\Omega_C\), the window supremum is still \(e^{aW_{\ell_i}(\beta)+o(a)}\). The later shells have no direct seed and obey the same convergent polynomial-tail estimate. Thus the remote direct response changes only polynomial factors, and all subsequent pairings and lower bounds are unchanged. This extension includes a remote threshold anchor whenever its full completed response and actual threshold satisfy the stated hypotheses.
