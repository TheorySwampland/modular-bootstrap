# Fourier seam obstruction at fixed central charge

This note checks the infinite-spin limit of [linear angular resolution](../growing-crossing/linear-angular.md) at one fixed warm height. It establishes an obstruction to the raw interval Fourier perturbation argument, not an obstruction to the existence of a full modular spectrum. The distinction matters: an exact solution could cancel every endpoint mismatch between the cold vacuum and the cold primary sum.

Fix

\[
0<v<\sqrt3/2,\qquad b=1/2,\qquad R(x)=x^2+v^2,\qquad r=R(b)=v^2+1/4.
\]

Fourier coefficients below mean coefficients on the fundamental interval,

\[
\widehat f(n)=\int_{-b}^{b}f(x)e^{-2\pi inx}\,dx,\qquad n\in\mathbb Z.
\]

The normalized cold vacuum is

\[
H_{a,v}(x)=R(x)^{-1/2}
e^{2\pi av/R(x)-2\pi a/v}Q(S(x+iv)),
\qquad Q(w)=|1-e^{2\pi iw}|^2.
\tag{1}
\]

## Endpoint formula

If \(f\) is even and \(C^4\) on \([-b,b]\), integration by parts gives

\[
\widehat f(n)
=\frac{f'(b)(-1)^n}{2\pi^2n^2}+O_f(n^{-4})
\qquad (|n|\longrightarrow\infty).
\tag{2}
\]

Indeed, the value boundary term vanishes by evenness, the first-derivative boundary term is \(2(-1)^nf'(b)\), and two further integrations bound the remainder. Equation (2) describes the derivative mismatch in the periodic extension of the interval function. Evenness makes the values agree at the two endpoints; it does not make their derivatives agree.

Consequently, if \(f'(b)<0\), all sufficiently large even-indexed Fourier coefficients are negative and all sufficiently large odd-indexed coefficients are positive. A small nonzero derivative mismatch therefore dominates any exponentially decaying positive reference sequence eventually.

## Actual vacuum source

Write \(Q_v(x)=Q(S(x+iv))\). This is a positive, even, real-analytic function on the real axis, independent of \(a\). Positivity follows because the S-transformed height is positive, so the corresponding \(q\) has modulus strictly less than one. Logarithmic differentiation of (1) gives

\[
\frac{H_{a,v}'(b)}{H_{a,v}(b)}
=-\frac b r-\frac{4\pi avb}{r^2}
+\frac{Q_v'(b)}{Q_v(b)}
=-\frac{2\pi v}{r^2}a+O_v(1).
\tag{3}
\]

In particular, for every fixed \(v\), the actual cold vacuum has \(H_{a,v}'(b)<0\) for all sufficiently large real \(a\). Moreover,

\[
H_{a,v}(b)=r^{-1/2}Q_v(b)e^{-\delta_ba},
\qquad \delta_b=\frac{\pi}{2vr},
\tag{4}
\]

so its derivative mismatch is nonzero but exponentially small in \(a\). At any one fixed such \(a\), however, (2) gives

\[
\widehat H_{a,v}(n)
=\frac{H_{a,v}'(b)(-1)^n}{2\pi^2n^2}
+O_{a,v}(n^{-4}).
\tag{5}
\]

This already rules out positivity of the raw cold-vacuum interval coefficients at arbitrarily large spin.

The same conclusion holds with the exact warm vacuum and the prescribed unit scalar pin retained. For a fixed \(\kappa>0\), define the normalized source

\[
\begin{aligned}
B_{a,v,\kappa}(x)=H_{a,v}(x)
-e^{2\pi a(v-v^{-1})}Q(x+iv)\\
\hspace{2em}
-e^{-2\pi a/v}
\left[e^{-2\pi v\kappa a}
-R(x)^{-1/2}e^{-2\pi\kappa av/R(x)}\right].
\end{aligned}
\tag{6}
\]

This is cold vacuum minus warm vacuum minus the pin's warm-minus-cold contribution, with the normalization of the earlier construction. The warm-vacuum derivative vanishes at \(b\), and the warm pin is constant. The ratio of the cold-pin value to the cold-vacuum value at \(b\) is exactly

\[
\frac{e^{-2\pi a/v}r^{-1/2}e^{-2\pi\kappa av/r}}
{H_{a,v}(b)}
=Q_v(b)^{-1}e^{-2\pi(1+\kappa)av/r}.
\tag{7}
\]

Both logarithmic derivatives are \(O_{v,\kappa}(a)\), while the vacuum derivative has the nonzero negative leading term in (3). Thus

\[
B_{a,v,\kappa}'(b)<0
\tag{8}
\]

for every sufficiently large real \(a\). Applying (2) to \(B\) proves that the full actual source has negative coefficients at every sufficiently large even spin. The warm vacuum has Fourier support only at \(0,\pm1\), and the warm pin only at \(0\); these terms cannot change the high-spin sign directly.

The limits in this statement are ordered: first fix sufficiently large \(a\), then let \(|n|\to\infty\). This does not contradict the previously established positive construction on \(M=O(a)\) grids.

## Positive density and periodization error

The positive continuous density from the earlier construction has the exact form, for \(n>0\),

\[
p_{a,v}(n)
=e^{-2\pi a/v}e^{-2\pi vn}
\int_0^\infty e^{-4\pi vz}\rho_a(n+z)\rho_a(z)\,dz,
\tag{9}
\]

where

\[
\rho_a(t)=\sqrt2\,t^{-1/2}
\left[\cosh(2\pi\sqrt{2at})
-\cosh(2\pi\sqrt{2(a-2)t})\right].
\]

At fixed \(a>2\),

\[
\rho_a(n)\sim\frac1{\sqrt2}\,n^{-1/2}e^{2\pi\sqrt{2an}},
\qquad
\frac{\rho_a(n+z)}{\rho_a(n)}\longrightarrow1
\tag{10}
\]

for each fixed \(z\ge0\). The ratio is bounded, for sufficiently large \(n\), by a constant times \(e^{2\pi\sqrt{2az}}\). This follows from \(\sqrt{n+z}-\sqrt n\le\sqrt z\) and a fixed lower bound on the leading exponential term in \(\rho_a(n)\). The factor \(e^{-4\pi vz}\rho_a(z)\) then provides an integrable dominant function. Dominated convergence in (9), followed by the exact Laplace identity for \(\rho_a\), yields

\[
p_{a,v}(n)\sim C_{a,v}\,n^{-1/2}
e^{-2\pi vn+2\pi\sqrt{2an}},
\tag{11}
\]

\[
C_{a,v}
=\frac1{2\sqrt v}\,e^{-3\pi a/(2v)}
(1-e^{-\pi/v})>0.
\tag{12}
\]

The same formula holds with \(|n|\) by symmetry.

Let \(\mathscr P H(x)=\sum_{m\in\mathbb Z}H(x+m)\), whose Fourier coefficients are \(p_{a,v}(n)\), and let \(D=\mathscr P H-H\) on the fundamental interval. Then

\[
\widehat D(n)=p_{a,v}(n)-\widehat H(n).
\tag{13}
\]

Equations (5) and (11) imply, for all sufficiently large fixed \(a\),

\[
\frac{|\widehat D(n)|}{p_{a,v}(n)}\longrightarrow\infty.
\tag{14}
\]

Thus the periodization error has an alternating polynomial Fourier tail even though its pointwise size is exponentially small in \(a\). A fixed-\(a\) extension cannot control it by a uniformly small error relative to \(p_{a,v}(n)\).

## Cold operator column

Normalize the direct warm coefficient of a primary at \((E,J)\) to one. Its cold column on the interval is

\[
k_{E,J}(x)=R(x)^{-1/2}
e^{-2\pi vE(R(x)^{-1}-1)}
e^{-2\pi ixJ/R(x)}.
\tag{15}
\]

For a scalar column,

\[
k_{E,0}'(b)
=k_{E,0}(b)\frac b r
\left(\frac{4\pi vE}{r}-1\right).
\tag{16}
\]

Whenever \(E>r/(4\pi v)\), this is positive and (2) gives

\[
\widehat k_{E,0}(n)
=\frac{k_{E,0}'(b)(-1)^n}{2\pi^2n^2}
+O_{E,v}(n^{-4}).
\tag{17}
\]

Consider the natural relative norm

\[
\|z\|_p=\sup_{n\in\mathbb Z}\frac{|z_n|}{p_{a,v}(n)}.
\tag{18}
\]

A vector supported at spin zero lies in this space. If its assigned scalar energy satisfies the preceding strict inequality, its cold image does not lie in the space, by (11) and (17). Hence the raw Fourier cold operator is not an endomorphism of this space, let alone a small bounded operator. The same obstruction applies to any positive reference weight with exponentially decaying tails. Multiplying the column by an arbitrarily small fixed nonzero prefactor does not change this conclusion.

For a signed nonzero-spin column, already the endpoint values generally differ:

\[
k_{E,J}(b)-k_{E,J}(-b)
=-2i\,r^{-1/2}e^{-2\pi vE(r^{-1}-1)}
\sin(\pi J/r).
\tag{19}
\]

If the sine is nonzero, integration by parts gives a nonzero alternating \(1/n\) tail. At special heights, including \(v=1/2\), this value mismatch vanishes for every integer spin; the scalar derivative obstruction (17) still applies. Pairing opposite spins removes the value mismatch but does not generically remove the derivative mismatch.

There is also a global reason no nonzero individual cold column can have every endpoint derivative matched. The function (15) is real analytic on the entire real axis and tends to zero at both infinities. If all endpoint derivatives matched, its local analytic periodic extension would identify it with its translate by one on a nonempty interval, and real-analytic continuation would make it periodic everywhere. A nonzero periodic continuous function cannot tend to zero at infinity. Thus some finite-order mismatch always remains, even in an exceptional column for which (16) vanishes.

Integrating by parts through the first mismatched derivative gives a nonzero alternating polynomial leading term in its Fourier coefficients. Hence every individual cold column exits every exponentially weighted coefficient space of this kind. Choosing special spin-dependent energies can postpone the first nonzero mismatch; it cannot make the raw cold operator preserve the space on finitely supported inputs.

## Failure of primary periodization

The vacuum periodization converges because its null-state factor yields \(H(x)=O_{a,v}(|x|^{-3})\). The corresponding operation on one primary column diverges. From (15),

\[
k_{E,J}(x)=\frac{e^{2\pi vE}}{|x|}+O_{E,J,v}(|x|^{-2})
\qquad (|x|\longrightarrow\infty).
\tag{20}
\]

In particular, its real part is eventually positive and its symmetric integer-translation sum diverges logarithmically. Parity pairing doubles the positive leading term. The cold operator therefore cannot be made periodic by the same absolutely convergent periodization that produced the positive vacuum coefficients. A regularized replacement would be a different construction and would require its own positivity and crossing proof.

## Scope

The result identifies three exact fixed-\(a\) obstructions to directly sending the finite-grid construction to infinite angular resolution:

* The actual source has an alternating, sign-changing polynomial tail.
* A single cold primary column exits the natural exponentially weighted positive-coefficient space.
* Direct primary periodization diverges.

None proves that the complete crossing equation has no positive solution. In an exact solution, cold primary contributions can cancel the vacuum's derivative mismatch, and all higher mismatches must cancel as well. Under parity, this requires the total cold expression to have every odd derivative zero at \(x=1/2\). A successful infinite-spin approach must encode these simultaneous matching conditions or use a formulation that controls them. It cannot obtain positivity merely by treating the raw periodization error and raw cold operator as uniformly small perturbations of the positive density (11).
