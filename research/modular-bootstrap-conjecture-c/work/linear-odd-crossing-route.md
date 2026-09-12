# Actual odd radial constraint

Date: 2026-09-12. Status: two degree-uniform restrictions on actual radial crossing certificates; no full odd-cone characterization or improved gap bound.

The reference moment bounds in [linear-jet-moment-route.md](linear-jet-moment-route.md) fix even moments and total mass that actual modular crossing leaves free. This note works entirely inside the actual odd radial span. It proves that a radial certificate with positive vacuum action and eventual primary positivity must have at least two sign-changing positive roots. For \(A=4\pi a\geq10000\), it also excludes every finite combination whose monic higher odd Laguerre coefficients are nonnegative as a certificate at physical gap \(g\leq2a\), even when its first-row coefficient has arbitrary sign. The latter obstruction holds with an explicit margin, uniformly in all derivative orders, including any positive linear ratio and arbitrary superlinear orders.

These are restrictions on a functional ansatz, not positive spectra with a large gap. General signed radial functionals and full mixed functionals remain outside the exclusion.

## Normalization

Put

$$
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad
x=4\pi E,\qquad A=4\pi a,\qquad h=4\pi,\qquad r=e^{-2\pi}.
\tag{1}
$$

For odd positive integers \(d\), use the monic Laguerre polynomial

$$
M_d(x)=(-1)^d d!L_d^{(0)}(x)=-d!L_d^{(0)}(x),
\qquad M_1(x)=x-1.
\tag{2}
$$

The scalar radial part of the exact mixed crossing jet is the span of these odd rows, through its maximal degree. Every polynomial in this span is therefore an actual crossing functional, rather than a localizer completed with fixed even moments. The four vacuum rows act by

$$
\mathcal V_A[p]
=p(-A)-2r\,p(h-A)+r^2p(2h-A).
\tag{3}
$$

A radial upper certificate at physical gap \(g\) requires

$$
\mathcal V_A[p]>0,
\qquad p(x)\geq0\quad\left(x\geq4\pi(g-a)\right).
\tag{4}
$$

The action on a primary also has a positive Boltzmann prefactor, which does not change this sign. A scalar primary with \(E=a\), hence \(x=A\), has \(J=0\) and \(h_{\rm primary}=\bar h_{\rm primary}=a>0\). It belongs to the actual integer-spin positivity domain whenever the proposed gap is at most \(2a\). A negative value at \(x=A\) therefore rejects (4) without a spin-continuum relaxation.

## Higher coefficient obstruction

**Theorem.** Let \(A\geq10000\), and let

$$
p(x)=b_1M_1(x)+
\sum_{\substack{3\leq d\leq D\\d\ {\rm odd}}}b_dM_d(x),
\qquad b_1\in\mathbb R,\quad b_d\geq0\ (d\geq3),
\tag{5}
$$

where \(D\) is any finite integer. If \(\mathcal V_A[p]>0\), then \(p(A)<0\). If at least one higher coefficient is nonzero, the quantitative conclusion is

$$
p(A)<-\frac3A
\sum_{\substack{3\leq d\leq D\\d\ {\rm odd}}}
b_d\,d!L_d^{(0)}(-A)<0.
\tag{6}
$$

Consequently (5) cannot certify any physical gap \(g\leq2a\), irrespective of the derivative order. Every radial certificate improving this threshold must have a negative monic Laguerre coefficient at some odd degree at least three. Its highest coefficient must be positive for eventual primary positivity, so its higher coefficients must have mixed signs.

This extends the exclusion of a nonnegative odd-Laguerre profile by allowing an arbitrary first-row subtraction. That subtraction is exactly what makes the usual first/third-row cubic have positive vacuum action; increasing the number or degree of nonnegative higher rows does not lower its leading gap scale.

### Exact null subtraction

For every integer \(d\geq1\), define

$$
B_d(t)=d!L_d^{(0)}(-t)
=d!\sum_{k=0}^d\binom dk\frac{t^k}{k!},
\qquad
W_d=B_d(A)-2rB_d(A-h)+r^2B_d(A-2h).
\tag{7}
$$

When \(d\) is odd, \(\mathcal V_A[M_d]=-W_d\). The polynomial \(B_d\) has nonnegative coefficients, and is increasing and convex for nonnegative arguments. Since \(A>2h\),

$$
\begin{aligned}
W_d={}&(1-r)^2B_d(A)\\
&+2r(1-r)[B_d(A)-B_d(A-h)]\\
&+r^2[B_d(A)-2B_d(A-h)+B_d(A-2h)]\\
\geq{}&(1-r)^2B_d(A)>0.
\end{aligned}
\tag{8}
$$

