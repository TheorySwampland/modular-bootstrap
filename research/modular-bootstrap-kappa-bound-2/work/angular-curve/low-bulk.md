# Mandatory low bulk from one complete angular curve

Exact S crossing on the height-\(1/2\) curve already forces the first and third thermal identities at \(i\), without a parity assumption. With the actual vacuum, these identities require positive spectral mass below \(a+1\) after removing any one unit primary, for every real \(a\ge1\). At large real \(a\), the threshold improves to \(a+C\) for any

\[
C>C_0:=\frac2\pi+\frac{2e^{-2\pi}}{1-e^{-2\pi}}.
\tag{1}
\]

This is an obstruction to extending the high-energy finite-grid construction unchanged to the whole curve. It is not an obstruction to all positive spectra on that curve, and it does not improve the known asymptotic gap slope bound. All positivity arguments below allow positive real measures; integrality is not used.

## Hypothesis

Use the shifted energy \(E=\widehat E\), and write

\[
F(z)=V_a(z)+\sqrt y\int e^{-2\pi yE+2\pi ixJ}\,d\mu(E,J),
\qquad
V_a(z)=\sqrt y\,e^{2\pi ay}|1-e^{2\pi iz}|^2.
\tag{2}
\]

Assume \(a\ge1\), \(\mu\ge0\), integer spin, pure support \(E\ge|J|\), and one thermal cap

\[
P(s):=\int e^{-2\pi sE}\,d\mu(E,J)<\infty
\quad\text{for some }0<s<1/2.
\tag{3}
\]

Assume also that \(F(z)=F(Sz)\) on a nonempty open subinterval of \(z=x+i/2\), with \(-1/2<x<1/2\). Finally, suppose

\[
\mu=\delta_{(b,J_b)}+\nu,
\qquad b>0,\quad J_b\in\mathbb Z,\quad |J_b|\le b,\quad \nu\ge0.
\tag{4}
\]

The distinguished atom need not be scalar, and it need not be the only atom at its energy. For the target integer spectrum, one may remove one copy of any primary. Consequently the conclusion concerns spectral multiplicity after removing one copy, not the second distinct energy.

The cap and purity imply real analyticity wherever the physical height is greater than \(s\). Indeed, a small complex neighborhood of any such point leaves a positive exponential margin in energy, which controls every derivative because \(|J|\le E\). For the crossing residual

\[
R(z)=F(z)-F(Sz),
\tag{5}
\]

both relevant heights exceed \(s\) on an open neighborhood of the closed warm segment. Real-analytic continuation in \(x\) therefore extends the assumed vanishing to neighborhoods of both endpoints along that line. This local statement uses only (3); continuation to all real \(x\) would additionally require convergence at arbitrarily small transformed heights.

## Two forced thermal identities

The T identity and the group relation \(STS=T^{-1}ST^{-1}\) give the exact cocycle relation

\[
R(TSz)=R(T^{-1}z)-R(z).
\tag{6}
\]

For \(z\) on the warm line near \(1/2+i/2\), both residuals on the right vanish. The image \(TSz\) lies on the circle

\[
C_+(x,y):=(x-1)^2+(y-1)^2-1=0
\tag{7}
\]

through \(i\). Hence \(R\) vanishes on this circle near \(i\). The identity \(R(Sz)=-R(z)\), together with

\[
C_+(S(x+iy))=\frac{C_-(x,y)}{x^2+y^2},
\qquad C_-(x,y):=(x+1)^2+(y-1)^2-1,
\tag{8}
\]

makes \(R\) vanish on the second circle as well.

These are distinct regular real-analytic curves near \(i\), tangent there and with no other local intersection. Since \(\partial_xC_\pm(i)=\mp2\), analytic division first gives \(R=C_+G_+\). On the second circle away from \(i\), the factor \(C_+\) is nonzero, so \(G_+\) vanishes there. Continuity includes the intersection point, and a second analytic division gives

\[
R(x+iy)=C_+(x,y)C_-(x,y)G(x,y)
\tag{9}
\]

for a locally real-analytic, possibly complex-valued function \(G\). No symmetry under spin reversal was used.

Along the thermal axis, (9) reads

\[
R(iy)=(y-1)^4G(0,y).
\tag{10}
\]

Put \(f(t)=F(ie^t)\). Since \(R(ie^t)=f(t)-f(-t)\), this residual is odd and real analytic in \(t\). Its order is at least four by (10), and therefore at least five. In particular,

