# Delaying the negative eta response to a prescribed shaped radius

The early negative spin-one packets of the original eta family can be removed by changing its holomorphic input. A finite polynomial in the modular invariant \(j\) cancels its first Fourier coefficients. A higher-power compact window makes the remaining leading scalar response positive on a macroscopic interval. Subtracting a narrower boost of the same modular function cancels the mean, with a bounded coefficient and without introducing a response below the chosen donor radius.

The resulting ordinary signed measure has gap \(g\), zero threshold, zero modular mean, and
\[
\operatorname{supp}\mathscr T^-\subseteq
\{(E,J):\mathfrak r(E,J)\ge b\},
\qquad
\mathfrak r(E,J)=\frac{E+\sqrt{E^2-J^2}}2.
\tag{1}
\]
Below \(b\), its only nonzero row is scalar and is strictly positive on \((g,b)\).

At the current scales, one can take
\[
g/A\longrightarrow.15,
\qquad b/A\longrightarrow.175>.1725,
\qquad T=1/4.
\tag{2}
\]
This places every negative response inside the shaped-radius region targeted by the existing reservoir analysis. The complete normalized response is bounded by \(\exp[O(A)+O(\sqrt{AE})]\); the construction has no \(A\log A\) loss. Its constants are not yet small enough to establish payment by that reservoir. No positive canonical initializer or improved gap slope is claimed.

The [entry](../ENTRY.md) was read in full. The ordinary-measure Lorentz construction is accepted from [eta packet correction](eta-packet-correction.md). The [Jacobi packet budget](jacobi-packet-budget.md) proves the exact window estimate and the early-packet obstruction which this modification addresses. The `charge_difference` helper supplied the polynomial coefficient construction and the same-form mean cancellation; the shaped-radius condition was supplied by the parent and is derived below. The positive-prefix and exponential-cost bounds complete the mechanism. Only this new note is written.

## Cancel a finite Fourier prefix

Choose integers \(m\ge1\), \(L\ge0\), and put
\[
N=2m+1,
\qquad e_0=N/12,
\qquad d=m+12L.
\tag{3}
\]
Write
\[
V(q)=\prod_{n\ge1}(1-q^n),
\qquad U(q)=E_4(q)^3,
\qquad z(q)=\frac{qV(q)^{24}}{U(q)}=\frac1{j(q)}.
\tag{4}
\]
Since \(z(q)=q+O(q^2)\), it has an analytic local inverse \(q(z)\). Define
\[
b_r=[z^r]
V(q(z))^{-N}U(q(z))^{-L},
\qquad
P_L(X)=\sum_{r=0}^Lb_rX^{L-r}.
\tag{5}
\]
Then
\[
f_{N,L}(\tau)
=\eta(\tau)^{N+24L}P_L(j(\tau))
=\eta(\tau)^N
\sum_{r=0}^Lb_rE_4(\tau)^{3(L-r)}\Delta(\tau)^r
\tag{6}
\]
is holomorphic on the upper half-plane and at the cusp. The second expression makes the absence of interior poles explicit. Its weight is
\[
N/2+12L=d+\tfrac12.
\]
The multiplier of \(\eta^N\) has unit modulus. Consequently
\[
F_{N,L}(\tau)=y^{d+1/2}|f_{N,L}(\tau)|^2
\tag{7}
\]
is modular invariant and decays exponentially at the cusp.

By construction,
\[
f_{N,L}(\tau)
=q^{N/24}\sum_{n\ge0}a_nq^n,
\qquad
a_0=1,
\qquad a_1=\cdots=a_L=0.
\tag{8}
\]
Indeed, after division by \(q^{N/24}\), the expression in (6) is
\(V^NU^L\sum_{r=0}^Lb_rz^r\), which equals \(1+O(z^{L+1})=1+O(q^{L+1})\). The coefficients are real.

Lagrange inversion also gives a finite explicit formula, for \(r\ge1\):
\[
b_r=\frac1r[q^{r-1}]
\left(V(q)^{-N}U(q)^{-L}\right)'
\left(\frac{U(q)}{V(q)^{24}}\right)^r.
\tag{9}
\]
No existence assumption about an extremal modular form is used.

The reduced thermal spectrum of (7) is the order-\(d\) distribution
\[
(2\pi)^{-d}\sum_{n,l\ge0}a_na_l
\delta^{(d)}_{(e_0+n+l,n-l)}.
\tag{10}
\]
Every input has \(e-|J|\ge e_0\). Apart from the leading scalar input \((e_0,0)\), at least one of \(n,l\) is at least \(L+1\).

## A positive scalar prefix from a wide Jacobi window

Use the even probability window
\[
w_{d,M,T}(t)=c_{M,T}(1-t^2/T^2)_+^M,
\qquad M=4d+2,
\qquad 0<T\le1/4.
\tag{11}
\]
Let \(\rho_T\) denote its Lorentz smoothing of (10). It is an ordinary signed spectral measure by the same finite-order kernel argument as in the preceding construction: \(M>d+1\), input energies stay a positive distance from their physical edges, and the output reference measure contains the integrable folds. It is homogeneous modular, has zero threshold, and has gap at least
\[
g=e^{-2T}e_0.
\tag{12}
\]

