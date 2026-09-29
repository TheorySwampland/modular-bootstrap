# Linear angular resolution with the actual vacuum

The positive Fourier transform of the S-transformed Virasoro vacuum extends the angular construction from \(M=O(\sqrt a)\) to \(M=O(a)\). The statement below has an explicit exponential rate condition, exact integer multiplicities, a unit atom at the prescribed gap, and an exact thermal anchor. All estimates hold for every sufficiently large real \(a\), uniformly over the allowed angular grids.

This is a theorem about selected crossing equations. Its candidates have finite support and fail full modular invariance. It does not produce a member of \(\mathcal U_c\), improve the proven κ existence interval, or identify a universal angular-resolution threshold. It does show that the \(\sqrt a\) angular restriction in the [earlier rectangular-grid construction](../vacuum-integer-dual/angular-grid.md) was a limitation of its positivity estimate.

## Theorem

Fix

\[
0<v<\frac{\sqrt3}{2},\qquad 0<\kappa\le1,
\qquad 0<\sigma<v^{-2},\qquad T=3/v.
\tag{1}
\]

Define

\[
I_v(\sigma)=2\pi\left[\frac2v-
\sqrt{v^{-2}+\sigma}-\sqrt{v^{-2}-\sigma}\right],
\qquad
\delta_c(v)=\frac{2\pi(3/4-v^2)}v.
\tag{2}
\]

Assume the strict rate condition

\[
I_v(\sigma)<\delta_c(v).
\tag{3}
\]

For every sufficiently large real \(a\), and every odd positive integer \(M=2r+1\) satisfying

\[
M\le2\sigma a,
\tag{4}
\]

there is a finite primary measure

\[
\mu_a=\delta_{(\kappa a,0)}+
\sum_{J=-r}^{r}n_J\delta_{(a/v^2+x_J,J)}
+n_A\delta_{(aT^2+x_A,0)},
\qquad n_J,n_A\in\mathbb Z_{>0},
\tag{5}
\]

with exact gap \(\kappa a\), purity \(E\ge|J|\), and

\[
F_a(j/M+iv)=F_a(S(j/M+iv))\quad(-r\le j\le r),
\qquad F_a(iT)=F_a(i/T).
\tag{6}
\]

Here \(F_a\) contains the exact unique Virasoro vacuum specified in the problem. Opposite spins have equal multiplicities and equal energies. The energy correction obeys the uniform bound

\[
\max\{|x_A|,\max_J|x_J|\}
\le C a\exp\left[-\left(\frac{4\pi}v-I_v(\sigma)\right)a\right].
\tag{7}
\]

The finite candidate is T invariant, locally finite, and convergent at every positive temperature. It satisfies the strict canonical cap

\[
P_{\mu_a}(1/T)<\mathcal M_{a,\kappa a,T},
\quad
\mathcal M_{a,b,T}
=\frac{\sqrt T\,[V_a(iT)-V_a(i/T)]}
{1-T e^{-2\pi(T-T^{-1})b}},
\tag{8}
\]

where the denominator is positive for large \(a\). The constants \(C\) and the threshold in this theorem depend on \(v,\sigma,\kappa\), but not on \(M\) or on an arithmetic property of \(a\).

The parity restriction in (5) is a sufficient ansatz used for this construction. It is not an assumption on the target spectral class. Under this ansatz, the \(M\) angular values contain \((M+1)/2\) independent real equations, still of order \(a\) when \(M\) is proportional to \(a\).

## Positive continuous Fourier density

Use \(E=\widehat E\), and write

\[
V_a(w)=\sqrt{\operatorname{Im}w}\,e^{2\pi a\operatorname{Im}w}Q(w),
\qquad Q(w)=|1-e^{2\pi iw}|^2,
\]

\[
g_w(E,J)=\sqrt{\operatorname{Im}w}
\,e^{-2\pi\operatorname{Im}wE+2\pi i\operatorname{Re}wJ}.
\tag{9}
\]

For \(a>2\), the positive function

\[
\rho_a(x)=\sqrt2\,x^{-1/2}
\left[\cosh(2\pi\sqrt{2ax})-
\cosh(2\pi\sqrt{2(a-2)x})\right],\qquad x>0,
\tag{10}
\]

