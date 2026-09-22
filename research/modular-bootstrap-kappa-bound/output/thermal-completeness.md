# Fixed-scale completeness of thermal windows

Date: 2026-09-23. Fix a positive cutoff C. A finite compactly supported signed radial measure with an open energy gap inside \((0,C)\) can have the same value \(-s\) against every value-one compact thermal window only if it is the origin atom \(-s\delta_0\). In particular, an ordinary atom-free measure with a nonzero low-energy source cannot satisfy all these equations.

On a fixed physical shell, every finite list is nevertheless solvable at finite relative reserve cost. Its minimum cost is attained, and the minimum tends to infinity as the list exhausts the consecutive windows. The divergence also holds if their common value is free, equivalently when one matches consecutive adjacent zero-value windows. These are fixed-scale statements. They do not give a quantitative order threshold depending on a, or a spectral exclusion.

## Window and measure

Fix \(C>0\), put \(\lambda=4\pi C\), and use the auxiliary Hankel transform from [the inverse theorem](inverse-rate.md), equation (8):

\[
(Hf)(e)=2\pi\int_0^\infty J_0(4\pi\sqrt{eE})f(E)\,dE.
\tag{1}
\]

It is self-adjoint and unitary on \(L^2((0,\infty),dE)\). It is not the scalar block of the canonical full-spin operator. For an integer \(\nu\ge32\), define

\[
f_{\nu,C}(E)=\mathbf1_{[0,C]}(E)
(1-E/C)^{\nu/2}I_\nu(\lambda\sqrt{1-E/C}),
\]
\[
d_\nu=I_\nu(\lambda)-I_{\nu+1}(\lambda)>0,
\qquad
w_{\nu,C}=\frac{f_{\nu,C}-Hf_{\nu,C}}{d_\nu}.
\tag{2}
\]

The compact seed is zero at C. The exact positive normalizer formula in [weighted angular matrix](weighted-angular-matrix.md), equation (32), proves \(d_\nu>0\) at every \(\lambda>0\); no large-cutoff assumption is needed here. The familiar adjacent row is \(v_{\nu,C}=w_{\nu,C}-w_{\nu+1,C}\).

Let m be any finite signed Borel measure supported in \([0,T]\), for some finite T. This is an ordinary radial measure, not necessarily a Hilbert vector against \(dE/E\). Define its Hankel transform by

\[
(Hm)(z)=2\pi\int_{[0,T]}J_0(4\pi\sqrt{zE})\,dm(E).
\tag{3}
\]

The kernel in (3) is defined by its entire power series in z; no choice of square-root branch is involved. On every compact set of z, the series is uniformly dominated by

\[
2\pi\sum_{k\ge0}\frac{(4\pi^2T|z|)^k}{(k!)^2}.
\]

Consequently Hm is entire and

\[
(Hm)(z)=2\pi\sum_{k\ge0}
\frac{(-4\pi^2z)^k}{(k!)^2}\int E^k\,dm(E).
\tag{4}
\]

Every \(w_{\nu,C}\) is continuous and bounded on \([0,T]\), so all its pairings with m are ordinary finite integrals. No inverse is applied to the value-one row at the scalar origin. Compact Hilbert membership alone would not guarantee finite variation against the scalar measure \(dE/E\); finiteness of m is an explicit hypothesis, verified below for the physical source and shell class. Derivatives of endpoint atoms are not finite measures and are outside the statement.

## Exact normalization

The seed's positive Bessel series gives

\[
2\pi\int_0^C f_{\nu,C}(E)\,dE=I_{\nu+1}(\lambda),
\qquad f_{\nu,C}(0)=I_\nu(\lambda).
\tag{5}
\]

Indeed, with \(x=1-E/C\), termwise integration replaces \((\nu+k)!\) by \((\nu+k+1)!\), and the remaining factor is \(4\pi C/\lambda=1\). Hence

\[
d_\nu=f_{\nu,C}(0)-2\pi\int_0^C f_{\nu,C}(E)\,dE,
\qquad w_{\nu,C}(0)=1.
\tag{6}
\]

For real nonnegative arguments \(|J_0|\le1\). Therefore absolute Fubini is valid and gives

\[
\int(Hf_{\nu,C})(E)\,dm(E)
=\int_0^C f_{\nu,C}(e)(Hm)(e)\,de.
\tag{7}
\]

In particular, for a real number s, the equations

\[
\int w_{\nu,C}\,dm=-s\qquad(\nu\ge32)
\tag{8}
\]

