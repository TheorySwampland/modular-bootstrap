# A positive energy average obstructs the fixed signed law

Date: 2026-10-20. Status: a proved obstruction for every fixed nonzero odd polynomial multiplier of the signed dilation law with \(\epsilon=1/100\). The average has support strictly above \(c/12\). This closes the remaining shifted-cubic window for the asymptotic \(1/12\) target. It does not determine the reflected point-primary action or exclude laws and multipliers that vary with the central charge.

The [entry](../ENTRY.md) was read in full for this batch. The signed law, exact admissible functional, and vacuum saddle are those of [Actual sign of the signed eta family](signed-eta-sign.md). The new global analytic estimate used below is proved in [The gamma eta envelope](gamma-eta-envelope.md). The [reflected resonance](reflected-eta-resonance.md) remains a valid obstruction to the earlier point-primary contour argument.

## Statement

Keep the fixed signed compact law
\[
m(z)=\int_0^\infty w(u)(\cosh(zu)-1)\,du,
\]
\[
w(u)=-\frac{(0.98-0.02u)e^{-2u}}{2u^2\cosh u}
\mathbf1_{[10^{-4},\,\log100]}(u)
+\frac{e^{-3750}}{\cosh u}\mathbf1_{[10^6,\,10^6+1]}(u).
\tag{1}
\]
Let \(\nu_c\) be its symmetric signed compound-Poisson measure, characterized by
\[
\int e^{zs}\,\nu_c(ds)=e^{cm(z)}.
\tag{2}
\]
Its total variation has every exponential moment at each fixed \(c>1\).
For a fixed nonzero real odd polynomial \(p\), write
\[
F_{c,p}(\Delta)
=2\pi^{c/2}\int p(\partial_s)
\left[
e^s\mathcal D(\beta)^{2(c-1)}e^{-\beta\Delta}
\right]\nu_c(ds),
\qquad
\beta=2\pi e^{2s/c},
\tag{3}
\]
\[
\mathcal D(\beta)=\prod_{n\ge1}(1-e^{-n\beta}).
\]
The complete vacuum action is
\[
V_{c,p}=F_{c,p}(0)-2F_{c,p}(1)+F_{c,p}(2).
\tag{4}
\]
The full spectral swapping statement and exact modular identity for (3) remain those established for the dressed family. The same proof extends from the cubic to any fixed polynomial degree: each additional eta derivative and primary moment introduces only another fixed power of \(\beta^{-1}\) at the hot endpoint, which is absorbed by the exponential moments of \(|\nu_c|\). The modular identity follows from the oddness of \(p(\partial_s)\) acting on the even modular carrier. The obstruction below requires only the individual actions (3)–(4) and their signs.

Put
\[
g_*=\frac1{12}+\frac1{100000}.
\tag{5}
\]
For every such fixed \(p\), the two conditions
\[
V_{c,p}>0,\qquad
F_{c,p}(\Delta)\ge0\quad\text{for every }\Delta\ge g_*c
\tag{6}
\]
cannot hold simultaneously for all sufficiently large real \(c\).
In fact, either the vacuum is eventually negative or a strictly negative primary action occurs at some real \(\Delta>g_*c\) for every sufficiently large \(c\).

Consequently this fixed signed-law family cannot certify a sequence of thresholds \(\Delta_*(c)\) with
\[
\limsup_{c\to\infty}\frac{\Delta_*(c)}c<g_*.
\tag{7}
\]
This includes the asymptotic \(1/12\) target and the entire remaining fixed shifted-cubic window described in [A fatal primary for the shifted cubic](shifted-cubic-primary.md). It does not assert a new bound on the actual spectrum class.

## Exact positive average

Let \(g>0\) and \(a>0\) be fixed before \(c\) tends to infinity. Define
\[
\mathcal M_c(a,g)
=\int_{gc}^{\infty}(\Delta-gc)^{ac-1}F_{c,p}(\Delta)\,d\Delta.
\tag{8}
\]
This is an ordinary positive-weight average of the primary action above \(gc\). In particular \(\mathcal M_c(a,g)<0\) forces \(F_{c,p}(\Delta)<0\) at some \(\Delta>gc\).

