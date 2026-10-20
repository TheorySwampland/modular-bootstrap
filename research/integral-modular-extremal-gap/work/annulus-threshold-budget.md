# Annulus threshold budget and conditioning

The inverse threshold mode in the [positive annulus completion](annulus-positive-completion.md) is exactly the larger band's threshold response column. Actual unit-origin Bessel windows approximate this mode in the Schur energy norm. This gives an exponential upper bound for the smallest Schur eigenvalue and a stronger bound for coercivity on the positive cone. In particular, the product \(\alpha\chi\) used in the positive-completion estimate is exponentially small.

The same windows evaluate the leading signed threshold budget for the actual MWK source, including the allowed exponentially large integer multiplicity and a fixed positive canonical floor. At \(\kappa=.15,\ \beta=.36\), the window pairing has the favorable sign with exponent \(4.26897488424\ldots\). That sign passes to the actual threshold budget if a specific inverse-only energy rate is strictly below \(8.79286830541\ldots\). The available general propagation estimate reaches this endpoint but supplies no strict margin. Thus this note gives an actual operator bound and an evaluated source pairing, but not a larger integral primary gap.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the ordinary-measure inverse, the finite enlargement identity in [shaped-cutoff-flow.md](shaped-cutoff-flow.md), the unit-origin window and exterior pairing estimate in [threshold-source-reduction.md](threshold-source-reduction.md), and the canonical density and MWK remainder in [quantitative-lower.md](quantitative-lower.md). No kernel term, spin row, or direct seed contribution is dropped. The new deductions await independent review.

## Actual threshold mode

Use the notation

$$
D=\kappa a,\qquad C=\beta a,\qquad
I=\Omega_D,\qquad X=\Omega_C\setminus\Omega_D,
\qquad 0<\kappa<\beta,
\tag{1}
$$

and write \(S=I_X+K_D|_{X\times X}\) for the actual positive Schur complement. As in the annulus construction, put

$$
h=S^{-1}\zeta_D|_X,\qquad
\gamma=\langle h,Sh\rangle_X.
\tag{2}
$$

The finite enlargement formula gives, for an input \(x\in X\),

$$
\begin{aligned}
\zeta_C(x)
&=\zeta_D(x)
 -\langle\zeta_D,S^{-1}K_D(\,\cdot\,,x)\rangle_X\\
&=\zeta_D(x)-(S-I_X)h(x)=h(x).
\end{aligned}
\tag{3}
$$

Thus

$$
\boxed{h=\zeta_C|_X.}
\tag{4}
$$

The equality holds for the continuous kernel representatives on each physical row. In particular, for a finite ordinary input measure \(\nu\) in \(\Omega_C\),

$$
t(\mathcal I_C\nu)=\int_{\Omega_C}\zeta_C\,d\nu.
\tag{5}
$$

This retains the threshold of every prescribed atom. It does not treat \(t\) as a bounded functional on the scalar Hilbert space.

The scalar function \(\zeta_C(E,0)\) is real analytic for \(E>0\) and tends to \(-1\) at input \(E\downarrow0\), by the accepted scalar column estimate. It therefore cannot vanish identically on the scalar interval \(D<E<C\). Hence \(h\ne0\) and \(\gamma>0\).

## Unit-origin approximation

For \(L\ge C\), use the actual window \(U_L\) of the threshold-source note, with fixed order \(n=32\). It satisfies \(U_L(0)=1\), is Hankel odd, and obeys the complete finite-seed identity

$$
t(\lambda)+
\int_{\mathrm{positive}}U_L\,d\mathscr C[\lambda]=0.
\tag{6}
$$

For \(y\in L^2(X,d\omega)\), let

$$
\lambda_y=\mathcal I_C(y\,\mathbf1_Xd\omega)
          =\mathcal L(S^{-1}y).
\tag{7}
$$

Its complete band numerator is zero on \(I\) and exactly \(y\) on \(X\). Its threshold and energy are

$$
t(\lambda_y)=\langle h,y\rangle,
\qquad
Q(\lambda_y)=\langle y,S^{-1}y\rangle.
\tag{8}
$$

Its scalar seed is an ordinary finite measure. Equation (6) consequently gives the exact identity

$$
\boxed{
\langle h+U_L|_X,y\rangle
=-\int_{\Omega_C^c}U_L\,R\lambda_y\,d\omega.
}
\tag{9}
$$

For a fixed ratio \(L/C\), the exterior pairing estimate extends to

