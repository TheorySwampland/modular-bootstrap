# Signed endpoint measure and scalar separation

Date: 2026-09-29. Starting revision: `627d6ae`. The [entry](../../../ENTRY.md) and [problem](../../../input/problem.md) were reread. This note tests the proposed representation of the endpoint vacuum by a positive measure of scalar primary kernels. Such a representation does not exist. A separate compactness argument then proves a finite signed separation on a larger primary subset: every even spin and the two odd spins \(\pm1\). The remaining odd spins \(|J|\ge3\) are not controlled, so no universal κ bound is obtained.

The separation theorem below uses an explicitly proved closed-cone argument. Nonrepresentability alone is not treated as sufficient for finite separation.

## Exact endpoint identity

Use the five-angle family and sign convention of [the endpoint calculation](../../angular-vacuum-sign/moving-filter/endpoint.md):

\[
\sum_\alpha d_\alpha\mathcal A_r(E_\alpha,J_\alpha)=K_r(A),
\qquad A=(c-1)/24.
\]

The original parameter range is \(0<r\le1\). The exact formulas have a real-analytic continuation to every \(r>0\):

\[
\begin{aligned}
L&=\frac\pi{1+r^2},&t&=\frac{\pi r}{1+r^2},&c_r&=\cos(L/2),&w_r&=\tfrac12+c_r^2,\\
q&=\pi(r+r^{-1}),&m&=\frac{\pi r(1+r^2)}{r^2+1/4},&d&=\pi r,\\
R_0&=(1+r^2)/r,&R_b&=\frac{1+r^2}{\sqrt{r^2+1/4}},&R_L&=\sqrt{1+r^2},\\
\beta_b&=\frac{\pi(1+r^2)}{2(r^2+1/4)}.
\end{aligned}
\tag{1}
\]

The angular atoms are \(0,\pm L/2,\pm L\), with coefficients \(w_r,-c_r,-c_r,1/4,1/4\), and the physical multiplier is

\[
p_r(J)=(\cos(LJ/2)-c_r)^2.
\]

For \(k\in\{1,4\}\), write

\[
I_k(r,E,J)=w_rR_0e^{-kqE}
-2c_rR_be^{-kmE}\cos(k\beta_bJ)
+\frac12R_Le^{-kdE}\cos(k\pi J).
\]

Then

\[
\mathcal A_r(E,J)=p_r(J)\mathbf1_{J\text{ odd}}e^{-tE}
-I_4(r,E,J)+\frac{(-1)^J}{2}I_1(r,E,J).
\tag{2}
\]

The scalar coefficient is \(M(r,E)=\mathcal A_r(E,0)\), agreeing with the previously derived three-rate formula. Define the physical-source-null spin set

\[
\mathcal N=2\mathbb Z\cup\{-1,1\}.
\tag{3}
\]

For every \(J\in\mathcal N\), the first term of (2) vanishes identically, including under complex continuation of \(r\). This is the only spin restriction in the arguments below.

The full vacuum is

\[
K_r(A)=w_rR_0F_A(q,0)-2c_rR_bF_A(m,\beta_b)
+\frac12R_LF_A(d,\pi),
\tag{4}
\]

\[
F_A(z,\beta)=e^{8Az}(1-2e^{-4z}\cos4\beta+e^{-8z})
-\frac12e^{2Az}(1+2e^{-z}\cos\beta+e^{-2z}).
\]

The original vacuum-null correction is exactly zero because \(p_r(\pm1)=0\). Both crossed null-state factors remain in (4).

## Two opposite endpoint limits

For each fixed \(0<r\le1\), the slow outer cusp has phase \(\pi J\), which cancels its parity sign. Consequently, uniformly over every integer \(J\in\mathcal N\),

\[
\mathcal A_r(E,J)=\frac{R_L(r)}4e^{-\pi rE}
\left[1+O_r(e^{-\delta_rE})\right],
\qquad E\to\infty,
\tag{5}
\]

where one may take

\[
\delta_r=\min\{3d,m-d,q-d\}>0.
\]

The constants do not depend on spin: all remaining cosines are bounded by one. In particular there are positive constants \(b_r,B_r,T_r\) such that