For the first row the exact value is

$$
W_1=(1-r)^2(A+1+\delta),
\qquad
\delta=\frac{2hr}{1-r}=\frac{8\pi}{e^{2\pi}-1}<4.
\tag{9}
$$

The last inequality follows from \(e^{2\pi}-1>2\pi\). Therefore

$$
\frac{(A-1)W_d}{W_1}
\geq\frac{A-1}{A+1+\delta}B_d(A)
>\left(1-\frac6A\right)B_d(A).
\tag{10}
$$

The finite-difference estimate in (8) is useful here: replacing the null factor by the weaker fixed bound \(1-2r\) would lose a fixed fraction, which would not suffice uniformly when the degree is fixed and \(A\to\infty\).

### Uniform comparison at the reflected vacuum point

For every odd \(d\geq3\) and every \(A\geq10000\), we claim

$$
M_d(A)\leq\left(1-\frac9A\right)B_d(A).
\tag{11}
$$

First suppose \(d<A/4\). The \(d\) roots \(z_j\) of \(L_d^{(0)}\) are positive, their sum is \(d^2\), and their largest value is below \(4d\). For the last bound, the degree-\(d\) Jacobi matrix has diagonal \(2k+1\), \(0\leq k\leq d-1\), and off-diagonal entries \(k+1\). Its interior absolute row sums are \(4k+2\), and its last row sum is \(3d-2\), all below \(4d\). The root sum also follows directly from the monic coefficient \(-d^2x^{d-1}\).

Thus \(A>z_j\) for every \(j\), and

$$
\frac{M_d(A)}{B_d(A)}
=\prod_{j=1}^d\frac{A-z_j}{A+z_j}
\leq\left(\frac{A-d}{A+d}\right)^d
\leq e^{-2d^2/A}
\leq e^{-18/A}
\leq1-\frac9A.
\tag{12}
$$

The first inequality is Jensen's inequality for the concave function \(z\mapsto\log((A-z)/(A+z))\) on \(0<z<A\). The next uses \(\log((1-u)/(1+u))\leq-2u\); the last uses \(e^{-u}\leq1-u/2\) for \(0\leq u\leq1\).

Now suppose \(d\geq A/4\). The standard uniform Laguerre bound is

$$
|L_d^{(0)}(A)|\leq e^{A/2}.
\tag{13}
$$

