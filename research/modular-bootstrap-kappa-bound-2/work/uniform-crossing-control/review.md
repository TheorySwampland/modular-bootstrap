# Independent local crossing review

This review reads [ENTRY.md](../../ENTRY.md), the full [target problem](../../input/problem.md), and the original [integer compactness theorem](../../output/integer-compactness.md). It independently checks the proposed replacement of arbitrarily hot thermal control and globally dense crossing samples by one fixed thermal anchor and crossing samples dense in one open set. The positivity lemma was additionally checked by a separate agent.

**Verdict:** the strengthening is valid at fixed \(a,b>0\). A uniform bound at one temperature \(s<1\), together with asymptotically exact crossing on a dense subset of any nonempty open rectangle in the common convergence region, suffices to construct an exact target spectrum. The essential new step is analytic continuation followed by positivity of the Laplace transform. This is an existence criterion; it does not supply the finite approximants or improve the known κ interval.

## Precise criterion

Use \(X_b,g_z,V_a,R_{a,\mu},P_\mu,q_b,D_a\) as in the original theorem. Fix \(t>1\) with \(q_b(t)<1\), set \(s=1/t\), and define

\[
\Omega_s=\{x+iy:y>s,\ y/(x^2+y^2)>s\}.
\]

Fix a nonempty open rectangle \(K\subset\Omega_s\), and a sequence \(z_1,z_2,\ldots\) dense in \(K\). Suppose finite nonnegative integer counting measures \(\mu_n\) on \(X_b\) retain an atom at \(E=b\), satisfy

\[
\max_{j\le n}|R_{a,\mu_n}(z_j)|\le 1/n,
\]

and obey a uniform cap \(P_{\mu_n}(s)\le M<\infty\). Then an exact spectrum in \(\mathcal U_{12a+1}\) with shifted gap \(b\) exists.

The cap can instead be deduced from \(|R_{a,\mu_n}(it)|\le C\), where \(C<\infty\) is independent of \(n\), using

\[
P_{\mu_n}(s)\le\frac{\sqrt t[D_a(t)+C]}{1-q_b(t)}.
\]

For an exact equivalence with existence, either prescribe the direct cap

\[
M=M_{a,b,t}(0)=\frac{\sqrt tD_a(t)}{1-q_b(t)},
\]

or prescribe any residual budget \(C>0\). Necessity follows by truncating an exact spectrum. The direct cap is preserved by truncation; anchor residuals tend to zero. If a residual budget \(C=0\) is prescribed, sufficiency still holds, but necessity needs an additional argument: ordinary truncation generally leaves a strictly positive anchor residual. No zero-budget equivalence is asserted here.

## Local limit

The thermal cap bounds local counts by

\[
\mu_n\{E\le L\}\le M e^{2\pi sL}.
\]

The original integer-measure extraction therefore gives a vaguely convergent subsequence with a locally finite integer limit \(\mu\), supported in \(X_b\). A fixed-spin unit atom at the first level survives after taking a subsequence because only finitely many spins satisfy \(|J|\le b\). Positive compact cutoffs give \(P_\mu(s)\le M\).

For every \(v>s\), the uniform estimate

\[
\int_{E>L}e^{-2\pi vE}\,d\mu_n
\le M e^{-2\pi(v-s)L}
\]

gives local uniform convergence of the primary transform on \(y>s\), and hence local uniform convergence of residuals on \(\Omega_s\). The limit residual vanishes on the dense sample set and therefore throughout \(K\).

Purity supplies the analyticity needed next: since \(|J|\le E\), complexifying the two real variables \(x,y\) bounds the exponential kernel by

\[
\left|e^{-2\pi yE+2\pi ixJ}\right|
\le e^{-2\pi(\operatorname{Re}y-|\operatorname{Im}x|)E}.
\]

