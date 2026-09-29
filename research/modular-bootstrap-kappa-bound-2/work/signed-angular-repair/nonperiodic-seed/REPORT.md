# An eventual angular sign obstructs nonperiodic seeds

Date: 2026-09-29. Starting revision: `627d6ae`. The unit's [entry](../../../ENTRY.md) and [precise problem](../../../input/problem.md) were reread. This note proves a Fourier sign obstruction for an unbounded angular measure whose tail has one sign. It applies at every positive Gaussian temperature, including temperatures outside the Hardy obstruction, and excludes every Gaussian spin weight multiplying a finite nonnegative trigonometric filter. Parameters and filter degree may depend arbitrarily on the central charge. This is a restriction on a proposed functional family, not a new bound on κ.

## Normalization and angular representation

Set

\[
A=\frac{c-1}{24},\qquad a=2A,\qquad
p^2=2(h-A),\quad q^2=2(\bar h-A),\qquad
E=\frac{p^2+q^2}{2},\quad J=\frac{p^2-q^2}{2}.
\tag{1}
\]

Thus \(E=\widehat E\), and physical primary labels satisfy \(J\in\mathbb Z\) and \(E\ge|J|\). The Fourier convention is \(\widehat g(k,l)=\int g(p,q)e^{-2\pi i(pk+ql)}dp\,dq\).

Let \(t>0\), and let \(\mu\) be a finite even real signed measure on \(\mathbb R\) satisfying

\[
\int_{\mathbb R}(1+|\nu|)^m\,d|\mu|(\nu)<\infty
\qquad(m=0,1,2,\ldots).
\tag{2}
\]

Define

\[
\psi(J)=\int_{\mathbb R}e^{2\pi i\nu J}\,d\mu(\nu),\qquad
g(p,q)=e^{-\pi t(p^2+q^2)}\psi(J),
\qquad \psi(n)=0\quad(n\in\mathbb Z).
\tag{3}
\]

The moment assumption makes all derivatives of \(\psi\) bounded. Consequently \(g\) is Schwartz, real, even in each momentum, and

\[
|g(p,q)|\le C e^{-\pi t(p^2+q^2)},\qquad C=\|\mu\|_{\mathrm{TV}}.
\tag{4}
\]

In particular, \(g\) vanishes on every integer-spin hyperbola. The function \(f=\widehat g-g\) is Fourier odd and has primary action \(f(E,J)=\widehat g(E,J)\) at integer spin. These statements about real Fourier transforms do not by themselves assert modular spectral swapping.

Gaussian Fourier integration gives the exact representation

\[
\boxed{
\widehat g(E,J)=\int_{\mathbb R}
\frac{e^{-2\pi tE/(t^2+\nu^2)}}{\sqrt{t^2+\nu^2}}
\cos\!\left(\frac{2\pi\nu J}{t^2+\nu^2}\right)d\mu(\nu).
}
\tag{5}
\]

Indeed, the angular exponential changes the two Gaussian temperatures to \(t-i\nu\) and \(t+i\nu\). Their Fourier transforms have reciprocal temperatures and product prefactor \((t^2+\nu^2)^{-1/2}\). Pairing \(\nu\) and \(-\nu\) yields the cosine. Fubini follows already from finite total variation, because the absolute integral of each original Gaussian over real momenta is \(1/t\).

## Scalar tail lemma

Assume in addition that \(\mu\) has unbounded support and one eventual sign: there are \(R>0\) and \(\varepsilon\in\{+1,-1\}\) such that

\[
\varepsilon\mu\big|_{\{|\nu|>R\}}\ \text{is a nonnegative measure.}
\tag{6}
\]

Unbounded support here means that this tail measure has positive mass arbitrarily far from the origin; an eventually zero measure does not meet the hypothesis.

**Lemma.** The scalar coefficient \(L(E)=\widehat g(E,0)\) has sign \(\varepsilon\) for all sufficiently large \(E\), and

\[
\boxed{\lim_{E\to\infty}\frac{\log|L(E)|}{E}=0.}
\tag{7}
\]

**Proof.** Replace \(\mu\) by \(\varepsilon\mu\), so the tail is nonnegative. Write

\[
b(\nu)=\frac1{\sqrt{t^2+\nu^2}},\qquad
k(\nu)=\frac{2\pi t}{t^2+\nu^2}.
\]

The possibly negative contribution from \([-R,R]\) has absolute value at most

\[
C_0e^{-k(R)E},\qquad C_0=\int_{[-R,R]}b(\nu)\,d|\mu|(\nu).
\tag{8}
\]