obeys

\[
\int_0^\infty\rho_a(x)e^{-\beta x}\,dx
=\sqrt{\frac{2\pi}{\beta}}\left[
 e^{2\pi^2a/\beta}-e^{2\pi^2(a-2)/\beta}\right]
\quad(\operatorname{Re}\beta>0).
\tag{11}
\]

Indeed, substitute \(x=s^2\) and use the Gaussian integral; the complex identity follows by holomorphic continuation in the right half-plane. This is an exact identity, including the vacuum null-state subtraction.

Normalize the S-vacuum on the warm line by

\[
H_{a,v}(u)=\frac{V_a(S(u+iv))}{\sqrt v\,e^{2\pi a/v}}
=\frac{e^{2\pi av/(u^2+v^2)-2\pi a/v}}{\sqrt{u^2+v^2}}
Q(S(u+iv)).
\tag{12}
\]

Taking the product of (11) at \(\beta=2\pi(v-iu)\) and its conjugate gives

\[
H_{a,v}(u)=\int_{\mathbb R}p_{a,v}(J)e^{2\pi iuJ}\,dJ,
\]

\[
p_{a,v}(J)=\frac12 e^{-2\pi a/v}
\int_{|J|}^\infty e^{-2\pi vE}
\rho_a\left(\frac{E+J}{2}\right)
\rho_a\left(\frac{E-J}{2}\right)dE>0.
\tag{13}
\]

The factor \(1/2\) is the Jacobian of \((x,\bar x)\mapsto(E,J)=(x+\bar x,x-\bar x)\). At this stage \(J\) is a continuous Fourier variable, not an allowed physical spin. Integer spins enter through periodization below; the density itself is not substituted for the final spectrum.

For each fixed \(a,v\), the density in (10) is \(O_a(\sqrt x)\) near zero and grows at most polynomially times \(e^{C_a\sqrt x}\). Consequently \(p_{a,v}(J)\le C_{a,v}e^{-\pi v|J|}\), after increasing the constant. Thus \(p\) is integrable, continuous, and summable on the integers. Also \(H_{a,v}(u)=O_{a,v}(|u|^{-3})\) at infinity. These bounds justify Fourier inversion and the periodization identities used next.

## Periodization error

Let

\[
\mathscr P_{a,v}(u)=\sum_{n\in\mathbb Z}H_{a,v}(u+n).
\]

Its Fourier coefficients are \(p_{a,v}(J)>0\) for integer \(J\), and its Fourier series converges absolutely. Therefore the unnormalized inverse discrete Fourier transform gives exactly

\[
\sum_{j=-r}^r e^{-2\pi ijJ/M}\mathscr P_{a,v}(j/M)
=M\sum_{k\in\mathbb Z}p_{a,v}(J+kM)
\ge M p_{a,v}(J).
\tag{14}
\]

The original cold vacuum is \(H\), not \(\mathscr P\), so their difference must be controlled. Since \(\operatorname{Re}(-2\pi i/w)<0\), the elementary integral formula for \(e^z-1\) gives

\[
Q(Sw)\le\frac{4\pi^2}{|w|^2}.
\]

For \(|x|\ge1/2\), equation (12) then gives

\[
H_{a,v}(x)\le4\pi^2(x^2+v^2)^{-3/2}e^{-\delta_ba},
\quad
\delta_b=2\pi\left[\frac1v-\frac v{v^2+1/4}\right]
=\frac{\pi}{2v(v^2+1/4)}.
\tag{15}
\]

The nonzero images of \(|u|\le1/2\) all obey this bound. Since \(\sum_{n\ge1}(n-1/2)^{-3}<10\),

\[
0\le\mathscr P_{a,v}(u)-H_{a,v}(u)
\le80\pi^2e^{-\delta_ba}.
\tag{16}
\]

The inverse-DFT error is therefore at most \(80\pi^2M e^{-\delta_ba}\), uniformly over every allowed grid, including \(M=1\).

## Uniform Fourier lower bound

Write \(e_0=v^{-2}\), \(A_-=e_0-\sigma>0\), and \(A_+=e_0+\sigma\). Restrict the integral (13) to the window

\[
ae_0\le E\le ae_0+1,
\qquad |J|\le\sigma a.
\]

