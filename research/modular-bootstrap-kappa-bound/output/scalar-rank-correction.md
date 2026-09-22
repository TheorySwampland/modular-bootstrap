# Scalar rank correction preserving the mixed moments

Date: 2026-09-23. The scalar square-root overlap isolated in [mixed-energy-transfer.md](mixed-energy-transfer.md) can be set to zero exactly while preserving every matched mixed moment and the established negative relative-cost rate. The correction is a binomial spin lift of a scalar profile. Its coefficients suppress the spinning reserve loss uniformly through the full growing spin range; no fixed-spin or Gaussian approximation is used.

## Statement

Fix the benchmark

\[
\kappa=\frac1{10},\qquad\beta=\frac15,\qquad\gamma=\frac14,
\qquad u=\frac{21}{100},\quad
B=\beta a,\ C=\gamma a,\ U=ua,
\qquad a\ge200.
\]

Let \(n_a=-\mathbf1_{0<E\le\kappa a}q_a^{\rm vac}\) be the actual all-spin vacuum-only deletion numerator and let \(r\in\mathcal H_C\) be a real output with scalar support in \((B,U)\) and

\[
W=\|r/H_a\|_\infty<\infty,
\qquad
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
 e^{2\pi\sqrt a(\sqrt{E+J}+\sqrt{E-J})}.
\tag{1}
\]

Here \(\epsilon_0=(2^{20}66^6)^{-1}\). In particular, r may be any output supplied by [mixed-thermal-union.md](mixed-thermal-union.md). Put

\[
K=\lfloor a/256\rfloor,\qquad m=K+1,
\qquad g_C(E,J)=\mathbf1_{J=0}\sqrt E
\quad\text{on }\Omega_C.
\]

There is an explicit real Hilbert correction q, vanishing outside

\[
U-1<E<U,\qquad J\in\mathbb Z,\quad |J|\le m,
\tag{2}
\]

such that

\[
\boxed{\langle g_C,n_a+r+q\rangle=0,}
\tag{3}
\]

and

\[
\boxed{\langle P(E,J),q\rangle=0
\quad\text{whenever P is polynomial in J of degree at most }2K+1,}
\tag{4}
\]

provided its energy-dependent coefficients are integrable against the displayed compact profile. Thus q preserves all energy-only moments and all \(\mathsf D_J^k v(E)\) moments for \(0\le k\le K\), including the entire previously matched thermal-angular union. Only the tests require the indicated derivatives; no differentiability of q is needed.

Define

\[
\delta=4\pi(\sqrt u-\sqrt\kappa)>\frac32,
\qquad
C_R=\frac{550\kappa\sqrt u\,3^{10}e^{2\pi\sqrt5}}
{\pi\epsilon_0}.
\tag{5}
\]

The correction obeys the finite-parameter bounds

\[
\boxed{\|q/H_a\|_\infty\le2W+C_Ra^{12}e^{-\delta a},
\qquad
\|(r+q)/H_a\|_\infty\le3W+C_Ra^{12}e^{-\delta a}.}
\tag{6}
\]

Its nonzero values lie strictly in \(\Omega_C\setminus\Omega_B\); endpoint values can be zero, and there are no endpoint atoms. In particular, the mixed-union choice

\[
T=\lfloor a/16\rfloor,\qquad N=K=\lfloor a/256\rfloor
\]

retains every previous matched moment and satisfies

\[
\boxed{\limsup_{a\to\infty}a^{-1}
\log\|(r+q)/H_a\|_\infty<-\frac3{80}.}
\tag{7}
\]

No smallness assumption is made on the uncorrected actual residual \(\langle g_C,n_a+r\rangle\). The result removes this specified scalar rank overlap. It does not estimate the complete inverse energy or impose the separate true threshold equation.

## Exact binomial lift

For integer \(-m\le j\le m\), set

\[
c_j=4^{-m}(-1)^j\binom{2m}{m+j},\qquad
b_j=\frac{c_j}{c_0},\qquad b_0=1.
\tag{8}
\]

The exact identity from [laplacian-tower.md](laplacian-tower.md) is

\[
\sum_{j=-m}^m c_j e^{2\pi ijx}=\sin^{2m}(\pi x).
\]

Its zero of order \(2m\) at x=0 gives

\[
\sum_{j=-m}^m b_j j^\ell=0
\qquad(0\le\ell\le2m-1=2K+1).
\tag{9}
\]

Given any real measurable scalar profile t supported in (2), define

