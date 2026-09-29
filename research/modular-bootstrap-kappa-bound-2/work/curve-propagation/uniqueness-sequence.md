# A rational sequence that determines full crossing

The full modular residual can be determined by one explicit rational sequence converging to the self-dual point. No two-dimensional dense sample set is required. The sequence lies on a smooth curve that is flat, but not real analytic, at its accumulation point. This distinction avoids the signed counterexample for any finite union of [horizontal curves and their modular images](curve-union.md).

Combined with positive integer compactness and one thermal cap, the sequence gives an exact finite-approximation criterion for the actual prescribed-vacuum problem at each fixed \(a,b>0\). It does not supply feasible approximants, a rate of reconstruction, or a new bound on \(\kappa_*\).

## Analytic uniqueness

Fix a positive rational \(\epsilon\), and put

\[
x_n=\frac{\epsilon}{n},\qquad
u_n=\epsilon 2^{-n^2},\qquad
z_n=x_n+i(1+\nu_n),\qquad n\ge1.
\tag{1}
\]

Every coordinate is rational. The points converge to \(i\), and

\[
\nu_n=o(x_n^m)\qquad\text{for every integer }m\ge0.
\tag{2}
\]

**Lemma.** Let \(R(x,y)\) be a complex-valued real-analytic function near \((0,1)\). If \(R(x_n,1+\nu_n)=0\) for infinitely many \(n\), then \(R\) is identically zero near \((0,1)\).

**Proof.** Write the convergent expansion

\[
R(x,1+u)=\sum_{j\ge0}f_j(x)u^j,
\tag{3}
\]

where the \(f_j\) are analytic near zero. If \(R\) is nonzero, there is a least \(j\) for which \(f_j\) is not identically zero. Factor

\[
R(x,1+u)=u^j\bigl(f_j(x)+uG(x,u)\bigr),
\tag{4}
\]

where \(G\) is analytic and bounded on a smaller neighborhood. For some integer \(m\ge0\) and complex \(c\ne0\),

\[
f_j(x)=cx^m+O(x^{m+1}).
\]

Along (1), the bounded remainder obeys \(\nu_nG(x_n,\nu_n)=o(x_n^m)\) by (2). Therefore

\[
R(x_n,1+\nu_n)
=c\nu_n^j x_n^m(1+o(1)),
\tag{5}
\]

which is nonzero for every sufficiently large \(n\). This contradicts the assumed infinite zero subsequence. The argument applies directly to complex coefficients; no parity or reality condition is required. \(\square\)

The points lie on the graph

\[
y=1+\phi(x),\qquad
\phi(x)=
\begin{cases}
\epsilon\exp[-(\log2)\epsilon^2/x^2],&x\ne0,\\
0,&x=0.
\end{cases}
\tag{6}
\]

This graph is regular and \(C^\infty\). Every derivative of \(\phi\) vanishes at zero, while \(\phi(x)>0\) for \(x\ne0\), so it is not real analytic there. Thus exact crossing on a segment of this single smooth curve also determines the full analytic residual. An ordinary horizontal analytic curve does not have this uniqueness property for general real-analytic functions.

## Fixed-parameter integer criterion

Use the shifted energy \(E=\widehat E\) and definitions

\[
\begin{aligned}
X_b&=\{(E,J):E\ge b,\ J\in\mathbb Z,\ |J|\le E\},\\
P_\mu(s)&=\int e^{-2\pi sE}\,d\mu(E,J),\\
V_a(x+iy)&=\sqrt y\,e^{2\pi ay}|1-e^{2\pi i(x+iy)}|^2,\\
F_{a,\mu}(x+iy)&=V_a(x+iy)
+\sqrt y\int e^{-2\pi yE+2\pi ixJ}\,d\mu(E,J),\\
R_{a,\mu}(z)&=F_{a,\mu}(z)-F_{a,\mu}(-1/z).
\end{aligned}
\tag{7}
\]

Fix \(a,b>0\). Choose \(t>1\) with

\[
q_b(t)=t e^{-2\pi(t-t^{-1})b}<1,
\qquad s=1/t<1,
\]

and define the finite canonical cap

\[
M=\frac{\sqrt t\,[V_a(it)-V_a(i/t)]}{1-q_b(t)}.
\tag{8}
\]

This cap is positive, and every exact target spectrum of gap \(b\) obeys \(P_\mu(s)\le M\), by the [two-temperature estimate](../../output/integer-compactness.md).

Choose the rational \(\epsilon>0\) in (1) so small that

\[
\frac1{1+\epsilon+\epsilon^2}>s.
\tag{9}
\]

Then all \(z_n\) lie in the convergence lens

\[
\Omega_s=\{z:\operatorname{Im}z>s,\ \operatorname{Im}(-1/z)>s\}.
\tag{10}
\]

Indeed \(1<\operatorname{Im}z_n\le1+\epsilon\) and \(|\operatorname{Re}z_n|\le\epsilon\), so

\[
\operatorname{Im}(-1/z_n)
=\frac1{\operatorname{Im}z_n+(\operatorname{Re}z_n)^2/\operatorname{Im}z_n}
\ge\frac1{1+\epsilon+\epsilon^2}>s.
\]

