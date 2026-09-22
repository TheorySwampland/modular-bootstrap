# Laplacian tower review

Date: 2026-09-23. Independently reviewed [laplacian-tower.md](../output/laplacian-tower.md) and [verify-laplacian-tower.py](../output/verify-laplacian-tower.py), with the spectral differential operator and shell geometry checked against [two-variable-moment.md](../output/two-variable-moment.md). No source file was changed.

## Verdict

Both structural statements pass. For a real analytic, reflection-even function on the upper half-plane, exact S identities on the imaginary axis for every Laplacian order imply full S invariance. For each finite angular cutoff, the stated signed pure-cone density annihilates every energy test through that order while its reduced character sum fails S invariance.

The finite example has the correct reference-measure factors, Fourier signs, and benchmark shell support. The exact checker passes all 13 advertised finite-difference families. These statements do not establish an energy obstruction, a small-eigenvalue estimate, or completeness of the selected finite Bessel family.

## Infinite analytic statement

Write \(R(x+iy)=-x+iy\). Directly, \(RS=SR\), so \(G=F-SF\) is even under R when F is. The weight-zero hyperbolic Laplacian commutes with S. Since \(S(iy)=i/y\), the assumed identities are exactly

\[
(\Delta^kG)(0,y)=0\qquad(k\ge0,\ y>0).
\]

The expansion in (2) has the asserted leading horizontal coefficient. Each application of \(-y^2\partial_x^2\) increases horizontal order by two; selecting that term every time gives \((-1)^ky^{2k}\partial_x^{2k}\). Every other contribution has smaller even horizontal order and a differential operator in y as coefficient. There is no odd horizontal derivative because the coefficients depend only on y.

The k = 0 identity makes \(G(0,y)\) identically zero as a function of y. If all lower even horizontal derivatives vanish there as functions of y, every lower term in \(\Delta^kG\) vanishes, including all vertical derivatives of those functions. The nonzero leading coefficient then forces \(\partial_x^{2k}G(0,y)=0\). Reflection removes every odd horizontal derivative. Differentiating the resulting identities in y supplies all mixed derivatives at every axis point.

Real analyticity therefore makes G zero on a neighborhood of the axis, and the identity principle on the connected upper half-plane makes it zero everywhere. Necessity follows from commutation. No growth condition or T periodicity is needed for this qualitative statement.

The hypotheses matter: this proof uses real analyticity, reflection evenness, every angular order, and exact identities for all positive y for the same function. It supplies no finite-truncation error bound. A sequence of different functions satisfying successively larger finite towers is not covered by an interchange of these quantifiers.

## Finite difference and reference measure

Expanding \((e^{i\pi x}-e^{-i\pi x})^{2m}/(2i)^{2m}\) gives exactly

\[
\sin^{2m}(\pi x)
=4^{-m}\sum_{j=-m}^m(-1)^j\binom{2m}{m+j}e^{2\pi ijx}.
\]

Thus the sign in (3) is correct for positive and negative j. Binomial summation gives \(\sum_j|c_j|=1\), and the coefficients are even in j. The zero at the origin has order exactly \(2m\), so all moments below that degree vanish. The first nonzero one is

\[
\sum_jc_jj^{2m}=\frac{(-1)^m(2m)!}{4^m}.
\tag{1}
\]

For the proposed numerator and every supported spin row,

\[
r_j(E)\,d\omega_j(E)=c_jh(E)\,dE.
\]

This also holds for j = 0 because \(E>0\), so \(\sqrt{E^2}=E\). The factor in (6) is therefore necessary and correct; omitting it would destroy the row-independent binomial cancellation. Compact support away from all openings makes the numerator a Hilbert vector. Its ordinary energy pushforward is identically zero because the zeroth spin moment vanishes.

