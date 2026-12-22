# Failure of scalar rank dominance

Date: 2026-09-23. The canonical positive compression does not dominate its displayed positive scalar rank term. In fact, removing that term leaves a negative direction with a fixed negative Rayleigh bound, uniformly at every cutoff \(C\ge3/8\). The counterexample uses only one scalar energy interval and the first term of an absolutely convergent kernel series.

This disproves a proposed sufficient route to the small-mode overlap bound in [mixed-energy-transfer.md](mixed-energy-transfer.md). It does not prove that the scalar coefficient of an actual dangerous compensated Schur mode is large.

## Operator and original positivity

Use the shaped physical band

\[
\Omega_C=\{(E,J):E>0,\ |J|\le E,\
\sqrt{E+J}+\sqrt{E-J}\le2\sqrt C\}.
\]

Its scalar part is precisely \(0<E\le C\). The scalar Hilbert measure is \(d\omega_0(E)=dE/E\). With

\[
g_C(E,J)=\mathbf1_{J=0}\sqrt E
\quad\text{on }\Omega_C,
\qquad \|g_C\|^2=C,
\]

write the canonical compression as

\[
P_C=I+\mathcal R_C,\qquad
\mathcal R_C=\mathcal Q_C+12|g_C\rangle\langle g_C|,
\qquad
A_C:=P_C-12|g_C\rangle\langle g_C|=I+\mathcal Q_C.
\tag{1}
\]

Here \(A_C\) is a full-spin operator; it is not the notation for the corrected scalar block in some earlier reports. The rank convention is
\((|g_C\rangle\langle g_C|)f=g_C\langle g_C,f\rangle\).

The inherited theorem gives \(P_C>0\), but does not assert \(A_C\ge0\). The [original expanded proof](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/counterexample/expanded.tex), Appendix “The energy-space Gram identity,” explains the distinction. Its spatial pretrace kernel has multiplier

\[
h_{1/2}(r)=\frac{\pi}{r\sinh\pi r}>0\quad(r\in\mathbb R\setminus\{0\}),
\qquad h_{1/2}(i/2)=-2\pi.
\]

Dividing the constant eigenfunction contribution by the modular volume \(\pi/3\) gives the negative spatial constant \(-6\). The proof establishes positivity of \(A_{1/2}(z,w)+6\). After the primary transform, the added constant contributes exactly \(12\sqrt{eE}\) to the scalar numerator, since

\[
\int_0^\infty e^{-2\pi Ey}\sqrt2\,E^{-1/2}\,dE=y^{-1/2}.
\]

The dense Laplace-test argument therefore proves positivity of the corrected form in (1). The \(+12\) term cancels a negative contribution in that proof; it is not a separately removable positive summand of an already positive operator. This provenance alone would not be a counterexample, so the next argument works directly with the physical kernel.

## Exact scalar counterexample

The canonical numerator in the original proof, equation labelled \(\mathrm{eq{:}Q}\), gives in the scalar pair

\[
\begin{aligned}
\mathcal Q_{00}(e,E)
&=2\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos^2\!\left(\frac{2\pi\sqrt{eE}}m\right)-1\right]\\
&=-2\sum_{m\ge1}\frac{\varphi(m)}m
\sin^2\!\left(\frac{2\pi\sqrt{eE}}m\right).
\end{aligned}
\tag{2}
\]

Here \(\varphi\) is Euler's totient, with \(\varphi(1)=1\). Indeed \(S(0,0;m)=\varphi(m)\); the continued central term vanishes because its factor \(1-\delta_{jJ,0}\) is zero. The excluded zero-energy threshold does not enter (2).

On any compact positive square, (2) converges absolutely and uniformly: use \(\varphi(m)/m\le1\) and
\(\sin^2(2\pi\sqrt{eE}/m)\le4\pi^2eE/m^2\).
Every summand in its last expression is nonpositive. Thus

\[
\mathcal Q_{00}(e,E)\le-2\sin^2(2\pi\sqrt{eE}).
\tag{3}
\]

Choose

\[
I=[1/8,3/8],\qquad
f(E,J)=\mathbf1_{J=0}\mathbf1_I(E).
\tag{4}
\]

This is a real spin-even Hilbert numerator in \(\mathcal H_C\) for every \(C\ge3/8\). For \(e,E\in I\),

\[
\frac18\le\sqrt{eE}\le\frac38,\qquad
\frac\pi4\le2\pi\sqrt{eE}\le\frac{3\pi}4,
\qquad
\sin^2(2\pi\sqrt{eE})\ge\frac12.
\]

Consequently \(\mathcal Q_{00}(e,E)\le-1\) on the whole square \(I\times I\). All-spin cross terms vanish in the quadratic pairing because f has only a scalar row. The exact Hilbert norm and the form bound are

\[
\|f\|^2=\int_I\frac{dE}{E}=\log3,
\]

\[
\langle f,A_Cf\rangle
=\log3+\int_I\int_I\mathcal Q_{00}(e,E)
\frac{de}{e}\frac{dE}{E}
\le\log3-(\log3)^2.
\tag{5}
\]

Therefore, for the unit vector \(\widehat f=f/\sqrt{\log3}\),

\[
\boxed{\langle\widehat f,
(P_C-12|g_C\rangle\langle g_C|)\widehat f\rangle
\le1-\log3<-\frac{23}{240}<-\frac9{100},
\qquad C\ge\frac38.}
\tag{6}
\]