$$
\left|
\int_{\Omega_C^c}U_L\,R\lambda_y\,d\omega
\right|
\le
\operatorname{poly}(C,L)
e^{-4\pi[L-\sqrt{L(L-C)}]}
\sqrt{\langle y,S^{-1}y\rangle}.
\tag{10}
$$

To see the extension, for \(C\le E\le L\) the exact modified Bessel formula gives

$$
|U_L(E)|
\le\operatorname{poly}(L)
\exp\!\left(4\pi[\sqrt{L(L-E)}-L]\right)
\le\operatorname{poly}(L)
e^{-4\pi[L-\sqrt{L(L-C)}]}.
\tag{11}
$$

The estimate is uniform at the turning point because the Bessel quotient there is entire. On \(L\le E\le2L\), the bound is polynomial times \(e^{-4\pi L}\); above \(2L\), it has the same fixed algebraic decay as in the threshold-source note. Positivity bounds the response norm on each exterior shell by a polynomial in its cutoff times \(\sqrt{Q(\lambda_y)}\). The all-spin reference measure and the convergent shell sum therefore prove (10), including newly opened spin rows.

Taking the dual norm in (9) gives

$$
\boxed{
\|h+U_L|_X\|_S
\le\operatorname{poly}(C,L)
e^{-4\pi[L-\sqrt{L(L-C)}]},
\qquad
\|v\|_S^2=\langle v,Sv\rangle.
}
\tag{12}
$$

At \(L=C\), this is \(\|h+U_C|_X\|_S\le\operatorname{poly}(C)e^{-4\pi C}\). It is an estimate in the actual Schur energy norm. Passing to the Hilbert norm or to a pointwise sign can lose the small Schur eigenvalues; neither conclusion is inferred here.

## Forced small eigenvalue

The minimum-energy anchor
\(\theta_*=\mathcal Lh/\gamma\) is supported in \(\Omega_C\), has zero positive-energy output in \(\Omega_D\), and has threshold one. Its energy is \(Q(\theta_*)=1/\gamma\). The accepted unit-origin lower bound for such an anchor gives, for fixed \(C/D\),

$$
\gamma\le\operatorname{poly}(a)e^{-8\pi D}.
\tag{13}
$$

For fixed \(\ell\ge\beta\), set \(L=\ell a\) and define

$$
F_x(\ell)=\ell-\sqrt{\ell(\ell-x)}
\qquad (0<x\le\ell).
\tag{14}
$$

Equations (12)–(13) and the triangle inequality in the \(S\) norm imply

$$
\|U_{\ell a}|_X\|_S^2
\le
\operatorname{poly}_{\kappa,\beta,\ell}(a)
\exp\!\left[-8\pi a\min\{\kappa,F_\beta(\ell)\}\right].
\tag{15}
$$

There is also a lower bound for its ordinary norm that uses only a scalar unit collar \(D<E<D+1\). On that collar,

$$
\|U_{\ell a}|_X\|^2
\ge
\operatorname{poly}_{\kappa,\ell}(a)^{-1}
\exp[-8\pi aF_\kappa(\ell)].
\tag{16}
$$

Indeed, \(t=\sqrt{1-E/L}\) stays in a compact subinterval of \((0,1)\), and the exact Bessel formula gives

$$
U_L(E)=
\frac{4\pi L}{n+\tfrac12}\,
t^{-1/2}(t^n-t^{-n-1})
e^{4\pi L(t-1)}(1+O(a^{-1})).
\tag{17}
$$

Its prefactor is nonzero and negative there. The scalar measure \(dE/E\) costs only a polynomial factor.

Let \(\alpha_a=\inf\sigma(S)\). The Rayleigh quotient of this actual window restriction therefore gives

$$
\limsup_{a\to\infty}\frac1a\log\alpha_a
\le
-8\pi\left[
\min\{\kappa,F_\beta(\ell)\}-F_\kappa(\ell)
\right].
\tag{18}
$$

The auxiliary window cutoff \(\ell\) can be chosen freely and then fixed before \(a\to\infty\). Optimizing it yields

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\alpha_a
\le-\mathcal A_{\kappa,\beta},
\quad
\mathcal A_{\kappa,\beta}=
\begin{cases}
\displaystyle
\frac{8\pi\kappa\sqrt{(\beta-\kappa)/\kappa}}
     {1+\sqrt{(\beta-\kappa)/\kappa}},
&\kappa<\beta<2\kappa,\\[8pt]
4\pi\kappa,&\beta\ge2\kappa.
\end{cases}
}
\tag{19}
$$

