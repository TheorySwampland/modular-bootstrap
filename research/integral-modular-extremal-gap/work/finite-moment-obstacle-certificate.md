# Finite moment certificate for the actual obstacle

The separable full-kernel expansion turns a truncated continuous obstacle into finitely many moment equations. Its contact density remains a function on complete physical intervals. A residual in those moment equations, together with certified errors in the actual screened kernel and source, gives a certificate for an admitted compact repair or an enclosure of the actual incoming boundary cost. It does not require the computed contact set to have the same intervals as the exact one.

This is an analytic interface for a physical calculation, not a computed positive initializer or an asymptotic energy bound. In particular, an error bound for the bare arithmetic kernel is insufficient: it must first be propagated through the actual inner inverse and threshold projection.

The [entry](../ENTRY.md) was reread in full. The actual operator, source and lift are those of [obstacle boundary flow](obstacle-boundary-energy-flow.md) and [restricted contact repair](source-sensitive-contact-band.md). The finite rank input is [the complete Niebur expansion](full-kernel-niebur-expansion.md), with scalar rows and the rank correction retained separately. The final transfer criterion is [nonnegative annulus integerization](nonnegative-annulus-integer-transfer.md). These new deductions have not received independent review.

## Actual problem and numerical input

Fix a charge and cutoffs $D<B<C$. Let $X=\Omega_C\setminus\Omega_D$, $A=\Omega_B\setminus\Omega_D$ and $Y=X\setminus A$. All measures below are the physical $d\omega$. The protected atom is kept outside density norms. Write

$$
T_A=I+\mathcal A_A,\qquad
f=r_{D,C}|_A,\qquad
w_* =\operatorname*{argmin}_{w\ge0}
\left\{\tfrac12\langle w,T_Aw\rangle+\langle f,w\rangle\right\}.
\tag{FMC-1}
$$

The exact restricted operator is strictly positive. Its lift $\eta_w$ preserves the inner band and scalar threshold, and obeys

$$
Q(\eta_w)=\langle w,T_Aw\rangle,
\qquad
r_{D,C}+(P\eta_w)|_A=f+T_Aw,
\qquad
r_{D,C}(x)+(P\eta_w)(x)
=r_{D,C}(x)+\int_A\mathcal A(x,z)w(z)\,d\omega(z)
\quad(x\in Y).
\tag{FMC-2}
$$

Choose real row functions $\phi_1,\ldots,\phi_n$ and a real symmetric matrix $H$, and put

$$
\Phi m=\sum_{i=1}^n\phi_i m_i,
\qquad
\Phi^*v=\left(\int_A\phi_i v\,d\omega\right)_{i=1}^n,
\qquad
T_N=I+\Phi H\Phi^*.
\tag{FMC-3}
$$

The identity is exact and is not approximated by quadrature. Let $f_N$ approximate $f$. Suppose the following bounds have been supplied for the **screened and threshold-projected** quantities:

$$
\begin{aligned}
|f-f_N|&\le\delta_A,\qquad
|\mathcal A(x,z)-(\Phi H\Phi^*)(x,z)|\le\epsilon_A
&& (x,z\in A),\\
|r_{D,C}(x)-f_N^Y(x)|&\le\delta_Y(x),\qquad
|\mathcal A(x,z)-\mathcal A_N^Y(x,z)|\le\epsilon_Y(x)
&& (x\in Y,\ z\in A).
\end{aligned}
\tag{FMC-4}
$$

Uniform constants $\delta_A,\epsilon_A$ are used for simplicity; pointwise or weighted bounds can be kept in the same proof. The errors include every arithmetic coefficient, omitted Bessel order, scalar term, vacuum column, protected-atom column, inner resolvent and threshold denominator. The finite set of spin rows is the complete set intersecting the specified bands.

## Finite moment equation

For a chosen constant buffer $b\ge0$ and a trial vector $m\in\mathbb R^n$, define

