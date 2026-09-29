# Positive continuum vacuum and a periodic-seed barrier

Date: 2026-09-29. The unit's `ENTRY.md` and [precise problem](../../../input/problem.md) were reread. This note derives an exact positive-continuum representation of the Virasoro vacuum action. It gives a family with automatically favorable vacuum sign, then proves that every finite positive mixture of its periodic trigonometric seeds fails global primary positivity. The barrier holds at each central charge, even when the number of terms, degree, and temperatures depend on central charge. It supplies no new bound on κ.

## Continuum vacuum identity

Use the momentum normalization of [the Fourier certificate](../../nonlocal-angular-dual/literature/fourier-cone.md):

\[
A=\frac{c-1}{24},\quad p^2=2(h-A),\quad q^2=2(\bar h-A),\quad
E=\frac{p^2+q^2}{2},\quad J=\frac{p^2-q^2}{2}.
\]

The Fourier convention is \(\widehat f(k,l)=\int e^{-2\pi i(pk+ql)}f(p,q)\,dp\,dq\). Define \(\xi_0^2=-2A\), \(\xi_1^2=2(1-A)\), and retain the complete vacuum difference

\[
\mathcal V_A[f]=f(\xi_0,\xi_0)-f(\xi_1,\xi_0)-f(\xi_0,\xi_1)+f(\xi_1,\xi_1).
\tag{1}
\]

For \(A\ge1\), set

\[
W_A(p)=\cosh(2\pi\sqrt{2A}\,p)-\cosh(2\pi\sqrt{2(A-1)}\,p).
\tag{2}
\]

For \(0<A<1\), replace the second cosh by \(\cos(2\pi\sqrt{2(1-A)}p)\). In every case \(W_A(p)>0\) for \(p\ne0\), and \(W_A(0)=0\).

For an even-in-each-coordinate Gaussian superposition \(g\), Fourier evaluation at the four complex momenta is absolutely justified and gives

\[
\boxed{\mathcal V_A[\widehat g]=\int_{\mathbb R^2}W_A(p)W_A(q)g(p,q)\,dp\,dq.}
\tag{3}
\]

Indeed the even Gaussian Fourier integral replaces each complex exponential by the corresponding cosh or cosine, and the four subtractions factor. Gaussian decay dominates the at-most-exponential growth of both factors in (2). By the same analytic continuation and swapping proof as in the linked Fourier certificate, the identity extends to its compact Gaussian-measure class.

In particular, for a Fourier-odd function \(f\),

\[
\boxed{\mathcal V_A[f]=-\int_{\mathbb R^2}W_A(p)W_A(q)f(p,q)\,dp\,dq.}
\tag{4}
\]

A positive-vacuum certificate therefore needs negative continuum action somewhere. Positivity on the admissible integer-spin hyperbolas leaves that possibility open: those hyperbolas have two-dimensional Lebesgue measure zero. Replacing integer-spin positivity by positivity everywhere would remove this mechanism.

More explicitly, since the kernels are even in each momentum, changing variables in the four quadrants gives

\[
\mathcal V_A[f]=-\int_0^\infty dE\int_{-E}^{E}dJ\,
\mathcal D_A(E,J)f(E,J),
\]

\[
\mathcal D_A(E,J)=
\frac{2W_A(\sqrt{E+J})W_A(\sqrt{E-J})}{\sqrt{E^2-J^2}}>0
\quad(E>|J|).
\tag{4a}
\]

The Jacobian over all four quadrants is \(2/\sqrt{E^2-J^2}\). The apparent boundary singularity is canceled: \(W_A(p)=4\pi^2p^2+O(p^4)\), so the density vanishes as a square root at each pure boundary with fixed positive \(E\). Equation (4a) integrates over continuous real spin. Replacing its spin integral by a sum over integers is an additional operation that changes the modular source; it is not implied by the vacuum Fourier transform. This distinguishes the exact positive continuum from an integer-spin modular completion.

## An automatically favorable vacuum

Let \(t_i>0\), and let \(P_i\) be nonzero real trigonometric polynomials of period one satisfying

\[
P_i(s)\ge0\quad(s\in\mathbb R),\qquad P_i(0)=0.
\tag{5}
\]

Positive mixture weights may be absorbed into \(P_i\). Define