\[
|\mathcal A_r(E,J)|\le B_re^{-\pi rE}\quad(E\ge0),
\qquad
\mathcal A_r(E,J)\ge b_re^{-\pi rE}\quad(E\ge T_r),
\tag{6}
\]

uniformly on \(\mathcal N\). At \(r=1\), the stronger previously proved [five-angle estimate](../../nonlocal-angular-dual/filter/finite-angle.md) gives

\[
\mathcal A_1(E,J)>\frac14e^{-\pi E}\qquad(E\ge2,\ J\in\mathcal N).
\tag{7}
\]

The analytically continued opposite limit is very different. For \(r\ge1\), all three rates in (1) are at least \(d=\pi r\), and

\[
w_rR_0+2c_rR_b+\frac12R_L<8r.
\]

Using (2), for every \(E\ge0\) and \(J\in\mathcal N\),

\[
\boxed{|\mathcal A_r(E,J)|\le12r e^{-\pi rE}\qquad(r\ge1).}
\tag{8}
\]

At every fixed real \(A>0\), however,

\[
\boxed{K_r(A)\sim\frac{12\pi^2A^2}{r}e^{8\pi Ar}
\qquad(r\to\infty).}
\tag{9}
\]

### Complete-vacuum expansion

Put \(h=1/r\). Factor \(h^{-1}e^{8\pi A/h}\) out of the ordinary-S vacuum in (4). Omitting only the exponentially small descendant factors for the moment, the remaining exact expression is

\[
\begin{aligned}
B_A(h)={}&w_r(1+h^2)e^{8\pi Ah}
-2c_r\frac{1+h^2}{\sqrt{1+h^2/4}}
\exp\!\left(\frac{24\pi Ah}{4+h^2}\right)
+\frac12\sqrt{1+h^2},\\
c_r={}&\cos\!\left(\frac{\pi h^2}{2(1+h^2)}\right).
\end{aligned}
\]

Since \(c_r=1+O(h^4)\), expansion through the second order gives

\[
\begin{aligned}
B_A(h)={}&\tfrac32[1+8\pi Ah+(32\pi^2A^2+1)h^2]\\
&-2[1+6\pi Ah+(18\pi^2A^2+7/8)h^2]
+\tfrac12+\tfrac14h^2+O_A(h^3)\\
={}&12\pi^2A^2h^2+O_A(h^3).
\end{aligned}
\tag{10}
\]

Each rate \(q,m,d\) is at least \(\pi/h\), so restoring both ordinary-S descendant subtractions changes the factored expression by \(O_A(e^{-4\pi/h})\). The whole second-cusp vacuum is \(O_A(h^{-1}e^{2\pi A/h})\), exponentially smaller than the main term in (9). This proves (9) with the complete vacuum, not merely its leading un-subtracted character.

There is a second normalization check. At small \(L\), \(p_r(J)=L^4(J^2-1)^2/64+O(L^6)\). Applied before diagonal restriction, the fourth spin derivative of the center S-vacuum has leading multiplier \(3(16\rho A/t^3)^2\), \(\rho=\pi^2\). Multiplication by \(L^4/64\), the prefactor \(\pi/t\), and \(L\sim\pi/r^2,t\sim\pi/r\) again gives \(12\pi^2A^2/r\). The direct expansion (10) establishes the error control; this differential calculation independently checks its coefficient.

## No positive primary representation

Fix \(A>0\) and \(g\ge0\). On the pure source-null domain

\[
X_g=\{(E,J):J\in\mathcal N,\ E\ge\max(g,|J|)\},
\]

there is no positive Radon measure \(\nu\) satisfying

\[
K_r(A)=\int_{X_g}\mathcal A_r(E,J)\,d\nu(E,J)
\qquad\text{for every }0<r\le1,
\tag{11}
\]

with finite integrals. In particular, no positive scalar measure on \(E\ge g\) represents \(K_r(A)\) by \(M(r,E)\) on the original endpoint interval.

**Proof.** By (6), finiteness at a fixed \(r\) implies

\[
\int_{X_g}e^{-\pi rE}\,d\nu<\infty.
\]

The tail of the integrand in (11) is positive and bounded below by that exponential, while the remaining energy interval is compact in \(X_g\). Taking arbitrarily small \(r>0\) therefore proves every positive-temperature Boltzmann moment is finite.