It holds for every degree and every \(A\geq0\); see [DLMF 18.14.8](https://dlmf.nist.gov/18.14.E8) with \(\alpha=0\). No fixed-degree asymptotic is being used.

Set

$$
m=\lfloor A/4\rfloor,\qquad
k=\lfloor m/2\rfloor=\lfloor A/8\rfloor.
$$

The coefficients of \(L_d(-A)\) increase with \(d\), and its \(k\)-th term is positive. The central binomial coefficient is at least \(2^m/(m+1)\). Integral comparison gives

$$
\log k!\leq k\log k-k+1+\log k.
$$

Since \(A/k\geq8\), these observations give

$$
\begin{aligned}
L_d(-A)&\geq\binom mk\frac{A^k}{k!},\\
\log L_d(-A)
&\geq m\log2+k\log(8e)-\log(m+1)-\log k-1\\
&\geq\frac{13}{24}A-2\log A-5
\geq\frac{21}{40}A.
\end{aligned}
\tag{14}
$$

For the penultimate inequality, use \(m\geq A/4-1\), \(k\geq A/8-1\), \(\log2>2/3\), \(\log(8e)>3\), and \(\log2+\log(8e)+1<5\). The last inequality follows because \(A/60-2\log A-5\) is positive at \(10000\) and increases thereafter. Combining (13) and (14) gives

$$
\frac{M_d(A)}{B_d(A)}
\leq\frac{|L_d(A)|}{L_d(-A)}
\leq e^{-A/40}
\leq\frac12<1-\frac9A.
\tag{15}
$$

This proves (11) at every degree, including the oscillatory range in which the root-product argument by itself no longer applies.

### Finish of the coefficient proof

Positive vacuum action in (5) means

$$
b_1<-\frac{\sum_{d\geq3}b_dW_d}{W_1}.
$$

Since \(A-1>0\), evaluation at \(A\), followed by (10) and (11), yields

$$
\begin{aligned}
p(A)
&<\sum_{d\geq3}b_d
\left[M_d(A)-\frac{(A-1)W_d}{W_1}\right]\\
&\leq-\frac3A\sum_{d\geq3}b_dB_d(A).
\end{aligned}
\tag{16}
$$

If no higher coefficient is nonzero, positive vacuum instead gives \(b_1<0\) and directly \(p(A)=b_1(A-1)<0\). This proves the theorem.

## Sign change obstruction

There is a second restriction with no coefficient sign assumption and no large-charge threshold beyond \(a>2\).

**Proposition.** Suppose \(a>2\) and \(p\) is a nonzero polynomial in the odd radial Laguerre span. If, for some \(\gamma\geq0\),

$$
p(x)\leq0\quad(0\leq x\leq\gamma),
\qquad
p(x)\geq0\quad(x\geq\gamma),
\tag{17}
$$

then \(\mathcal V_A[p]<0\). In particular, a positive-vacuum radial polynomial that is eventually nonnegative must have at least two distinct sign-changing roots in \((0,\infty)\).

To prove it, define

$$
\begin{aligned}
F_A(x)={}&I_0(\sqrt{Ax})
-2I_0(\sqrt{(A-h)x})
+I_0(\sqrt{(A-2h)x}),\\
W_A(x)={}&e^{x/2}F_A(x).
\end{aligned}
\tag{18}
$$

The scalar reference identity, used here only to evaluate the vacuum of an already odd polynomial, is

$$
\mathcal V_A[p]
=-\frac12e^{-A/2}
\int_0^\infty e^{-x}W_A(x)p(x)\,dx.
\tag{19}
$$

For completeness, the canonical reference measure in the \(x\) variable is

$$
d\rho_A(x)=\frac{e^{-x/2}F_A(x)}{2e^{A/2}(1-r)^2}\,dx,
$$

and exact odd crossing gives \(\int p\,d\rho_A=-\mathcal V_A[p]/(1-r)^2\). Substitution proves (19). This use of the reference measure does not fix any even moment of a competing spectrum.

For \(A>2h\), the coefficient of \(x^k\) in \(F_A\) is

$$
\frac{A^k-2(A-h)^k+(A-2h)^k}{4^k(k!)^2}.
$$

It is zero for \(k=0,1\), and strictly positive for every \(k\geq2\). Thus \(W_A\) is strictly increasing on \((0,\infty)\). Laguerre orthogonality gives \(\int_0^\infty e^{-x}p(x)\,dx=0\), because the odd span has no constant Laguerre mode. Therefore

$$
\int_0^\infty e^{-x}W_A(x)p(x)\,dx
=\int_0^\infty e^{-x}
[W_A(x)-W_A(\gamma)]p(x)\,dx>0.
\tag{20}
$$

The integrand on the right is nonnegative by (17), and is strictly positive on an open interval because \(p\) is a nonzero polynomial. Every integral converges: the Bessel factor grows at most exponentially in \(\sqrt x\), while the net weight is \(e^{-x/2}\). Equation (19) proves the proposition. If an eventually nonnegative polynomial had fewer than two sign changes, orthogonality would exclude zero sign changes, and its only possible one-change pattern would be (17).

## Consequence and remaining problem

Neither result proves that the actual odd-only moment relaxation is feasible at a specified linear derivative order. They exclude particular attempts to separate it. They also do not show that the complete radial span has a \(1/6\) barrier: signed higher coefficients are permitted, and stronger radial bounds are recorded in the [audited large-charge survey](../input/source/notes/large-c-modular-bootstrap.md).

For a polynomial radial search intended to approach Conjecture C, the results impose two simultaneous necessities:

* The higher monic odd Laguerre coefficients must contain both signs, for sufficiently large \(a\).
* The positive-energy polynomial must contain at least two sign-changing roots, even though only its sign above the proposed gap is constrained by the certificate.

Both statements hold uniformly when the degree depends on \(a\). They leave open the required quantitative control of cancellations in those signed profiles at \(D/a\) tending to a positive constant. The full mixed problem has more directions and must still be tested on every actual integer-spin ray. No mixed certificate, complete modular spectrum, or fixed-margin counterexample is supplied here.

## Source and verification

The Laguerre bound (13) was checked directly against [DLMF 18.14.8](https://dlmf.nist.gov/18.14.E8), accessed 12 September 2026. The remaining inequalities are derived above. The normalization and scalar reference identity are the exact ones in [linear-jet-moment-route.md](linear-jet-moment-route.md).

An independent algebra reviewer checked the arbitrary-degree coefficient obstruction, including the full null finite difference, the small-degree root comparison, the large-degree exponential bound, the explicit threshold \(A\geq10000\), and the margin in (16). A separate algebra subreview checked the initial two-row argument and the sign-change identity. The reviewer then read this complete written artifact and accepted the proof, the actual integer-spin scalar test, and the separation of the restricted coefficient cone from the general radial and mixed problems. The review requested explicit charge and gap restrictions in the opening paragraph; those restrictions have been added. No numerical computation is used.
