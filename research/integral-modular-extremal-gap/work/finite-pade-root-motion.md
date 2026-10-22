# Finite-degree motion of the actual coupled Padé roots

The coupled Frobenius–Padé problem with translated spectral measure and fixed original target weight has a quantitative finite-degree deformation theorem. For every sufficiently large charge, each ordered target interpolation root satisfies

$$
\boxed{-.1<x_{j,a}'(r)\le0\qquad(0\le r\le5/8).}
$$

The derivative is with respect to the target-coordinate translation $r$, not the physical shift $\delta=ad r$. The denominator roots move right faster than the translated spectral support. Exact positive Stieltjes formulas control the material logarithmic derivatives of both $W_r/Q_r$ and the full error factor $W_rI_r/Q_r$. At a macroscopic off-spectrum pole, the physical phase derivative of either factor is at most $2.34+3.13\tan|\theta|$; its sign is fixed. For $|\theta|\le\pi/4$, the full logarithmic derivative of $W_rI_r/Q_r$ has modulus below $8.60$, and its real part is at most $2.34$.

These are statements about the actual finite-degree roots and complete discrete spectral measure. No limiting zero measure is used. In particular, the square-integral factor $I_r$ is included in the stronger phase statement.

The [entry](../ENTRY.md) was read in full. The exact weighted problem and positive square identity are from [resolvent orthogonality](resolvent-orthogonality.md). The translated problem keeps precisely the original weight specified in [translated Padé stability](translated-pade-stability.md). The complex pole weights are those in [the complex Padé pole calculation](complex-pade-pole-weight.md), and their Bessel factors are treated in [the macroscopic pole calculation](macroscopic-pole-bessel.md). This new finite-degree deduction awaits independent review.

## Fixed-weight translated problem

Let $\mu$ be the actual positive spectral measure supported in $[p_0,\infty)$, with $p_0=21/5$, and retain

$$
\int\frac{d\mu(p)}{1+p}<\infty,
\qquad F_r(z)=\int\frac{d\mu(p)}{p+r-z}.
\tag{1}
$$

Its shifted version is $\mu_r$. The target density $\rho_0$ is fixed as $r$ varies. After an irrelevant positive normalization it is positive on $[-1,1]$, and

$$
\| (\log\rho_0)'\|_\infty\le C_1,\qquad
\| (\log\rho_0)''\|_\infty\le C_2,
\tag{2}
$$

with constants independent of large $a$. These bounds follow for the prescribed $\rho_{0,a}=L_a(q_a-x)$ from its bounded degree and the uniform separation of its zeros from the target.

Let $Q_r$ be monic of degree $m$, let $\deg A_r\le m$, and impose

$$
\int_{-1}^1[Q_r(x)F_r(x)-A_r(x)]P(x)\rho_0(x)\,dx=0
\qquad(\deg P\le2m).
\tag{3}
$$

Write $\ell=2m+1$ and let $X_r=(x_1(r),\ldots,x_\ell(r))$ be its ordered simple target roots. Put

$$
W_r(z)=\prod_{j=1}^\ell(z-x_j(r)),\qquad
b=p_0+r,\qquad g=b-1\ge\frac{16}{5}.
\tag{4}
$$

The defining linear system is nonsingular after monic normalization for every real $r$ in this interval. Its coefficients are smooth, so $Q_r,A_r$, and their simple root locations are differentiable in $r$.

For a provisional target vector $X\in(-1,1)^\ell$, define

$$
d\nu_X(p)=\frac{d\mu_r(p)}{W_X(p)},\qquad
W_X(p)=\prod_{j=1}^\ell(p-X_j),
\tag{5}
$$

and let $Q=Q_m$ be its monic degree-$m$ orthogonal polynomial. All moments through degree $2m$ are finite. Define its second-kind function

$$
R_m(z)=\int\frac{Q(p)}{p-z}\,d\nu_X(p),\qquad
I_m(z)=\int\frac{Q(p)^2}{p-z}\,d\nu_X(p).
\tag{6}
$$

Orthogonality gives $I_m(z)=Q(z)R_m(z)$. For real $z<b$, $I_m(z)>0$, $Q(z)$ has fixed sign, and $R_m(z)$ has that same fixed sign. Let $\Psi_r(X)$ be the ordered roots of the monic degree-$\ell$ polynomial orthogonal on $[-1,1]$ for

$$
\omega_X(x)\,dx=\rho_0(x)|R_m(x)|\,dx.
\tag{7}
$$

The actual target vector satisfies the exact fixed-point identity

$$
X_r=\Psi_r(X_r).
\tag{8}
$$

Indeed, the exact interpolation formula says $Q_rF_r-A_r=W_rR_m$, and (3) is precisely the orthogonality in (7).

## One moving denominator factor

Hold the spectral measure and the other target factors fixed, and vary one factor location $t<b$ in $\nu_X$. Its logarithmic weight derivative is $(p-t)^{-1}$. Let $h_k=\int Q_k^2\,d\nu_X$ and $K_{m-1}$ be the ordinary polynomial reproducing kernel through degree $m-1$. Differentiating monic orthogonality gives the exact formula

$$
\boxed{\partial_tQ_m(z)=-R_m(t)K_{m-1}(z,t).}
\tag{9}
$$

To see the simplification, the general projection formula contains $\int Q_m(p)K_{m-1}(z,p)/(p-t)\,d\nu_X(p)$. Subtract $K_{m-1}(z,t)$ inside the numerator; the remaining quotient has degree at most $m-2$ in $p$ and is annihilated by orthogonality.

Set $S_m=R_{m-1}/R_m$. The Christoffel–Darboux identity and its integrated version then give

$$
\boxed{
\psi_t(z):=\partial_t\log R_m(z)
=\frac{I_m(t)}{h_{m-1}}
\frac{S_m(z)-S_m(t)}{z-t}.
}
\tag{10}
$$

The quotient is continued at $z=t$. The derivative in (10) is a logarithmic derivative, so no choice of a constant branch of $\log R_m$ affects it.

The following positivity is the key point:

$$
\psi_t(z)=c_t+\int_{[b,\infty)}\frac{d\sigma_t(p)}{p-z},
\qquad c_t\ge0,\quad d\sigma_t\ge0.
\tag{11}
$$

Here and below a representation may be understood through its convergent divided differences if an unweighted representing mass is infinite. For completeness, first truncate the positive spectral measure. The Jacobi matrix of multiplication by $p$ is bounded below by $b$. Eliminating its first $m$ rows gives

$$
\frac{R_m(z)}{R_{m-1}(z)}=-a_m M_m(z),
\qquad a_m=\frac{h_m}{h_{m-1}}>0,
\tag{12}
$$

where $M_m(z)$ is the Stieltjes transform of a positive probability measure supported in $[b,\infty)$. In finite dimension, the zeros of $M_m$ interlace its real poles, and partial fractions give

$$
-M_m(z)^{-1}=z+\text{constant}
+\sum_k\frac{\gamma_k}{p_k-z},\qquad \gamma_k>0,\ p_k\ge b.
\tag{13}
$$

Substitution of (13) into the divided difference in (10) proves (11). Increasing the spectral truncation passes every identity and inequality used here to the actual measure: its Gram moments through order $2m$ converge, and the Cauchy integrals and their fixed derivatives converge locally off the support. No approximation is retained in the resulting formulas.

There is a uniform mass bound for (11). For real $x<b$, the exact constrained minimum

$$
\mathcal K(x)=\frac{I_m(x)}{Q_m(x)^2}
=\min_{\substack{\deg P\le m\\P(x)=1}}
\int\frac{P(p)^2}{p-x}\,d\nu_X(p)
\tag{14}
$$

has logarithmic derivative equal to a positive weighted average of $(p-t)^{-1}$. Hence

$$
0\le\partial_t\log\mathcal K(x)\le\frac1{b-t}.
\tag{15}
$$

The ordinary Markov variation formula, applied to the decreasing function $(p-t)^{-1}$, says that every zero of $Q_m$ moves left as $t$ increases. Thus $\partial_t\log|Q_m(x)|\le0$ for $x<b$. Since $|R_m|=\mathcal K|Q_m|$, equations (11) and (15) imply

$$
0\le\psi_t(x)\le\frac1{b-t}.
\tag{16}
$$

Letting $x\uparrow b$ proves

$$
\boxed{
c_t+\int\frac{d\sigma_t(p)}{p-b}\le\frac1{b-t},
\qquad
0\le\psi_t'(x)\le\frac1{(b-t)(b-x)}\quad(x<b).
}
\tag{17}
$$

The second inequality follows by differentiating (11), using $(p-x)^{-1}\le(b-x)^{-1}$, and then using (16).

## A target-root variance bound

Let $W$ be any monic degree-$\ell$ orthogonal polynomial for a positive smooth weight $\omega$ on $[-1,1]$, let $x_i$ be one of its roots, and put $L_i(x)=W(x)/(x-x_i)$. Write $v=(\log\omega)'$ and assume $\|v\|_\infty\le V$, $\|v'\|_\infty\le L$. Then

$$
\boxed{
\frac{\int W^2\omega}{\int L_i^2\omega}
\le\frac1{2\ell-2V-L}
}
\tag{18}
$$

whenever the denominator is positive. Integrate the derivative of $(1-x^2)W L_i\omega$. The endpoint term vanishes. Monic orthogonality gives

$$
2\ell\int W^2\omega
=\int(1-x^2)L_i^2\omega
+\int(1-x^2)v(x)W(x)L_i(x)\omega(x)\,dx.
\tag{19}
$$

In the last term subtract $v(x_i)$. The difference contributes at most $L\int W^2\omega$. The constant part is $-v(x_i)(b_\ell+x_i)\int W^2\omega$, where $b_\ell=\int xW^2\omega/\int W^2\omega\in[-1,1]$, so it contributes at most $2V\int W^2\omega$. The first term is at most $\int L_i^2\omega$, proving (18).

For the actual update weight (7), equations (6) give

$$
\begin{aligned}
0< (\log|R_m|)'(x)&\le\frac{m+1}{b-x},\\
0< (\log|R_m|)''(x)&\le\frac{m+2}{(b-x)^2}.
\end{aligned}
\tag{20}
$$

Indeed, $\log|R_m|=\log I_m-\log|Q_m|$, the first term is the logarithm of a positive Stieltjes integral, and all $m$ denominator roots exceed $b$. Thus (18) applies with the uniform denominator

$$
\Gamma
=2\ell-2C_1-C_2
-\frac{2(m+1)}g-\frac{m+2}{g^2}.
\tag{21}
$$

The ordinary root-variation formula also implies that a perturbation with logarithmic weight derivative $\varphi$ moves $x_i$ by at most $\operatorname{Lip}(\varphi)/\Gamma$. Its sign is positive when $\varphi$ is increasing and negative when $\varphi$ is decreasing.

## Contraction of the coupled deformation

For fixed $r$, varying an input root $X_j$ in (5) gives logarithmic target-weight derivative $\psi_{X_j}$. Equations (17) and (21) consequently give

$$
B_{ij}:=\partial_{X_j}(\Psi_r)_i\ge0,
\qquad
\sum_j B_{ij}\le\frac{\ell}{g^2\Gamma}.
\tag{22}
$$

Now hold the physical input vector $X$ fixed and translate the spectral measure. In the fixed spectral coordinate $p-r$, the input poles become $X_j-r$ and the evaluation coordinate becomes $x-r$. Therefore the logarithmic target-weight derivative due to this external translation is exactly

$$
\varphi_{
\rm ext}(x)
=-\partial_x\log|R_m(x)|-\sum_{j=1}^\ell\psi_{X_j}(x).
\tag{23}
$$

There is no derivative of $\rho_0$ here: that weight is fixed in the physical target coordinate. Equations (17) and (20) show that (23) is decreasing, with

$$
|\varphi_{
\rm ext}'(x)|\le\frac{m+\ell+2}{g^2}.
\tag{24}
$$

If $v_i=\partial_r(\Psi_r)_i$ at fixed $X$, then

$$
v_i\le0,\qquad |v_i|\le\frac{m+\ell+2}{g^2\Gamma}.
\tag{25}
$$

Differentiate the exact fixed-point equation (8):

$$
(I-B)X_r'=v.
\tag{26}
$$

Whenever $g^2\Gamma>\ell$, the inverse in (26) is the nonnegative Neumann series. Thus every component is nonpositive, and

$$
\boxed{
-\frac{m+\ell+2}{g^2\Gamma-\ell}
\le x_j'(r)\le0.
}
\tag{27}
$$

This is an explicit finite-degree theorem, including its applicability criterion. At the actual edge $g\ge16/5$, with $m\to\infty$ and the fixed constants (2), its worst limiting upper bound is

$$
\frac{3}{4g^2-2g-3}
\le\frac{25}{263}<\frac1{10}.
\tag{28}
$$

The convergence of the bound is uniform on $0\le r\le5/8$. Hence (27) proves the claimed $-.1<x_j'(r)\le0$ for all sufficiently large $a$. Its proof uses the exact coupled fixed point, not a derivative of an asymptotic zero measure.

## Denominator motion and material derivative

Equation (9) gives a second useful Stieltjes representation. If the ordered roots of $Q_m$ are $p_i$, then

$$
-\partial_t\log Q_m(z)
=C_t(z)=\int\frac{d\eta_t(p)}{p-z},\qquad d\eta_t\ge0,
\tag{29}
$$

with support on those actual roots. Positivity follows either from Markov root motion or directly from the Christoffel–Darboux formula and the positive residues of $Q_{m-1}/Q_m$.

Combining (14)–(16) with $\psi_t=\partial_t\log\mathcal K+\partial_t\log Q_m$ gives $0\le C_t(x)\le1/(b-t)$ for $x<b$. Thus

$$
\int\frac{d\eta_t(p)}{p-b}\le\frac1{b-t}.
\tag{30}
$$

In fixed spectral coordinates, the actual denominator roots $p_i(r)-r$ have derivative

$$
\frac{d}{dr}[p_i(r)-r]
=\sum_j[1-x_j'(r)]\bigl[-\partial_{X_j}p_i\bigr]\ge0.
\tag{31}
$$

In particular $p_i'(r)\ge1$. This statement includes the far denominator roots; no bound on their individual maximum location or speed is required.

Let $q_r=q_0+r$ stay off the translated spectral half-line, and choose continuous logarithms along this path. Put $a_j(r)=1-x_j'(r)$, so $1\le a_j<1.1$ eventually. The exact material derivatives are

$$
\begin{aligned}
\frac d{dr}\log Q_r(q_r)
&=\sum_j a_j C_{x_j}(q_r),\\
\frac d{dr}\log R_{m,r}(q_r)
&=-\sum_j a_j\psi_{x_j}(q_r),\\
\frac d{dr}\log W_r(q_r)
&=\sum_j\frac{a_j}{q_r-x_j}.
\end{aligned}
\tag{32}
$$

Consequently both requested ratios have the same positive-kernel structure:

$$
\boxed{
\begin{aligned}
\frac d{dr}\log\frac{W_r(q_r)}{Q_r(q_r)}
&=\sum_j a_j\left[\frac1{q_r-x_j}-C_{x_j}(q_r)\right],\\
\frac d{dr}\log\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}
&=\sum_j a_j\left[\frac1{q_r-x_j}-\psi_{x_j}(q_r)\right].
\end{aligned}
}
\tag{33}
$$

The second line is $d\log(W_rR_{m,r})/dr$ and retains $I_r$ exactly. In both lines the imaginary part has the strict opposite sign to $\Im q_r$ when $q_r$ is nonreal. The material phase therefore moves monotonically.

One can also check the square-integral term directly. In fixed spectral coordinates put $y_j=x_j-r$ and $v(p)=\sum_j y_j'/(p-y_j)$. Orthogonality gives

$$
\frac{\dot I(q)}{I(q)}
=2\frac{\dot Q(q)}{Q(q)}
+\frac{\int Q(p)^2v(p)/[(p-q)W(p)]\,d\mu(p)}
{\int Q(p)^2/[(p-q)W(p)]\,d\mu(p)}.
\tag{34}
$$

The proof subtracts $\dot Q(q)$ from $\dot Q(p)$ in the first integral; division by $p-q$ leaves a polynomial of degree at most $m-2$ and its integral against $Q\,d\mu/W$ vanishes. Formula (33) organizes these terms into a single positive second-kind kernel, avoiding an unnecessary separate complex-average loss.

## Explicit physical phase bound

Write

$$
q_r=b-A^2,\qquad \Re A>0,\qquad\theta=\arg A.
\tag{35}
$$

The value of $A$ is independent of $r$ on a co-moving evaluation path. For a positive Stieltjes function $C$ with $\int d\eta(p)/(p-b)\le M$,

$$
|\Im C(q_r)|\le\frac M2\tan|\theta|.
\tag{36}
$$

Indeed, writing $v=p-b\ge0$ and $A^2=R e^{2i\theta}$, the maximum of

$$
\frac{vR|\sin2\theta|}{|v+Re^{2i\theta}|^2}
\tag{37}
$$

occurs at $v=R$ and equals $\tan|\theta|/2$. The same estimate applies to $\psi_t$, whose nonnegative constant term has no imaginary part. Thus either line of (33), after converting $r$ to $\delta=ad r$, satisfies

$$
\left|\frac d{d\delta}\arg(\text{ratio})\right|
\le\frac{1.1\ell}{ad}
\left[
\sup_{x\in[-1,1]}\frac{|\Im q_r|}{|q_r-x|^2}
+\frac{\tan|\theta|}{2g}\right].
\tag{38}
$$

For a nonreal macroscopic determinant pole, $|A|^2=14.4+O(a^{-1})$, $b\le4.825$, and $\ell/a\to.454$. The distance to the target is at least $14.4-5.825+o(1)=8.575+o(1)$. Equation (38) therefore gives, uniformly over the full physical shift range and for each fixed pole,

$$
\boxed{
\left|\frac d{d\delta}\arg\frac{W_r(q_r)}{Q_r(q_r)}\right|,
\quad
\left|\frac d{d\delta}\arg\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}\right|
\le2.34+3.13\tan|\theta|
}
\tag{39}
$$

