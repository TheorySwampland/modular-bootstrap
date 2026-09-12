# Varying-radius compensation and winding accumulation

Date: 12 September 2026. The four-theory correction of [row-compensation-route.md](row-compensation-route.md) has an exact radius duality. Consequently moving its primitive momentum energy to infinity sends an equally important winding spectrum toward zero. This note treats that full spectrum, rather than only a primitive endpoint diagram.

For bounded boosts, absolute convergence is controlled by the weighted quantity

\[
S=\sum_j\frac{|w_j|u_j^2}{\sqrt{\varepsilon_j}},
\qquad
\varepsilon_j=\min\!\left(d_j,\frac1{4d_j}\right).
\tag{1}
\]

Its finiteness implies normal modular convergence and convergence of the state and primary distributions. For a nonnegative tower whose active radii escape, this condition is also necessary. When the weights are nonnegative and \(S<\infty\), the full pure light-circle distribution has lower support edge \(\inf_j\varepsilon_j\); it agrees with the actual correction on a fixed low-energy band. In particular, an escaping tower with nonnegative weights cannot repair any background with an empty low interval into a locally finite admissible spectrum.

These results do not exclude signed varying-radius towers. Normal convergence alone is not used to interchange infinite chiral projections.

## Family and finite chiral row

Fix \(K\geq2\), \(U=1/32\), and \(0<u\leq U\). For an arbitrary \(\rho>0\), put

\[
d=\frac1{2\rho^2},\qquad e=\frac{\rho^2}{2}=\frac1{4d},
\qquad
c=\sqrt{1+u},\quad s=\sqrt u,\quad
a=\operatorname{arsinh}\sqrt u,\quad \lambda=s/c.
\tag{2}
\]

Use the four metric and background pairs

\[
\begin{aligned}
G_0&=\begin{pmatrix}1&0\\0&\rho^2\end{pmatrix},&B_0&=0,\\
G_L=G_R&=\begin{pmatrix}1&-\lambda\rho\\-\lambda\rho&\rho^2\end{pmatrix},&
B_L=-B_R&=\begin{pmatrix}0&-\lambda\rho\\\lambda\rho&0\end{pmatrix},\\
G_N&=\begin{pmatrix}1+2u&-2\sqrt{u(1+u)}\rho\\-2\sqrt{u(1+u)}\rho&(1+2u)\rho^2\end{pmatrix},&B_N&=0.
\end{aligned}
\tag{3}
\]

Append the common spectator metric \(\sqrt2 I_{K-2}\) and zero spectator background. Their determinants are respectively \(\rho^2,\rho^2/(1+u),\rho^2\), so all metrics are positive definite. They are ordinary rank-\(K\) Narain theories in the convention

\[
\Delta_{G,B}(p,n)
=\frac12\bigl[(p-Bn)^TG^{-1}(p-Bn)+n^TGn\bigr],
\qquad J=p^Tn.
\tag{4}
\]

Let \(Z_\rho(a,b)\) be the two-boost theory before setting the boosts equal, and define the actual modular correction

\[
\mathcal R_K(d,u)
=Z_\rho(0,0)-Z_\rho(a,0)-Z_\rho(0,a)+Z_\rho(a,a).
\tag{5}
\]

The boost coordinates are

\[
x=p_1+n_1,\quad z=p_1-n_1,\quad
y=p_2/\rho+\rho n_2,\quad v=p_2/\rho-\rho n_2.
\tag{6}
\]

The boosts act on \((y,z)\) and \((x,v)\), respectively. They preserve \(h-\bar h\), and direct substitution gives (3). Every finite correction has zero vacuum coefficient.

For exact cancellation of both finite chiral rows, one convenient sufficient arithmetic class is

\[
\rho^2=t\sqrt2,\qquad t\in\mathbb Q_{>0},
\qquad u\in\mathbb Q\cap(0,U].
\tag{7}
\]

