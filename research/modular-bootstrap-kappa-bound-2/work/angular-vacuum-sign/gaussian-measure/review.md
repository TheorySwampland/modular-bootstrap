# Independent certificate review

Date: 2026-09-29. Reviewer: `two_filtered`. Verdict: **passed** for the finite-charge result and repair criterion in [REPORT.md](REPORT.md). The review read the full report, the [Fourier formulation](../../nonlocal-angular-dual/literature/fourier-cone.md), the rational coefficient record, and both certificate scripts. No optimizer was rerun.

## Analytic check

The two-dimensional Gaussian Fourier transform sends the displayed Laguerre generating function at parameter \(z\) to the same generating function at \(-z\), including its prefactor. Thus precisely the odd Laguerre indices used in the record produce Fourier eigenvalue minus one. Each finite polynomial times Gaussian is covered by the finite-order temperature-distribution version of the established swapping argument. This justifies the exact vacuum-plus-primary sum rule at the stated charge.

The four vacuum momenta have shifted energies \(-2A\), \(1-2A\), \(1-2A\), and \(2-2A\), with respective signs \(+,-,-,+\). Factoring out \(e^{4\pi A}\) gives equation (3) exactly. A positive normalized vacuum together with a nonnegative polynomial on \([T,\infty)\) therefore excludes a gap at least \(T/(4\pi)\). No spin or parity assumption is added: the radial sign condition covers every real primary momentum.

The repair criterion is also correct. For \(T>1\) and \(\epsilon\ge0\), adding \(\epsilon(t-1)=-\epsilon L_1(t)\) repairs the full half-line precisely when \(\epsilon\ge R_T(P_0)\). The positive part of the quotient is bounded because the polynomial has positive leading coefficient; its finite stationary points obey \((t-1)P_0'-P_0=0\). Direct evaluation of \(L_1(t)=1-t\) at the four vacuum arguments gives

\[
v_A[L_1]=(1-s)^2(1+8\pi A)+8\pi s(1-s)>0,
\qquad s=e^{-2\pi},
\]

for the problem's \(A>0\). Hence equation (6) preserves strict positive vacuum after subtracting this correction cost. The implemented certificate checks the repaired polynomial directly; it need not separately optimize the stationary-point quotient.

## Exact replay

From this directory, `uv run verify_record.py` exited zero. It reconstructed the degree-19 rational polynomial, checked that every Laguerre index is odd, proved positive leading coefficient and positive value at the exact rational threshold, and counted **zero real roots** on the whole interval from that threshold to infinity. Continuity then proves strict positivity there. The 384-bit Arb evaluation returned

\[
v_{10}[P]=0.999999974576603175499373865280961223576969888627871903\ldots
\]

with an enclosing radius below \(10^{-108}\), so the vacuum inequality is rigorously positive.

An additional independent reconstruction used \(P_0=P+10^{-10}L_1\), without any optimization. Exact root isolation found two simple roots above the threshold, at approximately \(266.1941148621959\) and \(266.1952272548607\). Exact rational evaluation at \(t=266.1947\) made \(P_0\) negative and the corrected \(P\) positive. The normalized vacuum cost of the correction is

\[
10^{-10}v_{10}[L_1]
=2.5143272456354564237441206745\ldots\times10^{-8},
\]

consistent with the report. These checks confirm that the repair addresses a real missed interval, rather than merely altering a grid residual.

The certificate is restricted to \(A=10\), \(c=241\), and the recorded gap ratio approximately \(0.90000000000610712\). It does not prove a charge-dependent family, improve the established asymptotic κ bound, or establish feasibility of a spectrum. The report states these limits correctly. No mathematical or certificate-integration defect was found.
