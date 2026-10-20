# A positive witness for a finite rational-cusp network

Date: 2026-10-20. Status: an exact positive primary moment witness is constructed below for a fixed finite family of modular evaluations at rational cusps. The family includes genuinely coupled residue sectors, not only the cusp-\(1/2\) parity equation. Its coefficients may depend arbitrarily on the central charge.

For all sufficiently large \(a=(c-1)/12\), the witness is supported at \(E\ge a\), with integral spins in a fixed bounded set. Consequently no functional in this fixed evaluation family can have both nonnegative action on every allowed primary above a proposed gap \(g\le a\) and positive complete vacuum action. This is an exact statement about all coefficients in the family, including exponentially accurate cancellations. It is not a restriction on all modular functionals, a construction of a modular spectrum, or a new spectral upper bound.

The [entry](../ENTRY.md) was read in full. No numerical scan or certificate replay was used. The companion [Gaussian parity envelope](gaussian-parity-envelope.md) proves a stronger strict-sign result for fixed finite thermal and parity jets, including fixed derivative orders. The present note adds a finite network of rational spin characters and cusp exchanges; it does not claim the jet extension for every such network.

## Coupled cusp equation

Let \(q\ge2\), let \(r\) be a unit modulo \(q\), and choose the unit \(s\) satisfying
\[
rs\equiv-1\pmod q.
\tag{1}
\]
The map \(r\mapsto s\) is an involution. With integer representatives for \(r,s\), the matrix
\[
M_{q,r}=
\begin{pmatrix}
s&-(rs+1)/q\\
q&-r
\end{pmatrix}
\in {\rm SL}_2(\mathbb Z)
\]
maps the vertical line through \(r/q\) to the one through \(s/q\):
\[
M_{q,r}\left(\frac rq+iy\right)
=\frac sq+\frac{i}{q^2y}.
\tag{2}
\]

The reduced partition function
\[
\mathcal Z(\tau)=\sqrt{\operatorname{Im}\tau}\,|\eta(\tau)|^2Z(\tau,\bar\tau)
\]
is modular invariant, and a primary of energy \(E=h+\bar h-a\) and spin \(J=h-\bar h\) contributes
\[
\sqrt y\,e^{-2\pi yE}e^{2\pi ixJ}.
\]
Put \(t=qy\). The real part of the crossing equation from (2), after multiplying by \(\sqrt q\), has the exact primary kernel
\[
K_{q,r,t}(E,J)
=\sqrt t\,\chi_{q,r}(J)e^{-2\pi tE/q}
-t^{-1/2}\chi_{q,s}(J)e^{-2\pi E/(qt)},
\qquad
\chi_{q,r}(J)=\cos\frac{2\pi rJ}{q}.
\tag{3}
\]
The thermal case is included by setting \(q=1\), \(r=s=0\), \(\chi_{1,0}=1\).

The kernel for \(q=2\) is the parity kernel. More generally the sector is self-coupled only when \(s=\pm r\) modulo \(q\), since the cosine characters identify \(r\) with \(-r\). Equation (3) applies without this restriction and therefore includes exchanges between different residue characters.

The reciprocal relation
\[
K_{q,s,1/t}=-K_{q,r,t}
\tag{4}
\]
allows every evaluation with \(t>1\) to be oriented with \(t<1\). At \(t=1\), the kernel is
\[
K_{q,r,1}(E,J)
=[\chi_{q,r}(J)-\chi_{q,s}(J)]e^{-2\pi E/q}.
\tag{5}
\]
It vanishes when the two cosine characters coincide. Otherwise retain one orientation for each two-element orbit of the involution.

One may also take the imaginary part of the crossing equation. Its vacuum action is zero, and its kernel is odd under \(J\mapsto-J\). A functional nonnegative at both allowed spins \(J\) and \(-J\) has a nonnegative even part, with the same vacuum action. Thus sine sectors cannot evade the obstruction below. The constructed witness is symmetric in spin and matches the sine equations exactly with zero on each side.

