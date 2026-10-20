# Fixed Laguerre band obstruction

Date: 2026-10-20. Status: a uniform asymptotic obstruction for fixed-width Laguerre bands with degree proportional to \(A\), including arbitrary coefficient cancellation and positive semidefinite mixtures. This does not cover a growing band width or \(n/A\to0\).

## Statement

Use the complete vacuum measure from [Vacuum-null projection](vacuum-null-projection.md):

\[
C_A(u)=(u+A)(u+A-\delta)(u+A-2\delta),
\qquad \delta=2\pi,
\]

\[
d\mu_A(u)=C_A(u)^2e^{-u}W_A(u)\,du,
\]

\[
W_A(u)=I_0(2\sqrt{Au})
-2I_0(2\sqrt{(A-\delta)u})
+I_0(2\sqrt{(A-2\delta)u}).
\tag{1}
\]

Assume \(A>2\delta\). The weight is positive for \(u>0\): expand \(I_0(2\sqrt{tu})=\sum_{k\ge0}(tu)^k/(k!)^2\), and take the second finite difference of \(t^k\) on the positive axis.

Fix \(J\ge0\) and \(0<\rho_-<\rho_+<\infty\). Let \(n\) be an integer with

\[
\rho:=n/A\in[\rho_-,\rho_+],
\qquad
r_A(u)=\sum_{j=0}^{J}a_j(A)L_{n+j}(u)\ne0,
\tag{2}
\]

where \(L_k=L_k^{(0)}\) and the real coefficients are otherwise unrestricted. There are constants \(C,A_0\), depending only on \(J,\rho_-,\rho_+\), and \(\delta\), such that for every \(A\ge A_0\),

\[
\frac{\displaystyle\int_0^\infty
|u-(A+4n)|\,r_A(u)^2\,d\mu_A(u)}
{\displaystyle\int_0^\infty r_A(u)^2\,d\mu_A(u)}
\le C\sqrt A.
\tag{3}
\]

In particular, uniformly over every nonzero coefficient vector, including vectors depending on \(A\),

\[
\boxed{\quad
\frac{\int_0^\infty u\,r_A(u)^2\,d\mu_A(u)}
{\int_0^\infty r_A(u)^2\,d\mu_A(u)}
=A+4n+O(\sqrt A).
\quad}
\tag{4}
\]

The same estimate holds with \(r_A^2\) replaced by any nonzero positive semidefinite mixture of squares from this band.

Consequently, for

\[
Q_A(u)=(b-u)C_A(u)^2S_A(u),
\qquad P_A=TQ_A-Q_A,
\tag{5}
\]

where \(S_A\) is such a mixture, the exact full-vacuum identity is

\[
\mathcal V_A[P_A]
=\int_0^\infty(b-u)S_A(u)\,d\mu_A(u).
\tag{6}
\]

Positive full vacuum therefore requires

\[
b>A+4n-C\sqrt A.
\tag{7}
\]

In particular, no such fixed band can yield positive vacuum when \(\limsup b/A<1\). This conclusion precedes any exterior-primary sign test and makes no assertion about broad bands.

## Exterior saddle

Write \(u=As\). The Laguerre generating function is

\[
\sum_{m\ge0}L_m(As)t^m
=\frac{1}{1-t}\exp\!\left(-\frac{As\,t}{1-t}\right).
\tag{8}
\]

For \(s>4\rho\), let \(r=r_\rho(s)\in(0,1)\) be the smaller positive solution of

\[
s=\rho\,\frac{(1+r)^2}{r},
\tag{9}
\]

and set

\[
H_\rho(s)=\frac{sr}{1+r}-\rho\log r,
\qquad
\kappa_\rho(s)=\rho\frac{1-r}{1+r}>0.
\tag{10}
\]

Parameterize the coefficient contour by \(t=-re^{i\theta}\). After extracting \((-1)^nr^{-n}\), the exponent is

\[
A\left(\frac{sr e^{i\theta}}{1+r e^{i\theta}}-i\rho\theta\right).
\]

Its first derivative vanishes at \(\theta=0\), and its second derivative there is \(-A\kappa_\rho(s)\). This is the unique maximum of the real part on the contour. Indeed,