Write \(F=\mathbb Q(\sqrt2)\). No element of \(F\) has square equal to a positive rational multiple of \(\sqrt2\): the rational part of \((A+B\sqrt2)^2\), with \(A,B\in\mathbb Q\), is \(A^2+2B^2\). Therefore both \(2\lambda\rho\) and \(2\sqrt{u(1+u)}\rho\) lie outside \(F\). The equations \(p=(G+B)n\) and \(p=-(G-B)n\) now give the same complete charge-row pairs as in the fixed-radius construction:

\[
(\theta_1,\theta_1),\quad(\theta_1,1),\quad
(1,\theta_1),\quad(1,1)
\tag{8}
\]

for \(0,L,R,N\). For example, the triangular left equation of \(L\) first forces \(n_2=0\); the right equation contains \(2\lambda\rho n_1\) and forces \(n_1=n_2=0\). In the double-boost equation the first component forces \(n_2=0\), and the second then forces \(n_1=0\). The spectators have no nonzero chiral charges. The common oscillator factor preserves the cancellation of both complete state rows in each finite correction.

Arbitrary radii need not satisfy (8). The duality, convergence estimate and low-band analysis below do not require (7).

## Exact duality

The integral charge substitution \(p_2\leftrightarrow n_2\), together with \(\rho\mapsto1/\rho\), sends

\[
(y,v)\longmapsto(y,-v)
\]

and leaves \(x,z\) unchanged. Thus

\[
Z_\rho(a,b)=Z_{1/\rho}(a,-b).
\tag{9}
\]

The first-circle involution \((p_1,n_1)\mapsto(-n_1,-p_1)\) sends \(x\mapsto-x\), leaves \(z\) unchanged, and reverses the second boost. The other involution \((p_1,n_1)\mapsto(n_1,p_1)\) reverses the first boost. Hence \(Z_\rho(a,b)\) is separately even in \(a,b\). Both transformations preserve spin and both conformal weights after the indicated boost reversal. Consequently, throughout the independent convergence half-planes,

\[
\boxed{\mathcal R_K(d,u)=\mathcal R_K\!\left(\frac1{4d},u\right).}
\tag{10}
\]

This is an identity of the full partition functions and spectral distributions, including spectators and oscillators. It is not an identification of only the primitive momentum terms.

## Uniform low-energy band

Put

\[
B=\frac{\sqrt2}{4},\qquad
\varepsilon=\min(d,e)\leq\frac12.
\tag{11}
\]

If \(d=e=1/2\), designate either pure direction as the light branch and put the other in the complementary branch; the distribution below always counts one designated branch. The entire open band \(0<\Delta<B\) can be classified uniformly in the radius. To exclude charges with a nonzero first-circle component, write

\[
C=\cosh(2a)=1+2u,\qquad T=\sinh(2a),\qquad C^2-T^2=1.
\]

Completing squares in the double-boost energy gives

\[
4\Delta_N
=C\left(v+\frac{Tx}{C}\right)^2
+C\left(y+\frac{Tz}{C}\right)^2
+\frac{x^2+z^2}{C}
+4\Delta_{\mathrm{sp}}.
\tag{12}
\]

Since \(x^2+z^2=2(p_1^2+n_1^2)\), every nonzero first-circle charge has

\[
\Delta_N\geq\frac1{2C}\geq\frac8{17}>B.
\tag{13}
\]

For a single boost, the same completion gives either \((x^2+z^2/C)/4\) or \((x^2/C+z^2)/4\) as a lower bound. It is at least \(1/(2C)\). The unboosted bound is \(1/2\). These inequalities allow the second-circle coordinates to vary continuously, so they remain valid when a large winding label offsets a first-circle boost term.

Every nonzero spectator contributes at least \(B\) without alteration. Thus all first-circle charges and spectators vanish in the indicated band. With \(x=z=0\), the boosts cannot lower the second-circle base energy

\[
\Delta_0=d p_2^2+e n_2^2.
\]

