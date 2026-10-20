# A growing angular Gram for the actual repair form

The full corrected repair operator has a growing family of genuine angular near-null vectors with a uniform sharp energy Gram. Integer-spin sampling is retained in the proof.

Let \(M=M(B)\) be an integer with

$$
 M\longrightarrow\infty,\qquad M=o(B^{1/4}).
 \tag{1}
$$

The explicit choice \(M=\lfloor B^{1/5}\rfloor\) is permitted. There are vectors \(F_{B,1},\ldots,F_{B,M}\) on the unchanged shaped domain \(\Omega_B\) whose actual energy Gram

$$
 \mathsf E_B=
 \big(\langle F_{B,j},(I+R_{\Omega_B})F_{B,k}\rangle\big)_{j,k=1}^M
 \tag{2}
$$

obeys

$$
 \boxed{\displaystyle
 e^{-(8\pi+\epsilon_B)B}\|c\|_2^2
 \le c^*\mathsf E_Bc
 \le e^{-(8\pi-\epsilon_B)B}\|c\|_2^2,
 \qquad \epsilon_B\longrightarrow0 .}
 \tag{3}
$$

The same \(\epsilon_B\) works for every coefficient vector \(c\in\mathbb C^{M(B)}\). In particular every eigenvalue has rate \(-8\pi B\), and the condition number is \(e^{o(B)}\).

These modes have exact coefficient representations in the current two-Bessel system with pole order \(12M\), polynomial degree at most \(22M+32\), and coefficient cost \(e^{O(M\log B)}\). Thus they fit inside the unchanged all-spin transport degree budget. The companion [source projection result](growing-angular-source.md) uses (3) to control the entire growing span, rather than one mode at a time. This span does not exhaust the full inverse problem.

The [entry](../ENTRY.md) was read in full. The accepted full-kernel null closure is established in [angular-null-window.md](angular-null-window.md), and the sharp shaped inverse upper rate in [derivative-window-energy.md](derivative-window-energy.md). The new steps here are the uniform growing-order Bessel estimate, the actual integer-row sampling inequality, and their combination into (3).

## Harmonic family

Use the physical momentum coordinates

$$
 E=\frac{p_L^2+p_R^2}{2},\qquad
 J=\frac{p_L^2-p_R^2}{2},\qquad
 d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}.
 \tag{4}
$$

The scalar row uses \(dE/E\). The shaped domain contains the disk \(E\le B\) and is given by

$$
 \Omega_B=
 \{E\ge|J|:\sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\}.
 \tag{5}
$$

Set

$$
 \nu=8M+32,\qquad
 \Lambda=4\pi B,\qquad
 R_*=10^4(M+1)^2,
 \tag{6}
$$

and define the same exact radial Bessel seeds as before:

$$
 \begin{aligned}
 f_{n,B}(E)
 &=\mathbf1_{E\le B}(1-E/B)^{n/2}
          I_n(\Lambda\sqrt{1-E/B}),\\
 T_{n,B}(E)&=\mathcal Hf_{n,B}(E)
 =\Lambda^{n+1}
   \frac{J_{n+1}(\Lambda\sqrt{E/B-1})}
        {(\Lambda\sqrt{E/B-1})^{n+1}},\\
 d_\nu&=I_\nu(\Lambda)-I_{\nu+1}(\Lambda),\qquad
 v_{\nu,B}=(f_{\nu,B}-T_{\nu,B})/d_\nu .
 \end{aligned}
 \tag{7}
$$

Every Bessel quotient is evaluated by its entire power series at the transition. For sufficiently large \(B\), the denominator is positive.

Let

$$
 \mathsf a^\dagger=p-\frac1{2\pi}\nabla_p,\qquad
 H_\ell(p)=\operatorname{Re}(p_L+ip_R)^\ell .
 \tag{8}
$$

For \(m=1,\ldots,M\), put \(\ell=4m\) and define

$$
 \boxed{\displaystyle
 V_{B,m}
 =\frac{H_{4m}(\mathsf a^\dagger)v_{\nu,B}}
        {2^{4m}(2R_*)^{2m}},
 \qquad
 F_{B,m}=\mathbf1_{\Omega_B}V_{B,m}.}
 \tag{9}
$$

The normalization in (9) is part of the stated Gram theorem. It does not depend on a source or on the compensator.

For any radial function \(h(E)\), the harmonic identity is

$$
 H_\ell(\mathsf a^\dagger)h(E)
 =H_\ell(p)
   \left(1-\frac1{2\pi}\partial_E\right)^\ell h(E).
 \tag{10}