\[
f'(0)=f'''(0)=0.
\tag{11}
\]

As a simpler check of the first identity, differentiation at \(1/2+i/2\) gives \(F_x(1/2+i/2)=-2F_y(i)\). Its left side is purely imaginary because the spin phases are \((-1)^J\), while its right side is real. Both vanish without requiring parity.

The signed counterexample in [curve rigidity](curve-rigidity.md) has a nonzero fifth thermal residual coefficient. Thus the group and analytic argument above does not extend automatically to all thermal derivatives in the signed ordinary-measure class.

## Positive moment ratio

Set \(D=y\partial_y\), \(x=2\pi E\), and

\[
q_1(x)=x-\tfrac12,
\qquad
q_3(x)=x^3-\tfrac92x^2+\tfrac{13}4x-\tfrac18.
\tag{12}
\]

Direct differentiation gives

\[
D^r(\sqrt y\,e^{-xy})\big|_{y=1}
=-q_r(x)e^{-x},\qquad r=1,3.
\tag{13}
\]

Let \(V_r=D^rV_a(iy)|_{y=1}\), and remove the distinguished unit in (4):

\[
B_r=V_r-q_r(2\pi b)e^{-2\pi b}
=\int q_r(2\pi E)e^{-2\pi E}\,d\nu(E,J),
\qquad r=1,3.
\tag{14}
\]

The ratio of the two primary kernels is

\[
\Phi(x):=\frac{q_3(x)}{q_1(x)}
=x^2-4x+\frac54+\frac1{2(x-1/2)}.
\tag{15}
\]

For \(x\ge3\),

\[
\Phi'(x)=2x-4-\frac1{2(x-1/2)^2}>0.
\tag{16}
\]

If the remainder \(\nu\) were supported on \(E\ge H\ge1\), then \(q_1(2\pi E)>0\). Once \(B_1>0\), equation (14) makes \(B_3/B_1\) a positive weighted average of \(\Phi(2\pi E)\), so

\[
\frac{B_3}{B_1}\ge\Phi(2\pi H).
\tag{17}
\]

This is the only positivity step needed for the energy bound.

## Explicit fixed-charge bound

**Theorem.** Under (2)–(4), for every real \(a\ge1\),

\[
\nu\bigl(\{E<a+1\}\bigr)>0.
\tag{18}
\]

**Proof.** Write \(\alpha=2\pi a>6\), \(q=e^{-2\pi}<1/256\), \(Q=(1-q)^2>7/8\), and

\[
m_k=\frac{-2q(2\pi)^k+q^2(4\pi)^k}{Q}.
\tag{19}
\]

The estimates \(3<\pi<22/7\) give

\[
-\frac1{20}<m_1<0,
\qquad m_2<0,\qquad -2<m_3<0.
\tag{20}
\]

For example, \(|m_1|=4\pi q/(1-q)<4\pi/255<1/20\), and

\[
|m_3|<\frac{2(2\pi)^3q}{(1-q)^2}
<\frac{512(44/7)^3}{65025}<2.
\tag{21}
\]

Expanding the exact vacuum as

\[
V_a(iy)=\sqrt y\bigl[e^{\alpha y}-2e^{(\alpha-2\pi)y}
+e^{(\alpha-4\pi)y}\bigr]
\tag{22}
\]

gives

\[
V_1=Qe^\alpha(\alpha+\tfrac12-m_1)
>Qe^\alpha(\alpha+\tfrac12),
\tag{23}
\]

\[
\begin{aligned}
\frac{V_3}{Qe^\alpha}
={}&\alpha^3+(\tfrac92-3m_1)\alpha^2
+(3m_2-9m_1+\tfrac{13}4)\alpha\\
&-m_3+\tfrac92m_2-\tfrac{13}4m_1+\tfrac18\\
<&\alpha^3+5\alpha^2+4\alpha+3.
\end{aligned}
\tag{24}
\]

For \(\alpha>6\), division by \(\alpha+1/2\) in (23)–(24) yields

\[
\frac{V_3}{V_1}<L:=\alpha^2+5\alpha+3.
\tag{25}
\]

This last inequality also holds if \(V_3\le0\); otherwise division by the lower bound for \(V_1\) is legitimate directly. The elementary maxima of \(x^ke^{-x}\), \(x\ge0\), imply uniformly in the removed energy \(b>0\) that

