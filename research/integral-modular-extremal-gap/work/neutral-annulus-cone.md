# Cone criterion for a neutral annulus barrier

The qualitative interior inverse does not by itself supply a positive annulus barrier. The actual continuous problem has a finite-dimensional adjoint obstruction: a uniformly positive homogeneous neutral barrier exists exactly when the span of the inverse constraint modes contains no nonzero nonnegative function. For an affine initializer, the same modes give an exact strict-positivity criterion involving its actual source. This reduces the existence question to a sign problem, separate from the norm or total-variation cost.

There is also an analytic small-band obstruction to homogeneous barriers for the actual regular kernel. Thus a positive homogeneous barrier is not an automatic consequence of interior surjectivity. The argument below does not decide the sign cone at the useful large cutoffs, and it does not claim a qualitative initializer family at every charge.

## Operator

Fix $0<D<C$, write $I=\Omega_D$ and $X=\Omega_C\setminus\Omega_D$, and use the parity-even physical measure $d\Omega$, with multiplicity two on each positive spin row. Let $P_C=1+R_C$ be the full positive completed band operator from [the shaped inverse](shaped-inverse.md). Its block decomposition, Schur complement, and band-preserving lift are

$$
P_C=\begin{pmatrix}P_D&B\\B^*&1+R_{XX}\end{pmatrix},
\qquad S=1+R_{XX}-B^*P_D^{-1}B,
\qquad \mathcal Lw=(-P_D^{-1}Bw,w).
\tag{NAC-1}
$$

The operators $P_D$ and $S$ are positive and invertible. The annulus has finite reference measure, including at physical row openings. Direct multiplication gives

$$
P_C\mathcal Lw=(0,Sw).
\tag{NAC-2}
$$

Let $\ell_1,\ldots,\ell_m$ be the chosen homogeneous constraints. They may be just the mass of each input spin row and the scalar square-root moment, or the stronger list that also includes row energy moments of degrees one and two, as in [the certified neutral inverse](neutral-seed-inverse.md). The criterion below applies to either list. On their common kernel the full completed operator equals the regular operator $T=1+\mathcal H$: every continued constant and the scalar rank term vanish exactly.

All Schur positivity and selfadjointness statements use the original unweighted physical space $L^2(d\Omega)$. The scalar mass is not a bounded functional on its full interior space, and the scalar constant is never treated as a Hilbert vector. Only its composition with the annulus lift is used.