\[
g(p,q)=\sum_{i=1}^m e^{-\pi t_i(p^2+q^2)}P_i(J),\qquad
f=\widehat g-g.
\tag{6}
\]

The seed is nonnegative on \(\mathbb R^2\), and vanishes for every integer \(J\). The vacuum labels in (1) also have \(J=0,\pm1\), so \(\mathcal V_A[g]=0\). Hence

\[
\mathcal V_A[f]=\int W_A(p)W_A(q)g(p,q)\,dp\,dq>0.
\tag{7}
\]

Strict positivity follows because a nonzero analytic nonnegative seed is positive on some open set, which can be chosen away from the two coordinate axes. Each trigonometric term times a Gaussian is a Gaussian with complex temperatures of positive real part. Its Fourier transform has the same property. Thus \(f\) lies in the previously proved swappable class and is Fourier odd. On every physical primary label,

\[
f(p,q)=\widehat g(p,q).
\tag{8}
\]

The remaining question is therefore entirely the sign of \(\widehat g\) on integer-spin hyperbolas above the proposed gap. The favorable vacuum (7) alone does not answer it.

## Exact transform

After combining equal temperatures, write

\[
P_i(J)=c_{i,0}+\sum_{n=1}^{N_i}\left[c_{i,n}\cos(2\pi nJ)+s_{i,n}\sin(2\pi nJ)\right].
\]

Here \(N_i\ge1\), and at least one of \(c_{i,N_i},s_{i,N_i}\) is nonzero. The separate-coordinate evenness needed above holds even if \(P_i(J)\ne P_i(-J)\); parity of the physical spectrum is not assumed. Gaussian Fourier integration gives

\[
\widehat g(E,J)=\sum_i\frac{c_{i,0}}{t_i}e^{-2\pi E/t_i}
+\sum_{i,n\ge1}\frac{e^{-2\pi\lambda_{i,n}E}}{\sqrt{t_i^2+n^2}}
\left[c_{i,n}\cos(2\pi\gamma_{i,n}J)-s_{i,n}\sin(2\pi\gamma_{i,n}J)\right],
\tag{9}
\]

\[
\lambda_{i,n}=\frac{t_i}{t_i^2+n^2},\qquad
\gamma_{i,n}=\frac{n}{t_i^2+n^2}.
\tag{10}
\]

The sign change on the sine term comes from reciprocating \(t_i-in\) and \(t_i+in\). Formula (9) is exact for all real \(E,J\) corresponding to real momenta.

For example, \(P(J)=\sin^2(\pi J)\) gives

\[
\widehat g(E,J)=\frac{e^{-2\pi E/t}}{2t}
-\frac{e^{-2\pi tE/(t^2+1)}}{2\sqrt{t^2+1}}
\cos\frac{2\pi J}{t^2+1}.
\tag{11}
\]

Its scalar row is negative for all sufficiently large \(E\). Higher powers of the sine can change the scalar sign, which is why the full integer-spin argument is needed.

The favorable vacuum in this example also has a direct covariance expression. Define

\[
I_A(z)=\int_{\mathbb R}W_A(p)e^{-\pi zp^2}\,dp
=z^{-1/2}\left[e^{2\pi A/z}-e^{2\pi(A-1)/z}\right].
\]

For the sine-square seed, equation (7) is

\[
\mathcal V_A[f]=\tfrac12\left[I_A(t)^2-|I_A(t-i)|^2\right]>0.
\]

The strict triangle inequality against the positive measure \(W_A(p)e^{-\pi tp^2}dp\) proves the sign, since \(e^{i\pi p^2}\) is not constant almost everywhere. Thus even a manifestly positive vacuum covariance leaves the scalar tail obstruction in (11).

## Finite-mixture theorem

**Theorem.** Every nonzero seed (6) satisfying (5) has an integer \(J_0\) for which

\[
f(E,J_0)<0
\]

for all sufficiently large real \(E\). Thus its Fourier-odd functional is not nonnegative on all pure primary labels above any finite gap. The conclusion allows arbitrary finite \(m,N_i\), temperatures and coefficients, including choices depending on \(A\).

**Proof.** Let \(\lambda_*\) be the smallest \(\lambda_{i,n}\) among nonzero harmonics. Every constant harmonic has a strictly faster decay rate: for its temperature, some nonzero harmonic exists and