## Complete vacuum target

For a unit \(r\) modulo \(q\), define
\[
H_{q,r}(u)
=1-2e^{-2\pi u/q}\cos\frac{2\pi r}{q}
+e^{-4\pi u/q}>0,
\qquad u>0.
\tag{6}
\]
For the thermal sector use
\[
H_{1,0}(u)=(1-e^{-2\pi u})^2>0.
\]
The two level-one nulls have spins \(1\) and \(-1\); the level-two term has spin zero. Therefore the full vacuum action of (3) is
\[
V_{q,r,t}
=\sqrt t\,e^{2\pi ta/q}H_{q,r}(t)
-t^{-1/2}e^{2\pi a/(qt)}H_{q,s}(1/t).
\tag{7}
\]
Both null factors in (7) are exact. For \(t<1\), introduce the row normalization
\[
A_{q,t}=t^{-1/2}e^{2\pi a/(qt)}.
\tag{8}
\]
Then the desired primary moment is
\[
\frac{-V_{q,r,t}}{A_{q,t}}
=H_{q,s}(1/t)
-t\,e^{-(2\pi a/q)(1/t-t)}H_{q,r}(t).
\tag{9}
\]
The second term is exponentially small for each fixed \(t<1\).

At \(t=1\), normalize by \(A_{q,1}=e^{2\pi a/q}\). The exact target is
\[
\frac{-V_{q,r,1}}{A_{q,1}}
=H_{q,s}(1)-H_{q,r}(1).
\tag{10}
\]
This target need not be positive. Positive weights can nevertheless realize it because the corresponding primary character is a difference of two cosines.

## Fixed evaluation family

Fix finitely many denominators \(q\), finitely many temperatures \(0<t\le1\) at each denominator, and finitely many characters at each temperature. Merge repeated rows and identify \(r\) with \(-r\). At \(t=1\), discard zero rows and retain one row per nontrivial character orbit as described after (5).

The locations, denominators, and number of rows are fixed before \(a\to\infty\). There is no restriction on the charge dependence of coefficients in a linear combination of these rows.

For each distinct pair \((q,t)\), use the single energy node and column scale
\[
E_{q,t}=\frac a{t^2},
\qquad
D_{q,t}=t^{-1}e^{4\pi a/(qt)}.
\tag{11}
\]
Every node satisfies \(E_{q,t}\ge a\). Different temperatures can share a spin distribution, but they are separate energy nodes.

Let \(L\) be the least common multiple of the finite denominator set, with \(L=1\) if only the thermal sector occurs. A vector \(v=(v_0,\ldots,v_{q-1})\) on residues modulo \(q\) is lifted uniformly to residues modulo \(L\): residue \(\ell\) has weight
\[
\frac{D_{q,t}}{L/q}\,v_{\ell\bmod q},
\qquad 0\le\ell<L.
\tag{12}
\]
Split that weight equally between the two integer spins \(J=\ell\) and \(J=-\ell\), combining coincident atoms. This makes the measure symmetric, preserves every cosine moment, and kills every sine moment. Its spins satisfy \(|J|\le L-1\), so they lie in the primary cone \(|J|\le E\) for all sufficiently large \(a\).

Uniform lifting gives exact character orthogonality. A constant residue vector contributes only to the thermal character. A pure primitive cosine modulo \(q\) contributes only to the same cosine character of the same denominator. These statements follow directly by summing the roots of unity modulo \(L\).

## Positive residue vector

