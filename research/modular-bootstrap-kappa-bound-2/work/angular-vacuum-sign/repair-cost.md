# Vacuum cost of a moving angular repair

Date: 2026-09-29. This note permits both the angular positions and their mixing measure to depend arbitrarily on the fixed central charge. It proves a uniform vacuum-cost inequality for the positive endpoint construction, and uses it to test repair of the moving Gaussian filter. The result concerns this explicit repair cone, not all signed angular functionals or the existence of the spectra in [the problem](../../input/problem.md).

Write \(A=(c-1)/24\), \(\rho=\pi^2\), \(x=h-A\), \(y=\bar h-A\), \(E=x+y\), and \(J=x-y\). We work with \(A\ge1\).

## Moving endpoint family

For each \(L\in[\pi/2,\pi)\), set

\[
t=\sqrt{\pi L-L^2},\qquad c_L=\cos(L/2),\qquad \alpha_L=\tfrac12+c_L^2.
\]

Then \(0<t\le\pi/2\). The five-angle measure and its multiplier are

\[
d\nu_L=\alpha_L\delta_0-c_L(\delta_{L/2}+\delta_{-L/2})+\tfrac14(\delta_L+\delta_{-L}),\qquad
p_L(J)=(\cos(LJ/2)-c_L)^2.
\]

Thus \(p_L\ge0\) on every real spin, \(p_L(\pm1)=0\), and \(\|\nu_L\|_{\mathrm{TV}}=(1+c_L)^2<3\). At \(L=\pi/2\) this is the previously verified [five-angle kernel](../nonlocal-angular-dual/filter/finite-angle.md). Every finite \(L<\pi\) gives an exact crossing identity with absolute spectral swapping, by the same compact-contour argument.

For \(\theta\in\operatorname{supp}\nu_L\), define

\[
R_\theta=\frac{\rho t}{t^2+\theta^2},\qquad B_\theta=\frac{\rho\theta}{t^2+\theta^2},\qquad r_\theta=\frac\pi{\sqrt{t^2+\theta^2}}.
\]

Put \(R_0=\rho/t\), \(r_0=\pi/t\). The endpoint relation implies

\[
B_L=\pi,\qquad R_L=\frac{\pi t}{L}\ge t.
\]

The complete primary coefficient is

\[
\begin{aligned}
I_{k,L}(E,J)&=\int r_\theta e^{-kR_\theta E}\cos(kB_\theta J)\,d\nu_L(\theta),\qquad k\in\{1,4\},\\
\mathcal A_L(E,J)&=p_L(J)\mathbf1_{J\text{ odd}}e^{-tE}-I_{4,L}(E,J)+\frac{(-1)^J}{2}I_{1,L}(E,J).
\end{aligned}
\]

In particular the slow endpoint contribution to \(\mathcal A_L\) has positive coefficient at every integer spin. No uniform positivity threshold over \(L\to\pi\) is presumed or needed below.

The complete vacuum value, including the null-state factors, is

\[
K_L(A)=\int r_\theta\left[e^{8AR_\theta}\left|1-e^{-4R_\theta+4iB_\theta}\right|^2-\frac12e^{2AR_\theta}\left|1+e^{-R_\theta+iB_\theta}\right|^2\right]d\nu_L(\theta).
\]

The original vacuum correction is annihilated because its two angular frequencies are \(\pm1\). The exact identity has the sign convention \(\sum_\alpha d_\alpha\mathcal A_L(E_\alpha,J_\alpha)=K_L(A)\).

## Uniform vacuum lower bound

**Theorem.** For every \(A\ge1\) and every \(L\in[\pi/2,\pi)\),

\[
\boxed{K_L(A)>\frac{r_0}{4}e^{8AR_0}=\frac\pi{4t}e^{8\pi^2A/t}.}
\tag{1}
\]

This holds pointwise when \(L\) depends on \(A\), including arbitrarily rapid approach to \(\pi\).

**Proof.** The center ordinary-S term is positive and at least

\[
\tfrac12r_0e^{8AR_0}(1-e^{-4R_0})^2.
\]

The only negative ordinary-S atoms are the two at \(\theta=\pm L/2\). Since \(L\ge t\), their real rate satisfies

\[
\frac{R_{L/2}}{R_0}=\frac{t^2}{t^2+L^2/4}\le\frac45.
\]

Using \(r_\theta\le r_0\), \(|1-e^{-4R+4iB}|^2\le4\), and \(8c_L<6\), their combined absolute size is smaller than

\[
6r_0e^{8AR_0}e^{-8AR_0/5}.
\]