$$
\begin{aligned}
v_m&=(-f_N+b-\Phi Hm)_+,\\
p_m&=(f_N-b+\Phi Hm)_+,\\
r_m&=m-\Phi^*v_m.
\end{aligned}
\tag{FMC-5}
$$

Then $v_m,p_m\ge0$ and $v_mp_m=0$ pointwise, and direct substitution gives

$$
T_Nv_m+f_N-b=p_m-\Phi Hr_m.
\tag{FMC-6}
$$

Thus the exact truncated obstacle is the finite system $r_m=0$. When $T_N$ is coercive, its continuous obstacle has a unique minimizer, and the vector $m=\Phi^*v_m$ is unique as well. No assumption that $H$ is positive is needed. In particular, an arbitrary Newton iteration on this system is not claimed to converge.

If the row data are analytic, the switching function $f_N-b+\Phi Hm$ is analytic. Where it is not identically zero, its zeros on a compact physical interval are finite when it extends analytically across the endpoints. The moments in (FMC-5) can therefore be integrated on its sign intervals. Alternatively, interval bounds for the positive part can be integrated directly, including unresolved zero clusters or an identically zero row. This retains the entire continuum; a sign check at a finite sample of energies is not a certificate.

## A feasible physical repair from a trial vector

Write $v=v_m$, $M=\int_Av\,d\omega$, and

$$
d_m(x)=(\Phi Hr_m)(x),\qquad
R_A=\delta_A+\epsilon_A M+\|d_m\|_{L^\infty(A)}.
\tag{FMC-7}
$$

The actual continuum on $A$ satisfies

$$
f+T_Av
=p_m+b+(f-f_N)+(T_A-T_N)v-d_m
\ge p_m+b-R_A.
\tag{FMC-8}
$$

Consequently $b\ge R_A$ proves nonnegativity on all of $A$. This is an a posteriori condition on a concrete trial vector; choosing a buffer without checking (FMC-7) is insufficient.

On $Y$, define the finite response

$$
\widehat g_v(x)=f_N^Y(x)+\int_A\mathcal A_N^Y(x,z)v(z)\,d\omega(z),
\qquad
R_Y(x)=\delta_Y(x)+\epsilon_Y(x)M.
\tag{FMC-9}
$$

If

$$
\boxed{b\ge R_A,\qquad
\widehat g_v(x)\ge R_Y(x)\quad\hbox{for all }x\in Y,}
\tag{FMC-10}
$$

then the exact lift $\eta_v$ gives a full nonnegative annulus. The old inner band, protected atom and scalar threshold are preserved by (FMC-2). The lift is the admitted ordinary compact density supplied by the accepted exact operator, not a lift formed by substituting the truncated kernel.

Let $\widetilde m=\Phi^*v$. Its energy has the certified upper bound

$$
\boxed{
Q(\eta_v)
\le\|v\|_2^2+\widetilde m^{\mathsf T}H\widetilde m
+\epsilon_A M^2.}
\tag{FMC-11}
$$

Indeed the first two terms are exactly $\langle v,T_Nv\rangle$, and the remaining double integral is bounded by $\epsilon_AM^2$. This proof of feasibility and energy uses neither a lower bound for $T_A$ nor exact solution of the moment equations. Certified enclosures of the displayed integrals and residual suffice. A growing-charge family satisfying (FMC-10) and the strict root-energy reserve would invoke nonnegative-annulus integer transfer. No such family is supplied here.

## Enclosure of the actual minimizer

For boundary-flow computation one instead needs the true minimizer in (FMC-1). A finite coercivity certificate is available. Let $G=\Phi^*\Phi$ be the physical Gram matrix, using an independent basis for its range. Then

$$
\lambda_N=
\min\{1,\lambda_{\min}(I+G^{1/2}HG^{1/2})\}
\tag{FMC-12}
$$

is a lower bound for $T_N$. This follows from the isometry $\Phi G^{-1/2}$ onto the finite span; $T_N$ equals the identity on its orthogonal complement. If a sharper operator error is unavailable, (FMC-4) gives