\[
\operatorname{Re}\frac{re^{i\theta}}{1+re^{i\theta}}
=\frac{r\cos\theta+r^2}{1+2r\cos\theta+r^2},
\]

whose derivative with respect to \(\cos\theta\) is

\[
\frac{r(1-r^2)}{(1+2r\cos\theta+r^2)^2}>0.
\tag{11}
\]

Thus the elementary Gaussian saddle expansion gives

\[
L_n(As)=
\frac{(-1)^n e^{AH_\rho(s)}}
{(1+r)\sqrt{2\pi A\kappa_\rho(s)}}
\left(1+O(A^{-1})\right).
\tag{12}
\]

For \(L_{n+j}\), use the same contour and multiply the integrand by \((-re^{i\theta})^{-j}\). For fixed \(J\), this yields

\[
v_{A,j}(s):=\frac{L_{n+j}(As)}{L_n(As)}
=(-r_\rho(s))^{-j}+O(A^{-1}),
\qquad 0\le j\le J.
\tag{13}
\]

These expansions are uniform on any compact set satisfying \(\rho\in[\rho_-,\rho_+]\) and \(s-4\rho\ge\eta>0\). The error in (13) is also \(O(A^{-1})\) after any fixed finite number of \(s\)-derivatives. To see this directly, split the contour into a fixed neighborhood of its unique maximum and its complement. The complement has a uniform exponential gap by (11). In the neighborhood, expand the analytic exponent and amplitude, rescale \(\theta\) by \(A^{-1/2}\), and integrate the resulting Gaussian series. Differentiation in the parameter \(s\) preserves this expansion to any prescribed finite order. In particular, (12) is nonzero in the real neighborhood used below, so the ratios in (13) are defined there.

The complete exponential weight near this saddle is

\[
F_\rho(s)=-s+2H_\rho(s)+2\sqrt s.
\tag{14}
\]

The saddle equation in (9) gives

\[
H_\rho'(s)=\frac{r}{1+r},
\qquad
r_\rho'(s)=-\frac{r^2}{\rho(1-r^2)},
\]

\[
F_\rho'(s)=-\frac{1-r}{1+r}+\frac1{\sqrt s},
\qquad F_\rho''(s)<0.
\tag{15}
\]

Its unique maximum on \(s>4\rho\) is

\[
s_*=1+4\rho.
\tag{16}
\]

At that point \(\rho=r/(1-r)^2\), so

\[
F_\rho''(s_*)=-\frac1{2\sqrt{s_*}}.
\tag{17}
\]

In particular, the maximum stays exactly one unit beyond the limiting Laguerre turning point \(4\rho\). All the preceding estimates are therefore uniform on a fixed neighborhood \(|s-s_*|\le\varepsilon\), with \(\varepsilon>0\) independent of \(A,n\).

## Complete vacuum amplitude

On this neighborhood, the elementary large-positive-argument expansion of \(I_0\) gives, for \(k=0,1,2\),

\[
\frac{I_0(2\sqrt{(A-k\delta)As})}
{I_0(2A\sqrt s)}
=e^{-k\delta\sqrt s}\left(1+O(A^{-1})\right).
\]

Consequently,

\[
\frac{W_A(As)}{I_0(2A\sqrt s)}
=\left(1-e^{-\delta\sqrt s}\right)^2+O(A^{-1}),
\tag{18}
\]

with a strictly positive limiting amplitude. Also,

\[
A^{-6}C_A(As)^2\longrightarrow(s+1)^6.
\tag{19}
\]

Combining (12), (18), and (19), write the positive density exactly on this neighborhood as

\[
L_n(As)^2\,d\mu_A(As)
=A^{11/2}e^{AF_\rho(s)}h_{A,\rho}(s)\,ds,
\tag{20}
\]

where \(h_{A,\rho}\) is bounded above and below by positive constants, uniformly in the permitted parameters. Its limit is

\[
h_\rho(s)=
\frac{(s+1)^6(1-e^{-\delta\sqrt s})^2}
{2\pi\kappa_\rho(s)(1+r_\rho(s))^2\sqrt{4\pi\sqrt s}}.
\tag{21}
\]

Set \(y=\sqrt A(s-s_*)\). After dividing (20) by \(A^5e^{AF_\rho(s_*)}\), the density in \(y\) is