Near any real point with \(y>s\), a complex neighborhood has \(\operatorname{Re}y-|\operatorname{Im}x|>s\), so the transform is holomorphic in the complexified variables there. The positive square-root branch and the vacuum factor also have local holomorphic extensions. Thus \(F_{a,\mu}\) is real analytic on \(y>s\), and \(R_{a,\mu}\) is real analytic on \(\Omega_s\). No parity condition is needed; apply the real-analytic identity principle to real and imaginary parts.

The common region is connected. In fact,

\[
\Omega_s
=\left\{y>s,\quad x^2+\left(y-\frac1{2s}\right)^2<\frac1{4s^2}\right\}
\]

is an intersection of a half-plane and a disk, hence convex, and contains \(i\) because \(s<1\). Consequently \(R_{a,\mu}=0\) on all of \(\Omega_s\).

## Positive Laplace lemma

Let \(\nu\ge0\) be a measure supported on \([b,\infty)\), and write

\[
P(u)=\int e^{-2\pi uE}\,d\nu(E).
\]

Suppose \(P(u)\) is finite for \(u>s\), where \(0<s<1\), and on \((s,1/s)\) satisfies

\[
P(u)=u^{-1}P(1/u)+A(u),
\]

where \(A\) is real analytic on the positive axis and has a local holomorphic extension at every positive point. Then \(P(u)<\infty\) for every \(u>0\).

To prove this, let

\[
\sigma=\inf\{u>0:P(u)<\infty\}.
\]

Positivity makes the convergence set upward closed, so \(P(u)\) is finite for every \(u>\sigma\), and \(\sigma\le s\). Assume \(\sigma>0\). The function

\[
H(u)=u^{-1}P(1/u)+A(u)
\]

is holomorphic near every real \(u\in(0,1/s)\), using only the original convergence region \(1/u>s\). Both \(P\) and \(H\) are real analytic on the connected interval \((\sigma,1/s)\), and agree on \((s,1/s)\), so agree on the whole interval. In particular, \(H\) continues \(P\) holomorphically across \(\sigma\).

Choose \(r>0\) for which \(H\) is holomorphic on \(|u-\sigma|<r\), and choose

\[
0<\delta<\min\{r/4,\sigma/2\},\qquad x=\sigma+\delta,\qquad h=2\delta.
\]

Its Taylor expansion at \(x\) converges absolutely at \(x-h=\sigma-\delta>0\), since \(h<r-\delta\). Differentiation under the convergent Laplace integral is justified by domination at any temperature strictly between \(\sigma\) and \(x\), and gives

\[
(-1)^kP^{(k)}(x)=\int(2\pi E)^k e^{-2\pi xE}\,d\nu(E).
\]

Every term in the Taylor expansion towards smaller temperature is nonnegative. Tonelli's theorem yields

\[
\begin{aligned}
H(x-h)
&=\sum_{k=0}^{\infty}\frac{h^k}{k!}\int(2\pi E)^k e^{-2\pi xE}\,d\nu(E)\\
&=\int e^{-2\pi xE}\sum_{k=0}^{\infty}\frac{(2\pi hE)^k}{k!}\,d\nu(E)\\
&=\int e^{-2\pi(\sigma-\delta)E}\,d\nu(E)<\infty.
\end{aligned}
\]

This contradicts the definition of \(\sigma\). Therefore \(\sigma=0\). The key premise is actual agreement on an open interval; merely writing down an unrelated analytic right-hand side would not prove continuation.

## Global spectrum

The imaginary-axis segment \(iu\in\Omega_s\) is exactly \(s<u<1/s\). On it, the local crossing identity gives

\[
P_\mu(u)=u^{-1}P_\mu(1/u)+A_a(u),
\]

with

\[
\begin{aligned}
A_a(u)
&=u^{-1/2}[V_a(i/u)-V_a(iu)]\\
&=u^{-1}e^{2\pi a/u}(1-e^{-2\pi/u})^2-e^{2\pi au}(1-e^{-2\pi u})^2.
\end{aligned}
\]