Choose any bounded shell \(R_1\le|\nu|\le R_2\), with \(R_1>R\), on which the positive tail has mass \(m_1>0\). Its contribution is at least \(m_1b(R_2)e^{-k(R_1)E}\). Every other part outside the core is nonnegative. Therefore

\[
L(E)\ge m_1b(R_2)e^{-k(R_1)E}-C_0e^{-k(R)E}>0
\tag{9}
\]

for all sufficiently large \(E\), since \(k(R_1)<k(R)\). Keeping half the first term gives \(\liminf E^{-1}\log L(E)\ge-k(R_1)\). Unbounded support allows \(R_1\) to be arbitrarily large, so this lower limit is at least zero. Finally \(|L(E)|\le C/t\), and hence the upper limit is at most zero. This proves the claim, including the negative-sign case after reversing the initial sign. ∎

The conclusion is an exponential-rate statement, not a proposed saddle expansion. It allows highly irregular tails and arbitrary gaps between angular support points.

## Obstruction on the complete integer-spin support

The [transverse Poisson theorem](../transverse-poisson.md) supplies the complementary ingredient. Rotate the momentum coordinates to

\[
u=\frac{p+q}{\sqrt2},\qquad v=\frac{p-q}{\sqrt2},\qquad J=uv.
\]

If \(\widehat g\) were nonnegative on every integer-spin label of energy at least a finite \(B\), its scalar action would obey

\[
\boxed{
0\le L(E)\le\frac{2C\sqrt{2E}}{\sqrt t}
\frac{e^{-2\pi tE}}{1-e^{-6\pi tE}}
\qquad(E\ge B,\ E>0).
}
\tag{10}
\]

This is the cited theorem with both Gaussian exponents equal to \(t\) and row parameter \(y=\sqrt{2E}\). Its proof applies Poisson summation to the full row \((u,v)=(j/y,y)\); the zero transverse sample vanishes because \(g(0,v)=0\) in rotated coordinates. Every label on that row has integer spin \(j\) and energy at least \(E\), so positivity bounds each term by the row sum. No angular periodicity is used.

**Theorem.** Under (2), (3), and (6), with unbounded angular support, \(\widehat g\) takes a negative value at an admissible integer-spin label above every finite energy threshold. Thus \(\widehat g-g\) cannot have globally nonnegative primary action above any finite gap.

**Proof.** If \(\varepsilon=-1\), the scalar lemma already gives negativity at all sufficiently large scalar energies. If \(\varepsilon=+1\), the positive scalar tail in (7) contradicts the strictly negative exponential rate required by (10). Applying this contradiction to an arbitrary finite \(B\) proves that negative labels occur at arbitrarily high energy. ∎

For the positive-tail case, the Poisson theorem also quantifies the missing sign. For all sufficiently large \(E\), writing \(y=\sqrt{2E}\) and \(F\) for the Fourier transform in rotated coordinates,

\[
\sum_{j\in\mathbb Z}[-F(j/y,y)]_+
\ge L(E)-\frac{2Cy}{\sqrt t}
\frac{e^{-\pi ty^2}}{1-e^{-3\pi ty^2}}>0.
\tag{11}
\]

This is a sum of kernel values, not a claim that an actual spectrum occupies those negative labels. Failure of the sufficient pointwise certificate does not imply that a target spectrum exists.

Neither this theorem nor the scalar lemma requires \(g\ge0\). If the seed is nonnegative, it can have the desired strict vacuum sign as discussed below, but that does not remove the negative primary action. The obstruction applies at every fixed \(A\) if \(t,\mu,B\) depend on \(A\), with no uniform threshold in \(A\) needed.

## Gaussian spin localization

Consider the proposed nonperiodic positive seed

\[
g_{s,t}(p,q)=e^{-\pi t(p^2+q^2)}e^{-sJ^2}\sin^2(\pi J),\qquad s,t>0.
\tag{12}
\]

In the angular Fourier convention of (3),

\[
w_s(\nu)=\sqrt{\frac\pi s}\,e^{-\pi^2\nu^2/s},\qquad
\int_{\mathbb R}w_s(\nu)e^{2\pi i\nu J}d\nu=e^{-sJ^2}.
\]

Thus the signed angular density for (12) is

\[
\begin{aligned}
\mu_s(\nu)
&=\frac12w_s(\nu)-\frac14\bigl[w_s(\nu-1)+w_s(\nu+1)\bigr]\\
&=\frac12w_s(\nu)
\left[1-e^{-\pi^2/s}\cosh\!\left(\frac{2\pi^2\nu}{s}\right)\right].
\end{aligned}
\tag{13}
\]

It is strictly negative when

\[
|\nu|>R_s:=\frac{s}{2\pi^2}\operatorname{arcosh}\!\left(e^{\pi^2/s}\right),
\tag{14}
\]