The gamma integral gives the exact identity
\[
\boxed{
\frac{\mathcal M_c(a,g)}{\Gamma(ac)}
=2\pi^{c/2}\int p(\partial_s)
\left[e^s\beta^{-ac}
\mathcal D(\beta)^{2(c-1)}e^{-gc\beta}\right]\nu_c(ds).
}
\tag{9}
\]
All exchanges in (9) are absolute. One direct justification is to expand the fixed differential operator \(p(\partial_s)\). Its terms contain fixed powers of \(\beta\), derivatives of \(\mathcal D(\beta)^{2(c-1)}\), and powers of \(\Delta\). Integrating their absolute values against the gamma weight yields gamma integrals and fixed powers of \(\beta\). At \(\beta\to0\), the eta transformation supplies exponential decay in \(1/\beta\); at \(\beta\to\infty\), \(g>0\) supplies exponential decay in \(\beta\). The resulting bound is, in particular, at most \(C_c e^{C_c|s|}\), and is integrable against \(|\nu_c|\). This also proves absolute convergence of (8). The constants may depend on the fixed charge and parameters.

For later inversion define the positive carrier
\[
J_{c,a,g}(\zeta)=
\int_{\mathbb R}e^{-\zeta s}e^s\beta^{-ac}
\mathcal D(\beta)^{2(c-1)}e^{-gc\beta}\,ds.
\tag{10}
\]
It is entire in \(\zeta\). On every fixed vertical line its Fourier transform, with all polynomial frequency weights, is integrable. This follows by repeated integration by parts, using the same two endpoint bounds.
Fourier inversion and (2) therefore give, on any fixed line \(\operatorname{Re}\zeta=z\),
\[
\frac{\mathcal M_c(a,g)}
{\Gamma(ac)\,2\pi^{c/2}}
=\frac1{2\pi}\int_{\mathbb R}
p(z+it)e^{cm(z+it)}J_{c,a,g}(z+it)\,dt.
\tag{11}
\]

## A cold carrier at the reflected tilt