\[
\omega_{A,\rho}(y)
=h_{A,\rho}(s_*+y/\sqrt A)
\exp\!\left(A[F_\rho(s_*+y/\sqrt A)-F_\rho(s_*)]\right).
\tag{22}
\]

Uniform strict concavity gives

\[
0<\omega_{A,\rho}(y)\le C_0e^{-c_0y^2}
\quad (|y|\le\varepsilon\sqrt A).
\tag{23}
\]

For \(|y|\le1\), it is also bounded below by a positive constant for all sufficiently large \(A\). More precisely, on each bounded \(y\)-interval it approaches

\[
h_\rho(s_*)\exp\!\left(-\frac{y^2}{4\sqrt{s_*}}\right)
\tag{24}
\]

uniformly in \(\rho\). The three vacuum-null factors and the full second difference in (1) therefore retain the same nondegenerate saddle.

## Exact finite jet

The coefficient vector in (2) can nearly annihilate the leading asymptotic in (13). Bounds for each entry of the moment matrix would not control this possibility. The following exact change of basis does.

Let

\[
V_A[k,j]=\frac1{k!}\partial_s^k v_{A,j}(s_*),
\qquad 0\le k,j\le J.
\tag{25}
\]

By (13), \(V_A\) tends uniformly to the jet matrix of the functions \(R_\rho(s)^j\), where \(R_\rho(s)=-1/r_\rho(s)\). Its Wronskian is

