# Individual total spin in the graded hierarchy

Date: 12 September 2026. This note proves positivity of individual total-spin Fourier coefficients in the [graded exterior hierarchy](graded-integer-route.md), in a controlled spin and temperature region and through a growing exterior degree. It uses the exact canonical mean to choose an angular tilt, retaining the exact tilted mass and variance even when the degree is exponentially large. A cycle estimate makes the exterior coefficient asymptotic to its positive ordinary-convolution term whenever the squared degree times a normalized atom cap tends to zero.

The result holds for positive real-weight spectra satisfying the full modular violating-gap hypotheses; integer multiplicities are not used. Thus these particular graded inequalities are automatic in the stated region. This strengthens the fixed-modulus limitation without determining the coefficients outside that region. It neither constructs an admissible positive spectrum nor resolves Conjecture C.

## Hypothesis and coefficient

Assume the exact convergence, positivity, integer-spin and full modular hypotheses of the [spin sector theorem](spin-sector-integer-route.md), with

\[
a=\frac{c-1}{12},\qquad
\Delta_\alpha\geq g\geq(1/12+\varepsilon)c,
\qquad \varepsilon>0,\qquad c\longrightarrow\infty.
\tag{1}
\]

Positive real multiplicities or a positive Borel spectral measure may replace the integer spectrum, provided the same support, convergence and crossing identities hold. All estimates below are uniform over this larger class.

For fixed \(y>0\), use the unscaled graded moments

\[
P_n(w)=\int e^{-2\pi ny\Delta}e^{2\pi inJw}\,d\mu,
\qquad
\exp\!\left(\sum_{n\geq1}\frac{(-1)^{n-1}}nP_n(w)t^n\right)
=\sum_{k\geq0}\mathcal E_k(w)t^k.
\tag{2}
\]

The generating identity holds for sufficiently small \(|t|\); each fixed coefficient is a finite polynomial in the first \(k\) moments. Write

\[
\mathcal E_k(x)=\sum_{Q\in\mathbb Z}\mathfrak e_{k,Q}e^{2\pi iQx}.
\tag{3}
\]

The spin factor in \(P_n\) is \(nJ\). These definitions agree with the unscaled hierarchy in the linked note after setting \(\theta=2\pi x\). Its cap-scaled coefficient is \(e^{2\pi kyg}\mathfrak e_{k,Q}\), so the signs are identical.

Normal convergence makes every \(P_n(w)\), and hence \(\mathcal E_k(w)\), holomorphic on \(|\Im w|<y\) and one-periodic. This follows from \(|J|<\Delta\), integer spin, and all-temperature convergence. The Fourier series on each smaller closed strip is absolutely convergent. Therefore, for every real \(|b|<y\), ordinary contour integration gives

\[
\mathfrak e_{k,Q}
=e^{2\pi bQ}\int_{-1/2}^{1/2}
\mathcal E_k(x+ib)e^{-2\pi iQx}\,dx.
\tag{4}
\]

The vertical sides cancel. No formal extraction from a divergent character or Fourier series is used.

## Exact tilted distribution

Fix

\[
0<U<\tfrac12\log(1+24\varepsilon),
\]

and set

\[
t_L=y+b,\quad t_R=y-b,\quad
p=t_Lt_R,\quad u=\tfrac12\log(t_L/t_R),\quad
V=t_L^{-1}+t_R^{-1}.
\tag{5}
\]

Uniformity is on a fixed compact subset of

\[
\mathcal D_U=\{(y,b):y>0,\ |b|<y,\ p<3/4,\ |u|<U\}.
\tag{6}
\]

Define the exact tilted primary mass, logarithm, spin mean and variance by

