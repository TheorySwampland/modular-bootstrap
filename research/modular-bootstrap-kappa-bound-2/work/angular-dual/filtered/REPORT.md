# Positive filtered-mixture obstruction

Date: 2026-09-29. Scope: the second-order parity filter \(\mathcal L=(\partial_u-\partial_v)^2-1\), its polynomial extension with a common odd zero, and the stated second-/third-cusp extension, with arbitrary positive temperature pairs and arbitrary finite positive weights. This result concerns pointwise primary positivity on the spectral domain of [the problem](../../../input/problem.md), not the existence of modular spectra. It changes no κ bound.

For the fixed second-order filter, every nonzero finite positive combination of the complete filtered parity kernels has a negative tail on an allowed scalar or spin-one ray. In particular, adding one positive cold-temperature test cannot repair the negative-vacuum hot-temperature test, regardless of its vacuum cost. The obstruction already follows from the two spins to which the physical filtered odd-spin sum assigns zero weight. In the polynomial extension, spin one is replaced by the common odd null spin.

## Definition

Use the notation and exact crossing derivation in [the parity calculation](../../angular-obstruction/parity/REPORT.md). Put \(\rho=\pi^2\), \(r=\pi/\sqrt{uv}\), and

\[
\begin{aligned}
H_\rho(x,y;u,v)
={}&\left(-\frac1{2u}+\frac1{2v}
+\frac{\rho x}{u^2}-\frac{\rho y}{v^2}\right)^2
+\frac1{2u^2}+\frac1{2v^2}
-\frac{2\rho x}{u^3}-\frac{2\rho y}{v^3}-1,\\
\mathcal A_2(x,y;u,v)
={}&(J^2-1)\mathbf1_{J\text{ odd}}e^{-ux-vy}
-r e^{-4\rho(x/u+y/v)}H_{4\rho}(x,y;u,v)\\
&+\frac{(-1)^Jr}{2}e^{-\rho(x/u+y/v)}H_\rho(x,y;u,v),
\qquad J=x-y\in\mathbb Z.
\end{aligned}
\tag{1}
\]

The crossing identity is \(\sum_\alpha d_\alpha\mathcal A_2(x_\alpha,y_\alpha;u,v)=K_2(u,v)\). All variables below satisfy \(x,y\ge0\), the boundary-inclusive purity condition. A lower dimension gap has the form \(x+y\ge G\), with any finite \(G\).

## Theorem

Let \(n\ge1\), \(w_i>0\), and \(u_i,v_i>0\). Define

\[
\mathcal F(x,y)=\sum_{i=1}^n w_i\mathcal A_2(x,y;u_i,v_i).
\]

There exists \(J\in\{0,1\}\) such that

\[
\mathcal F(T+J,T)<0
\quad\text{for every sufficiently large real }T.
\tag{2}
\]

Consequently, \(\mathcal F\) is not nonnegative on the full allowed primary domain above any finite dimension gap. The temperatures and weights can depend on a central charge, a proposed gap, or a small parameter: the conclusion applies separately to every finite instantiated combination.

**Proof.** For \(J=0\) and \(J=1\), the first term in (1) is exactly zero. Write

\[
\begin{aligned}
d_i&=\rho(u_i^{-2}-v_i^{-2}),\\
b_{i,J}&=\rho J u_i^{-2}-\tfrac12u_i^{-1}+\tfrac12v_i^{-1},\\
m_i&=\rho(u_i^{-1}+v_i^{-1}),\qquad
m=\min_i m_i,\qquad I=\{i:m_i=m\}.
\end{aligned}
\]

Direct substitution gives the exact polynomial

\[
\begin{aligned}
H_\rho(T+J,T;u_i,v_i)
={}&d_i^2T^2
+\left[2d_i b_{i,J}-2\rho(u_i^{-3}+v_i^{-3})\right]T\\
&+b_{i,J}^2+\tfrac12(u_i^{-2}+v_i^{-2})
-2\rho J u_i^{-3}-1.
\end{aligned}
\tag{3}
\]

The cusp term with \(H_\rho\) has radial exponential factor \(e^{-m_iT}\) times the constant \(e^{-\rho J/u_i}\). Every zero-cusp term with \(H_{4\rho}\) has radial rate \(4m_i\ge4m>m\). The finite collection of terms with \(m_i>m\), and all zero-cusp terms, are therefore negligible against \(T^k e^{-mT}\) for either \(k=1\) or \(k=2\).

