# Independent endpoint-design review

Date: 2026-09-29. Reviewer: `/root/upper_bound_audit`. **Verdict: PASS for the exact finite-band construction and the specified finite-dictionary obstruction.** Neither result supplies full-support positivity or a new bound on κ. The complete [report](REPORT.md) and the independent Arb certificate source were read; the certificate replay passed at 512-bit precision.

## Continuous finite band

The exact kernel, parity sign, complete four-term vacuum, and normalization agree with the prior endpoint identity. For the cold node \(r_c=1/10\), the sum of absolute prefactors is bounded by

\[
4+\tfrac32(\tfrac32)(10.1)+3(2.1)+\tfrac34(1.01)<40.
\]

Every crossed rate exceeds \(t_c\), proving the stated upper bound uniformly in every integer spin. For the warm node \(r_w=3/20\), the physical source is nonnegative. The slow crossed term is \(R_{Lw}e^{-d_wE}/4\) at every integer spin because its two parity signs cancel. Each remaining relative exponent exceeds one, and their absolute coefficient sum is less than

\[
\tfrac32(\tfrac32)(7)+3(2)+\tfrac12(2)=22.75<24.
\]

Thus \(A_{r_w}>e^{-d_wE}/8\) for \(E\ge80\). These bounds hold across the continuous energy band, independently of any sampling rule.

The complete vacuum estimate \(|F_A(z,\theta)|\le6e^{8Az}\) follows from bounding its first descendant factor by four and its second by four before multiplying by one half. The previous positive-vacuum lower bound at the cold node, and the warm prefactor sum, give \(K_w/K_c<40e^{8A(q_w-q_c)}\). The exact arithmetic is

\[
\frac{(d_w-t_c)100}{\pi}=\frac{515}{101},\qquad
\frac{8(q_w-q_c)}\pi=-\frac{394}{15},\qquad
-\frac{394}{15}+\frac{515}{101}=-\frac{32069}{1515}.
\]

The chosen \(\epsilon\) is therefore positive and below one half at every real \(A\ge100\). Its positive term contributes at least \(80e^{-t_cE}/K_c\) throughout \(g\le E\le100A\), while the negative term has magnitude at most \(40e^{-t_cE}/K_c\). The displayed strict lower bound and vacuum equal to minus one follow. The exact symbolic form of the coefficients is essential; replacing \(b_c\) by minus one would change that exact normalization.

At fixed scalar spin, both endpoint kernels have leading coefficient \(R_L/4>0\), with rates \(d_c<d_w\). The smaller-node negative term consequently wins at sufficiently high energy. Their crossover has leading coefficient

\[
\frac{100(d_w-t_c)}{d_w-d_c}=\frac{10300}{101}
\]

and the stated logarithmic constant. The remainder and its energy derivative are exponentially small there, because each scalar kernel is a finite exponential sum with a strictly separated next rate. This justifies a nearby simple zero and the claimed exponential error as \(A\to\infty\). The construction is a rigorous example of finite-band success followed by a negative tail.

## Exact finite dictionary

The certificate reconstructs all seven rational endpoint parameters and physical sample labels exactly. Every sample has integer spin and \(E\ge\max(80.38,|J|)\). The extracted scalar factors in the implementation are positive, so they do not alter any row inequality. Arb encloses each complete vacuum and row denominator strictly above zero.

The verified linear solve encloses the exact solution of \(M^{\mathsf T}\lambda=\mathbf1\) with every component strictly positive. Thus any real coefficient vector nonnegative on those seven physical rows has \(\sum_i b_i=\lambda^{\mathsf T}Mb\ge0\). It cannot have negative vacuum. The implication uses no coefficient norm restriction and extends from the seven rows to the full physical domain only in this necessary direction. It is specific to those seven nodes at \(A=100\); it does not exclude other endpoint locations, additional angular degrees, or a thermal addition.

Replay from the repository root:

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/full-spin-separation/design/certify-near-one.py
```

The replay exited zero with `passed: true`, strictly positive exact-solution enclosures, and residual enclosures containing zero. The floating-point LP outputs and high-precision sampled margins remain diagnostic records; the claims approved here use the analytic band proof and the rigorous Arb solve.
