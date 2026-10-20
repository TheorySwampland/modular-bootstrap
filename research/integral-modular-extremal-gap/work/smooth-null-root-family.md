# Smooth scalar-null root family

Date: 2026-10-21. Status: an exact finite-charge scalar-null construction with a proved global vacuum concentration regime. Whole-primary positivity remains unresolved. This is a conditional candidate family, not a spectral-gap certificate.

The [entry](../ENTRY.md) was read in full. No numerical scan, sampled sign test, previous check replay, or independent review was used. The scalar-null cone and its general positive semidefinite formulation are treated in [scalar-vacuum-null-cone.md](scalar-vacuum-null-cone.md); this note constructs one family inside that broader cone.

## Generator without individual vacuum zeros

Use \(A=2\pi a\), \(\delta=2\pi\), and \(A>2\delta\). Let \(M,N\) be nonnegative integers, \(d>1\), \(s>0\), and \(\eta>0\). Define

\[
S_A(u)=(u+dA)^{2M}
\bigl[(sA-u)^2+\eta^2A^2\bigr]^N,
\qquad
Q_A(u)=(b-u)S_A(u),
\qquad
P_A=TQ_A-Q_A.
\tag{1}
\]

Here \(\mathcal H[e^{-u}Q]=e^{-u}TQ\), with
\(\mathcal Hf(v)=\int_0^\infty J_0(2\sqrt{uv})f(u)\,du\).
Thus \(TP_A=-P_A\) exactly.

The factor \(S_A\) is a sum of two real polynomial squares:

\[
S_A(u)=
\left|\,(u+dA)^M(sA-u+i\eta A)^N\,\right|^2
\quad(u\in\mathbb R).
\tag{2}
\]

It is strictly positive on \(u\ge0\). Therefore \(Q_A(u)<0\) for \(u>b\), without physical roots at which the compensating term \(-Q_A\) vanishes.

Only the complete vacuum of \(Q_A\) will be set to zero:

\[
\mathcal V_A[Q_A]
=e^A\left[
Q_A(-A)-2e^{-\delta}Q_A(\delta-A)
+e^{-2\delta}Q_A(2\delta-A)
\right]=0.
\tag{3}
\]

All three values of \(Q_A\) in (3) are strictly positive. No individual vacuum zero is imposed.

Once (3) holds, the projected vacuum is exactly

\[
\mathcal V_A[P_A]
=\int_0^\infty (b-u)S_A(u)e^{-u}W_A(u)\,du,
\tag{4}
\]

\[
W_A(u)=I_0(2\sqrt{Au})
-2I_0(2\sqrt{(A-\delta)u})
+I_0(2\sqrt{(A-2\delta)u})>0.
\tag{5}
\]

Equation (4) retains the complete Virasoro null combination. It follows from the Hankel involution and (3), with Gaussian decay justifying the imaginary-vacuum evaluation at every finite degree.

## Smooth null condition

Suppose \(M/A\to\mu>0\), \(N/A\to\nu>0\), and \(b/A\to\beta>0\). Ignoring factors independent of \(x=u/A\), the Gaussian-weighted generator has phase

\[
\Phi(x;d)
=-x+2\mu\log(x+d)
+\nu\log\bigl[(s-x)^2+\eta^2\bigr].
\tag{6}
\]

At the negative vacuum define

\[
L(d)=\Phi'(-1;d)
=-1+\frac{2\mu}{d-1}
-\frac{2\nu(s+1)}{(s+1)^2+\eta^2}.
\tag{7}
\]

If \(L(d)\) has a nonzero fixed limit, the leading normalized null difference is
\((1-e^{\delta L(d)})^2>0\). A smooth scalar-null allocation therefore requires \(L(d)\to0\).

Assume that \(d=d_0>1\) satisfies \(L(d_0)=0\) and

\[
\sigma^2:=-\Phi''(-1;d_0)
=\frac{2\mu}{(d_0-1)^2}
+\frac{2\nu\bigl[(s+1)^2-\eta^2\bigr]}
{\bigl[(s+1)^2+\eta^2\bigr]^2}>0.
\tag{8}
\]

The positivity in (8) holds, in particular, when \(0<\eta<s+1\).
At exactly zero slope, the first nonzero null difference is negative. Moving the slope by order \(A^{-1/2}\) produces two exact null branches.