$$

One direct proof uses the complex null vector \(z=(1,i)\): \(z\cdot z=0\), so \(z\cdot\nabla_p\) differentiates \(h(E)\) by multiplication with \(z\cdot p\), and does not differentiate the subsequent powers of \(z\cdot p\). Taking the real part proves (10).

With Fourier convention \(e^{-2\pi ip\cdot q}\),
\(\mathcal F\mathsf a^\dagger=-i\mathsf a^\dagger\mathcal F\). Therefore \(H_{4m}(\mathsf a^\dagger)\) commutes with \(\mathcal F\), and every \(V_{B,m}\) is Fourier odd. It is separately even in \(p_L,p_R\), symmetric in the spin, and has \(V_{B,m}(0)=0\).

The compact seed before Fourier subtraction has at least
\(\nu-4m-1\ge4M+31\) continuous derivatives. Smooth radial approximation and the same weighted Fourier argument as in [angular-null-window.md](angular-null-window.md) place each vector in the actual completion domain. Consequently

$$
 \boxed{(I+R)V_{B,m}=0.}
 \tag{11}
$$

This statement uses the full corrected \(R\), including the scalar rank term. The scalar trace of (9) need not vanish. It is \(O(E^{2m})\) at zero, so its scalar Hilbert and kernel integrals are well defined. Nonzero-spin edges have only the original integrable reference singularity.

## Uniform radial estimate

For an integer \(L\) with \(\nu\ge L+1\), define

$$
 a_L(E)=2^{-L}
 \left(1-\frac1{2\pi}\partial_E\right)^L v_{\nu,B}(E).
 \tag{12}
$$

There are absolute constants \(C,\epsilon_0>0\) such that

$$
 \boxed{\displaystyle
 a_L(E)=e^{-2\pi E}
 \left[L+1-4\pi E+
 O\!\left(\frac{(\nu+L+E+1)^3}{B}\right)\right]}
 \tag{13}
$$

whenever \(E\ge0\) and \((\nu+L+E+1)^2/B\le\epsilon_0\). The constant in the remainder is independent of all growing indices.

Here is a derivation retaining that uniformity. The integer-order integral representation

$$
 I_n(z)=\frac1\pi\int_0^\pi e^{z\cos\theta}\cos(n\theta)\,d\theta
 \tag{14}
$$

