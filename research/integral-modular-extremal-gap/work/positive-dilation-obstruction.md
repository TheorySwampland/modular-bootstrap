# Positive dilation obstruction

Date: 2026-10-20. Status: an actual asymptotic sign obstruction for the dressed Gaussian–eta family with a fixed nonnegative dilation law and any nonzero fixed odd polynomial. A nonvanishing multiplier or an even-order multiplier zero gives opposite vacuum and reflected-primary signs; an odd-order zero forces a negative primary in a neighboring interval. No numerical calculation is used.

The [entry](../ENTRY.md) was read in full. The family, its canonical crossing identity, and absolute interchange are defined in [Mellin transfer and the complete Virasoro vacuum](mellin-transfer-obstruction.md). The result below concerns nonnegative dilation laws. It does not settle the signed law used in the cited high dimensional construction.

## Family

Let \(W\) be a nonzero finite nonnegative measure with compact support in \((0,\infty)\), fixed as \(c\to\infty\). Put
\[
m(z)=\int_0^\infty(\cosh(uz)-1)\,dW(u).
\tag{1}
\]
Let \(\nu_c\) be the symmetric compound Poisson probability measure satisfying
\[
\int_{\mathbb R}e^{zs}\,d\nu_c(s)=e^{cm(z)}.
\tag{2}
\]
Equivalently, its jump intensity is \(c\,dW(u)/2\) at each of \(u\) and \(-u\). Formula (2) holds for every complex \(z\).

Fix a nonzero real odd polynomial \(p\), independently of \(c\). With
\[
\beta(s)=2\pi e^{2s/c},
\qquad
D_c(e^{-\beta})=\prod_{n\ge1}(1-e^{-n\beta})^{2(c-1)},
\]
define
\[
F_{c,p}(\Delta)
=2\pi^{c/2}\int
p(\partial_s)
\left[e^sD_c(e^{-\beta(s)})e^{-\beta(s)\Delta}\right]
\,d\nu_c(s),
\tag{3}
\]
\[
V_{c,p}
=2\pi^{c/2}\int
p(\partial_s)
\left[e^sD_c(e^{-\beta(s)})
(1-e^{-\beta(s)})^2\right]
\,d\nu_c(s).
\tag{4}
\]
The derivative acts on the bracket. The full vacuum is
\[
V_{c,p}=F_{c,p}(0)-2F_{c,p}(1)+F_{c,p}(2).
\tag{5}
\]
For every fixed polynomial degree, the absolute interchange proof in the companion note extends by replacing its derivative order three with \(\deg p\). Symmetry of \(\nu_c\) and oddness of \(p\) therefore give the exact canonical modular functional identity.

## Theorem