For \(x=(E\pm J)/2\), one has

\[
\frac{aA_-}{2}\le x\le\frac{a(A_++1)}2
\qquad(a\ge1).
\]

Put \(\lambda=2\pi\sqrt{2ax}\) and \(\mu=2\pi\sqrt{2(a-2)x}\). Then

\[
\lambda-\mu\ge2\pi\sqrt{A_-},
\]

and, for all sufficiently large \(a\),

\[
\cosh\lambda-\cosh\mu
=\frac12e^\lambda(1-e^{-(\lambda-\mu)})(1-e^{-(\lambda+\mu)})
\ge\frac14(1-e^{-2\pi\sqrt{A_-}})e^\lambda.
\]

Thus

\[
\rho_a(x)\ge C_\rho a^{-1/2}e^{2\pi\sqrt{2ax}},
\qquad
C_\rho=\frac{1-e^{-2\pi\sqrt{A_-}}}{2\sqrt{A_++1}}>0.
\tag{17}
\]

The function \(\sqrt{e+s}+\sqrt{e-s}\) increases with \(e\) and decreases with \(|s|\). Substitution in (13), using this unit-length window, proves

\[
p_{a,v}(J)\ge\frac{C_p}{a}e^{-Ia},
\quad C_p=\frac12C_\rho^2e^{-2\pi v},
\quad I=I_v(\sigma),
\quad |J|\le\sigma a.
\tag{18}
\]

This lower bound retains exponentially small high-spin Fourier coefficients. The earlier \(M=O(\sqrt a)\) proof used positivity only when a single angular row dominated all the others, which loses precisely this information.

## Exact positive real solution

Start with angular energies and multiplicity scales

\[
E_0=a/v^2,\qquad D=e^{4\pi a/v},\qquad
 d_J=D z_J/M,
\quad -r\le J\le r.
\tag{19}
\]

Each \(d_J\) is the multiplicity at a single signed spin. Normalize the crossing equation at \(w=j/M+iv\) by \(\sqrt v e^{2\pi a/v}\), and apply

\[
(\mathscr D h)_K=\sum_{j=-r}^r e^{-2\pi ijK/M}h_j.
\tag{20}
\]

The direct warm contribution of (19) becomes exactly \(z_K\). If \(Y=v/(u^2+v^2)\) is the cold height, then \(Y>v\), and the normalized cold coefficient before (20) is bounded by

\[
\frac1{Mv}\exp\left[-\frac{2\pi a(Y-v)}{v^2}\right]
\le\frac1{Mv}e^{-\delta_ca}.
\]

The last inequality follows from

\[
\frac{Y-v}{v^2}
=\frac{1-u^2-v^2}{v(u^2+v^2)}
\ge\frac{3/4-v^2}{v},
\qquad |u|\le1/2.
\]

Consequently the transformed angular matrix is

\[
A_{\rm ang}=\mathrm{Id}-K_a,
\qquad \|K_a\|_\infty\le\frac Mv e^{-\delta_ca}.
\tag{21}
\]

The exact transformed source \(b_{\rm ang}\) consists of cold vacuum minus warm vacuum minus the unit pin's warm-minus-cold contribution. Equations (14), (16), and (18) give the cold-vacuum lower bound

\[
\frac{C_p M}{a}e^{-Ia}-80\pi^2M e^{-\delta_ba}.
\]

The warm vacuum is bounded before (20) by \(4e^{-\delta_wa}\), where

\[
\delta_w=2\pi(1/v-v),
\]

and the pin contribution is bounded by \((1+1/v)e^{-2\pi a/v}\). The relevant comparisons are

\[
\delta_b-\delta_c
=\frac{2\pi}{v}\frac{(v^2-1/4)^2}{v^2+1/4}\ge0,
\quad
\delta_w-\delta_c=\frac{\pi}{2v}>0,
\quad
\frac{2\pi}v>\delta_c.
\tag{22}
\]

Thus (3) makes every source error negligible relative to (18), even after all polynomial factors. Uniformly for \(M\le2\sigma a\),

\[
\min_J(b_{\rm ang})_J\ge c\frac Ma e^{-Ia},
\qquad \|b_{\rm ang}\|_\infty\le CM.
\tag{23}
\]