That composition is bounded for a concrete endpoint reason. Write $q_I=-P_D^{-1}Bw$. The ordinary $L^2$ inverse bound gives $\|q_I\|_2\le K\|w\|_2$, and its equation is $q_I=-Bw-R_{II}q_I$. The scalar-output full kernel has a rank term proportional to $\sqrt E\sqrt{E'}$ and an analytic regular term of order $EE'$; there is no continued constant in the scalar output row. Cauchy–Schwarz against the input variable therefore gives

$$
|(Bw)_0(E)|+|(R_{II}q_I)_0(E)|
\le K'\sqrt E\,(\|w\|_2+\|q_I\|_2),
\qquad
\int_0^D|q_{I,0}(E)|\frac{dE}{E}
\le K''\|w\|_2.
\tag{NAC-D}
$$

The scalar input coefficient $\sqrt{E'}$ belongs to the ordinary $L^2(dE'/E')$ space; nonzero rows and the annulus have finite measure. This proves the required endpoint estimate without applying an inverse to the constant function. The higher moments and scalar square-root moment are bounded as well. Hence every $w\mapsto\ell_k(\mathcal Lw)$ is a legitimate bounded annulus functional. The later weighted-adjoint formulation is separate and uses its actual weighted adjoint, not an assertion of selfadjointness in that weight.

Define the annulus representer $\zeta_k$ and inverse constraint mode $h_k$ by

$$
\ell_k(\mathcal Lw)=\langle\zeta_k,w\rangle_X,
\qquad h_k=S^{-1}\zeta_k,
\qquad \mathcal H_{\rm con}=\operatorname{span}\{h_1,\ldots,h_m\}.
\tag{NAC-3}
$$

Explicitly, if $a_k$ is the row polynomial or scalar square-root coefficient representing $\ell_k$ in the physical measure, then

$$
\zeta_k(x)=a_k(x)-\ell_k\!\left(P_D^{-1}R(\cdot,x)|_I\right),\qquad x\in X.
\tag{NAC-4}
$$

The factors from parity are included in $a_k$. Here $a_k$ denotes the coefficient of an ordinary integral, not a full-band Hilbert vector to which an inverse is applied. These functions and the $h_k$ have bounded continuous representatives on the closed annulus row intervals. The direct coefficients are polynomial or square-root functions away from the scalar origin, and the remaining terms are analytic integral-kernel responses.

## Exact response space

Every homogeneous correction with vanishing response on $I$ is a lift $\mathcal Lw$. Since $S$ is invertible, a prescribed annulus response $y$ comes from the unique lift $q=\mathcal L(S^{-1}y)$. Its constraints are

$$
\ell_k(q)=\langle S^{-1}\zeta_k,y\rangle_X=\langle h_k,y\rangle_X.
\tag{NAC-5}
$$

Consequently the exact response space is

$$
\boxed{\{(q+\mathcal Hq)|_X:\ell(q)=0,\ (q+\mathcal Hq)|_I=0\}
=\mathcal H_{\rm con}^{\perp}.}
\tag{NAC-6}
$$

This is a continuous range identity. It does not refer to collocation values. The full positive operator is used only to form the lift; the response of its neutral seed is the original regular-kernel response.

There is an equivalent formulation using only the regular kernel and its weighted adjoint. Let $\Pi$ project onto the neutral source space, $A=R_IT\Pi$, and let $B_X=R_XT\Pi$. Then a test function $h$ annihilates all neutral band-preserving annulus responses exactly when

$$
\exists v\in H_D:\qquad
\Pi T^*(R_X^*h-R_I^*v)=0.
\tag{NAC-7}
$$

Indeed, this says $B_X^*h=A^*v$, so the pairing vanishes on $\ker A$. Conversely, the closed-range interior surjectivity theorem gives $(\ker A)^\perp=\operatorname{Ran}A^*$. Positive weights only rescale the test function when passing between (NAC-7) and the physical-measure modes in (NAC-3); their signs do not change. Thus the criterion does not require estimating any continued arithmetic coefficient.

## Strict positivity criterion

The following alternatives are exact:

$$
\boxed{\exists y\in\mathcal H_{\rm con}^{\perp},\quad y\ge1\ \text{on }X
\quad\Longleftrightarrow\quad
\mathcal H_{\rm con}\cap L^2_+(X)=\{0\}.}
\tag{NAC-8}
$$

The forward implication follows by pairing with a nonzero nonnegative mode. For the converse, choose an independent basis $h_1,\ldots,h_r$ of $\mathcal H_{\rm con}$ and define the finite-dimensional moment map

$$
F(p)=(\langle h_1,p\rangle,\ldots,\langle h_r,p\rangle),
\qquad K=F\{p\in L^2(X):p\ge0\}.
\tag{NAC-9}
$$

The dual cone consists precisely of coefficient vectors $\lambda$ for which $\sum\lambda_kh_k\ge0$. Under the right side of (NAC-8), this dual cone is zero, so the convex cone $K$ is all of $\mathbb R^r$. Choose $p\ge0$ with $F(p)=-F(1)$; then $y=1+p$ proves the result. A bounded continuous choice is available: nonnegative continuous bumps have the same closed moment cone, and a full-dimensional convex cone has the same interior as its closure. Finitely many such bumps therefore realize the required moment vector exactly. The seed is then the actual lift $\mathcal L(S^{-1}y)$.

If a nonzero nonnegative mode exists, every neutral annulus response obeys its exact zero pairing. In particular, no such response can be strictly positive throughout the annulus. Positive definiteness of $S$ does not remove this obstruction; it ensures inversion, not a sign for its inverse constraint modes.

## Affine initializer criterion

For $C>1/2$, all required vacuum spin rows have positive-length physical intervals. The affine moment targets can be imposed on signed densities: on an open interval in each row, the relevant polynomial and scalar square-root functions are linearly independent, so their Gram matrix produces any prescribed finite moment vector. Applying the qualitative neutral interior inverse then gives an affine-neutral source with interior continuum exactly zero, protected atom and vacuum fixed. Write $r_0$ for its actual annulus density. The general neutral inverse provides such an interior correction whenever the affine moment conditions can first be imposed, but it makes no annulus sign assertion.

For a prescribed continuous floor $f_*$, a new compact neutral correction gives a uniform strict excess over that floor exactly when

$$
\boxed{\langle h,r_0-f_*\rangle_X>0
\quad\text{for every }0\ne h\in\mathcal H_{\rm con}\cap L^2_+(X).}
\tag{NAC-10}
$$

If the positive mode cone is zero, this condition is vacuous. To prove the criterion, set $b=F(r_0-f_*)$. The desired final excess has the form $p\ge\epsilon$ for some $\epsilon>0$ and must satisfy $F(p)=b$. This is equivalent to $b\in\operatorname{int}K$. The interior of this finite-dimensional cone is characterized by strict pairing with every nonzero vector in its dual cone, giving (NAC-10). The bounded continuous bump construction again gives an actual strictly positive annulus target, followed by the exact signed lift.

The pairing in (NAC-10) is independent of which exactly interior-cleared affine source is chosen: the difference of two such annulus densities lies in $\mathcal H_{\rm con}^{\perp}$. Thus these are intrinsic affine budgets for the protected atom, full vacuum, and chosen cutoffs. A certified positive initializer at one charge verifies its own budgets; it does not prove the homogeneous barrier alternative (NAC-8), or the sign of the budgets at other charges.

The budgets can be defined before performing any interior correction. Let $\widetilde r$ be the complete continuum on $\Omega_C$ from any affine-neutral source, including its fixed full vacuum and protected atom field. Put

$$
\kappa_k=\ell_k(P_C^{-1}\widetilde r).
\tag{NAC-11}
$$

For a proposed final continuum $(0,y)$ on $I\cup X$, the unique full band correction is $q=P_C^{-1}((0,y)-\widetilde r)$. It is neutral exactly when $F(y)=\kappa$. Thus the strict criterion is equivalently that $\lambda\cdot\kappa-\langle\sum\lambda_kh_k,f_*\rangle>0$ for every nonzero nonnegative mode. Changing the initial affine-neutral source changes $\widetilde r$ by $P_Cq$ with $\ell(q)=0$, so $\kappa$ is unchanged.

The modes are also the restrictions to $X$ of the full outer-band inverse constraint columns:

$$
h_k(x)=\ell_k(\mathcal I_C\delta_x)
=a_k(x)-\ell_k\!\left(P_C^{-1}R(\cdot,x)|_{\Omega_C}\right).
\tag{NAC-12}
$$

Here $\mathcal I_C$ is the accepted ordinary-measure inverse; its direct atom is retained. This identity follows from the same block elimination as (NAC-2). It shows that, for fixed outer band, the price functions are fixed and the inner cutoff only restricts their observation interval. Neither their signs nor the affine vector $\kappa$ is inferred from operator coercivity.


## An actual obstruction to automatic barriers

For $0<C\le1/(4\pi)$ the entire source band is scalar. Its regular kernel has the exact form

$$
\mathcal H_{00}(E,E')=
\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\!\left(\frac{4\pi\sqrt{EE'}}m\right)-1\right].
\tag{NAC-13}
$$

Thus $K_0=-\mathcal H_{00}$ is a nonnegative integral kernel. The elementary bound $1-\cos x\le x^2/2$ and $\varphi(m)\le m$ give

$$
0\le K_0(E,E')\le8\pi^2\zeta(2)EE',
\qquad
\|K_0\|_{L^1(dE/E)\to L^1(dE/E)}
\le8\pi^2\zeta(2)C^2\le\frac{\pi^2}{12}<1.
\tag{NAC-14}
$$

Therefore $T_C=1-K_0$ has the positivity-preserving Neumann inverse $\sum_{n\ge0}K_0^n$. If a homogeneous neutral source had zero response on $I$ and nonnegative nonzero response on $X$, its full-band response $r$ would satisfy $r\ge0$, $r\ne0$. But

$$
q=T_C^{-1}r\ge r\ge0,
\qquad \int q\,dE/E>0,
\tag{NAC-15}
$$

contradicting its zero row mass. This excludes even a nonnegative nonzero barrier for every $0<D<C\le1/(4\pi)$, without any numerical calculation.

These small bands cannot contain the affine full-vacuum initializer for a separate elementary reason: when $C<1/2$, the physical band contains no spin-one source point at all, whereas each negative vacuum null requires a compensating unit spin-one mass. Thus a literal claim for every $0<D<C$ is already false. For cutoffs large enough to contain the full affine source, the substantive remaining existence question is (NAC-10). The present argument neither proves nor excludes its strict inequalities at every such cutoff.

The new result is the actual finite-dimensional cone and affine-budget criterion, together with a rigorous failure of automatic homogeneous barriers. It separates three questions: interior surjectivity, annulus feasibility, and the useful asymptotic cost of a feasible source.
