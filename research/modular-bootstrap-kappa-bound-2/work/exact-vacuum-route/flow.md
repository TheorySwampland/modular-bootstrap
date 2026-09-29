# Continuous square-root spectral flow

The standard \(T\bar T\) energy flow preserves integer state multiplicities and varies continuously, but every nonzero real coupling fails at least one requirement of the target spectrum. For positive coupling, the undeformed Virasoro vacuum descendants alone force divergence at a positive inverse temperature. This elementary argument needs neither Cardy asymptotics nor assumptions about the nonvacuum primaries.

The energy formula and its modular covariance are established in [Aharony–Datta–Giveon–Jiang–Kutasov, equations (1.1) and (2.19)](https://arxiv.org/html/1808.02492). The source already discusses the Hagedorn obstruction in §4; no novelty is claimed for that obstruction. The proof below isolates its applicability to the precise genus-one target, using only the mandatory vacuum character.

## Flow convention

Set the spatial radius to one and write cylinder energy as \(e=\Delta-c/12\). After putting \(\ell=\pi\lambda\) in the source's convention, its branch connected to the original spectrum is

\[
f_\ell(e,J)=
\frac{\sqrt{1+2\ell e+\ell^2J^2}-1}{\ell},
\qquad \ell\ne0.
\tag{1}
\]

Spin and state multiplicity are unchanged. This is an operation on all states, including descendants; it is not an operation on the primary numerator alone.

For \(\ell<0\), the radicand on the scalar vacuum descendants becomes negative at sufficiently large level. For \(\ell>6/c\), the vacuum radicand is already negative. It remains to test \(0<\ell\le6/c\), where the scalar vacuum tower is real.

## Vacuum thermal obstruction

**Proposition.** For \(0<\ell\le6/c\), a positive spectrum containing the flowed \(c>1\) Virasoro vacuum module has divergent thermal state sum whenever

\[
0<\beta<\sqrt{2\ell}\log2.
\tag{2}
\]

**Proof.** Let \(d(n)\) count partitions of \(n\) into parts at least two. These are the multiplicities of the given chiral vacuum character. The balanced descendants have

\[
e_n=2n-\frac c{12},\qquad J_n=0,\qquad
\text{multiplicity }d(n)^2.
\tag{3}
\]

Every subset of \(\{2,3,\ldots,m+1\}\) is a distinct such partition with total level at most

\[
N_m=\frac{m(m+3)}2.
\]

Thus \(\sum_{n=0}^{N_m}d(n)\ge2^m\), and Cauchy–Schwarz gives

\[
\sum_{n=0}^{N_m}d(n)^2\ge\frac{4^m}{N_m+1}.
\tag{4}
\]

The function \(f_\ell(e,0)\) is increasing on its real domain. The thermal sum is therefore at least

\[
\begin{aligned}
\sum_{n=0}^{N_m}d(n)^2e^{-\beta f_\ell(e_n,0)}
&\ge\frac{4^m}{N_m+1}
e^{-\beta f_\ell(2N_m-c/12,0)},\\
f_\ell(2N_m-c/12,0)
&=\sqrt{\frac2\ell}\,m+O_{c,\ell}(1).
\end{aligned}
\tag{5}
\]

For every \(\beta\) in (2), the logarithm of the lower bound tends to \(+\infty\). Positivity prevents other states from cancelling it. \(\square\)

A fixed change of the vacuum energy, intended to reinterpret the result at a different central charge, multiplies a thermal sum by a finite exponential and cannot repair this divergence. Any partition function in the target class has finite full state sum at every \(\beta>0\): its assumed primary thermal convergence and the finite descendant factor \(\prod_{n\ge1}(1-e^{-\beta n})^{-2}\) guarantee this. Hence no nonzero real coupling in (1) supplies a target spectrum.

## Modular scope

There is an additional distinction. The published covariance is

\[
\mathcal Z\!\left(
\frac{A\tau+B}{C\tau+D},
\frac{A\bar\tau+B}{C\bar\tau+D};
\frac{\lambda}{|C\tau+D|^2}
\right)
=\mathcal Z(\tau,\bar\tau;\lambda).
\tag{6}
\]

It is not the fixed-parameter modular invariance required in the [problem](../../input/problem.md). Promoting the coupling to a modulus-dependent function changes the construction and does not retain the fixed real energies in (1). General deformations, changes of state multiplicities, and a separate ultraviolet completion are outside this note. The obstruction gives no universal bound on \(\kappa_*\).

## Review

The [independent review](flow-review.md) passed. It checks the published normalization and covariance, every nonzero real coupling case, and the elementary descendant lower bound.
