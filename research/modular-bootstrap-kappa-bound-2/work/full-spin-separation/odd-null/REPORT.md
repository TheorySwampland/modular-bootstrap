# Arbitrarily large odd-spin null window

Date: 2026-09-29. This extends the [signed endpoint separator](../../signed-angular-repair/signed-measure/REPORT.md) from odd spins \(\pm1\) to any prescribed finite odd-spin window, without a window-dependent lower-gap threshold. The window may grow arbitrarily fast with the real central charge. A second result identifies the exact local limit of the filters and proves exponential growth of their normalized angular total variation. Thus the hierarchy has a concrete route toward all odd-spin zeros, but its passage to a full-support modular certificate is not controlled. No κ bound is changed.

The unit's `ENTRY.md` and [problem](../../../input/problem.md) were reread. Put \(A=(c-1)/24\), \(E=x+y\), and \(J=x-y\), with \(x,y\ge0\) and integer \(J\).

## Product filter

For \(r>0\), define

\[
L(r)=\frac\pi{1+r^2},\qquad t(r)=\frac{\pi r}{1+r^2},\qquad b(r)=\frac{L(r)}{2m},
\]

where \(m\ge1\) is an integer. The spin multiplier is

\[
p_{m,r}(J)=\prod_{k=0}^{m-1}
\left[\cos(bJ)-\cos(b(2k+1))\right]^2\ge0.
\tag{1}
\]

It vanishes at every odd spin with \(|J|\le2m-1\). Its exact finite angular measure is the convolution product whose Laurent polynomial is

\[
\sum_{\ell=-2m}^{2m}w_{m,\ell}(r)z^\ell
=\prod_{k=0}^{m-1}
\left[\frac{z+z^{-1}}2-\cos(b(2k+1))\right]^2.
\tag{2}
\]

Thus \(p_{m,r}(J)=\sum_\ell w_{m,\ell}e^{i\ell bJ}\). The support is \([-L,L]\), both outer coefficients equal \(2^{-2m}>0\), and the total variation is at most \(4^m\). The exact parity identity is integrated against this finite measure; all resulting spectral exchanges are absolutely justified at every fixed parameter choice.

Let

\[
I_k(r,E,J)=\sum_{\ell=-2m}^{2m}w_{m,\ell}(r)
\frac\pi{\sqrt{t^2+\ell^2b^2}}
\exp\left[-\frac{k\pi^2tE}{t^2+\ell^2b^2}
+i\frac{k\pi^2\ell bJ}{t^2+\ell^2b^2}\right],\quad k\in\{1,4\}.
\]

These sums are real. The complete primary coefficient and vacuum satisfy

\[
\mathcal A_{m,r}(E,J)=p_{m,r}(J)\mathbf1_{J\text{ odd}}e^{-tE}
-I_4(r,E,J)+\frac{(-1)^J}{2}I_1(r,E,J),
\]

\[
\sum_\alpha d_\alpha\mathcal A_{m,r}(E_\alpha,J_\alpha)=K_{m,r}(A).
\tag{3}
\]

The original vacuum correction is annihilated because \(p_{m,r}(\pm1)=0\); both transformed descendant factors are retained in \(K_{m,r}\). The source-null spin set is

\[
\mathcal N_m=2\mathbb Z\cup\{J\text{ odd}:|J|\le2m-1\}.
\tag{4}
\]

For every fixed \(m,r>0\), the outer cusp rate is \(d=\pi r\), and its phase is \(\pi J\). All interior cusp rates are strictly larger, while every ordinary-S rate is at least \(4d\). Hence, uniformly over all integer spins in \(\mathcal N_m\),

\[
\mathcal A_{m,r}(E,J)
=2^{-2m}\sqrt{1+r^2}\,e^{-\pi rE}
\left[1+O_{m,r}(e^{-\delta_{m,r}E})\right],
\quad \delta_{m,r}>0.
\tag{5}
\]

The omitted physical term is identically zero on (4), including under local complex continuation of \(r\). The constants in (5) are not asserted to be uniform in \(m\).

## Opposite continuation limit

For \(r\ge1\), every crossed rate is at least \(\pi r\), every prefactor is at most \(2r\), and (2) gives

\[
|\mathcal A_{m,r}(E,J)|\le3\cdot4^m r e^{-\pi rE}
\quad(E\ge0,\ J\in\mathcal N_m).
\tag{6}
\]

The complete vacuum has a strictly positive exponential asymptotic:

\[
\boxed{K_{m,r}(A)\sim
(4m-1)!!\left(\frac{2\pi A}{m^2}\right)^{2m}
r^{1-2m}e^{8\pi Ar}}
\quad(r\to\infty),
\tag{7}
\]

