# Signed shell extrapolation review

Date: 2026-09-22. Independent review of [shell-extrapolation-model.md](../output/shell-extrapolation-model.md), including the saturated-profile formulas (26)–(27). The source note was read without modification. A separate second audit checked the arithmetic, sign-count argument, and saturated-profile proof and reached the same conclusions.

## Conclusion

The model theorem passes review. For fixed \(m\ge0\) and \(1<X_0<A<B\), the minimum signed total variation and minimum bounded-density norm both have exponential rate
\[
\eta=\operatorname{arcosh}\frac{A+B-2X_0}{B-A}
\]
per matched order. The weighted dual and unique saturated alternating optimizer are established. The strict rational benchmark permits \(N=\lfloor23a/100\rfloor\) within the stated model envelope.

This does not establish a physical construction or a larger feasible κ. The weighted slope interval and transfer to physical windows of growing order remain open.

## Lower-bound audit

The substitution \(X=\cosh z\) and polynomial factorization (2)–(3) have the correct Jacobian and degree. The fixed denominator is positive. Polynomial containment justifies the upper estimate; the lower estimate separately constructs a member of the actual space \(V_N\).

The mixed orthogonality system (12)–(13) is nonsingular by sign counting. A nonzero homogeneous solution of degree at most m would require m sign-changing roots in \((-1,1)\) and another in \((1,A)\). The monic solution therefore has precisely the stated \(m+1\) simple roots.

The concentration argument is uniform in the moving roots: \((X-1)^m\le r_n(X)\le(X+1)^m\), and any fixed interval strictly between 1 and \(1+\varepsilon\) exponentially outweighs \([1+\varepsilon,A]\). Thus \(\xi_n\to1\). No uniform lower bound at \(X=1\) itself is needed.

Orthogonality removes every \(U_j\) with \(j<m\), so \(q_n=\pi_nQ_n\) lies in exactly the required consecutive-order span. The vanishing integral at A bounds the shell norm uniformly. Once \(\xi_n<(1+X_0)/2\), the source integral has one sign; its first interval of length \(1/n\) gives \(c n^{-1}e^{n\eta}\). The sufficiently-large-N qualification handles \(n=N-1\). Constants depend on fixed \(m,X_0,A,B\), not on N.

## Duality audit

The finite-dimensional evaluation functional is well-defined under both shell norms. Norm-preserving Hahn–Banach extension gives the exact formulas (9), with attaining measures by Riesz representation and attaining densities by \(L^1\) duality. Chebyshev extrapolation and the Markov-based polynomial \(L^\infty/L^1\) bound give (6)–(8), including endpoint maxima and the factor \((m+N+1)^2\).

For \(b_a=e^{aw(y(X))}\), applying the same argument to \(L^1(b_a\,dX)\) proves the exact weighted dual, attainment, and
\[
e^{-aw_{\max}}D_N\le W_{N,a}\le e^{-aw_{\min}}D_N.
\]
These are statements at every fixed \((a,N)\); no limit exchange is used.

## Sign and optimizer audit

The sign-count definition correctly allows null sets and zero gaps. Adding the negative source atom to a density with at most \(N-1\) switches creates at most N separators. The determinant witness changes sign exactly there and gives a strictly positive pairing, contradicting moment annihilation. Total positivity is required on the domain containing the source and shell; [finite-shell-moment.md](../output/finite-shell-moment.md) proves it for all \(X>1\).

A weighted dual maximizer exists on the finite-dimensional unit sphere. Its nonzero analytic representative has at most N distinct zeros by total positivity. Differentiating its weighted \(L^1\) norm is therefore valid by dominated convergence and proves exact feasibility of
\[
f_*=W_{N,a}b_a\operatorname{sgn}(v_*).
\]
Equality in the dual pairing forces every minimizing density to equal \(f_*\) almost everywhere. The sign-count lower bound and zero-count upper bound give exactly N interior switches. The first sign is positive, since otherwise adjoining the source atom would leave only N separators and reproduce the contradiction. Formula (27) follows. The unweighted case uses \(b_a=1\).

This proves uniqueness and sign switches without asserting simple analytic zeros. The source note preserves that distinction.

## Arithmetic audit

The energy map gives the stated \(X_0,A,B\). The maximum of \(F_\gamma\) occurs at \(y=\gamma/(1+\gamma)=1/5\), so the reserve extrema use the correct endpoints. Direct evaluation reproduces all five displayed decimals:
\[
(\eta,w_{\min},w_{\max},w_{\min}/\eta,w_{\max}/\eta)
=(2.58969824104398,\ 0.60796900465027,\ 0.61751221913812,\ 0.23476441965886,\ 0.23844948780178)
\]
to the shown precision.

Exact rational checks also pass. The arcosh-argument corner bound is \(2421/361<27/4\), with margin \(63/1444\). The Taylor polynomial is exactly \(11838590369/1750000000>27/4\). The reserve lower bound is exactly \(759409/1250000>3/5\), whereas \((23/100)(13/5)=299/500<3/5\). Each radical comparison is verified by squaring positive quantities.

This dependency-free check was executed successfully. The auxiliary π bound follows from Machin's formula and alternating-series bounds.

~~~sh
uv run --no-project python - <<'PY_CHECK'
from fractions import Fraction as F
from math import factorial
A, X, B = F(13417, 10000), F(10327, 10000), F(29, 20)
assert A*A > F(9, 5) and X*X < F(16, 15)
assert (A+B-2*X)/(B-A) == F(2421, 361) < F(27, 4)
p8 = sum(F(13, 5)**(2*k)/factorial(2*k) for k in range(5))
assert p8 == F(11838590369, 1750000000) > F(27, 4)
assert F(1833, 4000)**2 < F(21, 100)
assert F(31623, 100000)**2 > F(1, 10)
assert F(19365, 100000)**2 > F(3, 80)
assert 16*(F(1, 5)-F(1, 3*5**3))-4*F(1, 239) > F(157, 50)
lower = 4*F(157, 50)*(F(1833, 4000)+F(1, 10)-F(12747, 25000))
assert lower == F(759409, 1250000) > F(3, 5)
assert F(23, 100)*F(13, 5) == F(299, 500) < F(3, 5)
print('Exact rational certificate: PASS')
PY_CHECK
~~~

Finite arithmetic certifies these strict benchmark inequalities; the general theorem depends on the analytic arguments audited above.

## Physical scope

The strict inequality \(\theta\eta<w_{\min}\) absorbs all fixed polynomial factors for every sufficiently large a; \(\theta\eta>w_{\max}\) contradicts the total-variation lower bound. The intervening weighted interval and both boundary equalities remain undecided. The fixed coordinate Jacobian does not change either exponential conclusion.

The functions and source target are exact objects of the limiting model. [spatial-construction.md](spatial-construction.md), equations (25)–(27), establishes the physical accuracy exponent \(0.656314030320821\ldots\) for each fixed order. Its uniform extension to orders proportional to a remains unproved.

Physical transfer requires uniform control of actual window and vacuum-source errors after multiplication by exponentially large signed variation. Complete Schur-energy and threshold control, and the remaining spectral construction requirements, are also outstanding. The model theorem and optimizer structure pass review within this explicit scope.