The whole subtracted second-cusp vacuum has absolute size at most \(2\|\nu_L\|_{\mathrm{TV}}r_0e^{2AR_0}<6r_0e^{2AR_0}\). The two outer ordinary-S atoms are nonnegative and may be omitted from a lower bound. Consequently

\[
\frac{K_L(A)}{r_0e^{8AR_0}}>\tfrac12(1-e^{-4R_0})^2-6e^{-8AR_0/5}-6e^{-6AR_0}.
\]

Here \(R_0\ge2\pi>6\). Since \(A\ge1\) and \(e>2\), the right side is strictly larger than

\[
\frac9{32}-\frac6{2^9}-\frac6{2^{36}}>\frac14.
\]

Indeed \(e^{-4R_0}<1/4\), \(8AR_0/5>9\), and \(6AR_0>36\). This proves (1).

## Bound for every positive mixture

Let \(\mu\) be any positive measure on \([\pi/2,\pi)\), possibly depending on \(A\), and suppose its complete vacuum cost is finite:

\[
V_\mu(A)=\int K_L(A)\,d\mu(L)<\infty.
\]

No assumption that \(\mu\) has finite support is made. Define the spin-one coefficient \(\mathcal R_\mu(E,1)=\int\mathcal A_L(E,1)d\mu(L)\). This integral converges absolutely, and

\[
\boxed{|\mathcal R_\mu(E,1)|\le18V_\mu(A)e^{-4\pi\sqrt{2AE}},\qquad E>0.}
\tag{2}
\]

**Proof.** The original physical term vanishes at spin one. For \(E\ge0\), each crossed real rate is at least \(R_L\ge t\), so

\[
|\mathcal A_L(E,1)|\le\frac32\|\nu_L\|_{\mathrm{TV}}r_0e^{-tE}<\frac92r_0e^{-tE}.
\]

Dividing by (1) gives

\[
\frac{|\mathcal A_L(E,1)|}{K_L(A)}<18e^{-tE-8\rho A/t}\le18e^{-2\sqrt{8\rho AE}}.
\]

The last inequality is arithmetic-geometric mean and is uniform over the entire moving family. Integration against the positive measure proves (2), including absolute convergence at this spin. This does not assert spectral swapping for every unbounded mixing measure: a proposed full functional still needs that separate property. The coefficient bound already applies to every measure with finite vacuum cost.

## Consequence for the negative-vacuum Gaussian

The [moving Gaussian calculation](moving-filter/REPORT.md) studies \(p_s(J)=(J^2-1)^2e^{-sJ^2}\) at symmetric original temperature \(t_0>0\). Its natural noncompact angular realization has a negative spin-one tail with

\[
\mathcal G_s(E,1)<0\quad\text{eventually},\qquad
\lim_{E\to\infty}\frac{\log|\mathcal G_s(E,1)|}{\sqrt E}=-\pi\sqrt{t_0/s}.
\tag{3}
\]

Fix any \(A\ge1\), \(s>t_0/(32A)\), a finite positive coefficient \(\lambda\), and a positive measure \(\mu\) with finite vacuum cost. Then

\[
\pi\sqrt{t_0/s}<4\pi\sqrt{2A},\qquad
\lambda\mathcal G_s(E,1)+\mathcal R_\mu(E,1)<0
\]

for every sufficiently large \(E\). Equation (2) decays strictly faster than the negative term (3), so no finite value of \(\lambda\), no charge dependence of the mixing measure, and no infinite positive mixture within this endpoint family repairs the coefficient tail. The test spin has strict purity for \(E>1\) and exceeds every finite proposed gap.

The threshold coincides exactly with the Gaussian realization's absolute-Fubini threshold: its crossed primary sums are absolutely interchangeable only when \(s<t_0/(32A)\). This coincidence comes from the same Cardy exponential scale. Outside that range, the unfavorable primary tail is an additional defect even if a different summation prescription were supplied; it must not be hidden by merely evaluating a finite vacuum integral.

## An admissible negative-vacuum scaling

The preceding strict-rate obstruction is outside the Gaussian's absolute-swapping region. There is also a genuine negative-vacuum family inside that region, for which a finite-energy version of the same repair-cost argument applies.

Fix \(T>0\), \(0<s<T/32\), and \(\kappa>0\). At each real \(A\), use the Gaussian filter at the moving temperature \(t_0=AT\), and write its complete coefficient and vacuum as \(\mathcal G_A\) and \(K_G(A)\). The exact Gaussian swapping criterion is satisfied because \(s<t_0/(32A)=T/32\). Then

\[
\boxed{\lim_{A\to\infty}A K_G(A)=-\frac{2\pi}{T}e^{2\rho/T}<0,}
\tag{4}
\]