is [DLMF 10.32.3](https://dlmf.nist.gov/10.32.E3). Write \(A(z)=e^z/\sqrt{2\pi z}\). Gaussian comparison near \(\theta=0\), with the elementary exponential tail away from zero, gives

$$
 \begin{aligned}
 \frac1\pi\int_0^\pi e^{z\cos\theta}\,d\theta
 &=A(z)\big[1+(8z)^{-1}+O(z^{-2})\big],\\
 \frac1\pi\int_0^\pi \theta^2e^{z\cos\theta}\,d\theta
 &=A(z)\big[z^{-1}+O(z^{-2})\big],\\
 \frac1\pi\int_0^\pi \theta^4e^{z\cos\theta}\,d\theta
 &\le C A(z)z^{-2}.
 \end{aligned}
 \tag{15}
$$

Expanding only the cosine in (14), with remainder at most \(n^4\theta^4/24\), proves uniformly for integer \(n\ge0\)

$$
 I_n(z)=A(z)
 \left[1-\frac{4n^2-1}{8z}
       +O\!\left(\frac{(n+1)^4}{z^2}\right)\right].
 \tag{16}
$$

The normalization must be estimated as a difference, rather than by subtracting two unrelated remainders. Put \(a_\nu=\nu+\tfrac12\). The identity

$$
 \cos(\nu\theta)-\cos((\nu+1)\theta)
 =2\sin(a_\nu\theta)\sin(\theta/2)
 =a_\nu\theta^2+
 O\!\big(a_\nu(a_\nu^2+1)\theta^4\big)
 \tag{17}
$$

and (15) give

$$
 d_\nu=A(\Lambda)\frac{a_\nu}{\Lambda}
 \left[1+O\!\left(\frac{(\nu+1)^2}{\Lambda}\right)\right].
 \tag{18}
$$

In particular this denominator is bounded below by half its positive main term under the hypothesis of (13), after reducing \(\epsilon_0\).

The exact derivative shifts give

$$
 a_L(E)=
 2^{-L}\sum_{k=0}^L\binom Lk
 \frac{f_{\nu-k,B}(E)-T_{\nu+k,B}(E)}{d_\nu}.
 \tag{19}
$$

For \(q=1-E/B\), \(z=\Lambda\sqrt q\), \(n_1=\nu-k\), \(n_2=\nu+k+1\), and \(N=\nu+L+1\), the numerator in (19), divided by \(A(z)\), is

$$
 q^{n_1/2}\left[1-\frac{4n_1^2-1}{8z}+O(N^4/B^2)\right]
 -
 q^{-n_2/2}\left[1-\frac{4n_2^2-1}{8z}+O(N^4/B^2)\right].
 \tag{20}
$$

The smallness hypothesis ensures that every exponential Taylor multiplier in (20) is bounded by an absolute constant. Using

$$
 n_1+n_2=2a_\nu,\qquad
 \frac{(4n_2^2-1)-(4n_1^2-1)}8
 =a_\nu(2k+1),
 \tag{21}
$$

the expression (20) equals

$$
 \frac{a_\nu}{\Lambda}(2k+1-4\pi E)
 +O\!\left(\frac{N^2E^2+N^3E+N^4}{B^2}\right).
 \tag{22}
$$

Since \(N/a_\nu\le2\), division by (18) makes the error at most \(C(N E^2+N^2E+N^3)/B\), together with the denominator correction of the same total cubic size. Finally,

$$
 \frac{A(z)}{A(\Lambda)}
 =e^{-2\pi E}\left[1+O\!\left(\frac{E+E^2}{B}\right)\right].
 \tag{23}
$$

Its multiplication by the main term adds at most \(C(N+E)(E+E^2)/B\). Binomial averaging replaces \(2k+1\) by \(L+1\). These estimates prove (13).

For the shell \(R_*\le E\le R_*+1\), \(\nu=8M+32\), and \(L\le4M\), the error in (13) is \(O(M^6/B)\). Its ratio to the main term, whose size is comparable to \(R_*\), is \(O(M^4/B)=o(1)\). Therefore, uniformly in \(m\le M\) and in this shell,

$$
 |a_{4m}(E)|\ge cR_*e^{-2\pi E}.
 \tag{24}
$$

## Sampling on the integer hyperbola

The needed angular lower bound is for the actual integer-spin rows, not a replacement by continuous spin.

For a noninteger \(E>1\), set

$$
 \theta_J=\frac12\arccos(J/E),
 \qquad J\in\mathbb Z,\quad |J|<E,
 \qquad
 w_J(E)=\frac1{\sqrt{E^2-J^2}}.
 \tag{25}
$$

These nodes lie in \([0,\pi/2]\). Their largest angular gap, including the gaps to the endpoints, is at most \(\pi/\sqrt E\). Let \(I_J\) be their angular Voronoi cells, with the first and last cells extended to the endpoints. Elementary integration of
\(d\theta/dJ=-1/(2\sqrt{E^2-J^2})\) gives

$$
 |I_J|\le C_0 w_J(E),\qquad
 \sup_{\theta\in I_J}|\theta-\theta_J|
 \le\frac{\pi}{\sqrt E},
 \tag{26}
$$

for an absolute \(C_0\). The constants are uniform even when \(E\) approaches an integer. For example, on a positive interior row, writing \(x=E-J\ge1\) yields

$$
 \int_J^{J+1}\frac{ds}{\sqrt{E^2-s^2}}
 \le
 \frac{2}{\sqrt{E+J}(\sqrt x+\sqrt{x-1})}
 \le2w_J(E).
 \tag{27}
$$

At the outermost row, the omitted endpoint gap obeys
\(\theta_J\le w_J(E)\), by \(t\sin t\le2(1-\cos t)\) with \(t=2\theta_J\). Reflection handles the other endpoint. The finitely many central cases have the same bound.

For any cosine polynomial

$$
 P(\theta)=\sum_{m=1}^M b_m\cos(4m\theta),
 \tag{28}
$$

Cauchy–Schwarz along each cell gives

$$
 \int_{I_J}|P(\theta)-P(\theta_J)|^2\,d\theta
 \le\frac{\pi^2}{E}\int_{I_J}|P'(\theta)|^2\,d\theta.
 \tag{29}
$$

The exact trigonometric norm identities on \([0,\pi/2]\) imply

$$
 \|P\|_{L^2}^2=\frac\pi4\sum_{m=1}^M|b_m|^2,\qquad
 \|P'\|_{L^2}^2\le16M^2\|P\|_{L^2}^2.
 \tag{30}
$$

Using \(|P|^2\le2|P(\theta_J)|^2+2|P-P(\theta_J)|^2\), equations (26)–(30) prove

$$
 \boxed{\displaystyle
 \sum_{|J|<E}
 \frac{|P(\theta_J)|^2}{\sqrt{E^2-J^2}}
 \ge c_0\sum_{m=1}^M|b_m|^2
 \quad\text{if }E\ge64\pi^2M^2.}
 \tag{31}
$$

Integer values of \(E\) are irrelevant to the subsequent energy integral. In particular the exceptional point values at spin openings are not discarded intervals or missing rows.

## Interior Hilbert Gram

At polar angle \(\theta_J\),

$$
 H_{4m}(p)=(2E)^{2m}\cos(4m\theta_J).
 \tag{32}
$$

For coefficients \(c_m\), the actual physical trace of (9) is therefore

$$
 \sum_{m=1}^M c_mV_{B,m}(E,J)
 =\sum_{m=1}^M
 c_m a_{4m}(E)(E/R_*)^{2m}\cos(4m\theta_J).
 \tag{33}
$$

This is an exact separated formula; no angular approximation to the Bessel amplitudes has been made.

For all sufficiently large \(B\), the shell \([R_*,R_*+1]\) is contained in \(E<B\), hence in \(\Omega_B\). It also satisfies the sampling condition in (31). Apply that inequality to (33), use \(E/R_*\ge1\) and (24), and integrate over the shell. One obtains the uniform actual Hilbert bound

$$
 \boxed{\displaystyle
 \left\|\sum_{m=1}^M c_mF_{B,m}\right\|^2
 \ge cR_*^2e^{-4\pi(R_*+1)}\|c\|_2^2
 \ge e^{-C(M+1)^2}\|c\|_2^2.}
 \tag{34}
$$

This proves that the \(M\) physical vectors are independent and controls all cancellations between them. In particular diagonal norm estimates alone are not being substituted for a Gram lower bound.

## Exterior form and sharp energy Gram

Outside \(\Omega_B\), one has \(E\ge B\), and the compact part of (19) vanishes. Thus the exterior is

$$
 W_{B,m}=
 -\mathbf1_{\Omega_B^c}
 \frac{H_{4m}(p)}{(2R_*)^{2m}d_\nu}
 2^{-4m}\sum_{k=0}^{4m}\binom{4m}{k}T_{\nu+k,B}(E).
 \tag{35}
$$

For \(B\le E\le2B\), the entire quotient estimate

$$
 \left|\frac{J_n(s)}{s^n}\right|\le\frac1{2^n n!}
 \tag{36}
$$

and (18) give an upper bound
\(\exp[-4\pi B+C(M+1)\log(2+B)]\) for (35).
On \(E\ge2B\), \(|J_n(s)|\le1\) gives

$$
 |W_{B,m}(E,J)|
 \le CB^{3/2}e^{-4\pi B}
 (2E)^{2m}(E/B-1)^{-(\nu+1)/2}.
 \tag{37}
$$

The omitted normalization \((2R_*)^{-2m}\) only improves this bound. The power margin
\(\nu-4m\ge4M+32\) is uniform. Using the actual all-spin annular mass estimate

$$
 \sum_J\int_{\max(Y,|J|)}^{2Y}d\omega_J(E)\le CY
 \qquad(Y\ge1),
 \tag{38}
$$

dyadic summation proves, uniformly for \(m\le M\),

$$
 \begin{aligned}
 \int(1+E)^2|W_{B,m}|\,d\omega
 &\le e^{-4\pi B+C(M+1)\log(2+B)},\\
 \|W_{B,m}\|^2
 &\le e^{-8\pi B+C(M+1)\log(2+B)}.
 \end{aligned}
 \tag{39}
$$

The full kernel bound

$$
 |R_{J,J'}(E,E')|
 \le C\log(2+E')\sqrt{EE'}
 \tag{40}
$$

makes the exterior form absolutely convergent, including its rank correction. For \(W_c=\sum_mc_mW_{B,m}\), Cauchy–Schwarz in the coefficient index and (39) give

$$
 |Q(W_c)|
 \le e^{-8\pi B+C(M+1)\log(2+B)}\|c\|_2^2,
 \tag{41}
$$

after absorbing the factor \(M\) in the displayed error. Positive-band truncation justifies the positive extension of this form.

The exact null identity (11) implies

$$
 Q_{\Omega_B}\!\left(\sum_mc_mF_{B,m}\right)=Q(W_c).
 \tag{42}
$$

Since \(M\log B=o(B)\), this proves the upper inequality in (3).

For the lower bound, the established shaped inverse estimate says

$$
 \|P_{\Omega_B}^{-1}\|\le e^{8\pi B+o(B)},
 \qquad P_{\Omega_B}=I+R_{\Omega_B}.
 \tag{43}
$$

This is an estimate on the same operator for every \(B\), independent of the angular dimension. Combining positivity, (34), and (43),

$$
 \begin{aligned}
 Q_{\Omega_B}\!\left(\sum_mc_mF_{B,m}\right)
 &\ge
 \frac{\|\sum_mc_mF_{B,m}\|^2}{\|P_{\Omega_B}^{-1}\|}\\
 &\ge
 e^{-8\pi B-o(B)-C(M+1)^2}\|c\|_2^2.
 \end{aligned}
 \tag{44}
$$

Since \(M^2=o(B)\), this is the lower inequality in (3).

The proof also gives the dual-field estimate

$$
 q_{B,m}:=-RF_{B,m}=V_{B,m}+RW_{B,m},
 \qquad
 |(RW_{B,m})_J(E)|
 \le\sqrt E\,
 e^{-4\pi B+C(M+1)\log(2+B)}
 \tag{45}
$$

uniformly on any physical input band \(E\le C_1B\), where \(C_1\) is fixed. This retains the origin behavior required when the complete source is paired with the window.

## Exact coefficient budget

This section records the concrete interface to the existing transport; it does not repeat its source estimate.

Use \(t=E/B-1\), and set \(T_n=T_{n,B}\). The exact adjacent-order recurrence is

$$
 T_{n+1}=t^{-1}
 \left[\frac{2(n+1)}{\Lambda}T_n-T_{n-1}\right].
 \tag{46}
$$

The two base terms \(T_{32},T_{33}\) are exactly the basis
\(Z=(j_{33}(\Lambda^2t),\Lambda j_{34}(\Lambda^2t))^{\mathsf T}\)
times the common scalar \(\Lambda^{33}\). On \(E<B\),

$$
 f_{n,B}=(-t)^nT_{n-1}.
 \tag{47}
$$

Every order in (19), for the present family, lies between \(32\) and \(12M+32\), including the order in (47). Multiplying each coefficient row by \(t^{12M}\) therefore clears every denominator arising from (46); the resulting polynomial row for a \(T_n\) has degree at most \(12M\).

The factor \((-t)^{\nu-k}\) in (47) adds at most \(8M+32\). The harmonic \(H_{4m}(E,J)\), viewed as an energy polynomial on a fixed row, adds at most \(2M\). Thus, in the normalization \(C=\Lambda^{33}/d_{33}\) of [angular-module-transport.md](angular-module-transport.md),

$$
 V_{B,m,J}(E)=C\,t^{-r}\mathsf T_{m,J}(t,\Lambda)\,Z,
 \qquad
 \boxed{r=12M,\quad
 \deg_t\mathsf T_{m,J}\le22M+32.}
 \tag{48}
$$

For all used source spins \(|J|\le\kappa a\), \(B=\beta a\), the coefficient norms satisfy

$$
 \|\mathsf T_{m,J}\|_{\mathrm{coeff},1}
 \le \exp[C(M+1)\log(2+B)].
 \tag{49}
$$

Indeed, (46) uses \(O(M)\) steps, with coefficients bounded by a fixed power of \(B+M\); the binomial average in (19) has total coefficient mass one; harmonic coefficients after \(E=B(1+t)\) have the stated exponential bound; and (18) gives \(d_{33}/d_\nu=O(1)\). The normalization \((2R_*)^{-2m}\) does not increase the cost. These observations prove (49) uniformly, rather than inferring a size bound from the degree alone.

For the unchanged transport budget \(K=\lfloor10^{-4}a\rfloor\), (1) gives eventually

$$
 r\le K,\qquad
 \deg\mathsf T_{m,J}-r\le10M+32\le K+33.
 \tag{50}
$$

All coefficient, dimension, tail, and energy-Gram losses are subexponential in \(a\). This is the quantitative input needed for the growing-span source projection estimate.

The result covers angular order \(4M=o(B^{1/4})\) with the specific radial seed and normalization (9). It gives neither an energy Gram for angular order proportional to \(B\), nor completeness of these vectors among the small-energy directions of the actual operator. The full inverse-energy complement remains open. The [threshold-source reduction](threshold-source-reduction.md) controls the anchor for this same compensator conditional on a strict bound for that full inverse; the anchor is therefore not an additional independent estimate required after such a bound.