A mixed momentum-winding charge obeys \(\Delta_0\geq |p_2n_2|\geq1\). The heavier pure direction has primitive energy \(\max(d,e)\geq1/2\). Only the light pure direction remains. Its \(\pm m\) pair contributes the exact profile

\[
2\left[
\delta_{\varepsilon m^2}
-2\delta_{(1+u)\varepsilon m^2}
+\delta_{(1+2u)\varepsilon m^2}
\right].
\tag{14}
\]

Oscillator excitations begin at dimension one. The primary conversion multiplies the zero-vacuum charge correction by \(E(q)^{K-1}E(\bar q)^{K-1}\), with \(E(q)=\prod_{n\geq1}(1-q^n)^{-1}\); its nonidentity shifts also begin at dimension one. Therefore the actual state and primary distributions on \(0<\Delta<B\), all at spin zero, are

\[
\mu_{\varepsilon,u}
=2\sum_{m\geq1}\left[
\delta_{\varepsilon m^2}
-2\delta_{(1+u)\varepsilon m^2}
+\delta_{(1+2u)\varepsilon m^2}
\right],
\tag{15}
\]

restricted to that band.

For a fixed radius with \(\varepsilon<4\sqrt2/17\), the primitive endpoints lie in \([\varepsilon,17\varepsilon/16]\), separated from the next harmonic at \(4\varepsilon\). That isolating interval depends on the radius and shrinks toward zero under radius escape. In a fixed energy window, the number of harmonics grows like \(\varepsilon^{-1/2}\); they cannot be omitted in an infinite tower.

## Absolute convergence with radius dependence

Let \(d_j>0\), \(0<u_j\leq U\), and \(w_j\in\mathbb R\). If (1) is finite, the series

\[
\mathcal T_K=\sum_j w_j\mathcal R_K(d_j,u_j)
\tag{16}
\]

converges normally on every compact set of the independent convergence half-planes and defines a modular function. Its full state and primary distributions converge, and their thermal transforms agree with that series.

Here are uniform estimates that prove the assertion. In the physical base coordinates use

\[
Q_\rho
=p_1^2+n_1^2+\frac{p_2^2}{\rho^2}+\rho^2n_2^2
+\sum_{\ell=3}^K(p_\ell^2+n_\ell^2).
\tag{17}
\]

All boosts in the real Taylor rectangle \(|a'|,|b'|\leq\operatorname{arsinh}\sqrt U\) have uniformly bounded condition number. Consequently the dimension is bounded above and below by positive fixed multiples of \(Q_\rho\). Every fixed-order derivative of the thermal charge summand is bounded by a polynomial in \(Q_\rho\) times a uniform Gaussian.

The second-circle Gaussian count has the radius dependence

