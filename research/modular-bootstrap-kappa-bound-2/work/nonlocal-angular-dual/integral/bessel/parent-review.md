# Independent review of the eventual-sign obstruction

Date: 2026-09-29. Reviewer: the Bessel-transform subagent. Verdict: the parent investigator's diagonal signed-integral no-go is correct under the explicit conditions below. This review derives its exact scalar and spin-one identities independently and distinguishes eventual negativity from an arbitrarily high negative sequence.

Let \(w:(0,\infty)\to\mathbb R\) be measurable, have unbounded essential support, and satisfy

\[
\int_0^\infty |w(t)|t^n\,dt<\infty
\quad\text{for every integer }n\ge-5.
\tag{1}
\]

Assume that \(w\) is eventually nonnegative or eventually nonpositive and is not zero almost everywhere on every sufficiently far tail. The additional absolute swapping condition for the full modular spectrum is needed to use the integrated identity as a dual certificate. It is not needed for the pointwise kernel obstruction proved here. The explicit gamma/Laurent weights in [the Bessel calculation](REPORT.md) satisfy both conditions when its displayed strict exponential inequalities hold.

Define

\[
Q_J(E)=\int_0^\infty w(t)\frac\pi t e^{-\rho E/t}
\left(\frac{\rho^2J^2}{t^4}+\frac1{t^2}-\frac{2\rho E}{t^3}-1\right)dt,
\qquad \rho=\pi^2.
\tag{2}
\]

The complete second-order kernel at fixed spin has the exact form

\[
F_2(E,J)=(J^2-1)\mathbf1_{J\text{ odd}}
\int_0^\infty w(t)e^{-tE}\,dt
-Q_{4J}(4E)+\frac{(-1)^J}{2}Q_J(E).
\tag{3}
\]

The index \(4J\) is essential: squaring it produces the factor \((4\rho)^2J^2\) in the ordinary \(S\)-crossed multiplier. Thus

\[
F_2(E,0)=\frac12Q_0(E)-Q_0(4E),
\qquad
F_2(E,1)=-\frac12Q_1(E)-Q_4(4E).
\tag{4}
\]

## Sign and decay lemma

If \(w\) is eventually nonnegative, then for every fixed integer \(J\), \(Q_J(E)<0\) for all sufficiently large \(E\). Indeed choose \(R\) beyond the sign-change region and so large that

\[
\rho^2J^2/t^4+t^{-2}\le\tfrac12\qquad(t\ge R).
\]

The multiplier in (2) is then at most \(-1/2\) on that whole tail, uniformly for \(E\ge0\). Unbounded essential support supplies a bounded positive-mass block \([T_1,T_2]\), with \(T_1>R\), on which \(w\ge0\), and

\[
\int_{T_1}^{T_2}w(t)\frac\pi{2t}\,dt=:b>0.
\]

Its contribution to (2) is at most \(-b e^{-\rho E/T_1}\). By (1), the absolute contribution from \((0,R)\) is at most \(C(1+E)e^{-\rho E/R}\). The positive-mass block decays strictly more slowly, and the rest of the tail is nonpositive. This proves the claimed strict eventual sign. Replacing \(w\) by \(-w\) proves eventual positivity of \(Q_J\) when \(w\) is eventually nonpositive.

For every integer \(N>0\),

\[
Q_J(E)=O_{N,J}(E^{-N})\qquad(E\to\infty).
\tag{5}
\]

To verify (5), use \(e^{-z}\le C_Nz^{-N}\) for the three terms independent of \(E\), and use the exponent \(N+1\) for the term proportional to \(E\). All resulting absolute moments occur among (1). Constants may depend on the fixed weight, order, and spin; no uniformity in those parameters is required.

## Obstruction

If the tail of \(w\) is nonpositive, the lemma gives \(Q_1(E)>0\) and \(Q_4(4E)>0\) eventually. The second identity (4) is therefore strictly negative eventually.

If the tail of \(w\) is nonnegative, set \(a(E)=-Q_0(E)>0\) above a fixed threshold. Suppose the scalar kernel were nonnegative above some finite gap. Its first identity (4) would force

\[
a(4E)\ge\tfrac12a(E)
\]