and has unbounded support and all moments. Consequently

\[
\boxed{\widehat g_{s,t}(E,0)<0\quad\text{for every sufficiently large }E.}
\tag{15}
\]

This conclusion holds for every \(s,t>0\), including arbitrary charge-dependent choices. It needs neither a spin scan nor a complex saddle estimate.

An explicit sufficient threshold is available if desired. Put \(R=R_s\), \(R_1=R+1\), \(R_2=R+2\), and

\[
m_s=w_s(R_2)\left[e^{-\pi^2/s}\cosh(2\pi^2R_1/s)-1\right]>0,
\qquad k(r)=\frac{2\pi t}{t^2+r^2}.
\]

On the two shells \(R_1\le|\nu|\le R_2\), the negative angular mass is at least \(m_s\). The positive core contributes at most \(t^{-1}e^{-k(R)E}\), since \(\|\mu_s\|_{\mathrm{TV}}\le1\). Therefore

\[
L(E)\le\frac1t e^{-k(R)E}
-\frac{m_s}{\sqrt{t^2+R_2^2}}e^{-k(R_1)E}<0
\]

whenever

\[
E>\frac{\max\!\left\{0,\log\!\frac{\sqrt{t^2+R_2^2}}{t m_s}\right\}}
{k(R)-k(R_1)}.
\tag{15a}
\]

This bound is deliberately elementary; its validity is uniform over all energies above the displayed parameter-dependent threshold.

The same conclusion about failure of global positivity extends to

\[
g(p,q)=e^{-\pi t(p^2+q^2)}e^{-sJ^2}P(J),
\quad P\ge0,\quad P(0)=0,
\tag{16}
\]

for every nonzero real trigonometric polynomial \(P\) of period one. First suppose \(P\) is even and write

\[
P(J)=c_0+\sum_{n=1}^{N}c_n\cos(2\pi nJ),\qquad c_N\ne0.
\]

Here \(N\ge1\), since a constant satisfying the assumptions would be zero. The angular density is

\[
\mu(\nu)=c_0w_s(\nu)+\frac12\sum_{n=1}^{N}c_n
\bigl[w_s(\nu-n)+w_s(\nu+n)\bigr].
\tag{17}
\]

As \(\nu\to+\infty\), its ratio to \(\tfrac12c_Nw_s(\nu-N)\) tends to one: every other Gaussian has a strictly smaller shift and hence an exponentially vanishing ratio. Evenness gives the same sign at the negative end. The theorem therefore applies with \(\varepsilon=\operatorname{sgn}(c_N)\). A negative outer coefficient forces scalar negativity; a positive outer coefficient forces a positive scalar tail that exceeds the allowable Poisson row sum, and thus forces negativity at another integer spin.

If \(P\) is not even, replace it by \(P_{\mathrm e}(J)=[P(J)+P(-J)]/2\). This is still nonnegative, nonzero, and zero at every integer. Its transformed kernel is the reflection average of the original one:

\[
\widehat g_{\mathrm e}(E,J)
=\frac12\bigl[\widehat g(E,J)+\widehat g(E,-J)\bigr].
\tag{18}
\]

Negativity of this average forces negativity in one of the two original orientations. No parity assumption on the spectrum has been introduced. In particular, (16) excludes every finite sine-power order, even if its order, coefficients, and localization scale grow with the charge.

The signed-tail criterion extends beyond Gaussian spin localization. For example,

\[
\psi_b(J)=\frac{\sin^2(\pi J)}{J^2+b^2},\qquad b>0,
\]

uses \(w_b(\nu)=(\pi/b)e^{-2\pi b|\nu|}\) and the same difference of three shifts as (13). For \(|\nu|>1\), its angular density is exactly

\[
\mu_b(\nu)=\frac12[1-\cosh(2\pi b)]w_b(\nu)<0.
\tag{19}
\]

It therefore has an eventually negative scalar transform. This is a real Fourier sign statement; no spectral-swapping claim is made for this slower angular tail.

## Vacuum and spectral interchange

For the Gaussian-localized polynomial family (16), strict vacuum positivity is automatic. Retain the full four-term vacuum evaluation

\[
\mathcal V_A[f]=f(\xi_0,\xi_0)-f(\xi_1,\xi_0)
-f(\xi_0,\xi_1)+f(\xi_1,\xi_1),
\quad \xi_0^2=-2A,\quad\xi_1^2=2(1-A).
\tag{20}
\]

The four spins are \(0,1,-1,0\), so \(\mathcal V_A[g]=0\). Since \(g\) is nonnegative and nonzero with a Gaussian momentum envelope, the [positive continuum vacuum identity](../../angular-vacuum-sign/continuum-vacuum/REPORT.md) yields

