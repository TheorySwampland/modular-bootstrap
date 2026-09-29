# Local crossing with one thermal anchor

## Status

This strengthens the [integer compactness criterion](../../output/integer-compactness.md): a single bounded thermal crossing residual and arbitrarily accurate crossing on a fixed open patch suffice for exact full modularity. No construction of all finite stages is supplied. Consequently this does not change the known κ interval.

The proof uses positivity twice: first for compactness at one temperature, and then to turn analytic continuation of the limiting thermal transform into genuine thermal convergence at every positive temperature. Merely continuing a signed transform would not justify the second step.

## Criterion

Use \(E=\widehat E\), \(X_b\), \(V_a\), \(g_z\), \(R_{a,\mu}\), and \(P_\mu\) from the parent result. Fix \(a,b>0\), a real \(t>1\) with

\[
q_b(t)=t e^{-2\pi(t-t^{-1})b}<1,
\qquad s=t^{-1}<1,
\]

and a finite constant \(C>0\). Define the open lens

\[
\Omega_s=\{z=x+iy:y>s,\quad y/(x^2+y^2)>s\}.
\tag{1}
\]

This is the intersection of the half-plane \(y>s\) and the open disk of radius \(1/(2s)\) centered at \(i/(2s)\). It is convex, connected, and contains \(i\). Choose a nonempty open set \(U\subset\Omega_s\) and a fixed countable dense sequence \(z_j\in U\).

**Theorem.** The following statements are equivalent.

1. A spectrum in \(\mathcal U_{12a+1}\) has exact shifted gap \(b\).
2. For every positive integer \(n\), a finite integer counting measure \(\mu_n\ge0\) on \(X_b\) contains an atom at \(E=b\) and satisfies

    \[
    |R_{a,\mu_n}(it)|\le C,
    \qquad
    \max_{j\le n}|R_{a,\mu_n}(z_j)|\le 1/n.
    \tag{2}
    \]

Taking \(C=1\) is sufficient. The implication from (2) to (1) also holds for \(C=0\), but a truncated exact spectrum need not have an exactly zero anchor residual, so zero is excluded from the equivalence statement. There is no parity restriction. Integer spins can be arbitrarily large subject to \(|J|\le E\).

The anchor residual need only be bounded; it need not tend to zero. Every stage uses the same \(a,b,t,C,U\). In particular, increasing \(a\) with \(n\) does not meet the premise.

An equivalent version replaces the anchor residual inequality by the direct thermal cap

\[
P_{\mu_n}(s)\le M_{a,b,t}(0)
={\sqrt tD_a(t)\over1-q_b(t)}.
\tag{2a}
\]

Necessity follows because every exact spectrum obeys this cap and truncation decreases its left side. The sufficiency proof below needs only a finite cap, so it applies directly. Any certified larger cap also yields an equivalent criterion. This formulation uses a positive linear inequality without anchor cancellation.

## Compactness above one temperature

The parent two-temperature estimate gives

\[
P_{\mu_n}(s)\le M:={\sqrt t[D_a(t)+C]\over1-q_b(t)}.
\tag{3}
\]

Thus the number of unit atoms below \(L\) is at most \(M e^{2\pi sL}\). A diagonal subsequence converges vaguely to a locally finite integer counting measure \(\mu\ge0\) on \(X_b\). The unit atom at \(E=b\) survives after taking a constant-spin subsequence and removing that unit atom before extraction. All these steps are exactly the local-count compactness argument of the parent theorem.

For each \(u>s\), positivity gives the uniform tail estimate

\[
\int_{E>L}e^{-2\pi uE}\,d\mu_n
\le M e^{-2\pi(u-s)L}.
\tag{4}
\]

The limiting measure therefore has \(P_\mu(u)<\infty\) for every \(u>s\), and the primary transforms converge locally uniformly on \(y>s\). Applying this at both \(z\) and \(Sz\) gives locally uniform convergence of residuals on \(\Omega_s\). Hence \(R_{a,\mu}=0\) at every \(z_j\), and then throughout \(U\) by continuity.