We need a positive scalar interval of fixed relative width, rather than just the narrow first lobe used previously. Put \(\alpha=M-d\). The zeros of \(P_d^{(\alpha,\alpha)}\) lie in \([-r_d,r_d]\), where
\[
r_d^2\le
\frac{d(d+2\alpha)}{(d+\alpha)^2-1/4}.
\tag{13}
\]
Here is a short matrix proof. The orthonormal Jacobi recurrence has off-diagonal entries
\[
A_n=
\sqrt{\frac{n(n+2\alpha)}
{(2n+2\alpha-1)(2n+2\alpha+1)}}.
\]
They increase with \(n\) when \(\alpha>1/2\). The zeros are the eigenvalues of its \(d\)-dimensional truncation, whose norm is at most \(2\max_{n<d}A_n\le2A_d\). This proves (13). The displayed recurrence follows directly by comparing leading coefficients and squared norms in Rodrigues' formula.

For \(M=4d+2\), \(\alpha=3d+2\), and (13) gives the uniform bound
\[
r_d\le r_*:=\frac{\sqrt7}{4}<1.
\tag{14}
\]
Rodrigues' formula therefore makes \(w^{(d)}(t)\) strictly positive for
\[
-T<t<-Tr_*.
\tag{15}
\]
All lower derivatives are also positive there: they vanish at \(-T\) and are successive integrals of the positive higher derivative on this interval.

For the leading scalar input, put \(u=\tfrac12\log(E/e_0)\). Its exact ordinary density is
\[
\frac{(4\pi e_0)^{-d}}{2E}
\prod_{r=0}^{d-1}(\partial_u+2r)w_{d,M,T}(u).
\tag{16}
\]
Every coefficient in the differential product is nonnegative. Thus (15) proves strict scalar positivity throughout
\[
g<E<g\exp[2T(1-r_*)].
\tag{17}
\]
This conclusion uses the complete derivative expression, not only its highest-order term.

## Put every nonleading input beyond the donor radius

For a physical point, the shaped radius is \(\mathfrak r\) in (1). If \(j>0\), write \(E=j\cosh u\); then
\[
\mathfrak r(E,J)=\frac j2e^{|u|}.
\]
A Lorentz boost changes \(u\) to \(u\pm2t\), so
\[
\mathfrak r(E_t,J)
\ge e^{-2|t|}\mathfrak r(E,J).
\tag{18}
\]
For a scalar input this is the ordinary energy-scaling inequality.

The shaped radius of an input in (10) is
\[
\mathfrak r_{m in}(n,l)=
\frac{e_0+n+l+
\sqrt{e_0^2+2e_0(n+l)+4nl}}2.
\tag{19}
\]
It increases in each nonnegative index. Thus the smallest nonleading value is attained at \((n,l)=(L+1,0)\) or its reflection:
\[
\mathfrak r_{m first}=
\frac{e_0+L+1+\sqrt{e_0(e_0+2L+2)}}2.
\tag{20}
\]
By (18), all nonleading contributions to \(\rho_T\) lie in shaped radius at least \(b\) provided
\[
\boxed{L+1\ge2e^{2T}(b-\sqrt{bg}).}
\tag{21}
\]
To derive this equivalence, set \(G=e_0=e^{2T}g\), \(B=e^{2T}b\), and \(q=L+1\). Solving \((G+q+\sqrt{G(G+2q)})/2=B\) gives \(q=2(B-\sqrt{BG})\). This is slightly stronger than the corresponding ordinary-energy condition.

Differentiating the input distribution does not enlarge the closed output support. Therefore (21) applies to the full signed response, including all of its derivatives and spin edges.

Assume now
\[
g<b<g\exp[2T(1-r_*)].
\tag{22}
\]
Equations (17) and (21) imply that the entire restriction of \(\rho_T\) to \(\mathfrak r<b\) is scalar, is zero below \(g\), and is strictly positive on \((g,b)\).

## Cancel the mean without disturbing the protected region