\[
\lambda_*\le\frac{t_i}{t_i^2+n^2}<\frac1{t_i}.
\]

For each fixed integer \(J\), the finite sum (9) therefore has the asymptotic form

\[
\widehat g(E,J)=e^{-2\pi\lambda_*E}\bigl[Q(J)+O_J(e^{-\varepsilon E})\bigr],
\tag{12}
\]

where \(\varepsilon>0\) and \(Q\) is the sum of the trigonometric coefficients at rate \(\lambda_*\). Every one of its frequencies satisfies

\[
0<\gamma_{i,n}<1/n\le1.
\tag{13}
\]

Thus \(Q\) has zero Cesàro mean on the integers. It remains essential to prove that it is not the zero sequence; merely observing zero mean would be insufficient.

At a fixed \(\lambda\), a frequency \(\gamma\) determines its harmonic and temperature uniquely:

\[
n=\frac{\gamma}{\lambda^2+\gamma^2},\qquad
t=\frac{\lambda}{\lambda^2+\gamma^2}.
\tag{14}
\]

Because frequencies lie strictly between zero and one, distinct terms can alias on integer \(J\) only through \(\gamma\leftrightarrow1-\gamma\). If such a pair occurs, at least one frequency is at least \(1/2\), forcing its harmonic to be \(n=1\) by (13). For that term,

\[
\lambda^2=\gamma(1-\gamma).
\]

Equation (14) then forces the aliased partner also to have \(n=1\), at reciprocal temperature \(t^{-1}\). The special frequency \(\gamma=1/2\) likewise occurs only at \(n=1,t=1\).