are exactly equivalent to all compact seeds annihilating the measure on \([0,C]\)

\[
\boxed{
\zeta=m|_{[0,C]}-(Hm+2\pi s)\,dE+s\delta_0.
}
\tag{9}
\]

The signs of both threshold terms follow by multiplying (8) by \(d_\nu\) and using (6). The term \(2\pi s\) is a Lebesgue density; it is not a density against the physical radial measure.

## Seed density

On \(C([0,1])\), define the bounded Volterra operator

\[
(\mathsf Jg)(x)=\int_0^xg(t)\,dt,
\qquad \mathsf T=\exp[(\lambda^2/4)\mathsf J].
\]

The operator exponential converges in norm, and its bounded inverse is \(\exp[-(\lambda^2/4)\mathsf J]\). Both preserve

\[
\mathcal C_0=\{g\in C([0,1]):g(0)=0\},
\]

because \((\mathsf Tg)(0)=g(0)\), with the same identity for its inverse. The seed series gives the exact formula

\[
\boxed{
f_{\nu,C}(C(1-x))
=(\lambda/2)^\nu\mathsf T\left(\frac{x^\nu}{\nu!}\right).
}
\tag{10}
\]

To check it, use \(\mathsf J^k(x^\nu/\nu!)=x^{\nu+k}/(\nu+k)!\). The resulting sum is

\[
(\lambda/2)^\nu\sum_{k\ge0}
\frac{(\lambda^2/4)^kx^{\nu+k}}{k!(\nu+k)!},
\]

which is exactly the integer-order Bessel series in (2).

For every fixed integer \(N\ge1\), the span of \(x^\nu\), \(\nu\ge N\), is dense in \(\mathcal C_0\). One elementary proof first cuts off a continuous g near zero, where g is uniformly small. Divide the cut-off function by \(x^N\), continuously extending it by zero near the origin, and uniformly approximate that quotient by a polynomial. Multiplication by \(x^N\) proves the assertion. No quantitative bound on the polynomial degree follows from this argument.

Since \(\mathsf T\) is a bounded automorphism of \(\mathcal C_0\), (10) proves

\[
\boxed{
\overline{\operatorname{span}\{f_{\nu,C}:\nu\ge32\}}^{\|\cdot\|_\infty}
=\{g\in C([0,C]):g(C)=0\}.
}
\tag{11}
\]

All closures and constants here are at fixed C. The norm bounds for \(\mathsf T\) and its inverse may grow with C; no uniform approximation degree is claimed.

## Classification with an energy gap

Assume m has a genuine open gap

\[
m|_{(b,B)}=0,\qquad 0<b<B<C.
\tag{12}
\]

If (8) holds, (9)–(11) show that \(\zeta\) annihilates every continuous function vanishing at C. Thus

\[
\zeta=c\delta_C
\tag{13}
\]

for some real c. This step does not assume that m has no endpoint atoms. Restrict (13) to \((b,B)\). The source, the origin atom and the possible atom at C all vanish there, so

\[
Hm+2\pi s=0\quad\text{on }(b,B).
\]

Initially this is a Lebesgue-almost-everywhere statement; continuity makes it pointwise. The entire identity theorem applied to (3) gives \(Hm\equiv-2\pi s\). Comparing coefficients in (4) yields

\[
\int dm=-s,\qquad \int E^k\,dm=0\quad(k\ge1).
\tag{14}
\]

All polynomial moments of \(m+s\delta_0\) vanish. Polynomial density on the compact interval containing its support and finite-measure duality now imply

\[
\boxed{
\left[\int w_{\nu,C}\,dm=-s\text{ for every }\nu\ge32\right]
\quad\Longleftrightarrow\quad m=-s\delta_0,
}
\tag{15}
\]

under (12). The converse follows from \(w_{\nu,C}(0)=1\). In particular any hypothetical atom at C has also been excluded. If \(m(\{0\})=0\), then necessarily \(s=0\) and \(m=0\). Full atom-freeness is more than this classification needs.

The original decay argument is valid as well: if m has no atom at zero, \(J_0(4\pi\sqrt{eE})\to0\) as \(e\to+\infty\) for each \(E>0\), and \(|J_0|\le1\) permits dominated convergence against total variation. Thus \(Hm(e)\to0\). The moment proof above avoids needing this real-axis limit and records the exact atomic exception.

There is also an adjacent-window consequence. If

\[
\int v_{\nu,C}\,dm=0\qquad(\nu\ge32),
\]