For each nonthermal denominator, choose one representative per primitive cosine character and write
\[
N_{q,r}=\sum_{\ell=0}^{q-1}\chi_{q,r}(\ell)^2,
\qquad
e_{q,r}(\ell)=\frac{\chi_{q,r}(\ell)}{N_{q,r}}.
\tag{13}
\]
Then
\[
\sum_{\ell=0}^{q-1}e_{q,r}(\ell)\chi_{q,r'}(\ell)
=\delta_{r,r'},
\qquad
\sum_{\ell=0}^{q-1}e_{q,r}(\ell)=0.
\tag{14}
\]
For \(q\ge3\), \(N_{q,r}=q/2\), while \(N_{2,1}=2\). In particular, for any set of primitive cosine representatives,
\[
\sum_r|e_{q,r}(\ell)|\le1.
\tag{15}
\]

At a temperature \(t<1\), let \(R_{q,t}\) be the characters whose rows occur at that temperature, and set
\[
v^0_{q,t}(\ell)
=5+\sum_{r\in R_{q,t}}
H_{q,s(r)}(1/t)e_{q,r}(\ell).
\tag{16}
\]
Since \(0<H_{q,r}(u)<4\), equations (15)–(16) give
\[
v^0_{q,t}(\ell)\ge1.
\tag{17}
\]
Its selected primitive Fourier coefficients are exactly the leading targets in (9). The constant \(5\) gives a fixed positive margin and contributes only to the thermal sector after lifting.

At \(t=1\), let \(R_{q,1}\) include both characters from every selected nontrivial orbit, and instead take
\[
v^0_{q,1}(\ell)
=5-\sum_{r\in R_{q,1}}H_{q,r}(1)e_{q,r}(\ell).
\tag{18}
\]
This again satisfies (17). The moment against \(\chi_{q,r}-\chi_{q,s}\) is exactly \(H_{q,s}(1)-H_{q,r}(1)\), the target (10).

For a thermal node \(q=1,t<1\), use the positive scalar
\[
v^0_{1,t}=H_{1,0}(1/t).
\tag{19}
\]
Its lift is uniform in spin. There is no nonzero thermal evaluation row at \(t=1\).

The vectors (16), (18), and (19), with (11)–(12), define a positive baseline measure supported entirely at \(E\ge a\). The next step makes its moments exact while keeping all weights positive.

## Exact small correction

At a row with \(t<1\), allow the variation
\[
v_{q,t}=v^0_{q,t}
+\sum_{r\in R_{q,t}}u_{q,t,r}e_{q,r}.
\tag{20}
\]
For a thermal row this means varying the single scalar by \(u_{1,t,0}\). At \(t=1\), use one variable per selected orbit and the variation direction
\[
\frac{e_{q,r}-e_{q,s}}2.
\tag{21}
\]
By (14), its moment against the row character \(\chi_{q,r}-\chi_{q,s}\) is one. Different orbits are orthogonal.

Normalize every target row by (8) or its \(t=1\) counterpart. Let \(M_a\) be the matrix taking the variables in (20)–(21) to these normalized primary moments. Distinct denominators give zero matrix entries exactly, by the pure-character property following (12). For a fixed denominator and two temperatures below one, the direct Gaussian term in a row \(i\) and column \(j\) is, when their direct characters agree,
\[
\frac{t_i}{t_j}
\exp\left[
-\frac{2\pi a}{q}
\frac{(t_i-t_j)^2}{t_i t_j^2}
\right].
\tag{22}
\]
It is exactly one on its own diagonal, and exponentially small at distinct fixed temperatures. The reflected Gaussian has a bounded prefactor times
\[
\exp\left[
\frac{2\pi a}{q}
\left(\frac2{t_j}-\frac1{t_i t_j^2}-\frac1{t_i}\right)
\right].
\tag{23}
\]
The exponent in parentheses is strictly negative whenever \(t_i<1\) and \(t_j\le1\), because
\[
\frac1{t_i}\left(1+\frac1{t_j^2}\right)
>\frac2{t_j}.
\tag{24}
\]
This bounds reflected coupling even when \(s(r_i)\) is a different selected character.

The self-dual orbit rows have diagonal entry exactly one. Their coupling to a column \(t_j<1\) has exponent
\[
-\frac{2\pi a}{q}\left(\frac1{t_j}-1\right)^2.
\tag{25}
\]
Conversely, a self-dual column entering a row \(t_i<1\) has direct exponent
\[
-\frac{2\pi a}{q}(t_i+t_i^{-1}-2)
\tag{26}
\]
and a strictly negative reflected exponent. Distinct orbits at \(t=1\) have zero coupling. Since the family is finite and fixed, there is a constant \(c>0\), depending on that family, such that
\[
M_a=I+O(e^{-ca}).
\tag{27}
\]

The baseline has the desired target plus an exponentially small error in every nonthermal normalized row. This follows from (9), (16), and (22)–(26); no other denominator contributes. Thermal rows also receive the constant part of each nonthermal residue vector. For a nonthermal column \((q,s)\), \(q\ge2\), entering a thermal row \(t\), the leading normalized exponent is
\[
2\pi a\left(\frac2{qs}-\frac{t}{s^2}-\frac1t\right)
\le-\frac{4\pi a}{s}\left(1-\frac1q\right)<0.
\tag{28}
\]
Here \(t/s^2+1/t\ge2/s\). The reflected thermal term decays at least as fast. All residue masses and the number of columns are fixed constants, so these additional errors remain exponentially small.

Let \(b_a\) be the normalized difference between the desired vacuum target and the baseline primary moments. We have proved
\[
b_a=O(e^{-ca}).
\]
Solve the exact finite system
\[
M_a u_a=b_a.
\tag{29}
\]
For sufficiently large \(a\), (27) makes \(M_a\) invertible and
\[
u_a=O(e^{-ca}).
\tag{30}
\]
The residue margin (17), and the fixed positive thermal scalars (19), therefore survive every correction. All atomic weights remain strictly positive. Equation (29) enforces every crossing row exactly.

## Witness theorem

**Theorem.** Fix a finite rational-cusp evaluation family as specified above. For all sufficiently large \(a\), there is a positive finite measure \(\mu_a\) on primary pairs
\[
E\ge a,\qquad J\in\mathbb Z,\qquad |J|\le L-1\le E
\]
such that, simultaneously for every row of the family,
\[
\boxed{
-V_{q,r,t}=\int K_{q,r,t}(E,J)\,d\mu_a(E,J).
}
\tag{31}
\]
The measure is symmetric in \(J\), so the corresponding sine-row identities are included with both sides zero. The measure may depend on \(a\); it is independent of the coefficients used to combine the rows.

Consequently any real linear combination \(K\), with arbitrary charge-dependent coefficients, obeys
\[
K(E,J)\ge0
\quad(E\ge g,\ |J|\le E,\ J\in\mathbb Z),\quad g\le a
\quad\Longrightarrow\quad
\mathcal V_a[K]\le0.
\tag{32}
\]
The conclusion is exact, rather than an asymptotic comparison of two nonzero exponentials. Arbitrarily precise vacuum cancellation within this fixed finite family cannot make the vacuum action positive.

The support threshold \(E=a\) corresponds to primary dimension \(\Delta=a+E=2a\), with asymptotic slope \(1/6\) per chiral central charge. This theorem concerns the power of the specified functional family, not a lower bound on the actual modular spectral gap: \(\mu_a\) matches only finitely many modular equations and its weights need not be integral.

## Constructive implication

The finite parity-evaluation opening is closed exactly in [gaussian-parity-envelope.md], including fixed derivatives and the strict sign of the optimized envelope. The present theorem shows that adding finitely many fixed rational-cusp residue sectors does not restore that opening, even when the modular map exchanges different characters.

A useful continuation must change the function space with charge or use an architecture outside these evaluation networks. Growing denominator, growing evaluation number, growing derivative order, or a non-evaluation contour response are materially different possibilities. The constants in (27)–(30) are not uniform under any of these changes. Moving or coalescing evaluation temperatures are also outside the stated theorem.

No claim is made that every such change succeeds, or that a fixed finite rational-cusp network exhausts full-spin modular functionals. The current actual full modular upper bound \(0.11631756\) is unchanged.