The second estimate follows directly from \(H_{a,v}(u)\le4/v\) and the bounds already displayed. The stronger-looking estimate \(O(M/\sqrt a)\) would not be uniform in \(M\): for \(M=1\), Fourier aliasing makes the source approach the nonzero value \((1-e^{-2\pi/v})^2/v\).

### Thermal anchor

Add a scalar atom with

\[
E_A=aT^2,\quad D_A=e^{4\pi aT},\quad d_A=D_Aw,
\qquad T=3/v.
\tag{24}
\]

Use the crossing equation at the warm point \(i/T\), normalized by \(T^{-1/2}e^{2\pi aT}\). Its direct coefficient of \(w\) is one, its cold coefficient is

\[
T e^{-2\pi aT(T^2-1)},
\]

and its exact source tends to

\[
T(1-e^{-2\pi T})^2>0.
\]

The angular-to-anchor warm coefficient of each \(z_J\) is

\[
\frac1M\exp\left[-\frac{2\pi a(T-1/v)^2}{T}\right]
=\frac1M e^{-8\pi a/(3v)}.
\tag{25}
\]

The cold term is smaller up to a fixed prefactor, since its height \(T\) exceeds \(1/T\). The whole row therefore has norm \(O(e^{-8\pi a/(3v)})\).

Conversely, the anchor-to-angular warm coefficient before the DFT is

\[
\exp[-2\pi av(T-1/v)^2]=e^{-8\pi a/v}.
\tag{26}
\]

Its transformed norm is at most \(M\) times this bound; its cold term has the additional suppression from \(Y>v\). Both cross rates in (25)–(26) exceed \(\delta_c\). The augmented matrix consequently has the form

\[
A_a=\mathrm{Id}+\mathcal E_a,
\qquad \|\mathcal E_a\|_\infty\le CM e^{-\delta_ca}.
\tag{27}
\]

Its exact source \(b_a\) satisfies (23) on angular indices, a positive constant lower bound on the anchor index, and \(\|b_a\|_\infty\le CM\). A Neumann inverse gives

\[
\|A_a^{-1}b_a-b_a\|_\infty\le CM^2e^{-\delta_ca}.
\]

By (3), this correction is smaller than half the angular lower bound in (23). Hence the unique exact solution obeys

\[
\min_J z_J\ge c\frac Ma e^{-Ia},
\qquad \max_J z_J\le CM,
\qquad c\le w\le C.
\tag{28}
\]

The transformed matrix is real: raw rows at \(j\) and \(-j\) are conjugates, and their terms in (20) pair to real numbers. It commutes with reflection of the spin indices, and the source is real and even. Uniqueness makes \(z_J=z_{-J}\). This proves positivity for the exact full complex sampled equations, with the full vacuum and the unit pin retained.

## Integer count and energy correction

Set

\[
n_J=\operatorname{round}(Dz_J/M),\qquad
n_A=\operatorname{round}(D_Aw).
\tag{29}
\]

Choose identical rounding at opposite spins. With \(\Lambda=4\pi/v\), the normalized rounded coefficients satisfy

\[
\widehat z_J=Mn_J/D,
\quad |\widehat z_J-z_J|\le\frac M2e^{-\Lambda a},
\quad
|\widehat w-w|\le\frac12e^{-4\pi aT}.
\tag{30}
\]

All these integers are positive for large \(a\). The bounds (28) persist with fixed-factor slack. Let \(R_a(x)\) denote the augmented normalized crossing residual when these multiplicities are held fixed and the bulk energies are shifted by \(x=(x_J,x_A)\). Since \(\|A_a\|_\infty\) is bounded and \(T>1/v\),

\[
\epsilon_a:=\|R_a(0)\|_\infty\le CM e^{-\Lambda a}.
\tag{31}
\]

The direct angular contribution is exactly \(\widehat z_J e^{-2\pi vx_J}\), even when the shifts differ by spin. Its zero-shift derivative is diagonal with entries \(-2\pi v\widehat z_J\). The direct anchor derivative is \(-2\pi\widehat w/T\). Before the remaining terms are added, the inverse norm is at most \(C(a/M)e^{Ia}\).