## Analytic propagation inside the lens

Put \(p=y-ix\) and \(q=y+ix\), with complexified independent coordinates \(x,y\). The primary transform without the square-root prefactor is

\[
H_\mu(p,q)=\int
e^{-\pi p(E+J)-\pi q(E-J)}\,d\mu.
\tag{5}
\]

Because \(E\pm J\ge0\), this is jointly holomorphic whenever \(\operatorname{Re}p>s\) and \(\operatorname{Re}q>s\). On compact subsets, a positive distance from these boundaries absorbs every derivative factor by exponential decay. Modular S sends \((p,q)\) to \((1/p,1/q)\). Thus \(R_{a,\mu}\) is real analytic throughout \(\Omega_s\); the vacuum and square-root prefactors are analytic there as well.

The identity theorem for real-analytic functions on a connected domain gives \(R_{a,\mu}=0\) throughout \(\Omega_s\). In particular, for every real \(u\in(s,1/s)\),

\[
P_\mu(u)+v_a(u)
=u^{-1}[P_\mu(1/u)+v_a(1/u)],
\quad
v_a(u)=e^{2\pi au}(1-e^{-2\pi u})^2.
\tag{6}
\]

This step uses a genuinely open two-dimensional crossing set. A dense set only on the imaginary axis does not give full crossing.

## Positive Laplace continuation lemma

**Lemma.** Let \(\nu\ge0\) be a measure on \([b,\infty)\), \(b\ge0\), whose Laplace transform

\[
L(u)=\int e^{-2\pi uE}\,d\nu(E)
\]

is finite for \(u>s\), with \(0<s<1\). Suppose an entire function \(v\) obeys

\[
L(u)+v(u)=u^{-1}[L(1/u)+v(1/u)]
\quad(s<u<1/s).
\tag{7}
\]

Then \(L(u)<\infty\) for every real \(u>0\).

**Proof.** Set

\[
\sigma=\inf\{u>0:L(u)<\infty\}\in[0,s].
\]

Monotonicity makes \(L\) finite for every \(u>\sigma\), and its integral is holomorphic on \(\operatorname{Re}u>\sigma\). If \(\sigma=0\), the claim follows. Suppose \(\sigma>0\).

The expression

\[
\Psi(u)=u^{-1}[L(1/u)+v(1/u)]-v(u)
\tag{8}
\]

is holomorphic in the disk \(\operatorname{Re}(1/u)>s\), which contains every real \(u\in(0,1/s)\), including \(\sigma\). On the connected intersection of that disk with \(\operatorname{Re}u>\sigma\), the holomorphic functions \(L\) and \(\Psi\) agree by (7) and the one-variable identity theorem. Consequently \(L\) has a holomorphic continuation through the real point \(\sigma\).

Choose \(r>0\) such that \(r<2\sigma\) and this continuation is holomorphic on \(|u-\sigma|<r\). Set \(u_0=\sigma+r/4\). Its Taylor series converges absolutely for \(|u-u_0|<3r/4\). Differentiation under the convergent integral at \(u_0>\sigma\) gives

\[
(-1)^k L^{(k)}(u_0)
=(2\pi)^k\int E^k e^{-2\pi u_0E}\,d\nu(E)\ge0.
\]

At \(h=r/2\), the Taylor series for \(L(u_0-h)\) has nonnegative terms and is finite. Tonelli's theorem yields

\[
\begin{aligned}
\sum_{k\ge0}{(-h)^kL^{(k)}(u_0)\over k!}
&=\int e^{-2\pi u_0E}
\sum_{k\ge0}{(2\pi hE)^k\over k!}\,d\nu(E)\\
&=\int e^{-2\pi(u_0-h)E}\,d\nu(E)<\infty.
\end{aligned}
\]

