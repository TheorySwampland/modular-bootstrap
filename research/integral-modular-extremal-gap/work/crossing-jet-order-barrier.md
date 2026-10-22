# A derivative-order barrier for compact-pole crossing corrections

Date: 2026-10-22. Status: arbitrary crossing evaluations supported on the six poles of the prescribed compact inverse pair cannot repair its primary sign if their derivative order is below a sufficiently small fixed multiple of the central charge. Their coefficients may depend arbitrarily on charge. This extends the whole-principal-part relocation obstruction, but does not exclude unrestricted derivative order, evaluation at other points, or other kernel families.

The [entry](../ENTRY.md) was read in full. The raw compact-pole action and complete positive-real cap are those of [compact pole residue](compact-pole-residue.md) and [compact pole phase](compact-pole-phase.md). The algebraic orbit invariant was derived in [residue orbit constraint](residue-orbit-constraint.md). The only additional finite-dimensional input is the elementary [one-sided exponential-polynomial lemma](finite-exponential-polynomial-one-sided-observability.md), proved for this batch. No numerical producer or previous certificate is rerun.

## Thermal coordinate for a legal jet

Write the physical central charge as \(C\), put \(a=(C-1)/12\), and use the exact individual character

\[
f_\Delta(z)=A_C(z)e^{-2\pi t(z)x},
\qquad
x=\Delta-a,
\qquad
t(z)=-i\tau(z),
\qquad
A_C(z)=[256z(1-z)]^{-C/12}\eta(\tau(z))^{-2}.
\tag{1}
\]

