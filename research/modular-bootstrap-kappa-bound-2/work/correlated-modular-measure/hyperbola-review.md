# Independent hyperbola review

Date: 2026-09-29. Reviewer: `/root/direct_primal_route`. Scope: the complete [hyperbola note](hyperbola.md), including the physical orbit normalization, explicit atomic ambiguity, cited interpolation formula, and exact imaginary vacuum source.

**Verdict: pass.** Two clarity corrections were requested and verified: the note now defines the relation between momenta and the original conformal weights, and writes the vacuum Gaussian evaluation explicitly instead of using an undefined symbol. No mathematical correction remains open.

## Algebra check

The orthogonal change of variables gives \(uv=J\) and \(E=(u^2+v^2)/2\). Swapping \(u,v\) changes only the sign of \(p_R\); combining swap and overall sign gives all four independent momentum sign choices. The normalized orbit therefore represents one physical primary, including degenerate orbits when repeated points must be counted with multiplicity.

For the proposed positive roots, \(t-s=M/c\) and \(st=|j|M/N\) imply

\[
P_t-P_s=(M/c,-\operatorname{sgn}(j)N/c).
\]

Every reflected difference stays in \(c^{-1}\mathbb Z^2\). This proves equality of all Fourier samples at \(c\mathbb Z^2\), independently of numerical approximation. The two orbits can coincide only when \(t=s\) or \(st=|j|\); both alternatives are excluded by the assumptions. Thus the energies differ. The inequalities \(t>M/c\) and \(|j|/s>N/c\) prove that both energies can exceed any prescribed cutoff by taking \(N=M+1\) sufficiently large.

The measures are positive and have physical multiplicity one, fixed integer spin, and pure support. The argument does not produce modular spectra or equal Gaussian crossing data. That distinction is retained throughout the note.

## Source check

The review opened the primary [Hedenmalm–Montes-Rodríguez paper](https://annals.math.princeton.edu/wp-content/uploads/annals-v173-n3-p06-p.pdf) and checked its theorem and singular-measure remark. Rescaling its Fourier convention gives \(4\alpha\beta|j|\le1\), as stated. The atomic result does not contradict its absolute-continuity hypothesis.

The review also opened the primary [hyperbolic Fourier series paper](https://arxiv.org/pdf/2110.00148). Equation (1.10) and Theorem 8.7 have the four reflected kernel terms and weighted summability condition used in the note. The theorem reconstructs an \(L^1\) shell density under that condition; no atomic extension is supplied by it. The sample ambiguity proves that a reconstruction from the same data cannot cover all finite atomic shell measures.

## Vacuum and scope check

The imaginary evaluation pair gives \(e^{-\pi iaz}(1-e^{2\pi iz})\). Its two-variable Fourier kernel is the product of the stated hyperbolic-cosine differences. Along a lightcone sample axis, both original dual momenta equal \(cn/\sqrt2\); the resulting square grows as \(\tfrac14e^{2\sqrt2\pi\sqrt a\,c|n|}\). It is outside both the bounded Fourier-transform class and the weighted sample-decay condition.

The actual vacuum terms have complexified shell labels \(0,\pm1\), and the scalar axis case is explicitly separated from the nonzero-shell source theorem. The note makes no claim against non-lattice sampling, unrestricted correlated Fourier analytic functionals, or an interpolation theorem with a different function space. It establishes no κ improvement or endpoint result.
