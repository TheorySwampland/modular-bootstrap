# Independent null-window review

Date: 2026-09-29. Reviewer: `/root/upper_bound_audit/heat_filter/moving_endpoint`. The [entry](../../../ENTRY.md), [problem](../../../input/problem.md), prior [signed-measure proof](../../signed-angular-repair/signed-measure/REPORT.md), and [positive five-angle certificate](../../nonlocal-angular-dual/filter/finite-angle.md) were read. The completed [report](REPORT.md) was checked through its product-filter definition, complete-vacuum asymptotic, and window-separation theorem with a separate positive anchor. The report's subsequent local-limit and total-variation claims are outside this review's assignment.

**Verdict: pass for the stated null-spin domain, with the anchor included as a separate allowed observation.** For every real \(A\ge1\), every finite \(g\ge2\), and every integer \(m\ge1\), a finite signed combination of the product-filter observations and the existing positive five-angle anchor has nonnegative coefficient at every allowed energy on every even spin and on odd spins \(|J|\le2m-1\), and has strictly negative complete vacuum. There is no additional gap threshold depending on \(m\). This conclusion does not provide positivity on the remaining odd spins.

## Exact filter

Set

\[
L=\frac\pi{1+r^2},\qquad t=\frac{\pi r}{1+r^2},\qquad
b=\frac{L}{2m},\qquad r>0,
\]

\[
p_{m,r}(J)=\prod_{k=0}^{m-1}
\left[\cos(bJ)-\cos(b(2k+1))\right]^2.
\tag{1}
\]

The finite Fourier measure has atoms at \(\ell b\), \(-2m\le\ell\le2m\). Its two outer coefficients are each

\[
a_{2m}=a_{-2m}=2^{-2m}.
\tag{2}
\]

Indeed the leading term in the degree-\(2m\) polynomial in \(\cos(bJ)\) is \(\cos^{2m}(bJ)\). Its extreme Fourier coefficients are \(2^{-2m}\), and lower powers cannot reach either extreme frequency. The total variation of the Fourier measure is at most \(4^m\), because each squared factor has Fourier coefficient norm at most \((1+|\cos(b(2k+1))|)^2\le4\).

The multiplier is nonnegative on the real spin axis. The complete direct coefficient is \(p_{m,r}(J)\mathbf1_{J\text{ odd}}e^{-tE}\), so it vanishes identically on

\[
\mathcal N_m=2\mathbb Z\cup
\{J\in2\mathbb Z+1:|J|\le2m-1\}.
\tag{3}
\]

These zeros hold under complex continuation in \(r\) as well. In particular the original vacuum frequencies \(\pm1\) are annihilated exactly.

At the outer angle, the crossed phase and rate are \(\beta_L=\pi\) and \(\alpha_L=\pi r\). The outer second-cusp contribution to the complete primary coefficient is therefore

\[
2^{-2m}\sqrt{1+r^2}\,e^{-\pi rE}
\]

at every integer spin. Every interior crossed rate is strictly greater than \(\pi r\), and the ordinary-\(S\) rates are four times their second-cusp counterparts. Bounding the finitely many real cosines by one proves, for each fixed \(m,r\),

\[
\mathcal A_{m,r}(E,J)
=2^{-2m}\sqrt{1+r^2}\,e^{-\pi rE}
\left(1+O_{m,r}(e^{-\delta_{m,r}E})\right),
\tag{4}
\]

uniformly over \(J\in\mathcal N_m\). Here \(\delta_{m,r}>0\). Thus there are constants \(b_{m,r},B_{m,r},T_{m,r}>0\) such that

\[
|\mathcal A_{m,r}(E,J)|\le B_{m,r}e^{-\pi rE},
\qquad
\mathcal A_{m,r}(E,J)\ge b_{m,r}e^{-\pi rE}
\quad(E\ge T_{m,r}).
\tag{5}
\]

Neither statement requires \(g\ge T_{m,r}\). The negative part below that threshold will be controlled by the separate anchor.

For \(r\ge1\), all crossed rates are at least \(\pi r\), every modular prefactor is at most \(\pi/t=r+r^{-1}\le2r\), and the Fourier coefficient norm is at most \(4^m\). Therefore

