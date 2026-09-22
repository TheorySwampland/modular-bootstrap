# A controlled growing spin obstruction

Date: 2026-09-23. This note extends the [finite-spin energy theorem](finite-spin-energy.md) to a slowly growing number of output spin rows. It gives an explicit sufficient growth range, with uniform window, differential-operator, signed-source, and exterior-energy estimates. It does not insert a growing order into a fixed-order asymptotic formula.

The range established here is conservative. In particular, this proof does not establish the obstruction for every \(M=o(\sqrt a)\), or for every \(M=o(a/\log a)\). The limitation of the estimates is not a spectral impossibility statement.

## Statement

Keep the canonical compression, source, measure, and geometry of the finite-spin theorem. Thus

\[
0<\kappa<\frac\gamma{1+\gamma},\qquad
0<\gamma<1,\qquad \kappa<\beta<\gamma,
\qquad B=\beta a,\quad C=\gamma a,
\]

\[
\tau=1-\kappa/\gamma,\qquad
y_*=\tau^{-1/2},\qquad
z=\frac1{\sqrt\kappa\,y_*}-1,\qquad
\frac14\le z\le4.
\tag{1}
\]

Let \(M=M(a)\ge0\) be an integer. At each a, the output is supported in the shell \(\Omega_C\setminus\Omega_B\) and the rows

\[
\Sigma_a=\{0,\pm j_1(a),\ldots,\pm j_{M(a)}(a)\},
\qquad
j_l(a)\in\mathbb Z_{>0}.
\]

Write

\[
d=2M+1,\qquad
\Lambda_d=d^2\log(d+2),\qquad
j_{\max}=\max(\{0\}\cup\{j_l:1\le l\le M\}).
\tag{2}
\]

Fix \(0<\epsilon<1/2\), and assume

\[
\boxed{\Lambda_d=o(\log a),\qquad
j_{\max}\le a^{1/2-\epsilon}\quad\text{for all sufficiently large }a.}
\tag{3}
\]

In particular, \(M=o(\sqrt{\log a/\log\log a})\) is a sufficient row-count condition. Repetitions or padding of the row labels are harmless. For any real Hilbert numerator \(r_a\) with the indicated support, put

\[
n_a=-\mathbf1_{0<E\le\kappa a}q_a^{\rm vac},\qquad
Q_a=\langle n_a+r_a,P_C^{-1}(n_a+r_a)\rangle,
\qquad
M_\gamma=\sqrt\kappa+\sqrt{\gamma(\gamma-\kappa)}.
\tag{4}
\]

**Theorem.** Under (1)–(3), uniformly over the amplitudes and energy dependence of the allowed output,

\[
\boxed{\liminf_{a\to\infty}a^{-1}\log\sqrt{Q_a}
\ge4\pi M_\gamma.}
\tag{5}
\]

The zero output gives the inherited matching upper rate for the infimum over any such output class containing zero. This upper competitor need not satisfy an additional threshold constraint.

At \( (\kappa,\beta,\gamma)=(1/10,1/5,1/4)\), the right side of (5) exceeds \(2\pi\). Consequently these classes cannot meet the sufficient remote-observation compact-energy budget. The statement concerns total compact-seed energy, not a necessary lower bound for the actual remote output, and does not exclude more general spinning repairs.

All constants denoted by \(c,C_0,C_1,\ldots\) below may depend on the fixed geometry in (1), but not on a, d, the selected row labels, or \(r_a\). Distinct uses of a generic constant may have different values. The letter C without a subscript retains the cutoff \(\gamma a\).

## Exact witness at each parameter

Use exactly the finite-spin construction, now separately at each a:

\[
\omega=2\pi,\qquad
e=\partial_x,\qquad
f=SeS=(x^2-y^2)\partial_x+2xy\partial_y,
\]

\[
p_a(t)=t\prod_{l=1}^{M}(t^2+\omega^2j_l^2),\qquad
m=d(2d+1),\qquad q_a=p_a^{2d+1},
\]

\[
\mathcal P_a=q_a(e)p_a(f)+q_a(f)p_a(e),\qquad
L=m+d=2d(d+1),\qquad H=2m.
\tag{6}
\]