## Exact finite-charge balancing

Choose integer sequences \(M,N\) with
\(\mu_A=M/A\to\mu\), \(\nu_A=N/A\to\nu\), and put \(b=\beta A\).
Define the exact zero-slope center

\[
\bar d_A
=1+\frac{2\mu_A}
{1+2\nu_A(s+1)/[(s+1)^2+\eta^2]}.
\tag{9}
\]

Let \(\Phi_A\) denote (6) with \(\mu,\nu\) replaced by \(\mu_A,\nu_A\), and set
\(\sigma_A^2=-\Phi_A''(-1;\bar d_A)\).
Then \(\bar d_A\to d_0\) and \(\sigma_A^2\to\sigma^2>0\).

Normalize the exact scalar null by

\[
\mathcal D_A(d)
=\frac{\mathcal V_A[Q_A]}{e^AQ_A(-A)}.
\tag{10}
\]

For \(d-\bar d_A=O(A^{-1/2})\), write
\(\ell=\sqrt A\,\Phi_A'(-1;d)\). A Taylor expansion at the three exact evaluation points gives, uniformly for bounded \(\ell\),

\[
\boxed{\quad
\mathcal D_A(d)
=\frac{\delta^2}{A}
\bigl(\ell^2-\sigma_A^2\bigr)
+O(A^{-3/2}).
\quad}
\tag{11}
\]

To see the expansion directly, the normalized value at the \(j\)-th point is

\[
\frac{e^{-j\delta}Q_A(j\delta-A)}{Q_A(-A)}
=\frac{\beta+1-j\delta/A}{\beta+1}
\exp\!\left[
A\bigl(\Phi_A(-1+j\delta/A;d)-\Phi_A(-1;d)\bigr)
\right],
\tag{12}
\]

for \(j=0,1,2\). The terms linear in \(j\), including the prefactor in (12), cancel in the second finite difference. The surviving order \(A^{-1}\) term is precisely (11).

At \(\ell=0\), (11) is negative; at \(\ell=\pm2\sigma_A\), it is positive for all sufficiently large \(A\). Since
\(\partial_dL=-2\mu_A/(d-1)^2\ne0\), continuity gives two exact real roots \(d_A^\pm>1\), one on each side of \(\bar d_A\). They satisfy

\[
\Phi_A'(-1;d_A^\pm)
=\pm\frac{\sigma_A}{\sqrt A}+O(A^{-1}),
\tag{13}
\]

\[
d_A^\pm
=\bar d_A+
\frac{\pm\sigma_A}
{\partial_d\Phi_A'(-1;\bar d_A)\sqrt A}
+O(A^{-1}).
\tag{14}
\]

Either root defines an exact finite-degree generator satisfying (3). Equations (9)–(14) prove existence using the full three-point null condition; they do not replace that condition by a leading vacuum term or a formal saddle equation.

## An analytic global vacuum regime

The following parameter regime makes the positive measure in (4) concentrate below \(b\). Fix

\[
d_0=\frac{11}{10},\qquad
\eta=1,\qquad
\kappa=\frac14.
\tag{15}
\]

For a sufficiently large fixed \(s\), set

\[
\mathsf b_s=\frac{s+1}{(s+1)^2+1},
\qquad
\mathsf e_s=\frac{s-\frac14}{(s-\frac14)^2+1},
\tag{16}
\]

\[
\boxed{\quad
\nu_s=\frac{29}{54\mathsf e_s-4\mathsf b_s},
\qquad
\mu_s=\frac{1+2\mathsf b_s\nu_s}{20}.
\quad}
\tag{17}
\]

Both quantities are positive for all sufficiently large \(s\). They solve exactly

\[
\Phi'(-1;d_0)=0,
\qquad
F_s'(\kappa)=0,
\tag{18}
\]

where the full positive-vacuum measure has phase

\[
F_s(x)
=-x+2\sqrt x+2\mu_s\log(x+d_0)
+\nu_s\log\bigl[(s-x)^2+1\bigr].
\tag{19}
\]

The null weight contributes the positive amplitude
\((1-e^{-\delta\sqrt x})^2x^{-1/4}\) on every compact subset of \(x>0\), so it does not modify (19).

As \(s\to\infty\),

\[
\mu_s\longrightarrow\frac{27}{250},
\qquad
\frac{\nu_s}{s}\longrightarrow\frac{29}{50},
\tag{20}
\]

and, locally in \(C^2\) on \(x>0\),

\[
F_s(x)-2\nu_s\log s
\longrightarrow
F_\infty(x)
=-\frac{54}{25}x+2\sqrt x
+\frac{27}{125}\log\!\left(x+\frac{11}{10}\right).
\tag{21}
\]

This limiting phase is strictly concave and has its unique maximum at \(x=1/4\). The finite-\(s\) phase has the same stationary point exactly by (18).

There is no competing maximum escaping to infinity. For \(0\le x\le s/2\),

\[
\log\frac{(s-x)^2+1}{s^2}
\le-\frac{2x}{s}+\frac4{s^2},
\tag{22}
\]

so the normalized phase is bounded above by

\[
-\left(1+\frac{2\nu_s}{s}\right)x
+2\sqrt x+2\mu_s\log(x+d_0)
+\frac{4\nu_s}{s^2}.
\tag{23}
\]

This tends to \(-\infty\) as \(x\to\infty\), uniformly for sufficiently large \(s\) in this range.

For \(x=sc\), \(c\ge1/2\), the order-\(s\) part is

\[
g_s(c)=-c+\frac{\nu_s}{s}
\log\bigl[(1-c)^2+s^{-2}\bigr].
\tag{24}
\]

It is uniformly negative. On \(1/2\le c\le1\), the logarithm is nonpositive for sufficiently large \(s\), giving \(g_s(c)\le-1/2\).
For \(c\ge1\), write \(z=c-1\). When \(z\ge1/s\), use
\(\log(z^2+s^{-2})\le2\log z+\log2\). The maximum of the resulting bound is

\[
-1-2v+2v\log(2v)+v\log2,
\qquad v=\nu_s/s,
\tag{25}
\]

which is strictly negative uniformly near \(v=29/50\).
The remaining interval \(0\le z\le1/s\) has a still smaller upper bound.
Finally \(g_s(c)\le-c/2\) for sufficiently large \(c\), uniformly in \(s\).
The terms \(2\sqrt{sc}+2\mu_s\log(sc+d_0)\) are lower order and cannot remove these bounds.

Equations (21)–(25) prove that, for all sufficiently large fixed \(s\), \(F_s\) has a unique global maximum at \(\kappa=1/4\). This is a global phase statement, rather than a comparison of only selected stationary points.

## Positive complete vacuum after exact balancing

Fix one such \(s\), take \(M=\lfloor\mu_sA\rfloor\),
\(N=\lfloor\nu_sA\rfloor\), and use either exact scalar-null branch \(d_A^\pm\) from (14). Since \(d_A^\pm\to d_0\), the strict global maximum above is stable, and the positive measure
\(S_A(u)e^{-u}W_A(u)\,du\) concentrates at \(u/A\to1/4\).
Therefore

\[
\frac{\int_0^\infty uS_A(u)e^{-u}W_A(u)\,du}
{A\int_0^\infty S_A(u)e^{-u}W_A(u)\,du}
\longrightarrow\frac14.
\tag{26}
\]

Choose

\[
b=\frac A3.
\tag{27}
\]

Then (3) holds exactly and (4) is strictly positive for all sufficiently large \(A\). The degree grows linearly with \(A\), and \(S_A(u)>0\) everywhere on the physical half-line.

## Remaining primary condition

The unresolved requirement is

\[
P_A(u)=TQ_A(u)-Q_A(u)\ge0
\qquad\text{for every }u\ge A/3.
\tag{28}
\]

The construction gives the strictly positive compensating term \(-Q_A(u)\) for \(u>A/3\). It does not bound the negative part of \(TQ_A\).
The leading term of \(P_A\) is \(2u^{2M+2N+1}\), so \(P_A\) is eventually positive at each fixed charge, but no bound on its last sign change is proved.

Unlike the earlier construction with individual vacuum zeros, this family achieves complete null cancellation through a smooth near-stationary negative-vacuum phase. That removes the prescribed fixed-degree vacuum-zero factor. It does not exclude other Hankel saddle branches, caustics, or intermediate negative primary intervals. A whole-half-line sign theorem or certificate for (28) is still required before any spectral conclusion can be drawn.