**Theorem.** The following are equivalent.

1. A spectrum in \(\mathcal U_{12a+1}\) has exact shifted gap \(b\).
2. For every integer \(N\ge1\), there is a finite nonnegative integer counting measure \(\mu_N\) on \(X_b\), containing an atom at energy exactly \(b\), for which

    \[
    P_{\mu_N}(s)\le M,\qquad
    \max_{1\le n\le N}|R_{a,\mu_N}(z_n)|\le1/N.
    \tag{11}
    \]

The same sufficient implication holds with any fixed finite cap in place of \(M\). Any fixed larger cap preserves equivalence because necessity still holds. More generally, strictly positive tolerances may vary with \(N,n\), provided they tend to zero for each fixed \(n\). Nonnegative tolerances with this limiting property still give sufficiency, but exact zero tolerances need not be attained by truncating an exact spectrum. No parity condition is imposed, and the gap atom need not be scalar or have total multiplicity one.

**Necessity.** Truncate an exact spectrum at a finite energy cutoff large enough to make its residual at the first \(N\) points at most \(1/N\). Absolute thermal convergence at those points and their S images permits this simultaneous finite choice. Truncation retains the first level, preserves integer multiplicity, and decreases the cap.

**Integer compactness.** From (11),

\[
\mu_N\{E\le L\}\le M e^{2\pi sL}.
\tag{12}
\]

Thus a diagonal subsequence converges vaguely to a locally finite nonnegative integer measure \(\mu\) on \(X_b\). The unit mass at the first level survives: only finitely many spins satisfy \(|J|\le b\), so first choose a subsequence with a common spin carrying a unit atom at \(b\), remove that unit, and extract the remaining integer measures. This is the compactness argument of the [integer criterion](../../output/integer-compactness.md), with no continuous or fractional spectral limit.

For every \(u>s\), positivity gives the uniform tail estimate

\[
\int_{E>L}e^{-2\pi uE}\,d\mu_N
\le M e^{-2\pi(u-s)L}.
\tag{13}
\]

Consequently the limiting primary transform converges absolutely at all \(u>s\), and the residuals converge locally uniformly on \(\Omega_s\). The pure support \(|J|\le E\) also gives local holomorphic convergence after independently complexifying \(x,y\): the chiral parameters \(y\pm ix\) and their inverses have real parts strictly above \(s\) in a sufficiently small complex neighborhood of every real point of the lens. Hence the limiting residual is real analytic there. Passing (11) to the limit gives \(R_{a,\mu}(z_n)=0\) for every \(n\).

**Analytic and positive propagation.** The analytic lemma gives \(R_{a,\mu}=0\) near \(i\). The lens \(\Omega_s\) is connected, so the real-analytic identity theorem gives zero residual throughout it. In particular, writing

\[
v_a(u)=e^{2\pi au}(1-e^{-2\pi u})^2,
\]

one obtains

\[
P_\mu(u)+v_a(u)
=u^{-1}\bigl[P_\mu(1/u)+v_a(1/u)\bigr]
\qquad(s<u<1/s).
\tag{14}
\]

The [positive Laplace continuation lemma](../uniform-crossing-control/local-criterion.md) now yields \(P_\mu(u)<\infty\) for every \(u>0\). Its essential argument is that if the positive transform had a positive convergence abscissa \(\sigma\), (14) would continue it analytically through \(\sigma\). Taylor expansion from \(u_0>\sigma\), with nonnegative alternating derivatives, and monotone convergence would then give a finite defining Laplace integral at a point below \(\sigma\), a contradiction. This step uses positivity, not just analytic continuation of a signed function.

The residual is therefore real analytic on all of \(\mathbb H\) and vanishes on an open neighborhood of \(i\); it vanishes everywhere. Integer spins give T invariance. Integer multiplicity, local finiteness, purity, the unique prescribed vacuum, and the exact first level survived the limiting procedure. This proves sufficiency. \(\square\)

## Resolution and quantifier

The result reduces an exact construction to countably many rational point values on one compact curve segment. It does not make the transverse information well conditioned. For example, take \(r>\epsilon\). In the bidisk \(|x|,|u|<r\), the analytic germ

\[
R_k(x,1+u)=(u/r)^k
\]

has supremum at most one, whereas its sampled values are

\[
R_k(x_n,1+\nu_n)=(\epsilon/r)^k2^{-kn^2}.
\tag{15}
\]

High transverse order can be nearly invisible at these nodes. This example concerns analytic conditioning; it is not asserted to be a physical crossing residual. The theorem is an exact limiting equivalence, with no finite-precision stopping rule or uniform modulus inferred from it.

For the problem's asymptotic quantifier, one must still choose each fixed real \(a\) and \(b=\kappa a\) first and solve every stage (11) with the same cap. Finite feasibility with a lower threshold \(a_0(N,\kappa)\) growing in \(N\) does not establish the required all-real-\(a\) family. The exact spectrum and \(\kappa_*\) remain unresolved by this criterion alone.
