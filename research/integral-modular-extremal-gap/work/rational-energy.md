# Complete obstruction for the rational transport

The rational successor constructed in [wide-meromorphic.md](wide-meromorphic.md) still fails the complete small-energy criterion. Cancelling its first \(\lfloor .23a\rfloor\) turning-point poles leaves a larger contribution from two real zeros at fixed physical energies near the scalar origin. Their residues have opposite signs, but their weighted sum has a strict sign. A contour estimate controls every remaining pole and the entire analytic remainder, so this is an actual inverse-energy obstruction.

For the precise full-source compensator \(w^{\mathrm{rat}}\) of that construction,

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\sqrt{\mathcal J_{\beta a}(w^{\mathrm{rat}})}
\ge R_{\mathrm{org}}
=8.23785928593\ldots
>4\pi\sqrt\beta
=7.53982236861\ldots .
}
\tag{1}
$$

The objective includes the normalized threshold anchor. Its nonnegative orthogonal contribution cannot remove this lower bound. Equation (1) does not determine the exact upper rate of the objective and does not exclude the amplitude-admissible rational compensator by any physical criterion other than the small-energy route being tested.

The [entry](../ENTRY.md) was read in full. The new [origin and contour theorem](rational-pole.md) supplies the zero classification used below. The argument retains the actual kernel, every source spin, the full MWK measure, and the unit atom. No inverse discretization or large-charge numerical experiment is used.

## Exact family

Keep

$$
\kappa=\frac3{20},\qquad
\beta=\frac9{25},\qquad
s=\frac{23}{100},\qquad
z=\frac7{25},\qquad
c=\frac{s+z}{2}=\frac{51}{200},\qquad
d=\frac{z-s}{2}=\frac1{40},
\tag{2}
$$

and set

$$
\mu=\frac{23}{100},\qquad
M=\lfloor\mu a\rfloor,\qquad
t(x)=\frac{x-c}{d},\qquad
p_0=\frac{\beta-c}{d}=\frac{21}{5},\qquad
C_0=\frac1{16\beta d}=\frac{125}{18}.
\tag{3}
$$

Let \(p_{1,a},\ldots,p_{M,a}\) be the first \(M\) real zeros above \(B=\beta a\) of the entire continuation of the interior window. Put

$$
D_a(t)=\prod_{k=1}^M(p_{k,a}-t),\qquad
V(t)=\int_0^\mu\log(p_0+C_0u^2-t)\,du.
\tag{4}
$$

The already proved zero asymptotic gives

$$
\log D_a(t)=aV(t)+O(1)
\tag{5}
$$

uniformly on the source and target, and uniformly on any fixed compact real interval to the left of the captured zeros. Derivatives of (5), after division by \(a\), converge on those compact sets.

Write

$$
\sigma=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\delta_{(\kappa a,0)},\qquad
\nu=-\sigma+w^{\mathrm{rat}}d\omega .
\tag{6}
$$

The exact row weight is

$$
q_{\beta,J}=-(R\mathbf1_{\Omega_{\beta a}}V_{\beta a})_J.
\tag{7}
$$

The transport is

$$
w^{\mathrm{rat}}_J(E)=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{D_a(t(E/a))}{q_{\beta,J}(E)}
\int
K_M(t(E/a),t(y/a))
\frac{q_{\beta,J}(y)}{D_a(t(y/a))}
\,d\sigma_J(y)
\tag{8}
$$

on \(sa<E<za\), using the source rows, and zero elsewhere. Its established bound is
\(|w^{\mathrm{rat}}|\le\operatorname{poly}(a)e^{-.0403a}H_a\), hence eventual containment in the prescribed box.

For the genuine derivative window, with the compression held fixed, set

$$
\dot G=
\left.
\partial_\gamma
\bigl[\mathbf1_{\Omega_{\beta a}}V_{\gamma a}\bigr]
\right|_{\gamma=\beta},\qquad
\dot q=-R\dot G,\qquad
h=\mathbf1_{\Omega_{\beta a}}R\nu.
\tag{9}
$$

The accepted window identity gives

$$
Q(\dot G)\le\operatorname{poly}(a)e^{-8\pi\beta a}.
\tag{10}
$$

The purpose of the proof is to determine the whole overlap \(\langle\dot G,h\rangle\), rather than one selected principal part of it.

## Full-source reduction

Let \(\widetilde v_B\) denote the entire continuation of the interior window, and put