Near each selected pole, \(A_C\) is analytic and nonzero and \(t'(z)\ne0\). The eta transformation gives exactly

\[
f_\Delta(1-z)
=A_C(z)t(z)^{-1}e^{-2\pi x/t(z)}.
\tag{2}
\]

The local branches in (1)–(2) are those of the original character. In particular, no separate phase convention is imposed on the crossed value.

Multiplication by \(A_C\) and the analytic change from \(z\) to \(t\) give invertible triangular maps on jets through every finite order. Hence every complex jet functional of order at most \(M\), evaluated on \(F_\Delta=f_\Delta-f_\Delta\circ S\) at a pole with thermal coordinate \(t\), has the form

\[
e^{-2\pi tx}P(x)
-t^{-1}e^{-2\pi x/t}(\mathcal T_tP)(x),
\qquad \deg P\le M,
\tag{3}
\]

and every such polynomial is attainable. Taking a real part gives the real functional. The transformed polynomial is

\[
\boxed{
\mathcal T_t(x^k)
=\frac{k!}{(2\pi t)^k}
L_k\!\left(\frac{2\pi x}{t}\right),
\qquad k\ge0.
}
\tag{4}
\]

Indeed, a polynomial differential operator \(P(-(2\pi)^{-1}\partial_t)\) applied to the first exponential gives its first term in (3), while

\[
\left(-\frac1{2\pi}\partial_t\right)^k
\left[t^{-1}e^{-2\pi x/t}\right]
=t^{-1}e^{-2\pi x/t}
\frac{k!}{(2\pi t)^k}L_k\!\left(\frac{2\pi x}{t}\right).
\tag{5}
\]

The finite Laguerre series proves (5), or it follows by induction. The transformation is invertible and satisfies

\[
\boxed{\mathcal T_{1/t}\mathcal T_t=I.}
\tag{6}
\]

For a direct verification, its formal exponential generating function is

\[
\mathcal T_t e^{wx}
=\frac1{1-w/(2\pi t)}
\exp\!\left[-\frac{wx}{t^2(1-w/(2\pi t))}\right].
\tag{7}
\]

Applying (7) with parameter \(1/t\) cancels both rational factors and returns \(e^{wx}\). Coefficient comparison proves (6) for every polynomial; no convergence assertion for an infinite-order differential operator is needed.

## Exact polynomial invariant of one mirror pair

Let \(p\) be an upper left pole and \(Bp=1-\bar p\) its upper mirror. Absorb the full actual complementary kernel principal part, the character factor and \(2\pi i\) into a polynomial \(P_{0,C}\). The raw primary ledger for this pair is

\[
\operatorname{Re}\left[e^{-2\pi tx}P_{0,C}(x)\right],
\qquad t=-i\tau(p),
\qquad \deg P_{0,C}\le m-1,
\tag{8}
\]

where \(m\) is the actual inverse multiplicity. Its crossed evaluation is
\(\operatorname{Re}[t^{-1}e^{-2\pi x/t}\mathcal T_tP_{0,C}(x)]\), by the exact real-ledger identity in the orbit note.

After any legal jets on this pair, the total contribution can be written

\[
\operatorname{Re}\left[
e^{-2\pi tx}U_C(x)
+t^{-1}e^{-2\pi x/t}V_C(x)\right],
\tag{9}
\]

with the exact invariant

\[
\boxed{U_C+\mathcal T_{1/t}V_C=P_{0,C}.}
\tag{10}
\]

Conversely every polynomial pair satisfying (10) is produced by a legal correction: set \(P=U_C-P_{0,C}\) in (3). Jets at the crossed point give no additional freedom because \(F(1-z)=-F(z)\). Schwarz reflection reduces lower-half-plane jets to the real representation (9). Thus (10) describes arbitrary finite jet splitting on the pair, including orders larger than the original principal part.

The relation is stronger than a pointwise identity between two chosen residue values. Its polynomial transformation is retained in all estimates below.

## A bound for recovering the invariant

Fix a sampling step \(h>0\). Let \(x_0\ge0\), \(N\ge1\), and write a polynomial of degree less than \(N\) as

\[
P(x_0+s)=\sum_{k=0}^{N-1}b_k\binom{s/h}{k},
\qquad B_P=\max_k|b_k|.
\tag{11}
\]

There is a constant \(K_t\ge1\), depending only on the fixed nonzero \(t\) and \(h\), such that

\[
\boxed{
|(\mathcal T_{1/t}P)(x_0)|
\le N K_t^N\left(1+\frac{x_0}{N}\right)^N B_P.
}
\tag{12}
\]

Here the factor involving \(x_0/N\) is necessary and is not hidden in a constant. To prove the estimate, the finite Laguerre series gives, for \(u\ne0\),

\[
\left|\mathcal T_u(x^j)(x_0)\right|
\le\frac{j!}{(2\pi|u|)^j}
L_j\!\left(-\frac{2\pi x_0}{|u|}\right)
\le\left(\frac{j}{2\pi|u|}+\frac{x_0}{|u|^2}\right)^j.
\tag{13}
\]

The last inequality follows termwise from \(j!/\ell!\le j^{j-\ell}\). The Newton polynomial in (11) is

\[
\binom{(x-x_0)/h}{k}
=\frac1{h^kk!}\prod_{\ell=0}^{k-1}(x-x_0-h\ell).
\]

Its absolute coefficient majorant, combined with (13) and \(u=1/t\), bounds its transformed value by

\[
\frac{[(1+|t|^2)x_0+(h+|t|/(2\pi))k]^k}{h^kk!}
\le\left[K_t\left(1+\frac{x_0}{k}\right)\right]^k
\qquad(k\ge1),
\tag{14}
\]

after increasing a fixed \(K_t\). The expression \(k\log(1+x_0/k)\) increases with \(k>0\). Bounding each of the \(N\) terms by the corresponding expression with \(N\), including the constant term, proves (12).

Apply this estimate to (9), with the character magnitudes included in the Newton coefficients:

\[
\begin{aligned}
e^{-2\pi tx_0}U_C(x_0+s)
&=\sum_k u_k\binom{s/h}{k},\\
t^{-1}e^{-2\pi x_0/t}V_C(x_0+s)
&=\sum_k v_k\binom{s/h}{k}.
\end{aligned}
\tag{15}
\]

For the nearly vertical **left** pole of \(A=744+i\), the directed orbit record gives

\[
\operatorname{Re}t=0.973098508145\ldots
>\operatorname{Re}(1/t)=0.972765098665\ldots.
\tag{16}
\]

It follows that
\[
\left|t e^{-2\pi(t-1/t)x_0}\right|\le |t|.
\]
Using (10), (12) and (15), one obtains

\[
\boxed{
\left|e^{-2\pi tx_0}P_{0,C}(x_0)\right|
\le (1+|t|)N K_t^N
\left(1+\frac{x_0}{N}\right)^N
\max_k\{|u_k|,|v_k|\}.
}
\tag{17}
\]

The invariant is recovered with an explicit extrapolation cost. Choosing the colder left representative in (16) avoids an additional positive exponent proportional to \(C\).

## One-sided control of the complete residue sum

Use all six upper poles \(p_i\) of the compact pair, and their conjugate exponential modes. The fixed exponent set is

\[
\mathscr L=\{-2\pi t_i,-2\pi\bar t_i:0\le i\le5\},
\qquad t_i=-i\tau(p_i).
\tag{18}
\]

These twelve exponents are distinct and nonreal; the existing directed orbit record proves the required strict separations. Choose a fixed small \(h\), for example \(h=1/16\), so their exponentials at step \(h\) are distinct as well. In a real representation, each mode coefficient is half the corresponding coefficient in (15), or its conjugate.

Let \(\mathcal R_C(s)\) be the complete real residue-plus-evaluation sum at \(x=x_0+s\), after arbitrary legal corrections supported on those poles. If every polynomial degree is below \(N\), write it in the fixed exponent set (18) and let \(A_N\) be the maximum modulus of its Newton coefficients. Then (17) implies

\[
A_N\ge
\frac{|e^{-2\pi tx_0}P_{0,C}(x_0)|}
{2(1+|t|)N K_t^N(1+x_0/N)^N}.
\tag{19}
\]

The one-sided observability lemma supplies constants \(K_{\rm sign}\ge1\) and \(L_0<\infty\), depending only on (18), and a finite set \(S_N\subset[0,L_0N]\) such that

\[
\boxed{
\max_{s\in S_N}(-\mathcal R_C(s))_+
\ge K_{\rm sign}^{-N}A_N.
}
\tag{20}
\]

This includes arbitrary cancellation among all twelve modes. No dominant-pole assumption is imposed on the corrected response, and no upper bound is imposed on any correction coefficient.

For clarity, the positive measure behind (20) is finite and exact. For each conjugate pair \(\lambda_r=a_r+ib_r\), \(b_r>0\), convolve \(N\) copies of
\[
\frac{\delta_0+e^{-a_r\ell_r}\delta_{\ell_r}}
{1+e^{-a_r\ell_r}},\qquad \ell_r=\pi/b_r,
\]
and then convolve the uniform measure on the first \(12N\) sampling points \(hn\). Its exponential transform vanishes to order \(N\) at every mode, and each original sampling point has weight at least \(e^{-O(N)}/(12N)\). Positivity of this measure turns a lower bound on \(\mathcal R_C\) into bounds on its samples. The exact rational generating function of those samples recovers every Newton coefficient with only \(e^{O(N)}\) loss. This explains why (20) remains effective when \(N\) grows linearly with a small coefficient.

## Application to the compact inverse family

Take a fixed finite positive numerator family satisfying

\[
N_+\le1/700,
\qquad \operatorname{Re}A_l>8124,
\qquad |A_l|<23300,
\tag{21}
\]

with the retained HMR kernel premise and mixing parameter. Let \(m=\lfloor\varepsilon C\rfloor\), set

\[
r_C=\frac18+3\frac{M_+-m}{C},
\qquad \Delta_0=Cr_C+2,
\qquad x_0=\Delta_0-a,
\tag{22}
\]

and use the original complementary contour functional. The exact integer powers are used in (22), so bounded rounding shifts are retained. For small \(\varepsilon\), one has \(0<x_0\le X C\) for a fixed \(X\), for example \(X=1\) for all sufficiently large \(C\).

Two consequences of the accepted compact-pole analysis are used. Write \(S_C\) for its actual normalized cusp action, including any fixed multiplier normalization. First, at the nearly vertical left pole, its nonzero large-order complementary residue gives, for sufficiently small fixed \(\varepsilon>0\),

\[
\left|e^{-2\pi tx_0}P_{0,C}(x_0)\right|
\ge \exp[C(S_C+\delta_*)+o(C)],
\qquad \delta_*=1/25.
\tag{23}
\]

The unperturbed pole-to-cusp gap exceeds \(.069908\), both its saddle derivative and complete Barnes amplitude are nonzero, and its high-order action is \(\Psi_0-\varepsilon\log\varepsilon+O(\varepsilon)\). These facts leave the fixed slack in (23) after decreasing \(\varepsilon\). The absolute value in (23) is the complex residue before taking its real part; an oscillatory phase at \(\Delta_0\) therefore cannot invalidate this lower bound.

Second, the whole real-integral part \(\mathcal I_C(\Delta)\) of the exact endpoint formula obeys

\[
0\le\mathcal I_C(\Delta)
\le\exp[C(S_C+\eta)+o(C)]
\qquad(\Delta\ge\Delta_0)
\tag{24}
\]

for every fixed \(\eta>0\). At \(\Delta_0\) this is the complete real cusp cap with the accepted endpoint estimates. For larger \(\Delta\), each positive integral decreases, and its complementary trigonometric coefficient is between zero and two. Thus the same upper bound is uniform throughout the growing observation interval. Legal pole evaluations add no real integral.

Let \(K=K_tK_{\rm sign}\). Choose \(\alpha>0\) sufficiently small that

\[
\alpha\log K+
\alpha\log(1+X/\alpha)<\delta_*/2.
\tag{25}
\]

Such a positive choice exists because \(\alpha\log(1+X/\alpha)\to0\). Choose \(\eta<\delta_*/4\), and then decrease the fixed inverse strength so that (23) holds and \(0<\varepsilon<\alpha/2\).

A conservative explicit choice is \(\alpha=10^{-5}\), with \(X=1\). Here are elementary bounds using only the already recorded pole enclosures. They give \(.23<\operatorname{Re}\tau_i<.77\), \(.63<\operatorname{Im}\tau_i<1\), and, for the twelve exponents in (18),
\[
\frac{2\pi}{5000}<|\lambda_i-\lambda_j|<10\quad(i\ne j).
\]
For \(h=1/16\), the exponential remainder bound \(|e^z-1|\ge |z|(2-e^{|z|})\) and \(e^{5/8}<15/8\) imply \(|1-q_i/q_j|>1/200000\). Also \(2/3<|q_j|<1\). In the observability lemma choose its pole-disk radius \(\rho=10^{-6}\). Its constants then obey \(Z<2\), \(\mathcal A<2^{12}\), and \(D>(1/400000)^{11}\), giving \(\log K_{\rm obs}<178\). For the positive annihilator, each of the six conjugate pairs has \(-\operatorname{Re}\lambda_r\ell_r<14\), so \(\log p^{-1}<90\) and \(\log K_{\rm sign}<272\). In (14), \(|t|<2\) permits \(K_t=256\), hence \(\log K<300\). Finally,
\[
10^{-5}\,[300+\log(100001)]<.00312<\delta_*/2.
\]
Thus this explicit order fraction satisfies (25). These are coarse analytic inequalities from the fixed orbit record, not a new numerical evaluation or an optimized order threshold.

**Theorem.** For these choices, arbitrary real crossing-jet corrections supported on the six compact poles, with derivative order at most \(\lfloor\alpha C\rfloor-1\) at each pole, fail nonnegativity on the full primary half-line for every sufficiently large \(C\). More precisely, their corrected complementary action is negative at some point of

\[
\boxed{
[Cr_C+2,\ Cr_C+2+L_0\lfloor\alpha C\rfloor].
}
\tag{26}
\]

The correction coefficients may be arbitrary functions of \(C\). To prove the theorem, set \(N=\lfloor\alpha C\rfloor\), padding smaller-degree polynomials by zero. The raw degree \(m-1\) is also below \(N\). Equations (19), (20), (23) and \(x_0\le XC\) show that the negative residue sum is at least

\[
\exp\!\left[
C\left(S_C+\delta_*
-\alpha\log K
-\alpha\log(1+X/\alpha)\right)+o(C)
\right]
\tag{27}
\]

at a point in the set from (20). By (25), this exceeds the complete real upper bound (24) exponentially. Their sum is negative there. Every other residue and every legal jet on the allowed support was already included in \(\mathcal R_C\), so there is no omitted cancellation term.

The theorem also implies a useful order-relative statement. For any fixed finite \(L\), corrections with derivative order at most \(Lm\) fail once the inverse strength is sufficiently small, since \(Lm/C\to L\varepsilon\) can be placed below \(\alpha\). Canceling a finite multiple of the original principal-part order therefore does not evade the small-strength obstruction.

## Scope of the remaining freedom

The primary sign obstruction now permits arbitrary splitting and arbitrarily large coefficients on the prescribed pole support; its restriction is the derivative-order budget. It supplies a positive charge-proportional necessary order for any successful correction in that setting. The observation interval grows with the order, so this result does not assert a negative point in the earlier fixed-width interval \([Cr_C+2,Cr_C+8]\) for every such correction.

Orders above the threshold in (25), new evaluation points, and combinations of kernels are not ruled out. In particular, real thermal evaluation points introduce nonoscillatory exponentials and do not satisfy the positive-annihilator hypothesis used here. Any proposed escape must check its full vacuum and primary action. The theorem makes no claim that the orbit invariant alone excludes every finite evaluation correction, and does not improve the universal spectral bound.