Suppose first that \(u_i\ne v_i\) for at least one \(i\in I\). Then \(d_i^2>0\) for every asymmetric pair, while a symmetric pair contributes no quadratic term. Taking \(J=1\) in (1) and (3) gives

\[
\mathcal F(T+1,T)
\sim
-\frac12
\left[\sum_{i\in I}w_i r_i e^{-\rho/u_i}d_i^2\right]
T^2e^{-mT}<0.
\tag{4}
\]

The bracket is strictly positive. Positive weights preclude cancellation even if asymmetric and symmetric pairs share the minimum rate.

Suppose instead that every \(i\in I\) is symmetric, \(u_i=v_i=z_i\). Equation (3) at \(J=0\) reduces to

\[
H_\rho(T,T;z_i,z_i)=-\frac{4\rho}{z_i^3}T+\frac1{z_i^2}-1.
\]

Taking \(J=0\) in (1) yields

\[
\mathcal F(T,T)
\sim
-2\rho
\left[\sum_{i\in I}\frac{w_i r_i}{z_i^3}\right]
Te^{-mT}<0.
\tag{5}
\]

Again the bracket is strictly positive. These two cases exhaust the possibilities. Both test rays have integer spin, strict purity for \(T>0\), and \(x+y=2T+J\to\infty\), so they exceed every finite gap. This proves (2). ∎

## Polynomial extension

The same conclusion holds for different polynomial filters, provided they share one odd null spin. More precisely, replace \(\mathcal A_2\) in term \(i\) by the complete parity kernel \(\mathcal A_{p_i}\) from the earlier parity calculation, where each \(p_i\) is nonzero and nonnegative on every signed odd integer. Suppose there is an odd integer \(J_*\) such that \(p_i(-J_*)=0\) for every \(i\). Then every finite positive combination has a negative tail at either spin zero or spin \(J_*\), at arbitrary positive temperature pairs. In particular this covers different vacuum-annihilating filters \(p_i(1)=p_i(-1)=0\), with unrestricted and unequal degrees.

**Proof.** Each \(p_i\) has even degree \(2k_i\ge2\) and positive leading coefficient \(c_i\). For fixed integer \(J\), let

\[
H_{p,\rho}(T+J,T;u,v)
=\frac{p(D)g_\rho}{g_\rho},\qquad
g_\rho=(uv)^{-1/2}e^{-\rho((T+J)/u+T/v)}.
\]

At an asymmetric pair, the unique leading term comes from choosing \(D\log g_\rho\) in every differentiation, so

\[
H_{p_i,\rho}
=c_i[\rho(u_i^{-2}-v_i^{-2})]^{2k_i}T^{2k_i}
+O(T^{2k_i-1}).
\tag{6}
\]

At a symmetric pair \(u_i=v_i=z_i\), the odd logarithmic derivatives \(D^j\log g_\rho\) are \(O(1)\) and the even ones are \(O(T)\). In particular, \(D^2\log g_\rho=-4\rho T/z_i^3+O(1)\). In the complete Bell polynomial for \(D^{2k_i}g_\rho/g_\rho\), the unique contribution of degree \(k_i\) in \(T\) is the product of \(k_i\) second logarithmic derivatives. Its multiplicity is \((2k_i-1)!!\). Lower derivative orders have degree at most \(k_i-1\). Thus

\[
H_{p_i,\rho}
=c_i(-1)^{k_i}(2k_i-1)!!
\left(\frac{4\rho}{z_i^3}\right)^{k_i}T^{k_i}
+O(T^{k_i-1}).
\tag{7}
\]

Use the same minimum-rate set \(I\) as in the theorem. For \(i\in I\), define the effective radial degree \(d_i=2k_i\) at an asymmetric pair and \(d_i=k_i\) at a symmetric pair. Set \(M=\max_{i\in I}d_i\). If \(M\) is even, every term of degree \(M\) in (6)–(7) has positive leading coefficient, and choose \(J=J_*\); the physical term vanishes and the parity-cusp sign is negative. If \(M\) is odd, no asymmetric pair attains degree \(M\), every leading diagonal coefficient is negative, and choose \(J=0\); again the physical term vanishes, and now the parity-cusp sign is positive. Positive weights prevent cancellation in both cases. The remaining terms have lower degree or strictly faster exponential decay, exactly as before. For negative \(J_*\), take \(T>-J_*\) to maintain strict purity. ∎