The established vacuum saddle obeys
\[
1.00373<z_v<1.00374,\qquad
\beta_v=2\pi e^{2m'(z_v)},\qquad
z_v=\mathcal A(\beta_v),
\]
\[
\mathcal A(\beta)=1+4\beta S(\beta),\qquad
S(\beta)=\sum_{n\ge1}\frac n{e^{n\beta}-1}.
\tag{12}
\]
The elementary bounds in the envelope note sharpen its temperature bracket to
\[
9.1<\beta_v<9.3.
\tag{13}
\]
For explicit arithmetic, \(e^{9.1}<9500\) gives
\(\mathcal A(9.1)-1>36.4/9500>0.00374\).
Writing \(r=1/10500\), the inequalities \(e^{9.3}>10500\) and
\(\sigma_1(n)\le n^2\) give
\(\mathcal A(9.3)-1<37.2r(1+r)/(1-r)^3<0.00373\).
The two exponential comparisons follow from their rational Taylor polynomials through degree \(40\); for the upper comparison the remaining tail is at most its first term divided by \(1-9.1/42\).
In particular
\[
v=m''(z_v)>0,\qquad
\kappa_v=-2\beta_v\mathcal A'(\beta_v)>0.
\]
Choose
\[
\varepsilon_g=\frac1{100000},\qquad
h=4\pi^2\varepsilon_g<\frac1{2500},\qquad
g=g_*=\frac1{12}+\varepsilon_g,
\]
\[
\beta_r=\frac{4\pi^2}{\beta_v},\qquad
a=\frac{\beta_v}{12}-\varepsilon_g\beta_r>0,\qquad
z_0=-z_v,
\]
\[
q=a+\frac{1-z_v}{2}
=\frac{\beta_v}{12}
-\frac h{\beta_v}-2\beta_v S(\beta_v).
\tag{14}
\]
The resulting parameters satisfy
\[
\frac34<q<\frac{31}{40},\qquad
2<\alpha:=z_v+1<2.005.
\tag{15}
\]

To transform (10), put \(\sigma=s/c\), replace \(\sigma\) by \(-\sigma\), and use
\[
\mathcal D(\beta)^2
=\frac{2\pi}{\beta}
\exp\!\left(\frac{\beta-4\pi^2/\beta}{12}\right)
\mathcal D(4\pi^2/\beta)^2.
\tag{16}
\]
With \(\beta=2\pi e^{2\sigma}\) now denoting the dual temperature, this yields the exact formula
\[
\boxed{
J_{c,a,g}(z_0+it)
=c(2\pi)^{-ac}\int_{\mathbb R}
A_*(\beta)
\exp\left\{c\left[
\Psi(\sigma)+it\sigma\right]\right\}\,d\sigma,
}
\tag{17}
\]
\[
\Psi(\sigma)=q\log\frac{\beta}{2\pi}
-\frac{\beta}{12}-\frac h\beta+2L(\beta),
\qquad L=\log\mathcal D,
\]
\[
A_*(\beta)=
\left(\frac{\beta}{2\pi}\right)^{-1}
\exp\!\left(\frac{\beta-4\pi^2/\beta}{12}\right)
e^{-2L(\beta)}.
\tag{18}
\]
This amplitude is positive on the real axis and independent of \(c\).

The phase is strictly concave as a function of \(\sigma\). Indeed
\[
\Psi''(\sigma)
=-\frac{\beta}{3}-\frac{4h}{\beta}
+8\beta\bigl(S(\beta)+\beta S'(\beta)\bigr)<0,
\tag{19}
\]
because each summand of \(\beta S(\beta)\) is strictly decreasing.
Its unique real maximum is at \(\beta=\beta_v\), by (14). Write
\[
\sigma_v=\frac12\log\frac{\beta_v}{2\pi},
\qquad k=\Psi(\sigma_v),\qquad
\kappa=-\Psi''(\sigma_v)
=\kappa_v+\frac{\beta_v}{3}+\frac{4h}{\beta_v}>0.
\tag{20}
\]
The derivative of the carrier's logarithmic saddle value with respect to \(\zeta\) is \(\sigma_v\). This cancels \(m'(z_0)=-\sigma_v\), so the joint inverse integral (11) has a real stationary point at \(z_0\).

## Global localization

For \(t\ge0\), set
\[
\theta=\arctan(t/\alpha),\qquad
D_\alpha(t)=\frac{t\theta}{2}
+\frac{\alpha}{2}\log\cos\theta.
\tag{21}
\]
The fixed negative shell in (1) satisfies
\[
|w_s(u)|\cosh(z_vu)
\le\frac{49}{50}\frac{e^{-\alpha u}}{2u^2}.
\]
The positive shell only improves the real Fourier loss. Hence
\[
\operatorname{Re}\{m(z_0+it)-m(z_0)\}
\le\frac{49}{50}D_\alpha(t).
\tag{22}
\]

Rotate the temperature contour in (17) to
\(\beta=\rho e^{i\theta}\). The complex eta logarithm is analytic on the right half-plane. For each fixed \(\theta<\pi/2\), its hot and cold endpoint decay permits this rotation. Define
\[
K_\theta=\sup_{\rho>0}
\left[
q\log\frac{\rho}{2\pi}
-\frac{\rho\cos\theta}{12}
-\frac{h\cos\theta}{\rho}
+2\operatorname{Re}L(\rho e^{i\theta})
\right].
\tag{23}
\]
The [gamma eta envelope](gamma-eta-envelope.md) proves
\[
K_\theta-k-\frac{t\theta}{2}
+\frac{49}{50}D_\alpha(t)
\le
\begin{cases}
-\theta^2/50,&0\le\theta\le1/10,\\[2pt]
-9/40000,&1/10\le\theta<\pi/2.
\end{cases}
\tag{24}
\]
For \(t\ge\alpha\), its upper bound is also at most \(-t/200\).
Thus the estimate controls every frequency and the unbounded frequency tail.

For completeness, the rotating amplitude introduces only a harmless prefactor. Split the exponent as \(c=(c-2)+2\). The absolute integral of
\(A_*(\beta)e^{2\Psi(\beta)}\) on the ray is bounded by
\[
C(\cos\theta)^{-(2q-1)}.
\tag{25}
\]
To see this, put \(x=\rho\cos\theta\). The exact product remaining after the split is
\[
\left(\frac{\rho}{2\pi}\right)^{2q-1}
\exp\!\left[
-\frac{x}{12}
-\left(\frac{\pi^2}{3}+2h\right)
\frac{\cos^2\theta}{x}
\right]|\mathcal D(\rho e^{i\theta})|^2
\frac{dx}{2x}.
\]
For \(x\le1\), use the modular height bound
\[
|\mathcal D(\beta)|^2
\le\frac35\sqrt{\frac{2\pi}{x}}\,e^{x/12},
\]
proved in the envelope note. Since \(q>3/4\), the residual power
\(x^{2q-5/2}\) is integrable at zero even after its additional exponential damping is dropped. For \(x\ge1\), the elementary product bound and \(e^{-x/12}\) give an integrable bound at infinity. This proves (25).

The trial ray point \(x=12q\) gives
\[
K_\theta\ge-C+q\log\sec\theta.
\tag{26}
\]
The real carrier has its positive real Laplace asymptotic, of size
\(\sqrt c(2\pi)^{-ac}e^{ck}\). Combining (25) and (26) with the exponent split consequently gives
\[
\left|
e^{c[m(z_0+it)-m(z_0)]}
\frac{J_{c,a,g}(z_0+it)}{J_{c,a,g}(z_0)}
\right|
\le C\sqrt c\,e^{-c\ell(t)},
\tag{27}
\]
where \(\ell(t)>0\) for \(t\ne0\), \(\ell(t)\ge C_1t^2\) near zero, and
\(\ell(t)\ge |t|/200\) for \(|t|\ge\alpha\).
All constants are fixed before \(c\to\infty\). This justifies localization of the actual inverse integral, including every polynomial multiplier. No positivity of a tilted signed measure is used.

## The actual average sign

Local analytic saddle expansion of (17) gives a carrier variance
\(1/\kappa\). The joint variance in (11) is therefore
\[
v+\frac1\kappa>0.
\]
The global bound (27) makes the exterior exponentially smaller and permits termwise local Gaussian expansion. When \(p(z_v)\ne0\), the result is
\[
\boxed{
\frac{\mathcal M_c(a,g_*)}
{\Gamma(ac)\,2\pi^{c/2}(2\pi)^{-ac}}
\sim
\frac{A_*(\beta_v)\,p(-z_v)}
{\sqrt{1+v\kappa}}\,
e^{c[m(z_v)+k]}.
}
\tag{28}
\]
Every factor other than \(p(-z_v)\) is positive. In contrast, the previously proved complete-vacuum asymptotic has sign \(p(z_v)\). Oddness gives
\[
p(-z_v)=-p(z_v).
\tag{29}
\]
Thus a positive vacuum forces a strictly negative positive-weight average supported on \(\Delta>g_*c\). This proves the assertion for all fixed multipliers nonzero at the vacuum saddle, including every shifted cubic with \(r>z_v\).

The use of a positive energy average is essential to this conclusion. The reflected point-primary carrier amplifies a shell resonance, but the carrier in (17) has a different curvature and the global estimate (24). Equation (28) is an actual sign statement about an integral of primary actions, rather than an inference from the location of a formal saddle.

## A multiplier vanishing at the vacuum saddle

The remaining polynomial cases can also be covered.
Suppose first that \(p\) has even order \(2j\) at \(z_v\):
\[
p(z_v+\xi)=r\,\xi^{2j}+O(\xi^{2j+1}),\qquad r\ne0.
\tag{30}
\]
For a localized inverse integral with carrier curvature \(K>0\), the first nonzero Gaussian term multiplies its positive leading factor by
\[
c^{-j}(-1)^j(2j-1)!!
\left(\frac{K}{1+vK}\right)^j
\]
times the corresponding Taylor coefficient of \(p\).
This follows directly by integrating \((it)^{2j}\) against the joint Gaussian; all lower polynomial terms vanish.
Oddness makes that Taylor coefficient at \(-z_v\) equal to \(-r\). Applying the formula to the vacuum with \(K=\kappa_v\) and to the average with \(K=\kappa\) shows that their first nonzero asymptotic signs are opposite. The coefficient cannot vanish. This settles every even-order zero, including \(j=0\).

If the order of the zero at \(z_v\) is odd, one can instead vary the positive gamma shape slightly. Let \(u\) be real and close to \(z_v\), and put
\[
b(u)=2\pi e^{2m'(u)},\qquad
q(u)=\frac{b(u)}{12}-\frac h{b(u)}
-2b(u)S(b(u)),
\]
\[
a(u)=q(u)+\frac{u-1}{2}.
\tag{31}
\]
Use the same \(g_*\) and tilt \(z=-u\). Equations (17)–(20) then hold with the real saddle at \(b(u)\), and the joint phase is stationary there because
\[
m'(-u)=-\frac12\log\frac{b(u)}{2\pi}.
\]
All strict parameter bounds used in (15), (22), and (24) hold in a sufficiently small fixed neighborhood of \(z_v\), as do \(a(u)>0\) and \(m''(u)>0\). The actual averaged action thus has sign \(p(-u)\) for every fixed nearby \(u\) at which \(p(-u)\ne0\). An odd-order zero changes that sign across \(u=z_v\). Choose the side on which it is negative. This yields a negative positive-weight average above \(g_*c\), independently of the vacuum's lower-order asymptotic.

Every nonzero polynomial has a finite order at \(z_v\). These two cases prove the stated obstruction for every fixed nonzero odd polynomial.

## Scope

The conclusion concerns one completely specified signed compact law and fixed finite odd differential multipliers. It includes all fixed shifted cubics, rather than only the candidate with \(r=1.0045\). It also covers all real central charges in the large-\(c\) limit, using the exact complete vacuum and the full unbounded primary half-line.

The fatal primary supplied by the average need not be at the reflected point-primary slope, and its location is not computed here. The result does not exclude central-charge-dependent multipliers, central-charge-dependent dilation laws, or another signed law. It does not by itself exclude this family at every threshold below \(1/6\), and it changes neither the established universal spectral bound nor the unresolved value of \(\gamma_{\mathbb Z}\).

Only the new scalar constants in the envelope proof require finite arithmetic checks. No old certificate was rerun and no broad parameter search was used for this result.