Differentiating a cold coefficient multiplies it by its height times \(-2\pi\). All heights lie in a fixed bounded interval depending only on \(v\). Using (21), (25), (26), and \(\widehat z_J\le CM\), the derivative error has norm at most \(CM^2e^{-\delta_ca}\). Its product with the preceding diagonal inverse is bounded by

\[
CaM e^{-(\delta_c-I)a}\longrightarrow0.
\]

Therefore the complete Jacobian \(J_a=DR_a(0)\) is invertible, with

\[
L_a:=\|J_a^{-1}\|_\infty\le C\frac aM e^{Ia}.
\tag{32}
\]

On \(\|x\|_\infty\le1\), direct second-derivative row sums are bounded by \(CM\); the cold and cross terms have norm \(CM^2e^{-\delta_ca}\) times fixed height factors and fixed exponential factors from the unit-radius shifts. Hence

\[
\|DR_a(x)-DR_a(y)\|_\infty\le K_a\|x-y\|_\infty,
\qquad K_a\le CM.
\tag{33}
\]

Take a ball of radius \(r_a=2L_a\epsilon_a\). Equations (31)–(33) give

\[
r_a\le Ca e^{-(\Lambda-I)a},
\qquad
L_aK_ar_a\le Ca^2e^{-(\Lambda-2I)a}.
\tag{34}
\]

The second exponent is positive automatically: by (3),

\[
2I<2\delta_c<4\pi/v=\Lambda.
\]

For all sufficiently large \(a\), \(r_a<1\) and \(L_aK_ar_a<1/2\). The map \(x\mapsto x-J_a^{-1}R_a(x)\) is then a contraction of this ball into itself, since its displacement of zero is at most \(r_a/2\). Its fixed point has \(R_a(x)=0\) and obeys (7).

The map and the ball are invariant under reflection of spin. The unique small solution is therefore real and even: \(x_{-J}=x_J\). Equivalently, contraction can be restricted to this invariant real subspace. No imaginary crossing equation has been dropped.

The estimates are uniform for every real \(a\) above one threshold. Jumps of the rounding function as \(a\) varies do not change this quantifier.

## Spectral condition and cap

The angular bulk satisfies

\[
E-|J|\ge(v^{-2}-\sigma)a-o(1)>0,
\qquad E-\kappa a\ge(v^{-2}-1)a-o(1)>0.
\]

The scalar anchor is still higher. Thus all bulk points remain pure and strictly above the unit pin; the gap is exactly \(\kappa a\). The finite support and integer spins give local finiteness, convergence at every positive temperature, and full T invariance.

Exact thermal crossing at the anchor gives

\[
P(1/T)-TP(T)=\sqrt T\,[V_a(iT)-V_a(i/T)].
\]

Because the positive bulk lies strictly above \(b=\kappa a\),

\[
P(T)<e^{-2\pi(T-T^{-1})b}P(1/T).
\]

Combining these identities proves the strict canonical cap (8), agreeing with the cap in [integer compactness](../../output/integer-compactness.md).

The primary measure is finite. As \(y\downarrow0\), its reduced primary contribution is only \(O(\sqrt y)\), whereas the S-transformed vacuum grows exponentially in \(1/y\). This explicitly prevents full S invariance. ∎

## Explicit rate boundary

The condition (3) is equivalent to

\[
\sqrt{1+\sigma v^2}+\sqrt{1-\sigma v^2}>v^2+\frac54.
\tag{35}
\]

Write \(z=v^2\). If \(z+5/4\le\sqrt2\), every \(0<\sigma<v^{-2}\) satisfies (35). If \(\sqrt2<z+5/4<2\), condition (35) is precisely

\[
\sigma v^2<\frac{z+5/4}{2}\sqrt{4-(z+5/4)^2}.
\tag{36}
\]

For the concrete height \(v=1/2\), this gives

\[
\sigma<\frac{\sqrt{63}}2,
\qquad M\le2\sigma a.
\tag{37}
\]

Thus the theorem as stated allows every fixed angular-count slope below \(\sqrt{63}\simeq7.93725\) at this height. The purity limit of this equal-energy ansatz is \(M/a<2/v^2=8\). The alternative Fourier window below reaches every strict slope below 8; neither statement determines the equality case or the sharp limit of actual finite feasibility.

