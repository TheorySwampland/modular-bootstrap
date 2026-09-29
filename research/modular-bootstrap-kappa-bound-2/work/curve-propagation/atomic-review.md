# Independent review of atomic circle uniqueness

The [atomic-circle theorem](atomic-curve.md) and its single-cap strengthening pass independent review. The result applies to countable atomic signed or complex spectra with pure support; neither positivity, integer multiplicity, integer spin, nor isolation of projected chiral energies is needed. Its bounded-purity-defect extension includes a finite polar part such as the prescribed vacuum.

The result is injectivity of the spectrum's restriction to a circle. It does not turn a horizontal crossing identity directly into full modularity, because the transformed term in \(F-F\circ S\) need not itself have an atomic primary representation.

## Full proof

The complex circle parameterization and the definitions of \(\alpha,\beta,d\) give the stated exponent exactly:

\[
\Theta(x(\zeta),y(\zeta))
=\sum_j d_j e^{-\alpha_j\zeta-\beta_j/\zeta}.
\]

Purity gives \(\alpha,\beta\ge0\). On compact subsets of the stated domain \(\Omega\), the convergence hypothesis gives a uniform positive damping margin in \(\alpha+\beta\). Thus the holomorphic continuation is justified. The physical unit-circle arc and the positive real axis belong to the same component, so the one-variable identity theorem applies.

For each \(n\), the projected measure \(\mu_n=\sum_jd_j(-\beta_j)^n\delta_{\alpha_j}\) has finite total variation. Its support can be dense: countability still makes it a purely atomic measure singular with respect to Lebesgue measure.

The Volterra series \(R_k\) converges absolutely on compact intervals. The factorial estimate used in the manuscript is correct, as is

\[
\sum_{\ell\ge0}\frac{u^\ell}{(\ell!)^2}\le e^{2\sqrt u}.
\]

The remaining power of \(\beta\) is absorbed by a strictly smaller exponential damping margin. Consequently every \(R_k\) defines a locally bounded density.

The weighted Laplace interchange for \(\lambda>1\) is absolutely convergent: after restoring \(d_j=c_je^{-\alpha_j-\beta_j}\), the two damping coefficients are \(1+\lambda>0\) and \(1-1/\lambda>0\). Weighting the resulting measure at a fixed \(\lambda_0>1\) makes it finite, and the substitution \(u=e^{-s}\) reduces uniqueness to vanishing polynomial moments of a finite measure on \([0,1]\). This also works for complex measures.

The atomic/absolutely-continuous split therefore gives \(\mu_0=0\) and \(R_0=0\). The derivative identity

\[
R_k'=\frac{\mu_{k+1}}{(k+1)!}+R_{k+1}
\]

has the correct coefficient and sign. The zero extension to \(s<0\), and differentiation on the whole real axis, are essential and are explicit in the manuscript. They retain atoms at \(\alpha=0\). Compact convergence of the densities and finite total variation of \(\mu_{k+1}\) justify the identity against test functions. Induction then kills every \(\mu_n\).

For each fixed projected atom \(\alpha\), vanishing of its singleton masses gives all conditional \(\beta\)-moments. Their exponential moment makes the generating function holomorphic near zero, so zero moments imply a zero Laplace transform and hence a zero conditional measure. This step does not require isolated \(\alpha\)-values or isolated \(\beta\)-values. The invertible coordinate map from \((E,J)\) to \((\alpha,\beta)\) completes the argument.

Shifting energies by a uniform purity defect preserves the convergence hypothesis and multiplies the transform by a nowhere-zero factor. Thus the polar extension is valid.

## Single cap

The replacement hypothesis

\[
P_{\mathrm{abs}}(s)<\infty,\qquad 2vs<1,
\]

together with vanishing on an open circle arc above height \(s\), is sufficient. Put \(\rho=2vs\). The physical accessible arc in \(\Omega_\rho\) is \(1+\cos\theta>\rho\); it is connected to \(\zeta=1\), and the whole positive axis lies in the same component.

For \(0<\eta<1-\rho\), the estimates

\[
C_\eta=\sum_j|d_j|e^{\eta\beta_j}\le P_{\mathrm{abs}}(s),
\qquad
\|\mu_n\|_{\mathrm{TV}}\le C_\eta n!\eta^{-n}
\]

are correct. They give both displayed local Volterra bounds:

\[
\|R_k\|_{L^1([0,L])}
\le C_\eta\eta^{-k}(e^{L/\eta}-1),
\qquad
\|R_k\|_{L^\infty([0,L])}
\le C_\eta\eta^{-(k+1)}e^{L/\eta}.
\]

The weighted Laplace interchange is absolutely convergent for \(\lambda>1/\eta\). The same \(\eta\) supplies the conditional exponential moment. All subsequent uniqueness and distributional steps therefore remain valid. The strict condition \(2vs<1\) must be retained; merely having a nonempty circle arc above \(s\) does not supply the coefficient and moment bounds used here.

This is an absolute cap for a signed or complex spectrum. It does not rely on the separate positivity argument that can upgrade a local modular identity to convergence at every temperature.

## Fully modular corollary

**Corollary.** Fix a common vacuum and \(v>0\). Two countable atomic, fully S- and T-invariant spectra in the target class are identical if their spin-resolved primary sums

\[
A_J(v)=\sum_{\alpha:J_\alpha=J}
d_\alpha e^{-2\pi vE_\alpha}
\]

agree for every integer \(J\).

Indeed, absolute convergence makes the Fourier series

\[
F(x+iv)
=V_a(x+iv)+\sqrt v\sum_{J\in\mathbb Z}A_J(v)e^{2\pi iJx}
\]

well defined. Equal \(A_J(v)\) and equal vacua imply equal warm traces. Full S invariance transfers that equality to the image circle. The difference of the two primary spectra is a countable atomic signed pure measure with absolute convergence, so circle injectivity makes it zero. Coincident support points are compared by their total multiplicities.

The hypothesis specifies one thermal sum for each signed spin \(J\), not merely the single scalar value \(P(v)=\sum_JA_J(v)\), and not merely the \(J=0\) sector. No parity assumption is present, so the \(J\) and \(-J\) data must be retained separately. The theorem does not establish uniqueness from a scalar thermal value alone.

The same proof works for two spectra assumed to satisfy just the full chosen horizontal curve-crossing identity, provided their warm traces agree and the atomic convergence hypotheses hold. Full modularity is a sufficient special case; it is not a conclusion manufactured from the circle-injectivity theorem.