for every fixed \(m\ge1\) and real \(A>0\). For \(m=1\), this is the earlier coefficient \(12\pi^2A^2/r\).

Here is a finite-difference derivation that controls the cancellations. Set \(h=1/r\) and factor \(h^{-1}e^{8\pi A/h}\) out of the ordinary-S vacuum. Its atom positions are \(\theta_\ell=L\ell/(2m)\). At \(h=0\), the angular weights in (2) represent \((\cos z-1)^{2m}\). Their moments vanish below order \(4m\), and

\[
\sum_\ell w_{m,\ell}(0)\left(\frac\ell{2m}\right)^{4m}
=\frac{(4m)!}{2^{2m}(2m)^{4m}}.
\tag{8}
\]

The first spin-dependent part of the factored vacuum exponent is

\[
\exp\left[-8\pi A\left(\frac\ell{2m}\right)^2h+O_{A,m}(h^3)\right].
\]

The moment (8) first survives at power \(h^{2m}\), with coefficient

\[
\frac{(8\pi A)^{2m}}{(2m)!}
\frac{(4m)!}{2^{2m}(2m)^{4m}}
=(4m-1)!!\left(\frac{2\pi A}{m^2}\right)^{2m}.
\]

The spin-independent factored exponent is \(1+O_A(h)\), and prefactor corrections begin at order \(h^2\); neither changes this leading term. Each replacement of a factor \(\cos z-1\) by a root correction \(1-\cos(b(2k+1))=O_m(h^4)\) lowers the surviving moment degree by two while contributing four powers of \(h\). Its first possible contribution is therefore at least \(h^{2m+3}\). Higher exponent and prefactor terms also enter at higher order after moment cancellation. Since the sum is finite for fixed \(m\), these are ordinary convergent local expansions.

The ordinary-S descendant subtractions are exponentially small because every real crossed rate is at least \(\pi/h\). The entire second-cusp vacuum grows at most as \(O_{A,m}(h^{-1}e^{2\pi A/h+O_A(h)})\), also negligible compared with (7). This proves (7) for the full vacuum. It does not require an asymptotic estimate uniform in growing \(m\).

## Window separation without a degree threshold

For \(g\ge2\), define

\[
X_{g,m}=\{(E,J):J\in\mathcal N_m,\ E\ge\max(g,|J|)\}.
\]

Let \(B=\mathcal A_{1,1}\), the previously verified five-angle functional. It has

\[
B(E,J)>\tfrac14e^{-\pi E}\quad(E\ge2)
\tag{9}
\]

on **every** allowed integer spin, and \(|B(E,J)|\le C e^{-\pi E/2}\) for a fixed constant \(C\). Its complete vacuum is denoted \(K_B(A)\).

**Theorem.** For every real \(A\ge1\), every finite \(g\ge2\), and every integer \(m\ge1\), there are real coefficients \(a_0,a_1,\ldots,a_N\) and finitely many \(r_i\in(0,1]\) such that

\[
\mathcal F(E,J)=a_0B(E,J)+\sum_{i=1}^Na_i\mathcal A_{m,r_i}(E,J)\ge0
\quad((E,J)\in X_{g,m}),
\]

\[
\boxed{a_0K_B(A)+\sum_{i=1}^Na_iK_{m,r_i}(A)<0.}
\tag{10}
\]

The same coefficients are not claimed to work for different charges, windows, or gaps.

**Proof.** First, no positive Radon measure on \(X_{g,m}\) with finite integrals can represent \(K_{m,r}(A)\) by \(\mathcal A_{m,r}\) for every \(r\in(0,1]\). Positivity of the far tail in (5) implies every positive-temperature Boltzmann moment is finite. Purity \(|J|\le E\) then gives local holomorphic domination of the crossed exponentials and phases, so the supposed representation extends analytically to all real \(r>0\). Bound (6) makes its right side \(O(r)\) as \(r\to\infty\), contradicting (7). This is exactly the analytic continuation argument of the previous signed-measure theorem, now with a larger source-null set and the coefficient (7).

To turn this into finite separation, add the separate observation \(B\), and enumerate a countable dense set of \(r\)'s in \((0,1]\). Suppose (10) does not exist. Finite-dimensional closed-cone separation then gives positive finite atomic measures \(\nu_n\) approximating the first \(n\) observations, including the vacuum value of \(B\). Put \(d\lambda_n=B\,d\nu_n\). The strict anchor (9) bounds their total masses.

For each observed \(r\), the negative part of \(\mathcal A_{m,r}/B\) is bounded on a compact energy interval, and (5) bounds the positive tail below by a constant times \(e^{-\pi rE}\). Approximate matching therefore yields

