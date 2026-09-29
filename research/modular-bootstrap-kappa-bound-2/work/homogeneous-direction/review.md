# Signed circle-theta review

The [signed circle-theta gap theorem](README.md), including its pair-series and integral-spectrum consequences, passed an independent mathematical audit on 2026-09-29. The reviewer read the complete proof and checked its measure-theoretic assumptions, scalar support, endpoint, and coefficient normalization. No numerical test is needed for these exact statements.

## Sieve audit

An independent proof subtask supplied the finite-prime-sieve argument, and a separate review subtask checked it. For \(0<b\le1\), restricted dilations on \((0,b)\) satisfy \(D_mD_n=D_{mn}\). Their action on the input measure obeys

\[
\sum_{m\ge1}\|D_m\lambda\|_{\mathrm{TV}}
\le b\int u^{-1}\,d|\lambda|(u).
\]

This absolute convergence is sufficient for applying each finite Euler product. Inclusion-exclusion leaves coefficient one exactly on integers without a prime factor at most \(N\); all remaining integers other than one exceed \(N\). The resulting tail estimate is

\[
\|\lambda|_{(0,b)}\|_{\mathrm{TV}}
\le b\int_{(0,b/N)}u^{-1}\,d|\lambda|(u)\longrightarrow0.
\]

The reviewer confirmed that an atom at \(b\) is correctly excluded throughout. No estimate on a Möbius summatory function, zeta zero, or divisor sum is involved.

## Thermal assumption

The essential hypothesis is the radius first moment \(\int R\,d|c|<\infty\). The reviewer independently recovered the lower bound from the momentum terms with \(1\le|m|\le\lfloor R\rfloor\), and the Gaussian-integral upper bound. In fact the slightly sharper estimate

\[
e^{-\pi t}R
\le\Theta_R(it)-1
\le(2t^{-1/2}+t^{-1})R
\]

is also valid. The weaker upper constant used in the theorem is sufficient.

This proves equivalence with absolute thermal convergence of the radius mixture before cancellations. It does not prove that every conditionally defined representation of a thermally convergent final signed spectrum satisfies the first moment. The distinction is explicit in the theorem.

For continuous mixtures, each lattice state's energy is continuous in radius. The thermal bounds give the needed Fubini/Tonelli domination, local spectral total variation, and convergence uniform on compact subsets of the upper half-plane.

## Support audit

Below \(E=1/2\), winding contributes nothing after normalizing \(R\ge1\). In the coordinate \(v=\sqrt{2E}\), the scalar measure is exactly twice the positive-integer dilation sum of the pushed-forward radius measure. Nonzero spin satisfies \(E\ge|J|\ge1\), so it cannot affect the low scalar support.

The reviewer verified all three support cases:

* \(1<R_*<\infty\): the exact infimum is \(1/(2R_*^2)\).
* \(R_*=\infty\): every positive low-energy interval has nonzero signed scalar measure, and the infimum is zero.
* \(R_*=1\): the coefficient measure is \(C\delta_1\); momentum and winding give total coefficient \(4C\) at \(E=1/2\).

Integrating modular covariance gives the defect \((|\tau|-1)C\). Hence the origin-removed mixture is homogeneous exactly when \(C=0\), and a nonzero homogeneous mixture has \(R_*>1\), giving strict gap below \(1/2\). The finite difference \(\mu_R-\mu_1\), \(R\downarrow1\), verifies sharpness as a nonattained supremum in this class.

## Pair-series audit

The reviewer checked the uniform thermal lower bound

\[
\|\mu_R-\mu_S\|_t\ge\frac14e^{-\pi t}R,
\qquad R>S\ge1.
\]

For \(R<8\), the fundamental scalar of the larger radius is unmatched. For \(R\ge8\), winding is absent for the selected momentum states \(m\le\lfloor R/2\rfloor\). If \(R/S=p/q>1\) in lowest terms, a coincidence requires \(p\mid m\), where \(p\ge2\); for irrational ratio there are none. At least \(R/8\) positive momentum indices survive, each with multiplicity two and weight at least \(e^{-\pi t/4}\). This proves the displayed, weaker uniform constant.

Absolute thermal summability of individual two-radius differences therefore controls the first radius moment after regrouping. The conclusion is limited to this summability statement. It does not assert a bound on radius coefficients for arbitrary finite blocks of many radii solely from each block's total-variation norm, and does not identify the whole closure of the circle span.

## Integral-spectrum audit

A positive gap bounds the radius support. Choosing \(N>R_*\) kills every nonidentity rough-integer term exactly, so \(\lambda|_{(0,1)}=Q_NP_1\lambda\). Finite atomic scalar support below \(1/2\) therefore forces finite radius support. This step uses the target meaning of local finiteness, namely finitely many discrete states in each bounded-energy region.

Descending through the finitely many radii proves half-integral coefficients. For each largest radius greater than one, its fundamental scalar has multiplicity two and cannot be canceled by a smaller radius. Subtracting the resulting half-integral multiple preserves integer multiplicities because every nonorigin circle state is paired with its distinct overall negative. At radius one, exactly the two states \((1,1)\) and \((-1,-1)\) contribute to \((E,J)=(1,1)\), so the self-dual coefficient is half-integral as well. This last argument does not need zero total radius coefficient.

The converse is immediate from the same even-multiplicity pairing. Thus the stated finite half-integral description is exact under the theorem's assumptions.

## Scope

The audit found no counterexample or missing assumption within the stated radius class. It verifies an obstruction to a specified homogeneous direction, not a new bound on \(\kappa_*\), a classification of all modular signed measures, or the impossibility of a construction using a weaker, nonabsolute representation.
