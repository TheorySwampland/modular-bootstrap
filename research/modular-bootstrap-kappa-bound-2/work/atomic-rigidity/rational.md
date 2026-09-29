# Rational atomic sharpness

There are nonzero pure, scalar-free homogeneous modular kernels on the grid \(E\in1/12+(1/3)\mathbb Z\) whose spectral coefficients are all rational. They can have infinite holomorphic separation rank, exact gap \(13/12\), and the same fixed-\(a\) Cardy upper bounds as the real examples. Their denominators are necessarily unbounded.

Thus the [integer classification](descent.md) does not extend to rational coefficients without a common denominator. The construction below is a convergent interpolation argument. It does not produce integer multiplicities, a positive partition, or a value of \(\kappa_*\).

## Entire space

Use the normalized coordinate and finite Fourier orbit kernels from [construction.md](construction.md):

\[
z(\tau)=AQ+O(Q^7),\qquad
Q=e^{2\pi i\tau/6},\qquad
A=\frac3{2\pi I}>0.
\]

Fix any \(C>0\). Let \(\mathcal B_C\) be the real vector space of entire functions \(G(z,v)\) with norm

\[
\|G\|_C=
\sup_{z,v\in\mathbb C}
|G(z,v)|e^{-C(|z|^2+|v|^2)}<\infty,
\tag{1}
\]

and with real Taylor coefficients, paired hexagonal lattice invariance, rotation invariance, and antisymmetry:

\[
\begin{aligned}
G(z+\lambda,v+\bar\lambda)&=G(z,v),\\
G(\zeta z,\zeta^{-1}v)&=G(z,v),\\
G(v,z)&=-G(z,v).
\end{aligned}
\tag{2}
\]

This is a real Banach space. A Cauchy sequence in (1) converges uniformly on each compact set to an entire function and also converges in the weighted norm. The conditions (2) and coefficient reality pass through compact convergence, so they define a closed subspace. No boundedness of the translation operators on the Gaussian norm is needed.

Every finite orbit sum belongs to \(\mathcal B_C\): its exponential-linear growth is dominated by the Gaussian in (1). Denote its normalized spectral pullback by

\[
H_G(Q,W)=
\prod_{n\ge1}(1-Q^{6n})(1-W^{6n})
G(z(Q),z(W)).
\tag{3}
\]

Each fixed coefficient of \(H_G\) is a continuous real linear functional on \(\mathcal B_C\). It is a finite combination of derivatives of \(G\) at the origin, bounded by Cauchy's estimate on any fixed small polydisk.

The allowed coefficients have \(r-s\in6\mathbb Z\) and \(h_{r,s}=-h_{s,r}\). Use the independent entries with \(r>s\) as real coordinates, so rational coordinate vectors mean rational spectral coefficients. [Finite-jet surjectivity](jet.md) says that every finite real jet obeying these conditions is realized by a finite orbit sum.

## Rational interpolation with a uniform growth bound

Choose a finite orbit sum \(G_0\) whose spectral jet through degree six is

\[
j_6H_{G_0}=Q^6-W^6.
\tag{4}
\]

Such a sum exists by finite-jet surjectivity. We construct finite orbit sums \(G_n\) with increasingly many rational spectral coefficients and with

\[
\sum_n\|G_n-G_{n-1}\|_C<\infty.
\tag{5}
\]

Suppose the coefficients through degree \(D-1\) are already rational and are to be preserved. The allowed homogeneous layer of degree \(D\) is finite-dimensional. Surjectivity of the full degree-\(D\) jet map gives a real linear right inverse \(R_D\) from this layer to finite orbit sums whose lower jets vanish. Choose a basis once for this stage; its images involve only finitely many frequencies. Consequently

\[
\|R_D(\delta)\|_C\le M_D|\delta|
\tag{6}
\]

for a finite constant \(M_D\). No uniform bound in \(D\) is asserted or needed.

Let \(v_D\) be the current real coefficient vector in that layer. Rational vectors are dense, so choose \(q_D\) with rational entries so close to \(v_D\) that

\[
\|R_D(q_D-v_D)\|_C\le2^{-D}.
\tag{7}
\]

Add this correction. It preserves every earlier coefficient and makes the current layer rational. Layers with no allowed coefficient need no correction. The sum converges in \(\mathcal B_C\), and coefficient continuity gives an entire limit \(G\) for which every spectral coefficient is rational. The leading coefficient in (4) is unchanged, so \(G\ne0\).

This works because rational approximation can be arbitrarily accurate at each finite stage. The corresponding integer problem has a discrete coefficient lattice and is excluded by [elliptic arithmetic rigidity](elliptic.md).