Under composition, \(\mathsf D_j^k v(E)\) is an even polynomial in j of degree at most \(2k\). Differentiation acts only on its energy-dependent coefficients and cannot increase that spin degree except through the single \(j^2\partial_E^2\) term at each new application. For \(k\le K=m-1\), every coefficient is killed by a vanishing spin moment. The cancellation is pointwise in E before integration against h. It requires no integration by parts, no boundary condition on v, and no restriction to a finite Bessel span. Sufficient differentiability on a neighborhood of the compact support is enough.

## Partition and noninvariance

The ordinary measure identity above yields precisely the reduced character sum (8), including its \(\sqrt y\) factor. Compact support makes its Laplace transform analytic; multiplication by \(\sqrt y\) is real analytic on \(y>0\). Integer spins give T periodicity, and coefficient symmetry gives reflection evenness.

At every \(k\le K\), the horizontal derivatives appearing in \(\Delta^k\) have order strictly less than \(2m\). They vanish at x = 0, so the full Laplacian trace vanishes there for all y. S commutation then gives the same truncated axis identities for the S defect.

The noninvariance test is exact:

\[
F_h(1,1)=0,\qquad
F_h(-1/2,1/2)
=2^{-1/2}\int h(E)e^{-\pi E}\,dE>0.
\]

These points are related by S. Nonnegativity and nontriviality of h justify the strict inequality. The density itself is signed across spin rows; no positivity of spectral coefficients is being inferred from this positive Laplace integral.

As an additional consistency check, the first omitted order has trace

\[
(\Delta^mF_h)(0,y)
=(-1)^m(2m)!\pi^{2m}y^{2m+1/2}
\int h(E)e^{-2\pi Ey}\,dE.
\]

It decays exponentially as \(y\to\infty\), whereas its value at \(1/y\) is asymptotic to a nonzero constant times \(y^{-2m-1/2}\). Hence that next order already violates the axis S identity. The example is consistent with the infinite-tower theorem and displays the finite-order boundary explicitly.

## Shell and scope

The supported spins obey \(|j|\le m\le a/50\), and the chosen energies lie in \(41a/200<E<21a/100\). The joint shell estimate in the two-variable theorem applies to every such row, giving strict inclusion in \(\Omega_C\setminus\Omega_B\). In particular, the physical-cone inequality is strict. For the advertised growing cutoff,

\[
m=\lfloor a/256\rfloor+1\le a/256+1\le a/50
\]

whenever \(a\ge6400/103\), so the stated \(a\ge100\) is sufficient.

On this compact support the reserve is positive and continuous in each of finitely many rows. Thus \(\|r/H\|_\infty\) is finite at each fixed a, and multiplication by a sufficiently small positive scalar attains any prescribed positive reserve allowance while preserving nontriviality and every cancellation.

The example concerns signed T-periodic spectral densities. It does not claim that r alone is a full modular repair; its explicit failure of S invariance establishes the opposite. Nor does it calculate the energy of a canonical lift or its overlap with the actual deletion source. It only shows that a finite angular tower, even with all energy tests at those orders, has nonzero invisible directions. The note retains these quantifiers and appropriately separates this conclusion from the missing energy estimate.

## Exact check

The command

```sh
uv run --no-project python research/modular-bootstrap-kappa-bound/output/verify-laplacian-tower.py
```

completed successfully and reported 13 exact finite-difference families. For each \(K=0,\ldots,12\), it checks coefficient symmetry, total variation one, every integer moment below \(2m\), and the signed first nonzero moment (1). All operations use exact integers and rational numbers. Negative odd indices receive the correct sign under Python's parity test, and the zeroth moment correctly includes the spin-zero coefficient.

The script is a finite regression check of the algebra. The general binomial identity proves the finite construction for arbitrary K; the analytic argument proves the infinite statement. The checker does not purport to verify either analytic continuation or an energy bound.

A separate reviewer and its child independently checked the finite construction, measure normalization, shell condition, non-S example, and checker execution. No substantive correction was required.