\[
\begin{aligned}
M_b&=\int e^{-2\pi(y\Delta+bJ)}\,d\mu,
&\ell_y(b)&=\log M_b,\\
m_b&=-\frac{\ell_y'(b)}{2\pi},
&\sigma_b^2&=\frac{\ell_y''(b)}{4\pi^2}.
\end{aligned}
\tag{7}
\]

The mean and variance refer to the probability measure with weights \(e^{-2\pi(y\Delta+bJ)}/M_b\). Positivity and convergence justify all displayed derivatives. Its spin characteristic function is

\[
\phi_b(x)=\frac{P_1(x+ib)}{M_b}
=\exp\bigl(\ell_y(b-ix)-\ell_y(b)\bigr)
\tag{8}
\]

where the logarithmic representation is used only in a sufficiently small complex neighborhood of zero.

### Holomorphic control

There is a stronger version of the real tilted mass asymptotic that is useful here. On a fixed small complex neighborhood of every real \(b\) in a compact subset of (6),

\[
\ell_y(b)=aF_y(b)+\log B_y(b)+r_y(b),
\tag{9}
\]

where

\[
\begin{aligned}
F_y(b)&=\pi\left(\frac1{y+b}+\frac1{y-b}-2y\right),\\
B_y(b)&=\frac{(1-e^{-2\pi/(y+b)})(1-e^{-2\pi/(y-b)})}
{\sqrt{y+b}\sqrt{y-b}},
\end{aligned}
\tag{10}
\]

and \(r_y\) is holomorphic with uniform bound \(O_K(e^{-\kappa_Ka})\). The square roots are positive on positive real arguments, and the logarithms are real at the real saddle. On slightly smaller neighborhoods, Cauchy estimates give the same exponential bound for every fixed derivative of \(r_y\).

Here is the needed complex error argument. Write \(z_L=y+b,z_R=y-b\) in the exact two-variable \(S\) identity from the spin sector note. At real \(b\), the transformed real temperatures are \(t_L^{-1},t_R^{-1}\), whose product is \(p^{-1}>4/3\) and whose rapidity is inside the gap-dependent wedge. A sufficiently small fixed complex neighborhood keeps the real parts of \(z_L^{-1},z_R^{-1}\) strictly cold and inside that wedge. Positivity bounds the absolute transformed primary sum by the positive sum at those real parts, and the rotating theorem makes its ratio to the vacuum exponentially small. Also \(\Re F_y(b)\) remains bounded below by a positive constant, so the direct vacuum subtracted from the \(S\) identity is exponentially smaller than \(B_y(b)e^{aF_y(b)}\). Thus the exact primary mass equals this nonzero holomorphic function times \(1+O_K(e^{-\kappa_Ka})\) throughout the neighborhood. Taking its logarithm proves (9). This proves a holomorphic remainder estimate before differentiating; it does not differentiate an uncontrolled real asymptotic.

Consequently, with

\[
j_y(b)=\frac12(t_L^{-2}-t_R^{-2}),\qquad
C_y(b)=t_L^{-3}+t_R^{-3},
\]

one has

\[
m_b=a j_y(b)+O_K(1),\qquad
\ell_y''(b)=2\pi a C_y(b)+O_K(1),\qquad
\ell_y^{(n)}(b)=O_{K,n}(a)
\tag{11}
\]

for every fixed \(n\geq1\). In particular the variance is comparable to \(a\), uniformly on the compact set.

### Exact mean saddle

For a degree \(k\geq1\) and integer total spin \(Q\), choose the exact real tilt by

\[
\boxed{m_b=Q/k.}
\tag{12}
\]

This tilt exists in the desired domain whenever the corresponding leading saddle \(b_0\), defined by

\[
\frac{Q}{ka}=j_y(b_0)
=-\frac{2yb_0}{(y^2-b_0^2)^2},
\tag{13}
\]

stays in a fixed compact subset of (6). More precisely, (11) gives

\[
m_b'=-aC_y(b)+O_K(1)<0,
\qquad b=b_0+O_K(a^{-1}).
\tag{14}
\]

The intermediate value theorem on an interval of radius \(C/a\) around \(b_0\) proves existence; the strict derivative proves local uniqueness. A slightly enlarged compact subset contains all exact saddles for sufficiently large \(a\). Thus the theorem covers a nonzero interval of average total spin \(Q/k\) proportional to \(a\). No assumption that \(Q/k\) is itself an integer is needed.

Keeping (12) exact matters when \(k\) grows. The logarithmic null prefactor in (9) shifts the mean by order one per factor. Replacing the exact saddle by (13) in a leading Gaussian formula can therefore accumulate a non-negligible correction when \(k\) is large.

## Local convolution at arbitrary degree

**Lemma.** For exact mean saddles in a fixed compact subset of (6),

\[
\boxed{
\int_{-1/2}^{1/2}\phi_b(x)^k e^{-2\pi iQx}\,dx
=\frac1{\sqrt{2\pi k\sigma_b^2}}
\left[1+O_K\!\left(\frac1{ak}\right)\right].
}
\tag{15}
\]

The estimate is uniform for every integer \(k\geq1\), with no upper degree restriction. It uses the exact mass, mean and variance of (7), rather than raising their leading vacuum approximations to a large power.

First the angular bound can be given unit prefactor:

\[
\boxed{|\phi_b(x)|\leq e^{-\lambda_Ka x^2},\qquad |x|\leq1/2.}
\tag{16}
\]

In a fixed small neighborhood of zero, (9) and its holomorphic derivative bounds give

\[
\Re\bigl(\ell_y(b-ix)-\ell_y(b)\bigr)
=-\tfrac12\ell_y''(b)x^2+O_K(ax^4).
\]

All odd Taylor terms are imaginary on the real \(x\)-axis. Equation (11) therefore proves (16) near zero. Outside that neighborhood, the global shifted-angular estimate in the spin sector note gives \(C_K e^{-\kappa_Ka x^2}\) after normalization by \(M_b\); at a fixed distance from zero its constant is absorbed by decreasing the exponent and increasing the lower threshold on \(a\). This controls every rational angular point in the period as well.

For the integral, put \(N=ak\) and center using (12). The analytic exponent expands as

\[
\begin{aligned}
k\bigl[\ell_y(b-ix)-\ell_y(b)-2\pi i m_bx\bigr]
=-\tfrac12k\ell_y''(b)x^2
+\tfrac i6k\ell_y'''(b)x^3+O_K(Nx^4).
\end{aligned}
\tag{17}
\]

By (16), the part with \(|x|>N^{-2/5}\) is negligible compared with \(N^{-1/2}\) at every inverse polynomial order in \(N\). On the remaining symmetric interval the cubic term is small. Expand its exponential, retaining the cubic term; this odd contribution integrates to zero against the centered Gaussian. The error is bounded by Gaussian integrals of \(O_K(Nx^4+N^2x^6)\), each of relative size \(O_K(N^{-1})\). Uniform analytic Taylor bounds from (9) justify this estimate for every \(k\geq1\). Finally,

\[
\int_{\mathbb R}e^{-k\ell_y''(b)x^2/2}\,dx
=\frac1{\sqrt{2\pi k\sigma_b^2}},
\]

which proves (15). The lattice span presents no extra saddle because the global bound (16) suppresses every point in the chosen period other than zero.

## Cycle remainder after Fourier inversion

At the chosen tilt, a single unweighted thermal entry satisfies

\[
w=e^{-2\pi(y\Delta+bJ)}\leq
L_b:=e^{-2\pi(y-|b|)g}.
\]

The cap applies to the thermal entry, not to the multiplicity times that entry. It is valid for arbitrary positive real multiplicities. Define

\[
\delta_b=\frac{L_b}{M_b},\qquad
R_k=\exp\!\left(\frac{k(k-1)}2\delta_b\right)-1.
\tag{18}
\]

In the following estimates abbreviate \(\delta_b\) to \(\delta\). Positivity gives, for every real \(x\),

\[
|P_n(x+ib)|\leq M_bL_b^{n-1}=M_b^n\delta^{n-1}.
\tag{19}
\]

The exact finite cycle expansion of the coefficient in (2) is

\[
\mathcal E_k(x+ib)
=\sum_{\substack{m_1,\ldots,m_k\geq0\\\sum n m_n=k}}
(-1)^{k-\sum m_n}
\prod_{n=1}^k\frac{P_n(x+ib)^{m_n}}{n^{m_n}m_n!}.
\tag{20}
\]

The identity cycle type is \(m_1=k\), giving \(M_b^k\phi_b(x)^k/k!\). For another type define its number of one-cycles \(f=m_1\), its defect \(d=k-\sum m_n\), and its permutation count

\[
W_{\boldsymbol m}=\frac{k!}{\prod_{n=1}^k n^{m_n}m_n!}.
\tag{21}
\]

After normalizing by \(M_b^k/k!\), its absolute angular integral is at most

\[
W_{\boldsymbol m}\delta^d\int_{-1/2}^{1/2}|\phi_b(x)|^f\,dx.
\tag{22}
\]

The familiar rising-product identity, or direct expansion of \((1-\delta t)^{-1/\delta}\), gives

\[
\sum_{\boldsymbol m}W_{\boldsymbol m}\delta^d
=\prod_{j=0}^{k-1}(1+j\delta)
\leq e^{k(k-1)\delta/2}.
\tag{23}
\]

### At least half one-cycles

If \(f\geq k/2\), (16) gives

\[
\int_{-1/2}^{1/2}|\phi_b(x)|^f\,dx
\leq\frac{C_K}{\sqrt{ak}}.
\]

Summing (22) over these nonidentity cycle types costs at most \(C_KR_k/\sqrt{ak}\). This retains the same angular width as the leading convolution. Taking the uniform coefficient remainder before angular integration would lose that width unnecessarily.

### Fewer than half one-cycles

Let \(T_k\) be the sum of \(W_{\boldsymbol m}\delta^d\) over the remaining types with \(f<k/2\). Every nontrivial cycle of length \(n\) has defect \(n-1\geq n/2\), so

\[
d\geq(k-f)/2>k/4.
\]

For \(0<\delta\leq1\), using (23) with \(\sqrt\delta\) therefore gives

\[
T_k\leq\delta^{k/8}
\prod_{j=0}^{k-1}(1+j\sqrt\delta)
\leq\delta^{k/8}e^{k^2\sqrt\delta/2}.
\tag{24}
\]

If \(k^2\delta\leq1\) and \(\delta\leq e^{-8}\), then

\[
\boxed{\sqrt{k}\,T_k\leq C\delta,\qquad k\geq2.}
\tag{25}
\]

For \(2\leq k\leq7\), every such type has \(d\geq1\), and the sum of all permutation counts is \(k!\), so \(T_k\leq k!\delta\). This handles in particular degrees two and three. For \(k\geq8\), (24) and \(k\sqrt\delta\leq1\) imply

\[
\sqrt{k}\,T_k\leq\sqrt{k}\,\delta^{k/8}e^{k/2}.
\]

The expression on the right decreases with real \(k\geq8\) when \(\delta\leq e^{-8}\), since its logarithmic derivative is \(1/(2k)+(\log\delta)/8+1/2<0\). Its value at eight is \(\sqrt8e^4\delta\). This proves (25) uniformly, including degrees approaching \(\delta^{-1/2}\).

For these terms the integral in (22) is simply bounded by one. Combining (25) with the one-cycle estimate gives the absolute error bound

\[
\boxed{
\left|\mathfrak e_{k,Q}
-\frac{e^{2\pi bQ}M_b^k}{k!}
\int_{-1/2}^{1/2}\phi_b(x)^k e^{-2\pi iQx}\,dx\right|
\leq\frac{e^{2\pi bQ}M_b^k}{k!\sqrt{ak}}
C_K\bigl(R_k+\sqrt a\,\delta_b\bigr).
}
\tag{26}
\]

The hypotheses here are \(k\geq2\), \(k^2\delta_b\leq1\), and sufficiently large \(a\), so that \(\delta_b\leq e^{-8}\). For \(k=1\) the cycle error is zero. This argument retains the full integer-spin Fourier coefficient, rather than summing it modulo a fixed integer.

## Individual graded coefficient theorem

Combining (15) and (26), and using \(\sigma_b^2\asymp_K a\), proves

\[
\boxed{
\mathfrak e_{k,Q}
=\frac{e^{2\pi bQ}M_b^k}{k!\sqrt{2\pi k\sigma_b^2}}
\left[
1+O_K\!\left(\frac1{ak}+R_k+\sqrt a\,\delta_b\right)
\right].
}
\tag{27}
\]

The exact mean saddle must remain in a fixed compact subset of (6). For \(k\geq2\), the stated error requires \(k^2\delta_b\leq1\); at degree one the two cycle-error terms can be omitted. The convolution lemma alone had no degree restriction, but its exterior comparison does.

In particular, along any schedule with

\[
k^2\delta_b\longrightarrow0,
\tag{28}
\]

the bracket in (27) tends to one and the individual Fourier coefficient is strictly positive for sufficiently large \(a\). The estimate is uniform over all \(Q\) whose exact tilt lies in the prescribed compact set; positivity is simultaneous whenever (28) holds uniformly over the chosen collection of total spins. No integrality of \(d\mu\) was needed.

The condition permits an exponential degree range. Since \(g\geq(1+12\varepsilon)a\), (9) gives

\[
\begin{aligned}
\delta_b&\leq C_K e^{-a\rho_\varepsilon(y,b)},\\
\rho_\varepsilon(y,b)
&=\pi(V-2y)+2\pi(1+12\varepsilon)(y-|b|)>0.
\end{aligned}
\tag{29}
\]

The first term is already positive because \(p<3/4\), and \(y-|b|>0\). If \(\rho_K=\inf_K\rho_\varepsilon>0\), every degree prefix \(1\leq k\leq K_a\) with

\[
\limsup_{a\to\infty}\frac{\log K_a}{a}<\frac{\rho_K}{2}
\tag{30}
\]

satisfies (28) uniformly. In particular every subexponential prefix is covered. The same conclusion holds when the leading saddles (13) lie in a fixed compact set and the rate in (30) is strictly below half its infimum: (14) and a slightly enlarged compact set preserve the strict margin.

For a small enough constant \(\eta_K>0\), the explicit error also proves eventual positivity under \(k^2\delta_b\leq\eta_K\), without requiring convergence to zero. The sharper asymptotic with bracket tending to one uses (28). No optimality of this degree range is asserted.

## Limitation and verification

This theorem concerns individual total spin \(Q\), with average \(Q/k=O(a)\) in the specific compact tilted domain (6). It is different from applying scalar Newton signs separately in each original spin sector: the exterior coefficient includes all tuples whose spins sum to \(Q\). It also goes beyond a fixed-modulus sum of those coefficients.

The exact mean and variance in (27) contain information about the actual spectrum. Replacing \(M_b\) by its leading vacuum value and then raising that value to an exponentially large power is not part of the theorem. The holomorphic expansion is used to control derivatives and prove the local convolution law while preserving these exact quantities.

The proof does not control average total spins outside the rapidity wedge, the boundary \(p=3/4\), all temperatures, or degrees for which the displayed collision bound is too large. Individual negative coefficients could still matter outside this region for a positive real-weight modular candidate. No such candidate or violation is constructed here, and no positive modular spectrum follows from the asymptotic. Conjecture C remains unresolved.

An independent complete-artifact review accepted the holomorphic remainder, exact mean saddle, arbitrary-degree convolution law, cycle expansion, small-degree cases, improved \(O_K(\sqrt a\,\delta_b)\) remainder, degree prefix and small-constant positivity claim. A separate reviewer accepted the written cycle argument. Review clarified the logarithm branch, the intermediate restriction \(\delta\leq1\), and the uniformity required for simultaneous positivity over total spins. Relative links, display delimiters and the equation sequence were checked locally. All transforms are ordinary absolutely convergent sums or integrals; the only imported results are the exact modular and thermal estimates in the linked reviewed notes.
