# Exact Jacobi cost and the near-gap packet budget

The mean-zero eta packet in [the explicit construction](eta-packet-correction.md) has a much smaller complete response than its first estimate showed. The exact Jacobi derivative formula and cancellation of the packet normalization replace the exponential base \(48eT\,e^{1/T}\) by
\[
\boxed{[4(1+T)]^m.}
\tag{1}
\]
At the same \(T=1/4\), the new exponent coefficient is \(15.921087120608\ldots\), and the full canonical exponential comparison has a positive margin \(0.260311841691\ldots A\) at \(g_m/A\to.15\). The gain comes from the exact high-order window structure, without changing the packet.

There is also an exact empty collar along low spin edges. At \((\kappa,T)=(.15,.25)\), every packet contribution in \(E\le.36A\) satisfies \(E-|J|\ge(.069946411670+o(1))A\). On that band the comparison uses a genuinely positive canonical bulk density. At \(T=.1\), the complete response also has positive margin against the weaker exponential rate of the accepted positive edge tail.

The packet nevertheless cannot be amplified indiscriminately. Its first nonzero eta coefficient forces a negative packet in each of the \(J=\pm1\) rows at \(E=g_m+e^{-2T}+O(m^{-1})\), with mass at least \((2m+1)e^{-6}/4\) after the scalar packet is normalized to mass one. Thus amplification at the current deficit upper-envelope rate \(5.219205700775\ldots A\) would exceed a canonical-order reserve in that nearby interval, whose rate is \(4.866934411168\ldots A\). The improved unit estimate does not complete the deficit repair.

The [entry](../ENTRY.md) was read in full. The construction, ordinary-measure realization, modularity, threshold cancellation, and mean cancellation are accepted from [eta packet correction](eta-packet-correction.md). The `charge_difference` helper supplied the exact Jacobi estimate and edge collar. The normalization cancellation, weaker-tail comparison, amplification budget, and forced negative angular packet are developed below. Only this new note is written.

## Fixed construction

Keep the notation
\[
N=2m+1,\quad e_0=N/12,\quad M=m+2,\quad
w_m(t)=c_m(1-t^2/T^2)_+^M,\quad 0<T\le1/4.
\tag{2}
\]
Let \(\rho_m\) be the compact Lorentz smoothing of the spectral distribution of \((\sqrt y|\eta|^2)^N\). Its full gap is at least
\[
g_m=e^{-2T}e_0.
\tag{3}
\]
For
\[
a_m=\frac{T}{64mM},\qquad
I_m=[e_0e^{-2T+2a_m},e_0e^{-2T+4a_m}],
\tag{4}
\]
write \(q_m=\rho_{m,0}(I_m)>0\). The mean-zero unit packet is
\[
\mathscr K_m=
\frac{\rho_m-\lambda_m\rho_{m+1}}{q_m},
\qquad
\lambda_m=
\frac{\int_{\mathcal F}H_m\,d\mu}
{\int_{\mathcal F}H_{m+1}\,d\mu}.
\tag{5}
\]
Here \(H_m\) is the modular function of \(\rho_m\). The accepted construction proves that \(\lambda_m\) is positive and uniformly bounded for \(T\le1/4\), that \(\mathscr K_m\) has zero modular mean and zero threshold, and that its scalar restriction to \(I_m\) is positive with mass one. No alteration of these exact data is made here.

## Exact window derivative