and at the allowed spin-one label at the proposed gap,

\[
\boxed{\lim_{A\to\infty}A\mathcal G_A(2\kappa A,1)=-\frac\pi T\left[e^{-8\rho\kappa/T}+\frac12e^{-2\rho\kappa/T}\right]<0.}
\tag{5}
\]

Thus the vacuum sign can be made favorable while retaining a fully swappable exact modular functional. Its defect is an explicitly negative primary coefficient at the gap.

**Proof of the limits.** The real signed angular density is

\[
w_s(\theta)=(\partial_\theta^2+1)^2\left[(4\pi s)^{-1/2}e^{-\theta^2/(4s)}\right].
\]

It is integrable, has \(\int w_s= p_s(0)=1\), and annihilates the two original vacuum frequencies \(\pm1\). Put \(z=AT+i\theta\), \(\bar z=AT-i\theta\). For each fixed \(\theta\),

\[
A\frac\pi{|z|}\longrightarrow\frac\pi T,\qquad
A\operatorname{Re}(\rho/z)\longrightarrow\frac\rho T.
\]

The ordinary-S null factor obeys \(|1-e^{-4\rho/z}|\le(4\rho/|z|)e^{4\rho/|z|}=O(A^{-1})\), uniformly in \(\theta\). Its full vacuum contribution is therefore \(O(A^{-3})\). The subtracted second-cusp null factor tends to four, giving (4). Dominated convergence is justified by \(A\pi/|z|\le\pi/T\), \(A\operatorname{Re}(\rho/z)\le\rho/T\), and the integrability of \(|w_s|\). The original vacuum-null correction is exactly zero before taking a limit; it is not approximated by a small term.

For the primary in (5), let \(E=2\kappa A\), \(J=1\). The direct term vanishes exactly. For each \(q\in\{\rho,4\rho\}\), its crossed angular integral satisfies

\[
\lim_{A\to\infty}A I_q(2\kappa A,1)=\frac\pi T e^{-2q\kappa/T}.
\]

The phase tends to zero, and the absolute primary exponential is at most one. The same Gaussian integrable majorant proves this limit. The complete coefficient is \(-I_{4\rho}-I_\rho/2\), yielding (5). These are limits over all positive real \(A\), with no arithmetic subsequence.

**Corollary.** For every fixed \(T,s,\kappa\) as above and all sufficiently large real \(A\), no combination

\[
\lambda_A\mathcal G_A(E,J)+\int\mathcal A_L(E,J)\,d\mu_A(L),\qquad \lambda_A>0,
\]

with a positive measure \(\mu_A\) and finite vacuum cost can simultaneously have negative complete vacuum and be nonnegative on every allowed primary with \(E\ge2\kappa A\).

Indeed, negative complete vacuum would force \(V_{\mu_A}(A)<\lambda_A|K_G(A)|\). Equation (2), at \(E=2\kappa A\), would then give

\[
\begin{aligned}
\lambda_A\mathcal G_A(2\kappa A,1)+\mathcal R_{\mu_A}(2\kappa A,1)
&\le\lambda_A\left[\mathcal G_A(2\kappa A,1)+18|K_G(A)|e^{-8\pi A\sqrt\kappa}\right]\\
&<0
\end{aligned}
\]

for all sufficiently large \(A\), by (4)–(5). Both coefficients and every location in \(\mu_A\) may depend arbitrarily on \(A\); the factor \(\lambda_A\) cancels from the comparison. The witness is strictly pure once \(2\kappa A>1\). This rules out the proposed positive repair mechanism for every fixed positive gap ratio, not merely for a sampled range of ratios.

## Remaining possibility

This proof excludes positive combinations of this entire moving endpoint family as repairs in the stated regime. It permits arbitrary charge dependence and infinitely many locations, so the earlier fixed-observation theorem is not its premise. It does not exclude signed endpoint weights with cancellation of the large vacuum cost, a different contour whose crossed rates and phases have another relation, or an entire Gaussian measure with an independently favorable four-term vacuum value and globally controlled primary coefficient. The boundary value \(s=t_0/(32A)\) is not decided by comparing exponential rates alone. No new κ bound follows.

## Verification

The complete proof, including the admissible scaling (4)–(5) and its uniform repair corollary, passed [independent review](repair-review.md). The [verifier](verify_repair.py) checks the exact rational margin in (1), the Gaussian mass and null frequency, and both scaling limits by 70-digit quadrature at three central charges. Its [saved output](repair-verification.json) reports `PASS`. Run it from the repository root with

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/verify_repair.py
```

The numerical values supplement the analytic dominated-convergence and uniform-mixture proofs; they do not establish the all-large-real-charge quantifier.