\[
\mathcal V_A[\widehat g-g]
=\int_{\mathbb R^2}W_A(p)W_A(q)g(p,q)\,dp\,dq>0,
\tag{21}
\]

where \(W_A(p)=\cosh(2\pi\sqrt{2A}\,p)-\cosh(2\pi\sqrt{2(A-1)}\,p)\) for \(A\ge1\), with the second cosh replaced by the corresponding cosine for \(0<A<1\). The integral converges absolutely, since the two \(W\) factors have at most exponential growth. Strictness follows from positivity on an open set away from the coordinate axes. Fourier evaluation at these imaginary momenta is justified directly by the Gaussian envelope.

There is also a nonempty parameter range where this family is absolutely swappable through every spectrum in the problem. A sufficient condition is

\[
\boxed{s<\frac{\pi t}{4A}.}
\tag{22}
\]

To verify this without assuming a stronger spectral growth hypothesis, put

\[
\mathscr P_Z(u)=\sum_\alpha d_\alpha e^{-2\pi uE_\alpha}.
\]

The diagonal modular equation, positive vacuum, and \(E_\alpha\ge0\) imply for \(0<u\le1\)

\[
\mathscr P_Z(u)
\le u^{-1}\left[e^{4\pi A/u}+\mathscr P_Z(1)\right].
\tag{23}
\]

For \(u\ge1\), \(\mathscr P_Z(u)\le\mathscr P_Z(1)\). The crossed Gaussian at angular frequency \(\nu\) has positive real temperature \(u_\nu=t/(t^2+\nu^2)\), while every density in (17), including sine terms before reflection averaging, satisfies

\[
|\mu(\nu)|\le C_1\exp\!\left[-\frac{\pi^2}{s}\nu^2+C_2|\nu|\right].
\]

The absolute crossed primary integral is bounded by

\[
\int_{\mathbb R}\frac{|\mu(\nu)|}{\sqrt{t^2+\nu^2}}
\mathscr P_Z(u_\nu)\,d\nu,
\tag{24}
\]

which converges under (22), since its quadratic exponent is at most
\(-[\pi^2/s-4\pi A/t]\nu^2+O(|\nu|)\), up to a polynomial factor. The direct primary integral is bounded by \(\|\mu\|_{\mathrm{TV}}\mathscr P_Z(t)\). The finite vacuum terms also interchange absolutely. Integrating the Gaussian modular identities therefore gives the exact sum rule

\[
\mathcal V_A[f]+\sum_\alpha d_\alpha f(E_\alpha,J_\alpha)=0,
\qquad f=\widehat g-g,
\tag{25}
\]

throughout this sufficient window. No necessity or endpoint assertion is made for (22).

Thus failure of this family cannot be attributed merely to an uncontrolled infinite angular integral: it includes fully swappable functionals with strictly positive vacuum. The obstruction is their unavoidable negative action somewhere on the complete integer-spin primary support.

## Scope

The signed-tail theorem is proved for every \(t>0\), and so complements the [Hardy envelope obstruction](../transverse-poisson.md), whose isotropic nonnegative-seed conclusion requires \(t\ge1\). It includes continuous or discrete unbounded angular measures, arbitrary charge-dependent parameters, and signed seeds satisfying the stated angular hypotheses. It does not exclude angular measures that continue changing sign arbitrarily far out, nor general coupled energy-spin dependence that cannot be written in the separable form (3).

The work supplies no improved universal gap certificate and no change to the audited κ bound. Its exact conclusion is that the proposed nonperiodic Gaussian spin localization, and the larger eventual-sign angular class, cannot supply such a certificate. The obstruction follows from the shell estimate and the exact Poisson identity.

## Check record

The [verifier](verify.py) prints JSON and does not modify the saved result when replayed. Its [recorded output](verification.json) passes at 80 decimal digits. It checks the angular Fourier normalization for sine powers two and four, and compares three scalar transforms against a second calculation that first integrates the original seed over one rotated momentum. The relative discrepancy is below \(10^{-78}\). It also checks a point beyond the analytic threshold (15a), and a positive-scalar row where the scalar coefficient exceeds the rigorous Poisson bound and a direct angular integral finds negative integer-spin action. These finite checks verify normalization and the two obstruction mechanisms; they do not replace either global proof.

Run `uv run research/modular-bootstrap-kappa-bound-2/work/signed-angular-repair/nonperiodic-seed/verify.py` from the repository root.

The full analytic argument, including the shell threshold and sufficient swapping window, passed [independent review](review.md).