The integral in (11) is real analytic for all \(r>0\). To justify this assertion, fix any real \(r_0>0\) and choose a sufficiently small complex neighborhood avoiding the poles and square-root branch points of (1). The three real rates at \(r_0\) are positive. By continuity, the real parts of the rates minus the absolute imaginary parts of their corresponding phases remain positive in a smaller neighborhood. Since \(|J|\le E\), every complex exponential/cosine factor is then bounded by \(C e^{-\epsilon E}\), with \(\epsilon>0\). The physical term vanishes identically on \(\mathcal N\). A finite Boltzmann moment gives a common integrable majorant, proving holomorphic integration locally. The vacuum (4) is likewise real analytic on \((0,\infty)\).

Identity (11), initially assumed only on \((0,1]\), consequently continues to all \(r>0\). But (8) gives, for \(r\ge1\),

\[
\left|\int\mathcal A_r\,d\nu\right|
\le12r\int e^{-\pi E}\,d\nu=O_\nu(r),
\]

contradicting (9). ∎

The contradiction uses the analytically continued formulas only as a uniqueness argument. It does not assume that the representing measure originally matched observations at \(r>1\). This distinction is essential.

## Finite signed separation

**Theorem.** For every real \(A\ge1\) and every finite \(g\ge2\), there are finitely many parameters \(r_i\in(0,1]\) and real coefficients \(a_i\) such that

\[
\boxed{\sum_i a_i\mathcal A_{r_i}(E,J)\ge0
\quad\text{for every }(E,J)\in X_g,
\qquad \sum_i a_iK_{r_i}(A)<0.}
\tag{12}
\]

The theorem also holds with \(X_g\) replaced by the scalar domain. It is an existence statement for finite signed endpoint measures, not an explicit coefficient formula and not positivity on all allowed odd spins.

**Proof of the necessary closure statement.** Enumerate a countable dense subset \(r_1=1,r_2,\ldots\) of \((0,1]\). Suppose that no finite signed separator exists. For each \(n\), the vector \((K_{r_i}(A))_{i\le n}\) then belongs to the closure of the convex cone generated by

\[
\{(\mathcal A_{r_i}(E,J))_{i\le n}:(E,J)\in X_g\}.
\]

Indeed, if it were outside that closed cone, finite-dimensional strict separation would give the coefficients in (12). Thus there is a positive finite atomic measure \(\nu_n\) on \(X_g\) with

\[
\left|\int\mathcal A_{r_i}\,d\nu_n-K_{r_i}(A)\right|<1/n,
\qquad i\le n.
\tag{13}
\]

The anchor (7) is positive everywhere on \(X_g\). Define \(d\lambda_n=\mathcal A_1\,d\nu_n\). Equation (13) at \(r_1=1\) uniformly bounds the total masses of \(\lambda_n\).

For each fixed observed \(r\), (6) bounds the negative part of \(\mathcal A_r/\mathcal A_1\) on a compact energy interval. Hence (13), together with the anchor mass bound, uniformly bounds the positive tail integral of \(\mathcal A_r\). Its lower bound in (6), and the anchor bound on the remaining compact interval, imply

\[
\sup_{n\text{ sufficiently large}}\int e^{-\pi rE}\,d\nu_n<\infty.
\tag{14}
\]