The identities that \(\mathcal P_a\) commutes with S and is a right multiple of \(p_a(e)\) are finite algebraic identities. Their proofs do not require a bound on d. In particular, the associated spectral row vanishes identically at every selected J.

For the character \(\chi_{E,J}=\sqrt y\,e^{-\omega Ey+i\omega Jx}\), write

\[
\frac{(\mathcal P_a\chi_{E,J})(0,y)}{\chi_{E,J}(0,y)}
=\sum_{h=0}^{H}r_{a,h}(E,J)y^h,
\qquad
\Psi_{a,J}(E)=\sum_{h=0}^{H}r_{a,h}(E,J)(-\omega)^{-h}
v_{\nu,C}^{(h)}(E),
\]

\[
\nu=16(d+1)^2,\qquad K=3m+d+10.
\tag{7}
\]

The closure proof remains valid because it is taken at fixed a. In fact

\[
\nu-2K=4d^2+24d-4>0.
\]

The compact Bessel seed is therefore in \(\operatorname{Dom}\mathcal L^K\). The same weighted \(C^H\) Laguerre convergence used in the finite-spin theorem gives the exact identities

\[
(I+\mathcal R)\Psi_a=0,\qquad
\Psi_{a,J}\equiv0\quad(J\in\Sigma_a).
\tag{8}
\]

No uniform Laguerre truncation index is claimed or required. For each a the limit proving (8) precedes the large-a estimate. The scalar row is identically zero, so the scalar-origin measure singularity does not enter the closure.

## Uniform window estimate

Put \(\lambda=4\pi C\), \(x=1-E/C\), and

\[
f_{k,C}(E)=\mathbf1_{[0,C]}x^{k/2}I_k(\lambda\sqrt x),
\qquad d_k(\lambda)=I_k(\lambda)-I_{k+1}(\lambda),
\]

\[
v_{\nu,C}=\frac{f_{\nu,C}-Hf_{\nu,C}}{d_\nu(\lambda)}
-\frac{f_{\nu+1,C}-Hf_{\nu+1,C}}{d_{\nu+1}(\lambda)}.
\tag{9}
\]

Here H in \(Hf\) denotes the auxiliary Hankel involution; the integer H in (6) is the maximal derivative order.

The following positive formulas replace fixed-order Bessel asymptotics. For integer \(k\ge2\), \(X>0\), and independent gamma-distributed variables \(U\sim\Gamma(k+1/2,1)\), \(V\sim\Gamma(k+3/2,1)\), one has exactly

\[
I_k(X)=\frac{e^X}{\sqrt{2\pi X}}
\mathbb E\left(1-\frac U{2X}\right)_+^{k-1/2},
\]

\[
d_k(X)=\frac{(k+1/2)e^X}{\sqrt{2\pi}\,X^{3/2}}
\mathbb E\left(1-\frac V{2X}\right)_+^{k-1/2}.
\tag{10}
\]