\[
|\mathcal A_{m,r}(E,J)|\le3\,4^m r e^{-\pi rE}
\qquad(J\in\mathcal N_m).
\tag{6}
\]

This explicit bound supplies the opposite-endpoint contradiction.

## Vacuum coefficient

The proposed coefficient is correct:

\[
\boxed{
K_{m,r}(A)\sim
(4m-1)!!\left(\frac{2\pi A}{m^2}\right)^{2m}
r^{1-2m}e^{8\pi Ar}
\quad(r\to\infty),}
\tag{7}
\]

for every fixed \(m\ge1\) and \(A>0\). The statement includes both vacuum null-state factors.

Here is an independent coefficient calculation. Put \(h=1/r\), and write an angular atom as \(\theta_\ell=\ell b\), with \(s_\ell=\ell/(2m)\). After factoring \(h^{-1}e^{8\pi A/h}\) out of the ordinary-\(S\) vacuum, its contribution without descendants is the weighted sum of

\[
F_\ell(h)=\frac{1+h^2}{\sqrt{1+s_\ell^2h^2}}
\exp\left[\frac{8\pi Ah(1-s_\ell^2)}{1+s_\ell^2h^2}\right].
\tag{8}
\]

Let \(a_\ell(0)\) be the limiting atom weights. They represent \((\cos z-1)^{2m}\), so

\[
\sum_\ell a_\ell(0)\ell^j=0\quad(0\le j<4m),
\qquad
\sum_\ell a_\ell(0)\ell^{4m}=\frac{(4m)!}{2^{2m}}.
\tag{9}
\]

The coefficient of \(h^k\) in (8) is a polynomial in \(s_\ell\) of degree at most \(2k\). At \(k=2m\), its degree-\(4m\) term comes only from

\[
\exp(-8\pi A s_\ell^2h),
\]

and equals \((8\pi A)^{2m}s_\ell^{4m}/(2m)!\). Every lower power of \(h\) cancels by (9). The surviving coefficient is

\[
\frac{(8\pi A)^{2m}}{(2m)!}
\frac{(4m)!}{2^{2m}(2m)^{4m}}
=(4m-1)!!\left(\frac{2\pi A}{m^2}\right)^{2m}.
\tag{10}
\]

The moving roots do not change this leading term. Each shift

\[
1-\cos((2k+1)b)=O_m(h^4)
\]

replaces one of the \(2m\) factors \(\cos z-1\). A term with \(j\) replacements has coefficient \(O_m(h^{4j})\) and residual cancellation order \(4m-2j\). Its action on (8) begins no earlier than \(h^{2m-j}\); the total order is at least \(h^{2m+3j}\). Every term with \(j\ge1\) is consequently subleading. All functions are analytic near \(h=0\) for fixed \(m,A\), so these order statements also bound the remainder.

Finally, each real crossed rate is at least \(\pi/h\). Restoring the ordinary-\(S\) descendant subtractions changes the factored expression by \(O_{m,A}(e^{-4\pi/h})\). The entire second-cusp vacuum is \(O_{m,A}(h^{-1}e^{2\pi A/h})\), exponentially smaller than (7). Thus (7) holds for the complete vacuum. For \(m=1\), (10) reduces to \(12\pi^2A^2\), agreeing with the independently reviewed earlier result.

## Analytic representation obstruction

Fix \(m\), \(A>0\), and a finite gap \(g\ge0\), and define

\[
X_{m,g}=\{(E,J):J\in\mathcal N_m,
\ E\ge\max(g,|J|)\}.
\tag{11}
\]

Suppose a positive Radon measure \(\nu\) matched every product-filter vacuum on \(0<r\le1\). The eventual positive lower bound in (5), together with local finiteness on compact energy intervals, would give every positive-temperature Boltzmann moment of \(\nu\).

The integral of \(\mathcal A_{m,r}\) against \(\nu\) is locally holomorphic around every real \(r>0\). There are finitely many rate-phase pairs. A sufficiently small complex neighborhood preserves a strictly positive lower bound for the real rate minus the absolute imaginary phase. Purity \(|J|\le E\) then gives a common majorant \(C e^{-\epsilon E}\). The direct term vanishes identically on \(\mathcal N_m\). Thus the identities continue from \((0,1]\) to all \(r>0\).