But \(u_0-h=\sigma-r/4\in(0,\sigma)\), contradicting the definition of \(\sigma\). Therefore \(\sigma=0\). This argument is the positive-coefficient obstruction to analytic continuation across a finite convergence abscissa, supplied here in full rather than assumed as an external theorem.

## Completion of the criterion

Apply the lemma to the energy pushforward of \(\mu\), with \(v=v_a\), using (6). The limit has finite thermal transforms at every positive temperature. Its full residual is now real analytic on all of \(\mathbb H\), vanishes on \(U\), and therefore vanishes everywhere. Integer spins give T invariance. The unique vacuum, integer multiplicities, local finiteness, pure support, and exact gap have already survived compactness, proving the reverse implication.

For necessity with \(C>0\), truncate an exact spectrum at a finite energy large enough that its residual at the anchor is at most \(C\) and at the first \(n\) patch samples is at most \(1/n\), retaining its first level. Absolute thermal convergence justifies all finitely many truncation estimates.

## Mixed derivative corollary

With the same \(a,b,t,s\), exact target-spectrum existence is also equivalent to the existence, for every integer \(n\ge1\), of a finite integer pure measure \(\mu_n\) with an atom at \(E=b\), the fixed cap (2a), and

\[
\left|
\partial_x^j\partial_y^k R_{a,\mu_n}(x+iy)
\big|_{(x,y)=(0,1)}
\right|\le1/n
\qquad(j,k\ge0,\ j+k\le n).
\tag{9}
\]

These are all mixed derivatives of the full complex residual, not merely derivatives along the imaginary axis. Any stage tolerances tending to zero for every fixed pair \((j,k)\) give the same sufficient condition.

To prove sufficiency, use the cap to extract the same integer measure limit. Since \(s<1\), a fixed complex neighborhood of \((x,y)=(0,1)\) has

\[
\operatorname{Re}(y\pm ix)>s,\qquad
\operatorname{Re}(y\pm ix)^{-1}>s.
\]

The thermal tail estimate, with a positive margin above \(s\), gives locally uniform holomorphic convergence of the residuals there. Cauchy's formula passes each mixed derivative to the limit. Every derivative in (9) vanishes in the limit, so its analytic Taylor series is identically zero near \(i\). The local criterion's propagation and positive-Laplace argument then apply.

Conversely, derivatives of any fixed finite order of an exact spectrum's truncated residual converge to zero: polynomial factors in \(E,J\) are absorbed by a slightly hotter convergent thermal transform, using \(|J|\le E\). Choose one sufficiently large finite cutoff for all derivatives through order \(n\); truncation preserves the cap and the exact first level.

This corollary isolates the missing premise in a finite-jet construction: arbitrary jet depth alone is insufficient if the thermal cap grows with depth or the lower central-charge threshold grows with depth. A common cap at each fixed \(a\), all mixed crossing derivatives, and all depths are required.

## Research consequence

The criterion removes the need to move observations toward arbitrarily hot temperatures or toward the cusp while solving the finite stages. At fixed \(a,b\), one bounded anchor and one fixed open patch suffice. The [analytic interpolation certificate](interpolation.md) gives explicit finite grids on that patch whose degrees grow as \(O(a+\log(1/\varepsilon))\) when the gap ratio, anchor, and patch geometry stay fixed and the anchor bound is fixed.

This does not provide a constructive modulus for the eventual hot-temperature tail, nor a finite stopping rule proving exact existence. The positive-Laplace argument applies to the limiting measure. Finite candidates can still have severe crossing failure outside the patch. The unresolved research step remains a proof of feasibility at every accuracy for each fixed \(a\), with one threshold in \(a\) for each proposed κ interval.

The parent proof's use of arbitrarily large anchors was sufficient for direct thermal-tail convergence on every compact set. It is not necessary once exact local crossing of the limit is combined with analytic continuation and positivity. Statements about a generic thermally bounded cone without this limiting crossing identity are unaffected.
