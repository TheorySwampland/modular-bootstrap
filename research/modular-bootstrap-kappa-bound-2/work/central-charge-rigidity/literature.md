# Central-charge rigidity literature audit

Date: 2026-09-29. Scope: the genus-one spectrum in [the problem](../../input/problem.md), with no OPE, rationality, finite chiral character space, or differentiable family assumption. This note records a literature audit, not a proof of nonexistence of an applicable theorem.

## Finding

No audited primary source proves that the target assumptions force rational central charge, or restrict the allowed central charges to a countable set. No audited source supplies an exact positive integral discrete torus spectrum with a unique normalizable vacuum at continuously variable central charge either. These are separate gaps: failure to find the former does not prove the latter exists.

In particular, a statement that central charge is constant along a conformal manifold cannot be used here without first constructing an OPE-consistent differentiable family. The task only asks for an independently chosen spectrum at each real central charge. Neither continuity of that choice nor a conformal perturbation realizing it is assumed.

## Finite character restriction

Kaidi–Perlmutter, *Discreteness and Integrality in Conformal Field Theory*, [arXiv:2008.02190v3](https://arxiv.org/html/2008.02190v3), explicitly introduce a finite-dimensional character vector in §1 and §3. Their §3.2 integrality conjecture assumes rational leading exponents before concluding congruence modularity. Thus that particular statement cannot establish rational leading exponents from integrality. Their §4.5 discusses the difficulty of passing to infinite-dimensional character spaces. The full nonholomorphic partition function in the present problem does not supply the finite-dimensional holomorphic modular representation required for these arithmetic arguments.

The same paper's positive-cusp obstruction (§5.1) excludes a positive homogeneous cuspidal addition. It does not exclude a noncuspidal partition function with an irrational vacuum exponent. Subtracting two partition functions also forfeits positivity, so it does not turn this result into a comparison theorem between different central charges.

## Recent continuous-parameter candidate

Benjamin–Fitzpatrick–Li–Thaler, *Descending into the Modular Bootstrap*, [arXiv:2604.01275v3](https://arxiv.org/html/2604.01275v3), construct truncated numerical candidates at \(1<c<8/7\). Section 6.3 infers an apparent continuous space from correlated parameter uncertainties; §7.4 finds additional restrictions as the cutoff grows. This is evidence about finite approximations, without an exact limiting spectrum or uniform convergence theorem.

Two exact modular functions used to model truncation error do not repair that gap. Equation (52) is

\[
Z_c=(\sqrt y\,|\eta|^2)^{c_0-c}Z_{c_0}.
\]

For \(c>c_0\), its leading cusp coefficient contains \(y^{-(c-c_0)/2}\), so it lacks the required isolated vacuum coefficient. Appendix A instead takes \(Z_c=Z_1^c\); equation (92) has noninteger coefficient \(c\) at \(q+\bar q\), and coefficient

\[
\frac43c(c-1)(c-2)
\]

at \(|q|^{3/4}\), which is negative for \(1<c<2\). Thus this example fails positivity as well as integrality in the range studied. Neither deformation is a target spectrum.

## Affine-Virasoro construction

Halpern–Kiritsis–Obers–Clubok, *Irrational Conformal Field Theory*, [arXiv:hep-th/9501144v2](https://arxiv.org/pdf/hep-th/9501144v2), obtain exact unitary solutions of the Virasoro master equation with irrational central charges. However, §13.8.4, printed pp. 160–161, distinguishes those algebraic solutions from modular torus spectra. The individual character factorization is nonunique; their proposed characters are high-level candidates. Testing modular covariance and adjoining high-spin characters are identified as further work. The existence of modular covariant characters and nonchiral modular invariants is stated as an expectation there.

Consequently, this source alone is insufficient to exhibit an exact irrational-central-charge member of the target class. Its title and early descriptions of exact unitary irrational constructions must not be read as a completed modular partition-function construction. A later source that actually finishes the modular character problem would need separate examination.

## Full CFT expectation

Kontsevich–Soibelman, *Homological mirror symmetry and torus fibrations*, [arXiv:math/0011041v2, §2](https://arxiv.org/html/math/0011041v2), state an expectation that central charges form a countable well-ordered subset of nonnegative rationals. Their immediately preceding definition explicitly includes OPE structures and axioms. Section 2.1 also treats finite local dimension of the moduli stack as expected. This is a useful historical source for the proposed rigidity, but supplies no theorem for the torus-only class studied here.

Antunes–Behan, *Coupled Minimal Conformal Field Theory Models Revisited*, [arXiv:2211.16503](https://arxiv.org/html/2211.16503), instead give perturbative evidence for compact unitary irrational CFTs, including irrational coefficients in the central-charge expansion. The expansion is not an exact torus partition function; irrational perturbative coefficients alone do not prove irrationality of each exact central charge. The family is indexed by discrete minimal-model data, so even confirmed irrational central charges would not by themselves refute countability.

## Consequence for this route

The literature audit prevents three invalid shortcuts: applying finite-character arithmetic to an infinite character sum, applying conformal-manifold rigidity to a bare existence quantifier, and interpreting approximate or algebraic irrational constructions as exact positive integral torus spectra. Establishing central-charge countability under the exact genus-one assumptions would be a new obstruction requiring its own proof. At present this audit supports no change to the admissible \(\kappa\) interval.