\[
\boxed{q_j(E)=b_j\frac{\sqrt{E^2-j^2}}E\,t(E)
\quad(|j|\le m),\qquad q_j=0\quad(|j|>m).}
\tag{10}
\]

The physical reference measures satisfy

\[
q_j(E)\,d\omega_j(E)=b_jt(E)\,\frac{dE}{E},
\tag{11}
\]

including j=0. Applying (9) pointwise in E proves (4). In particular, the ordinary energy pushforward of q is exactly zero. Induction on k shows that \(\mathsf D_J^k v(E)\) is a polynomial of degree at most \(2k\) in J. Thus all required mixed moments are preserved by the complete spin lift, even when their scalar traces are nonzero. The scalar profile t alone would not have this property.

## Uniform reserve norm

First, for every \(a\ge100\),

\[
m=\lfloor a/256\rfloor+1\le a/100.
\tag{12}
\]

For \(100\le a<256\), this is \(1\le a/100\); for \(a\ge256\), use \(m\le a/256+1\le a/128<a/100\).

For \(0\le j\le m\), the exact coefficient product and \(\log(1-t)\le-t\) give

\[
|b_j|=\prod_{r=1}^j\frac{m-r+1}{m+r},
\]

\[
\log|b_j|
\le-\sum_{r=1}^j\frac{2r-1}{m+r}
\le-\frac{j^2}{2m}
\le-\frac{50j^2}{a}.
\tag{13}
\]

The same bound holds for negative j by symmetry. It is valid at the extreme \(|j|=m\), not just near the center of the binomial distribution.

For \(E\ge a/5\) and \(|j|\le m\), put

\[
D(E,j)=2\sqrt E-\sqrt{E+j}-\sqrt{E-j}.
\]

Taylor's integral remainder gives

\[
0\le D(E,j)\le\frac{j^2}{4(E-|j|)^{3/2}}.
\]

Here \(E-|j|\ge19a/100>3a/16\), so

\[
\log\frac{H_{a,0}(E)}{H_{a,j}(E)}
=2\pi\sqrt a\,D(E,j)
<\frac{32\pi}{3\sqrt3}\frac{j^2}{a}
<\frac{20j^2}{a}
\tag{14}
\]

for j nonzero; at j=0 both sides in the first equality vanish. The final constant follows, for example, from \(\pi<22/7\) and \(\sqrt3>12/7\).

Combine (10), (13), (14), and \(\sqrt{E^2-j^2}/E\le1\). Then

\[
\frac{|q_j(E)|}{H_{a,j}(E)}
\le e^{-30j^2/a}\frac{|t(E)|}{H_{a,0}(E)}.
\]

Because \(q_0=t\), this proves the exact norm identity

\[
\boxed{\|q/H_a\|_\infty=\|t/H_{a,0}\|_\infty.}
\tag{15}
\]

No spin-count factor, central-binomial asymptotic or order-dependent hidden constant enters this statement.

## Upper-shell scalar capacity

Write

\[
\rho_a(E)=\frac{H_{a,0}(E)}{\sqrt E},\qquad
A_a=\int_{U-1}^{U}\rho_a(E)\,dE,
\qquad I_a=\int_B^U\rho_a(E)\,dE.
\tag{16}
\]

The capacity \(A_a\) is positive. On the entire scalar shell,

\[
(\log\rho_a)'(E)
=\frac{2\pi\sqrt a}{\sqrt E}
-\frac{10}{a+E+1}-\frac1{2E}
\ge\frac{2\pi}{\sqrt u}-\frac{65}{6a}>12
\qquad(a\ge100).
\tag{17}
\]

For the last strict inequality, \(\pi>3\), \(\sqrt u<23/50\), and
\(300/23-65/600>12\) suffice.

Consequently,

\[
\int_B^{U-1}\rho_a(E)\,dE\le\rho_a(U-1)/12,
\qquad
A_a\ge\frac{e^{12}-1}{12}\rho_a(U-1).
\]

Therefore

\[
\boxed{I_a/A_a\le1+\frac1{e^{12}-1}<2.}
\tag{18}
\]

The last unit interval captures a fixed fraction of the full scalar capacity; no assertion about the uncorrected residual is used here.

For later comparison with the source, on this interval
\(a+E+1\le3a\), \(E^{-1/2}\ge(ua)^{-1/2}\), and

\[
4\pi\sqrt a\left(\sqrt U-\sqrt{U-1}\right)
=\frac{4\pi\sqrt a}{\sqrt U+\sqrt{U-1}}
\le2\pi\sqrt5,
\]