$$
\ell_a(t)=
\left.
\partial_\gamma
\log\widetilde v_{\gamma a}\bigl(a(c+dt)\bigr)
\right|_{\gamma=\beta}.
\tag{11}
$$

Ordinary Legendre projection on the target is denoted by \(\Pi_M\). Define the rational projection residual

$$
\mathscr L_a F(t)
=F(t)-\frac{\Pi_M(D_aF)(t)}{D_a(t)}
\tag{12}
$$

and the raw full-source overlap

$$
\mathcal T_a=
\sum_J\int
v_{\beta a}(E)\,
\mathscr L_a\ell_a(t(E/a))
\,d\sigma_J(E).
\tag{13}
$$

At a zero of \(v_{\beta a}\), the unprojected product is interpreted as the derivative of \(v_{\gamma a}\). Thus (13) is an ordinary, finite integral, including at the two zeros discussed below.

The exact transport identity first replaces \(\ell_a\) in (13) by the actual ratio \(\dot q_J/q_{\beta,J}\). The usual exterior-column estimate then gives

$$
\boxed{
\langle\dot G,h\rangle
=\mathcal T_a
+O\!\left(
\operatorname{poly}(a)e^{(L_{\mathrm{rat}}-4\pi\beta)a}
\right),
}
\tag{14}
$$

where

$$
\begin{aligned}
f_\beta(x)&=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),\\
\Phi(x)&=4\pi\sqrt x+f_\beta(x),\\
g(x)&=\operatorname{arcosh}\frac{c-x}{d},\\
\mathcal F(x)&=\Phi(x)-V(t(x))+\mu g(x),\\
L_{\mathrm{rat}}
&=\mathcal F(\kappa)+V(-1)-f_\beta(z)
=6.56738689648\ldots<6.568 .
\end{aligned}
\tag{15}
$$

Here is an explicit bound for this transfer. For source \(y=ax\) and target coordinate \(u\in[-1,1]\),

$$
|K_M(u,t(x))|\le\frac{(M+1)^2}{2}e^{Mg(x)}.
\tag{16}
$$

The weighted source integral therefore has rate at most
\(\mathcal F(\kappa)\), and the target denominator factor has rate at most \(V(-1)\). The raw derivative ratio is polynomially bounded on the target. The three replacement errors, after multiplication by \(e^{4\pi\beta a}\), have rates at most

$$
4\pi\sqrt\kappa,\qquad
4\pi\sqrt\kappa+\mu g(\kappa)-V(t(\kappa))+V(-1),\qquad
L_{\mathrm{rat}},
\tag{17}
$$

respectively. This is the rational counterpart of the complete replacement argument in [wide-window-overlap.md](wide-window-overlap.md).

The source phase \(\mathcal F\) is strictly increasing. Indeed, on \(0<x\le\kappa\),

$$
\Phi'(x)>\frac{7\pi}{3},\qquad
-\frac{d}{dx}V(t(x))>0,\qquad
\mu|g'(x)|<2.3.
\tag{18}
$$

The same source estimates include the scalar origin and the integrable spin edges. The atom remains in (13); no source-density approximation is part of (14).

## Two origin zeros

Define

$$
Y_\pm=\frac{9\pm\sqrt{33}}2,\qquad
E_\pm^0=\frac{Y_\pm}{4\pi},\qquad
c_-=-\frac34+\frac{17\sqrt{33}}{44}>0,\qquad
c_+=-\frac34-\frac{17\sqrt{33}}{44}<0.
\tag{19}
$$

The exact window has, in addition to its forced zero at \(E=0\), two simple real zeros

$$
\boxed{
E_\pm(B)
=E_\pm^0+\frac{c_\pm}{16\pi^2B}+O(B^{-2}),
\qquad
E_\pm'(B)
=-\frac{c_\pm}{16\pi^2B^2}+O(B^{-3}).
}
\tag{20}
$$

Numerically \(E_-^0=0.1295297\ldots\) and \(E_+^0=0.5866675\ldots\). These are physical energies of order one, not turning-point energies of order \(a\).

The companion proof obtains (20) from the fixed-energy expansion, with \(Y=4\pi E\) and \(\epsilon=(4\pi B)^{-1}\),

$$
\widetilde v_B(E)
=e^{-Y/2}\epsilon^2
\left[\frac{11}{4}Y(Y^2-9Y+12)+O(\epsilon)\right].
\tag{21}
$$

