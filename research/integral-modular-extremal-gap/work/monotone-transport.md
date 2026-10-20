# Monotone energy transport at fixed vacuum

Two exact modular spectra with the same canonical vacuum and a positive shifted gap cannot be related by positive mass-preserving transport that only raises energy and raises it strictly on positive mass. More generally, their cumulative spin-summed counts cannot dominate one another unless those energy distributions coincide. The argument uses only imaginary-axis modular symmetry and thermal convergence; integrality is not needed.

The [entry](../ENTRY.md) was fully reread on 2026-10-20 for this exploration. The theorem below is a new deduction in the reduced convention of the [problem](../input/59-integral-modular-extremal-gap.md), with a complete proof and no separate independent review. No new admissible spectrum or numerical gap bound is obtained.

## Signed-measure theorem

Let $\sigma$ be a real signed, locally finite measure on $[0,\infty)$ satisfying

\[
\int_0^\infty e^{-tE}\,|\sigma|(dE)<\infty
\quad\text{for every }t>0.
\tag{1}
\]

Suppose $\sigma$ is supported in $[B,\infty)$ for some $B>0$, and the function

\[
Q(y)=\sqrt y\int_0^\infty e^{-2\pi yE}\,\sigma(dE)
\tag{2}
\]

satisfies $Q(y)=Q(1/y)$ for every $y>0$. Define the cumulative signed mass

\[
D(R)=\sigma([0,R]).
\tag{3}
\]

**Theorem.** If $D(R)\ge0$ for every $R\ge0$, or if $D(R)\le0$ for every $R\ge0$, then $\sigma=0$.

**Proof.** Integration by parts gives

\[
\int_0^\infty e^{-tE}\,\sigma(dE)
=t\int_0^\infty D(E)e^{-tE}\,dE.
\tag{4}
\]

The boundary at zero vanishes because of the positive support gap. The boundary at infinity vanishes under (1). Equivalently, signed Fubini proves (4) directly: the absolute iterated integral is

\[
\int_0^\infty\int_{[0,E]}e^{-tE}\,|\sigma|(du)\,dE
=\frac1t\int_0^\infty e^{-tu}\,|\sigma|(du)<\infty.
\]

Thus

\[
Q(y)=2\pi y^{3/2}\int_0^\infty D(E)e^{-2\pi yE}\,dE.
\tag{5}
\]

Replace $\sigma$ by $-\sigma$ if necessary, so $D\ge0$. If $\sigma\ne0$, its right-continuous cumulative function is not identically zero. There are finite $0\le u<v$ such that

\[
m=\int_u^v D(E)\,dE>0.
\tag{6}
\]

For $y\ge1$, equation (5) implies the hot-temperature lower bound

\[
Q(1/y)\ge
2\pi m\,y^{-3/2}e^{-2\pi v/y}
\ge2\pi m e^{-2\pi v}y^{-3/2}.
\tag{7}
\]

On the other hand, put $M=\int e^{-2\pi E}|\sigma|(dE)<\infty$. The support gap gives the cold-temperature upper bound

\[
|Q(y)|
\le M\sqrt y\,e^{-2\pi B(y-1)}
\qquad(y\ge1).
\tag{8}
\]

Equations (7)–(8) contradict $Q(y)=Q(1/y)$ as $y\to\infty$. Hence $\sigma=0$. $\square$

No finite total mass, finite unweighted first moment, smooth density, or discrete support is assumed. The hypotheses needed here are the positive support gap, the thermal total-variation bounds (1), and the exact symmetry of (2).

## Same-charge cumulative consequence

Let two exact reduced modular functions have the same charge parameter $a$ and the same entire four-term canonical vacuum:

\[
F_i(\tau)=V_a(\tau)+\sqrt y
\int e^{-2\pi yE+2\pi ixJ}\,\nu_i(dE,dJ),
\qquad i=1,2.
\tag{9}
\]

The measures $\nu_i$ are positive, locally finite, thermally summable, and supported on $E\ge|J|$, $J\in\mathbb Z$. Let $\mu_i$ denote their energy marginals after summing all spins, and put

\[
\sigma=\mu_1-\mu_2,\qquad
N_i(R)=\mu_i([0,R]).
\tag{10}
\]

The vacuum cancels exactly in $F_1-F_2$, so its imaginary-axis restriction is (2) and obeys the required $S$ symmetry. Condition (1) follows from the two positive thermal sums.

If both shifted primary gaps are positive, $\sigma$ has a positive support gap. The same conclusion applies more generally whenever the two energy marginals agree below some $B>0$, even if each spectrum separately has a threshold atom. The theorem gives

\[
N_1(R)\ge N_2(R)\ \text{for every }R
\quad\Longrightarrow\quad
\mu_1=\mu_2.
\tag{11}
\]

The reversed inequality has the same consequence. Therefore any nonzero difference of these energy marginals has cumulative counts of both signs. If a second same-charge spectrum improves the first gap, its cumulative count must eventually overtake that of the original spectrum at some finite energy.

Equality of energy marginals does not imply equality of spin-resolved spectra. The argument evaluates only $x=0$.

## Positive upward transport

Suppose $\pi$ is a positive coupling with first marginal $\nu_1$, second marginal $\nu_2$, and

\[
E'\ge E\qquad\pi\text{-almost everywhere}.
\tag{12}
\]

This includes a positive Markov kernel applied to $\nu_1$; the total spectral mass may be infinite. For every finite $R$,

\[
N_1(R)-N_2(R)
=\pi\{E\le R<E'\}\ge0.
\tag{13}
\]

Both cumulative counts are finite, so (13) entails no subtraction of infinite quantities. Under the preceding support-gap hypothesis, (11) forces this crossing mass to vanish for every $R$. Every strict upward move $E'>E$ crosses a rational $R$, hence

\[
\pi\{E'>E\}=0.
\tag{14}
\]

Equivalently, for every $t>0$,

\[
\int e^{-tE}\,\sigma(dE)
=\int\left(e^{-tE}-e^{-tE'}\right)d\pi.
\tag{15}
\]

The integrand is nonnegative and the integral is finite by thermal summability. If the energy marginals coincide, it vanishes, forcing $E'=E$ almost everywhere.

Thus a seed-dependent operation cannot improve a positive shifted gap merely by redistributing existing positive mass upward while retaining the same exact vacuum and modularity. Any nontrivial change of the energy distribution must violate this cumulative dominance condition. Spin changes at unchanged energy remain possible within the scope of this argument.

The positive support gap of the signed energy difference is essential to the proof. If the difference reaches $E=0$, the exponential cold-temperature bound (8) is unavailable, and no no-go statement is made here. Changing the vacuum or the charge also removes the exact homogeneous symmetry used in (2).
