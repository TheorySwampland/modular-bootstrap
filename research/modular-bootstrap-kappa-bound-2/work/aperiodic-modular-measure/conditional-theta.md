# Conditional circle-theta rigidity

An infinite signed combination of circle spectra at radii \(R,2R,3R,\ldots\), with \(R\ge1\), cannot acquire a new discrete integral modular completion by conditionally cancelling its scalar sector. More precisely, the nonzero-spin part already determines that any such completion is a finite circle-theta combination. This result does not assume absolute summability over radii and permits arbitrary changes to the scalar spectrum before imposing full modular covariance.

The proof addresses a genuine escape from the [absolute-radius theorem](../homogeneous-direction/README.md). The subtraction \(\Theta_r-r/\sqrt y\) is exactly modular covariant and makes many infinite radius sums converge even when \(\sum r|c_r|\) diverges. The obstruction is that a discrete scalar completion of this renormalized sum must be periodic in the momentum coordinate. Its bounded Fourier coefficients then force the integral radius coefficients to vanish eventually.

## Statement

Write

\[
\Theta_r(\tau)=\sum_{m,w\in\mathbb Z}
 e^{-\pi y(m^2/r^2+w^2r^2)+2\pi ixmw},
\qquad \tau=x+iy.
\tag{1}
\]

Its states have \(E=(m^2/r^2+w^2r^2)/2\) and \(J=mw\). Fix \(R\ge1\). Suppose a real signed spectrum \(\nu\) has the following properties:

* It is pure, \(E\ge|J|\), with integer spin, locally finite support, integer coefficients, and \(\int e^{-2\pi tE}\,d|\nu|<\infty\) for every \(t>0\).
* Its transform \(\Theta_\nu\) obeys \(\Theta_\nu(-1/\tau)=|\tau|\Theta_\nu(\tau)\) and \(\Theta_\nu(\tau+1)=\Theta_\nu(\tau)\).
* At every nonzero spin, its coefficients equal those of the formal circle sum \(\sum_{n\ge1}c_n\Theta_{nR}\), for real \(c_n\). This is a well-defined local prescription: below bounded energy, only finitely many radii contribute at nonzero spin.

Then only finitely many \(c_n\) are nonzero and

\[
\Theta_\nu=\sum_{n\ge1}c_n\Theta_{nR}.
\tag{2}
\]

Every \(c_n\) is half-integral. If the origin coefficient is zero and the spectrum is nonzero, its signed gap is

\[
g=\frac1{2N^2R^2}\le\frac1{8R^2},
\qquad N=\max\{n:c_n\ne0\}\ge2.
\tag{3}
\]

The bound in this fixed arithmetic-radius family is attained by \(\Theta_R-\Theta_{2R}\). The theorem is a classification of this particular nonzero-spin prescription, not a universal obstruction to an arbitrary homogeneous modular spectrum or a bound on the target \(\kappa_*\).

## Radius coefficient

At spin \(J=1\), the only circle states are \((m,w)=(1,1),(-1,-1)\). Their energy at radius \(nR\) is

\[
E_n=\frac{n^2R^2+(nR)^{-2}}2.
\tag{4}
\]

These energies are distinct because \(r^2+r^{-2}\) is strictly increasing for \(r\ge1\). Thus the coefficient of \(\nu\) at \((E_n,1)\) is exactly \(2c_n\), proving

\[
c_n\in\tfrac12\mathbb Z.
\tag{5}
\]

Thermal convergence at spin one also gives, for every \(t>0\),

\[
\sum_{n\ge1}|c_n|e^{-t n^2}<\infty.
\tag{6}
\]

Polynomial factors can be absorbed by decreasing \(t\). In particular, all Gaussian sums below converge absolutely. This step uses convergence of the final spectral total variation, not absolute convergence of a radius representation.

## Modular renormalization

Poisson summation in \(m\) yields

\[
\Theta_r(\tau)=\frac r{\sqrt y}
\sum_{k,w\in\mathbb Z}
\exp\!\left(-\frac{\pi r^2}{y}|k-w\tau|^2\right).
\tag{7}
\]

Consequently,