for every sufficiently large \(E\). Starting from any such \(E_0\), iteration gives

\[
a(4^nE_0)\ge2^{-n}a(E_0)>0.
\]

But (5), already with \(N=1\), gives \(a(4^nE_0)\le C4^{-n}E_0^{-1}\), a contradiction for large \(n\). Hence the scalar kernel is negative at arbitrarily large energies. The argument does not by itself establish negativity at every sufficiently large energy; the Bessel family has that stronger asymptotic property separately.

Both tested rays have \(x=(E+J)/2>0\), \(y=(E-J)/2>0\) above \(E>|J|\), so the sign obstruction survives strict purity and any fixed gap. The conclusion is a no-go for this diagonal filtered functional class, not a no-go for the modular spectrum. In particular an admissible diagonal weight that could evade it must have tail signs that never settle, or fail one of the stated regularity conditions. This latter observation is necessary, not an existence result for oscillatory weights.

## Full report review

The reviewer subsequently read the complete shared [parent report](../REPORT.md), including its stronger exponential swapping hypothesis, arbitrary-signed necessary conditions (5a)–(5b), exact vacuum formula, two-variable transformation, and density-sign no-go. All are correct as stated. The following points were checked explicitly.

* The thresholds \(\alpha>8A\), \(\beta>8\rho A\) in the parent's exponential integrability condition absorb the primary moments and the slow crossed absolute sum. At small temperature the diagonal spectral cost is \(e^{8\rho A/t}\); at large original temperature the parity-cusp absolute cost is \(e^{8At}\). Strict margins absorb derivatives and polynomial factors. This verifies full absolute swapping, rather than vacuum convergence alone.
* Differentiating \(L(E)=\pi\int w(t)t^{-1}e^{-\rho E/t}dt\) gives \(Q_J=\rho^{-2}(J^2L^{(4)}+L''+2EL''')-L\), with a positive sign on \(2EL'''\). Scalar positivity and rapid decay yield \(Q_0(E)\ge2Q_0(4E)\ge0\). Combining the spin-one inequality with \(Q_4(4E)=Q_0(4E)+16\rho^{-2}L^{(4)}(4E)\) yields precisely the coefficient \(32\) in (5b).
* The exact vacuum is the negative of the four signed vacuum coefficients. At diagonal temperatures the two spin-one terms agree, so it is \(-F(-2A,0)+2F(1-2A,1)-F(2-2A,0)\). No original vacuum correction survives the filter.
* In two variables, the cusp substitution \((u,v)\mapsto(\rho/u,\rho/v)\) transforms the factor \(\pi/\sqrt{uv}\) and its Jacobian into \(\pi^3(uv)^{-3/2}\). For the ordinary modular operator the coefficient is \(2\pi/\sqrt{uv}\), giving \(8\pi^3(uv)^{-3/2}\) under inversion by \(4\rho\). The complete kernel contains one half of that ordinary operator. This checks every factor of two in the density expression.
* Direct substitution gives \(C^2=S^2=I\), \(CSW(u,v)=8W(4u,4v)\), and the common invariant \(\ell(W)=\iint(uv)^{-1/4}W\). The two-variable exponential condition implies \(\ell(|W|)<\infty\), and the inversions preserve this absolute norm.
* If the even density \((C-S)W/2\) and odd density \(W-(C+S)W/2\) are separately nonnegative, each has zero \(\ell\), so both vanish almost everywhere. Thus \(CW=SW=W\). The resulting scaling law makes every geometric annulus contribute the same nonnegative amount to \(\ell(|W|)\); finiteness forces that amount to be zero and hence \(W=0\).
* Twice integrating \(D^2\) by parts preserves its sign. Under the stated endpoint assumptions, the filtered density is exactly \((D^2-1)\phi\). No positivity of this density is implied by positivity of \(\phi\).

The density theorem excludes only the stronger requirement of pointwise nonnegative inverse Laplace densities. It does not exclude signed densities with nonnegative Laplace transforms on the admissible integer-spin support. The parent report maintains this distinction and also correctly limits the diagonal theorem to eventual-sign weights. No mathematical defect was found in the reviewed report.
