# Aggregate pole response of the rational transport

The rational successor with \(\mu=.23\) still fails the small-energy criterion. Its full first-derivative overlap is dominated by two real zeros at fixed physical energy near the origin, rather than by the first unremoved turning-point pole. Their residues have opposite signs, but their combined coefficient is strictly nonzero. All remaining poles inside a suitable larger ellipse, together with the entire analytic remainder, have a smaller exponential rate.

The resulting actual normalized overlap rate is

$$
\boxed{
R_{\mathrm{org}}
=8.23785928593\ldots
>4\pi\sqrt\beta=7.53982236861\ldots .
}
\tag{1}
$$

This note also proves that the number of nonreal window zeros is uniformly bounded. Capturing all of them, together with the two origin zeros, costs only a fixed additional degree and preserves the rational transport's exponential amplitude margin after a fixed low-energy cutoff. The complete inverse energy of that augmented candidate is not evaluated here.

The [entry](../ENTRY.md) was read in full. The construction and its positive amplitude reserve are in [wide-meromorphic.md](wide-meromorphic.md); the local zero and quotient estimates are in [wide-zero.md](wide-zero.md). The finite-parameter Bessel expansions used below are the standard fixed-order expansions in [DLMF §10.17](https://dlmf.nist.gov/10.17) and [§10.40](https://dlmf.nist.gov/10.40). No large computation or independent review was performed.

## Rational residual

Retain

$$
\kappa=.15,\quad \beta=.36,\quad
c=.255,\quad d=.025,\quad
B=\beta a,\quad M=\lfloor\mu a\rfloor,\quad \mu=.23.
\tag{2}
$$

Let \(t(x)=(x-c)/d\), and let \(p_{1,a},\ldots,p_{M,a}\) be the first \(M\) window zeros above \(B\), in this coordinate. Write

$$
D_a(t)=\prod_{k=1}^{M}(p_{k,a}-t),\qquad
\mathscr L_a f
=\frac{D_af-\Pi_M(D_af)}{D_a}.
\tag{3}
$$

Here \(\Pi_M\) is ordinary Legendre projection on the target interval. The genuine first-derivative test has the raw overlap

$$
T_a=\sum_J\int v_B(E)\,
\mathscr L_a\ell_a(t(E/a))\,d\sigma_J(E),
\tag{4}
$$

where \(\sigma\) is the full MWK low source minus its prescribed unit atom and

$$
\ell_a(t)=
\left.\partial_\gamma
\log\widetilde v_{\gamma a}\bigl(a(c+dt)\bigr)
\right|_{\gamma=\beta}.
\tag{5}
$$

The product \(v_B\ell_a\) is interpreted as the parameter derivative at a source zero. Only target values enter \(\Pi_M(D_a\ell_a)\), so there is no source division in that polynomial.

For a pole \(F_p(t)=(t-p)^{-1}\), polynomial division gives exactly

$$
\mathscr L_aF_p(t)
=\frac{D_a(p)}{D_a(t)}
\bigl[F_p(t)-\Pi_MF_p(t)\bigr].
\tag{6}
$$

This vanishes for every captured turning-point pole.

The source and denominator phases are

$$
\begin{aligned}
\Phi(x)&=4\pi\left[\sqrt x+\sqrt{\beta(\beta-x)}-\beta\right],\\
g(x)&=\operatorname{arcosh}\frac{c-x}{d},\\
V_\mu(t)&=\int_0^\mu\log(p_0+C_0u^2-t)\,du,\\
p_0&=\frac{21}{5},\qquad C_0=\frac{125}{18},\\
S_\mu(x)&=\Phi(x)+\mu g(x)-V_\mu(t(x)).
\end{aligned}
\tag{7}
$$

The already established zero-location estimate gives
\(a^{-1}\log D_a(t)\to V_\mu(t)\), uniformly with fixed derivatives on the source and target. Also \(S_\mu\) is strictly increasing on \([0,\kappa]\), as in the rational amplitude proof.

## Two fixed-energy zeros

Set \(\lambda=4\pi B\), \(y=4\pi E\), and \(\varepsilon=\lambda^{-1}\). Uniformly on fixed complex \(y\)-compact sets, the exact window has the expansion

$$
\widetilde v_B(E)
=F_\lambda(y)
\left[\varepsilon^2 A(y)+\varepsilon^3 C(y)
+O(\varepsilon^4)\right],
\tag{8}
$$

where

$$
\begin{aligned}
F_\lambda(y)
&=\exp\!\left[\lambda\left(\sqrt{1-y/\lambda}-1\right)\right]
 (1-y/\lambda)^{-1/4},\\
A(y)&=\frac{11}{4}y(y^2-9y+12),\\
C(y)&=\frac{11}{16}y(y-2)(7y^2-45y-36).
\end{aligned}
\tag{9}
$$

The error has the same uniformity after fixed derivatives in \(y\) and \(\lambda\). One obtains (8) by expanding the two normalized adjacent-order seeds through order \(\lambda^{-3}\), keeping their common exponential factor. In particular, the first two terms in their difference, of orders \(1\) and \(\lambda^{-1}\), cancel.

Besides the forced zero at \(E=0\), there are two simple real zeros

$$
\begin{aligned}
y_\pm&=\frac{9\pm\sqrt{33}}2,\qquad
e_\pm=\frac{y_\pm}{4\pi},\\
c_\pm&=-\frac{3(y_\pm+4)}{2(2y_\pm-9)},\\
E_\pm(B)&=e_\pm+\frac{c_\pm}{16\pi^2B}+O(B^{-2}).
\end{aligned}
\tag{10}
$$

Indeed, their first shifts are \(-C(y_\pm)/A'(y_\pm)=c_\pm\). The signs and sum are

$$
c_->0,\qquad c_+<0,\qquad c_-+c_+=-\frac32,
\qquad
0<e_-<e_+<1.
\tag{11}
$$

Their velocities and logarithmic-derivative residues are

$$
\begin{aligned}
E_\pm'(B)&=-\frac{c_\pm}{16\pi^2B^2}+O(B^{-3}),\\
r_{\pm,a}
&=-\frac{E_\pm'(\beta a)}d
=\frac{c_\pm}{16\pi^2d\beta^2a^2}+O(a^{-3}).
\end{aligned}
\tag{12}
$$

In target coordinate they approach the left endpoint of the macroscopic source:

$$
p_{\pm,a}
=p_L+\frac{e_\pm}{ad}+O(a^{-2}),
\qquad p_L=-\frac cd=-\frac{51}{5}.
\tag{13}
$$

The stationary zero at \(E=0\) contributes no pole to \(\ell_a\).

## A larger zero-free contour

The following classification extends the earlier local disk just far enough to include these two zeros. Put \(u=\sqrt{1-E/B}\), choosing the branch with positive real part in the region considered below. The exact Bessel characteristic and its large-argument limit are

$$
\frac{D_\lambda(iu)}{J_{33}(\lambda iu)}
\longrightarrow-iP(u),\qquad
P(u)=u^{67}-\alpha_0u^{66}+\alpha_0u-1,\quad
\alpha_0=\frac{67}{65}.
\tag{14}
$$

The convergence is uniform on compact sets with \(\operatorname{Re}u>0\); the notation \(D_\lambda\) here is the Bessel characteristic in (48) of [wide-zero.md](wide-zero.md), not the transport polynomial \(D_a\).

All roots of \(P\) lie on the unit circle. To see this, set \(r=65/67\). Its equation is

$$
u^{66}=\frac{u-r}{1-ru}.
\tag{15}
$$

On \(u=e^{i\theta}\), choose a continuous argument for the right side. The phase difference has derivative

$$
66-\frac{1-r^2}{1-2r\cos\theta+r^2}>0
\qquad(0<\theta<2\pi).
\tag{16}
$$

It increases from \(0\) to \(130\pi\). Hence there are \(64\) simple unit-circle roots other than \(u=1\). The latter is a triple root, as direct differentiation of \(P\) shows. These account for its degree \(67\). Its first nontrivial root in the upper right quadrant has angle

$$
\frac{\pi}{33}<\theta_1<\frac{3\pi}{66}.
\tag{17}
$$

For these roots, the target-coordinate image is

$$
p(\theta)=p_0-\frac{\beta}{d}e^{2i\theta}
=4.2-14.4e^{2i\theta}.
\tag{18}
$$

For \(0<\theta<\pi/2\), both focal distances \(|p(\theta)-1|\) and \(|p(\theta)+1|\) increase strictly with \(\theta\). Therefore their Bernstein ellipse parameter increases strictly from

$$
\rho_L=\operatorname{arcosh}(10.2)
\tag{19}
$$

at \(\theta=0\).

Let \(\rho_1^-\) be the ellipse parameter of \(p(\pi/33)\), and choose the fixed band

$$
\rho_L+\frac{\rho_1^--\rho_L}{3}
\le\rho\le
\rho_L+\frac{2(\rho_1^--\rho_L)}{3}.
\tag{20}
$$

It lies strictly beyond the origin zeros and strictly before every nontrivial root in (14). Its real semiaxis is less than \(10.5\). In the part of its energy image outside \(|E-B|\le2B/3\), one has

$$
\operatorname{Re}u
\ge\sqrt{\frac{11}{96}}>0.
\tag{21}
$$

Indeed, \(t_*=(E-B)/B\) satisfies
\(|t_*|\ge2/3\) and \(\operatorname{Re}t_*\le7/16\); then
\((\operatorname{Re}\sqrt{-t_*})^2=(|t_*|-\operatorname{Re}t_*)/2\).

Consequently (14) is uniform on this outer region. Away from a small neighborhood of \(u=1\), its limiting characteristic is bounded away from zero. In that neighborhood, Rouché's theorem gives exactly three zeros, already accounted for by \(0,E_-,E_+\). Inside the old disk, the local theorem supplies all the other zeros: they are real, simple, and above \(B\).

Choose \(\rho_a\) in (20) so that its right real intercept is at distance at least \(a^{-2}\) in energy from the \(O(a)\) right window zeros and \(J_{33}\) poles. The same exclusion-length argument as before permits this. On the portion of the contour in the old disk, the quotient proof in [wide-zero.md](wide-zero.md) bounds \(\ell_a\) polynomially. On its remaining portion, (14), its fixed derivatives, and (21) give the same conclusion directly. Thus

$$
\ell_a(t)
=\frac{r_{-,a}}{t-p_{-,a}}
 +\frac{r_{+,a}}{t-p_{+,a}}
 +\sum_{k\in I_a}\frac{r_{k,a}}{t-p_{k,a}}
 +H_a(t),
\tag{22}
$$

where the sum contains all right poles inside the ellipse, its cardinality is \(O(a)\), its residues are polynomially bounded, and \(H_a\) is holomorphic on the filled ellipse with a polynomial bound there. Every source point \(0\le E/a\le\kappa\) lies strictly inside this larger ellipse.

## Uniform control of the whole remainder

Write \(R_a=\cosh\rho_a\). A useful exact inequality avoids any nonuniform logarithmic approximation near the last captured pole. For \(p>p_{M,a}\),

$$
\frac{d}{dp}
\log\frac{|D_a(p)|}{(p+\sqrt{p^2-1})^M}
=\sum_{k=1}^M\frac1{p-p_{k,a}}
-\frac{M}{\sqrt{p^2-1}}>0.
\tag{23}
$$

Each \(p_{k,a}>1\), so every summand is greater than \(1/\sqrt{p^2-1}\). Hence, for an unremoved right pole inside the selected ellipse,

$$
|D_a(p)|e^{-M\operatorname{arcosh}p}
\le |D_a(R_a)|e^{-M\rho_a}
\le D_a(-R_a)e^{-M\rho_a}.
\tag{24}
$$

The exact Legendre pole identity, uniformly over these real pole locations and all source points, gives

$$
|\mathscr L_aF_p(t(x))|
\le\operatorname{poly}(a)
\frac{D_a(-R_a)}{D_a(t(x))}
e^{M(g(x)-\rho_a)}.
\tag{25}
$$

All captured right poles vanish exactly.

The analytic remainder obeys the same bound. In fact,

$$
\sup_{\mathscr E_{\rho_a}}|D_aH_a|
\le\operatorname{poly}(a)D_a(-R_a),
\tag{26}
$$

because \(|p_{k,a}-t|\le p_{k,a}+R_a\) on the ellipse. Legendre coefficient decay and the uniform inequality \(g(x)\le\rho_L<\rho_a\) then give (25) with \(F_p\) replaced by \(H_a\).

Define

$$
\mathcal A(\rho)=V_\mu(-\cosh\rho)-\mu\rho.
\tag{27}
$$

It is strictly decreasing:

$$
\mathcal A'(\rho)
=\int_0^\mu
\frac{\sinh\rho}{p_0+C_0u^2+\cosh\rho}\,du-\mu<0.
\tag{28}
$$

Combining (25)–(28) with the full source estimate and the monotonicity of \(S_\mu\), there is a fixed \(\delta>0\) such that

$$
\boxed{
\left|
\sum_J\int v_B
\mathscr L_a\left[
\sum_{k\in I_a}\frac{r_{k,a}}{\,\cdot-p_{k,a}\,}+H_a
\right]d\sigma_J
\right|
\le\operatorname{poly}(a)
e^{a[S_\mu(\kappa)+\mathcal A(\rho_L)-\delta]}.
}
\tag{29}
$$

This controls the complete remainder in (22), including every zero outside the contour. For orientation, the lower endpoint of (20) is about \(3.01672\), and its potential gap in (29) is about \(0.0002484\). Positivity of the gap follows from (20) and (28), independently of these decimal evaluations.

## Noncancellation of the origin pair

For \(p=-v<-1\) and a left source point \(-u\) with \(1<u<v\), reflection of the exact pole formula gives

$$
F_{-v}(-u)-\Pi_MF_{-v}(-u)
=\frac{M+1}{v-u}
\left[P_{M+1}(u)Q_M(v)-P_M(u)Q_{M+1}(v)\right]>0.
\tag{30}
$$

If \(u=\cosh g\), \(v=\cosh\rho\), its uniform asymptotic is

$$
\left[
\frac{e^g-e^{-\rho}}
{2(v-u)\sqrt{\sinh g\,\sinh\rho}}+O(M^{-1})
\right]e^{(M+1/2)(g-\rho)}.
\tag{31}
$$

This applies uniformly to the two origin poles on any fixed macroscopic source interval bounded away from zero.

The logarithmic sensitivity of their rational factor is

$$
\begin{aligned}
b&=
\left.
\frac{d}{dp}\left[V_\mu(p)-\mu\operatorname{arcosh}(-p)\right]
\right|_{p=p_L}\\
&=\frac{\mu}{\sqrt{p_L^2-1}}
-\int_0^\mu\frac{du}{p_0+C_0u^2-p_L}>0.
\end{aligned}
\tag{32}
$$

The inequality holds termwise since
\(p_0+C_0u^2-p_L>\sqrt{p_L^2-1}\).
Equations (12)–(13), (31), and fixed-derivative convergence of the denominator potential show that the pair's leading coefficient, after removing a common positive factor, is

$$
K=c_-e^{be_-/d}+c_+e^{be_+/d}.
\tag{33}
$$

It cannot vanish:

$$
K
<e^{be_-/d}(c_-+c_+)
=-\frac32e^{be_-/d}<0.
\tag{34}
$$

Thus the pair has one fixed sign on every fixed macroscopic source interval for all sufficiently large \(a\). The positive denominator-one source, endpoint monotonicity of \(S_\mu\), and a fixed physical-width scalar interval below \(\kappa a\) give its exact raw rate

$$
S_\mu(\kappa)+\mathcal A(\rho_L).
\tag{35}
$$

The neighborhoods of the two fixed-energy poles cause no singular source term: \(v_B/(t-p_{\pm,a})\) has a removable singularity there. A sufficiently small fixed macroscopic neighborhood of zero has a strict phase deficit. This follows for its unprojected term from the derivative bounds and for its projected term from the elementary estimate
\(\|\Pi_M(D_aF_p)\|\le\operatorname{poly}(a)D_a(-1)e^{Mg(x)}\).
As that neighborhood shrinks, the latter's raw exponent is less than \(\mu g(0)<.7\), far below (35). The full MWK remainder and the atom also have a strict deficit, by the same entropy comparison used in the earlier complete source proof.

Together with (29), this proves

$$
\boxed{
\lim_{a\to\infty}\frac1a\log|T_a|
=S_\mu(\kappa)+\mathcal A(\rho_L)
=3.71396586476\ldots .
}
\tag{36}
$$

The eventual sign is negative. In particular, this is the rate of the full raw overlap, not one selected pole.

## Actual canonical overlap

The replacement by the actual row kernels has a subleading error. On target, \(\ell_a\) is polynomially bounded, and both
\(q_\beta-v_B\) and the differentiated kernel error are bounded by a polynomial times \(e^{-4\pi\beta a}\). The target error is therefore controlled by the total variation of the actual compensator, whose box estimate gives the normalized rate \(4\pi\sqrt z\).

The additional source error contains the entire polynomial \(\Pi_M(D_a\ell_a)\), not the singular source values of \(\ell_a\). Its normalized exponent is at most

$$
\max_{0\le x\le\kappa}
\left[4\pi\sqrt x+\mu g(x)-V_\mu(t(x))+V_\mu(-1)\right]
\le4\pi\sqrt\kappa+\mu g(0)
<4\pi\sqrt z.
\tag{37}
$$

Thus, with \(h\) the actual band source,

$$
\langle\dot G_\beta,h\rangle
=T_a+
O\!\left(\operatorname{poly}(a)
e^{(4\pi\sqrt z-4\pi\beta)a}\right).
\tag{38}
$$

This error is exponentially smaller than (36). Since the genuine derivative test has energy at most a polynomial times \(e^{-8\pi\beta a}\), energy Cauchy–Schwarz gives the rate (1) as a lower bound for the square root of the actual inverse energy, and hence also for the full objective with its nonnegative anchor term.

## Finite nonreal-zero bound

There are at most \(66\) nonreal zeros, counted with multiplicity, for all sufficiently large \(B\). This bound is global.

Use the exact quotient notation from [wide-zero.md](wide-zero.md):

$$
m(w)=2\sum_{n\ge1}\frac1{b_n-w},\qquad
R_\lambda(w)=\frac{N_\lambda(w)}{A_\lambda(w)},
\tag{39}
$$

where the numerator and denominator of \(R_\lambda\) have degree \(33\). At distinct upper-half-plane zeros \(z_1,\ldots,z_n\), the Pick matrix of \(m\) is

$$
\left[
\frac{m(z_i)-\overline{m(z_j)}}{z_i-\overline{z_j}}
\right]_{i,j}
=2\sum_{k\ge1}
\left[\frac1{(b_k-z_i)(b_k-\overline{z_j})}\right]_{i,j}.
\tag{40}
$$

It is positive definite: a nonzero finite linear combination of the Cauchy functions cannot vanish at infinitely many distinct \(b_k\). At window zeros this matrix is the corresponding divided-difference matrix of \(R_\lambda\), whose rank is at most \(33\). Indeed, after clearing denominators its kernel is the degree-\(32\) bivariate Bézoutian
\([N(z)A(\bar w)-A(z)N(\bar w)]/(z-\bar w)\).
Therefore \(n\le33\). The confluent version, using derivatives of the same Cauchy functions, proves the count with multiplicity.

There is no excluded nonreal zero at \(A_\lambda=0\). Such a common zero would require, with \(t=w/\lambda^2\),

$$
t^{33}=\alpha^{-1},\qquad
t^{32}=\frac{\lambda(\alpha-\alpha^{-1})}{66\alpha}.
\tag{41}
$$

The first keeps its modulus bounded, whereas the second tends to infinity. Also \(j_{33}\) has only positive real zeros. Thus every nonreal window zero is counted by (40).

For completeness, their positions are bounded on the macroscopic scale. When \(|t|\ge2\), the exact convergent expansion is

$$
\begin{aligned}
R_\lambda(w)
={}&\frac1{\alpha\lambda}+\frac{66}{w}+E_\lambda(w),\\
E_\lambda(w)
={}&-\frac{\alpha^2-1}{\alpha\lambda}
\sum_{j\ge1}\alpha^{-j}t^{-33j}
+\frac{66}{\lambda^2}
\sum_{j\ge1}\alpha^{-j}t^{-(33j+1)}.
\end{aligned}
\tag{42}
$$

The inequality
\(|\operatorname{Im}t^{-n}|/|\operatorname{Im}t|
\le n|t|^{-n-1}\)
gives an error of order
\(\lambda^{-3}|t|^{-34}\) in its imaginary divided difference. By counting Bessel poles up to \(|w|\),

$$
\frac{\operatorname{Im}m(w)}{\operatorname{Im}w}
\ge\frac1{8\pi}\lambda^{-3}|t|^{-3/2}.
\tag{43}
$$

The \(66/w\) term in (42) has a negative imaginary divided difference. The convergent geometric bounds in (42) are strictly smaller than (43), uniformly for \(|t|\ge2\) and large \(\lambda\). Hence \(m-R_\lambda\) has no nonreal zero there. In particular,

$$
\boxed{
\#\{\text{nonreal window zeros}\}\le66,\qquad
|E-B|<2B\quad\text{at every such zero}.
}
\tag{44}
$$

## Fixed-degree augmentation

These finite poles can be cancelled together without changing the exponential box margin. Choose a fixed physical cutoff \(E_{\mathrm{cut}}=2\) and apply the rational transport only to the source above that cutoff. Its omitted low-energy block is handled separately by the existing complete-column estimate.

Multiply \(D_a\) by the two real factors for \(E_\pm(B)\) and by the conjugate-paired factors for every nonreal zero, with multiplicity. Increase the projection degree by the added degree, at most \(68\). The resulting real polynomial has no zero on the retained source or target.

The nonreal factors have a uniform separation from those real intervals on the macroscopic scale. To verify this without a global asymptotic zero classification, apply (14) in a thin fixed complex neighborhood of the scaled real segment \(0\le E/a\le z\). The associated \(u\)-values have positive real part. The only positive-real root of \(P\) there is \(u=1\); its entire three-zero cluster consists of the three real roots already found in (8)–(10). All other roots of \(P\) stay a fixed distance from that real segment. Rouché's theorem and compactness therefore exclude every nonreal window zero from a fixed macroscopic tube around the source and target.

Normalize each conjugate factor by \(1+|p|^2\). The normalized product is then bounded above and below by positive constants on these intervals, uniformly in \(a\), because its degree is at most \(66\) and (44) bounds its root locations. The two origin factors can cost a polynomial near the physical cutoff, since their target-coordinate distance there is of order \(a^{-1}\). Neither effect changes an exponential rate. The extra degree contributes only a bounded factor \(e^{68g(0)}\) to source extrapolation.

Thus the augmented transport preserves the proved positive exponential amplitude reserve. Polynomial reproduction cancels the original window, the first \(M\) right poles, both origin poles, and all nonreal poles. Conjugate pairing keeps the transport real.

A cutoff-free variant can instead use the actual scalar row's two zeros. On fixed positive energy compact sets, differentiating the canonical tail kernel once costs only a fixed exterior moment. Therefore

$$
\|q_{\beta,0}-v_B\|_{C^1(I)}
\le\operatorname{poly}(a)e^{-4\pi\beta a}
\tag{45}
$$

for compact neighborhoods \(I\) of \(e_-\) and \(e_+\). The slopes of \(v_B\) at these zeros are bounded above and below by constant multiples of \(a^{-2}\). The implicit-function argument consequently gives two simple actual zeros within a polynomial times \(e^{-4\pi\beta a}\) of \(E_\pm(B)\). Dividing \(q_{\beta,0}\) by the corresponding two factors is removable at both zeros. Rows with \(|J|\ge1\) start above the two origin zeros and need no such replacement. The fixed cutoff avoids this additional row-dependent construction.

The augmentation removes the obstruction proved in (36). It does not establish the desired complete-energy upper bound. The remaining infinite real-pole response and the anchor are separate unresolved parts of the augmented candidate; no conclusion about them is inferred from the finite number of removed poles.