This vacuum term is holomorphic locally about every positive \(u\). Apply the lemma to the energy marginal of \(\mu\). The primary thermal sum now converges at every positive temperature. Purity again makes the full residual real analytic, this time throughout \(\mathbb H\); since it already vanishes on \(K\), it vanishes everywhere. Integer spin gives \(T\) invariance. The original compactness argument already preserved integrality, local finiteness, purity, the unique vacuum, and the exact gap. These are precisely the target conditions.

## Limitation and counterexample check

* The proof establishes all-temperature convergence of the limit measure. It does not claim that the original approximants converge thermally at every positive temperature. For example, adding an atom at \(E=L_n\to\infty,J=0\) with multiplicity \(\lfloor e^{2\pi rL_n}\rfloor\), where \(0<r<s\), contributes vanishing thermal mass at \(s\) and above, but diverging thermal mass at every \(0<u<r\). Such atoms are invisible to the local limiting argument.
* The openness of \(K\) matters. Samples confined to the imaginary axis do not generally force a real-analytic function of two variables to vanish throughout the upper half-plane.
* Purity, or another sufficient relation controlling spin by energy, matters for the local real-analytic argument. Thermal convergence alone with unrestricted spins gives no such analyticity in the angular variable.
* Positivity matters in the Laplace lemma. Signed cancellation would invalidate the nonnegative Taylor and Tonelli argument.
* A mere collection of successful finite stages at parameters \(a_n\to\infty\) does not give the fixed-\(a,b\) sequence required by the criterion. The original all-real-\(a\), exact-gap, and stage-independent threshold requirements remain unresolved construction constraints.

No counterexample to the stated criterion was found. The original remark that one fixed thermal bound does not by itself control every hotter temperature remains correct; the strengthening uses local modular crossing and analytic continuation as additional information.

## Interpolation certificate

The persisted [analytic crossing certificate](interpolation.md) was independently checked, including its complex domain, coefficient bound, tensor interpolation, explicit tolerance, and exact constants in the example. An omitted plus sign between the data term and interpolation remainder in equation (5) was identified during review and corrected before this verdict. The corrected statement passes.

For complexified \(x,y\), the enclosures \(\operatorname{Re}(y\pm ix)\in[d,D]\) and \(|\operatorname{Im}(y\pm ix)|\le Q\) follow from the real and imaginary semiaxes of the Bernstein ellipses. For \(r\in[d,D]\),

\[
\operatorname{Re}\frac1{r+iv}=\frac r{r^2+v^2}
\ge\frac r{r^2+Q^2}.
\]