\[
F_c(\tau)=\sum_{n\ge1}c_n
\left(\Theta_{nR}(\tau)-\frac{nR}{\sqrt y}\right)
\tag{8}
\]

converges normally on compact subsets of the upper half-plane. Indeed, on such a compact subset the parenthesis is bounded by \(C n e^{-\epsilon n^2}\). Each summand has the full weight-one \(S,T\) covariance: \(y^{-1/2}\) transforms by \(|\tau|\) under \(S\).

Separate the winding-nonzero sum

\[
G_c(\tau)=\sum_{n\ge1}c_n
\sum_{\substack{m\in\mathbb Z\\w\ne0}}
e^{-\pi y(m^2/(nR)^2+w^2(nR)^2)+2\pi ixmw}.
\tag{9}
\]

It is the transform of a locally finite signed discrete spectrum, absolutely thermally convergent by (6). It includes the winding scalar states \(m=0,w\ne0\). Equation (8) becomes

\[
F_c(\tau)=G_c(\tau)+A_c(y),
\tag{10}
\]

where

\[
\begin{aligned}
A_c(y)
&=\sum_{n\ge1}c_n
\left[\sum_{m\in\mathbb Z}e^{-\pi y m^2/(nR)^2}
-\frac{nR}{\sqrt y}\right]\\
&=\frac{2R}{\sqrt y}\sum_{l\ge1}b_l e^{-\pi R^2l^2/y},
\qquad b_l=\sum_{d\mid l}d c_d.
\end{aligned}
\tag{11}
\]

The second equality follows by Poisson summation in each bracket and an absolutely convergent rearrangement. Condition (6) implies \(\sum_l|b_l|e^{-t l^2}<\infty\) for every \(t>0\).

By the nonzero-spin hypothesis, \(\Theta_\nu-G_c=D(y)\) is scalar. It is the Gaussian transform of an even real signed locally finite measure \(\sigma\) on \(\mathbb R\): a coefficient \(d\) at positive scalar energy \(E\) contributes \(d/2\) at each of \(v=\pm\sqrt{2E}\), and an origin coefficient contributes its full mass at zero. Thus

\[
D(y)=\int_{\mathbb R}e^{-\pi yv^2}\,d\sigma(v),
\qquad
\int e^{-t v^2}\,d|\sigma|(v)<\infty\quad(t>0).
\tag{12}
\]

Both \(\Theta_\nu\) and \(F_c\) are modular covariant, so their difference \(D(y)-A_c(y)\) is scalar and modular covariant. Any such scalar function is \(C/\sqrt y\). To see this, its covariance says

\[
h\!\left(\frac{y}{x^2+y^2}\right)=\sqrt{x^2+y^2}\,h(y).
\]

The function \(\sqrt y\,h(y)\) therefore has the same value at \(y\) and every \(u\le1/y\); comparing two positive arguments through a sufficiently small \(u\) makes it constant. We obtain

\[
D(y)=\frac C{\sqrt y}
+\frac{2R}{\sqrt y}\sum_{l\ge1}b_l e^{-\pi R^2l^2/y}.
\tag{13}
\]

## Periodic scalar measure

The following heat-kernel argument needs no temperedness assumption. Define, for \(t>0\),

\[
\begin{aligned}
U(t,z)&=t^{-1/2}\int_{\mathbb R}
e^{-\pi(v-z)^2/t}\,d\sigma(v),\\
W(t,z)&=C+2R\sum_{l\ge1}b_l
e^{-\pi R^2l^2t}\cos(2\pi Rlz).
\end{aligned}
\tag{14}
\]

Both functions are even and entire in \(z\), and both satisfy

\[
\partial_t U=\frac1{4\pi}\partial_z^2U,
\qquad
\partial_t W=\frac1{4\pi}\partial_z^2W.
\tag{15}
\]

These statements follow by Gaussian domination, using (12) and the Gaussian summability of \(b_l\). Equation (13), with \(y=1/t\), is exactly \(U(t,0)=W(t,0)\). Repeated differentiation in \(t\), followed by (15), identifies every even Taylor coefficient in \(z\). Every odd coefficient vanishes. Hence

\[
U(t,z)=W(t,z)\qquad(t>0,\ z\in\mathbb C).
\tag{16}
\]

