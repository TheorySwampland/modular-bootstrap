# An actual support with finite planting norm

At every sufficiently large fixed charge in the established canonical construction regime, one can choose a positive integer spectrum whose actual support controls every finite physical packet in the all-level planting norm. If its first scalar level has multiplicity two, a unit scalar packet sufficiently close below that level has planting norm strictly less than one. This produces an actual positive real spectrum with the additional unit atom and the same vacuum. The remaining coefficients need not be integers, and the permitted gap decrease is not controlled uniformly in charge.

The construction below supplies value samples, because a derivative frame by itself does not bound the actual-support denominator. Its estimates hold simultaneously for the full physical crossing space; the interpolation degree is fixed before a test is chosen.

The [entry](../ENTRY.md) was reread in full. The inputs are the exact planting-norm criterion in [gap-loss integer reserve](gap-loss-integer-reserve.md), the packet lemma and tail reserve in [canonical source family](canonical-source-family.md), the complete exterior reproducer in [shaped inverse](shaped-inverse.md), and the analytic estimates in [source frame](source-frame.md). The first-level multiplicity-two initialization is recorded in [coupled integer tail](coupled-integer-tail.md). This note does not alter that initialization or assert one at an arbitrary larger gap.

## Actual-support norm

Let \(\mathcal V\) be the real span of all finite physical crossing evaluations and their finite jets, including the angular equations. For an actual positive discrete spectrum \(\nu\) and a finite physical packet \(P\), set

$$
\Lambda_\nu(P)=\sup_{F\in\mathcal V,\,\nu(|F|)>0}
\frac{|P(F)|}{\nu(|F|)}.
\tag{1}
$$

The value is infinite if a test vanishes on the actual support but has nonzero packet response. The exact Hahn–Banach criterion gives a relative coefficient correction \(u\) with

$$
\int uF\,d\nu=-P(F),\qquad
\|u\|_{L^\infty(\nu)}=\Lambda_\nu(P).
\tag{2}
$$

Thus \(\Lambda_\nu(P)<1\) gives the positive real modular spectrum \(P+(1+u)\nu\), with unchanged vacuum and with the proposed packet present at its exact locations. The domination by a constant multiple of \(\nu\) preserves all thermal convergence. For positive finite \(P\), local finiteness is also preserved.

Fix the charge \(a\), choose \(s>6\), and use the physical Hilbert norm

$$
\begin{aligned}
S_J(E)&=\sqrt{E+J}+\sqrt{E-J},\\
W_J(E)&=(1+E)^s e^{2\pi\theta\sqrt a S_J(E)},\\
\|F\|_{\mathcal H}^2
&=\sum_J\int_{|J|}^{\infty}W_J(E)|\partial_EF(E,J)|^2\,dE.
\end{aligned}
\tag{3}
$$

Take \(\theta=1/2\) below. Every finite physical test belongs to this space. Since it tends to zero at infinite energy in each row,

$$
|F(x,J)|\le e_0(x,J)\|F\|_{\mathcal H},\qquad
e_0(x,J)^2=\int_x^\infty W_J(E)^{-1}\,dE<\infty.
\tag{4}
$$

For a finite signed packet \(P=\sum_r p_r\delta_{(x_r,J_r)}\), write \(D(P)=\sum_r|p_r|e_0(x_r,J_r)\). It suffices to construct an actual integer spectrum \(Q\) with

$$
\|F\|_{\mathcal H}\le C Q(|F|)
\quad(F\in\mathcal V),
\tag{5}
$$

because then \(\Lambda_Q(P)\le CD(P)<\infty\).

## Fixed-charge exterior estimate

Let \(U_B\) be the union of all complete accepted tail-design cells whose left endpoints are at least \(B\). These cells have uniformly bounded energy length and cover every row above \(B+C_0\), for a fixed \(C_0\). The complete shaped reproducer gives constants \(C_a,B_a<\infty\) such that

$$
\|F\|_{\mathcal H}^2
\le K_B\sum_J\int_{U_B\cap\{J\}}W_J(E)|F'(E,J)|^2\,dE,
\qquad K_B\le e^{C_aB},\quad B\ge B_a.
\tag{6}
$$