for all sufficiently large $a$. The angle may be taken at the actual finite-charge pole in the finite-charge inequality (38); replacing it by its limiting angle in (39) is harmless after enlarging $a_0$ for that fixed pole. The bound is below $38.935$ whenever $\tan|\theta|<11.69$.

If $|\theta|\le\pi/4$, then $\Re(A^2)\ge0$ and

$$
\left|\frac{p-b}{p-q_r}\right|\le1\qquad(p\ge b).
\tag{40}
$$

Equations (17), (30), and (40) bound both $|C_t(q_r)|$ and $|\psi_t(q_r)|$ by $(b-t)^{-1}$. Also $\Re\psi_t(q_r)\ge0$. Hence

$$
\boxed{
\left|\frac d{d\delta}\log\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}\right|<8.60,
\qquad
\Re\frac d{d\delta}\log\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}<2.34.
}
\tag{41}
$$

The same absolute bound holds for $W_r/Q_r$. A useful wider fixed sector is $|\theta|\le\pi/3$. Elementary quadratic algebra gives

$$
\sup_{v\ge0}\left|\frac v{v+A^2}\right|\le\frac2{\sqrt3},
\qquad
\inf_{v\ge0}\Re\frac v{v+A^2}
\ge-\frac12\left(\frac2{\sqrt3}-1\right).
\tag{41a}
$$