\[
\begin{aligned}
&\sum_{p_2,n_2\in\mathbb Z}
\exp\!\left[-c\left(\frac{p_2^2}{\rho^2}+\rho^2n_2^2\right)\right]\\
&\hspace{2em}\leq C_c(1+\rho)(1+\rho^{-1})
\leq\frac{C'_c}{\sqrt\varepsilon}.
\end{aligned}
\tag{18}
\]

The same estimate absorbs any fixed polynomial in \(Q_\rho\), by reducing the Gaussian constant. The first-circle and spectator sums contribute radius-independent constants.

Separate evenness turns (5) into an integral of \(\partial_a^2\partial_b^2 Z_\rho\) over a rectangle, with total factor at most \(a^4\leq u^2\). Thus on any compact convergence set \(Q\),

\[
\|\mathcal R_K(d,u)\|_Q
\leq C_Q\frac{u^2}{\sqrt\varepsilon}.
\tag{19}
\]

For a smooth spectral test supported in \(\Delta\leq R\), only \(O_R(\varepsilon^{-1/2})\) charge labels can meet the support anywhere on this Taylor rectangle. The derivatives of their energies are uniformly bounded there. Grouping labels under the two first-circle involutions gives

\[
|\langle\sigma_{\mathcal R_K(d,u)},\varphi\rangle|
\leq C_R\frac{u^2}{\sqrt\varepsilon}
\max_{|\alpha|\leq4}\|\partial^\alpha\varphi\|_\infty.
\tag{20}
\]

Only finitely many oscillator levels occur in this bound. The locally finite primary convolution obeys the same estimate. Equations (19)–(20) imply the stated normal and distribution convergence under (1); Gaussian versions of the estimate permit every fixed positive-temperature test. Fourier–Laplace uniqueness then identifies these distributions with any putative admissible character expansion of the resulting modular function.

If each term satisfies (7), every finite partial sum has both complete chiral rows zero. The estimates (19)–(20) do not by themselves interchange the infinite projections onto \(h=0\) or \(\bar h=0\). The fixed-radius vacuum-strip argument of [compensation-tower-route.md](compensation-tower-route.md) has radius-dependent arithmetic constants, and no uniform replacement is asserted here.

## Necessity for a nonnegative escaping tower

Assume \(w_j\geq0\), omit zero weights, and suppose \(\varepsilon_j\to0\). This means that the active radii leave every compact subset, modulo the duality (10). Then finiteness of (1) is necessary both for distributional convergence of the partial sums and for normal modular convergence.

First fix a nonnegative nonzero \(\phi\in C_c^\infty((0,B))\), and put

\[
I_\phi=\int_0^\infty \phi(E)E^{-1/2}\,dE>0,
\qquad
b(u)=1-\frac2{\sqrt{1+u}}+\frac1{\sqrt{1+2u}}.
\tag{21}
\]

The exact low-band formula gives, uniformly for \(0<u\leq U\),

\[
\langle\mu_{\varepsilon,u},\phi\rangle
=\frac{I_\phi}{\sqrt\varepsilon}\,b(u)+O_\phi(u^2).
\tag{22}
\]

To keep the error uniform when \(u\to0\), differentiate before approximating the sum. Define

\[
F_\varepsilon(t)=2\sum_{m\geq1}\phi((1+t)\varepsilon m^2).
\]

For \(0\leq t\leq2U\), a Riemann-sum estimate applied to the even function \(z^4\phi''((1+t)z^2)\) gives

\[
F_\varepsilon''(t)
=\frac{3I_\phi}{4\sqrt\varepsilon}(1+t)^{-5/2}+O_\phi(1).
\tag{23}
\]

For example, the mesh-\(h\) error for a smooth compactly supported \(f\) is bounded by \(h\int|f'|\); take \(h=\sqrt\varepsilon\), divide by \(h\), and use uniform derivative bounds in \(t\). The summand at zero vanishes. Integrating (23) twice over \([0,u]^2\) proves (22), with no division by \(u\) in its error. Moreover,

\[
\frac34(1+2U)^{-5/2}u^2
\leq b(u)\leq\frac34u^2.
\tag{24}
\]

Hence, for all sufficiently small \(\varepsilon\),

\[
\langle\mu_{\varepsilon,u},\phi\rangle
\geq c_\phi\frac{u^2}{\sqrt\varepsilon}>0.
\tag{25}
\]

If (1) diverges, the tail pairings of the actual full spectral partial sums on this fixed nonnegative low-band test tend to \(+\infty\). The finite head cannot cancel them.

For completeness, normal convergence also fails in this case, as can be seen at one sufficiently cold fixed temperature. Set \(\beta=2\pi y\). Strip off the common positive oscillator and spectator factors at imaginary \(\tau=iy\). The pure light-circle contribution to the two-block charge correction is

\[
H_{\varepsilon,u}(\beta)
=2\sum_{m\geq1}e^{-\beta\varepsilon m^2}
\left(1-e^{-\beta u\varepsilon m^2}\right)^2.
\tag{26}
\]

The same derivative Riemann-sum estimate, now for the Gaussian, gives

\[
H_{\varepsilon,u}(\beta)
=\frac{\sqrt\pi}{\sqrt{\beta\varepsilon}}\,b(u)+O_\beta(u^2).
\tag{27}
\]

Every complementary two-block charge has either a nonzero first-circle charge or a nonzero charge in the heavy second-circle direction. Its unboosted dimension is at least \(1/2\). This charge set is preserved by the first-circle involutions. The mixed fourth derivative estimate used in (19), retaining part of the Gaussian to use that lower bound, gives for \(\beta\geq1\)

\[
\left|\mathcal R_K^{(2),\mathrm{comp}}(d,u;i\beta/(2\pi))\right|
\leq C\frac{u^2}{\sqrt\varepsilon}e^{-\kappa\beta}.
\tag{28}
\]

Here \(\mathcal R_K^{(2),\mathrm{comp}}\) denotes the complementary two-block charge sum, without the common factors. Constants are independent of \(\rho,u,\beta\): derivative factors are polynomials in \(\beta Q_\rho\), absorbed into one part of the Gaussian, another part supplies \(e^{-\kappa\beta}\), and (18) sums what remains.

Choose one fixed \(\beta\) large enough that the coefficient in (28) is smaller than half the leading lower coefficient \(c/\sqrt\beta\) in (24)–(27). Then choose \(\varepsilon\) sufficiently small to absorb the \(O_\beta(u^2)\) error. Restoring the common positive factors proves

\[
\mathcal R_K(d,u;i\beta/(2\pi))
\geq c_{\beta,K}\frac{u^2}{\sqrt\varepsilon}
\tag{29}
\]

for that fixed temperature and all sufficiently small \(\varepsilon\). The nonnegative escaping partial sums therefore diverge there when (1) is infinite.

The necessity statements require nonnegative weights and an escaping active sequence. They do not assert a necessary absolute condition for signed or renormalized sums.

## Lower support edge under nonnegative weighting

Now allow arbitrary \(\varepsilon_j\in(0,1/2]\), retain \(w_j\geq0\), and assume (1). Let

\[
\mu=\sum_jw_j\mu_{\varepsilon_j,u_j}
\tag{30}
\]

be the entire pure light-circle distribution on the energy line, rather than its restriction to \((0,B)\). Second-difference estimates prove its convergence on compact tests and on all positive-temperature tests. If there is at least one active term, then

\[
\boxed{\inf\operatorname{supp}\mu
=\inf_{\{j:w_j>0\}}\varepsilon_j.}
\tag{31}
\]

Support here means distributional support. The distribution need not itself be a positive measure.

One must first exclude a distribution concentrated at the origin after infinitely many cancellations. For a fixed smooth compactly supported \(\phi\), define \(\phi_\eta(E)=\phi(E/\eta)\), with \(\eta>0\). In the second-difference integral for a harmonic \(A_m=\varepsilon m^2\), only \(A_m\leq C_\phi\eta\) can contribute, and

\[
\begin{aligned}
|\langle\mu_{\varepsilon,u},\phi_\eta\rangle|
&\leq C_\phi u^2
\sum_{m\leq\sqrt{C_\phi\eta/\varepsilon}}
\frac{(\varepsilon m^2)^2}{\eta^2}\\
&\leq C'_\phi u^2\sqrt{\frac{\eta}{\varepsilon}}.
\end{aligned}
\tag{32}
\]

The expression is zero when \(\varepsilon>C_\phi\eta\). Hence

\[
|\langle\mu,\phi_\eta\rangle|
\leq C'_\phi\sqrt\eta
\sum_{\varepsilon_j\leq C_\phi\eta}
\frac{w_ju_j^2}{\sqrt{\varepsilon_j}}
=o(\sqrt\eta).
\tag{33}
\]

If \(\mu\) vanished on some \((0,b)\), its restriction near zero would be supported at the single point zero, since it has no support at negative energies. Every such distribution is a finite sum of derivatives of \(\delta_0\). Testing scaled prescribed jets in (33) forces every coefficient to vanish. Thus an empty positive interval also gives a neighborhood of zero on which \(\mu=0\); there is no hidden \(\delta_0\) or derivative remainder.

All exponential tests below use a smooth left cutoff equal to one on the nonnegative energy axis; this avoids growth toward negative infinity and does not change any pairing. Its absolutely defined Laplace transform is

\[
L_\mu(\beta)
=2\sum_jw_j\sum_{m\geq1}
e^{-\beta\varepsilon_jm^2}
\left(1-e^{-\beta u_j\varepsilon_jm^2}\right)^2.
\tag{34}
\]

Every term on the right is nonnegative. Suppose \(\mu=0\) on \((0,b)\) and choose an active index with \(\varepsilon_j<b\). Pick

\[
\varepsilon_j<b_0<b_1<b
\]

and a smooth cutoff \(\chi\) equal to one below \(b_0\) and zero above \(b_1\). The preceding origin argument gives

\[
L_\mu(\beta)=\langle\mu,(1-\chi)e^{-\beta E}\rangle.
\tag{35}
\]

For \(\beta\geq1\), the second derivative of the test on the right vanishes below \(b_0\) and obeys

\[
\left|\partial_E^2\bigl[(1-\chi)e^{-\beta E}\bigr]\right|
\leq C_\chi(1+\beta^2)e^{-(\beta-1)b_0}e^{-E}.
\tag{36}
\]

Apply the second-difference integral, and use

\[
\sum_{m\geq1}(\varepsilon m^2)^2e^{-\varepsilon m^2}
\leq \frac{C}{\sqrt\varepsilon}.
\]

The argument of the second derivative is \((1+t)\varepsilon m^2\geq\varepsilon m^2\), so no loss of the cutoff exponent \(b_0\) is needed. Equations (1) and (36) imply

\[
|L_\mu(\beta)|
\leq C_\chi(1+\beta^2)e^{-(\beta-1)b_0}S.
\tag{37}
\]

But the selected \(j,m=1\) term of (34) gives

\[
L_\mu(\beta)
\geq2w_je^{-\beta\varepsilon_j}
\left(1-e^{-\beta u_j\varepsilon_j}\right)^2.
\tag{38}
\]

Since \(u_j>0\) and \(\varepsilon_j<b_0\), (37) and (38) contradict each other as \(\beta\to\infty\). Therefore \(\mu\) cannot vanish on an interval \((0,b)\) containing an active primitive energy. Every constituent is supported in \([\varepsilon_j,\infty)\), which supplies the opposite support inclusion and proves (31).

In particular, if the active primitive energies have infimum zero, the actual full tower has nonzero distributional support in every interval \((0,b)\) with \(b<B\). This conclusion accounts for all harmonic and endpoint collisions.

## Application to a gapped background

Let \(\mathcal F\) be any background at the same central charge \(c=K\), using the same primary normalization, whose candidate nonvacuum primary distribution vanishes on \(0<\Delta<b_*\), with \(b_*>0\). Suppose a tower has nonnegative weights, satisfies (1), and has \(\inf_{w_j>0}\varepsilon_j=0\). The actual tower distribution agrees with (30) below \(B\). Equation (31) therefore makes the combined distribution nonzero in every interval

\[
0<\Delta<b<\min(B,b_*).
\tag{39}
\]

It cannot be the locally finite admissible primary spectrum required in [the conjecture statement](../input/statement.md): finitely many positive-weight pairs below a fixed dimension imply a strictly positive minimum dimension. If the combined distribution is not a positive measure, positivity already fails; if it is a measure with support accumulating at zero, the required finite number of weight pairs fails. No assumption that the individual tower is positive is made.

The unreplaced uniform background completion \(\mathcal F_K\) is an explicit application. Equation (20) in [uniform-background-route.md](uniform-background-route.md#extraction-from-the-infinite-distribution) bounds every original metric and every active scalar path, including its fixed half-integral background, by

\[
\Delta_{\sigma G_M,B}(p,n)
\geq\frac{|p|^2+|n|^2}{72},
\qquad 1\leq\sigma\leq1+t_M\leq2.
\tag{40}
\]

The fixed base obeys the same weaker bound. The zero charge has no nonzero oscillator excitation below dimension one. Consequently its nonvacuum state distribution, and hence its primary distribution, vanish on \(0<\Delta<1/72\). Thus no nonnegative varying-radius tower with (1) and primitive energies accumulating at zero repairs this background into an admissible spectrum.

For an escaping nonnegative sequence with infinite (1), the previous section already excludes convergence of the actual modular and spectral sums. Together the two alternatives exclude nonnegative radius-escape towers of this form as a repair of the specified background. This does not cover signed escaping weights or different backgrounds with their own compensating accumulation.

## Actual failure of the moving-center telescoper

Set

\[
d_0=\frac{\sqrt2}{4},\qquad
N\in\mathbb Z,\quad N\geq32,\qquad
d_j=d_0(N+j),\qquad
u_j=\frac1{N+j},\qquad
w_j=j+1,\qquad j\geq0.
\tag{41}
\]

Here \(\rho_j^2=\sqrt2/(N+j)\), so every finite correction satisfies the exact chiral-row condition (7). All weights are positive integers. At the primitive momentum level the centers move by \(d_0\), and

\[
\sum_{j\geq0}(j+1)
\left[
\delta_{d_0(N+j)}
-2\delta_{d_0(N+j+1)}
+\delta_{d_0(N+j+2)}
\right]
=\delta_{d_0N}
\tag{42}
\]

as a locally finite distribution. For each momentum harmonic the same identity holds after multiplication of the energies by \(m^2\). Since only finitely many pairs \((j,m)\) can enter a fixed bounded momentum-energy window, the full pure momentum contribution also telescopes to the positive measure \(2\sum_{m\geq1}\delta_{d_0Nm^2}\).

The dual light energies are instead

\[
\varepsilon_j=\frac1{4d_j}
=\frac{\sqrt2}{2(N+j)}.
\tag{43}
\]

Their weighted convergence terms obey

\[
\frac{w_ju_j^2}{\sqrt{\varepsilon_j}}
=2^{1/4}\frac{j+1}{(N+j)^{3/2}}
\asymp j^{-1/2}.
\tag{44}
\]

They are not summable. By (25), every fixed nonnegative nonzero bump in \((0,B)\) has partial-sum pairings diverging to \(+\infty\), with growth of order \(\sqrt M\) through index \(M\). Equation (29) also gives divergence at a fixed sufficiently cold imaginary temperature. This explicit sum is therefore not a normally convergent modular correction or a convergent spectral distribution, even though its entire pure momentum branch telescopes positively and every finite summand has integer coefficients and both zero chiral rows.

## Scope and verification

The contribution beyond the fixed-radius tower obstruction is the exact duality, a uniform full low-band classification at degenerating radius, the \(\varepsilon^{-1/2}\) convergence cost of all winding harmonics, and the support obstruction for nonnegative weights. In particular, primitive telescoping cannot be used as a convergence argument for the Narain sum.

The absolute condition (1) suffices for signed series as well, but the necessity and lower-support-edge arguments use nonnegative weights. Signed sums, additional corrections with their own low accumulation, radius-dependent larger boosts, and separate renormalized limits remain open. An infinite series of finite row-zero corrections still needs control of its chiral projections. No positive complete spectrum, unbounded-central-charge counterexample, or proof of Conjecture C is established here.

Two independent reviewers read the complete artifact. The first accepted every claim, including the arithmetic chiral rows, uniform convergence, cold-temperature divergence, support theorem, background application and explicit telescoper. The second independently accepted the complete low-band classification, the lower-support-edge proof with origin delta derivatives excluded, and the background support and local-finiteness argument. Separate thermal and algebra reviews accepted the uniform Gaussian derivative estimate and its cold-temperature application. Review made the integer condition on N explicit, designated one light branch at the tied radius, and stated the common central-charge normalization in the background application. Local links, display delimiters, fixed-input hashes and whitespace were checked. This note is frozen.