For the optimization, \(F_x(\ell)\) decreases from \(x\) to \(x/2\). If \(\beta\ge2\kappa\), then \(F_\beta(\ell)\ge\kappa\), and the bracket in (18) increases to \(\kappa/2\) as \(\ell\to\infty\). This is an infimum over fixed windows; it does not use a charge-dependent unbounded cutoff ratio. If \(\kappa<\beta<2\kappa\), the maximum occurs at
\(\ell_*=\kappa^2/(2\kappa-\beta)\), where \(F_\beta(\ell_*)=\kappa\). Before that point the bracket increases. After it, the bracket is \(F_\beta-F_\kappa\), whose derivative is negative. Substitution gives (19).

At \((\kappa,\beta)=(.15,.36)\),

$$
\limsup_{a\to\infty}\frac1a\log\alpha_a
\le-4\pi(.15)
=-1.88495559215\ldots.
\tag{20}
$$

Already the unoptimized choice \(L=C\) gives the exponent \(1.63248568810\ldots\). Thus the deterioration is a property of the actual Schur operator, independent of the chosen source. In particular, the generic annulus estimate using \(1/\sqrt{\alpha_a\chi_a}\) cannot have a subexponential coefficient. This does not give an energy lower bound for every particular signed correction: a source can avoid the small-eigenvalue direction.

## Positive cone cost

The actual threshold-free response operator is

$$
T=S-\frac{\zeta_D\otimes\zeta_D}{\gamma},
\qquad Th=0.
\tag{20a}
$$