\[
\sup_{n\text{ large}}\int e^{-\pi rE}\,d\nu_n<\infty.
\tag{11}
\]

Unlike the old source-null-only anchor argument, \(B\) has a direct contribution at some of the new odd spins. Its upper decay is \(e^{-\pi E/2}\), not necessarily \(e^{-\pi E}\). Choosing an observed \(r'<1/2\) in (11) proves tightness of \(\lambda_n\). A weak subsequential limit \(\lambda\) defines a positive locally finite measure \(d\nu=d\lambda/B\).

For each observed \(r\), choose another observed parameter \(r'<r\). Bound (11) at \(r'\) controls the tail of \(\mathcal A_{m,r}\) uniformly by a constant times \(e^{-\pi(r-r')R}\). For the anchor moment choose \(r'<1/2\). Hence weak convergence passes every observed moment to \(\nu\), and observed parameters tending to zero give all positive-temperature moments. Continuity extends the identities to all \(r\in(0,1]\), contradicting the preceding nonrepresentation result. This proves (10). ∎

In particular, for every fixed \(\kappa>0\) and **any** finite-valued integer function \(m(A)\), the theorem applies with \(g=2\kappa A\) at every real \(A\ge\max(1,1/\kappa)\). The controlled odd-spin window can grow faster than any chosen function of \(A\). Within the energy range \(g\le E\le2m(A)-1\), every allowed spin is controlled; every even spin and the specified odd spins are controlled at all larger energies as well. This does not bound the number, size, or locations of the signed coefficients in (10).

## Exact all-odd local limit

The odd-spin null hierarchy has a simple pointwise limit, but not a bounded angular-measure limit. Fix \(0<L<\pi\) and normalize

\[
P_{m,L}(J)=\frac{p_{m,L}(J)}{p_{m,L}(0)}
=\prod_{k=0}^{m-1}\left[
1-\frac{\sin^2(LJ/(4m))}{\sin^2(L(2k+1)/(4m))}
\right]^2.
\tag{12}
\]

Then

\[
\boxed{P_{m,L}(J)\longrightarrow\cos^2(\pi J/2)}
\tag{13}
\]

locally uniformly for complex \(J\). For each fixed factor the ratio of sines tends to \(J/(2k+1)\). On a compact complex \(J\)-set, the square of that ratio is uniformly bounded by \(C/(2k+1)^2\), using a lower linear bound for sine on \([0,L/2]\). Thus the tail of the product converges uniformly, and the limit is independent of \(L\). To identify it without an infinite-product assumption, take \(L=\pi\). The roots are the zeros of the Chebyshev polynomial \(T_m\), and the finite product is exactly

\[
\frac{T_m(\cos(\pi J/(2m)))^2}{T_m(1)^2}
=\cos^2(\pi J/2)
\]

for every \(m\).

The Fourier measure of the limit is

\[
\mu_\infty=\tfrac12\delta_0+\tfrac14\delta_\pi+\tfrac14\delta_{-\pi}.
\tag{14}
\]

Every normalized finite-product measure is supported in \([-L,L]\). If their total variations had a bounded subsequence, weak compactness of finite measures on this common compact interval would give a limiting measure supported there, whose Fourier transform would be (13). Uniqueness of the Fourier transform contradicts (14). Hence their total variation tends to infinity.

The divergence has an exact exponential rate. Evaluate (12) at \(J_m=2\pi m/L\), so \(\cos(LJ_m/(2m))=-1\). This gives

\[
P_{m,L}(J_m)=\prod_{k=0}^{m-1}
\cot^4\left(\frac{L(2k+1)}{4m}\right).
\]

In fact this value equals the total variation. To see this, the roots of the unsquared Laurent polynomial, after multiplication by \(z^m\), are

\[
\zeta_j=e^{i(j-(2m-1)/2)L/m},\qquad 0\le j<2m.
\]

Their elementary symmetric coefficient of order \(a\) is

\[
B_a=\prod_{s=1}^a
\frac{\sin((2m-s+1)L/(2m))}{\sin(sL/(2m))}>0.
\]

The finite geometric-product expansion gives this formula; centering the roots cancels its complex phase. The unsquared Laurent coefficients therefore alternate in sign, with sign \((-1)^{m-k}\) at exponent \(k\). Squaring makes the coefficient at exponent \(k\) have sign \((-1)^k\), without cancellation within that coefficient. Evaluation at \(z=-1\) is consequently the total variation. The normalized measures obey the exact identity

\[
\|\mu_{m,L}/p_{m,L}(0)\|_{\rm TV}=P_{m,L}(J_m).
\]

It follows that

\[
\boxed{\lim_{m\to\infty}\frac1m\log\|\mu_{m,L}/p_{m,L}(0)\|_{\rm TV}
=c_L:=\frac8L\int_0^{L/2}\log\cot u\,du>0.}
\tag{15}
\]

The midpoint Riemann sums converge despite the integrable logarithmic singularity at zero. Positivity of the integral follows because \(\log\cot u\) is positive below \(\pi/4\), and its integral from zero to \(a\) equals the integral from zero to \(\pi/2-a\) by reflection about \(\pi/4\).

The all-odd-zero limit therefore places nonzero angular mass at \(\pm\pi\), outside every fixed positive-temperature endpoint support \(L<\pi\). On the endpoint circle, \(L\to\pi\) forces \(t\to0\). Alternatively, keeping \(L<\pi\) requires the unbounded signed angular norms in (15). Neither operation has the uniform spectral domination needed to pass the finite-window separator theorem directly to the entire primary spectrum.

The obstruction to a direct absolute limit is already visible on each individual crossed primary. For fixed \(t>0\), \(q>0\), and \(x,y\ge0\), its modulus on \([-L,L]\) is bounded below by

\[
\frac\pi{\sqrt{t^2+L^2}}e^{-q(x+y)/t}>0.
\]

Its integral against the total variation of the normalized measures consequently diverges by (15). This does not preclude convergence through analytic cancellations, but it excludes absolute dominated passage along these measures.

## Sufficient bound on the omitted spin tail

There is an explicit quantitative condition that would turn a finite-window separator into a complete gap certificate. For coefficients in (10), set

\[
v=-\left(a_0K_B+\sum_i a_iK_{m,r_i}\right)>0,\qquad
\beta=\min\left\{\frac\pi2,t(r_1),\ldots,t(r_N)\right\}>0,
\]

\[
C_F=16|a_0|+4^m\sum_i|a_i|
\left(1+\frac32\frac{1+r_i^2}{r_i}\right).
\tag{16}
\]

The angular total-variation bound after (2), the bound on the modular prefactor, and \(\pi r_i\ge t(r_i)\) give

\[
|\mathcal F(E,J)|\le C_F e^{-\beta E}
\tag{17}
\]

on the whole allowed primary domain, without a spin restriction. For any actual spectrum with the proposed gap, the exact identity and positivity on \(X_{g,m}\) imply that the omitted odd-spin terms must have total negative action at least \(v\). Since those labels have \(|J|\ge2m+1\), purity gives

\[
v\le\sum_{|J_\alpha|\ge2m+1}d_\alpha|\mathcal F(E_\alpha,J_\alpha)|
\le C_F e^{-\beta(2m+1)/2}
P_Z(\beta/2,\beta/2).
\tag{18}
\]

Here \(P_Z(u,v)=\sum d_\alpha e^{-ux_\alpha-vy_\alpha}\). The already established [dimension-gap thermal cap](../../angular-obstruction/parity/REPORT.md) bounds the final partition sum by an explicit quantity depending only on \(A\), the proposed gap \(g\), and \(\beta\); its formula (11) applies with \(a=2A\) and \(\kappa a=g\). Denote that upper bound by \(\mathcal B_{A,g}(\beta/2)\). Thus a sufficient complete contradiction is

\[
\boxed{C_F e^{-\beta(2m+1)/2}
\mathcal B_{A,g}(\beta/2)<v.}
\tag{19}
\]

The separation theorem does not establish (19): its coefficients, number of evaluations, and minimum temperature may deteriorate with \(m\). Therefore even an arbitrarily large prescribed window cannot by itself justify discarding the remaining spins. Equation (19) isolates the additional uniform estimate needed to complete this route with the known thermal cap.

## Remaining requirement

The hierarchy is stronger than a fixed-spin truncation: it covers any prescribed charge-dependent odd-spin window, with no associated lower-gap penalty, and it identifies the exact all-odd local limit. It still does not provide one signed functional positive at every odd spin. Its missing estimate concerns the uncontrolled high-spin spectral tail together with the growth of the signed coefficients, not pointwise convergence on a finite set of spin values. The divergence (15) rules out a bounded finite-measure closure of the normalized product filters; it does not rule out every more singular limiting construction or a different globally positive source.

The independent [window review](window-review.md) passed the complete-vacuum coefficient and augmented-anchor closure argument. The independent [limit review](limit-review.md) passed the local uniform limit, support obstruction, and exact total-variation formula. The [verification script](verify.py) passed at 120 decimal digits, with [saved output](verification.json); it checks moment cancellation, vacuum normalization, complex local convergence, and total variation. No finite spin scan is used to assert global positivity.
