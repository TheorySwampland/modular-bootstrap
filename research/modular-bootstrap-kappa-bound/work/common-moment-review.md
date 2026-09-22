# Independent common-moment review

Date: 2026-09-23. This review covers equations (1)–(22) of [common-moment-cost.md](../output/common-moment-cost.md), including the explicit augmented Riesz output, derivative constant, angular extension, and actual-source error formula. The numerical script and finite certificate are excluded and require their separate audit.

**Verdict: the analytic argument passes. No mathematical correction is required.** The added value-one moment has the same proved growing-family cost exponent. It does not impose the full inverse threshold or bound the complete compact energy.

## Exact module and endpoint

Telescoping gives the augmented span \(\operatorname{span}\{w_{32},\ldots,w_L\}\), where \(L=N+33\). Evaluation at \(x=1\) eliminates the value-one coefficient in a relation with the adjacent differences; the existing exact physical-window independence eliminates the remaining coefficients. Analytic continuation transfers this independence to every nonempty shell interval.

The recurrence representation \(P_n/I_0=U_n+xV_nS_\lambda\) gives exactly equation (7), including the apparent \(x^{-1}U_{L+1}\) term, which is polynomial because \(U_{L+1}\) is divisible by \(x\). The common clearing power remains \(L\). It is also minimal: the \(S_\lambda\) coefficient of \(w_L/I_0\) contains \(-x^{-L}V_{L+1}/d_L\), with \(V_{L+1}(0)=(-1)^L L!/c^L\ne0\). Nonrationality of \(S_\lambda\) prevents an alternative rational representation from removing that pole.

The \(L\)-fold zero at zero remains, while the zero at one is lost. The positive confluent determinant therefore leaves dimension \(3L+2-L=2L+2\), requiring ordinary interpolation degree \(D=2L+1=2N+67\). The determinant ratio loses precisely the factor \((1-x)/(1-\xi_j)\). The remaining positive integral decreases when a shell node is moved to the source region, proving (8), including \(x=1\). Clearing-power cancellation and monotonicity of \(e^{-z}I_0(z)\) then prove the cardinal comparison needed for (9). The perturbed Chebyshev estimate applies unchanged with the new degree.

The augmented target is correctly \(-\langle f,n_a\rangle-sf(1)\). Its endpoint contribution is \(|s|e^{\pi a}|h(1)|\); equation (11) retains this essential factor. The inherited all-spin bound, shell denominator, and weighted duality give (2)–(5). The estimate \(w_{\rm th}>w_{\min}\) follows from \(4\pi M_\gamma>\pi\). Fixed or subexponential targets therefore preserve the stated upper cost rate.

## Explicit output and derivative

The change of variable \(dE/E=-dx/(1-x)\), with reversed integration limits, gives the shell moment pairing \(\int_I k_i z\,dx\); no scale factor is missing. Strict independence and positivity of the weight make \(G_+\) positive definite.

For \(t=G^{-1}\alpha\), the function \(k_\perp=k_w-\sum_i t_i k_i\) is orthogonal to the original span and has squared norm \(\delta_w\). The desired new moment minus the old one is

\[
(c_w-s)-\alpha^{\mathsf T}G^{-1}b=-\mathcal D_s.
\]

Thus both the update sign in (14) and the orthogonal norm decomposition in (15) are correct. The resulting profile uses the actual source vector; the denominator-one vector alone would define a different match.

On the whole shell, the exact cardinal amplitude has only the Bessel factor and the positive reciprocal-factor average. Differentiating the latter adds bounded factors \((x-t)^{-1}\le1/A\), so the inherited infinite-measure domination remains valid. Consequently

\[
| (\log B_j)' |\le(q_*+2)/A
\le(75D+175)/16\le5D,
\]

because \(q_*\le3D/4-1/4\) and \(D\ge67\). Together with the unchanged physical-weight derivative bound, the exact local Chebyshev differentiation argument gives precisely the stated \(M_+\). The nodes are held fixed during differentiation, including at a shell endpoint.

Since \(M_+>2/|I|=50\), a maximizer has a shell-side interval of length \(1/M_+\). Integrating \(\|z\|_\infty^2(1-M_+t)^2\) there gives the constant \(\sqrt{3M_+}\). Moreover, \(\|k\|_1\le\sqrt{|I|}\|k\|_2\) implies \(B_+\le\sqrt{|I|}W_+\) in the required direction. Equation (18), including its factor \(1/25\), follows. An independent second reviewer separately checked (16)–(18) and found no correction.

## Angular extension and true threshold

The inherited angular correction has zero ordinary energy pushforward and therefore preserves the value-one moment as well as all adjacent differences. Its scalar angular row vanishes. A relation among the augmented thermal family and the angular row first vanishes on the scalar interval, forcing every thermal coefficient to zero; the nonzero spin-one angular row then forces the final coefficient to zero. Thus the claimed \(N+3\) constraints are independent on the three-row region.

The reserve triangle inequality proves (19). The angular estimate retains its sufficiently-large-\(a\) quantifier and supplies no automatic numerical assertion at \(a=200\).

The source and constructed outputs are ordinary Hilbert numerators on the shaped band: the source bound retains its scalar factor \(E\), while the shell outputs have bounded compact support away from zero. The inherited threshold identity is therefore applicable. Substitution of \(\langle w_{32,C},y\rangle=-s\) gives exactly the sign and error term in (20). The draft correctly leaves the complete energy uncontrolled and identifies the consumed scalar endpoint distinction. A new threshold independence or capacity estimate is still required.

## Actual-source remainder and certificate scope

The exact block inverse gives

\[
\|\Delta b_+\|_{G_+^{-1}}^2
=\|\Delta b\|_{G^{-1}}^2
+\delta_w^{-1}(\Delta c_w-t^{\mathsf T}\Delta b)^2.
\]

The target \(s\) cancels from this source difference. The inherited component bounds \(|\Delta b_i|\le T_a^{\rm up}K_i\) and \(|\Delta c_w|\le T_a^{\rm up}K_w\) imply (21) by the triangle inequality; arbitrary correlations between source errors are covered. Applying the same peak bound to the actual augmented norm gives (22).

The formulas permit reuse of the existing validated matrix and cross vector plus one new integral, provided the resulting Schur complement and arithmetic are themselves enclosed rigorously. This review does not certify the new integration, serialized intervals, conditioning, or numerical result. Its acceptance is the complete analytic proof and the stated finite-certificate implication only.
