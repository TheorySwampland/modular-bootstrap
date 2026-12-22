# Uniform HMR hypergeometric limit

**Date:** 29 September 2026. **Scope:** an independent proof of the five fixed-argument large-parameter limits used in the round-16 and round-17 reports. This proves the hypergeometric lemma below; it does not certify the subsequent contour deformation, modular functional sign, or gap theorem.

## Statement

Write

$$
F_d(q)={}_3F_2(A,B,2d+\alpha;d+\beta,d+\gamma;q),
\qquad \eta=\beta+\gamma-\alpha-A-B.
$$

The five parameter rows in HMR equations (117) and (123), after removing the regularizing denominator gamma factors, are:

| Term | A | B | α | β | γ | η |
| --- | --- | --- | --- | --- | --- | --- |
| First beta | −1/2 | 3/2 | 3/2 | 1 | 2 | 1/2 |
| Second beta | 1/2 | 5/2 | 5/2 | 2 | 3 | −1/2 |
| First alpha-tilde | −1/2 | −1/2 | 3/2 | 2 | 2 | 7/2 |
| Second alpha-tilde | 1/2 | 1/2 | 5/2 | 3 | 3 | 5/2 |
| Third alpha-tilde | 3/2 | 3/2 | 7/2 | 4 | 4 | 3/2 |