then all the value-one pairings are a common finite constant. Applying (15) shows that m is an origin atom. Therefore every nonzero compact gap measure with no origin atom has

\[
\boxed{\int v_{\nu,C}\,dm\ne0\quad\text{for at least one integer }\nu\ge32.}
\tag{16}
\]

There is no upper bound on that integer or lower bound on the magnitude of its pairing in this argument. In particular (16) does not put the surviving window in a sublinear growing family, and cannot by itself supply an exponential inverse-energy lower bound.

## Physical shell and finite feasibility

Fix a scale a and its cutoff C. Let \(m_{\rm src}\ne0\) be a finite atom-free signed radial source supported in \([0,b]\), and let the allowed physical shell S use finitely many spin rows and energies in \([B,T]\), where \(b<B<C\) and T is finite. Use the physical reference measures

\[
d\omega_0=dE/E,\qquad d\omega_J=dE/\sqrt{E^2-J^2}\quad(J\ne0).
\]

Their shell sum is finite: the scalar row is separated from zero and each spin opening is integrable. Let the reserve \(H_a\) be positive on S and belong to both \(L^1(S,d\omega)\) and \(L^2(S,d\omega)\). These properties hold for the canonical reserve on the fixed compact shaped shell. Write an allowed correction as

\[
r_J(E)=H_{a,J}(E)z_J(E),\qquad z\in L^\infty(S,d\omega),
\]
\[
m_z=m_{\rm src}+\pi_*\bigl(H_a z\,d\omega\bigr),
\qquad \pi(E,J)=E.
\tag{17}
\]

Every \(m_z\) is finite and atom-free, preserves the gap, and restricts to the same nonzero source below B. The output is a Hilbert numerator because \(H_a\in L^2\). The cost is \(\|z\|_\infty=\|r/H_a\|_\infty\).

For the benchmark vacuum deletion these source hypotheses hold at every sufficiently large fixed a. Finiteness at the scalar origin uses the actual numerator's factor E. Nonvanishing of the radial source follows, for example, from its proved nonzero thermal source pairing in [the source-specific inverse theorem](inverse-rate.md), rather than from an assumption that the entire signed vacuum is positive.

Suppose additionally that the shell contains a closed scalar interval \(I\subset(B,C)\) of positive length, and the scalar reserve is continuous and strictly positive there. This is true for the construction's scalar interval after taking a smaller closed subinterval. For every finite list of distinct orders, the corresponding \(w_{\nu,C}\) are linearly independent on I.

To prove this, suppose \(\sum_i c_iw_{\nu_i,C}=0\) on I and put \(F=\sum_i(c_i/d_{\nu_i})f_{\nu_i,C}\). Both the interior continuation of F and HF are analytic in E, so \(F=HF\) throughout \((0,C)\). Hankel unitarity in ordinary \(L^2(dE)\) gives

\[
\int_C^\infty|HF|^2\,dE
=\|F\|_2^2-\int_0^C|HF|^2\,dE=0.
\]

Since HF is entire, it must vanish identically. Then \(F=0\). Finally the seeds have distinct leading powers

\[
f_{\nu,C}(C(1-x))=(\lambda/2)^\nu x^\nu/\nu!+O(x^{\nu+1}),
\]

so successive lowest powers force every \(c_i=0\).

Thus the finite ordinary Gram matrix

\[
G_{ij}=\int_I w_{\nu_i,C}(E)w_{\nu_j,C}(E)\,dE
\]

is positive definite. Given any finite target vector \(b_i\), solve \(G\alpha=b\) and take

\[
r_0(E)=E\sum_i\alpha_iw_{\nu_i,C}(E)\mathbf1_I(E),\qquad r_J=0\ (J\ne0).
\tag{18}
\]

Then \(\int w_{\nu_i,C}r_0\,dE/E=b_i\). The relative reserve cost is finite at this fixed scale because the continuous numerator is bounded on I and \(\min_I H_{a,0}>0\). This establishes finite feasibility; it does not bound the Gram condition number or cost uniformly in the number of orders or in a.

## Divergence in a fixed reserve box

For a fixed real s define

\[
c_p(s)=\inf\left\{\|z\|_\infty:
\int w_{\nu,C}\,dm_z=-s\quad(32\le\nu\le31+p)\right\}.
\tag{19}
\]

Without the scalar interval assumption the infimum is understood in \([0,+\infty]\); a finite infimum is attained, and \(+\infty\) denotes infeasibility. With the interval hypothesis just used, every \(c_p(s)\) is finite by (18).