\[
\det\left[\partial_s^k R_\rho(s)^j\right]_{k,j=0}^J
=\left(\prod_{j=0}^Jj!\right)
\left(R_\rho'(s)\right)^{J(J+1)/2}\ne0,
\tag{26}
\]

because \(R_\rho'(s)=r_\rho'(s)/r_\rho(s)^2\ne0\). Compactness of the permitted \(\rho\)-interval implies that both \(V_A\) and \(V_A^{-1}\) are uniformly bounded for large \(A\).

Define the exact scaled jet coefficients

\[
b_k=A^{-k/2}(V_Aa)_k.
\tag{27}
\]

By homogeneity, normalize the original coefficient vector so that \(\sum_{k=0}^Jb_k^2=1\). This is possible for every nonzero \(a\), and gives the important bound

\[
\|a\|\le C_1A^{J/2}.
\tag{28}
\]

Taylor's theorem applied to

\[
f_A(s):=\sum_{j=0}^Ja_jv_{A,j}(s)
\]

now gives, throughout \(|y|\le\varepsilon\sqrt A\),

\[
f_A(s_*+y/\sqrt A)
=p_b(y)+\mathcal R_A(y),
\qquad
p_b(y)=\sum_{k=0}^Jb_ky^k,
\]

\[
|\mathcal R_A(y)|
\le C_2A^{-1/2}|y|^{J+1}.
\tag{29}
\]

Indeed, the first \(J+1\) derivatives of each ratio are uniformly bounded, and the Taylor remainder is bounded by

\[
C\|a\|\,A^{-(J+1)/2}|y|^{J+1}.
\]

Using (28) proves (29). This argument uses the exact jets at the current \(A\), so it permits cancellation to every order available inside the fixed band.

The polynomial space of degree at most \(J\) has a positive definite Gram matrix on \([-1,1]\). Hence

\[
\inf_{\|b\|=1}\int_{-1}^1p_b(y)^2\,dy>0.
\]

Together with (22), (29), and the lower bound for \(\omega_{A,\rho}\), this proves

\[
\int_{|s-s_*|\le\varepsilon}r_A(As)^2\,d\mu_A(As)
\ge c_1 A^5e^{AF_\rho(s_*)}.
\tag{30}
\]

On the other hand, (23) and (29) give

\[
\int_{|s-s_*|\le\varepsilon}
|y|\,r_A(As)^2\,d\mu_A(As)
\le C_3 A^5e^{AF_\rho(s_*)},
\tag{31}
\]

because a fixed polynomial times a Gaussian has a bounded first absolute moment. All constants in (30) and (31) are independent of the normalized coefficient vector.

## Tail bound

It remains to control the region where the ratio representation need not be available. Use the original sum in (2), together with (28). Only polynomial powers of \(A\) are lost. For every contour radius \(q\in(0,1)\), the generating function gives the elementary bound

\[
|L_{n+j}(As)|
\le\frac{q^{-n-j}}{1-q}
\exp\!\left(\frac{Asq}{1+q}\right).
\tag{32}
\]

The maximum of the exponential modulus is again at the negative real point, by (11). Also,

\[
0<W_A(As)\le2I_0(2A\sqrt s)\le2e^{2A\sqrt s},
\qquad
C_A(As)^2\le A^6(s+1)^6.
\tag{33}
\]

Three regions suffice.

* **Bulk and turning point.** Choose \(q=1-A^{-1}\). Since \(n/A\le\rho_+\) and \(j\le J\), (32) gives

    \[
    |L_{n+j}(As)|\le CAe^{As/2}.
    \tag{34}
    \]

    Thus the total exponential weight on \(0\le s\le4\rho+\eta\) is at most \(e^{2A\sqrt{4\rho+\eta}}\). At the turning point, the continuous extension of (14) is \(F_\rho(4\rho)=4\sqrt\rho\). Since \(F_\rho\) strictly increases from \(4\rho\) to \(s_*\),

    \[
    F_\rho(s_*)>4\sqrt\rho.
    \]

    Compactness permits a single \(\eta>0\), smaller than \(1-\varepsilon\), for which

    \[
    2\sqrt{4\rho+\eta}\le F_\rho(s_*)-c_2
    \tag{35}
    \]

    uniformly in \(\rho\).

* **Bounded exterior region.** On \(4\rho+\eta\le s\le K\), choose \(q=r_\rho(s)\) in (32). The factors \((1-q)^{-1}q^{-j}\) are uniformly bounded, and

    \[
    |L_{n+j}(As)|\le Ce^{AH_\rho(s)}.
    \tag{36}
    \]

    Outside \(|s-s_*|<\varepsilon\), strict concavity and compactness give \(F_\rho(s)\le F_\rho(s_*)-c_3\).

* **Unbounded exterior region.** Fix any \(q_0\in(0,1)\) in (32), for example \(q_0=1/4\). After including (33), the exponential weight is bounded by

    \[
    \exp\left\{
    A\left[-\frac{1-q_0}{1+q_0}s
    +2\sqrt s+2\rho\log(1/q_0)\right]
    \right\}.
    \tag{37}
    \]

    For sufficiently large \(K\), uniformly in \(\rho\), the expression in brackets is at most \(-cs\) for \(s\ge K\). The polynomial factors \((s+1)^6\), and an additional \(s+1\) for the first moment, remain integrable against this exponential bound.

Combining these estimates with \(\|a\|^2\le CA^J\), there exist constants \(M,c_4>0\) such that

\[
\int_{|s-s_*|>\varepsilon}
\bigl(1+A|s-s_*|\bigr)r_A(As)^2\,d\mu_A(As)
\le CA^M e^{A(F_\rho(s_*)-c_4)}.
\tag{38}
\]

The lower bound (30) shows that this is exponentially negligible after normalization. A coefficient cancellation inside a fixed band costs at most the polynomial factor \(A^J\), which cannot overcome the uniform exponential saddle gap.

Since \(u-(A+4n)=\sqrt A\,y\), the local estimate (31) and tail estimate (38), divided by (30), prove (3), hence (4).

## Positive semidefinite mixture

Let \(\ell_A(u)=(L_n(u),\ldots,L_{n+J}(u))^{\mathsf T}\), and let \(R_A\succeq0\) be a nonzero real matrix, with arbitrary \(A\)-dependence. A Gram factorization writes

\[
S_A(u)=\ell_A(u)^{\mathsf T}R_A\ell_A(u)
=\sum_\alpha r_{A,\alpha}(u)^2.
\]

Apply (3) to each nonzero square and add the inequalities. The same constant works for all terms, proving (3) and (4) for \(S_A\). The exact full-vacuum formula (6) then proves (7).

The same summation argument allows positive mixtures of several fixed-width bands whose centers all satisfy \(n_\alpha/A\in[\rho_-,\rho_+]\): their vacuum Rayleigh quotient is at least \(A+4\min_\alpha n_\alpha-C\sqrt A\). It does not treat cross terms coupling bands separated by a number of indices that grows with \(A\).