Equation (6) would bound the continued integral by

\[
3\,4^m r\int e^{-\pi E}\,d\nu=O_{m,\nu}(r),
\]

contradicting the exponential growth in (7). There is no positive representing measure for the full product-filter family on \(X_{m,g}\).

## Closure with the separate anchor

Nonrepresentation alone would not prove finite separation. The proposed use of the previously certified anchor supplies the missing compactness without an \(m\)-dependent gap threshold.

Let

\[
B(E,J)=\mathcal A_{1,1}(E,J).
\]

On all integer-spin primary labels with \(E\ge2\), the earlier five-angle certificate gives

\[
B(E,J)>\frac14e^{-\pi E}.
\tag{12}
\]

The needed upper bound on the enlarged null-spin domain is

\[
|B(E,J)|\le C e^{-\pi E/2}.
\tag{13}
\]

One must not replace its exponent by \(\pi\): the anchor's physical direct term is nonzero at some of the additional odd spins. Bound (13) follows from its bounded trigonometric multiplier and the faster crossed terms.

Enumerate the anchor and a countable dense set of parameters for \(\mathcal A_{m,r}\), with parameters approaching zero. If no finite signed separator exists on \(X_{m,g}\), finite-dimensional closed-cone separation supplies positive finite atomic measures \(\nu_n\) that approximate all first \(n\) vacuum moments. Weight them by the anchor:

\[
d\lambda_n=B\,d\nu_n.
\]

For \(g\ge2\), (12) holds on the whole domain, and the approximated anchor moment bounds the total masses of \(\lambda_n\). For each fixed observed \(r\), the negative part of \(\mathcal A_{m,r}/B\) is bounded on the compact interval below \(T_{m,r}\). Its signed moment and the anchor mass bound therefore bound its positive tail. Equation (5) gives

\[
\sup_{n\text{ sufficiently large}}
\int e^{-\pi rE}\,d\nu_n<\infty.
\tag{14}
\]

