# Lightcone and rational-cusp audit

Date: 2026-09-29. Scope: the genus-one spectrum in `input/problem.md`, including its boundary-inclusive pure condition and absence of parity or OPE assumptions. Write

\[
A=\frac{c-1}{24}=\frac a2,\qquad t=\min(h,\bar h),\qquad \tau=2t.
\]

The audited lightcone results do not establish emptiness of this spectrum class or improve the universal dimension-gap slope. A newer claimed no-go has explicit flaws identified below and cannot be used as a theorem.

## Parity result

[Anous–Mahajan–Shaghoulian, arXiv:1803.04938v3](https://arxiv.org/html/1803.04938v3), Section 4.3, proves

\[
\forall\epsilon>0\quad\exists\alpha:\quad\min(h_\alpha,\bar h_\alpha)<A+\epsilon.
\]

Its abstract uses stronger-sounding language, but the actual argument yields only \(\inf_\alpha t_\alpha\le A\). Section 4.2 also explicitly retains the large-central-charge dimension slope \(\Delta_1<c/6+O(1)\). The spectral conclusions do not require parity: the paper uses the auxiliary sum \(Z(\beta_L,\beta_R)+Z(\beta_R,\beta_L)\). These arguments concern torus characters, independently of its separate four-point discussion.

For this unit, purity supplies the reverse inequality, so the valid conclusion is \(\inf_\alpha t_\alpha=A\). This does not assert a state below \(A\), a state exactly at \(A\), or a finite-dimensional primary with prescribed \(\Delta\). Local finiteness of the full spectrum does not imply that the twist infimum is attained: the abstract sequence

\[
(h_n,\bar h_n)=(A+n+n^{-1},A+n^{-1})
\]

has integer spin, locally finite dimension, convergent Boltzmann sums and twist approaching \(2A\) strictly from above. This example illustrates the logical distinction only; it is not offered as a modular-invariant spectrum. Parity symmetrization need not preserve unique-vacuum normalization, but the homogeneous functional argument needs only a positive vacuum coefficient.

## Rational-cusp caveat

[Benjamin–Ooguri–Shao–Wang, arXiv:1906.04184v2](https://arxiv.org/html/1906.04184v2), Appendix C, explicitly leaves the proposed improvement \(2t_{\rm gap}\le(c-1)/16\) unproved. It compares an integrated physical density with the vacuum modular contribution. The negative region has odd spin and width

\[
0<\bar h-A<\frac{1}{8\pi^2}e^{-2\pi\sqrt{AJ}}.
\]

Equation (C.9) requires control of the error on this moving window. Finiteness at each fixed twist and a separate large-spin asymptotic do not supply such uniformity. Even the weaker conditional bound \(t_{\rm gap}\le15A/16\), equation (C.10), depends on that missing step. Footnote 20 identifies an additional assumed inverse-Laplace error estimate. No parity or OPE restriction repairs this analytic gap.

Consequently, negativity of the particular vacuum completion is not a universal negativity theorem for every admissible partition function. Under purity the twist infimum is precisely an accumulation value, so the unresolved case cannot be removed by invoking finite multiplicity below every fixed dimension.

## Fixed-spin theorem

[Pal–Qiao, arXiv:2307.02587v2](https://arxiv.org/html/2307.02587v2), Section 2.1, assumes a positive torus-character spectrum, unique normalizable vacuum, positive twist gap, convergence and full modular invariance. No parity or OPE condition enters. Theorem 2.1 and Corollary 2.3 imply that for each sufficiently large integer spin, primaries occur in a two-sided twist window about \(2A\) of width \(O(J^{-1/2}\log J)\), with logarithmic count \(4\pi\sqrt{AJ}+O(\log J)\). The theorem is first proved for the orientation \(\bar h=h+J\); exchanging variables gives the other orientation without parity. The large-\(c\) version separately assumes a uniform bound on the partition function divided by its vacuum contribution and works at \(J\gg c^3\).

Applied to purity, the window is truncated to \(h\ge A\); this is compatible with every state lying above the pure boundary. For the relevant primary,

\[
\widehat E=\Delta-a=J+2(h-A).
\]

Its existence at sufficiently large \(J\) therefore does not bound the first primary at \(J=O(a)\). The fixed-central-charge theorem alone does not supply a theory-independent onset or justify interchanging limits. For the exact-gap families sought here, however, the additional large-central-charge family bound is automatic, as proved next.

The complex-temperature convergence needed here follows directly from the unit's Boltzmann convergence: for \(\Re\beta_L,\Re\beta_R>0\), each positive primary term is bounded by a Boltzmann term with inverse temperature \(\min(\Re\beta_L,\Re\beta_R)\). Lack of OPE data is not a reason to discard this torus theorem.

## Uniform family bound

Correction after the diagonal derivative estimate: the low-temperature family hypothesis in Pal–Qiao is supplied by any actual family in this unit with a fixed positive \(\kappa\). Their equations (164)–(165) ask for \(T\ge\alpha A\), with \(\alpha>0\) independent of the theory, and

\[
R_a(u,v):=\frac{Z_a(u,v)}{Z_{a,\mathrm{vac}}(u,v)}
=\frac{\widetilde Z_a(u,v)}{\widetilde Z_{a,\mathrm{vac}}(u,v)}
\le C(u,v),\qquad u,v>2\pi,
\]

where \(C(u,v)\) is finite and independent of central charge within the family. No condition with one inverse temperature below \(2\pi\) is imposed in (165). Purity gives \(T\ge A\), so one can take \(\alpha=1\).

Here is a direct verification of the second condition. Use the unweighted reduced function

\[
F_a(u,v)=e^{a(u+v)/2}(1-e^{-u})(1-e^{-v})+\sum_\alpha d_\alpha e^{-u x_\alpha-vy_\alpha},
\quad x=h-a/2,\quad y=\bar h-a/2.
\]

Denote its vacuum term by \(V_a(u,v)\). The first diagonal \(S\)-derivative at \(u=v=2\pi\) gives

\[
\sum_\alpha(2\pi\widehat E_\alpha-\tfrac12)d_\alpha e^{-2\pi\widehat E_\alpha}
=C_aV_a(2\pi,2\pi),\qquad
C_a=2\pi a+\frac12+\frac{4\pi}{e^{2\pi}-1}.
\]

Indeed, \(\sqrt sF_a(2\pi s,2\pi s)\) is invariant under \(s\mapsto1/s\), so its derivative vanishes at one. If \(\widehat E_\alpha\ge\kappa a\) and \(a>1/(4\pi\kappa)\), positivity yields

\[
R_a(2\pi,2\pi)\le1+\frac{C_a}{2\pi\kappa a-1/2}.
\]

For \(s\ge1\), the primary sum decreases by at least \(e^{-2\pi\kappa a(s-1)}\), whereas \(V_a(2\pi s,2\pi s)/V_a(2\pi,2\pi)\ge e^{2\pi a(s-1)}\). Thus the full diagonal estimate is

\[
R_a(2\pi s,2\pi s)\le1+\frac{C_a}{2\pi\kappa a-1/2}
e^{-2\pi(1+\kappa)a(s-1)}.
\]

The unequal-temperature step is elementary and does not require parity. Cancelling the vacuum exponential and eta factors gives

\[
R_a(u,v)=1+\frac{\sum_\alpha d_\alpha e^{-u h_\alpha-v\bar h_\alpha}}
{(1-e^{-u})(1-e^{-v})}.
\]

Every numerator term decreases and both denominator factors increase when either positive inverse temperature increases. Hence, for \(u,v\ge2\pi\),

\[
R_a(u,v)\le R_a(2\pi,2\pi)\le1+\frac{C_a}{2\pi\kappa a-1/2}.
\]

For any fixed \(a_0>1/(4\pi\kappa)\), the last expression is uniformly bounded over \(a\ge a_0\) and tends to \(1+1/\kappa\). Therefore it supplies (165), even with a constant independent of \(u,v\) on this quadrant. The weaker gap lower bound \(\widehat E_1\ge\kappa a\) already suffices.

Consequently Pal–Qiao's large-central-charge Theorem 4.1 does apply to any actual family of the kind sought here, in its stated \(J/A^3\to\infty\) regime and with its prescribed twist-window sizes. This corrects the earlier statement that its family hypothesis was unavailable. It still does not force a first primary at spin \(O(a)\), resolve the exponentially narrow rational-cusp window, or produce a new \(\kappa\) upper bound.

## Later smoothing result

[Pal–Qiao–van Rees, arXiv:2505.02897](https://arxiv.org/html/2505.02897), Theorem 4.4, gives fixed-spin universality after smooth averaging over widths \(\lambda_J\ge\delta J^{-1/4+\epsilon}\). For each fixed integer \(p\), its error is

\[
\frac{e^{4\pi\sqrt{AJ}}}{\sqrt{2J}}\,o(J^{-p}).
\]

Corollary 4.7 bounds level spacing on bounded half-twist intervals strictly above \(A\). This is compatible with purity. Polynomial resolution and errors smaller than every fixed inverse power still do not imply exponentially fine resolution or an exponentially smaller error. They do not supply the missing rational-cusp double-limit estimate.

## Audit of a later claimed no-go

[Tierz, arXiv:2512.00361v1](https://arxiv.org/html/2512.00361v1), Theorem 3.6, claims a sub-BTZ odd-spin primary. The original HTML was retrieved directly on 2026-09-29. Three explicit defects prevent using its presented proof:

* Lemma 4.2 treats \(0=A_{\rm vac}+I\), \(A_{\rm vac}<0\), \(I\ge0\), as a contradiction. It is consistent: \(A_{\rm vac}=-1\), \(I=1\) is a counterexample to that inference.
* Section 4.4 claims that combinations of phases \(e^{2\pi iJ/3}\) separate even and odd spin. Such combinations are periodic modulo three, whereas parity changes between \(J=0\) and \(J=3\). Thus that stated projector construction cannot work.
* Proposition 4.3 combines a window length \(0.30\), a lower factor \(0.41\), a floor approximately \(0.251\), and a tail error \(10^{-8}\) to claim \(\delta_{\rm Mordell}\ge0.103\). Those displayed numbers give only \(0.03087299\), below \(1/(2\sqrt3\pi)\approx0.09188815\). This calculation does not disprove the claimed surplus but does disprove the displayed numerical implication.

The first two issues precede the numerical certification, so correcting the arithmetic does not repair the argument. The claimed no-go is not established by this source. This audit does not claim to disprove every possible no-go theorem.

## Consequence

These sources provide necessary conditions at high spin, with a genuine unresolved obstruction at exponentially fine twist resolution. They do not give a certified new upper bound on this unit's \(\kappa_*\), and they do not prove that \(\mathcal U_c\) is empty. Any argument using a strict twist inequality, exchanging the two limiting operations, or importing the later claimed no-go must first resolve the corresponding defect recorded above.