The [uniform sign estimate](annulus-monotone-cost.md#the-sign-of-the-real-unit-origin-test) gives \(U_C(E)<0\) throughout \(D\le E\le C\) for all sufficiently large \(a\). Every point of \(X\) has \(E\ge D\). Consequently the positive part \(U_+=(U_C|_X)_+\) is supported at \(E>C\), where the exact window bound is polynomial times \(e^{-4\pi C}\). The bounded finite-annulus measure and the polynomial operator bound \(S\le I_X+R_{X,X}\) imply

$$
\|U_+\|_S\le\operatorname{poly}(a)e^{-4\pi C}.
\tag{20b}
$$

Set \(w=(U_C|_X)_-\ge0\), and put \(e=h+U_C|_X\). Then \(w-h=U_+-e\). Equations (12) and (20b), together with the exact minimum formula for \(T\), give

$$
\begin{aligned}
\langle w,Tw\rangle
&=\min_{s\in\mathbb R}\|w-sh\|_S^2\\
&\le\|w-h\|_S^2
\le\operatorname{poly}(a)e^{-8\pi C}.
\end{aligned}
\tag{20c}
$$

The scalar collar used in (16) lies in the negative part of \(U_C\), so it also bounds \(\|w\|^2\) from below. Therefore the actual positive-cone Rayleigh constant obeys

$$
\boxed{
c_a^+:=
\inf_{\substack{w\ge0\\w\ne0}}
\frac{\langle w,Tw\rangle}{\|w\|^2}
\le
\operatorname{poly}(a)
\exp[-8\pi a\sqrt{\beta(\beta-\kappa)}].
}
\tag{20d}
$$

For mixed-sign \(h\), the annulus theorem proves
\(\alpha_a\chi_a\le c_a^+\), where
\(\chi_a=\min(\|h_+\|^2,\|h_-\|^2)/\|h\|^2\).
Hence every permissible cost constant \(c_{\rm pos}=\alpha\chi\) in that theorem satisfies the same upper bound. At the chosen cutoffs its exponent is
\(8\pi\sqrt{\beta(\beta-\kappa)}
=6.91036134612\ldots\).
If \(h\) has one sign, \(c_a^+=0\) because a signed multiple of \(h\) is already in the positive cone.

This tests the actual operator on a concrete nonnegative vector. It is stronger than a small eigenvalue somewhere in the full Hilbert space. The separate monotone-cost note proves the corresponding source-dependent lower bound for an actual everywhere nonnegative annulus response; that conclusion is not inferred merely from a poorly conditioned upper estimate.

## Actual MWK pairing

For the rest of the note fix

$$
\kappa=\frac3{20},\qquad
\beta=\frac9{25},\qquad
g=\kappa a,\qquad C=\beta a.
\tag{21}
$$

Let \(0\le\varepsilon<1\) be fixed. Let \(M_a\) be any positive integer multiplicity with

$$
\limsup_{a\to\infty}\frac1a\log M_a
\le S_\kappa,\qquad S_\kappa=4\pi\sqrt\kappa.
\tag{22}
$$

The target atom, complete old source, and desired floor can be combined into one ordinary band measure:

$$
\nu_{a,\varepsilon,M}
=M_a\delta_{(g,0)}
-\mu^{\rm MWK}|_{\Omega_C}
+\varepsilon\mathbf1_X\mu^{(1)}.
\tag{23}
$$

Here \(\mu^{(1)}=\rho^{(1)}d\omega\) is the positive leading canonical measure. All spin rows and the full MWK remainder are retained.

To evaluate the signed window pairing, for \(0<x<\beta\) put \(E=ax\). Formula (17) implies the window action

$$
f_\beta(x)=4\pi[\sqrt{\beta(\beta-x)}-\beta],
\tag{24}
$$

with a strictly negative leading coefficient. The canonical numerator is exactly

$$
\rho^{(1)}_{a,J}(E)
=2D_a(E+J)D_a(E-J),
\qquad
D_a(u)=
\cosh(2\pi\sqrt{au})
-\cosh(2\pi\sqrt{(a-2)u}).
\tag{25}
$$

For \(E=ax,\ J=aj\), its action is
\(2\pi(\sqrt{x+j}+\sqrt{x-j})\), maximized at \(j=0\). The two null factors remain positive near the central saddle; for example, their leading product at \(j=0\) contains
\((1-e^{-2\pi\sqrt x})^2\). Hence the relevant energy phase is

$$
\Phi_\beta(x)
=4\pi[\sqrt x+\sqrt{\beta(\beta-x)}-\beta].
\tag{26}
$$

It has a unique nondegenerate maximum

$$
x_*=\frac{\beta}{1+\beta},
\qquad
A_\beta=\Phi_\beta(x_*)
=4\pi[\sqrt{\beta(1+\beta)}-\beta].
\tag{27}
$$

A fixed neighborhood of the scalar saddle is inside \(X\), because \(x_*=.26470588\ldots>\kappa\). The negative window coefficient, positive canonical density, and the central spin sum therefore give a negative contribution of size \(\exp[(A_\beta+o(1))a]\). It cannot cancel against another contribution with the same action:

* Away from a fixed neighborhood of \(x_*\), the interior energy phase has a strict loss. The positive microscopic window lobe and the spin-edge regions are included in this estimate.
* On \(\Omega_C\cap\{E\ge C\}\), the shaped-band canonical action is at most \(4\pi\sqrt\beta\,a\), while the window costs \(e^{-4\pi\beta a}\). Its rate is at most \(L_\beta=4\pi(\sqrt\beta-\beta)<A_\beta\).
* The accepted full remainder bound \(|\rho^{\rm MWK}-\rho^{(1)}|\le\operatorname{poly}(a,E)e^{2\pi\sqrt{aE}}\), with its scalar-origin integrability, gives interior rate at most \(4\pi[\sqrt{\beta(\beta+\tfrac14)}-\beta]\). Its \(E\ge C\) part has rate at most \(2\pi\sqrt{2\beta}-4\pi\beta\). Both are strictly below \(A_\beta\).

The scalar origin and physical spin-edge singularities cost no exponential factor: the accepted remainder is integrable there, and the all-spin reference measure on macroscopic slabs is polynomial in \(a\). These estimates prove

$$
\int_{\Omega_C}U_C\,d\mu^{\rm MWK}
=-B_a(1+o(1)),
\qquad
B_a>0,\quad
\frac1a\log B_a\longrightarrow A_\beta.
\tag{28}
$$

The annulus floor retains the same saddle. On the entire inner shaped band \(\Omega_D\), the canonical action is bounded by \(4\pi\min(\sqrt x,\sqrt\kappa)\). Combining with (24), its maximum is \(\Phi_\beta(\kappa)<A_\beta\), because \(\kappa<x_*\). Thus

$$
\int_{\Omega_C}U_C
\left(d\mu^{\rm MWK}
 -\varepsilon\mathbf1_Xd\mu^{(1)}\right)
=-(1-\varepsilon)B_a(1+o(1)).
\tag{29}
$$

The allowed large multiplicity does not remove this sign. Equations (17), (22), and (24) give

$$
\limsup_{a\to\infty}\frac1a
\log|M_aU_C(g)|
\le S_\kappa+f_\beta(\kappa)
=\Phi_\beta(\kappa)<A_\beta.
\tag{30}
$$

Therefore the actual combined source has a favorable signed pairing:

$$
\boxed{
\int_{\Omega_C}U_C\,d\nu_{a,\varepsilon,M}
=(1-\varepsilon)B_a(1+o(1))>0
}
\tag{31}
$$

for all sufficiently large \(a\). This holds for every sequence of integer multiplicities satisfying (22), including those with rate exactly \(S_\kappa\).

The relevant numerical rates are

$$
\begin{aligned}
S_\kappa&=4.86693441116\ldots,\\
f_\beta(\kappa)&=-1.06871274809\ldots,\\
\Phi_\beta(\kappa)&=3.79822166306\ldots,\\
A_\beta&=4.26897488424\ldots,\\
L_\beta&=3.01592894744\ldots.
\end{aligned}
\tag{32}
$$

In particular, the continuum saddle exceeds the allowed atom contribution by \(0.47075322117\ldots\) in the exponent. The fixed floor coefficient \(1-\varepsilon\) does not change that margin.

## Actual threshold budget

Let \(r_0\) be the coherent canonical initializer on \(X\), obtained by imposing \(M_a\delta_{(g,0)}\) on \(I\), canceling the repair's threshold with the complete minimum-energy anchor, and adding six copies of that anchor to restore the MWK threshold \(-6\) to zero. For the desired floor \(f_*=\varepsilon\rho^{(1)}|_X\), its exact null budget is

$$
\mathfrak b_a
=\langle h,r_0-f_*\rangle
=6-t(\mathcal I_C\nu_{a,\varepsilon,M}).
\tag{33}
$$

The threshold-preserving convention of equation (34) in the annulus theorem gives \(-t(\mathcal I_C\nu)\). The canonical normalization contributes the displayed \(6\), because the complete anchor numerator on \(X\) is \(\zeta_D/\gamma\) and \(\langle h,\zeta_D/\gamma\rangle=1\). Folding the floor into (23) avoids any separate approximation of \(\langle h,f_*\rangle\). The fixed additive constant has no effect on the positive exponential rate below.

Write

$$
v_a=P_C^{-1}(R\nu_{a,\varepsilon,M})|_{\Omega_C},
\qquad
\mathcal F_a=\sqrt{Q(v_a)}.
\tag{34}
$$

The actual unit-origin identity and exterior pairing estimate give

$$
\mathfrak b_a
=6+\int_{\Omega_C}U_C\,d\nu_{a,\varepsilon,M}
+O\!\left(
\operatorname{poly}(a)e^{-4\pi\beta a}
\left(\|\nu_{a,\varepsilon,M}\|_{\rm TV}+\mathcal F_a\right)
\right).
\tag{35}
$$

The source variation has rate at most \(4\pi\sqrt\beta\): the old and floor measures lie in the shaped band, and the allowed atom rate \(S_\kappa\) is smaller. Its contribution to the error therefore has rate at most \(L_\beta<A_\beta\).

Consequently, the evaluated source pairing proves the following concrete sufficient condition:

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log\mathcal F_a
<T_\beta:=4\pi\sqrt{\beta(1+\beta)}
\quad\Longrightarrow\quad
\mathfrak b_a>0,\qquad
\frac1a\log\mathfrak b_a\longrightarrow A_\beta.
}
\tag{36}
$$

