# Gap signal at fixed central charge

This calculation isolates the precision scale of a unit first-level atom. It does not turn a crossing residual into a gap estimator: other levels can cancel the displayed signal. In a finite construction, retaining an exact unit atom at the prescribed energy remains the reliable way to enforce the gap.

Use the shifted energy \(E=\widehat E\), and let \(b>0\). Every spin at energy \(b\) has the same thermal kernel. Its contribution to the reduced thermal crossing residual is

\[
r_b(y)=\sqrt y\,e^{-2\pi by}
-y^{-1/2}e^{-2\pi b/y}.
\tag{1}
\]

At the self-dual point, the value vanishes identically, but the first derivative is

\[
r_b'(1)=(1-4\pi b)e^{-2\pi b}.
\tag{2}
\]

Thus checking only the crossing value at \(i\) cannot detect a missing gap atom. Relative to the specified vacuum envelope \(e^{2\pi a}\), the first-jet signal of a unit atom has magnitude

\[
S_{\rm pin}(a,b)=|1-4\pi b|e^{-2\pi(a+b)}.
\tag{3}
\]

This envelope is chosen explicitly; it is not the derivative of the full vacuum residual. At \(b=\kappa a\), its logarithm is

\[
\log S_{\rm pin}
=-2\pi(1+\kappa)a+\log|1-4\pi\kappa a|.
\]

For the existing diagnostic parameters \(a=30,b=6\), the absolute first-jet signal is about \(3.16\times10^{-15}\), while (3) is about \(4.33\times10^{-97}\). Ordinary relative precision cannot resolve this signal. An explicitly retained integer pin can still enforce the gap exactly even when its crossing contribution is numerically invisible.

For a small displacement \(\Delta\) of that atom,

\[
r'_{b+\Delta}(1)-r'_b(1)
=(8\pi^2b-6\pi)e^{-2\pi b}\Delta+O(\Delta^2).
\tag{4}
\]

This is a local sensitivity formula, not an existence deformation. It explains why a residual-based Newton method can leave the gap poorly determined unless the pin is fixed separately.

## Bulk-only correction threshold

Let two candidate bulk measures \(\mu,\nu\ge0\) both obey \(P(s)\le M\), with \(0<s<1\), and assume they differ only above energy \(H\). The total variation of their difference has thermal mass at most \(2M\). For

\[
H\ge {1\over2\pi(1-s)},
\]

their difference in the first thermal crossing jet obeys

\[
\left|\int(1-4\pi E)e^{-2\pi E}\,d(\mu-\nu)\right|
\le 2M(1+4\pi H)e^{-2\pi(1-s)H}.
\tag{5}
\]

Indeed, factor out \(e^{-2\pi sE}\), bound \(|1-4\pi E|\le1+4\pi E\), and use that the remaining factor is decreasing on \(E\ge H\).

If

\[
|1-4\pi b|e^{-2\pi b}
>2M(1+4\pi H)e^{-2\pi(1-s)H},
\tag{6}
\]

adding or removing one atom at \(b\) cannot be corrected while changing only the bulk above \(H\) and keeping those caps. This is a gap-specific application of the existing [thermal tail obstruction](../infinite-primal-mechanism/tail-completion.md), not a new universal κ bound.

At \(a=30,b=6,s=1/2\), use the exact cap \(M=M_{a,b,2}(0)\) from the local criterion. The [Arb check](gap_signal.py) certifies (6) for \(H=134\). Thus a scheme that adds the pin and only changes energies at or above 134 cannot restore even this first crossing derivative within that cap. Changing the lower bulk can evade this restricted obstruction.

## Interpretation for integerization

A rounding residual can be exponentially small relative to the vacuum and still be much larger than the unit-gap signal. Conversely, an apparently negligible exact pin can force a nonlocal redistribution of the low bulk when all crossing derivatives are enforced. Neither high multiplicity alone nor a small row-scaled residual proves that the exact gap survives a limiting construction. The [one-cap mixed-jet criterion](../uniform-crossing-control/local-criterion.md) avoids that ambiguity by keeping the pin as an exact constraint at every stage.
