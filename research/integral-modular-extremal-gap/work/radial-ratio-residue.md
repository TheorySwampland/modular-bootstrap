# Exact radial ratio and signed residue

For a genuine macroscopic window with \(z<\gamma<\beta\), the ratio of its entire interior formula to the \(\beta\)-window has an exact residue expansion. There is no unknown entire remainder. The expansion becomes absolutely convergent after one constant subtraction, and the actual rational Legendre residual is an absolutely convergent sum over the complete positive spectrum.

The residues have a uniform exponential envelope and a specific oscillatory constraint. They change sign infinitely often. A finite polynomial factor cannot convert this ratio into the positive resolvent used for the first derivative. The remaining estimate must use the correlation of these genuine residues with the actual Padé denominator; a bound for arbitrary signed weights would discard that information.

The [entry](../ENTRY.md) was read in full. This note uses the exact zero theorem in [real-zero.md](real-zero.md), the determinant identity in [window-block-transport.md](window-block-transport.md), and the energy normalization in [macroscopic-window-energy.md](macroscopic-window-energy.md). It changes only this new note and does not claim a full inverse-energy cap.

## Window and coordinate

Keep

$$
\beta=\frac9{25},\qquad
z=\frac7{25},\qquad
c=\frac{51}{200},\qquad
d=\frac1{40},\qquad
b=\frac cd=\frac{51}{5}.
\tag{1}
$$

Let \(\Gamma\Subset(z,\beta)\), \(\gamma\in\Gamma\), \(B=\beta a\), and \(G=\gamma a\). For any scale \(H>0\), write

$$
\lambda_H=4\pi H,\qquad
t_H=\frac EH-1,\qquad
z_H=4\pi\sqrt{H(E-H)},\qquad
j_r(w)=\frac{J_r(\sqrt w)}{(\sqrt w)^r}.
\tag{2}
$$

The functions \(j_r\) are entire, defined by their power series. Put

$$
\begin{aligned}
d_{33}(\lambda)&=I_{33}(\lambda)-I_{34}(\lambda),\\
\alpha(\lambda)&=\frac{d_{33}(\lambda)}
 {I_{32}(\lambda)-I_{33}(\lambda)},\\
A_\lambda(t)&=1-\alpha(\lambda)t^{33},\\
N_\lambda(t)&=\alpha(\lambda)-t^{33}
             -66\alpha(\lambda)\lambda^{-1}t^{32}.
\end{aligned}
\tag{3}
$$

The exact entire interior formula is

$$
\widetilde v_H(E)
=\frac{\lambda_H^{34}}{d_{33}(\lambda_H)}
\left[
A_{\lambda_H}(t_H)j_{34}(z_H^2)
-\frac{N_{\lambda_H}(t_H)}{\lambda_H}j_{33}(z_H^2)
\right].
\tag{4}
$$

Define

$$
\mathcal R_{\gamma,a}(\xi)
=\frac{\widetilde v_G(a(c+d\xi))}
       {\widetilde v_B(a(c+d\xi))}.
\tag{5}
$$

On the physical source and target, \(E<za<G\), so the numerator in (5) is exactly the interior value of the genuine \(\gamma\)-window. Its continuation for \(E>G\) is used only to analyze this ratio. It is not identified there with the globally cut off physical seed.

Let \(E_j(B)>B\) be all the positive zeros of \(\widetilde v_B\), in increasing order, and put

