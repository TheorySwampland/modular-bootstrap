# Independent review of the real-gap deformation

## Verdict and scope

**PASS.** The complete [report](REPORT.md) gives a real signed, scalar-free, pure atomic homogeneous modular direction at every exact real gap \(b\ge13/12\), with the stated all-temperature absolute convergence and thermal estimate. No integrality, positivity, vacuum, rank, or conclusion about \(\kappa_*\) is inferred.

The reviewer is the central-charge-rigidity agent, independent of the report's author, the uniform-crossing-control agent. The reviewer derived the deformation's branch and spectral consequences before reading the full report, then checked every displayed step. The theta-cusp agent separately verified the sigma normalization and modular logarithm argument; its finite-phase child independently checked the latter. The previously reviewed eta-primitive construction and punctured-torus covering are inputs.

The two presentation clarifications requested during review were an explicit normalization for the single orbit kernel and distinct notation for the bidisk unit and numerical bounds. Neither changes the proof.

## Sigma and covering check

The canonical sigma product for \(\Lambda=\mathbb Z+e^{\pi i/3}\mathbb Z\) has simple zeros exactly on \(\Lambda\), derivative one at zero, real Taylor coefficients, and rotation law \(\sigma(\zeta z)=\zeta\sigma(z)\). The full-period quasi-period convention matters: \(K=2\pi/\sqrt3\) is the increment under period \(1\), whereas DLMF's half-period constant is \(K/2\). The report defines its convention explicitly and obtains \(K\) from the Legendre relation with the correct factor of two. These identities agree with the [DLMF canonical product](https://dlmf.nist.gov/23.2.E6) and [quasi-period formulas](https://dlmf.nist.gov/23.2#iii).

For \(\ell=m+n\zeta\), conjugation sends its integer coordinates to \((m+n,-n)\). The exponent \(m+n+mn\) of the sign in the quasi-period formula is unchanged modulo two. Hence the paired signs cancel. The three exponential factors in the report also cancel exactly, proving paired translation invariance of

\[
\Phi(z,v)=\sigma(z)\sigma(v)e^{-Kzv}.
\]

Rotation invariance and symmetry are immediate from the sigma rotation law. The involution \((z,v)\mapsto(1-z,1-v)\) is a paired translation composed with a half-turn, so its invariance follows as stated.

The covering statement \(z(\mathbb H)=\mathbb C\setminus\Lambda\), proved in the reviewed [descent note](../atomic-rigidity/descent.md), is sufficient for lattice avoidance. Nonvanishing of \(z'\) alone would not suffice. The report correctly invokes the stronger covering result.

## Fractional power check

The disk function \(B(Q)=\sigma(\mathcal U(Q))/(AQ)\) is nonvanishing for \(Q\ne0\) by lattice avoidance. Its removable value at zero is one. The unit disk is simply connected, so its normalized logarithm \(L(0)=0\) exists globally. Conjugation and rotation uniqueness give real Taylor coefficients and \(L(\zeta Q)=L(Q)\).

The report defines the fractional monomial by the exponential in \(\tau+w\). This is single-valued on \(\mathbb H^2\); it does not choose an inconsistent principal branch on the punctured bidisk. On the physical slice,

\[
D_s(\tau,-\bar\tau)
=A^{-2s}|\sigma(z(\tau))|^{2s}
e^{-sK|z(\tau)|^2}>0.
\]

Thus the power agrees with the positive real power of a modular-invariant function. Physical \(S,T\) invariance holds exactly, and uniqueness on the totally real physical slice extends it to the holomorphic bidomain.

An equivalent branch check gives the same conclusion: the zero-free pullback of \(\Phi\) has a global logarithm on \(\mathbb H^2\). Normalize it to be real at one physical point; it remains real on the connected physical slice. Its change under a paired modular map is a constant \(2\pi i k\), while its physical change is real. Therefore \(k=0\). No modular phase is lost by taking a real power.

Taking absolute values also proves the report's identity (23) for independent chiral variables. The restriction \(s\ge0\) is used correctly when raising an upper sigma bound to that power.

## Spectrum and thermal check

The normalized multiplier is a real symmetric holomorphic unit on the full bidisk. Multiplying the base kernel therefore preserves antisymmetry and paired rotation. Consequently the coefficient array is real, vanishes on its diagonal, and has \(r-t\in6\mathbb Z\). The frequency map in equation (27) is injective and has nonnegative integer indices, proving local finiteness and integer spin.

Since the multiplier has constant term one, the first homogeneous component remains \(Q^6-W^6\). Hence

\[
E_{\min}=\frac{13}{12}+\frac s3=b,\qquad
d_b(b,1)=1,\quad d_b(b,-1)=-1.
\]

The same frequency formula gives \(E-|J|\ge1/12+s/3=b-1>0\). The evenness of \(r+t\), together with its minimum value six on the support, gives the asserted energy grid \(b+\frac13\mathbb Z_{\ge0}\). An irrational common chiral shift cancels from the spin and from the physical \(T\) multiplier.

For the quantitative estimate, quasi-periodicity makes \(|\sigma(z)|e^{-K|z|^2/2}\) periodic and bounded. This proves the stated Gaussian upper bound directly; no unsupported order-of-growth assumption is needed. Combining it with \(|z(x+iy)|=O(1+\log(1/y))\) yields the logarithm-squared exponential bound on the outer bidisk.

The radii \(R=e^{-\pi t/6}\) and \(r=R^2\) correspond to heights \(t/2\) and \(t\). Removing the fractional prefactor costs the bounded factor \(e^{2\pi t(1/24+s/6)}\). The two Cauchy sums contribute \((1-r/R)^{-2}=O(t^{-2})\), giving precisely the stated \(t^{-5/2}\exp(O_s(\log^2(1/t)))\) upper bound. The exact gap supplies exponential decay for \(t\ge1\). Together these imply equation (3) for every fixed \(a>0\). A subsequent rescaling changes the leading coefficient normalization, as the report explicitly notes.

## Boundary

The claim is restricted to \(b\ge13/12\), equivalently \(s\ge0\). This review makes no claim for negative powers or smaller gaps. The coefficient signs and lack of an integer construction prevent an inference of a positive-vacuum spectrum.

For irrational \(b\), the result lies outside a rational-energy-phase hypothesis, but does not refute an integer rigidity theorem. For rational \(b\), the real coefficients are likewise essential to the construction's stated scope. No unresolved mathematical defect was found.