\[
|q_1(2\pi b)e^{-2\pi b}|<1,
\qquad
|q_3(2\pi b)e^{-2\pi b}|<6.
\tag{26}
\]

Indeed, the triangle bound for the second expression is
\(27/e^3+18/e^2+13/(4e)+1/8<6\). Also,

\[
V_1>\frac78\alpha e^\alpha>\alpha^2+5\alpha+10=L+7.
\tag{27}
\]

For an elementary verification, \(e^\alpha>\alpha^3/6>\alpha^2\) for \(\alpha>6\), while \((7/8)\alpha^3>\alpha^2+5\alpha+10\) on that range.

Suppose, contrary to (18), that the remainder is supported on \(E\ge a+1\). Equations (23) and (26) give \(B_1>0\), so the remainder is nonzero. Equations (15)–(17) also give \(B_3>0\). Using (25)–(27),

\[
\frac{B_3}{B_1}
<\frac{LV_1+6}{V_1-1}
=L+\frac{L+6}{V_1-1}
<L+1=\alpha^2+5\alpha+4.
\tag{28}
\]

But \(2\pi>6\) and monotonicity of \(\Phi\) give

\[
\Phi(2\pi(a+1))
>\Phi(\alpha+6)
>\alpha^2+8\alpha+13.
\tag{29}
\]

This contradicts (17). \(\square\)

The explicit constants are deliberately loose. The point is a fixed-\(a\), actual-vacuum obstruction with a single cap, allowing arbitrary positive real bulk multiplicities and arbitrary spin assignments. For example, at \(a=30\), a unit scalar pin at \(b=6\) plus a positive remainder entirely at \(E\ge31\) cannot satisfy the whole height-\(1/2\) curve.

## Large-charge threshold

The exact leading behavior in (23)–(24) improves the additive constant. Since

\[
m_1=-\frac{4\pi q}{1-q},
\]

polynomial division yields

\[
\frac{V_3}{V_1}
=\alpha^2+(4-2m_1)\alpha+O(1).
\tag{30}
\]

The bounds (26) show that removing one unit changes this ratio by \(o(1)\), uniformly over all \(b>0\). Thus

\[
\frac{B_3}{B_1}
=\alpha^2+\left(4+\frac{8\pi q}{1-q}\right)\alpha+O(1).
\tag{31}
\]

For fixed \(C\),

\[
\Phi(2\pi(a+C))
=\alpha^2+(4\pi C-4)\alpha+O(1).
\tag{32}
\]

If \(C>C_0\) as in (1), the linear coefficient in (32) is larger. Equations (17), (31), and (32) are incompatible for every sufficiently large real \(a\) if the remainder is supported on \(E\ge a+C\). Therefore, for each such fixed \(C\), there is a real threshold \(a_0(C)\) such that

\[
\forall a\ge a_0(C)\quad\forall b>0:
\qquad \nu\bigl(\{E<a+C\}\bigr)>0
\tag{33}
\]

whenever the hypotheses hold. The remainder estimates are uniform in \(b\), so no central-charge subsequence or fixed relation between \(b\) and \(a\) is hidden here.

## Consequence for the proposed infinite construction

The warm-vacuum Cardy-exponent saddle, with scaled spin \(\rho=J/a\) and energy \(e=E/a\), satisfies

\[
\frac1{2\sqrt{e+\rho}}+\frac1{2\sqrt{e-\rho}}=v.
\tag{34}
\]

Convexity of \(t\mapsto t^{-1/2}\) gives \(e\ge v^{-2}\). Thus at \(v=1/2\), every energy selected from this saddle model is at least \(4a\), including spin-dependent choices. The statement concerns the displayed exponent model, not an asserted exact mode of the fixed-\(a\) Fourier density.

A unit pin together with only such high-energy atoms cannot satisfy the complete curve for \(a\ge1\), by (18). Energy corrections that keep every bulk energy above \(a+1\) cannot fix the obstruction, regardless of how accurately they match finite angular samples. A successful construction must introduce lower radial bulk and cancel the endpoint mismatches analyzed in [Fourier seam](fourier-seam.md).

This result remains compatible with the finite-grid integer witnesses. Their sample constraints do not force the endpoint derivative identities exactly. It also leaves open an infinite curve construction with the necessary low bulk. No conclusion about the target value \(\kappa_*\), full modularity, or a uniform all-sample extension follows from this note.