The strict rational comparison needs no numerical logarithm evaluation. Integrating the geometric series for \(1/(1-t^2)\) on \(0\le t\le1/2\) gives

\[
\log3
=2\sum_{k\ge0}\frac{(1/2)^{2k+1}}{2k+1}
>1+\frac1{12}+\frac1{80}
=1+\frac{23}{240}>1+\frac9{100}.
\tag{7}
\]

Thus (6) is an analytic counterexample with an elementary rational margin. There is no numerical quadrature, finite-matrix inference, or unbounded denominator-tail approximation. Discontinuity at the endpoints of I is harmless in the Hilbert space. If smooth tests are preferred, compactly supported scalar tests converging to f in \(L^2(dE/E)\) preserve negativity by boundedness of \(A_C\).

## Consequence and remaining overlap question

Equation (6) disproves

\[
P_C-12|g_C\rangle\langle g_C|\succeq0,
\]

and also disproves every estimate

\[
P_C-12|g_C\rangle\langle g_C|\succeq-\delta_C I
\quad\text{with }\delta_C\longrightarrow0.
\tag{8}
\]

In particular, an error tending to zero at a subexponential rate cannot repair the assertion. More generally, any valid error in (8) must satisfy \(\delta_C\ge\log3-1\) for all \(C\ge3/8\). Positivity of \(P_C\) alone supplies the coarse bound

\[
P_C-12|g_C\rangle\langle g_C|\succeq-12C\,I.
\tag{9}
\]

This polynomial error is not an energy-only estimate of the scalar overlap: it leaves a term \(12C\|u\|^2\), whose ratio to \(\langle u,P_Cu\rangle\) may involve the large inverse norm.

The exact unrestricted overlap constant is

\[
\sup_{u\ne0}
\frac{|\langle g_C,u\rangle|^2}{\langle u,P_Cu\rangle}
=\langle g_C,P_C^{-1}g_C\rangle.
\tag{10}
\]

This follows by putting \(v=P_C^{1/2}u\) and applying Hilbert-space Cauchy–Schwarz; equality is attained at \(u=P_C^{-1}g_C\). The rejected rank dominance is equivalent to the bound \(1/12\) on (10). The counterexample proves that this particular bound fails. It does not determine the growth rate of (10).

There is an exact inertia consequence. The canonical theorem supplies a bounded positive inverse for \(P_C\) at each fixed C. Put

\[
\psi_C=P_C^{-1}g_C,\qquad
\eta_C=\langle g_C,P_C^{-1}g_C\rangle,\qquad
w_C=P_C^{-1/2}g_C.
\]

For \(C\ge3/8\), (6) and (10) imply \(12\eta_C>1\). The bounded invertible congruence gives

\[
P_C^{-1/2}A_CP_C^{-1/2}
=I-12|w_C\rangle\langle w_C|.
\tag{10a}
\]

The operator on the right acts by \(1-12\eta_C<0\) on \(\operatorname{span}\{w_C\}\), and by one on its orthogonal complement. It is therefore boundedly invertible and has negative inertia index exactly one, meaning that the maximal dimension of a subspace on which its quadratic form is negative definite is one. Invertible congruence preserves that dimension: the map \(P_C^{1/2}\) gives a bijection between negative subspaces of the two forms. Thus

\[
\boxed{A_C\text{ is boundedly invertible and has negative inertia index one},
\qquad C\ge3/8.}
\tag{10b}
\]

Inverting the rank-one expression in (10a) also yields the exact identity

\[
A_C^{-1}
=P_C^{-1}+\frac{12}{1-12\eta_C}
|\psi_C\rangle\langle\psi_C|.
\tag{10c}
\]

This formula is an identity at each cutoff; no uniform inverse bound or new control of dangerous Schur overlaps is inferred from it.

For the compensated lift

\[
T\eta=(-P_B^{-1}K\eta,\eta),\qquad T^*P_CT=S,
\]

and the dangerous shell projection \(\Pi=\mathbf1_{(0,\varepsilon)}(S)\), the corresponding restricted constant is instead

\[
\sup_{\substack{\eta\in\operatorname{ran}\Pi\\\eta\ne0}}
\frac{|\langle g_C,T\eta\rangle|^2}{\langle\eta,S\eta\rangle}
=\|S^{-1/2}\Pi T^*g_C\|^2.
\tag{11}
\]

The zero dangerous subspace gives zero on both sides by convention. Equation (11) retains the actual coupling to the selected Schur modes. The fixed compact test (4) is not claimed to be a compensated lift or a dangerous eigenvector. At the benchmark, once \(B\ge3/8\), it has zero shell component; the only compensated lift with zero shell component is zero. Hence (6) does not prove that the mixed-transfer coefficient
\(A(u)=-12\langle g_C,u\rangle\) is large on the actual dangerous subspace. Controlling (11), or another source-specific substitute, remains a separate problem.

## Independent check

An independent read-only audit checked the original spatial-to-energy positivity argument, the scalar kernel specialization, the shaped-band inclusion, the complete phase interval on \(I\times I\), the \(dE/E\) norm, and the rational margin in (7). Its final review of the original note also checked the optimal overlap identities (10)–(11) and the limitation concerning actual dangerous modes. A separate regression check passed for the added congruence, bounded invertibility, negative inertia, and inverse identities (10a)–(10c). The proof uses the original positive-compression theorem for the interpretation, the coarse bound (9), and the invertibility premise in (10a)–(10c); the explicit negativity (6) follows directly from (2).