$$
p_{j,a}=\frac{E_j(B)/a-c}{d},\qquad
r_{\gamma,j,a}
=\frac{\widetilde v_G(E_j(B))}
 {ad\,\widetilde v_B'(E_j(B))}.
\tag{6}
$$

Every \(E_j(B)\) is simple for all sufficiently large \(a\). A zero of the numerator at the same point simply gives \(r_{\gamma,j,a}=0\). The remaining denominator zeros are the forced simple zero at \(E=0\) and the finite exceptional zero set represented by \(L_a\) in the existing construction. The forced zero cancels in (5).

Let \(\mathcal A_{\gamma,a}(\xi)\) be the sum of the principal parts of \(\mathcal R_{\gamma,a}\) at the finite exceptional poles. Multiple poles are included with their full principal part. In particular,

$$
L_a\mathcal A_{\gamma,a}
\quad\hbox{is a polynomial of degree at most }\deg L_a-1.
\tag{7}
$$

## No entire remainder

For each fixed sufficiently large \(a\) and each \(z<\gamma<\beta\), one has the exact identity

$$
\boxed{
\mathcal R_{\gamma,a}(\xi)
=\mathcal A_{\gamma,a}(\xi)
+\lim_{M\to\infty}
 \sum_{j=1}^{M}\frac{r_{\gamma,j,a}}{\xi-p_{j,a}}.
}
\tag{8}
$$

The order in (8) is the increasing order of the positive zeros. Convergence is locally uniform off the poles. The series need not converge absolutely in this form.

Here is a direct contour proof. For fixed \(H\), expanding (4) gives the exact large-variable expression

$$
\begin{aligned}
\widetilde v_H(E)
={}&\frac{z_H^{33}}{\lambda_H^{33}d_{33}(\lambda_H)}
\Bigg[
\left(1+\frac{66\alpha\lambda_H}{z_H^2}
       -\frac{\alpha\lambda_H^{66}}{z_H^{66}}\right)J_{33}(z_H)\\
&\hspace{39mm}
+\left(-\frac{\alpha\lambda_H}{z_H}
       +\frac{\lambda_H^{67}}{z_H^{67}}\right)J_{34}(z_H)
\Bigg].
\end{aligned}
\tag{9}
$$

Apparent singularities in (9) are removable; the formula is used only for large \(z_H\). On \(|\arg z_H|\le\pi/2\), the fixed-order Bessel expansion and its error bound give

$$
\widetilde v_H(E)
=C_H z_H^{65/2}
\left[
\cos\left(z_H-\frac{67\pi}{4}\right)
+O_H\left(\frac{e^{|\operatorname{Im}z_H|}}{|z_H|}\right)
\right],
\qquad C_H\ne0.
\tag{10}
$$

The complex-sector expansion and the corresponding derivative expansion are standard; see [DLMF §10.17](https://dlmf.nist.gov/10.17). All constants in this contour argument may depend on the fixed \(a\); the uniform-in-\(a\) residue estimate is proved separately below.

Choose \(R_\ell\to\infty\), spaced by \(\pi\), such that

$$
R_\ell-\frac{67\pi}{4}\in\pi\mathbb Z,
\tag{11}
$$

and use the circles

$$
\mathcal C_\ell:
\quad E=B+\frac{R_\ell^2}{16\pi^2B}e^{i\theta},
\qquad -\pi\le\theta\le\pi.
\tag{12}
$$

On this circle \(z_B=R_\ell e^{i\theta/2}\). There is an absolute \(c_1>0\) such that

$$
\left|
\cos\left(z_B-\frac{67\pi}{4}\right)
\right|
\ge c_1e^{|\operatorname{Im}z_B|}
\tag{13}
$$

for all large \(\ell\). To check (13), if \(|\operatorname{Im}z_B|\ge1\), use
\(\lvert\cos(x+iy)\rvert^2=\cos^2x+\sinh^2y\). If \(|\operatorname{Im}z_B|<1\), then
\(\operatorname{Re}z_B=R_\ell+O(R_\ell^{-1})\), so (11) bounds the real cosine away from zero.

Set \(\delta=\sqrt{G/B}<1\). Uniformly on the right half-circle,

$$
z_G
=\delta\sqrt{z_B^2+16\pi^2B(B-G)}
=\delta z_B+O_{B,G}(R_\ell^{-1}).
\tag{14}
$$

Combining (10), (13), and (14) yields

$$
\left|
\frac{\widetilde v_G(E)}{\widetilde v_B(E)}
\right|
\le C_{B,G}
\exp\left[-(1-\delta)R_\ell
              \left|\sin\frac\theta2\right|\right],
\qquad E\in\mathcal C_\ell.
\tag{15}
$$

In particular, no denominator zero lies on these circles once \(\ell\) is large. For \(E_*\) in any fixed compact set,

$$
\begin{aligned}
\left|
\frac1{2\pi i}\int_{\mathcal C_\ell}
\frac{\widetilde v_G(\zeta)}
     {\widetilde v_B(\zeta)}
\frac{d\zeta}{\zeta-E_*}
\right|
&\le
C_{B,G}\int_{-\pi}^{\pi}
e^{-(1-\delta)R_\ell|\sin(\theta/2)|}\,d\theta\\
&=O_{B,G}(R_\ell^{-1})\longrightarrow0.
\end{aligned}
\tag{16}
$$

The residue theorem now gives (8), including the full finite exceptional principal parts. The large positive zeros have one zero per successive interval between the selected circles, so the contour order is eventually the ordinary increasing-index order. This also follows from the asymptotic in the sign calculation below. Equation (16) rules out a constant term as well as a nonconstant entire remainder.

For applications it is preferable to subtract the value at the regular point \(\xi_*=-b\), corresponding to \(E=0\). Equation (8) becomes

$$
\boxed{
\begin{aligned}
\mathcal R_{\gamma,a}(\xi)
={}&\mathcal R_{\gamma,a}(-b)
 +\mathcal A_{\gamma,a}(\xi)
 -\mathcal A_{\gamma,a}(-b)\\
&+\sum_{j\ge1}r_{\gamma,j,a}
\left[
\frac1{\xi-p_{j,a}}+\frac1{p_{j,a}+b}
\right].
\end{aligned}
}
\tag{17}
$$

This series is absolutely and locally uniformly convergent.

## Uniform residue envelope

For every compact \(\Gamma\Subset(z,\beta)\), there are \(C_\Gamma\) and \(a_\Gamma\) such that

$$
\boxed{
|r_{\gamma,j,a}|
\le \frac{C_\Gamma}{a}
e^{4\pi(\beta-\gamma)a}
\sqrt{1+p_{j,a}}
}
\tag{18}
$$

for every \(a\ge a_\Gamma\), \(\gamma\in\Gamma\), and every positive zero \(j\). This controls the complete unbounded spectrum.

For the proof, use the notation of the exact differential system:

$$
C(\lambda)=\frac{\lambda^{33}}{d_{33}(\lambda)},\qquad
Z=\begin{pmatrix}j_{33}(w)\\ \lambda j_{34}(w)\end{pmatrix},
\qquad U_0=(-N,A),\qquad w=\lambda^2t.
\tag{19}
$$

Write \(\partial_E\widetilde v_B=C V_EZ\). The determinant identity and the positive polynomial estimate from the existing zero theorem are

$$
\det(U_0,V_E)=-\frac{2\pi H_\lambda(t)}t,\qquad
H_\lambda(t)\ge c_2(1+t)^{67},\qquad t\ge0.
\tag{20}
$$

At a positive zero, \(Z=s(A,N)^\mathsf T\), with \(s\ne0\), and hence

$$
|\widetilde v_B'(E_j)|
=2\pi C(\lambda)\frac{H_\lambda(t_j)}{t_j}
\frac{\|Z\|}{\sqrt{A(t_j)^2+N(t_j)^2}}.
\tag{21}
$$

The first positive zero has \(z_B\ge c_3>0\) uniformly in large \(a\): on a fixed small \(w\)-interval, (4) converges after normalization to the nonzero \(j_{34}(w)\). Adjacent Bessel functions have no common positive zero, and their large-argument expansions give

$$
J_{33}(v)^2+J_{34}(v)^2\ge\frac{c_4}{v},
\qquad v\ge c_3.
\tag{22}
$$

The bounded initial interval follows by compactness. Simplicity and the absence of common adjacent zeros are also recorded in [DLMF §10.21](https://dlmf.nist.gov/10.21).

Since \(v=\lambda\sqrt t\),

$$
\|Z\|
\ge c_5(\lambda\sqrt t)^{-67/2}
\min(1,t^{-1/2}),
\qquad
\sqrt{A^2+N^2}\le C_5(1+t)^{33}.
\tag{23}
$$

The fixed-order modified-Bessel asymptotic gives
\(C(\lambda)\asymp\lambda^{69/2}e^{-\lambda}\). Substituting (20) and (23) into (21), and treating \(0<t\le1\) and \(t\ge1\) separately, proves

$$
\boxed{
|\widetilde v_B'(E_j)|
\ge c_6a e^{-4\pi\beta a}
       (1+t_j)^{63/4}.
}
\tag{24}
$$

For the numerator, \(E_j\ge B\) and \(\gamma\in\Gamma\) imply
\(t_G=E_j/G-1\ge\beta/\max\Gamma-1>0\). Formula (4) and
\(|J_r(v)|\le C_r v^{-1/2}\), for these uniformly large real arguments, give

$$
|\widetilde v_G(E_j)|
\le C_\Gamma a e^{-4\pi\gamma a}
          (1+t_G)^{65/4}
\le C_\Gamma a e^{-4\pi\gamma a}
          (1+t_j)^{65/4}.
\tag{25}
$$

Dividing (25) by (24) and then by \(ad\) proves (18).

The already established count

$$
p_{j,a}\asymp1+(j/a)^2
\tag{26}
$$

now also proves the convergence assertion in (17). On any fixed compact set of \(\xi\)'s,

$$
\left|
r_{\gamma,j,a}
\left[\frac1{\xi-p_{j,a}}+\frac1{p_{j,a}+b}\right]
\right|
\le
\frac{C_\Gamma}{a}e^{4\pi(\beta-\gamma)a}
(1+p_{j,a})^{-3/2}.
\tag{27}
$$

The sum of \((1+p_{j,a})^{-3/2}\) is \(O(a)\). Its part with \(p_{j,a}>P\) is \(O(a/(1+P))\), so the regularized spectral tail has the explicit uniform bound

$$
\left|\text{tail in (17) with }p_{j,a}>P\right|
\le
\frac{C_\Gamma e^{4\pi(\beta-\gamma)a}}{1+P}.
\tag{28}
$$

This tail estimate is for the regularized ratio, before applying the growing projection.

## Genuine sign constraint

The window is positive at \(E=B\) for large \(B\), and its positive zeros are simple. Therefore

$$
\operatorname{sgn}\widetilde v_B'(E_j(B))=(-1)^j,
\qquad
\operatorname{sgn}r_{\gamma,j,a}
=(-1)^j\operatorname{sgn}\widetilde v_G(E_j(B)),
\tag{29}
$$

with the second identity interpreted as zero when the numerator vanishes.

More precisely, for fixed \(a\) and \(G<B\), the large-index expansion obtained from (9) and the differentiated Bessel asymptotic is

$$
\begin{aligned}
z_{B,j}&=\pi j+\vartheta_B+O_B(j^{-1}),\\
r_{\gamma,j,a}
&=\mathcal K_{B,G}\,j\,(-1)^j
\cos\left(\pi\sqrt{G/B}\,j+\vartheta_{B,G}\right)
+O_{B,G}(1),
\qquad \mathcal K_{B,G}\ne0.
\end{aligned}
\tag{30}
$$

A fixed integer shift in the enumeration is absorbed in the constants. The first line follows because the leading term of (9) is \(J_{33}(z_B)\), with the next term of relative order \(z_B^{-1}\). In the numerator,
\(z_G=\sqrt{G/B}\,z_B+O_{B,G}(z_B^{-1})\). The derivative in physical energy contributes \(dz_B/dE=8\pi^2B/z_B\); consequently the residue has the linear prefactor \(j\) in the second line.

The sequence in (30) has infinitely many positive and infinitely many negative entries. Indeed, its leading oscillation is
\(\cos(\pi(1+\sqrt{G/B})j+\vartheta_{B,G})\). For an irrational frequency this sequence is dense in its phase circle. For a rational frequency it is a nonconstant periodic cosine with zero average and therefore takes both signs. The exceptional possibility of a cosine identically zero would require frequency \(0\) or \(\pi\) modulo \(2\pi\), which \(0<\sqrt{G/B}<1\) excludes.

Thus neither a fixed-degree polynomial nor any real polynomial of finite degree at each fixed \(a\) can make all sufficiently distant residues have one sign: its value has a constant sign for sufficiently large positive \(p\). This does not preclude using the oscillatory sequence in a signed spectral argument. It does preclude treating this window ratio as the positive logarithmic-derivative resolvent after another finite polynomial sign correction.

Equation (30) also explains the conditional convergence in (8): its summand has a nonzero-frequency cosine divided by \(j\), plus an absolutely summable remainder.

## Exact rational projection

Let \(D_a\) be the actual denominator in (21) of [window-block-transport.md](window-block-transport.md):

$$
D_a(\xi)=
L_a(\xi)\mathcal P_\Lambda(t(\xi))
t(\xi)^K Q_{m,a}(\xi),
\qquad
n=m+\deg L_a+2K+68.
\tag{31}
$$

In particular, \(n\ge\deg D_a\), and \(L_a\) removes every finite exceptional principal part. Define

$$
\mathscr L_a F
=F-\frac{\Pi_n(D_aF)}{D_a},
\qquad
F_p(\xi)=\frac1{\xi-p},
\tag{32}
$$

where \(\Pi_n\) is ordinary Legendre projection on \([-1,1]\). Applying (32) to the normally convergent series (17) gives

$$
\boxed{
\mathscr L_a\mathcal R_{\gamma,a}(\xi)
=
\sum_{j\ge1}r_{\gamma,j,a}
\frac{D_a(p_{j,a})}{D_a(\xi)}
\left[F_{p_{j,a}}(\xi)-\Pi_nF_{p_{j,a}}(\xi)\right].
}
\tag{33}
$$

All constants and finite exceptional principal parts are removed exactly. The identity uses the complete actual discrete spectrum. There is no truncation error and no additional analytic term.

For \(\xi=-u=-\cosh g\) on the retained source, the exact kernel is

$$
F_p(-u)-\Pi_nF_p(-u)
=(-1)^n\frac{n+1}{u+p}
\left[
P_{n+1}(u)Q_n^{\mathrm{Leg}}(p)
+P_n(u)Q_{n+1}^{\mathrm{Leg}}(p)
\right].
\tag{34}
$$

The bracket is positive. Its uniform bound from the positive Legendre integral representation is

$$
|F_p(-u)-\Pi_nF_p(-u)|
\le
C\sqrt{n+1}\,
\frac{e^{ng}}{(1+p)^2\varphi(p)^n},
\qquad
\varphi(p)=p+\sqrt{p^2-1}.
\tag{35}
$$

For each fixed \(a\), \(|D_a(p)|\le C_a(1+p)^{\deg D_a}\). Equations (18), (26), and (35) therefore bound the absolute summand in (33), uniformly on the retained source, by a fixed-\(a\) constant times

$$
(1+p_{j,a})^{\deg D_a-n-3/2}.
\tag{36}
$$

This is summable already when \(n=\deg D_a\). Hence the projected series (33) is absolutely and uniformly convergent on the full retained source. The actual extra degree \(n-\deg D_a\ge K\) gives additional decay at infinity, but is not needed merely for this convergence.

## Uniform vertical contour

There is a concrete vertical contour on which the full ratio admits its expected action bound with only a polynomial prefactor. Set

$$
\zeta=\frac{21}{20}+iy,\qquad
x=c+d\zeta=\frac9{32}+\frac{i y}{40},
\qquad y\in\mathbb R.
\tag{36a}
$$

Uniformly for \(\gamma\in[.28,.29]\), all real \(y\), and all sufficiently large \(a\),

$$
\boxed{
\left|
\frac{\widetilde v_{\gamma a}(ax)}
     {\widetilde v_{\beta a}(ax)}
\right|
\le Ca^C
\exp\left\{
4\pi a\left[
\beta-\gamma+
\operatorname{Re}\sqrt{\gamma(\gamma-x)}
-\operatorname{Re}\sqrt{\beta(\beta-x)}
\right]\right\}.
}
\tag{36b}
$$

Square roots have nonnegative real part; the real part in (36b) is continuous through the numerator turning point. The \(\beta\)-denominator has no zero on this contour for all sufficiently large \(a\). In particular,

$$
\left|L_a(\zeta)
\frac{\widetilde v_{\gamma a}(ax)}
     {\widetilde v_{\beta a}(ax)}\right|
\le Ca^C(1+|y|)^{68}
\exp\left\{
4\pi a\left[
\beta-\gamma+
\operatorname{Re}\sqrt{\gamma(\gamma-x)}
-\operatorname{Re}\sqrt{\beta(\beta-x)}
\right]\right\}.
\tag{36c}
$$

Thus this line does not require a lower bound near an uncanceled exceptional zero. Its exact location avoids every limiting exceptional zero.

To prove the denominator estimate, set

$$
q=\sqrt{1-x/\beta},\qquad
\operatorname{Re}(q^2)=\frac7{32},\qquad
\operatorname{Re}q>0,\qquad
|\arg q|<\frac\pi4,\qquad
|q|\ge\sqrt{\frac7{32}}.
\tag{36d}
$$

Formula (4), written with modified Bessel functions, is exactly

$$
\widetilde v_B(ax)
=\frac{q^{-34}I_{33}(\lambda q)}{d_{33}(\lambda)}
\mathcal T_\lambda(q),
\tag{36e}
$$

where

$$
\mathcal T_\lambda(q)
=(1+\alpha q^{66})
 \frac{I_{34}(\lambda q)}{I_{33}(\lambda q)}
-\alpha q-q^{67}
+\frac{66\alpha}{\lambda}q^{65}.
\tag{36f}
$$

The fixed-order expansion in the sector \(|\arg q|\le\pi/4\), with its uniform error bound, gives

$$
\begin{aligned}
\mathcal T_\lambda(q)
&=\mathcal T_0(q)
+O\!\left(\lambda^{-1}(1+|q|)^{66}\right),\\
\mathcal T_0(q)
&=1+\frac{67}{65}q^{66}
  -\frac{67}{65}q-q^{67}.
\end{aligned}
\tag{36g}
$$

This error bound is uniform on the whole unbounded curve (36d), not only on compact sets. Indeed,
\(I_{34}(\lambda q)/I_{33}(\lambda q)=1+O((\lambda|q|)^{-1})\),
\(\alpha=67/65+O(\lambda^{-1})\), and \(|q|\) is bounded below. The required expansion is [DLMF §10.40](https://dlmf.nist.gov/10.40).

The polynomial \(-\mathcal T_0=P\) has all its roots on the unit circle, as proved in [rational-pole.md](rational-pole.md). None lies on (36d). Otherwise \(|q|=1\) and \(\operatorname{Re}(q^2)=7/32\) would imply

$$
16q^4-7q^2+16=0.
\tag{36h}
$$

This quartic and the integer polynomial

$$
65P(q)=65q^{67}-67q^{66}+67q-65
\tag{36i}
$$

are relatively prime. An exact short check uses reduction modulo \(3\), which preserves both degrees:

$$
\begin{aligned}
16q^4-7q^2+16&\equiv(q^2+1)^2,\\
65P(q)&\equiv(q+1)(2q^{66}+1)
\equiv2(q+1)\pmod{q^2+1}.
\end{aligned}
\tag{36j}
$$

Since \(q^2+1\) and \(q+1\) are relatively prime over \(\mathbb F_3\), the assertion follows. Compactness on a bounded part of (36d), followed by the leading coefficient at infinity, now gives

$$
|\mathcal T_0(q)|\ge c(1+|q|)^{67}.
\tag{36k}
$$

Equation (36g) transfers this lower bound to \(\mathcal T_\lambda\), uniformly on the full curve, once \(a\) is large.

Also uniformly on this curve,

$$
\left|\frac{I_{33}(\lambda q)}{d_{33}(\lambda)}\right|
\asymp
\lambda |q|^{-1/2}
e^{\lambda(\operatorname{Re}q-1)}.
\tag{36l}
$$

Using \(|q|\asymp(1+|y|)^{1/2}\), equations (36e), (36k), and (36l) prove

$$
|\widetilde v_B(ax)|
\ge
ca(1+|y|)^{65/4}
\exp\left\{4\pi a
\left[\operatorname{Re}\sqrt{\beta(\beta-x)}-\beta\right]\right\}.
\tag{36m}
$$

For the numerator, the same sector expansion gives, on \(|y|\ge1\), the upper bound

$$
|\widetilde v_{\gamma a}(ax)|
\le
Ca(1+|y|)^{65/4}
\exp\left\{4\pi a
\left[\operatorname{Re}\sqrt{\gamma(\gamma-x)}-\gamma\right]\right\},
\qquad \gamma\in[.28,.29].
\tag{36n}
$$

On \(|y|\le1\), the entire quotient representation gives this bound with \(a\) replaced by a fixed power of \(a\), uniformly even at \(x=\gamma\). For example, the integral representation of \(I_r(w)/w^r\) bounds its modulus by a constant times \(e^{|\operatorname{Re}w|}\); all remaining factors in (4) are fixed powers of \(a\) and bounded functions of \(x,\gamma\). Division by (36m) proves (36b). Finally, the degree and uniform root bound for \(L_a\) give \(|L_a(\zeta)|\le C(1+|y|)^{68}\), proving (36c).

The action difference on the right side of (36b) also supplies decay at the two infinite ends. Uniformly for \(\gamma\in[.28,.29]\),

$$
\operatorname{Re}\sqrt{\gamma(\gamma-x)}
-\operatorname{Re}\sqrt{\beta(\beta-x)}
=-(\sqrt\beta-\sqrt\gamma)\sqrt{\frac{d|y|}{2}}
+O(|y|^{-1/2}).
\tag{36o}
$$

Thus every fixed polynomial factor in \(|y|\), including (36c), is integrable against this exponential at infinity. The growing Padé and Legendre factors require their separate explicit exponent bounds; they are not absorbed into the prefactor.

## Uniform parabolic contour

The same action estimate holds on the contour

$$
\zeta(y)=\frac72-\frac{y^2}{5}+iy,\qquad
x(y)=c+d\zeta(y)
=\frac{137}{400}-\frac{y^2}{200}+\frac{iy}{40},
\qquad y\in\mathbb R,
\tag{36p}
$$

uniformly for \(\gamma\in[.28,\gamma_*]\), where
\(\gamma_*=1503/5000=.3006\):

$$
\boxed{
\left|
\frac{\widetilde v_{\gamma a}(ax(y))}
     {\widetilde v_{\beta a}(ax(y))}
\right|
\le Ca^C
\exp\left\{
4\pi a\left[
\beta-\gamma+
\operatorname{Re}\sqrt{\gamma(\gamma-x(y))}
-\operatorname{Re}\sqrt{\beta(\beta-x(y))}
\right]\right\}.
}
\tag{36q}
$$

Here the denominator is again uniformly separated from zero in the normalized characteristic. Multiplying the ratio by \(L_a(\zeta(y))\) costs at most
\(C(1+|y|)^{136}\).

For completeness, the exact separation argument is as follows. The denominator variable satisfies

$$
q^2=1-\frac{x(y)}{\beta}
=\frac7{144}+\frac{y^2}{72}-\frac{5iy}{72},
\qquad
|\arg q|<\frac\pi4,\qquad
|q|\asymp1+|y|.
\tag{36r}
$$

If a root of \(\mathcal T_0\) lay on this curve, then \(|q|=1\). Put \(w=q^2\). Eliminating the real parameter \(y\) gives

$$
w+w^{-1}
=\frac7{72}-\frac{36}{25}(w-w^{-1})^2,
\tag{36s}
$$

and consequently

$$
\mathcal G(q)
=2592q^8+1800q^6-5359q^4+1800q^2+2592=0.
\tag{36t}
$$

Let
\(\mathcal F(q)=65\mathcal T_0(q)
=65+67q^{66}-67q-65q^{67}\).
Modulo \(3\), one has
\(\mathcal G\equiv-q^4\), while both the leading coefficient and the constant coefficient of \(\mathcal F\) are nonzero. Therefore the resultant of \(\mathcal F,\mathcal G\) is nonzero modulo \(3\): reduction preserves the degree of \(\mathcal F\), and the degree drop of \(\mathcal G\) contributes only a nonzero power of that leading coefficient. The remaining resultant with \(-q^4\) is nonzero because \(\mathcal F(0)\ne0\).

Thus \(\mathcal T_0\) has no zero on (36r). Compactness and its nonzero leading coefficient again give
\(|\mathcal T_0(q)|\ge c(1+|q|)^{67}\) on the whole unbounded curve. The uniform error (36g) transfers this to \(\mathcal T_\lambda\).
Equations (36e) and (36l) now give

$$
|\widetilde v_B(ax(y))|
\ge ca(1+|y|)^{65/2}
\exp\left\{
4\pi a[
\operatorname{Re}\sqrt{\beta(\beta-x(y))}-\beta]
\right\}.
\tag{36u}
$$

For \(|y|\ge4\), the numerator variable
\(\sqrt{1-x(y)/\gamma}\), uniformly over \(\gamma\in[.28,\gamma_*]\), lies in a fixed closed sector strictly inside \(|\arg q|<\pi/2\), is bounded away from zero, and has modulus comparable to \(1+|y|\). The same Bessel expansion gives the corresponding numerator upper bound with the factor \(Ca(1+|y|)^{65/2}\). For \(|y|\le4\), the entire Bessel-quotient integral estimate used after (36n) supplies a fixed polynomial in \(a\). Division proves (36q). The bound on \(L_a\) follows from its degree at most \(68\), its uniformly bounded roots, and \(|\zeta(y)|\asymp1+y^2\).

At infinity,

$$
\operatorname{Re}\sqrt{\gamma(\gamma-x(y))}
-\operatorname{Re}\sqrt{\beta(\beta-x(y))}
=-\frac{\sqrt\beta-\sqrt\gamma}{\sqrt{200}}|y|
+O(|y|^{-1}),
\tag{36v}
$$

uniformly on the indicated \(\gamma\)-interval. This gives exponential decay in \(a|y|\) at both ends and controls every fixed polynomial prefactor. As for the vertical line, the growing Padé and projection factors must retain their own explicit exponent bounds.

## Energy interface

For each compact \(\Gamma\Subset(z,\beta)\), the genuine compressed window satisfies

$$
Q(G_\gamma)
=\exp[-8\pi\gamma a+O_\Gamma(\log a)],
\qquad
G_\gamma=\mathbf1_{\Omega_{\beta a}}V_{\gamma a},
\tag{37}
$$

by [macroscopic-window-energy.md](macroscopic-window-energy.md). Thus the exponential factor in (18), after division by the actual energy norm, is

$$
e^{4\pi\gamma a}
e^{4\pi(\beta-\gamma)a}
=e^{4\pi\beta a},
\tag{38}
$$

up to polynomial factors. Absolute values alone lose the dependence on the smaller window scale. The exact dependence survives in the signs and phases of (6), (29), and (30), and in the complete signed series (33).

The subsequent [macroscopic radial source estimate](radial-contour-source.md) uses the parabolic contour above and the actual Padé root comparison to prove a strict actual-energy cap for every individual window in \(\gamma\in[.28,.3006]\), with the complete signed source retained. The remaining inverse complement and arbitrary combinations of these windows are still uncontrolled. The exact representation does not replace the genuine residue sequence by freely chosen signed spectral weights.