For any observed \(r'<1\), (6) at the anchor yields

\[
\lambda_n(E>R)\le B_1e^{-\pi(1-r')R}
\int e^{-\pi r'E}\,d\nu_n.
\]

Thus \(\lambda_n\) is tight. The space \(X_g\), with the usual real energy coordinate and discrete spin coordinate, is locally compact and has compact bounded-energy subsets by purity. A subsequence converges weakly to a finite positive measure \(\lambda\). Define the locally finite positive measure \(d\nu=d\lambda/\mathcal A_1\).

For each observed \(r\), choose an observed \(r'<r\). Its hotter moment gives the uniform tail bound

\[
\int_{E>R}|\mathcal A_r|\,d\nu_n
\le B_re^{-\pi(r-r')R}
\int e^{-\pi r'E}\,d\nu_n\longrightarrow0
\tag{15}
\]

as \(R\to\infty\), uniformly along the subsequence. Compact-interval weak convergence and (15) therefore pass every moment in (13) to the limit. The same bounds give all positive-temperature Boltzmann moments of \(\nu\), because observed parameters tend to zero. Continuity in \(r\) extends the identities from the dense set to all \(0<r\le1\). This constructs the forbidden representing measure (11), a contradiction. Hence a finite separator exists. ∎

The locations, number of atoms, and signed coefficients in (12) may depend on \(A\) and \(g\); the argument imposes no fixed observation set. Taking \(g=2\kappa A\) gives the stated subset separation for every fixed \(\kappa>0\) and every real \(A\ge\max(1,1/\kappa)\). This quantifier statement applies only to \(X_g\). No assertion that the same coefficients work at multiple charges is made.

### Arbitrarily small fixed endpoint interval

Fix any \(R\in(0,1]\), and choose \(T_R\ge0\) so that the uniform lower bound in (6) holds at \(r=R\) for every \(E\ge T_R\). Then for every \(A\ge1\) and every \(g\ge T_R\), there is a finite signed separator (12) with **all** locations in \((0,R]\), still on the pure domain \(X_g\).

To prove this version, use \(\mathcal A_R\) as the strictly positive anchor and enumerate a dense subset of \((0,R]\) containing \(R\). Its upper and lower bounds are constant multiples of \(e^{-\pi RE}\). Equations (13)–(15) therefore hold with the anchor exponent 1 replaced by \(R\), and a hotter observed parameter \(r'<R\) gives tightness. The limit has all positive-temperature Boltzmann moments because the observation set still approaches zero. Matching this interval alone again extends analytically to all \(r>0\), contradicting (8)–(9). This proves the corollary without requiring \(g\ge2\); it requires \(g\ge T_R\) and the purity condition in \(X_g\).

For each fixed \(\kappa>0\) and each fixed \(R\in(0,1]\), the choice \(g=2\kappa A\) satisfies the corollary at every real

\[
A\ge\max\{1,T_R/(2\kappa)\}.
\]

In particular choose \(R\) below the constant \(r_\eta\) in [the two-filter theorem](../../angular-vacuum-sign/moving-filter/endpoint.md), with \(\eta=2\kappa\). Its proof uses only scalar positivity above \(\eta A\) and the vacuum sign, so it excludes any separator here having at most two distinct nonzero atoms. After duplicate locations are combined and zero coefficients removed, the corollary's separator therefore has **at least three distinct nonzero atoms**. This is an existence result for signed measures beyond the two-member scalar obstruction. It supplies neither a bound on the total number of atoms nor their explicit coefficients, and it still leaves all odd \(|J|\ge3\) uncontrolled.

## Consequence for the research route

A scalar positive-representation theorem cannot rule out arbitrary signed endpoint measures: the representation itself is impossible, and the proved closure argument yields signed measures with the opposite behavior. The conclusion is stronger than escaping a two-coefficient ordering test, but it still leaves the central physical requirement unresolved. The signed separator in (12) may have negative coefficients at odd \(|J|\ge3\), including spins that move with energy or charge.

Thus a successful endpoint construction would have to control precisely these remaining odd-spin labels. The theorem does not provide their sign, a useful bound on the number of required endpoint atoms, a charge-scaling formula for the coefficients, or an improved κ bound. It provides no admissible modular spectrum either: the positive measures above are auxiliary objects in a restricted duality argument.

## Verification and review

The [verification script](verify.py) checks the coefficient in (10) symbolically, evaluates the complete vacuum asymptotic at three real charges, and checks the uniform endpoint-tail formula at scalar, spin-one, and large even-spin labels. It exited zero at 80-digit precision; [saved output](verification.json) records the actual values. The symbolic coefficient is exactly \(12\pi^2A^2\). These calculations check normalization and implementation; the analytic arguments establish the representation obstruction and finite-separation theorem.

The [independent review](review.md) passed the complete-vacuum expansion, local holomorphic domination using purity, anchor-weighted tightness, uniform integrability, dense extension, and the exact source-null scope. It also passed the arbitrarily-small-fixed-interval corollary and the consequence requiring at least three distinct nonzero atoms. The [parent's separate review](../child-review.md) agrees. No review is claimed here for positivity on the omitted odd-spin labels.