### Third-cusp extension

The polynomial result also applies to arbitrary finite positive mixtures of the second- and third-cusp kernels \(\mathcal A_{q_i,p_i}\), \(q_i\in\{2,3\}\), in [the third-cusp calculation](../cusp/REPORT.md), provided the common null spin \(J_*\) is coprime to six. The common choice \(J_*=1\) or \(J_*=-1\) suffices; thus all the vacuum-annihilating filters above are covered. Here only the even degree and positive leading coefficient of each \(p_i\), together with the common null, are needed from the polynomial assumptions.

To verify this extension, replace each cusp rate by \(m_i=\rho_{q_i}(u_i^{-1}+v_i^{-1})\), with \(\rho_q=4\pi^2/q^2\). Each zero-cusp rate is \(q_i^2m_i\ge4m\), where \(m=\min_i m_i\). Equations (6)–(7) retain their signs after replacing \(\rho\) by \(\rho_{q_i}\); the positive cusp prefactors \(c_{q_i}r_{q_i}\) do not change them. At \(J=0\), each original projector vanishes and each cusp cosine is one. At the common null \(J_*\), each physical coefficient again vanishes, while \(\cos(2\pi J_*/2)=-1\) and \(\cos(2\pi J_*/3)=-1/2\). The same maximum-effective-degree argument therefore proves a strictly negative leading term. No condition on \(u_iv_i\) is needed. A general odd common root divisible by three does not supply these cosine signs, so it is not included in this mixed-cusp corollary.

## Application

The hot path in the earlier parity calculation is \(u\to0^+\), \(v=e^{\lambda/u}\), with fixed \(A=(c-1)/24>0\) and \(\lambda>3A\pi^2\). Its transformed-vacuum term is negative for sufficiently small \(u\). For every positive cold pair \((s,t)\) and every \(b>0\), the candidate

\[
\mathcal A_2(\cdot;u,v)+b\mathcal A_2(\cdot;s,t)
\]

fails all-primary nonnegativity by the theorem. This statement is independent of the sign of \(K_2(u,v)+bK_2(s,t)\), and requires neither a lower bound on \(A\) nor a comparison of vacuum costs. It also covers any finite number of positive repairs and arbitrary temperatures on either side of \(uv=\pi^2\).

The earlier polynomial-filter tail theorem remains useful for filters without a common odd zero. The present result removes the temperature-product restriction for the stated families by using their common null physical weights. It does not exclude signed combinations, infinite temperature mixtures, or combinations with other modular equations. The test rays are candidate primary labels, not constructed modular spectra. No contradiction to the target spectral class follows from this obstruction to a proposed dual certificate.

## Verification

The [verification script](verify.py) checks (3) symbolically and samples the normalized asymptotics (4) and (5). It also differentiates the logarithmic kernel before setting the temperatures equal and checks the diagonal Bell-polynomial leading coefficient in (7) through derivative degree eight. The numerical examples include a single asymmetric pair, an asymmetric pair tied with a symmetric minimizer, a symmetric minimizer with faster asymmetric terms, and a hot pair supplemented by a cold symmetric pair. Numerical samples and the finite-degree checks diagnose implementation; the finite exponential-polynomial proof establishes the theorem and corollaries for every stated parameter.

Run `uv run research/modular-bootstrap-kappa-bound-2/work/angular-dual/filtered/verify.py` from the repository root. The executable result is recorded in [verification.json](verification.json).

The independent `mixture_review` reviewer checked the initial second-order theorem, exact constants, tied-rate cases, quantifiers, and script, then replayed the verifier successfully; its [persistent review](review.md) records a passed verdict for that scope. A second independent reviewer, `cold_pair/raw_review`, likewise read the initial report and script, replayed the verifier with exit zero, and found no missing assumption or sign defect. The same second reviewer then independently checked the varying-polynomial and mixed-cusp extensions, as recorded in [extension-review.md](extension-review.md). No review asserts a new κ bound.