because \(U-1\ge a/5\) for \(a\ge100\). Integrating the resulting pointwise lower bound over an interval of length one proves

\[
\boxed{A_a\ge
\frac{\epsilon_0}{3^{10}\sqrt u}
 e^{-2\pi\sqrt5}a^{-21/2}e^{4\pi\sqrt u\,a}.}
\tag{19}
\]

## Actual residual and profile

Let

\[
e_a=\langle g_C,n_a+r\rangle.
\tag{20}
\]

The scalar support and reserve bound of r give

\[
|\langle g_C,r\rangle|\le W I_a.
\tag{21}
\]

For the actual source, the inherited vacuum bound (V5), already used in the two-variable and mixed-union theorems, gives

\[
|\langle g_C,n_a\rangle|
\le1100a\int_0^{\kappa a}\sqrt E\,
 e^{4\pi\sqrt{aE}}\,dE.
\]

With \(s=\sqrt E\) and \(\zeta_a=4\pi\sqrt a\), this is at most

\[
2200a\int_0^{\sqrt{\kappa a}}s^2e^{\zeta_as}\,ds
\le\frac{2200a(\kappa a)}{\zeta_a}
 e^{\zeta_a\sqrt{\kappa a}}
=\frac{550\kappa}{\pi}a^{3/2}e^{4\pi\sqrt\kappa\,a}.
\tag{22}
\]

This bounds the actual vacuum numerator; it makes no denominator-one or leading-source replacement. Only the scalar row enters because \(g_C\) is scalar-supported.

Combining (18), (19), (21) and (22) yields

\[
\boxed{\frac{|e_a|}{A_a}
\le2W+C_Ra^{12}e^{-\delta a}.}
\tag{23}
\]

The claimed strict gap in (5) follows from \(\sqrt u>9/20\), \(\sqrt\kappa<8/25\) and \(\pi>3\):
\(\delta>39/25>3/2\).

Now choose the exact profile

\[
\boxed{t_a(E)=-\frac{e_a}{A_a}
 H_{a,0}(E)\,\mathbf1_{(U-1,U)}(E),}
\tag{24}
\]

and form q by (10). Since the scalar row of q equals t,

\[
\langle g_C,q\rangle
=\int_{U-1}^U\frac{t_a(E)}{\sqrt E}\,dE=-e_a.
\tag{25}
\]

This proves exact rank cancellation. The profile uses the actual residual (20), not its asymptotic leading part. The norm identity (15) and residual estimate (23) give both bounds in (6).

For \(a\ge200\), the open interval \((U-1,U)\) lies inside \((41a/200,21a/100)\), including a=200 because the lower endpoint is omitted. Moreover \(m\le a/100<a/50\). The previously proved joint-shell geometry therefore puts every nonzero row of q strictly in \(\Omega_C\setminus\Omega_B\). Its support is away from every spin opening, and its bounded compact profile is Hilbert. The construction is even in spin. Endpoint values can be zero without affecting any integral.

Finally, for the mixed-union output, \(\limsup a^{-1}\log W<-3/80\). Equation (6) and \(\delta>3/2\) show that the same strict upper rate holds for the corrected output, proving (7).

## Meaning for the energy transfer

The vector \(g_C\) is a legitimate Hilbert test, with

\[
\|g_C\|_{\mathcal H_C}^2=C.
\]

It can therefore be appended to the finite test space in the inverse-weighted Gram certificate of [mixed-energy-transfer.md](mixed-energy-transfer.md). When r already matches the mixed moments, the present construction gives exact orthogonality to that augmented space without changing the tested thermal or angular moments. For arbitrary r, it preserves their existing overlaps. At every finite scale it adds an independent direction: every scalar trace in the old finite mixed span is analytic and vanishes at least linearly at E=0, whereas \(g_C\) has scalar trace \(\sqrt E\).

In particular, the canonical scalar rank term

\[
12\,|g_C\rangle\langle g_C|
\]

annihilates the corrected numerator. The earlier whole-range lower bound obtained specifically from the missing \(g_C\) direction does not apply to this augmented span. No estimate is supplied for the remaining Taylor-range gap, inverse-weighted cross-Gram spectrum, full Schur energy or actual threshold functional. Rank cancellation and preservation of the affordable moment fit are the conclusions proved here.

The complete [independent review](../work/scalar-rank-correction-review.md) records two full audits, the preserved-moment check for the complete binomial lift, the actual-source capacity calculation and nine reproducible rational comparisons. Both audits passed after the explicit antecedent clarification for the augmented Gram space.