The next coefficient determines the displayed shifts \(c_\pm\). The expansion is analytic and uniform on fixed complex \(E\)-disks, so it also yields the differentiated estimates and the exact count of three zeros in the cluster. The forced zero has zero velocity and contributes no pole to \(\ell_a\).

Put

$$
p_L=-\frac cd=-\frac{51}{5},\qquad
v_L=-p_L=\frac{51}{5},\qquad
\rho_L=\operatorname{arcosh}v_L.
\tag{22}
$$

The two moving poles of \(\ell_a\) are at

$$
p_{\pm,a}
=p_L+\frac{E_\pm^0}{ad}+O(a^{-2}),
\tag{23}
$$

with residues

$$
r_{\pm,a}
=-\frac{E_\pm'(\beta a)}d
=\frac{c_\pm}{16\pi^2d\beta^2a^2}+O(a^{-3}).
\tag{24}
$$

The \(a^{-2}\) residue size is only a polynomial loss. It does not remove these poles from the exponential energy calculation.

## Complete contour decomposition

The origin theorem also supplies fixed numbers

$$
\rho_L<\rho_-<\rho_+
\tag{25}
$$

and contours \(\rho_a\in[\rho_-,\rho_+]\) such that every zero of the window in the filled target ellipse is either one of the three origin-cluster zeros or one of the real zeros above \(B\). The contour avoids those zeros by a polynomial distance and satisfies

$$
\sup_{\partial\mathscr E_{\rho_a}}|\ell_a|
\le\operatorname{poly}(a).
\tag{26}
$$

For completeness, the new ingredient beyond the earlier local disk is the polynomial

$$
P(u)=u^{67}-\frac{67}{65}u^{66}
+\frac{67}{65}u-1.
\tag{27}
$$

Its roots are a triple root at \(u=1\) and 64 simple unit-circle roots. The first nontrivial argument has absolute value greater than \(\pi/33\). The complex Bessel asymptotic uses the branch \(\operatorname{Re}u>0\); only roots on that branch enter its zero classification. They map to target locations

$$
p(u)=p_0-\frac{\beta}{d}u^2.
\tag{28}
$$

Every nontrivial mapped root on this branch lies on a strictly larger target ellipse than \(p_L=p(1)\). Choosing the band in (25) inside this gap excludes all nonreal zeros from the contour. The part near the positive real turning-point cut is covered by the previously proved local zero theorem. This is a classification on the entire chosen ellipse; no unexamined global zero is omitted from the remainder.

Consequently

$$
\ell_a(t)
=\frac{r_{-,a}}{t-p_{-,a}}
+\frac{r_{+,a}}{t-p_{+,a}}
+\sum_{k\in\mathcal R_a}\frac{r_{k,a}}{t-p_{k,a}}
+H_a(t),
\tag{29}
$$

where \(\mathcal R_a\) contains every right-hand pole inside the ellipse, has cardinality \(O(a)\), and obeys
\(p_{k,a}>p_0\), \(|r_{k,a}|\le C\). The function \(H_a\) is holomorphic on the filled ellipse and satisfies

$$
\sup_{\mathscr E_{\rho_a}}|H_a|\le\operatorname{poly}(a).
\tag{30}
$$

Every zero outside the contour, including all the nonreal zeros, is included through this analytic function.

## Origin-pair contribution

For a simple pole \(F_p(t)=(t-p)^{-1}\), polynomial division gives the exact identity

$$
\mathscr L_aF_p(t)
=\frac{D_a(p)}{D_a(t)}
\bigl[F_p(t)-\Pi_MF_p(t)\bigr].
\tag{31}
$$

If \(p=-v<-1\), \(t=-u<-1\), and \(1<u<v\), the positive Legendre series gives

$$
F_{-v}(-u)-\Pi_MF_{-v}(-u)
=\sum_{n>M}(2n+1)P_n(u)Q_n(v)>0.
\tag{32}
$$

Uniformly on fixed compact sets with \(1<u<v\), its asymptotic is

$$
F_{-v}(-\cosh g)-\Pi_MF_{-v}(-\cosh g)
=A(g,\rho)e^{(M+1/2)(g-\rho)}
\bigl(1+O(M^{-1})\bigr),
\quad
\rho=\operatorname{arcosh}v,
\tag{33}
$$

with \(A(g,\rho)>0\) smooth. This follows directly from the positive asymptotics for \(P_n,Q_n\) and their convergent geometric tail. In particular, no alternating parity appears for these left-hand poles.

The displacement in (23) changes the common asymptotic factor by

$$
\frac{D_a(p_{\pm,a})}{D_a(p_L)}
\frac{
F_{p_{\pm,a}}(t)-\Pi_MF_{p_{\pm,a}}(t)}
{
F_{p_L}(t)-\Pi_MF_{p_L}(t)}
\longrightarrow e^{AE_\pm^0},
\tag{34}
$$

where

$$
A=\frac1d
\left[
\frac{\mu}{\sqrt{v_L^2-1}}
-\int_0^\mu\frac{du}{p_0+C_0u^2+v_L}
\right]>0.
\tag{35}
$$

The inequality is strict term by term because
\(p_0+C_0u^2+v_L>\sqrt{v_L^2-1}\).
The convergence is uniform for source \(x\) in any fixed compact subinterval of \((0,\kappa]\).

Equations (24), (31), and (34) show that the signed coefficient of the complete origin pair is proportional to

$$
\boxed{
c_-e^{AE_-^0}+c_+e^{AE_+^0}<0.
}
\tag{36}
$$

Indeed \(E_+^0>E_-^0>0\), \(c_-+c_+=-3/2\), and \(c_+<0\). Thus

$$
c_-e^{AE_-^0}+c_+e^{AE_+^0}
<e^{AE_-^0}(c_-+c_+)<0.
\tag{37}
$$

This proves noncancellation of the two residues without a numerical phase test.

Let

$$
K_L=V(p_L)-\mu\rho_L,\qquad
S_{\mathrm{org}}=\mathcal F(\kappa)+K_L.
\tag{38}
$$

The entire origin-pair source integral has exact logarithmic rate \(S_{\mathrm{org}}\) and eventual negative sign. For the upper bound, (18), (31), and (33) maximize its source phase at \(\kappa\). For the lower bound, use the denominator-one scalar MWK density on a fixed physical-width interval immediately below \(\kappa a\), where the raw window is positive and the coefficient (36) is bounded away from zero.

The possible singular appearances near \(E_\pm(B)\) cause no additional exponent: the window itself vanishes there, so \(v_B(E)/(E-E_\pm(B))\) is analytic and polynomially controlled on a fixed origin neighborhood. That neighborhood has a strict source-phase deficit. This also explains why the full physical source may be integrated across the two poles in (29).

The MWK remainder has the same upper phase with \(4\pi\sqrt x\) replaced by \(2\pi\sqrt x\), and the atom has no source entropy factor. By strict monotonicity in (18) and compactness, both have a strict rate deficit. They cannot cancel the leading denominator-one term.

## Every other contribution

All captured right-hand poles vanish identically in (31). For an unremoved right-hand pole \(p>p_{M,a}\), put

$$
W(p)=\int_0^\mu\log(p-p_0-C_0u^2)\,du.
\tag{39}
$$

The remaining-pole potential is strictly increasing:

$$
\frac{d}{dp}\bigl[W(p)-\mu\operatorname{arcosh}p\bigr]
=\int_0^\mu
\left[
\frac1{p-p_0-C_0u^2}
-\frac1{\sqrt{p^2-1}}
\right]du>0,
\tag{40}
$$

and has limit \(-\mu\log2\). There is also an exact finite-\(a\) bound, which avoids any uniformity issue close to the first unremoved pole:

$$
\frac{d}{dp}
\log\!\left[|D_a(p)|e^{-M\operatorname{arcosh}p}\right]
=\sum_{k=1}^M\frac1{p-p_{k,a}}
-\frac{M}{\sqrt{p^2-1}}>0.
\tag{40a}
$$

The expression inside the logarithm tends to \(2^{-M}\) as \(p\to\infty\), and is therefore at most \(2^{-M}\) everywhere to the right of the captured poles. Uniformly over all right-hand poles in (29), their complete source sum has upper logarithmic rate at most

$$
\mathcal F(\kappa)-\mu\log2
<\mathcal F(\kappa)+K_L
=S_{\mathrm{org}}.
\tag{41}
$$

The strict inequality follows from

$$
K_L
=\int_0^\mu
\log\frac{p_0+C_0u^2+v_L}{v_L+\sqrt{v_L^2-1}}\,du
>-\mu\log2.
\tag{42}
$$

One may instead use the maximum over the fixed bounded pole interval in (29); it is smaller still. The \(O(a)\) pole count and the bounded residues add no exponential loss. The near-capture endpoint in (39) is handled by the integrable logarithm, or directly by the finite product and interlacing spacing.

For the analytic remainder, every source point lies strictly inside the larger ellipse because
\(g(x)\le g(0)=\rho_L<\rho_-\). Also, every captured pole is positive, so

$$
\sup_{t\in\mathscr E_{\rho_a}}|D_a(t)|
=D_a(-\cosh\rho_a).
\tag{43}
$$

Applying the standard Legendre tail bound to the analytic function \(D_aH_a\), and then dividing by the positive source denominator, gives upper rate

$$
\max_{x\le\kappa}
\left[
\mathcal F(x)+V(-\cosh\rho_a)-\mu\rho_a
\right].
\tag{44}
$$

The contour potential is strictly decreasing:

$$
\frac{d}{d\rho}
\left[V(-\cosh\rho)-\mu\rho\right]
=\int_0^\mu
\frac{\sinh\rho}{p_0+C_0u^2+\cosh\rho}\,du-\mu<0.
\tag{45}
$$

Since \(\rho_a\ge\rho_->\rho_L\), (44) is bounded by
\(S_{\mathrm{org}}-\delta_H\) for a fixed \(\delta_H>0\). This controls the entire analytic remainder. In particular, global nonreal poles cannot cancel the origin-pair term by an unestimated contribution.

Combining (36), (41), and (44) yields the complete raw result

$$
\boxed{
\lim_{a\to\infty}\frac1a\log|\mathcal T_a|
=S_{\mathrm{org}},\qquad
\mathcal T_a<0
\quad\text{for all sufficiently large }a.
}
\tag{46}
$$

## Actual inverse and anchor

The rate in (1) is

$$
\begin{aligned}
R_{\mathrm{org}}
&=S_{\mathrm{org}}+4\pi\beta\\
&=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
+\mu\left[g(\kappa)-\rho_L\right]
+V(p_L)-V(t(\kappa)).
\end{aligned}
\tag{47}
$$

The transfer-error rate \(L_{\mathrm{rat}}<6.568\) is strictly below this value. Therefore (14) and (46) establish the same exact rate for the actual normalized pairing:

$$
\lim_{a\to\infty}\frac1a
\log\left|e^{4\pi\beta a}\langle\dot G,h\rangle\right|
=R_{\mathrm{org}}.
\tag{48}
$$

A coarse elementary bound already proves the required strict gap. The known column exponent is greater than \(8.32\), while
\(\rho_L<3.02\), \(g(\kappa)>2.11\), and

$$
\frac{p_0+v_L+C_0u^2}{2p_0+C_0u^2}
>\frac53>e^{1/2}
\qquad(0\le u\le\mu).
\tag{49}
$$

Hence

$$
R_{\mathrm{org}}
>8.32-.23(.91)+.23(.5)
=8.2257>8.22>7.54>4\pi\sqrt\beta.
\tag{50}
$$

Energy Cauchy–Schwarz and (10) give

$$
\|P_{\beta a}^{-1/2}h\|
\ge\operatorname{poly}(a)^{-1}
e^{4\pi\beta a}|\langle\dot G,h\rangle|.
\tag{51}
$$

Finally the fixed normalized anchor satisfies the exact orthogonal identity

$$
\mathcal J_{\beta a}(w^{\mathrm{rat}})
=\|P_{\beta a}^{-1/2}h\|^2
+Q(\theta)|6-z_\nu|^2
\ge\|P_{\beta a}^{-1/2}h\|^2 .
\tag{52}
$$

Equations (48)–(52) prove (1) for the complete actual objective.

## Global finite-pole bound

The origin obstruction can be removed constructively. It is more useful to remove every nonreal window zero at the same time than to proceed through one complex pair after another. The number of nonreal zeros is bounded independently of \(a\), even though the number of real zeros is infinite.

Use the exact Bessel quotient in [wide-zero.md](wide-zero.md):

$$
m(w)=\frac{j_{34}(w)}{j_{33}(w)}
=2\sum_{n\ge1}\frac1{j_{33,n}^2-w},\qquad
\widetilde v_B=0
\Longleftrightarrow
m(w)=\mathcal R_B(w)=-\frac{C_B(w)}{A_B(w)},
\tag{53}
$$

away from the real Bessel poles, with

$$
\begin{aligned}
\Lambda&=4\pi B,\qquad u=w/\Lambda^2,\qquad
\alpha=d_{33}(\Lambda)/d_{32}(\Lambda),\\
A_B(w)&=1-\alpha u^{33},\\
C_B(w)&=\Lambda^{-1}(u^{33}-\alpha)
+66\alpha\Lambda^{-2}u^{32}.
\end{aligned}
\tag{54}
$$

Both polynomials have degree at most 33. Common zeros must be checked before division. If \(A_B=C_B=0\), then

$$
u^{33}=\alpha^{-1},\qquad
\Lambda(\alpha-\alpha^{-1})=66\alpha u^{32}.
\tag{55}
$$

The first equation fixes \(|u|=\alpha^{-1/33}\); the modulus of the right side of the second is \(66\alpha^{1/33}\), which remains bounded. Its left side grows linearly in \(\Lambda\), because \(\alpha\to67/65>1\). Thus no common zero exists for all sufficiently large \(B\). Also \(j_{33}\) has no nonreal zero. Every nonreal window zero is therefore a genuine zero of \(m-\mathcal R_B\).

Suppose \(w_1,\ldots,w_n\) are distinct upper-half-plane zeros. Their Pick matrix is

$$
\begin{aligned}
\mathcal P_{ij}
&=\frac{m(w_i)-\overline{m(w_j)}}{w_i-\overline{w_j}}\\
&=2\sum_{k\ge1}
\frac1{(j_{33,k}^2-w_i)(j_{33,k}^2-\overline{w_j})}.
\end{aligned}
\tag{56}
$$

This matrix is strictly positive definite. A null vector would give a nonzero rational function with poles among \(w_1,\ldots,w_n\) vanishing at infinitely many distinct real Bessel zeros, which is impossible.

At the zeros, the same matrix equals the divided-difference kernel of \(\mathcal R_B\). After multiplication by the nonzero denominators, its numerator is the polynomial Bezoutian of \(A_B,C_B\), of degree at most 32 in each argument. Its rank is therefore at most 33. Thus \(n\le33\). The same argument with derivatives of the evaluation kernels handles multiplicities: the confluent Pick matrix remains a strictly positive Gram matrix, while the rational Bezoutian still has rank at most 33.

Consequently

$$
\boxed{
\text{The entire window has at most 66 nonreal zeros,
counted with multiplicity.}
}
\tag{57}
$$

This global bound does not assume that the macroscopic polynomial \(P(u)\) accounts for every nonreal zero, and does not require a global zero-location asymptotic.

## Complete finite augmentation

Let \(Z_a\) be the multiset of all nonreal zeros of the entire window in target coordinates, with multiplicity. It is closed under conjugation. Define the real polynomial

$$
L_a(t)
=(t-p_{-,a})(t-p_{+,a})
\prod_{\zeta\in Z_a}(t-\zeta),\qquad
k_a=\deg L_a\le68,
\tag{58}
$$

and put

$$
\widehat D_a=D_aL_a,\qquad
\widehat N=M+k_a .
\tag{59}
$$

The two origin factors are the exact raw-window zero factors, not merely their asymptotic approximations. All nonreal factors are included, rather than only the first pair.

To avoid division at a low-source zero, split the actual source at the fixed physical energy \(E_c=2\):

$$
\sigma_{\mathrm{small}}=\mathbf1_{0<E\le2}\sigma,\qquad
\sigma_{\mathrm{large}}=\mathbf1_{E>2}\sigma.
\tag{60}
$$

For large \(a\), the unit atom belongs to \(\sigma_{\mathrm{large}}\). The corrected compensator is the concrete nonsingular formula

$$
\boxed{
\widehat w_J(E)=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{\widehat D_a(t(E/a))}{q_{\beta,J}(E)}
\int_{y>2}
K_{\widehat N}(t(E/a),t(y/a))
\frac{q_{\beta,J}(y)}{\widehat D_a(t(y/a))}
\,d\sigma_J(y).
}
\tag{61}
$$

It is supported on the same target and source rows. The full initialization still uses
\(\widehat\nu=-\sigma+\widehat w\,d\omega\); the small source has not been discarded.

The denominator in (61) has no zero on its integration domain. Both origin roots are below 1 for large \(a\), while a conjugate factor has the positive real product
\((t-\zeta)(t-\bar\zeta)=|t-\zeta|^2\).

The finite augmentation preserves the exponential amplitude margin. To see this without estimating the potentially large polynomial coefficients, use ratios of factors. The complete origin contour in (25) contains the whole source and target in its interior and contains no nonreal zero. Hence every \(\zeta\in Z_a\) is separated from those real intervals by a fixed positive distance in target coordinates. Uniformly for a target point \(t\) and a source point \(y/a\),

$$
\left|\frac{t-\zeta}{t(y/a)-\zeta}\right|\le C.
\tag{62}
$$

The same bound applies to roots of arbitrarily large modulus. There are at most 66 factors. The two origin factors have source distances at least \(c/a\) when \(y>2\), so their combined ratio is at most \(Ca^2\). Finally \(\widehat N-M\le68\), so increasing the degree costs only a fixed factor in the kernel bound (16). All additional factors are therefore polynomial in \(a\).

Repeating the established all-spin entropy comparison gives

$$
\boxed{
|\widehat w_J(E)|
\le\operatorname{poly}(a)e^{-.0403a}H_{a,J}(E).
}
\tag{63}
$$

The exact moment identity is

$$
\int q_{\beta,J}(E)
\frac{p(t(E/a))}{\widehat D_a(t(E/a))}
\,d\bigl[-\sigma_{\mathrm{large}}+\widehat w\,d\omega\bigr]_J(E)
=0
\qquad(\deg p\le\widehat N).
\tag{64}
$$

Thus it retains the base actual-window cancellation on the large source. In the raw logarithmic-derivative overlap, multiplication by \(\widehat D_a\) removes the two origin poles, every nonreal pole with its full multiplicity, and the first \(M\) right-hand poles exactly. This is simultaneous cancellation of the complete finite exceptional zero set.

The source cutoff is inexpensive in the actual norm. Fix once and for all a shaped anchor and a column constant \(q=4\pi+10^{-6}\). The complete source-column estimate, integrated over the finitely many rows with \(E\le2\), gives

$$
\mathcal E_{\mathrm{aug}}(\sigma_{\mathrm{small}})
\le\operatorname{poly}(a)
\exp\{q\beta a+o(a)\},
\qquad
q\beta<4.524<4\pi\sqrt\beta,
\tag{65}
$$

where \(\mathcal E_{\mathrm{aug}}\) denotes the root norm containing both the band inverse and the linear normalized-anchor coordinate. The constant threshold contribution is controlled by the same fixed anchor. The finite source mass has only \(e^{O(\sqrt a)}\) growth, so no macroscopic source exponent is lost at the cutoff.

The full actual-to-raw transfer in (14) also retains its exponential bound for (61): ratios of the finite extra factors cost only polynomial terms by (62), and the small-source contribution is already below the cap. No singular principal-value prescription and no replacement of an actual source zero by a nearby raw zero is used.

## Remaining real resolvent

The finite augmentation removes the actual obstruction proved in (1). It does not prove a small upper bound for the full inverse energy. The remaining difficulty is now the infinite real zero spectrum and the corresponding entire remainder, together with the anchor coordinate.

The turning-point denominator still supplies the residual potential

$$
\mathcal F(\kappa)+W(p)-\mu\operatorname{arcosh}p,
\qquad
p>p_0+C_0\mu^2,
\tag{66}
$$

before the common energy normalization. Finite extra factors add no exponential contribution at fixed scaled locations that remain separated from their zeros. The increasing far-pole limit of this remaining potential is

$$
\boxed{
R_\infty
=4\pi\beta+\mathcal F(\kappa)-\mu\log2
=8.15605023122\ldots
>4\pi\sqrt\beta.
}
\tag{67}
$$

Equation (67) is a residual-response scale, not a lower bound for the corrected transport's complete energy. The velocities of distant real zeros can change sign, and their contributions must be summed with the analytic remainder. An estimate for one far pole, or an absolute-value envelope of the real-pole sum, does not settle that cancellation.

The concrete corrected candidate (61) is therefore frozen with a proved box margin, a nonsingular full-source definition, a uniform finite-degree bound, and complete removal of all nonreal and origin poles. A successful next step must bound the full real resolvent and normalized anchor below the cap, or prove a noncancelling aggregate real-spectrum obstruction. Repeating a finite list of exceptional-pole tests is unnecessary.

No improved \(\kappa\) or \(\gamma_{\mathbb Z}\) is claimed. The established result is the complete obstruction (1) for the original rational successor, followed by the explicit admissible correction (61) that removes every finite exceptional pole at no exponential amplitude cost.