Use the same modular function (7), the same derivative order and window power, but a narrower boost width
\[
T'=T-\frac12\log(b/g)>0.
\tag{23}
\]
Call the resulting measure \(\rho_{T'}\). Every input of (10), including the leading one, has shaped radius at least \(e_0\), so
\[
\operatorname{supp}\rho_{T'}
\subseteq\{\mathfrak r\ge e^{-2T'}e_0=b\}.
\tag{24}
\]
Its threshold is again zero.

Let
\[
v(T)=\int w_{d,M,T}(t)\cosh t\,dt.
\]
The modular integral of a smoothed function is \(v(T)\int_{\mathcal F}F_{N,L}\,d\mu\), by the integrated boost equation. Rescaling the probability window shows that \(v(T)\) increases with \(T\). Hence
\[
1\le\lambda:=\frac{v(T)}{v(T')}\le\cosh T.
\tag{25}
\]
Define
\[
\mathscr T=\rho_T-\lambda\rho_{T'}.
\tag{26}
\]
This is an ordinary homogeneous modular measure with zero modular mean and zero threshold. Equations (22)–(24) prove exactly
\[
\mathscr T|_{\mathfrak r<b}
=\mathbf1_{g<E<b}\,p(E)\,dE
\quad\hbox{in the scalar row},
\qquad p(E)>0.
\tag{27}
\]
In particular, every negative scalar or angular response lies in \(\mathfrak r\ge b\), as asserted in (1).

For the useful scales (2), choose \(L\) to satisfy (21), with only integer rounding slack. Then
\[
\begin{aligned}
L/A&\longrightarrow
2e^{1/2}(.175-\sqrt{.175\cdot.15})
=.042805692777\ldots,\\
T'&=.172924660086\ldots,\\
g\exp[2T(1-r_*)]/A
&\longrightarrow.177667953816\ldots>.175,\\
d/A&\longrightarrow1.997517456956\ldots.
\end{aligned}
\tag{28}
\]
Thus the parameters meet the strict positive-prefix condition and move the full negative response beyond shaped radius \(.175A\).

## Exponential, rather than superexponential, normalization cost

The finite polynomial construction has an exponential coefficient bound. Choose a fixed small complex disk on which \(q(z)\), \(V(q(z))\), and \(U(q(z))\) are analytic, with the latter two nonzero. Cauchy's estimate in (5) gives
\[
\max_{0\le r\le L}|b_r|
\le\exp[C(N+L)].
\tag{29}
\]
The disk is fixed independently of \(N,L\); its radius contributes only a constant times \(L\) to the exponent.

The exact positive majorant for (8) is
\[
\sum_{n\ge0}|a_n|q^n
\le\sum_{r=0}^L|b_r|q^r
V_+(q)^{N+24r}U(q)^{L-r},
\qquad
V_+(q)=\prod_{n\ge1}(1+q^n).
\tag{30}
\]
For \(q=e^{-t}\), \(\log V_+(q)\le\pi^2/(12t)\). Also \(\log U(e^{-t})\le C_U/t\) for an absolute finite constant \(C_U\). An elementary proof of the latter uses \(\sigma_3(n)\le\zeta(3)n^3\) in the positive Fourier expansion of \(E_4\): \(E_4(e^{-t})=O(t^{-4})\) as \(t\downarrow0\), while its excess over one decays exponentially as \(t\to\infty\). Hence \(t\log U(e^{-t})\) is bounded on \((0,\infty)\).

It follows that the cumulative absolute input coefficients have a bound
\[
\sum_{n+l\le K}|a_na_l|
\le\exp[C(N+L)+C\sqrt{(N+L)K}].
\tag{31}
\]
When \(N,L,d,M\) are proportional to \(A\), the complete input-derivative kernel estimate (9) of [the Jacobi budget](jacobi-packet-budget.md) costs \(\exp[O(A)]\): the factorial \(d!\) is divided by \(e_0^d\), and \(d/e_0\) stays bounded. Both fixed widths \(T,T'>0\) are permitted. Thus
\[
\left|\frac{d\mathscr T_J}{d\omega_J}(E)\right|
\le\exp[C A+C\sqrt{AE}],
\tag{32}
\]
uniformly on the physical cone, for constants depending on the fixed scaled parameters. This also proves absolute thermal convergence and includes every spin edge.

Normalize on any fixed scaled interval \(I_A=[u_1A,u_2A]\) strictly inside \((g,b)\), and put \(q_A=\mathscr T_0(I_A)>0\). There is an exponential lower bound
\[
q_A\ge e^{-C A}.
\tag{33}
\]
To see this directly, the corresponding \(x=u/T\) values lie in a fixed compact subinterval of \((-1,-r_*)\). The Jacobi leading coefficient is \(2^{-d}\binom{2M}{d}\); every zero stays in \([-r_*,r_*]\). Hence its absolute value on that interval is bounded below by \(2^{-d}\epsilon^d\) for some fixed \(\epsilon>0\). Rodrigues' formula then gives a lower bound of the form
\[
w^{(d)}(u)\ge
c_{M,T}d!T^{-d}\epsilon^d c_0^{M-d},
\qquad c_0>0.
\]
Insert this in (16), use positivity of all lower derivative terms, and apply \(d!\ge(d/e)^d\). Since \(d/e_0\) is bounded above and below, the resulting loss is exponential in \(A\), proving (33).

Thus \(\mathscr T/q_A\) has unit positive scalar mass on \(I_A\), the full signed support property (1), and a complete bound of the form (32). On compact scaled subintervals of \((g,b)\), its scalar density also has a lower bound \(e^{-CA}\), after changing \(C\). A prescribed scalar deficit with bounded ordinary density supported there can therefore be dominated by a finite explicit multiple of this positive profile. No negative compensation is introduced below the donor radius.

The constants in (29)–(33) have not been optimized into a numerical action below the actual reservoir capacity. In particular, these exponential bounds alone do not pay the deficit rate \(5.219205700775\ldots A\). The construction resolves the location and sign problem exposed by the original packet; estimating its normalized full response sharply enough to spend the available reservoir is the remaining task.