In particular, \(U(t,x)\) has period \(1/R\) for real \(x\). As \(t\downarrow0\), its measure \(U(t,x)\,dx\) converges distributionally on compact sets to \(\sigma\). This is the usual Gaussian approximate identity; the Gaussian integrability in (12) controls the tail outside any fixed compact set uniformly for sufficiently small \(t\). Therefore \(\sigma\) itself is \(1/R\)-periodic.

A locally finite signed periodic measure has finite total variation in one period. Its Fourier coefficients are bounded. Comparing (14) with its heat evolution gives, for \(l\ge1\),

\[
b_l=\int_{[0,1/R)}e^{-2\pi iRl v}\,d\sigma(v),
\qquad |b_l|\le B:=|\sigma|([0,1/R)).
\tag{17}
\]

The endpoint convention is immaterial provided each period contains exactly one representative of a boundary atom.

## Finite support

Finite divisor inversion of (11) gives

\[
n c_n=\sum_{d\mid n}\mu_{\mathrm{Mob}}(n/d)b_d.
\tag{18}
\]

Using the elementary bound \(\tau(n)\le2\sqrt n\),

\[
|c_n|\le\frac{B\tau(n)}n\le\frac{2B}{\sqrt n}.
\tag{19}
\]

Since each \(c_n\) is half-integral, it vanishes for \(n>16B^2\). Thus the radius sum is finite.

Returning to (11) and (13), the scalar measure \(\sigma\) differs from the finite momentum-comb measure by a constant multiple of Lebesgue measure, with coefficient \(C-R\sum_n n c_n\). Both scalar spectral measures are discrete, so this coefficient is zero. One may justify the measure identification either with (14) or with uniqueness of the even Gaussian transform under (12). This proves (2).

The origin coefficient in (2) is \(\sum_n c_n\). When it vanishes and the direction is nonzero, at least two radii occur, hence \(N\ge2\). The unique lowest scalar belongs to the largest radius \(NR\), at energy \(1/(2N^2R^2)\), proving (3).

The integrality step has content. For example, \(c_n=\mu_{\mathrm{Mob}}(n)/n\) gives \(b_l=\mathbf1_{l=1}\). Its infinite modular renormalization exists, but its scalar remainder is

\[
A_c(y)=\frac{2R}{\sqrt y}e^{-\pi R^2/y}
=\int_{\mathbb R}e^{-\pi yv^2}
\,2R\cos(2\pi Rv)\,dv.
\tag{20}
\]

It has a signed continuous scalar density and nonintegral nonzero-spin coefficients. Conditional renormalization therefore supplies actual modular functions; it does not supply the required discrete integral spectrum.

## Möbius cancellation

A tempting conditional construction illustrates why spectral coefficient cancellation alone is insufficient. Let \(P\) be a squarefree product of finitely many primes and put

\[
B_P(\tau)=\sum_{d\mid P}\mu_{\mathrm{Mob}}(d)\Theta_{dR}(\tau).
\tag{21}
\]

For a fixed rational momentum \(v=p/(qR)\) in lowest terms, its momentum-comb coefficient eventually vanishes as \(P\) includes the prime factors of \(q\) and at least one further prime. For nonsquarefree \(q\), it never occurs. Thus the formal coefficientwise limit appears to remove every nonzero momentum scalar while retaining the winding and nonzero-spin spectrum with \(c_n=\mu_{\mathrm{Mob}}(n)\). That retained spectrum is locally finite, integral, and has gap \(R^2/2\).

Nevertheless, the theta transforms do not converge to it. The exact decomposition is

\[
B_P(\tau)=
\frac R{\sqrt y}\prod_{p\mid P}(1-p)
+\sum_{d\mid P}\mu_{\mathrm{Mob}}(d)
\left(\Theta_{dR}(\tau)-\frac{dR}{\sqrt y}\right).
\tag{22}
\]

As the prime set exhausts all primes, the second term converges normally to \(F_\mu\), while the first diverges in magnitude. Removing that exact modular continuum term leaves \(F_\mu=G_\mu+A_\mu\), not \(G_\mu\). Here

\[
A_\mu(y)=\frac{2R}{\sqrt y}\sum_{l\ge1}
\left(\sum_{d\mid l}\mu_{\mathrm{Mob}}(d)d\right)
e^{-\pi R^2l^2/y}.
\tag{23}
\]