The positive constant term of $\psi_t$ does not worsen the second inequality. Since $1.1\ell/(ad g)<6.25$ eventually, the full error factor consequently obeys

$$
\boxed{
\left|\partial_\delta\log\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}\right|<9.56,
\qquad
\Re\partial_\delta\log\frac{W_r(q_r)I_r(q_r)}{Q_r(q_r)}<2.83
\quad(|\theta|\le\pi/3).
}
\tag{41b}
$$

Its phase bound remains (39), hence is below $2.34+3.13\sqrt3$ in this sector. These constants concern the exact full Padé factor; no separate estimate of $I_r$ has been omitted.

For comparison, at any fixed retained real source coordinate $\xi\le-p_0$, (31) gives

$$
0\le\partial_r\log|Q_r(\xi)|
\le\frac{1.1\ell}{g}+\frac m{b-\xi},
\qquad
0\le\partial_\delta\log|Q_r(\xi)|<7.35
\tag{42}
$$

eventually. Thus the source denominator contributes nonpositive real growth to the complete row weight. The other explicit product, turning, Legendre, and Bessel factors remain as in the integrated pole calculation.

## Scope of the phase theorem

The bounds (27), (33), and (38) are finite-degree identities or inequalities for the actual coupled construction, uniform over all physical real translations. They supply precisely the root-motion and phase information that does not follow from a uniform $O(m^{-1})$ Wasserstein estimate alone.

The angle-dependent bound becomes coarse near the spectral half-line. It does not assert a uniform moderate constant at the real pole near $2B$, nor does it evaluate a Padé error at a colliding spectral node. Those cases retain their exact principal-part definition. For the nonreal poles with $|\theta|\le\pi/3$, (39)–(42) provide constants suitable for a separate quantitative sector-and-Gaussian integration argument. No nonzero integrated complex moment is asserted solely from this local phase theorem.