The last function has only an interior maximum, so its minimum is attained at an endpoint, proving the stated \(d'\). The bounds \(\operatorname{Re}(1/p)\le1/d\) and \(|(\sqrt p\sqrt q)^{-1}|\le1/d\) also follow directly. Principal square roots are holomorphic on the right half-plane; on the real physical slice their product is the positive \(\sqrt{x^2+y^2}\). Therefore the complexified \(C\) is exactly \(R/\sqrt y\) on that slice. The four terms in the bound \(B\) correctly account for the two vacuum and two primary terms.

For the Chebyshev coefficient bound \(|c_{jk}|\le4B\rho_x^{-j}\rho_y^{-k}\), the rectangular tail obeys

\[
\sum_{\substack{j>m\\k\ge0}}|c_{jk}|
+\sum_{\substack{j\ge0\\k>n}}|c_{jk}|
\le
\frac{4B(\rho_y\rho_x^{-m}+\rho_x\rho_y^{-n})}
{(\rho_x-1)(\rho_y-1)}.
\]

Lobatto interpolation leaves retained coefficients exact and maps every omitted \(T_jT_k\) to a tensor Chebyshev polynomial of norm at most one. Hence its error is at most twice this tail, giving the factor \(8B\). Double-counting the overlap of the two tails only enlarges the upper bound.

For degree \(m\ge1\), the discrete cosine formula gives endpoint coefficient bounds \(\eta\) and interior coefficient bounds \(2\eta\) when every nodal value has magnitude at most \(\eta\). The coefficient sum is bounded by \(2m\eta\). Tensoring gives \(4mn\eta\), including the cases \(m=1\) or \(n=1\). Here \(\eta=\delta/\sqrt{y_-}\), and conversion back to \(R\) introduces \(\sqrt{y_+}\). The degree inequalities in equation (6) give each of the two tail terms at most \(\varepsilon/4\), while the nodal tolerance supplies the remaining \(\varepsilon/2\).

The example \(s=1/2\), \(h_x=h_y=1/8\), \(\rho_x=\rho_y=2\) gives exactly

\[
d=3/4,\quad D=5/4,\quad Q=1/4,\quad
d'=\min\{6/5,10/13\}=10/13,\quad Y=37/32.
\]

Thus both strict complex-domain conditions hold. The accompanying arithmetic was checked separately as recorded below.

The hierarchy's necessity preserves the cap under truncation, and its sufficiency invokes the already reviewed local criterion after the uniform error tends to zero. Its polynomial sample count concerns only crossing samples, not the number of energy variables or the complexity of finding integer feasible measures.

## Mixed derivative criterion

The mixed derivative corollary added to [the local criterion](local-criterion.md) also passes. A fixed complex neighborhood of \((x,y)=(0,1)\) lies inside the common thermal domain because \(s<1\). The fixed cap gives uniform exponential tails there, so the extracted transforms converge locally uniformly as holomorphic functions. Cauchy's formula passes every fixed mixed derivative to the limiting residual. Vanishing of all mixed derivatives makes its Taylor series zero in a neighborhood of \(i\), after which the same propagation and positive-Laplace argument apply.

For necessity, derivatives of any fixed order introduce polynomial factors in \(E,J\), while the exact spectrum converges at every slightly smaller positive inverse temperature. Purity bounds \(|J|\le E\), so these factors are absorbed by exponential decay. Every finite derivative family can therefore be approximated by truncation, retaining the gap and cap. The corollary correctly requires all mixed derivatives of the full complex residual; thermal-axis derivatives alone would not establish the stated two-variable conclusion.

## Arithmetic replay

The [certificate script](certificate.py) was inspected and independently rerun with its documented pinned command:

    uv run --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/uniform-crossing-control/certificate.py

The replay completed successfully and reproduced all four degree and sample counts in [certificate.json](certificate.json):

| Absolute uniform tolerance | Degree in each coordinate | Tensor node count |
| --- | ---: | ---: |
| \(1\) | 539 | 291600 |
| \(10^{-6}\) | 559 | 313600 |
| \(10^{-18}\) | 598 | 358801 |
| \(10^{-30}\) | 638 | 408321 |

The script uses 512-bit Arb intervals, exact integer inputs and rational division, and strict interval comparisons for both half-budget inequalities and their sum. It evaluates the direct cap \(M_{a,b,t}(0)\) and complex bound \(B\) from the reviewed formulas. For equal ellipse radii \(2\) and equal degree \(m\), the interpolation term correctly reduces to \(32B\,2^{-m}\sqrt{y_+}\). The exact nodal tolerance \(\delta=\varepsilon/(10m^2)\) gives data contribution \(0.4\sqrt{9/7}\,\varepsilon<\varepsilon/2\).

For \(\varepsilon=10^{-18}\), the resulting total conditional uniform bound is enclosed around \(9.15108923567526\times10^{-19}\), strictly below the target. The word “conditional” is essential: no integer spectrum, cap verification for a candidate, or node residual verification is supplied by this script. It proves the arithmetic sufficiency of the stated sample tolerances, assuming a candidate meets the cap and every sample inequality.