For \(0\le k\le m\), Rodrigues' formula gives
\[
\frac{d^k}{dx^k}(1-x^2)^M
=(-1)^k2^kk!(1-x^2)^{M-k}
P_k^{(M-k,M-k)}(x).
\tag{6}
\]
For \(\alpha=M-k\ge2\),
\[
|P_k^{(\alpha,\alpha)}(x)|
\le P_k^{(\alpha,\alpha)}(1)=\binom{M}{k}
\qquad(-1\le x\le1).
\tag{7}
\]
One direct justification is the normalized probability-integral representation of the Jacobi polynomial: its integrand is
\((x+i\sqrt{1-x^2}\,t)^k\), whose modulus is at most one for \(|x|,|t|\le1\), against the positive weight proportional to \((1-t^2)^{\alpha-1/2}\). This is [DLMF equation 18.10.4](https://dlmf.nist.gov/18.10.E4).

Equations (6)–(7) therefore imply
\[
\boxed{\displaystyle
\|w_m^{(k)}\|_\infty
\le c_m(2/T)^k\frac{M!}{(M-k)!}.}
\tag{8}
\]
The zero extension causes no boundary term, since \(M=m+2\).

For an input energy \(e\) in spin \(j=|J|\), put \(d=e-j\). The accepted complex rapidity estimate on the disk of radius \(d/2\) bounds the sum of absolute Taylor coefficients of its displacement, evaluated at radius \(d/4\), by \(1/2\). Applying the finite composition formula with (8) now gives a binomial sum:
\[
\sum_{k=0}^m\frac{\|w_m^{(k)}\|_\infty}{k!}
\left(\frac12\right)^k
\le c_m\sum_{k=0}^m\binom{M}{k}T^{-k}
\le c_m(1+1/T)^M.
\]
Consequently the complete averaged kernel obeys
\[
\boxed{\displaystyle
(2\pi)^{-m}|\partial_e^mK_{w_m}(E,e;J)|
\le c_m m!\left(\frac2{\pi d}\right)^m
(1+1/T)^M.}
\tag{9}
\]
This remains uniform at an output fold: the reference \(d\omega_J\) absorbs its integrable edge singularity. The input distance satisfies \(d\ge e_0\). Unlike the previous estimate, (9) contains neither \(4^M\) nor \(e^{M/T}\).

## Normalize before estimating factorials

On the scalar packet, write \(u=-T+s\), \(a_m\le s\le2a_m\). The accepted endpoint calculation retains at least half of the leading derivative of
\[
w_m(-T+s)=c_mT^{-2M}s^M(2T-s)^M.
\]
There is no need to replace its second factor by \(T^M\). Bernoulli's inequality gives
\[
(2T-s)^M
=(2T)^M(1-s/(2T))^M
\ge\frac{63}{64}(2T)^M.
\tag{10}
\]
Using \(\int_{a_m}^{2a_m}s^2ds=7a_m^3/3\) in the same positive-packet integral proves
\[
\boxed{\displaystyle
q_m\ge Q_0c_mT\,
\frac{M!}{m^3M^3}
(2\pi e_0T)^{-m},
\qquad Q_0=\frac{147}{64^4}.}
\tag{11}
\]
In particular, using \(c_mT\ge1/2\) recovers an entirely numerical lower constant.

Divide (9), with \(d=e_0\), by (11) before replacing either factorial by a power. The input energy cancels exactly, as does most of the factorial:
\[
\frac{c_mm![2/(\pi e_0)]^m(1+1/T)^M}{q_m}
\le
\frac1{Q_0}
\frac{m^3M^3}{(m+1)(m+2)}
\frac{(1+T)^2}{T^3}
[4(1+T)]^m.
\tag{12}
\]
The adjacent-power term in (5) obeys the same exponential bound. Indeed \(e_0'=e_0+1/6\), the additional factor \((e_0/e_0')^m\) is at most one, and
\[
\frac{c_{m+1}}{c_m}
=\frac{M+3/2}{M+1}
\]
is bounded. Its remaining factor is at most a constant times \((m+1)^4T^{-4}\).

Keeping the exact eta coefficient majorant and spectral onset from the preceding note gives the complete, uniform estimate
\[
\boxed{\displaystyle
\left|\frac{d\mathscr K_{m,J}}{d\omega_J}(E)\right|
\le C(m+1)^4T^{-4}[4(1+T)]^m
\exp\left[
2\sqrt2\pi e^{2T}
\sqrt{g_{m+1}(E-g_m)}
\right].}
\tag{13}
\]
The constant is uniform for \(0<T\le1/4\); it may include the fixed mean ratio bound. In particular, polynomially shrinking \(T\) is permitted without adding a new exponential cost. The estimate concerns the entire signed measure, including every spin edge.

## Useful proportional scale

Define
\[
C_T^{\rm J}=6e^{2T}\log[4(1+T)].
\tag{14}
\]
For fixed \(T\), \(g_m/A\to\kappa\), and any fixed polynomial factor in the reference, (13) gives the uniform exponential margin
\[
\Delta_T^{\rm bulk}(\kappa)
=2\sqrt2\pi\sqrt\kappa\sqrt{1-e^{4T}\kappa}
-C_T^{\rm J}\kappa
\tag{15}
\]
against \(\exp[2\pi\sqrt A(\sqrt{E+J}+\sqrt{E-J})]\). Its positivity interval is
\[
\kappa<
\frac{8\pi^2}{(C_T^{\rm J})^2+8\pi^2e^{4T}}.
\tag{16}
\]
At the unchanged \(T=1/4\),
\[
C_T^{\rm J}=15.921087120608\ldots,
\qquad
\kappa_{\rm bulk}=0.168672281619\ldots,
\qquad
\Delta_{1/4}^{\rm bulk}(.15)=0.260311841691\ldots.
\tag{17}
\]
The exponential comparison is worst at
\[
E/A=\frac{.15}{1-e\cdot.15}
=0.253268118731\ldots,
\tag{18}
\]
which lies in the scalar reservoir region already used in the annulus analysis.