$$
\|T_A-T_N\|_{2\to2}\le\epsilon_A\omega(A).
\qquad
\lambda:=\lambda_N-\epsilon_A\omega(A)>0
\tag{FMC-13}
$$

as a sufficient certified coercivity margin for $T_A$.

For the trial $v$ in (FMC-5), set

$$
e=(f-f_N)+b+(T_A-T_N)v-d_m,
\qquad
\varepsilon_{\rm VI}=
\sqrt{\omega(A)}(\delta_A+b+\epsilon_AM)+\|d_m\|_2.
\tag{FMC-14}
$$

Then $T_Av+f=p_m+e$ and $\|e\|_2\le\varepsilon_{\rm VI}$. The exact variational inequality and $v_mp_m=0$ imply

$$
\begin{aligned}
\lambda\|v-w_*\|_2^2
&\le\langle T_A(v-w_*),v-w_*\rangle\\
&\le\langle e,v-w_*\rangle,
\qquad
\boxed{\|v-w_*\|_2\le\varepsilon_{\rm VI}/\lambda.}
\end{aligned}
\tag{FMC-15}
$$

To see the second inequality, use $\langle T_Aw_*+f,v-w_*\rangle\ge0$ and $\langle p_m,v-w_*\rangle=-\langle p_m,w_*\rangle\le0$. This argument allows different contact sets, tangencies and merging zero intervals. It controls the actual minimizer, rather than assuming a stable active set in the numerical solve.

The buffer increases the residual in (FMC-14), as it should: a buffered solution is not the zero-floor minimizer. For precise zero-floor boundary costs, use $b=0$ or retain that contribution explicitly.

## Actual incoming boundary cost

For any observation point $x\in Y$, let

$$
K_x=\|\mathcal A(x,\cdot)\|_{L^2(A)},\qquad
\mathcal R(x)=R_Y(x)+K_x\varepsilon_{\rm VI}/\lambda.
\tag{FMC-16}
$$

The actual incoming continuum of the minimizing repair is enclosed by

$$
\boxed{g_B(x)\in
[\widehat g_v(x)-\mathcal R(x),\,
\widehat g_v(x)+\mathcal R(x)].}
\tag{FMC-17}
$$

The same enclosure holds at the incoming boundary by continuous row limits. In particular, with $x_J(B)=(B+J^2/(4B),J)$, the exact energy derivative satisfies

$$
\boxed{
\frac1B\sum_{|J|<2B}
\bigl(\widehat g_v(x_J)+\mathcal R(x_J)\bigr)_-^2
\le\mathcal E_a'(B)\le
\frac1B\sum_{|J|<2B}
\bigl(\widehat g_v(x_J)-\mathcal R(x_J)\bigr)_-^2.}
\tag{FMC-18}
$$

At a row opening use the corresponding one-sided row convention from the boundary-flow theorem. Isolated openings do not alter an integral over $B$.

Equations (FMC-14)–(FMC-18) can be applied with uniform enclosures on a cutoff interval below $C$. In that use, the source, kernel, Gram integrals, candidate moments, domain endpoints and coercivity margin must all be enclosed over that interval. Evaluating them only at finitely many cutoffs does not bound the boundary integral between those cutoffs. A residual bound obtained directly from positive parts does not need a differentiable contact-set parametrization.

## Scope of the physical computation

For the truncated Niebur expansion, the nonzero-spin row functions are ordinary energy polynomials. Scalar rows can retain their separately convergent analytic expansion and rank feature. Inner elimination of a finite rank kernel remains finite rank, so the moment representation is compatible with that calculation. Normalizing each row basis before forming its Gram matrix changes conditioning, not the represented physical operator.

The finite equation, its continuum residual, the full kernel/source truncation error, and the exact lift have different roles. A successful small-charge solve would certify that charge only. An asymptotic improvement still requires the full sign inequalities and strict energy margin along an unbounded charge family. The present interface supplies a concrete way to retain the actual boundary sign and cost in such a calculation, without asserting that its margins hold.