If a first harmonic at temperature \(t_i\) attains the global minimum \(\lambda_*\), no higher harmonic can occur at that same temperature, because \(t_i/(t_i^2+n^2)\) strictly decreases with \(n\). Hence the corresponding \(P_i\) has degree one. Its minimum at zero in (5) gives \(P_i'(0)=0\), so its sine coefficient vanishes; then \(P_i(0)=0\) and nonnegativity imply

\[
P_i(J)=b_i(1-\cos(2\pi J)),\qquad b_i>0.
\tag{15}
\]

Consequently both members of every possible alias pair have strictly negative cosine coefficients. They cannot cancel. All other frequencies are distinct up to complex conjugation and have nonzero coefficients, so the elementary linear independence of distinct exponential sequences shows that \(Q\) is not identically zero on \(\mathbb Z\).

Finally, a nonzero real trigonometric sequence of zero Cesàro mean cannot be nonnegative everywhere on \(\mathbb Z\). One direct proof is to group identical exponential frequencies. The mean of \(Q^2\) is then strictly positive. If \(Q\ge0\) everywhere, its boundedness would imply \(Q^2\le\|Q\|_\infty Q\), whose mean is zero, a contradiction. Choose \(J_0\) with \(Q(J_0)<0\). Equation (12) proves the claimed negative tail. The labels are allowed: choose \(p^2=E+J_0\), \(q^2=E-J_0\); both are positive once \(E>|J_0|\), and every finite gap is eventually exceeded. \(\square\)

The proof is pointwise in the chosen central charge. Letting \(t_i\), coefficients, degrees, or the finite number of seeds move with \(A\) cannot remove its offending tail at that \(A\). It covers every finite positive mixture of \(\sin^{2n}(\pi J)\) filters, with independent temperatures and orders. It does not cover signed combinations whose total seed is nonnegative only after cancellation, arbitrary nonperiodic seeds vanishing on integer spin, or genuinely infinite harmonic or temperature support.

## Fractional-frequency check

There is a useful explicit escape from the periodic highest-harmonic mechanism which still has the wrong vacuum sign. Choose \(0<r<1/2\), \(s=1-r\), \(t=\sqrt{rs}\), and the sign-changing seed

\[
g_{r}(p,q)=e^{-\pi t(p^2+q^2)}
\left[\cos(2\pi sJ)-\cos(2\pi rJ)\right].
\tag{16}
\]

It vanishes at every integer \(J\). Since \(t^2+s^2=s\) and \(t^2+r^2=r\), both transformed angular phases are integer multiples of \(2\pi J\). On the complete integer-spin support,

\[
\widehat g_r(E,J)=s^{-1/2}e^{-2\pi(t/s)E}
-r^{-1/2}e^{-2\pi(t/r)E}.
\tag{17}
\]

This becomes positive at large \(E\), uniformly in spin. But (17) is simply a reciprocal-temperature radial crossing kernel. Writing \(b=\sqrt{s/r}>1\), it is

\[
\widehat g_r(E,J)=s^{-1/2}
\left[e^{-2\pi E/b}-b e^{-2\pi bE}\right].
\tag{18}
\]

The same phase cancellation holds at the four vacuum labels, whose spins are integers. Since \(\mathcal V_A[g_r]=0\), the vacuum of \(\widehat g_r-g_r\) is

\[
s^{-1/2}\left[V_A(b^{-1},b^{-1})-bV_A(b,b)\right]<0
\quad(A\ge1).
\tag{19}
\]

Here \(V_A(z,z)=e^{4\pi Az}(1-e^{-2\pi z})^2\) is strictly increasing for \(z>0\) and \(A>0\); this actually proves the strict sign for every \(A>0\). Thus phase alignment alone can repair the primary sign while losing the favorable vacuum. This exact reduction explains the failure without a finite scan or a large-\(A\) approximation.

## Infinite Poisson seed

The parent investigator proposed the concrete infinite-harmonic seed

\[
P_r(J)=(1-\cos(2\pi J))^2\frac{1-r^2}{1-2r\cos(2\pi J)+r^2},
\qquad 0<r<1,
\tag{20}
\]

\[
g_{r,t}(p,q)=e^{-\pi t(p^2+q^2)}P_r(J),\qquad t>0.
\]

It is nonnegative, nonzero, and zero at integer spin. Its Fourier series is absolutely summable. Writing \(\sigma=-\log r>0\), its cosine coefficients are

\[
c_0=\frac{(1-r)(3-r)}2,\quad
c_1=-\frac{(1-r)(r^2-3r+4)}2,\quad
c_n=C_r r^n\quad(n\ge2),\quad
C_r=\frac{(1-r)^4}{2r^2}>0.
\tag{21}
\]

These follow by multiplying the Poisson Fourier series \(1+2\sum_{n\ge1}r^n\cos(2\pi nJ)\) by \(3/2-2\cos(2\pi J)+(1/2)\cos(4\pi J)\). Absolute summability permits termwise Gaussian Fourier integration. Hence the exact transform is

\[
\widehat g_{r,t}(E,J)=\frac{c_0}{t}e^{-2\pi E/t}
+\frac{c_1e^{-2\pi tE/(t^2+1)}}{\sqrt{t^2+1}}
\cos\frac{2\pi J}{t^2+1}
+C_r\sum_{n=2}^\infty w_n(E)\cos\frac{2\pi nJ}{t^2+n^2},
\tag{22}
\]

\[
w_n(E)=\frac{1}{\sqrt{t^2+n^2}}
\exp\left[-\sigma n-\frac{2\pi tE}{t^2+n^2}\right]>0.
\tag{23}
\]

**Proposition.** For every fixed \(r\in(0,1)\), \(t>0\), put

\[
N=\left(\frac{4\pi tE}{\sigma}\right)^{1/3}.
\]

As \(E\to\infty\),

\[
\widehat g_{r,t}(E,J)
\sim C_r\sqrt{\frac{2\pi}{3\sigma N}}e^{-3\sigma N/2}>0
\quad\text{for each fixed integer }J,
\tag{24}
\]

but, if \(J_E\) is any nearest integer to \(N/2\),

\[
\boxed{\widehat g_{r,t}(E,J_E)
\sim-C_r\sqrt{\frac{2\pi}{3\sigma N}}e^{-3\sigma N/2}<0.}
\tag{25}
\]

In particular the infinite harmonic support repairs every fixed-spin tail but fails on a moving spin with \(J_E/E\to0\). These labels obey strict purity and eventually exceed every finite gap. Allowing \(r,t\) to depend on \(A\) does not help: at every fixed \(A\), apply the proposition with that pair of parameters and then take \(E\to\infty\).

**Proof.** The positive weights in (23) have a single asymptotic saddle at \(n=N\). For \(n=Nv\), their exponential part is

\[
\sigma N\left[v+\frac{1}{2(v^2+t^2/N^2)}\right].
\]

On any compact \(v\)-interval away from zero this differs by \(O(N^{-1})\) from \(\sigma N(v+1/(2v^2))\). The latter has unique minimum \(3\sigma N/2\) at \(v=1\). Regions with \(v\) bounded away from one are exponentially smaller; for sufficiently small or large \(v\), the reciprocal-square or linear term gives the same conclusion. Around the minimum set \(n=N+u\sqrt N\). Then

\[
\sigma n+\frac{2\pi tE}{t^2+n^2}
=\frac32\sigma N+\frac32\sigma u^2+o(1),
\qquad
(t^2+n^2)^{-1/2}\sim N^{-1}.
\]

The discrete Laplace sum, with step \(N^{-1/2}\) in \(u\), therefore gives

\[
\sum_{n\ge2}w_n(E)
\sim\sqrt{\frac{2\pi}{3\sigma N}}e^{-3\sigma N/2}.
\tag{26}
\]

The same concentration proves that a bounded multiplier with a limiting value throughout this saddle region multiplies the asymptotic by that value. For fixed \(J\), the cosine in (22) tends to one there. For \(J_E=N/2+O(1)\), its phase tends to \(\pi\), so its cosine tends to minus one. The two finite terms in (22) decay as \(e^{-\mathrm{const}\,E}\), faster than (26), proving (24)–(25). \(\square\)

The formal vacuum computation remains favorable: the Fourier integral defining \(\widehat g_{r,t}\) converges at the complex vacuum momenta, its four-point value is the positive integral (3), and the natural expression for \(g_{r,t}\) vanishes at those labels. However, unlike the finite family, this does not by itself define a universally swappable modular functional. The unbounded Gaussian parameter support falls outside the compact-support theorem, and (24) has only \(e^{-\mathrm{const}\,E^{1/3}}\) decay. The unit's Boltzmann convergence alone does not control such a sum. For example, a nonmodular scalar counting measure with labels \(E=m\), multiplicities \(\lfloor e^{\sqrt m}\rfloor\), satisfies every positive-temperature Boltzmann bound but makes the positive scalar tail in (24) nonsummable. This example diagnoses a missing domination hypothesis only; it is not a proposed modular spectrum. The negative admissible labels (25) already defeat the certificate even if swapping could separately be established.

## Remaining mechanism

The positive continuum identity (3) is a concrete source of favorable vacuum sign. The finite-mixture theorem shows why the simplest periodic positive-covariance implementation cannot turn it into a gap certificate, even with moving temperatures. The Poisson family additionally shows that fixing every individual spin tail can leave a negative jointly moving energy-spin tail.

The companion [periodic heat-seed analysis](heat-seed.md) strengthens this last point in a genuinely swappable infinite family. It proves absolute modular swapping when \(\sigma t>4\pi A\), and retains strict positive vacuum, yet finds negative labels at \(J\sim\tfrac12(2\pi tE/\sigma)^{1/4}\). Thus the joint support issue persists even after convergence is repaired. A candidate escaping these results must change the seed class in one of the stated ways and must still prove absolute swapping and positivity on every integer-spin hyperbola. No such certificate has been produced here.

## Verification

The reproducible command is

```sh
uv run research/modular-bootstrap-kappa-bound-2/work/angular-vacuum-sign/continuum-vacuum/verify.py
```

[The saved result](verification.json) passes at 80 decimal digits. It checks the exact Poisson coefficient formula, the complex Gaussian continuum normalization, the positive sine-square vacuum, and nine tail-controlled diagnostic points each for the Poisson and periodic heat families. Their fixed-spin and moving-spin signs are opposite. The normalization integral is split into finite intervals to resolve its oscillation. These calculations supplement the analytic arguments and do not replace global proofs or construct a modular spectrum.

Two independent analytical reviews, [the full review](review.md) and [the second review](heat-review.md), passed the vacuum normalization and density, finite-mixture alias argument, Poisson saddle, and heat-family swapping and concentration. The verifier was also independently replayed successfully. The reviews preserve the stated family restrictions and do not promote these obstructions to a theorem about every angular functional.