There is also a useful comparison with the weaker numerator reference \(\exp(2\pi\sqrt{AE})\), independent of spin. The same exact minimization gives
\[
\Delta_T^{\rm edge}(\kappa)
=2\pi\sqrt\kappa\sqrt{1-2e^{4T}\kappa}
-C_T^{\rm J}\kappa,
\tag{19}
\]
positive when
\[
\kappa<
\frac{4\pi^2}{(C_T^{\rm J})^2+8\pi^2e^{4T}}.
\tag{20}
\]
For \(T=.1\),
\[
C_{.1}^{\rm J}=10.857815236725\ldots,
\qquad
\kappa_{\rm edge}=0.167507204312\ldots,
\qquad
\Delta_{.1}^{\rm edge}(.15)=0.180054645895\ldots.
\tag{21}
\]
The accepted [gap-preserving smoothing, equation (19)](gap-preserving-smoothing.md) supplies an actual positive numerator with this exponential rate after a finite onset. Equations (19)–(21) control the packet relative to that rate on the region where the reserve is available. They do not estimate its onset or its prefactor uniformly in charge.

## Exact avoidance of low spin edges

Every input in \(\rho_m\) has \(e-j\ge e_0\). Minimizing its boosted energy over those inputs and \(|t|\le T\) proves
\[
\mathscr K_{m,J}(E)=0
\quad\hbox{for }j<E<E_{\rm edge,m}(j),
\tag{22}
\]
where
\[
E_{\rm edge,m}(j)=
j\cosh\left(
\max\{0,\operatorname{arcosh}(1+e_0/j)-2T\}
\right).
\tag{23}
\]
The adjacent-power term has a larger input distance and obeys the same empty collar. If
\[
j<j_{\rm fold,m}:=\frac{e_0}{\cosh2T-1},
\]
then
\[
E_{\rm edge,m}(j)
=(j+e_0)\cosh2T
-\sqrt{e_0(2j+e_0)}\sinh2T>j.
\tag{24}
\]
Only above \(j_{\rm fold,m}\) can the response reach a physical edge.

For \(g_m/A\to\kappa\), put \(u=e^{2T}\kappa\). On a finite band \(E\le bA\), with \(b<u/(\cosh2T-1)\), (24) gives
\[
E-|J|\ge[\delta_T(\kappa,b)+o(1)]A,
\]
where
\[
\delta_T(\kappa,b)=
(b+u)\cosh2T
-\sqrt{u(2b+u)}\sinh2T-b>0.
\tag{25}
\]
The right side follows because the collar width in (24) decreases with \(j\) below the fold onset.

At \((\kappa,b,T)=(.15,.36,.25)\),
\[
j_{\rm fold,m}/A\to1.937757651471\ldots,
\qquad
\delta_T(\kappa,b)=.069946411670\ldots.
\tag{26}
\]
Thus every nonzero-spin contribution in that initialization band lies strictly inside the bulk. There, the exact canonical null factors are bounded away from zero on the scaled compact region, and its leading density has the exponential reference used in (15). The accepted vacuum remainder has a strictly smaller rate. This statement concerns the actual canonical bulk density; it does not assert positivity of a separately repaired candidate on the entire band.

## Amplification budget

If an available positive reserve has the full reference of (15), with a prefactor \(r_A\) satisfying \(\log r_A=o(A)\), the complete bound (13) pays an amplification
\[
t_A=e^{sA+o(A)}
\quad\hbox{when }s<\Delta_T^{\rm bulk}(\kappa).
\tag{27}
\]
The analogous sufficient inequality on an available weaker edge reserve is \(s<\Delta_T^{\rm edge}(\kappa)\). These are sufficient budgets for the whole signed response, not just the positive scalar packet.

At \(\kappa=.15\), the current scalar deficit upper-envelope rate is
\[
s_{\rm init}=4\pi\sqrt{.15(1+.15)}
=5.219205700775\ldots.
\tag{28}
\]
It is much larger than the margin in (17). Therefore the new global upper bound does not pay a packet enlarged to that upper-envelope mass. A position-dependent estimate is necessary before that use could be justified.

For the present fixed family, there is also an actual obstruction in the nearby spinning rows, established next.

## A forced negative packet at spin one

The first two holomorphic eta coefficients are
\[
a_0^{(N)}=1,\qquad a_1^{(N)}=-N.
\tag{29}
\]
In spin \(J=1\), the first input is consequently \((e_1,1)\), with \(e_1=e_0+1\) and coefficient \(-N\). The next input in that row has energy \(e_0+3\).