Define
\[
S(\beta)=\sum_{n\ge1}\frac{n}{e^{n\beta}-1},
\qquad
A(\beta)=1+4\beta S(\beta),
\qquad
\beta(z)=2\pi e^{2m'(z)}.
\tag{6}
\]
There is a unique solution of
\[
z_v=A(\beta(z_v)).
\tag{7}
\]
It satisfies
\[
1<z_v<\frac{\pi}{3},
\qquad
\beta_v:=\beta(z_v)>2\pi.
\tag{8}
\]
Put
\[
t_v=\frac{\beta_v}{2\pi},
\qquad
\gamma_{\mathrm{ref}}=\frac{1+t_v^2}{12}>\frac16.
\tag{9}
\]
If \(p(z_v)\ne0\), then, for every sufficiently large \(c\),
\[
\boxed{
\operatorname{sgn}V_{c,p}=\operatorname{sgn}p(z_v),
\qquad
\operatorname{sgn}F_{c,p}(\gamma_{\mathrm{ref}}c)
=-\operatorname{sgn}p(z_v).
}
\tag{10}
\]
When \(p(z_v)\ne0\), this family cannot have both a positive complete vacuum and a nonnegative primary action on a halfline beginning at or below \(\gamma_{\mathrm{ref}}c\).

More generally, **every nonzero fixed odd polynomial is obstructed**: there are no thresholds \(\Delta_c^*\) with
\[
\limsup_{c\to\infty}\frac{\Delta_c^*}{c}<\gamma_{\mathrm{ref}}
\tag{10a}
\]
for which \(V_{c,p}>0\) and \(F_{c,p}(\Delta)\ge0\) for all \(\Delta\ge\Delta_c^*\), for every sufficiently large \(c\). This includes every asymptotic threshold slope at or below \(1/6\). The extension to multiplier zeros is proved below.

The theorem does not cover a polynomial degree or a dilation law that varies with \(c\).

## Phase and reflection

Write
\[
L(\beta)=\log\prod_{n\ge1}(1-e^{-n\beta}),
\qquad
\sigma=\frac{s}{c},
\qquad
\beta=2\pi e^{2\sigma}.
\]
At a primary dimension \(\Delta=\gamma c\), the bracket in (3) is exactly
\[
e^{c\Phi_\gamma(\sigma)}a_0(\beta),
\qquad
\Phi_\gamma(\sigma)=\sigma+2L(\beta)-\gamma\beta,
\qquad
a_0(\beta)=e^{-2L(\beta)}>0.
\tag{11}
\]
The full vacuum bracket is
\[
e^{c\Phi_0(\sigma)}a_v(\beta),
\qquad
a_v(\beta)=e^{-2L(\beta)}(1-e^{-\beta})^2
=\prod_{n\ge2}(1-e^{-n\beta})^{-2}>0.
\tag{12}
\]
In particular, the vacuum amplitude retains both null factors.

The phase derivatives are
\[
\Phi_\gamma'(\sigma)=A(\beta)-2\gamma\beta,
\]
\[
\Phi_\gamma''(\sigma)
=8\beta\bigl(S(\beta)+\beta S'(\beta)\bigr)-4\gamma\beta<0
\qquad(\gamma\ge0).
\tag{13}
\]
The strict inequality follows term by term because
\[
\frac{d}{d\beta}\frac{\beta n}{e^{n\beta}-1}<0.
\]
Thus every relevant phase is strictly concave.

The eta transformation, with \(\beta'=4\pi^2/\beta\), gives
\[
2L(\beta)
=2L(\beta')-\log\frac{\beta}{2\pi}
+\frac{\beta-\beta'}{12}.
\tag{14}
\]
Differentiating in \(\sigma\) yields
\[
\boxed{A(\beta)+A(\beta')=\frac{\beta+\beta'}6.}
\tag{15}
\]
In particular \(A(2\pi)=\pi/3\). The function \(A\) is strictly decreasing from \(+\infty\) to \(1\).

Because \(W\) is nonnegative and nonzero, \(m'\) is strictly increasing, odd, and positive on \((0,\infty)\). Hence \(\beta(z)\) is strictly increasing. The function \(A(\beta(z))-z\) is strictly decreasing; at \(z=1\) it is positive, whereas at \(z=\pi/3\) it is negative. This proves (7) and (8).

Set
\[
\sigma_v=m'(z_v),\qquad
\beta_v'=\frac{4\pi^2}{\beta_v}.
\]
Oddness of \(m'\) gives \(m'(-z_v)=-\sigma_v\). Equations (7), (9), and (15) imply
\[
\Phi_{\gamma_{\mathrm{ref}}}'(-\sigma_v)
=A(\beta_v')-2\gamma_{\mathrm{ref}}\beta_v'
=-z_v.
\tag{16}
\]
The vacuum saddle and this primary saddle therefore have opposite values of \(z\). The sign conclusion follows once their positive asymptotic prefactors are proved.

## Positive tilted limit

Here is the needed asymptotic estimate, including its domination argument.

For a primary with \(\gamma>0\), let \(z,\sigma\) solve
\[
\sigma=m'(z),\qquad z=\Phi_\gamma'(\sigma).
\]
There is exactly one such solution: \(\Phi_\gamma'(m'(z))-z\) is strictly decreasing from \(+\infty\) to \(-\infty\). Also include the vacuum pair \((\gamma,z,\sigma)=(0,z_v,\sigma_v)\). Let \(a\) denote the appropriate positive amplitude in (11) or (12). Put
\[
\Lambda=m(z)+\Phi_\gamma(\sigma)-z\sigma,
\qquad
v=m''(z)>0.
\tag{17}
\]
Then
\[
\boxed{
\int p(\partial_s)
\left[e^{c\Phi_\gamma(s/c)}a(\beta(s))\right]\,d\nu_c(s)
=e^{c\Lambda}
\left[
\frac{a(\beta(\sigma))p(z)}
{\sqrt{1-v\Phi_\gamma''(\sigma)}}+o(1)
\right].
}
\tag{18}
\]
All quantities inside the square bracket except \(p(z)\) have positive leading values.

To prove this, use the positive probability tilt
\[
d\nu_c^z(s)=e^{zs-cm(z)}\,d\nu_c(s).
\]
If \(S_c\) has this law, its centered characteristic function gives
\[
\frac{S_c-cm'(z)}{\sqrt c}
\ \Longrightarrow\ N(0,m''(z)).
\tag{19}
\]
Indeed, the logarithm of that characteristic function is
\[
c\left[
m\!\left(z+\frac{it}{\sqrt c}\right)
-m(z)-\frac{it}{\sqrt c}m'(z)
\right]\longrightarrow-\frac12m''(z)t^2.
\]
No density or nonlattice hypothesis is needed.

Finite differentiation gives
\[
p(\partial_s)
\left[e^{c\Phi_\gamma(s/c)}a(\beta(s))\right]
=e^{c\Phi_\gamma(s/c)}B_c(s/c),
\]
where, on every compact interval,
\[
B_c(\xi)\longrightarrow
a(2\pi e^{2\xi})p(\Phi_\gamma'(\xi))
\tag{20}
\]
uniformly. Define the nonpositive function
\[
D(\xi)=
\Phi_\gamma(\xi)-\Phi_\gamma(\sigma)-z(\xi-\sigma).
\tag{21}
\]
Strict concavity and \(\Phi_\gamma'(\sigma)=z\) imply \(D(\xi)\le0\), with equality only at \(\xi=\sigma\).

There is a fixed \(c_0\) such that
\[
\sup_{\xi\in\mathbb R,\ c\ge c_0}
e^{cD(\xi)}|B_c(\xi)|<\infty.
\tag{22}
\]
For details, if \(N=\deg p\), logarithmic differentiation of the bracket gives, for \(c\ge2\),
\[
|B_c(\xi)|
\le C\,a(\beta)(1+\beta+\beta^{-1})^N.
\tag{23}
\]
At the hot endpoint, (14) gives
\[
\Phi_\gamma(\xi)
=-\xi-\frac{\pi^2}{3\beta}
+(1/12-\gamma)\beta+O(e^{-4\pi^2/\beta}),
\]
\[
a_0(\beta)\sim\frac{\beta}{2\pi}e^{\pi^2/(3\beta)},
\qquad
a_v(\beta)\sim\frac{\beta^3}{2\pi}e^{\pi^2/(3\beta)}.
\tag{24}
\]
Any \(c_0>1\) absorbs this amplitude growth and every fixed power of \(\beta^{-1}\). At the cold endpoint, the primary has \(\gamma>0\) and
\[
D(\xi)=-\gamma\beta+(1-z)\xi+O(1),
\]
which absorbs every fixed power of \(\beta\). The vacuum instead has
\[
D(\xi)=-(z_v-1)\xi+O(1).
\]
Taking additionally \(c_0(z_v-1)>2N\) proves (22). The remaining compact interval is harmless.

Set \(Y_c=(S_c-c\sigma)/\sqrt c\). On each bounded interval of \(Y_c\), Taylor expansion and (20) give
\[
e^{cD(\sigma+Y_c/\sqrt c)}
B_c(\sigma+Y_c/\sqrt c)
\longrightarrow
a(\beta(\sigma))p(z)
e^{\Phi_\gamma''(\sigma)Y_c^2/2}
\]
uniformly. The bound (22), tightness from (19), and convergence in distribution therefore allow passage to the expectation. The Gaussian expectation is
\[
\mathbb E_{Y\sim N(0,v)}
e^{\Phi_\gamma''(\sigma)Y^2/2}
=\frac1{\sqrt{1-v\Phi_\gamma''(\sigma)}}.
\]
Restoring the exponential tilt proves (18). Applying it to (12) and (16), and using \(p(-z_v)=-p(z_v)\), proves (10).

## Explicit opposite-sign ratio

The comparison can be made more precise. Let
\[
v=m''(z_v),\qquad
H=-\Phi_0''(\sigma_v)>0,\qquad
K_v=1+vH.
\]
The eta identity gives
\[
\Phi_{\gamma_{\mathrm{ref}}}(-\sigma_v)
=\Phi_0(\sigma_v)-\frac{\beta_v}{6},
\]
\[
\Phi_{\gamma_{\mathrm{ref}}}''(-\sigma_v)
=\Phi_0''(\sigma_v)-\frac{2\beta_v}{3}.
\tag{25}
\]
Since \(m\) and \(m''\) are even, (18) consequently yields
\[
\boxed{
\frac{F_{c,p}(\gamma_{\mathrm{ref}}c)}{V_{c,p}}
=-C_W e^{-c\beta_v/6}(1+o(1)),
}
\tag{26}
\]
where
\[
C_W=
\frac{a_0(\beta_v')}{a_v(\beta_v)}
\sqrt{\frac{K_v}{K_v+2v\beta_v/3}}>0.
\tag{27}
\]
The leading ratio is independent of the chosen odd polynomial, subject to \(p(z_v)\ne0\). The offending primary action is exponentially smaller than the vacuum action, but its sign still violates an exact halfline positivity requirement.

## Multiplier zero

An even-order multiplier zero changes the individual signs but preserves their opposition. Suppose
\[
p(z)=(z-z_v)^{2k}r(z),
\qquad k\ge1,\qquad r(z_v)\ne0.
\tag{28}
\]
For a saddle \((z,\sigma)\), write \(H=-\Phi_\gamma''(\sigma)>0\). The extension of (18) to a zero of order \(2k\) is
\[
\boxed{
\begin{aligned}
&\int p(\partial_s)
\left[e^{c\Phi_\gamma(s/c)}a(\beta(s))\right]d\nu_c(s)\\
&\quad=e^{c\Lambda}c^{-k}
\left[
\frac{a(\beta(\sigma))\,r(z)\,(-1)^k(2k-1)!!}
{\sqrt{1+vH}}
\left(\frac{H}{1+vH}\right)^k
+o(1)
\right].
\end{aligned}
}
\tag{29}
\]
Here \(r(z)\) means the coefficient of \((\zeta-z)^{2k}\) in the multiplier at the saddle under consideration.

To obtain (29), use \(p(\partial_s)=(\partial_s-z)^{2k}r(\partial_s)\) and the same positive tilt. In the local coordinate \(Y=(s-c\sigma)/\sqrt c\), conjugation by \(e^{zs}\) turns \(\partial_s-z\) into \(c^{-1/2}\partial_Y\). Consequently the leading normalized integrand is
\[
a(\beta(\sigma))r(z)
\frac{d^{2k}}{dY^{2k}}e^{-HY^2/2}.
\]
For \(Y\sim N(0,v)\), its expectation is
\[
\frac{a(\beta(\sigma))r(z)}
{\sqrt{1+vH}}
(-1)^k(2k-1)!!
\left(\frac{H}{1+vH}\right)^k.
\tag{30}
\]
For example, (30) follows by differentiating at \(x=0\) the Gaussian convolution
\[
\mathbb E e^{-H(Y+x)^2/2}
=(1+vH)^{-1/2}
\exp\!\left(-\frac{Hx^2}{2(1+vH)}\right).
\]

The ordinary weak CLT still suffices. On a fixed neighborhood of the saddle, derivatives of the normalized exponential are bounded, after multiplication by \(c^k\), by a fixed polynomial in \(|Y|\) times \(e^{-hY^2}\), for some \(h>0\). This follows from \(D'(\sigma)=0\), \(D''(\sigma)<0\), and the finite differentiation formula: a term with \(j_1\) first derivatives and \(j\) total factors obeys \(2j-j_1\le 2k\). The first derivatives contribute \(O(|Y|/\sqrt c)\), while all higher derivatives are bounded on this neighborhood. Terms from \(r(\partial_s)-r(z)\) have at least one additional centered derivative and vanish in the limit. Outside the fixed neighborhood, \(D\le-\delta<0\); the additional factor \(c^k\) is absorbed by the exponential bound used in (22). These bounds justify (30) by the same compact convergence and tightness argument as before.

Oddness of \(p\) implies that its coefficient of order \(2k\) at \(-z_v\) is \(-r(z_v)\). The vacuum and reflected-primary curvatures are
\[
H_v=-\Phi_0''(\sigma_v),
\qquad
H_{\mathrm{ref}}=H_v+\frac{2\beta_v}{3}>0.
\]
The common factor \((-1)^k\) in (29) therefore changes both signs together. In particular,
\[
\boxed{
\frac{F_{c,p}(\gamma_{\mathrm{ref}}c)}{V_{c,p}}
=-C_W e^{-c\beta_v/6}
\left[
\frac{H_{\mathrm{ref}}/(1+vH_{\mathrm{ref}})}
{H_v/(1+vH_v)}
\right]^k(1+o(1)).
}
\tag{31}
\]
A double zero can flip the vacuum from negative to positive, but then the reflected primary flips from positive to negative. Every even-order zero is therefore obstructed at the same primary point.

Finally, suppose the zero at \(z_v\) has odd order. It has the same odd order at \(-z_v\), so \(p\) changes sign there. Let \(z_\gamma\) be the unique primary saddle from the preceding section. Implicit differentiation gives
\[
\frac{dz_\gamma}{d\gamma}
=-\frac{2\beta(z_\gamma)}
{1-m''(z_\gamma)\Phi_\gamma''(m'(z_\gamma))}<0.
\tag{32}
\]
Hence primary slopes in every sufficiently small neighborhood of \(\gamma_{\mathrm{ref}}\) give saddle values on both sides of \(-z_v\). Choose a fixed slope in that neighborhood for which \(p(z_\gamma)<0\). Formula (18), now with a nonzero multiplier value, proves that its primary action is strictly negative for every sufficiently large \(c\).

If (10a) holds, the neighborhood can be chosen entirely above \(\Delta_c^*/c\) for all sufficiently large \(c\). This violates the proposed whole-tail positivity condition independently of the vacuum sign. No lower-order vacuum expansion for an odd-order zero is needed.

## Scope

This is a sign theorem for the actual dressed integral, rather than a formal saddle diagnostic. It shows that a fixed positive compound dilation law cannot rescue a gap slope at or below \(1/6\) by changing any nonzero fixed odd multiplier, including one that vanishes at the vacuum saddle. Any improvement through this construction must use additional structure outside the theorem, such as a signed dilation law or a charge-dependent family. Those possibilities remain open.