The theorem rules out an asymptotic exclusion based solely on these angular values, the anchor, positivity, purity, integrality, this exact gap, and the displayed cap: the theorem supplies a candidate meeting all those premises. It does not rule out exclusion with observations approaching the unit circle, additional radial or derivative information, other prefixes or caps, or an infinite sample hierarchy at one fixed \(a\).

## Alternative Fourier window

The fixed Fourier window in (18) need not coincide with the physical energy of the candidate atoms. Fix any \(e>\sigma\), and restrict (13) to \(ae\le E\le ae+1\). The same proof, now with \(A_\pm=e\pm\sigma\), gives

\[
p_{a,v}(J)\ge c_e a^{-1}e^{-I(v,\sigma;e)a},
\quad
I(v,\sigma;e)=2\pi\left[ve+\frac1v-
\sqrt{e+\sigma}-\sqrt{e-\sigma}\right].
\tag{38}
\]

This rate is nonnegative, since the two square roots sum to at most \(2\sqrt e\), while \(ve+v^{-1}\ge2\sqrt e\). Nothing after (18) required the window center to equal \(v^{-2}\). Therefore the whole theorem remains true whenever some fixed \(e>\sigma\) satisfies

\[
I(v,\sigma;e)<\delta_c(v),
\tag{39}
\]

with this rate replacing \(I_v(\sigma)\) in the correction estimate. The actual bulk energy remains \(a/v^2\); purity still requires \(\sigma<v^{-2}\).

**Corollary.** At \(v=1/2\), for every fixed \(0<\kappa\le1\) and \(0<\sigma<4\), all sufficiently large real \(a\) admit the candidates (5)–(8) for every odd \(M\le2\sigma a\). Thus every fixed angular-count slope below 8 is attained within this equal-energy purity regime.

**Proof.** Choose \(e=6\). The rate in (38) increases with \(\sigma\ge0\), and

\[
I(1/2,\sigma;6)\le I(1/2,4;6)
=2\pi(5-\sqrt{10}-\sqrt2)
<2\pi=\delta_c(1/2).
\tag{40}
\]

Apply (39). The strict final inequality follows from \(\sqrt{10}+\sqrt2>4\), and all other assumptions are unchanged. ∎

This corollary reaches the strict purity boundary of the chosen common bulk energy, not an upper bound on how many angular constraints arbitrary spectra can meet. Changing the bulk energy or using spin-dependent energies is not excluded.

## Remaining radial obstruction

The present improvement uses one warm height. It does not combine immediately with \(O(\sqrt a)\) radial layers from the earlier theorem. At spin \(J=\rho a\), the available positivity lower bound is exponentially small and its rate varies with height. An absolute Gaussian offdiagonal bound independent of \(a\), which sufficed for coefficients bounded uniformly away from zero, does not control errors relative to that lower bound. In particular, the earlier absolute-error Neumann estimate cannot establish positivity here. This is a limitation of that estimate, not an infeasibility theorem for the denser radial system. The quantity \(I_v(\rho)\) in (2) comes from a fixed energy window; it is not asserted to be the true saddle decay rate of the Fourier coefficient.

A natural replacement is to use a spin-dependent energy saddle. The exponent in the continuous Fourier integral at \(J=\rho a\), \(E=ea\), is

\[
2\pi a\left[\sqrt{e+\rho}+\sqrt{e-\rho}-ve-\frac1v\right],
\]

whose stationary point satisfies

\[
\frac1{2\sqrt{e+\rho}}+\frac1{2\sqrt{e-\rho}}=v.
\tag{41}
\]

For \(\rho\ne0\), this saddle differs from \(v^{-2}\). Uniform positivity and conditioning for the resulting coupled radial matrix have not been proved here. Nor has an infinite-spin construction on an entire angular curve been proved: that would require purity-compatible energies varying with spin and a norm controlling the resulting infinite cold operator. Neither extension follows by sending \(M\) to infinity at fixed \(a\) in this theorem.

## Review

The independent check, including the aliasing correction to the upper coefficient bound and the exact-anchor extension, is recorded in [review.md](review.md). The proof uses no modular completion or inherited repair assumption.