## Forcing infinite rank

The construction can also preserve infinitely many nonzero Fourier modes. The jet-surjectivity theorem remains valid after deleting any finite set of rotation-reflection frequency orbits. Indeed, an annihilating polynomial in the two lattice frequencies would vanish outside a finite subset of \(\mathbb Z^2\), and hence identically.

Fix the ray \(k=(1,3)\) from the explicit example. At each stage, maintain a finite set of protected ray orbits. Choose the rationalizing correction above using only unprotected orbits. Then choose a new \(\ell k\) whose orbit is absent from the finite support already used. By the same surjectivity, there is a finite sum \(A_D\), supported outside both the protected orbits and this new orbit, with

\[
j_DH_{A_D}=j_DH_{G_{\ell k}}.
\]

Thus \(V_D=G_{\ell k}-A_D\) has zero spectral jet through degree \(D\), but has a nonzero Fourier coefficient at \(\ell k\). Add a sufficiently small nonzero real multiple \(\epsilon_DV_D\), costing at most \(2^{-D}\) in (1), and protect that orbit forever. The rational jet already set is unchanged. Future stages avoid its orbit, so its Fourier coefficient remains nonzero.

Summability is preserved, and the entire limit has infinitely many protected ray coefficients. Coefficient extraction on the physical hexagonal torus is continuous for compact convergence, so these are actual Fourier coefficients of the limit.

If the entire kernel had finite separation rank, paired period one would make left translation \(L_1:G(z,v)\mapsto G(z+1,v)\) act on a finite-dimensional section space. Some nonzero polynomial \(P\) would satisfy \(P(L_1)G=0\). At the protected frequency \(\ell k\), torus Fourier uniqueness gives

\[
P(e^{\ell\alpha})=0,\qquad
\alpha=\pi\left(\frac5{\sqrt3}+i\right).
\]

The protected \(\ell\)'s are distinct, and the values \(e^{\ell\alpha}\) have distinct absolute values. A nonzero polynomial cannot vanish at all of them. Hence the kernel has infinite separation rank. Its modular pullback has the same rank conclusion, because the eta factors are nonzero and \(z(\tau)\) has a local holomorphic inverse.

## Spectral consequence

Set

\[
F(\tau)=\sqrt y\,|\eta(\tau)|^2
G(z(\tau),\overline{z(\tau)}).
\tag{8}
\]

The entire symmetries (2) give full modular invariance. The bidisk expansion (3) gives a locally finite signed rational atomic spectrum with

\[
J\in\mathbb Z,\qquad
E\in\frac1{12}+\frac13\mathbb Z,\qquad
E\ge|J|+\frac1{12}.
\]

Antisymmetry kills the scalar sector. Equation (4) gives exact gap \(13/12\), with opposite coefficients \(1,-1\) at spins \(1,-1\). All-temperature absolute thermal convergence follows from the holomorphic bidisk series.

The Gaussian norm and the estimate \(|z(x+iy)|\le C_0(1+\log(1/y))\) give exactly the same two-radius Cauchy bound as in the explicit real example:

\[
P_{\mathrm{abs}}(t)
\le C_1t^{-5/2}\exp(C_2\log^2(1/t)),
\qquad 0<t\le1.
\tag{9}
\]

The positive gap gives exponential decay for \(t\ge1\). Therefore for every fixed \(a>0\),

\[
P_{\mathrm{abs}}(t)\le D_a t^{-1}e^{2\pi a/t}
\qquad(t>0).
\]

A sufficiently small nonzero rational rescaling fits any prescribed positive prefactor at that fixed \(a\), while retaining rational coefficients.

The denominators cannot be bounded: multiplying by a common denominator would produce a nonzero integer scalar-free kernel on the classified grid. The leading coefficient \(1\) also means that no nonzero real rescaling can make every coefficient integral, since such a rescaling would itself have to be an integer.

The same method can begin with any prescribed finite admissible rational jet. In particular, choosing its first nonzero terms at total degree \(6+2M\) gives the exact gaps \(13/12+M/3\) for all integers \(M\ge0\). This remains a discrete family of exact gaps.

## Review and scope

The proof uses the separately established finite-jet surjectivity, elementary Banach-space convergence, and density of rational vectors. Its uniform Gaussian bound is part of the construction; it is not inferred from mere local uniform convergence. The independent [full written-proof review](rational-review.md) passes every step, including the protected-frequency argument and the exact-gap extension.

This is an existence statement for signed rational homogeneous directions with unbounded denominators. It neither supplies integer coefficients nor removes the exact energy-grid restriction from the integer obstruction.