For each fixed \(\nu\), the map

\[
z\longmapsto\int_S w_{\nu,C}(E)H_a(E,J)z_J(E)\,d\omega_J(E)
\tag{20}
\]

is weak-star continuous on \(L^\infty(S,d\omega)\), since \(w_{\nu,C}H_a\in L^1\). Its norm balls are weak-star compact. Thus a bounded minimizing sequence for any finite \(c_p(s)\) has a weak-star convergent subnet, and the norm lower bound and all finitely many equations pass to the limit. Equivalently, the physical finite Borel measure has separable \(L^1\), so one may take a subsequence. This proves attainment when the infimum is finite.

The sequence \(c_p(s)\) is nondecreasing. If it were bounded by some finite K, the nonempty sets

\[
\mathcal F_p(K)=\left\{z:\|z\|_\infty\le K,
\ \int w_{\nu,C}\,dm_z=-s\ (32\le\nu\le31+p)\right\}
\]

would be nested weak-star closed subsets of one compact ball. They therefore have a common point \(z_\infty\). Its radial measure satisfies all the equations (8), is atom-free, and still equals the nonzero source below B. This contradicts (15). Consequently

\[
\boxed{c_p(s)\longrightarrow+\infty\qquad(p\to\infty),\quad\text{at fixed a and s}.}
\tag{21}
\]

Uniform domination by the fixed finite measure \(H_a\,d\omega\) ensures that the limit creates no endpoint or origin atom. The source and shell are never varied in this compactness argument.

The same conclusion holds for a free common value. Define \(c_p^{\rm free}\) by allowing a real s in (19). One may eliminate s and impose the differences against \(w_{32,C}\), which are again weak-star continuous constraints. For \(\|z\|_\infty\le K\), the recovered value is bounded by

\[
|s|\le\left|\int w_{32,C}\,dm_{\rm src}\right|
+K\int_S H_a|w_{32,C}|\,d\omega.
\]

Thus it cannot escape to infinity inside a bounded reserve box. The same nested-compact-set proof gives

\[
\boxed{c_p^{\rm free}\longrightarrow+\infty.}
\tag{22}
\]

If \(a_p\) is the minimum cost of matching \(\int v_{\nu,C}\,dm_z=0\) for \(32\le\nu\le31+p\), then \(a_p=c_{p+1}^{\rm free}\), so \(a_p\to+\infty\) as well. All these minima are finite and attained under the scalar interval hypothesis. Adding further ordinary row or rank constraints can only increase the infimum; no finite-feasibility claim for those extra simultaneous constraints follows from (18).

## Quantifier and scope

For every fixed sufficiently large physical scale a and every finite K, some finite list length \(p(a,K)\) exceeds that reserve budget. The proof gives no bound on \(p(a,K)\), and no useful uniformity in a. This is compatible with cheap matching for any separately proved family \(p=p(a)\) as \(a\to\infty\). It does not contradict the existing sublinear angular or thermal constructions.

The obstruction concerns exact equations for a compact ordinary radial measure with an energy gap. A modular completion can have a noncompact exterior contribution, and a compact seed's omitted thermal pairing can be balanced by that exterior contribution. Neither (15) nor (21) excludes such completions, supplies the missing inverse-energy residual rate, or establishes a bound on the feasible \(\kappa\). In particular the unquantified nonzero pairing in (16) cannot be inserted into an exponential energy certificate as though its order and magnitude were controlled.

The proof uses no quadrature, asymptotic Bessel evaluation, parameter scan or compact-operator inversion.

## Review

Two independent component derivations passed: one checked the exact normalization, Volterra density, endpoint classification and compact moment injectivity; the other checked fixed-shell weak-star compactness, finite-p attainment, free common targets, physical Hilbert domains and finite feasibility.

An independent reviewer subsequently read equations (1)–(22) and all domain and scope statements in full, and passed the written proof without mathematical corrections. The root reviewer performed a separate full read and also passed it. The reviews checked the signs and \(2\pi\) factors in (9), the Volterra inverse and high-monomial density, both endpoint atoms, the use of entire continuation and compact moment uniqueness, finite-list independence in ordinary \(L^2(dE)\), the scalar numerator factor E, the distinct \(L^1\) and \(L^2\) reserve hypotheses, weak-star attainment, free common values, and the adjacent-list indexing.

Canonical promotion changed only local links and this review record. Equation numbering, local links, control characters and trailing whitespace were checked. No numerical integration, source evaluation, asymptotic rate estimate or inverse computation was performed.