For tightness, choose an observed \(r'<1/2\). Equations (13)–(14) imply

\[
\lambda_n(E>R)
\le C e^{-\pi(1/2-r')R}
\int e^{-\pi r'E}\,d\nu_n\longrightarrow0
\tag{15}
\]

uniformly along the tail of the sequence. Bounded-energy subsets of \(X_{m,g}\) are compact by purity and spin integrality. Thus a subsequence converges weakly to a finite positive measure \(\lambda\), and \(d\nu=d\lambda/B\) is positive and Radon.

For each product-filter observation at \(r\), an observed \(r'<r\) gives uniform integrability through

\[
\int_{E>R}|\mathcal A_{m,r}|\,d\nu_n
\le B_{m,r}e^{-\pi(r-r')R}
\int e^{-\pi r'E}\,d\nu_n.
\tag{16}
\]

The same bounds pass to the limit using compactly supported continuous cutoffs. Hence every observed product-filter moment passes to \(\nu\). The anchor moment passes by (15), or equivalently by weak convergence of the tight finite measures \(\lambda_n\). Observed parameters approaching zero supply every Boltzmann moment of \(\nu\), and continuity in \(r\) extends the product-filter identities from the dense set to \((0,1]\). This constructs the forbidden representing measure and proves finite signed separation.

No positivity threshold \(T_{m,r}\) is imposed on the gap: it is used only to bound a compact negative part, where the separate anchor is strictly positive. This is why the final quantifiers are

\[
\forall A\ge1\quad\forall g\ge2\quad\forall m\in\mathbb Z_{\ge1}
\quad\exists\text{ a finite signed separator on }X_{m,g}.
\tag{17}
\]

The separator is allowed to contain \(B\) in addition to finitely many \(\mathcal A_{m,r}\). Dropping that separate observation is not justified by this proof.

## Omitted-tail criterion

The subsequently added report section, equations (16)–(19), also passes. Its constants give a sufficient complete contradiction, without claiming that the separation argument produces coefficients meeting that condition.

For each product filter, its physical multiplier is bounded by the angular total variation \(4^m\), its modular prefactor is at most \(R_{0,i}=(1+r_i^2)/r_i\), and every crossed decay rate is at least \(\pi r_i\ge t(r_i)\). Thus, on the entire pure primary support,

\[
|\mathcal A_{m,r_i}(E,J)|
\le4^m(1+\tfrac32R_{0,i})e^{-t(r_i)E}.
\]

For the anchor, its exact total variation is \((1+1/\sqrt2)^2<3\), its prefactor is at most two, and its direct decay rate is \(\pi/2\). Hence

\[
|B(E,J)|<12e^{-\pi E/2}\le16e^{-\pi E/2}.
\]

The proposed \(C_F\) is therefore valid, with a modest spare margin in the anchor term. With \(\beta=\min(\pi/2,t(r_1),\ldots,t(r_N))>0\), the complete combination obeys \(|\mathcal F|\le C_Fe^{-\beta E}\) at all allowed labels. This also proves absolute convergence of its primary action on every actual spectrum.

If the full vacuum is \(-v<0\), positivity on \(X_{g,m}\) forces the omitted odd-spin sum to be at most \(-v\). Those odd labels have \(|J|\ge2m+1\), so purity and the elementary split of the Boltzmann factor give

\[
\begin{aligned}
v
&\le\sum_{\text{omitted odd }\alpha}d_\alpha|\mathcal F(E_\alpha,J_\alpha)|\\
&\le C_Fe^{-\beta(2m+1)/2}
\sum_\alpha d_\alpha e^{-\beta E_\alpha/2}
=C_Fe^{-\beta(2m+1)/2}P_Z(\beta/2,\beta/2).
\end{aligned}
\]

The report enlarges the first displayed absolute sum to all \(|J|\ge2m+1\), which is also a valid upper bound. No assumption about the number or distribution of those spins enters.

The cited thermal-cap hypothesis is satisfied: with \(a=2A\) and \(\kappa a=g\), its condition \(a>1/(4\pi\kappa)\) is exactly \(g>1/(4\pi)\), already implied by \(g\ge2\). For clarity, put \(z=\beta/2\le\pi/4\) and

\[
M_{A,g}=
\frac{\left(4\pi A+\tfrac12+\frac{4\pi}{e^{2\pi}-1}\right)
e^{4\pi A}(1-e^{-2\pi})^2}{2\pi g-1/2}.
\]

The explicit upper bound used here is the \(0<z<2\pi\) branch of the cited formula:

\[
\mathcal B_{A,g}(z)=\frac{2\pi}{z}
\left[e^{8\pi^2A/z}(1-e^{-4\pi^2/z})^2
+M_{A,g}e^{-g(4\pi^2/z-2\pi)}\right]
-e^{2Az}(1-e^{-z})^2.
\]

Consequently \(C_Fe^{-\beta(2m+1)/2}\mathcal B_{A,g}(\beta/2)<v\) contradicts the exact spectral identity. This proves the proposed implication. It gives no bound on \(C_F/v\), no lower bound on \(\beta\), and no assurance that the finite-window separators satisfy the inequality as \(m\) grows.

The companion verifier was replayed with `uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/odd-null/verify.py` and exited zero with `PASS` at 120 decimal digits. Its checks corroborate the moment and vacuum normalization, and also reproduce the local-limit diagnostics audited separately by the limit reviewer. The omitted-tail estimate above is analytic; the verifier does not establish any coefficient-growth condition.

## Scope

The assertion applies separately at every real charge and every finite \(m\). Thus choosing any finite integer \(m=m(A,g)\) is allowed. The number and location of observations and the coefficient size can depend on all three parameters; no uniform bounds on them have been proved.

Taking \(m\to\infty\) does not produce a single functional nonnegative at every odd spin. The signed coefficient vectors and observation sets may change without any compactness or uniform total-variation bound. The original physical term is present outside \(\mathcal N_m\), and its sign in the resulting signed combination is uncontrolled. Consequently the result gives progressively larger exact spin domains, but does not establish an improved κ bound.

This review is analytic and does not rely on numerical sampling. Only this review file was written; no canonical file or commit was changed.