This scalar term is nonzero: its first coefficient is one. It tends to zero exponentially as \(y\downarrow0\), so it is not a nonzero multiple of \(y^{-1/2}\). It cannot be discarded while preserving full \(S\) covariance. Nor can any alternative discrete scalar completion repair \(G_\mu\): the theorem would force \(\mu_{\mathrm{Mob}}(n)\) to be eventually zero.

## Square-root radius

For radii \(R\sqrt n\), \(R\ge1\), the same spin-one and renormalization arguments apply, but the scalar heat frequencies become \(R\sqrt l\). Here spin-one thermal convergence gives \(\sum_n|c_n|e^{-tn}<\infty\) for every \(t>0\), with \(n\) in place of the \(n^2\) in (6). This ensures convergence of the heat series below and all its derivatives on compact subsets with \(t>0\). The exact coefficient relation is

\[
b_l=\sum_{m^2\mid l}\sqrt{l/m^2}\,c_{l/m^2},
\qquad
\sqrt n\,c_n=\sum_{m^2\mid n}\mu_{\mathrm{Mob}}(m)b_{n/m^2}.
\tag{24}
\]

The heat series is

\[
W(t,z)=C+2R\sum_{l\ge1}b_l e^{-\pi R^2lt}
\cos(2\pi R\sqrt l\,z).
\tag{25}
\]

Unlike (14), it need not be periodic. Whether its boundary value at \(t\downarrow0\) can be a locally finite discrete scalar measure with the required gap remains unresolved here. The finite inversion in (24) gives a useful restriction: if \(|b_l|=O(l^{1/2-\epsilon})\) for any fixed \(\epsilon>0\), then \(c_n\to0\), hence the half-integral coefficients are eventually zero. For the proof, decrease \(\epsilon\) if necessary so that \(0<\epsilon<1/2\). The right side of (24) is then bounded by \(O(n^{1/2-\epsilon}\tau(n))\), and the elementary divisor estimate \(\tau(n)=O_\epsilon(n^{\epsilon/2})\) finishes the argument. In particular, bounded dual scalar weights cannot support a genuinely infinite integral construction in this family. The missing possibility requires larger weights and an atomic real scalar boundary measure; no existence claim is made.

## Scope

No summation order for \(\sum c_n\Theta_{nR}\) is assumed in the theorem. It starts from the final nonzero-spin coefficients and allows the scalar spectrum to be chosen independently. Therefore grouped sums, telescoping, divisor cancellation, and subtraction of modular continuum terms are covered whenever they retain this arithmetic-radius nonzero-spin prescription and produce a signed spectrum with absolute thermal convergence.

The finite-support conclusion also holds for every fixed base \(R>0\). The only change is at the spin-one step: two distinct indices have the same energy in (4) precisely when \(nmR^2=1\), the T-duality relation. Only finitely many indices can participate in such pairs. Thus all sufficiently large \(c_n\) are individually half-integral, and (6) still holds. The remaining proof gives \(c_n\to0\) and hence eventual vanishing. The individual half-integrality claim and the explicit gap formula (3) are retained in their stated \(R\ge1\) form; for smaller bases, first combine T-dual radii. In particular, this finite-support conclusion covers any rational-multiple radius family with bounded denominators, by taking a common denominator and a smaller positive base.

The proof does not cover all rational radii with unbounded denominators, or the family \(R\sqrt n\). For \(R\sqrt n\), the analogue of the right side of (13) has frequency support \(R\sqrt l\), which no longer forces a periodic real scalar measure. These are distinct unresolved cases. The result also does not exclude a conditionally defined theta construction that changes the nonzero-spin prescription, or a nonintegral final spectrum.

All mathematical claims above are proved here from Poisson summation, Gaussian uniqueness, and finite Möbius inversion. They do not use a spectral truncation or a regularized rearrangement of an infinite divergent divisor sum. The main theorem and the square-root-radius addition passed separate independent checks by `/root/direct_primal_route/moment_order`; the parent also reviewed both. The exact verdicts and scope are recorded in [conditional-review.md](conditional-review.md).