The first formula follows by the substitution \(U=X(1-t)\) in the [DLMF integral representation, Eq. 10.32.2](https://dlmf.nist.gov/10.32.E2), accessed 2026-09-23. For the second, differentiate that representation and use \(I_k'=I_{k+1}+kI_k/X\); the difference inserts \(1-t\) in the same positive integral. This avoids subtracting two asymptotic remainders.

For \(p\ge1\), \(0\le1-(1-u/(2X))_+^p\le pu/(2X)\). Hence the two expectations in (10), denoted respectively by \(A_k(X),B_k(X)\), satisfy

\[
0\le1-A_k(X)\le\frac{k^2-1/4}{2X},\qquad
0\le1-B_k(X)\le\frac{(k-1/2)(k+3/2)}{2X}.
\tag{11}
\]

For \(h\le H<\nu\), exact differentiation gives

\[
\partial_E^hf_{\nu,C}=(-2\pi)^h
x^{(\nu-h)/2}I_{\nu-h}(\lambda\sqrt x),
\]

\[
\partial_E^hHf_{\nu,C}=(-2\pi)^h
x^{-(\nu+1+h)/2}I_{\nu+1+h}(\lambda\sqrt x).
\tag{12}
\]

The identities for \(\nu+1\) are obtained by the same substitution. Fix an interval \(0<x_-<\tau<x_+<1\). Equations (10)–(12), with

\[
G_\nu(x)=
\frac{x^{\nu/2}-x^{-(\nu+1)/2}}{\nu+1/2}
-\frac{x^{(\nu+1)/2}-x^{-(\nu+2)/2}}{\nu+3/2},
\]

\[
\delta_h=\frac{(\nu+h+2)^2}{2\lambda\sqrt{x_-}}<1,
\]

give

\[
v_{\nu,C}^{(h)}(E)=
\left(-\frac{2\pi}{\sqrt x}\right)^h
\lambda x^{-1/4}e^{\lambda(\sqrt x-1)}G_\nu(x)
(1+\theta_h),\qquad
|\theta_h|\le C_0\delta_h/(1-\delta_h).
\tag{13}
\]

In particular the relative error in (13) is \(O(d^4/a)\), uniformly through all required derivative orders under (3).

Here is a uniform check of the adjacent-window cancellation in (13). Put \(\zeta=-\tfrac12\log x\), \(b=\nu+1/2\), and \(g(b)=\sinh(b\zeta)/b\). Then

\[
G_\nu(x)=2e^{\zeta/2}\bigl(g(b+1)-g(b)\bigr).
\]

The function g is the positive integral \(\int_0^\zeta\cosh(bt)\,dt\), hence is log-convex. Consequently

\[
\frac{g(b+1)}{g(b)}\ge
\frac{g(3/2)}{g(1/2)}
=1+\frac43\sinh^2(\zeta/2)=q(\zeta)>1.
\]

The sum of the four absolute leading terms divided by \(G_\nu(x)\) is at most

\[
\coth(\zeta/2)\frac{q(\zeta)+1}{q(\zeta)-1}.
\tag{14}
\]

It is bounded uniformly on \([x_-,x_+]\), independently of \(\nu\). The same explicit hyperbolic formula gives

\[
\log G_\nu(x)=-\frac{\nu+1}{2}\log x-\log(\nu+1)+O(1),
\qquad
|\partial_x\log G_\nu(x)|\le C_1(\nu+2)
\tag{15}
\]

there. On the endpoint scale \(E=\kappa a-s\), the change \(x=\tau+s/C\) thus costs at most

\[
\exp O\left(\frac{(\nu+h+1)s+s^2}{a}\right)
\tag{16}
\]

in the normalized leading amplitude. The endpoint exponential itself retains the factor \(e^{2\pi s/\sqrt\tau}\).

## Uniform angular coefficient

Use coefficient \(\ell^1\) norms for polynomials in their displayed variables. Conjugation by the character gives

\[
\widehat e=\partial_x+i\omega J,
\qquad
\widehat f=(x^2-y^2)(\partial_x+i\omega J)
+2xy(\partial_y-\omega E)+x.
\]

An explicit upper bound for the coefficient norm of the polynomial in (7) is

\[
\mathcal A_d=
2(1+\omega^2j_{\max}^2)^{d^2-1}
(12L+4\omega+1)^L.
\tag{17}
\]

Indeed the product of the coefficient norms of p and q is at most

\[
(1+\omega^2j_{\max}^2)^{M(2d+2)}
=(1+\omega^2j_{\max}^2)^{d^2-1}.
\]

At the lth conjugated differentiation the polynomial degree is at most \(3l\); differentiating coefficients and multiplying by the displayed monomials costs at most \(12l+4\omega+1\). Summing the two words proves (17).

For the source one needs a stronger normalized estimate. Set \(E=a\xi\), \(J=\sqrt a\,t\), \(x=X/\sqrt a\). Then exactly

\[
\widehat e=\sqrt a(\partial_X+i\omega t),
\]

\[
\widehat f=\sqrt a[-y^2(\partial_X+i\omega t)-2\omega\xi yX]
+a^{-1/2}[X^2(\partial_X+i\omega t)+2Xy\partial_y+X].
\tag{18}
\]

Also

\[
a^{-d/2}p_a(\sqrt a Z)
=Z\prod_l(Z^2+\omega^2j_l^2/a).
\]

The coefficient norm of the combined normalized p and q factors is at most

\[
\exp\left[\omega^2(d^2-1)\frac{j_{\max}^2}{a}\right].
\]

Replacing them by \(Z^d,Z^m\), and deleting the \(a^{-1}\) term in \(\widehat f/\sqrt a\), therefore changes the normalized row polynomial by at most

\[
\exp(C_2\Lambda_d)
\left(a^{-1}+d^2j_{\max}^2/a\right),
\tag{19}
\]

in coefficient norm, provided \(d^2j_{\max}^2/a\le1\). Its coefficient norm before subtraction is at most \(\exp(C_2\Lambda_d)\). These statements also hold after a bounded number of ordinary parameter derivatives, with a changed constant. A direct proof is to expand each word using (18): every composition costs at most \(C_3L\) on polynomials of degree at most \(3L\), and there are at most L steps. A term containing the second part of (18) has at least one factor \(a^{-1}\); summing its possible positions still costs at most \(\exp(C_2\Lambda_d)\).

Polynomials of degree at most a fixed multiple of L with coefficient norm \(\exp(C_2\Lambda_d)\) have Gaussian absolute moments, and endpoint exponential absolute moments, bounded by \(\exp(C_4\Lambda_d)\). This follows termwise from

\[
\int_{\mathbb R}|t|^k e^{-ct^2}\,dt
=c^{-(k+1)/2}\Gamma((k+1)/2),\qquad
\int_0^\infty s^k e^{-cs}\,ds=c^{-k-1}k!.
\tag{20}
\]

In particular, no factor of the form \(a^{C_5d^2}\) is needed when estimating the central source error. Such a supremum estimate would obscure the usable range.

## Quantitative signed Gaussian coefficient

Retain the finite-spin theorem's definitions

\[
\sigma^2=\kappa^{3/2}/\pi,\qquad A=2\pi^2\sigma^2,
\qquad r=(d-1)/2,\qquad s_*=(m-1)/2,\qquad n=L/2=d(d+1).
\]

The two leading Gaussian generating functions are exactly

\[
Q_1=-AX^2-2Ay_*^2zXT+Ay_*^4zT^2,
\qquad
Q_2=-AV^2+2Ay_*^2VT+Ay_*^4zT^2.
\]

Thus the signed Gaussian average of the normalized leading row is

\[
\mathcal T_d=m!d!A^n\left[
y_*^{2d}z^{r+1}P_{r,s_*}(z)
+y_*^{2m}z^{s_*}P_{r,s_*}(1/z)\right],
\]

\[
P_{r,s_*}(w)=\sum_{j=0}^r
\frac{(-1)^{r-j}2^{2j+1}w^j}
{(s_*-j)!(2j+1)!(r-j)!}.
\tag{21}
\]

This coefficient has a useful uniform lower bound. Since \(s_*-r=d^2\), the top descending ratio of the alternating sum is at most

\[
\frac{r(2r+1)}{2w(d^2+1)}
\le\frac{d(d-1)}{d^2+1}
=1-\eta_d,
\qquad \eta_d=\frac{d+1}{d^2+1},
\quad w\ge1/4.
\]

Every later descending ratio is smaller. Alternating pairing therefore gives, including d = 1,

\[
\eta_d\frac{2^dw^r}{(d^2)!d!}
\le P_{r,s_*}(w)
\le\frac{2^dw^r}{(d^2)!d!}.
\tag{22}
\]

In particular, if

\[
Z_d=\frac{2^dm!A^n}{(d^2)!}
\left[y_*^{2d}z^d+y_*^{2m}z^{d^2}\right],
\]

then

\[
0<\eta_d Z_d\le\mathcal T_d\le Z_d,
\qquad
e^{-C_6d^2}\le\mathcal T_d\le e^{C_7\Lambda_d}.
\tag{23}
\]

For the last lower estimate, \(m!/(d^2)!\ge1\), all fixed positive bases occur to orders \(O(d^2)\), and \(\eta_d\ge1/d\). The upper estimate follows by bounding \(m!\le m^m\). This controls the possible signed cancellation uniformly, even at \(z=1/4\) or \(z=4\); fixed-order nonvanishing alone would not suffice.

## Uniform actual-source estimate

Let

\[
B_\kappa=\tfrac12(1-e^{-2\pi\sqrt\kappa})^2,\qquad
\rho=2\pi(\kappa^{-1/2}-\tau^{-1/2})>0,
\]

\[
A_\nu=4\pi\gamma\tau^{-1/4}G_\nu(\tau),\qquad
\mathcal K_d=\frac{A_\nu B_\kappa}{\kappa\rho}
\sqrt{2\pi\sigma^2}\,\mathcal T_d>0,
\qquad \Phi=4\pi(M_\gamma-\gamma).
\tag{24}
\]

The uniform source assertion is

\[
\boxed{
\langle\Psi_a,q_a^{\rm vac}\mathbf1_{E\le\kappa a}\rangle
=\mathcal K_d\,a^{n+1/2}e^{\Phi a}(1+\varepsilon_a),
\qquad \varepsilon_a\longrightarrow0.}
\tag{25}
\]

More precisely, under (3), for all sufficiently large a,

\[
|\varepsilon_a|
\le e^{C_8\Lambda_d}
\left(a^{-1/4}+d^2j_{\max}^2/a\right)+e^{-c a^{1/16}}.
\tag{26}
\]

The constants in this display are independent of the selected sequence. Its sufficiently large starting point may depend on that sequence. The first term tends to zero since \(e^{C_8\Lambda_d}=a^{o(1)}\) and \(j_{\max}^2/a\le a^{-2\epsilon}\).

Here are the estimates establishing (25)–(26). First restrict to a fixed endpoint neighborhood \(E/a\in[\kappa-\delta,\kappa]\) and \(|J|\le\epsilon_0a\), where \(0<\epsilon_0<(\kappa-\delta)/2\). On this set the reference measure is bounded by \(C_9\,dE/a\) on each row. Write \(s=\kappa a-E\ge0\), \(t=J/\sqrt a\), and truncate to \(s,|t|\le T=a^{1/16}\). The exact denominator-one vacuum factorization has the expansion

\[
q^{(1)}_{a,J}(E)=B_\kappa
e^{4\pi\sqrt\kappa a-(2\pi/\sqrt\kappa)s-t^2/(2\sigma^2)}
(1+O(a^{-1/2}))
\tag{27}
\]

uniformly there. For example the exponent remainder is bounded by \(C_{10}(1+s^2+st^2+t^4)/a\); the nonexponential vacuum factors and reference density have smaller errors on this truncation. The stated \(a^{-1/2}\) bound is deliberately loose.

Equations (13), (16), (18), and (19) express the normalized row as its leading polynomial in t, plus an error. Integration of its absolute value against \(e^{-\rho s-t^2/(2\sigma^2)}\) is bounded by

\[
e^{C_{11}\Lambda_d}
\left(a^{-1/4}+d^2j_{\max}^2/a\right).
\tag{28}
\]

To see that all growing orders are included, the window error is \(O(d^4/a)\), the variation of its amplitude and y powers is bounded by (16) with \(\nu+h=O(d^2)\), and the remaining angular polynomials have degree \(O(d^2)\) and coefficient bound (19). Each of these errors is controlled using the integrated moments (20), not a supremum of the polynomial on the growing truncation box. Under (3), \(d^4/a\to0\), and the harmless powers of d are absorbed in \(e^{C_{11}\Lambda_d}\).

For the spin lattice, a \(C^1\) function with integrable derivative satisfies

\[
\left|a^{-1/2}\sum_{J\in\mathbb Z}F(J/\sqrt a)
-\int_{\mathbb R}F(t)\,dt\right|
\le a^{-1/2}\|F'\|_1.
\tag{29}
\]

For the leading polynomial times its Gaussian weight, (20) bounds the right side by \(a^{-1/2}e^{C_{12}\Lambda_d}\). The analogous polynomial moment bounds hold for the lattice sums of the absolute errors.

The omitted parts of the fixed endpoint neighborhood have exponentially small normalized integrals. The exact vacuum inequality

\[
\sqrt{E+J}+\sqrt{E-J}
\le2\sqrt E-\frac{J^2}{4E^{3/2}}
\]

and the endpoint condition in (1) leave weights \(e^{-c_1s-c_2t^2}\), after absorbing the window-amplitude factor from (16). Spending half of these weights and applying (20) bounds the portions \(s>T\) and \(|t|>T\) by

\[
e^{C_{13}\Lambda_d-c_3T},\qquad
e^{C_{13}\Lambda_d-c_4T^2},
\tag{30}
\]

respectively. This is also valid uniformly for the discrete spin sums. The remaining macroscopic energy or spin region has a fixed action loss. Its coefficient, window-order, and integrated-measure factors have logarithm at most

\[
C_{14}d^2\log[(2+a)(2+d)(2+j_{\max})]=o(a).
\tag{31}
\]

For this last assertion it suffices to bound the four terms in (9) separately using (10); no division by the vanishing \(G_\nu(1)\) is used. Nonzero physical rows start at \(E\ge1\), and the cumulative all-spin measure bound handles their spin-opening singularities.

The vacuum remainder has the inherited upper action

\[
2\pi\sqrt\xi+4\pi[\sqrt{\gamma(\gamma-\xi)}-\gamma],
\qquad 0\le\xi\le\kappa.
\]

Its maximum is strictly below \(\Phi\). Indeed the full denominator-one action is strictly increasing up to \(\kappa\) under (1); the remainder action is strictly smaller at every \(\xi>0\), and it is zero at \(\xi=0\), whereas \(\Phi>0\). Compactness gives a fixed gap. The factor (31) preserves that gap, so the remainder cannot cancel the signed leading coefficient.

Finally divide (28)–(30) by \(\mathcal T_d\), using (23), and use the exact Gaussian average (21). The endpoint integral is \(1/\rho\), the measure factor is \(1/(\kappa a)\), and the spin mesh contributes \(\sqrt a\). This gives precisely (24)–(26). In particular

\[
|\log\mathcal K_d|\le C_{15}\Lambda_d,
\qquad (n+1/2)\log a=o(a),
\qquad
\log|\langle\Psi_a,n_a\rangle|=\Phi a+o(a).
\tag{32}
\]

The deletion sign is negative, since the positive coefficient in (25) pairs with \(q_a^{\rm vac}\), whereas \(n_a=-\mathbf1_{E\le\kappa a}q_a^{\rm vac}\).

## Exterior energy and conclusion

The denominator estimate needed on the exterior does not require a relative fixed-order expansion. If \(X\ge4(k+3/2)\), restrict the second expectation in (10) to \(V\le2\mathbb EV\), an event of probability at least \(1/2\). On this event \(V/(2X)\le1/2\), so \(\log(1-u)\ge-2u\) gives

\[
d_k(X)^{-1}\le
\frac{2\sqrt{2\pi}X^{3/2}}{k+1/2}
\exp\left[-X+\frac{2(k+2)^2}{X}\right].
\tag{33}
\]

For \(E\ge C\), put \(s_0=\lambda\sqrt{E/C-1}\). The exact exterior formula and its derivatives are

\[
Hf_{k,C}(E)=\lambda^{k+1}\frac{J_{k+1}(s_0)}{s_0^{k+1}},
\qquad
\partial_E^h\frac{J_l(s_0)}{s_0^l}
=\left(-\frac{\lambda^2}{2C}\right)^h
\frac{J_{l+h}(s_0)}{s_0^{l+h}}.
\tag{34}
\]

Use \(|J_l(s_0)|\le1\) and \(|J_l(s_0)/s_0^l|\le1/(2^l l!)\). On \(C\le E\le2C\), these bounds, (17), and (33) give an upper bound for \(|\Psi_a|\) of the form

\[
e^{-\lambda+C_{16}\nu^2/C}\,
\mathcal A_d\,[C_{17}(1+C)]^{\nu+H+L+4}.
\tag{35}
\]

On \(E\ge2C\), using \(s_0\ge\lambda\sqrt{E/(2C)}\) instead gives a constant of this same logarithmic size times

\[
e^{-\lambda+C_{18}\nu^2/C}\,E^{L-(\nu+1)/2}.
\tag{36}
\]

All suppressed constants in (35)–(36) have logarithm \(O(d^2\log[(2+C)(2+d)(2+j_{\max})])\), as is explicit in (17) and the displayed powers. The decay exponent satisfies

\[
\frac{\nu+1}{2}-L=6d^2+14d+\frac{17}{2}>3.
\]

Thus the inherited cumulative measure bound \(N(R)=\int_0^R E\,d\mu(E)\le3R^2\) for \(R\ge2\), followed by Stieltjes integration by parts, controls both the exterior \(E L^1(d\omega)\) norm and its \(L^2(d\omega)\) norm. For example, for \(p>2\) and \(R\ge2\),

\[
\int_{[R,\infty)} E^{-p}\,dN(E)
\le\frac{3p}{p-2}R^{2-p}.
\tag{37}
\]

Set \(U_a=\mathbf1_{\Omega_C}\Psi_a\). Since \(\Omega_C^c\) lies in \(E\ge C\), the exact null identity (8), symmetry, and the inherited tail kernel bound \(|\mathcal R_{jJ}(e,E)|\le D_0eE\) imply

\[
0\le\langle U_a,P_CU_a\rangle
\le\exp\left[-8\pi C+
C_{19}d^2\log[(2+C)(2+d)(2+j_{\max})]
+C_{20}\frac{d^4}{C}\right].
\tag{38}
\]

Indeed the right side bounds the sum of the squared exterior \(L^2\) norm and \(D_0\) times the square of its \(E L^1\) norm. Under (3), every positive term in its exponent is \(o(a)\).

The row vanishing in (8) gives \(\langle U_a,r_a\rangle=0\) for every allowed output. Energy Cauchy–Schwarz, (32), and (38) now give

\[
\sqrt{Q_a}\ge
\frac{|\langle\Psi_a,n_a\rangle|}
{\sqrt{\langle U_a,P_CU_a\rangle}}
\ge\exp[4\pi M_\gamma a-o(a)],
\]

which proves (5).

## Boundary of this estimate

The three separate scales should not be conflated.

* The exact row annihilator and its closure are valid for every finite d at each a. They impose no growth restriction by themselves.
* The exterior estimate (38) retains its rate whenever \(d^2\log[(2+a)(2+d)(2+j_{\max})]=o(a)\) and \(d^4/a=o(a)\), together with the mild applicability condition \(a\gg d^2\). With polynomially bounded row labels, \(d=o(\sqrt{a/\log a})\) is sufficient for this part alone.
* The present relative Bessel approximation has error \(O(d^4/a)\), so its elementary form already requires \(d=o(a^{1/4})\). More importantly, the signed-source error estimate (26) pays \(e^{C_8\Lambda_d}\) for coefficient and Gaussian absolute norms. To make an algebraic error small relative to the signed coefficient without determining an optimized value of \(C_8\), (3) is a convenient explicit sufficient condition.

These facts identify the unfinished task for a wider row-count theorem: obtain order-uniform control of the actual signed source contraction, with either substantially smaller relative condition numbers or a different growing-order saddle description. An exterior norm bound or positivity of \(\mathcal T_d\) alone does not supply that control. In particular no conclusion for the full classes \(M=o(\sqrt a)\) or \(M=o(a/\log a)\) follows here, and this note does not claim that (3) is an optimal growth scale for the architecture.

## Review status

Two independent reviews of the complete written note passed after correcting the harmless half-power in the loose exterior bound (35), now rounded up to an integer exponent. One review covered the exact positive Gamma formulas, adjacent-window cancellation, coefficient growth, and exterior estimate; the other covered the signed Gaussian lower bound, growing-degree domination, lattice error, actual-source prefactor, and uniform scope of (26). No finite numerical calculation is used as a substitute for any uniform estimate above.