At the chosen cutoffs,

$$
T_\beta=8.79286830541\ldots,
\qquad
4\pi\sqrt\beta=7.53982236861\ldots.
\tag{37}
$$

Thus an inverse rate at or below the canonical reserve cap would already settle the threshold budget, with a strict exponent margin \(1.25304593679\ldots\). This \(\mathcal F_a\) belongs to the source (23); it is not the previously studied rationally compensated source, so its rate is not borrowed from that source.

If the actual \(h\) is nonnegative on \(X\), (36) establishes the one-sign feasibility inequality of the annulus theorem. If \(h\) is nonpositive, the same positive budget violates that inequality. If \(h\) has both signs, finite-annulus feasibility is automatic, but the energy and remote reserve estimates are still required.

The strict inequality in (36) remains unproved. Applying the accepted directional bound to the whole source and then optimizing the actual canonical action gives the endpoint
\[
\max_{0\le x\le\beta}
\left[4\pi\sqrt x+4\pi\sqrt{\beta(\beta-x)}\right]
=T_\beta.
\]
The freely chosen propagation coefficient \(q>4\pi\) can approach this exponent, but cannot make it smaller. At that endpoint the inverse remainder in (35) can have the same exponential rate as the favorable source term, so the sign cannot be concluded from exponent estimates alone.

The new conditioning results (19), (20d), and the signed source calculation (31) are unconditional deductions from the accepted inputs. The threshold sign (36), actual sign balance of \(h\), and a useful annulus completion energy remain separate unresolved tasks.