Let \(u_1=\operatorname{arcosh}e_1\), and define the output interval
\[
I_{m,1}:=
\left\{
E=\cosh(u_1-2T+2s):a_m\le s\le2a_m
\right\}.
\tag{30}
\]
For all sufficiently large \(m\), only that first input contributes on this interval. The second branch of the boost kernel is outside the window. The \(J=1\) row of \(\rho_{m+1}\) also vanishes there, because its first input energy is larger by \(1/6\), whereas the width of (30) is \(O_T(m^{-1})\).

The sign of the entire derivative is controlled, not just its top term. For \(e>1\),
\[
u'(e)=(e-1)^{-1/2}(e+1)^{-1/2}
\]
has alternating derivatives. Hence the derivatives of
\(t(e)=(r-u(e))/2\) have sign \((-1)^k\). On (30), \(t(e_1)=-T+s\), and every derivative \(w_m^{(k)}\), \(0\le k\le m\), is positive by the accepted endpoint calculation. The composition formula therefore proves
\[
(-1)^m\partial_e^m w_m(t(e))\big|_{e=e_1}>0,
\]
and bounds it below by its top term,
\[
(-1)^m\partial_e^m w_m(t(e))\big|_{e=e_1}
\ge
\left(\frac1{2\sqrt{e_1^2-1}}\right)^m
w_m^{(m)}(-T+s).
\tag{31}
\]
Thus the full \(J=1\) row of \(\mathscr K_m\) is strictly negative on (30).

To compare its mass with the scalar normalization, set
\(P_m(D)=\prod_{r=0}^{m-1}(D+2r)\). On the packet interval, the leading-term comparison in the scalar proof gives
\[
\frac{w_m^{(m-r)}(-T+s)}{w_m^{(m)}(-T+s)}
\le\frac{6s^r}{(r+2)!}.
\]
The coefficient of \(D^{m-r}\) in \(P_m\) is at most \(m^{2r}/r!\). Since \(m^2s\le T/32\),
\[
P_m(D)w_m(-T+s)
\le3e^{T/32}w_m^{(m)}(-T+s)
<4w_m^{(m)}(-T+s).
\tag{32}
\]
Use \(d\omega_1=dr=2ds\) in (31), and compare with the exact scalar mass formula. Equations (31)–(32) imply
\[
\begin{aligned}
\mathscr K_{m,1}^-(I_{m,1})
&\ge\frac N4
\left(\frac{e_0}{\sqrt{(e_0+1)^2-1}}\right)^m\\
&=\frac N4(1+2/e_0)^{-m/2}
\ge\boxed{\frac N4e^{-6}}.
\end{aligned}
\tag{33}
\]
The same bound holds in spin \(J=-1\). The interval lies at
\[
E=g_m+e^{-2T}+O_T(m^{-1})
\tag{34}
\]
and has width \(O_T(m^{-1})\). The negative packet is therefore only a bounded energy distance above the positive scalar packet. It is unaffected by the adjacent-power mean subtraction.

## Consequence for a canonical-order nearby reservoir

Suppose the existing positive measure in either spin-one interval (30) has mass at most
\[
\exp[(4\pi\sqrt\kappa+o(1))A],
\qquad g_m/A\to\kappa.
\tag{35}
\]
This is the canonical-order upper rate at fixed spin and \(E=\kappa A+O(1)\); the shrinking interval only changes polynomial factors. Positivity of \(\mu_A+t_A\mathscr K_m\), together with (33), then requires
\[
\limsup_{A\to\infty}A^{-1}\log t_A
\le4\pi\sqrt\kappa.
\tag{36}
\]
At \(\kappa=.15\),
\[
4\pi\sqrt\kappa=4.866934411168\ldots,
\qquad
s_{\rm init}-4\pi\sqrt\kappa
=.352271289607\ldots.
\tag{37}
\]
Thus the present packet cannot be amplified at the full upper-envelope rate (28) while paying its nearby negative spin-one mass from a canonical-order reservoir. This is an actual sign and location statement, independent of the global upper estimate. It does not prove that the original deficit attains its upper-envelope rate.

The scalar canonical entropy reaches (28) only at scaled energy \(.1725\). Moving compensation to that region requires changing the low eta coefficients or the packet family itself: the current adjacent-power mean cancellation leaves the negative packets (33) near \(.15A\). The companion [delayed eta response](delayed-eta-response.md) supplies such a modified family and places every negative contribution beyond shaped radius \(.175A\). Its fully normalized reservoir cost remains unestimated at the required precision.