Here is the fixed-charge deduction; the charge-asymptotic theorem in source frame is not being applied with changing \(\kappa\). Put \(T=B+C_0\) and use the shaped band \(S_J(E)\le2\sqrt T\). Its exterior lies in \(E\ge T\), hence inside \(U_B\). Its interior has \(E\le2T\) and \(|J|\le2T\). The completed column has exactly the prescribed interior atom and zero threshold, so

$$
F(x)=-\int_{\Omega_T^c}K_T(y;x)F(y)\,d\omega(y).
\tag{7}
$$

Fix a complex input radius \(r>0\) with \(4\pi\sqrt r<2\pi\theta\sqrt a\). Equations (24)–(26) of source frame, or equation (28) of shaped inverse, bound the complete nonraw column on this circle by \(P(T,e)e^{C T}\). Indeed \(\tau_J\le2T\), so \(q\sqrt T\operatorname{Re}\sqrt{\tau_J-z}=O(T)\) uniformly over the interior. The raw column costs at most the additional output factor \(e^{2\pi\sqrt r S_j(e)}\). Both output factors pair boundedly against the exterior derivative norm: write \(F(e,j)=-\int_e^\infty F'(t,j)dt\), reverse the integrals, and use weighted Cauchy–Schwarz. The strict inequality for \(r\) absorbs every fixed output polynomial. Spin-edge singularities of \(d\omega\) are integrable after this reversal. Cauchy's derivative estimate therefore gives \(|F'(x)|\le e^{C_aT}\|F'\|_{L^2(W,\Omega_T^c)}\), after enlarging the constant. Integrating on the interior costs only polynomial factors and \(\sup_{\Omega_T}W\le\operatorname{poly}(T)e^{O_a(\sqrt T)}\). This proves (6).

The scalar branch is treated exactly as in source frame: continue the complete pairing on consistent banks, and apply Cauchy to the entire physical function, not to an isolated scalar rank term. The direct anchor density remains in \(K_T\). The reproducing identity applies to physical crossing evaluations before differentiation in the moduli; derivatives follow by locally dominated differentiation. Equivalently, the identities extend from the physical germ by analytic continuation, since every compact moduli set gives exponential energy decay. Consequently (6) applies to all of \(\mathcal V\), not only to a fixed jet truncation.

There is also a fixed \(R\in(0,\theta^2a/4)\) and finite \(C_R\) such that

$$
\sup_{|z-E|\le R}|F'(z,J)|\le C_R\|F\|_{\mathcal H}
\tag{8}
$$

uniformly over all physical centers. This is equation (7) of source frame.

## Value sample construction

Fit each design cell to microcells of lengths comparable to

$$
h_I=e^{-u\sqrt{aL_I}},\qquad u=1,
\tag{9}
$$

where \(L_I\) is the left energy scale. Use comparable lengths throughout the subdivision, so no arbitrarily short final sliver is introduced. In each microcell choose the \(N+1\) Chebyshev–Gauss nodes, all strictly interior, and interpolate the values of \(F\) by a polynomial \(p_I\) of degree at most \(N\). With \(A_N=4(N+1)^3\),

$$
\|p_I'\|_{\infty,I}
\le A_Nh_I^{-1}\max_{z\text{ node of }I}|F(z)|.
\tag{10}
$$

To verify the polynomial dependence, expand the interpolant in Chebyshev polynomials. Discrete cosine orthogonality bounds each coefficient by twice the maximum nodal value; \(\|T_k'\|_\infty\le k^2\), and rescaling the interval supplies \(2/h_I\).

Taylor approximation at the cell center, followed by (10) on its nodal residual, gives, for sufficiently small \(h_I\),

$$
\|F'-p_I'\|_{\infty,I}
\le C_R(2+A_N)
\left(\frac{h_I}{2R}\right)^N\|F\|_{\mathcal H}.
\tag{11}
$$

This follows directly from (8): the degree-\(N\) Taylor remainder of \(F\) is at most \(C_Rh_I(h_I/(2R))^N\|F\|_{\mathcal H}\), and its derivative remainder is at most \(2C_R(h_I/(2R))^N\|F\|_{\mathcal H}\). Harmless fixed factors can be absorbed into \(C_R\).

Set \(W_I=\int_IW_J(E)dE\) and define

$$
\varepsilon_{B,N}^2
=C_R^2(2+A_N)^2
\sum_{I\subset U_B}W_I
\left(\frac{h_I}{2R}\right)^{2N}.
\tag{12}
$$

Using \(S_J(E)\le2\sqrt E\), the number of physical rows at energy \(E\) being at most \(2E+1\), and comparable cell lengths, the logarithm of the last expression is at most

$$
-(2Nu-4\pi\theta)\sqrt{aB}
+O_a(N+\log(B+N))
\tag{13}
$$

when \(Nu>2\pi\theta\). For clarity, bound the sum by a constant to the power \(N\), times a polynomial in \(B,N\), times \(\int_B^\infty(2E+1)(1+E)^s e^{-(2Nu-4\pi\theta)\sqrt{aE}}dE\). The substitution \(v=\sqrt E\) gives (13). Choose \(N=\lceil D_a\sqrt B\rceil\), with \(D_a\) sufficiently large compared with \(C_a/(2u\sqrt a)\). Equations (6) and (13) then imply \(2K_B\varepsilon_{B,N}^2<1/2\) for large \(B\). This choice grows only polynomially in \(B\).

Plant at each of the \(N+1\) nodes in microcell \(I\) the integer multiplicity

$$
m_I=\left\lceil A_N\frac{\sqrt{W_I}}{h_I}\right\rceil.
\tag{14}
$$

Combining (6), (10), and (11), and absorbing the error, gives

$$
\begin{aligned}
\|F\|_{\mathcal H}^2
&\le4K_B\sum_{I\subset U_B}
\frac{A_N^2W_I}{h_I^2}
\sum_{z\text{ node of }I}|F(z)|^2\\
&\le4K_B\left(\sum_{I,z}m_I|F(z)|\right)^2.
\end{aligned}
\tag{15}
$$

This establishes (5) with \(C=2\sqrt{K_B}\) once the literal integer packet (14) is paid for in the canonical tail.

## Integer count budget

The accepted tail design has raw polynomial-variation reserve

$$
\mathfrak b_{I_0}\ge c_a(1+L)^{-d}
\exp\!\left[2\pi\sqrt a\inf_{E\in I_0}S_J(E)\right]
\tag{16}
$$

in every sufficiently late original cell \(I_0\) at energy \(L\). Its mass \(M_{I_0}\) is an integer. The exact packet lemma permits any prescribed integer packet of mass \(m<M_{I_0}\) with \(m<\mathfrak b_{I_0}-1/2\), leaving the original mass and all matched moments unchanged.

The total count demanded by (14) in one original cell is at most a fixed-charge polynomial in \(L,N\) times

$$
\exp\!\left[
\pi\theta\sqrt a\sup_{I_0}S_J
+\frac{3u}{2}\sqrt{aL}\right]
+\exp[u\sqrt{aL}].
\tag{17}
$$

There are \(O(h^{-1})\) microcells, \(N+1\) nodes per microcell, and \(m_I\le1+\operatorname{poly}(N)\sqrt{W_J(L)}h^{-1/2}\). This proves (17), including the ceiling cost. Since \(S_J(L)\ge\sqrt{2L}\) and the variation of \(S_J\) on a bounded cell is uniformly bounded, both terms are strictly below the reserve exponent whenever

$$
\frac32u<\pi\sqrt2(2-\theta),\qquad
u<2\pi\sqrt2.
\tag{18}
$$

Our choices \(\theta=1/2,u=1\) satisfy these inequalities. Since \(N=O_a(\sqrt B)\) and \(L\ge B\), its polynomial factor is absorbed uniformly as \(B\to\infty\). Thus one can choose a single finite \(B\) satisfying both the sampling absorption and the packet budget, with the planted count below half the reserve in every later cell. The accepted cell mass has the same Cardy exponential scale and also exceeds the packet count.

Apply the packet lemma during the existing canonical recursion. Exact moments, cell mass, support cell, and every earlier protected atom remain as prescribed. The original tail error and thermal estimates therefore continue to apply. It produces an actual canonical integer spectrum \(Q\) with all nodes in (14), and (15) proves the all-level bound (5). This proves finite \(\Lambda_Q(P)\) for every finite physical packet, including one lying below the old gap.

## A unit packet below the old gap

Choose the accepted initialization with scalar first level \(g=\kappa a\) of multiplicity two, where \(0<\kappa\le0.142351\), and take the charge sufficiently large for that initialization. The preceding tail construction preserves this first level. Therefore

$$
|F(g,0)|\le\frac12Q(|F|).
\tag{19}
$$

By (8), \(D_1:=\sup_{g/2\le E\le g}\|F\mapsto F'(E,0)\|_{\mathcal H^*}\) is finite. Equations (5) and (19) give

$$
\Lambda_Q(\delta_{(x,0)})
\le\frac12+CD_1(g-x)<1
\tag{20}
$$

for every \(x\in(g/2,g)\) sufficiently close to \(g\), for example when \(CD_1(g-x)<1/2\). The resulting measure

$$
\nu_x=\delta_{(x,0)}+(1+u_x)Q,
\qquad \|u_x\|_\infty<1,
\tag{21}
$$

is an actual positive real discrete modular spectrum with unit vacuum and gap exactly \(x\). The new first level has exactly multiplicity one. The old support remains present with positive real coefficients. This is a concrete all-level unit-planting example, rather than a finite-test capacity statement.

No estimate here bounds \(C\) uniformly in charge or makes \(g-x\) a fixed fraction of \(a\). The argument does not integerize the residual coefficients in (21), and does not establish finite planting norm for every independently supplied actual spectrum. No nonvacuous example of a finite packet with infinite norm on an actual admissible support was obtained in this branch.

## Infinite packet obstruction

A separate calculation by the `support_norm_obstruction` helper gives an obstruction when the proposed reserve is infinite. For any actual positive modular input \(\nu\) at charge \(a\) and positive gap, fix \(A,\sigma>0\), \(x_0\ge0\), and \(\beta\in\mathbb R\), and set

$$
P=\sum_{n\ge1}\left\lceil A n^{-\beta}e^{\sigma\sqrt n}\right\rceil
\delta_{(n+x_0,0)}.
\tag{22}
$$

This is locally finite and converges thermally at every positive temperature. Use the complete physical thermal test \(h_Y(E)=e^{-2\pi E/Y}-Ye^{-2\pi YE}\). It is positive on the old support for sufficiently large \(Y\), and

$$
\nu(|h_Y|)=
Ye^{2\pi aY}(1-e^{-2\pi Y})^2
-e^{2\pi a/Y}(1-e^{-2\pi/Y})^2
\sim Ye^{2\pi aY}.
\tag{23}
$$

Laplace's method after \(n=r^2\) yields

$$
\frac{P(h_Y)}{\nu(|h_Y|)}
\sim A C_{\sigma,\beta}Y^{1/2-2\beta}
e^{(\sigma^2/(8\pi)-2\pi a)Y},\qquad
C_{\sigma,\beta}=2\sqrt\pi(\sigma/2)^{1-2\beta}
(2\pi)^{2\beta-3/2}.
\tag{24}
$$

The integral is \(2\int_1^\infty r^{1-2\beta}e^{\sigma r-tr^2}dr\) with \(t=2\pi/Y\), centered at \(r=\sigma/(2t)\). Sum–integral error is negligible relative to its width times peak height; ceilings contribute only \(O(Y)\), the fixed energy shift contributes \(1+o(1)\), and the colder subtraction is exponentially small. Thus

$$
\Lambda_\nu(P)=\infty
\quad\text{if}\quad
\sigma>4\pi\sqrt a,
\quad\text{or}\quad
\sigma=4\pi\sqrt a,\ \beta<\tfrac14.
\tag{25}
$$

At \(\sigma=4\pi\sqrt a,\beta=1/4\), the necessary bound is \(\Lambda_\nu(P)\ge A\sqrt2\,a^{1/4}\). Starting the packet arbitrarily late, or adding a fixed positive finite packet below the gap, does not change these conclusions. This obstruction concerns the entire infinite proposed reserve and arbitrarily hot physical observations; it is not a finite-packet obstruction.

The validation in this note is analytic: complete anchor and thermal terms, actual integer node counts, interpolation degree dependence, strict reserve exponents, and the distinction between value and derivative sampling have been retained. No numerical experiment or independent audit was performed.
