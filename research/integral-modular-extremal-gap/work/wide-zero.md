# Local zero theorem for the wider window

For all sufficiently large window parameters, every zero of the entire interior window in the disk \(|E-B|\le 2B/3\) is real, simple, and lies above \(B\). The velocity of each such zero is uniformly positive. A Bernstein ellipse strictly beyond the mirror ellipse can therefore be chosen on which the logarithmic parameter derivative is polynomially bounded. Subtracting its finitely many principal parts leaves a holomorphic remainder with a polynomial bound on that ellipse.

This is a local theorem. It does not require, and does not assert, that all zeros of the entire window are real. It supplies the missing analytic decomposition identified in [wide-energy.md](wide-energy.md); the signed source integration and the inverse-energy consequence are separate steps.

The [entry](../ENTRY.md) was read in full. The exact window is the fixed-order window of [the upstream inverse-rate theorem](../../modular-bootstrap-kappa-bound/output/inverse-rate.md), with seed order \(32\). The standard Bessel input consists of the positive simple zeros, product, and large-zero expansion in [DLMF §10.21](https://dlmf.nist.gov/10.21), and the differentiated large-positive-argument expansion in [DLMF §10.40](https://dlmf.nist.gov/10.40). No numerical search or independent review was performed.

## Exact quotient

Write

$$
\lambda=4\pi B,\qquad
w=16\pi^2B(E-B),\qquad
t=\frac{w}{\lambda^2}=\frac{E-B}{B},
\tag{1}
$$

and introduce the entire functions

$$
j_r(w)=\frac{J_r(\sqrt w)}{(\sqrt w)^r}.
\tag{2}
$$

The quotient in (2) is defined by its power series, so no square-root branch is involved. Let

$$
d_r(\lambda)=I_r(\lambda)-I_{r+1}(\lambda),\qquad
\alpha(\lambda)=\frac{d_{33}(\lambda)}{d_{32}(\lambda)}.
\tag{3}
$$

For large positive \(\lambda\), both denominators are positive and

$$
\alpha(\lambda)=\alpha_0+O(\lambda^{-1}),\qquad
\alpha'(\lambda)=O(\lambda^{-2}),\qquad
\alpha_0=\frac{67}{65}.
\tag{4}
$$

The entire continuation \(\widetilde v_B\) agrees with the physical window for \(0<E<B\). The exact formulas in (21)–(22) of [wide-energy.md](wide-energy.md), including both compact-seed terms, give

$$
\frac{d_{33}(\lambda)}{\lambda^{34}}\widetilde v_B(E)
=j_{34}(w)-\frac{\alpha}{\lambda}j_{33}(w)
+\frac{\alpha w^{32}}{\lambda^{66}}j_{32}(w)
+\frac{w^{33}}{\lambda^{67}}j_{33}(w).
\tag{5}
$$

Use \(j_{32}=66j_{33}-wj_{34}\). Equation (5) becomes

$$
\frac{d_{33}(\lambda)}{\lambda^{34}}\widetilde v_B(E)
=A_\lambda(w)j_{34}(w)+C_\lambda(w)j_{33}(w),
\tag{6}
$$

where

$$
\begin{aligned}
A_\lambda(w)&=1-\alpha t^{33},\\
C_\lambda(w)&=\lambda^{-1}(t^{33}-\alpha)
             +66\alpha\lambda^{-2}t^{32}.
\end{aligned}
\tag{7}
$$

Put

$$
R_\lambda(w)
=-\frac{C_\lambda(w)}{A_\lambda(w)}
=\frac{\alpha-t^{33}-66\alpha\lambda^{-1}t^{32}}
       {\lambda(1-\alpha t^{33})}.
\tag{8}
$$

In the closed disk

$$
\mathcal D_\lambda=\{w:|w|\le r\lambda^2\},
\qquad r=\frac23,
\tag{9}
$$

the factor \(A_\lambda\) is bounded away from zero for all sufficiently large \(\lambda\). Indeed, one can then take \(1<\alpha<1.04\), while \(1.04r^{33}<1/2\).

Let \(b_n=j_{33,n}^2\), where \(j_{33,n}\) is the \(n\)-th positive zero of \(J_{33}\). The Bessel product and the derivative identity \(j_{33}'=-j_{34}/2\) give the normally convergent meromorphic expansion

$$
m(w):=\frac{j_{34}(w)}{j_{33}(w)}
=2\sum_{n\ge1}\frac1{b_n-w}.
\tag{10}
$$

At a zero of \(j_{33}\), the function in (6) is nonzero: \(A_\lambda\ne0\), and the consecutive Bessel functions have no common nonzero zero. Thus every zero of the window in (9) is a zero of

$$
f_\lambda(w)=m(w)-R_\lambda(w),
\tag{11}
$$

at a point where this quotient is defined.

## Quantitative monotonicity

Differentiating (8) at fixed \(\lambda\) gives the useful small derivative

$$
\partial_wR_\lambda(w)
=
\frac{
33(\alpha^2-1)t^{32}
-2112\alpha\lambda^{-1}t^{31}
-66\alpha^2\lambda^{-1}t^{64}}
{\lambda^3(1-\alpha t^{33})^2}.
\tag{12}
$$

In particular, for all sufficiently large \(\lambda\),

$$
\sup_{\mathcal D_\lambda}|\partial_wR_\lambda|
\le 10^{-3}\lambda^{-3}.
\tag{13}
$$

This loose bound follows directly from \(r=2/3\), (4), and (12); the limiting numerator bound is already less than \(10^{-5}\).

The large-zero expansion
\(j_{33,n}=\pi(n+33/2-1/4)+O(n^{-1})\)
implies that at least \(\lambda/(4\pi)\) of the \(b_n\) are at most \(\lambda^2\), for all sufficiently large \(\lambda\). Consequently, for every nonreal \(w\) in (9),

$$
\frac{\operatorname{Im}m(w)}{\operatorname{Im}w}
=2\sum_{n\ge1}\frac1{|b_n-w|^2}
\ge \frac9{50\pi}\lambda^{-3}.
\tag{14}
$$

The same lower bound holds for \(m'(u)\) at every real nonpole \(u\) in (9). Because \(R_\lambda\) is real on the real axis, integrating (13) along the vertical segment from \(\overline w\) to \(w\) also gives

$$
\left|
\frac{\operatorname{Im}R_\lambda(w)}
     {\operatorname{Im}w}
\right|\le10^{-3}\lambda^{-3}.
\tag{15}
$$

Combining (14)–(15), with room in the numerical constant, yields

$$
\boxed{
\frac{\operatorname{Im}f_\lambda(w)}
     {\operatorname{Im}w}
\ge\frac1{20}\lambda^{-3}
\quad(\operatorname{Im}w\ne0),\qquad
f_\lambda'(u)\ge\frac1{20}\lambda^{-3}
\quad(u\in\mathbb R\setminus\{b_n\}).
}
\tag{16}
$$

The first inequality excludes nonreal zeros in the entire disk. The second proves simplicity at every real zero.

There are no zeros at nonpositive \(w\). At the left endpoint,

$$
\begin{aligned}
m(-r\lambda^2)
&=\frac{I_{34}(\lambda\sqrt r)}
        {\lambda\sqrt r\,I_{33}(\lambda\sqrt r)}
 =\frac{1+O(\lambda^{-1})}{\lambda\sqrt r},\\
R_\lambda(-r\lambda^2)
&=\frac1\lambda
  \frac{\alpha+r^{33}+O(\lambda^{-1})}
       {1+\alpha r^{33}}.
\end{aligned}
\tag{17}
$$

The limiting coefficients are respectively \(\sqrt{3/2}>1.22\) and less than \(1.04\). Hence \(f_\lambda(-r\lambda^2)>c/\lambda\) for a fixed \(c>0\), and (16) keeps it positive up to zero. It is also positive between zero and the first \(b_n\). On each complete interval between consecutive \(b_n\), it increases from \(-\infty\) to \(+\infty\), so it has exactly one zero there. A final partial interval contains at most one zero.

It follows that the window has \(O(\lambda)\) zeros in (9), all real, simple, and positive in the \(w\)-coordinate. In energy variables,

$$
\boxed{
|E-B|\le\frac23B,\quad \widetilde v_B(E)=0
\quad\Longrightarrow\quad
E>B,\ \ E\in\mathbb R,\ \ \widetilde v_B'(E)\ne0.
}
\tag{18}
$$

The \(O(\lambda)\) bound and every constant above are uniform as \(\lambda\to\infty\).

## Zero velocity

Let \(w(\lambda)\) be any local zero branch in (9). It is real analytic near each point by simplicity. At a zero, \(m=R_\lambda=O(\lambda^{-1})\), uniformly over the disk. The exact Riccati identity for (10) is

$$
w\,m'(w)=\frac12-34m(w)+\frac12w\,m(w)^2.
\tag{19}
$$

Because the zero is positive and \(m(w)\) is real, its final term is nonnegative. Therefore

$$
m'(w)\ge\frac1{4w}
\tag{20}
$$

at every such zero, once \(\lambda\) is sufficiently large. Equation (13) then implies
\(f_\lambda'(w)\ge1/(8w)\).
Direct differentiation of (8), holding \(w\) fixed and using
\(\partial_\lambda t=-2t/\lambda\), gives

$$
\sup_{\mathcal D_\lambda}
|\partial_\lambda R_\lambda(w)|\le C\lambda^{-2}.
\tag{21}
$$

Implicit differentiation of (11) now gives

$$
w'(\lambda)
=\frac{\partial_\lambda R_\lambda(w)}
       {m'(w)-\partial_wR_\lambda(w)}
=O(w/\lambda^2)=O(1).
\tag{22}
$$

The corresponding energy zero is
\(E(B)=B+w(4\pi B)/(16\pi^2B)\). Consequently,

$$
E'(B)=1-\frac{w}{\lambda^2}+\frac{w'(\lambda)}{\lambda}
     =1-t+O(\lambda^{-1}).
\tag{23}
$$

Since \(0<t\le2/3\), this proves the uniform bounds

$$
\boxed{\frac14\le E'(B)\le2}
\tag{24}
$$

for all sufficiently large \(B\) and every zero lying in the local disk. The constants are deliberately loose. In particular, this treats a number of moving zeros proportional to \(B\), not only a fixed finite set of turning-point zeros.

## Ellipse selection

Fix the wider transport parameters

$$
\beta=\frac9{25},\qquad
c=\frac{51}{200},\qquad
d=\frac1{40},\qquad B=\beta a,
\tag{25}
$$

and use the target coordinate \(\xi=(E/a-c)/d\). For a positive number \(\rho\), let \(\mathscr E_\rho\) be the closed Bernstein ellipse in this coordinate, with boundary

$$
\xi=\cosh(\rho+i\theta),\qquad 0\le\theta\le2\pi.
\tag{26}
$$

For every \(2.2\le\rho\le2.3\), its entire image in the energy plane lies strictly inside (18). Indeed,

$$
\frac{|E-B|}{B}
\le\frac{\beta-c+d\cosh(2.3)}{\beta}
<0.65<\frac23.
\tag{27}
$$

Its left endpoint is positive, while even the smallest right endpoint is greater than \(B\):

$$
c-d\cosh(2.3)>0.12,\qquad
c+d\cosh(2.2)>\beta.
\tag{28}
$$

Thus every possible pole of the logarithmic derivative in these ellipses is among the real, simple, positive-velocity zeros already classified.

The right real energy intercept

$$
X_a(\rho)=a(c+d\cosh\rho)
\tag{29}
$$

ranges over an interval of length comparable to \(a\) when \(2.2\le\rho\le2.3\). There are \(O(a)\) window zeros and \(O(a)\) Bessel poles in the larger disk (18). Remove intervals of radius \(a^{-2}\) around their energy locations. Their total length is \(O(a^{-1})\), so some \(\rho_a\in[2.2,2.3]\) obeys

$$
|X_a(\rho_a)-e|\ge a^{-2}
\tag{30}
$$

for every such zero or Bessel pole \(e\).

The whole ellipse then has polynomial separation from these real points. To see this, write its energy boundary as
\(ac+h\cos\theta+ik\sin\theta\), where
\(h=ad\cosh\rho_a\), \(k=ad\sinh\rho_a\).
For a real \(e\ge B>ac\),

$$
\begin{aligned}
|E(\theta)-e|
&\ge k\left|
e^{i\theta}-\frac{e-ac}{h}
\right|\\
&\ge\frac{k}{h}|X_a(\rho_a)-e|
\ge\tanh(2.2)a^{-2}.
\end{aligned}
\tag{31}
$$

After the linear conversion (1), this is a separation at least \(c_1a^{-1}\) in the \(w\)-plane. Points outside the larger disk already have distance comparable to \(a^2\) from this contour in the \(w\)-plane.

## Polynomial contour bound

Consider

$$
\ell_a(\xi)=
\left.
\partial_\gamma
\log\widetilde v_{\gamma a}\bigl(a(c+d\xi)\bigr)
\right|_{\gamma=\beta}.
\tag{32}
$$

The derivative defines a meromorphic function without choosing a logarithm branch. The energy argument is held fixed when the parameter is differentiated.

The separation (31) and the partial fractions (10) imply polynomial bounds for \(m\) and its fixed derivatives on the chosen contour. For example,

$$
|m(w)|=O(a^2),\qquad |m'(w)|=O(a^3).
\tag{33}
$$

For a direct estimate, split the sum into \(b_n=O(a^2)\), of which there are \(O(a)\), and its tail. Each denominator in the first part is at least \(c_1a^{-1}\); the tail is bounded using \(b_n\asymp n^2\). The same bounds hold along sufficiently short vertical segments from the contour to the real axis.

Here is an explicit polynomial lower bound for \(f_\lambda\), included to avoid relying only on qualitative separation from its zeros. If
\(|\operatorname{Im}w|\ge a^{-8}\), (16) gives

$$
|f_\lambda(w)|\ge c_2a^{-11}.
\tag{34}
$$

If \(|\operatorname{Im}w|<a^{-8}\), put \(u=\operatorname{Re}w\). For large \(a\), \(u\) remains at distance at least \(c_3a^{-1}\) from every nearby real zero and Bessel pole, by (31). On a positive complete Bessel-pole interval, integrate the real derivative bound in (16) from its unique zero to \(u\). This gives
\(|f_\lambda(u)|\ge c_4a^{-4}\).
On the negative interval and before the first pole, (17) gives a stronger bound.

These cases cover the relevant real points: the contour lies in the smaller disk (27), so any positive pole interval meeting it is a complete interval in the larger disk, for large \(a\). The standard large-zero spacing is \(O(a)\) in the \(w\)-variable, whereas the gap between these two disks is comparable to \(a^2\). Finally (33) bounds the variation along the segment from \(u\) to \(w\) by \(O(a^3a^{-8})\). Hence

$$
|f_\lambda(w)|\ge\frac12c_4a^{-4}
\qquad\text{when }|\operatorname{Im}w|<a^{-8}.
\tag{35}
$$

Combining (34)–(35),

$$
\boxed{\sup_{\partial\mathscr E_{\rho_a}}
|f_\lambda(w)^{-1}|=O(a^{11}).}
\tag{36}
$$

To pass from this to the logarithmic derivative, use the exact factorization

$$
\widetilde v_B(E)
=\frac{\lambda^{34}}{d_{33}(\lambda)}
 A_\lambda(w)j_{33}(w)f_\lambda(w).
\tag{37}
$$

At fixed \(E\),

$$
w_\lambda=4\pi E-2\lambda=\lambda(t-1).
\tag{38}
$$

Writing partial \(\lambda\)-derivatives on \(A_\lambda\) and \(R_\lambda\) at fixed \(w\), (37) gives

$$
\begin{aligned}
\frac{d}{d\lambda}\log\widetilde v_B(E)
={}&\frac{34}{\lambda}-\frac{d_{33}'(\lambda)}{d_{33}(\lambda)}
+\frac{\partial_\lambda A_\lambda+
       (\partial_wA_\lambda)w_\lambda}{A_\lambda}\\
&-\frac12m(w)w_\lambda\\
&+\frac{
  [m'(w)-\partial_wR_\lambda(w)]w_\lambda
  -\partial_\lambda R_\lambda(w)}
  {f_\lambda(w)}.
\end{aligned}
\tag{39}
$$

Every term is polynomially bounded on the chosen ellipse, by (4), (7), (13), (21), (33), and (36). The normalizer term is bounded because
\(d_{33}'/d_{33}=1-3/(2\lambda)+O(\lambda^{-2})\).
Since \(\partial_\gamma=4\pi a\,d/d\lambda\) at fixed \(E\), the loose explicit bound obtained from these estimates is

$$
\boxed{
\sup_{\partial\mathscr E_{\rho_a}}|\ell_a(\xi)|
\le C a^{16}.
}
\tag{40}
$$

Only the existence of a fixed polynomial bound is needed in the subsequent projection argument.

## Meromorphic decomposition

Let \(p_{j,a}\) be all zero locations in the \(\xi\)-coordinate inside \(\mathscr E_{\rho_a}\). Their number \(M_a\) is \(O(a)\), and (18) gives

$$
p_{j,a}>\frac{\beta-c}{d}=\frac{21}{5}.
\tag{41}
$$

For a local energy zero \(E_j(B)\), its position under the variation in (32) is
\(p_j(\gamma)=[E_j(\gamma a)/a-c]/d\).
The residue of the logarithmic parameter derivative is minus this velocity. Thus

$$
r_{j,a}:=\operatorname*{Res}_{\xi=p_{j,a}}\ell_a(\xi)
=-\frac{E_j'(\beta a)}d,
\qquad -80\le r_{j,a}\le-10.
\tag{42}
$$

Subtract all these principal parts:

$$
\boxed{
\ell_a(\xi)
=\sum_{j=1}^{M_a}\frac{r_{j,a}}{\xi-p_{j,a}}
 +H_a(\xi).
}
\tag{43}
$$

There are no other singularities inside the ellipse, so \(H_a\) is holomorphic on a neighborhood of its closure. By (30)–(31), each denominator in the sum is at least a fixed multiple of \(a^{-3}\) on its boundary. Equations (40), (42), and \(M_a=O(a)\) therefore give

$$
\boxed{
\sup_{\mathscr E_{\rho_a}}|H_a|
\le C' a^{16},\qquad
2.2\le\rho_a\le2.3.
}
\tag{44}
$$

The maximum-modulus principle extends the contour bound to the interior.

The first actual turning-point zero lies inside this ellipse for all large \(a\). More precisely, the fixed-zero expansion already established in [wide-energy.md](wide-energy.md) gives

$$
p_{1,a}=\frac{21}{5}+O(a^{-2}),
\qquad
r_{1,a}=-40+O(a^{-2}).
\tag{45}
$$

The ellipse parameter at the mirror point is

$$
\rho_0=\operatorname{arcosh}\frac{21}{5}
=2.1137482309\ldots<2.2.
\tag{46}
$$

Therefore (43)–(44) give a finite signed principal-part representation with a strictly larger analytic ellipse for its remainder. Every retained pole has the same residue sign, and at least the first one is at the mirror distance to within \(O(a^{-2})\). For degree \(N=\lfloor .18a\rfloor\), the extra ellipse width is bounded below by

$$
.18(2.2-\rho_0)>0.0155.
\tag{47}
$$

This is the analytic input needed to separate the first pole's projection contribution from the remainder on the exponential scale. Applying the exact Legendre pole formula, controlling the analytic extrapolation, and integrating against the full signed source are the remaining application steps; they are not implicit assumptions in the local zero theorem.

## Appendix: a nonreal zero outside the disk

The locality of (18) is necessary: for every sufficiently large \(B\), the entire window also has nonreal zeros. It is enough to construct one limiting simple zero; no classification of all distant zeros is needed.

Put \(\zeta=\lambda q\), so that \(E/B=1+q^2\). Multiplying (5) by \(\zeta^{34}\) gives the exact zero equation

$$
D_\lambda(q)
=J_{34}(\lambda q)
 +\alpha(\lambda)q^{66}J_{32}(\lambda q)
 +[q^{67}-\alpha(\lambda)q]J_{33}(\lambda q)=0.
\tag{48}
$$

The multiplying factors are nonzero near the points used below. For \(q=iu\) and \(u\) in a sufficiently small neighborhood of any fixed point with \(\operatorname{Re}u>0\), the argument \(\lambda iu\) stays in a closed sector strictly inside the upper half-plane. The fixed-order complex-argument expansion [DLMF 10.17.3](https://dlmf.nist.gov/10.17#E3), with its dominant \(e^{-i\lambda iu}\) term, yields

$$
\frac{J_{34}(\lambda iu)}{J_{33}(\lambda iu)}
=i+O(\lambda^{-1}),\qquad
\frac{J_{32}(\lambda iu)}{J_{33}(\lambda iu)}
=-i+O(\lambda^{-1}),
\tag{49}
$$

uniformly on that neighborhood. In particular, the denominator is nonzero there for large \(\lambda\). Since \(i^{66}=-1\) and \(i^{67}=-i\), (4) and (48) imply the locally uniform convergence

$$
\frac{D_\lambda(iu)}{J_{33}(\lambda iu)}
\longrightarrow-iP(u),\qquad
P(u)=u^{67}-\alpha_0u^{66}+\alpha_0u-1,
\quad \alpha_0=\frac{67}{65}.
\tag{50}
$$

There is a simple zero \(u_0=e^{i\theta_0}\) of \(P\) with

$$
\frac{\pi}{33}<\theta_0<\frac{3\pi}{66}<\frac{\pi}{2}.
\tag{51}
$$

Indeed, on the unit circle,

$$
\frac{P(e^{i\theta})}{2i e^{67i\theta/2}}
=\sin\frac{67\theta}{2}
 -\alpha_0\sin\frac{65\theta}{2}.
\tag{52}
$$

In the interval (51), its zero equation is

$$
\tan(33\theta)=66\tan(\theta/2).
\tag{53}
$$

The left side increases from \(0\) to \(+\infty\), while the right side is finite and positive. At any solution the derivative of their difference is

$$
33\left[\sec^2(33\theta)-\sec^2(\theta/2)\right]
=33(66^2-1)\tan^2(\theta/2)>0.
\tag{54}
$$

Thus at least one solution exists and is simple. The factors removed in passing from (52) to (53) do not vanish in the open interval, so \(P'(u_0)\ne0\). Also \(\operatorname{Re}u_0>0\), as required for (49).

Choose a small disk around \(u_0\) containing no other zero of \(P\) and remaining in \(\operatorname{Re}u>0\). Rouché's theorem applied to (50) gives an actual zero \(u_\lambda\to u_0\). Its energy location satisfies

$$
\boxed{
\frac{E_\lambda}{B}=1-u_\lambda^2\longrightarrow1-u_0^2
\notin\mathbb R,\qquad
\frac{|E_\lambda-B|}{B}\longrightarrow1.
}
\tag{55}
$$

The coefficients of the entire window are real, so the conjugate is a zero as well. These zeros lie outside \(|E-B|\le2B/3\) for all sufficiently large \(B\), consistently with (18). In particular, a global all-real-zero or Laguerre–Pólya assertion cannot replace the local argument in this note.