The primary source is [HMR, arXiv:1905.01319v2](https://arxiv.org/html/1905.01319v2#S5.SS2); the HTML snapshot once stored here was replaced by a [source note](../../../input/arxiv/1905.01319v2/README.md). HMR uses the regularized hypergeometric function, so the statement below applies after multiplying that function by Γ(d+β)Γ(d+γ).

Let K be a bounded compact subset of the principal q-plane slit along [1,∞), with either or both boundary copies of that cut permitted, and assume its projection has positive distance from q=1. The value at q=0 is included by continuity. For each of the five rows, uniformly over q∈K and all sufficiently large **real** d,

$$
F_d(q)=1+\frac{AB(2d+\alpha)}{(d+\beta)(d+\gamma)}q+O_K(d^{-3/2}).
\tag{1}
$$

In particular, F_d(q)=1+O_K(d^{-1}). The constants may depend on the fixed compact K and the parameter row. They do not depend on d, and the finite list of rows permits common constants and a common lower threshold for d.

The phrase “away from q=1” is essential; it is not enough to remove the point while allowing K to accumulate there. No uniform estimate for q tending to infinity with d is asserted. Other sheets obtained by unbounded winding around q=1 are outside the statement.

## Shifted Barnes representation

Set σ=3/2 and

$$
J_d(s)=\frac{\Gamma(A+s)\Gamma(B+s)\Gamma(-s)}{\Gamma(A)\Gamma(B)}
\frac{\Gamma(2d+\alpha+s)}{\Gamma(2d+\alpha)}
\frac{\Gamma(d+\beta)\Gamma(d+\gamma)}
 {\Gamma(d+\beta+s)\Gamma(d+\gamma+s)}.
$$

For q off the positive real axis, choose θ=arg(−q)∈(−π,π). The representation is

$$
F_d(q)=1+\frac{AB(2d+\alpha)}{(d+\beta)(d+\gamma)}q
 +\frac1{2\pi i}\int_{\sigma-i\infty}^{\sigma+i\infty}J_d(s)(-q)^s\,ds.
\tag{2}
$$

Start with positive real A,B. The standard Barnes contour lies between the left numerator poles and the nonnegative integer poles of Γ(−s), as in [DLMF 16.5.1](https://dlmf.nist.gov/16.5.E1). Moving it right to σ crosses only the poles at 0 and 1. Their contributions are the displayed polynomial. The horizontal pieces vanish by the strict exponential decay when |θ|<π.

Continue the resulting identity in A and B into Re A>−σ, Re B>−σ. On the **already shifted** contour, Γ(A+s) and Γ(B+s) have no poles throughout this domain. Its integral converges locally uniformly in these parameters when |θ|<π, because the exponential decay dominates all parameter-dependent powers of |Im s|. The reciprocal gamma factors are entire, including at A=0 or B=0. Both sides of (2) are consequently holomorphic in this connected parameter domain, and analytic continuation proves (2) at A=−1/2 or B=−1/2. There is no extra residue at s=1/2: such poles were never crossed during this continuation of the shifted contour.

This procedure is preferable to pretending that an initial straight contour separates all poles after a numerator parameter has become negative. That latter claim would be false.

## Moderate imaginary part

The needed uniform gamma estimates follow from the sectorial Stirling expansion and its remainder, together with the fixed-shift gamma ratio estimate; see [DLMF 5.11](https://dlmf.nist.gov/5.11). All large moving arguments d+it and 2d+it lie in the closed right half-plane, strictly inside the permitted Stirling sector. Fixed shifts cause only uniform O(1/d) relative errors in the ratio calculation below.

For t≥0 set u=t/d. Separating the fixed shifts from the three large gamma factors gives

$$
\begin{aligned}
&\left|\frac{\Gamma(2d+\alpha+\sigma+it)}{\Gamma(2d+\alpha)}
\frac{\Gamma(d+\beta)\Gamma(d+\gamma)}
 {\Gamma(d+\beta+\sigma+it)\Gamma(d+\gamma+\sigma+it)}\right|\\
&\quad\le C d^{-\sigma}
 (1+u^2/4)^{d+(\alpha+\sigma)/2-1/4}
 (1+u^2)^{-d-(\beta+\gamma+2\sigma)/2+1/2}
 \exp\{t[2\arctan u-\arctan(u/2)]\}.
\end{aligned}
\tag{3}
$$

For example, the base ratio Γ(2d+it)Γ(d)²/[Γ(2d)Γ(d+it)²] supplies the exponents d−1/4 and −d+1/2. The remaining fixed shifts contribute

$$
2^\sigma d^{-\sigma}
\frac{|1+iu/2|^{\alpha+\sigma}}
 {|1+iu|^{\beta+\gamma+2\sigma}}.
$$

The fixed gamma factors satisfy

$$
|\Gamma(A+\sigma+it)\Gamma(B+\sigma+it)\Gamma(-\sigma-it)|
\le C(1+t)^{A+B+\sigma-3/2}e^{-3\pi t/2}.
$$

Using |(−q)^{σ+it}|≤|q|^σe^{πt} gives, for either sign of t and even at either cut boundary,

$$
|J_d(\sigma+it)(-q)^{\sigma+it}|
\le C|q|^\sigma d^{-\sigma}(1+|t|)^P(1+|t|/d)^R
e^{dG(|t|/d)},
\tag{4}
$$

where

$$
P=A+B+\sigma-\frac32=A+B,\qquad
R=\alpha-\beta-\gamma-\sigma+\frac12=\alpha-\beta-\gamma-1,
$$

$$
G(u)=\log\frac{1+u^2/4}{1+u^2}
-u\arctan(u/2)+2u\arctan u-\frac{\pi u}{2}.
$$

For all five rows R<0 and P≤3. Direct differentiation gives

$$
G(0)=0,\quad G'(\infty)=0,\quad
G''(u)=\frac6{(1+u^2)(4+u^2)}>0,
\quad G(1)=\log(5/8)-\arctan(1/2)<-0.9.
$$

Convexity on [0,1] bounds G above by its endpoint chord; positivity of G″ and G′(∞)=0 imply that G is decreasing thereafter. Thus

$$
G(u)\le-0.9\min(u,1),\qquad u\ge0.
\tag{5}
$$

Consequently the integral of (4) over |t|≤d is O_K(d^{-3/2}), since a fixed polynomial times e^{-0.9|t|} is integrable. Over d≤|t|≤d² it is at most O_K(d^{13/2}e^{-0.9d}), using the coarser bounds P≤3 and R<0. The exact polynomial exponent is immaterial.

Absolute integration of (4) over the entire remaining tail would be invalid for the second beta row. Its exponent at infinity is −η−1=−1/2. The following step supplies the needed conditional estimate.

## Far imaginary tail

Define

$$
C_d=\frac{\Gamma(d+\beta)\Gamma(d+\gamma)}
 {\Gamma(2d+\alpha)\Gamma(A)\Gamma(B)}.
$$

For t≥T=d² and d sufficiently large, sectorial Stirling expansion with its differentiated remainder gives

$$
J_d(\sigma+it)
=2\pi C_d\,e^{i\pi(\sigma-\eta/2)}
 e^{-\pi t}t^{-\eta-1}E_d(t),
\tag{6}
$$

with constants independent of d,t such that

$$
|E_d(t)|\le C,\qquad |E'_d(t)|\le C\frac{d^2}{t^2}.
\tag{7}
$$

Here is an explicit justification of the dependence on d in (7). For a real x with |x|≤C₀d and t≥d², expand the Stirling expression for log Γ(x+it) around it. The terms beyond

$$
(it+x-\tfrac12)\operatorname{Log}(it)-it+\tfrac12\log(2\pi)
$$

have magnitude O((1+x²)/t) and t-derivative O((1+x²)/t²). To see the remainder uniformly, use |x/t|≤C₀/d in the convergent expansion of Log(1+x/(it)); the omitted cubic and higher contributions are O((1+|x|³)/t²), whose derivatives are O((1+|x|³)/t³). The sectorial Stirling remainder is O(1/t), and its derivative is O(1/t²), also obtained directly from the corresponding digamma expansion. Apply this to the six gamma factors in J_d. The terms ±it(Log(±it)−1) cancel, while the remaining powers and constant phases give (6). The logarithm of E_d is O(d²/t), and its derivative is O(d²/t²). Since d²/t≤1, exponentiation gives (7). Negative t follows by complex conjugation because the parameters are real.

Also ordinary real Stirling gives

$$
|C_d|\le C\,4^{-d}d^{\beta+\gamma-\alpha-1/2}.
\tag{8}
$$

Put a_d(t)=t^{-η−1}E_d(t). Every row has η>−1. Therefore a_d(t)→0 and

$$
|a_d(T)|+\int_T^\infty|a'_d(t)|\,dt
\le C T^{-\eta-1}.
\tag{9}
$$

Indeed the derivative is bounded by C[t^{-η−2}+d²t^{-η−3}], and d²=T.

For q≠0 choose θ=arg(−q), allowing θ=±π at the positive-axis limits, and set

$$
p_+(q)=\pi+\theta-i\log|q|,\qquad
p_-(q)=\pi-\theta+i\log|q|.
$$

Both have nonnegative real part. For q∈K, there is b_K>0 with |p_±(q)|≥b_K: a zero could occur only at q=1, which K uniformly avoids; as q→0 their magnitudes diverge. Equations (6) and (−q)^{σ+it} reduce each far tail, up to a constant of magnitude ≤C|C_d||q|^σ, to

$$
\int_T^\infty e^{-p_\pm(q)t}a_d(t)\,dt.
$$

Integration by parts, with (9), proves

$$
\left|\int_T^\infty e^{-p_\pm(q)t}a_d(t)\,dt\right|
\le\frac{C T^{-\eta-1}}{|p_\pm(q)|}.
\tag{10}
$$

This remains valid when Re p=0 because a_d(t)→0 and a′_d is absolutely integrable. Together with (8), it makes each far tail O_K(4^{-d}d^M) for a fixed exponent M. In particular it is O_K(d^{-3/2}). The same integration-by-parts representation is continuous as Re p decreases to zero, by dominated convergence applied to its derivative integral. Thus the boundary integral equals the boundary value of the hypergeometric function, rather than an unrelated formal oscillatory expression.

Combining the three t-regions in (2) proves (1). At q=0 the formula follows by continuity and F_d(0)=1. On (0,1) the two positive-axis limits agree with the ordinary power-series branch; beyond 1 they represent the specified upper and lower cut values.

## Consequence and remaining obligation

The five-function assertion quoted in round 16 and round 17 is correct on the stated fixed compact domain. Negative half-integer numerator parameters and the conditional second-beta tail do not invalidate it. No integer restriction on d is needed.

To apply this lemma to HMR kernels, retain their regularizing gamma factors and rational prefactors exactly. Their hypergeometric argument is q=−1/[4z(z−1)]; q=1 corresponds to z=1/2, and q→∞ corresponds to z→0 or z→1. This lemma alone therefore supplies neither endpoint estimates nor uniform control in a shrinking neighborhood of z=1/2. A contour or saddle argument invoking it must separately demonstrate that its relevant argument set is fixed, bounded, and uniformly separated from q=1, or supply an additional estimate for the omitted region. Finite fixed compacts may be chosen very close to these excluded loci, but their constants must be fixed before d→∞.

For the physical contour inside Im z>0 there is no additional sheet obstruction. Since Im[z(1−z)]=Im z(1−2 Re z), its argument q is real only at Re z=1/2; there q=1/[1+4(Im z)²]∈(0,1). Thus the open upper z-half-plane maps into the principal slit q-plane. A starting real z₀<1/2 approaches the lower cut edge, while z₀>1/2 approaches the upper edge. This establishes branch compatibility for such contours; compactness and separation still need to be checked for the specific contour in use.

This proof reconstructs the mathematical lemma independently of the inaccessible Pro attachment. It does not attest to the exact arguments or software inside that attachment.

## Independent review

A separate reviewing agent checked the shifted-line continuation and the conditional tail first, then checked the complete moderate-t estimate (3)–(5). It independently obtained the far-tail constant phase exp[iπ(σ−η/2)], the derivative bound in (7), and the five (P,R) pairs (1,−5/2), (3,−7/2), (−1,−7/2), (1,−9/2), (3,−11/2). It also checked the d^(13/2)e^(−0.9d) intermediate-tail bound. No defect was found in the stated lemma. This is an analytic review, not a numerical certificate or a review of the downstream gap theorem.
