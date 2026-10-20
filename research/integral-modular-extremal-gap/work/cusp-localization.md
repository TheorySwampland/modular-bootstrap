# Cusp localization and the Gevrey row estimate

The spectral block estimate in [Gevrey boost](gevrey-boost.md) gives polynomial bounds for the **actual** boosted vacuum-free measure, uniformly in the integer spin. The exponential normalization of the automorphic Fourier coefficients is exactly compensated by that estimate. The scalar threshold is handled by an explicit Narain theta function, and positive-energy scalar densities are controlled by Mellin inversion together with the original compact boost near zero.

A separate result supplies a local construction with infinitely many cusp forms. A physical atom has a pure-cusp completion that preserves that atom, adds only locally square-integrable densities in nonzero-spin rows, and has zero scalar row. A small-window integral equation then prescribes any finite collection of integral atoms exactly, without changing the Eisenstein data. The signed continuum outside those windows remains a global construction problem.

The [entry](../ENTRY.md) was read in full. Canonical completion, its kernel, and its thermal convergence are accepted from [the supplied paper](../input/README.md). The normalization below agrees with [Benjamin et al., Section 2 and Appendix A](https://arxiv.org/html/2107.10744v2). The coefficient estimate, its transfer to physical densities, and the local interpolation argument are derived here. Neither result alone constructs a positive integral spectrum.

## Spectral convention

Write a vacuum-free reduced function as

$$
F(x,y)=\sqrt y\sum_{J\in\mathbb Z}e^{2\pi iJx}
\int_{|J|}^{\infty}e^{-2\pi yE}\,d\mu_J(E).
\tag{1}
$$

For $J\ne0$, set $j=|J|$ and $E=j\cosh u$, with $u\ge0$. Then

$$
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}=du.
\tag{2}
$$

Use an orthonormal simultaneous Hecke and Laplace cusp basis, including both parities:

$$
\phi_n(x,y)=\sqrt y\sum_{J\ne0}\rho_n(J)
K_{ir_n}(2\pi |J|y)e^{2\pi iJx},
\qquad \|\phi_n\|_2=1.
\tag{3}
$$

The Eisenstein series is normalized by

$$
\begin{aligned}
E_{1/2+it}(x,y)
={}&y^{1/2+it}+\varphi(t)y^{1/2-it}\\
&+\sqrt y\sum_{J\ne0}
\frac{2\tau_{it}(|J|)}{\Xi(1+2it)}
K_{it}(2\pi |J|y)e^{2\pi iJx},\\
\Xi(s)={}&\pi^{-s/2}\Gamma(s/2)\zeta(s),\\
\tau_{it}(j)={}&\sum_{d\mid j}(j/d^2)^{it},
\qquad |\varphi(t)|=1.
\end{aligned}
\tag{4}
$$

The continuous spectral measure is $dt/(4\pi)$. With the positive Laplacian, the eigenvalue is $1/4+r^2$. The elementary integral

$$
K_{ir}(2\pi jy)=
\int_0^\infty e^{-2\pi jy\cosh u}\cos(ru)\,du
\tag{5}
$$

identifies the rapidity inverse of every nonzero Fourier row. This is [DLMF 10.32.9](https://dlmf.nist.gov/10.32.E9).

## A polynomial Fourier coefficient estimate

For every principal-spectrum Hecke cusp form in (3),

$$
\boxed{
|\rho_n(J)|\le
C\,d(j)\sqrt j\,\sqrt{1+r_n}\,e^{\pi r_n/2},
\qquad j=|J|\ge1.
}
\tag{6}
$$

Here and below $d(j)$ is the divisor-counting function. The constant in (6) is independent of the form and of $J$.

First bound the first Fourier coefficient. The strip $|x|\le1/2$, $1\le y\le2$ lies in the standard fundamental domain. Parseval in $x$ gives

$$
1\ge |\rho_n(1)|^2
\int_1^2|K_{ir_n}(2\pi y)|^2\,\frac{dy}{y}.
\tag{7}
$$

Uniformly for $x\in[2\pi,4\pi]$, the power series for $I_{ir}$ gives

$$
I_{ir}(x)=
\frac{(x/2)^{ir}}{\Gamma(1+ir)}
\bigl(1+O(r^{-1})\bigr).
\tag{8}
$$

Indeed, the $k$th nonconstant summand contains $(1+ir)_k^{-1}$, whose modulus is at most $r^{-k}$. Combining this with the connection formula for $K_{ir}$ and $|\Gamma(1+ir)|^2=\pi r/\sinh(\pi r)$ yields

$$
K_{ir}(2\pi y)=
\sqrt{\frac{\pi}{r\sinh(\pi r)}}
\left[\sin(\vartheta_r-r\log y)+O(r^{-1})\right].
\tag{9}
$$

The sign can be absorbed in $\vartheta_r$. Integrating $\sin^2(\vartheta_r-rv)$ on $0\le v\le\log2$ gives $\frac12\log2+O(r^{-1})$, uniformly in its phase. Consequently

$$
\int_1^2|K_{ir}(2\pi y)|^2\,\frac{dy}{y}
\ge c\,\frac{e^{-\pi r}}{1+r}.
\tag{10}
$$

Bounded $r$ is absorbed into the constant; the integral is positive and continuous there. Equations (7)–(10) prove (6) at $j=1$. The formulas used in (8)–(9) are [DLMF 10.25.2](https://dlmf.nist.gov/10.25.E2) and [10.27.4](https://dlmf.nist.gov/10.27.E4).

For the remaining coefficients, $\rho_n(j)=\rho_n(1)\lambda_n(j)$. The normalized positive Hecke correspondence has constant row sum $\sigma_1(j)/\sqrt j$ and preserves the invariant measure up to this factor. The Schur bound therefore gives

$$
|\lambda_n(j)|
\le\frac{\sigma_1(j)}{\sqrt j}
\le d(j)\sqrt j.
\tag{11}
$$

The same estimate holds for negative $J$, since parity changes only a sign. This proves (6) without a pointwise bound for an automorphic $L$-function.

We use only the upper Weyl bound $N(R)=O((1+R)^2)$, including multiplicity. It is part of the standard modular-surface Weyl law; see [Knightly–Li, equation (7.4)](https://arxiv.org/pdf/1202.0189). No simplicity assumption occurs.

## Gevrey transfer to a nonzero spin row

Let $H$ be the square-integrable residual in [Gevrey boost, equation (5)](gevrey-boost.md), and put $G=\mathcal L_wH$, where $w$ is its compact even Gevrey probability density. Its equation (25) states that, for every fixed $k$,

$$
\sum_{R\ge1}(1+R)^k e^{\pi R/2}
\|\Pi_{[R,R+1]}G\|_2<\infty.
\tag{12}
$$

Write the principal part of its spectral expansion as

$$
G_{\rm pr}=
\sum_n g_n\phi_n+
\frac1{4\pi}\int_{\mathbb R}g(t)E_{1/2+it}\,dt,
\tag{13}
$$

leaving the constant and any finite subthreshold cusp spectrum separate. Then the nonzero-row rapidity density is

$$
\begin{aligned}
h_J(u)
={}&\sum_n g_n\rho_n(J)\cos(r_nu)\\
&+\frac1{4\pi}\int_{\mathbb R}
g(t)\frac{2\tau_{it}(j)}{\Xi(1+2it)}
\cos(tu)\,dt.
\end{aligned}
\tag{14}
$$

Every fixed number of $u$ derivatives converges absolutely and uniformly on the whole real line, and

$$
\boxed{
\|\partial_u^q h_J\|_\infty
\le C_q\,d(j)\sqrt j
\qquad(q=0,1,\ldots).
}
\tag{15}
$$

For the cusp sum, apply Cauchy–Schwarz in each unit spectral block. Its coefficient norm is bounded by (12), while (6), the factor $r^q$ from differentiation, and the Weyl bound contribute only a polynomial times $d(j)\sqrt j\,e^{\pi R/2}$. The resulting block series converges by (12).

For the continuous part, $|\tau_{it}(j)|\le d(j)$. Moreover

$$
|\Xi(1+2it)|^{-1}
=\frac{\sqrt{\cosh(\pi t)}}{|\zeta(1+2it)|}
\le C e^{\pi|t|/2}\log(2+|t|)
\tag{16}
$$

away from zero. The needed unconditional reciprocal-zeta bound is stated explicitly in [Leong, Corollary 4](https://arxiv.org/html/2405.04869v2#S2.SS3). Near zero the left side of (16) is $O(|t|)$, so the locally square-integrable spectral coefficient causes no singularity. Block Cauchy–Schwarz again proves (15). The continuous term alone has the sharper divisor factor $d(j)$.

A subthreshold cusp mode has $r=i\kappa$ with $0\le\kappa<1/2$ and contributes a multiple of $\rho(J)\cosh(\kappa u)$. There are finitely many such modes. The Hecke estimate (11) and $\cosh(\kappa u)\le C(E/j)^\kappa$ imply, after including them and using $d(j)\le2\sqrt j$,

$$
|\partial_u^q h_J(u)|\le C_q(1+E),
\qquad E=j\cosh u,\quad j\ge1.
\tag{17}
$$

Thus no hypothesis excluding exceptional eigenvalues is needed for the polynomial conclusion.

All these numerators are even smooth functions of $u$. In particular, their ordinary energy densities have only the integrable physical edge factor

$$
\frac{h_J(\operatorname{arcosh}(E/j))}
{\sqrt{E^2-J^2}}.
\tag{18}
$$

For the principal part, evenness and (15) also give

$$
\left|
\partial_E^q h_J(\operatorname{arcosh}(E/j))
\right|
\le C_q\,d(j)j^{1/2-q},
\qquad E\ge j.
\tag{19}
$$

To see the endpoint in (19), write the even function locally as a smooth function of $u^2$ and use that $u^2$ is smooth in $E/j-1$. Away from the endpoint, repeated application of $j^{-1}(\sinh u)^{-1}\partial_u$ is uniformly bounded by finitely many of the seminorms in (15). Possible exceptional modes instead give polynomially bounded derivatives. Equivalently, the full density is smooth in the edge coordinate $\xi=\sqrt{E-j}$ after its explicit Jacobian is included.

## Scalar inversion and identification of the measure

The scalar row of every cusp form vanishes. If the constant spectral component of $G$ is the literal constant $g_0$, its positive-energy ordinary density is $\sqrt2\,g_0E^{-1/2}$. For the Eisenstein part, inversion on the **open** half-line $E>0$ gives

$$
\rho_{G,0}(E)
=\sqrt2\,g_0E^{-1/2}
+E^{-1}\int_{\mathbb R}
\left[a_+(t)e^{-it\log E}+a_-(t)e^{it\log E}\right]dt,
\tag{20}
$$

where

$$
a_+(t)=\frac{g(t)}{4\pi}
\frac{(2\pi)^{-it}}{\Gamma(-it)},
\qquad
a_-(t)=\frac{g(t)\varphi(t)}{4\pi}
\frac{(2\pi)^{it}}{\Gamma(it)}.
\tag{21}
$$

This follows from the analytic distribution family $E_+^{s-1}/\Gamma(s)$, whose Laplace transform with kernel $e^{-2\pi yE}$ is $(2\pi y)^{-s}$. Equations (20)–(21) are ordinary functions when restricted away from $E=0$.

Since

$$
|\Gamma(it)|^{-1}
\le C(1+|t|)^{1/2}e^{\pi|t|/2},
\qquad
|\Gamma(it)|^{-1}=O(|t|)\quad(t\to0),
\tag{22}
$$

(12) makes $t^q a_\pm(t)$ integrable for every fixed $q$. Thus

$$
|\partial_E^q\rho_{G,0}(E)|
\le C_q(E^{-q-1/2}+E^{-q-1}),
\qquad E>0.
\tag{23}
$$

The apparent poor bound at zero is not used. In the original physical measure for $H$, the scalar threshold is zero and the ordinary scalar density is smooth and bounded on a small interval above zero: there it is just the negative canonical density. Compact real boosts preserve this property, because scalar energy is multiplied by $e^{\pm2t}$ and $|t|\le T$. They also preserve the absence of the origin atom. On a positive compact energy interval, the actual compact boost is smooth by its explicit logarithmic convolution kernel and local finite variation.

The physical measure is identified as follows. The nonzero densities (14) are absolutely thermally integrable, including the spin sum, by (15)–(18). Termwise use of (5) is therefore valid. Their Fourier–Laplace transforms equal the corresponding Fourier coefficients of the $L^2$ spectral expansion of $G$. The direct compact boost of $H$ is the same function by [Gevrey boost, equations (16) and (24)](gevrey-boost.md). Uniqueness of the Laplace transform of thermally convergent signed row measures identifies the two nonzero-row measures.

For the scalar row, (20) is first a distributional inversion, valid on $E>0$; uniqueness identifies this restriction with the actual boosted scalar measure. Its origin coefficient and its behavior near zero are supplied by the preceding direct physical calculation. No contact term at the origin is discarded by a formal Mellin inversion. Combining this direct control with (23) gives

$$
|\partial_E^q\rho_{G,0}(E)|
\le C_q(1+E)^{-q-1/2},
\qquad E\ge0,
\tag{24}
$$

after enlarging the constant on a compact interval. The cancellation between the scalar constant and continuous spectral terms near zero is retained.

## The explicit threshold correction

The threshold subtraction used above is

$$
\Theta_1(x,y)=
\sqrt y\sum_{m,n\in\mathbb Z}
e^{-\pi y(m^2+n^2)+2\pi imnx},
\qquad
E=\frac{m^2+n^2}{2},\quad J=mn.
\tag{25}
$$

It has one atom at the scalar origin. For $J\ne0$, its row measure is

$$
2\sum_{d\mid j}
\delta_{(d^2+(j/d)^2)/2},
\qquad j=|J|.
\tag{26}
$$

Define signed rapidities $v_d=\log(d^2/j)$. For an even $w$ supported on $[-T,T]$, direct pushforward under the boost gives the rapidity density

$$
\boxed{
h^\Theta_{w,J}(u)=
2\sum_{d\mid j}w\!\left(\frac{u-v_d}{2}\right),
\qquad u\ge0.
}
\tag{27}
$$

The divisor pairing $d\leftrightarrow j/d$ makes the extension in $u$ even. The formula includes square $j$ and the original edge atom. In particular,

$$
\|\partial_u^q h^\Theta_{w,J}\|_\infty
\le 2^{1-q}d(j)\|w^{(q)}\|_\infty.
\tag{28}
$$

The scalar measure is exactly

$$
\boxed{
\delta_0+
\frac2E\sum_{n\ge1}
w\!\left(\frac12\log\frac{2E}{n^2}\right)dE.
}
\tag{29}
$$

Its positive-energy part vanishes below $e^{-2T}/2$. At energy $E$, only integers
$e^{-T}\sqrt{2E}\le n\le e^T\sqrt{2E}$ contribute. Counting them, and differentiating the same finite sum, proves

$$
|\partial_E^q\rho^\Theta_{w,0}(E)|
\le C_{T,w,q}(1+E)^{-q-1/2}.
\tag{30}
$$

These formulas are also the spectra of $\int w(t)\Theta_{e^t}\,dt$, the compact average of Narain theta functions. Modularity and positivity are exact, and the scalar origin coefficient remains one.

For $D=F_\nu-M_a=H+c\Theta_1$, equations (17), (24), and (27)–(30) prove that the **actual** measure $\mathcal L_w(\nu-R_a)$ consists of its unchanged scalar threshold plus smooth ordinary densities on all open spin rows. In particular,

$$
\boxed{
\begin{aligned}
|h^{D}_{w,J}(E)|&\le C(1+E),
&&J\ne0,\quad E\ge|J|,\\
|\rho^{D}_{w,0}(E)|&\le C(1+E)^{-1/2},
&&E>0.
\end{aligned}
}
\tag{31}
$$

All fixed rapidity derivatives satisfy analogous polynomial bounds. The constants depend on the actual fixed input and on the width of the averaging kernel. They need not be uniform as that width tends to zero.

Consequently the signed canonical background $R_a+\mathcal L_w(\nu-R_a)$ has the original-charge MWK density plus a polynomial remainder. This is the density conclusion needed by [Gevrey boost](gevrey-boost.md). It does not assert positivity or a gap for the background.

## A pure-cusp completion of a physical atom

There is also an unsmoothed use of infinitely many cusp modes. Fix a nonzero signed spin $j$ and a rapidity $v>0$, so the seed energy is $E'=|j|\cosh v$. Let $P_{j,v}$ be its canonical completion from [the local repair input](../input/paper/sections/03-local-repair.tex). Its cuspidal component is

$$
\boxed{
C_{j,v}(\tau)=
\sum_n\overline{\rho_n(j)}
\frac{\pi\cos(r_nv)}{r_n\sinh(\pi r_n)}\phi_n(\tau).
}
\tag{32}
$$

Finite exceptional modes are included by continuation. The displayed coefficient applies to $r_n\ne0$; a threshold eigenspace, if present, uses the finite part of the same unfolded integral prescribed by the canonical continuation. Such a finite-dimensional term has a smooth row inverse and does not affect atom preservation or the local interpolation below. The principal sum converges in every smooth seminorm on compact subsets of the upper half-plane: (6) gives exponential coefficient decay, while normalized cusp eigenfunctions have polynomial local Sobolev bounds.

To fix the normalization, unfold against a cusp form before continuing the seed's Poincaré parameter. The continued integral is

$$
\operatorname{AC}\int_0^\infty
e^{-x\cosh v}K_{ir}(x)\,\frac{dx}{x}
=\frac{\pi\cos(rv)}{r\sinh(\pi r)}.
\tag{33}
$$

At $v=0$, this follows by continuing
$\sqrt\pi\,\Gamma(\epsilon+ir)\Gamma(\epsilon-ir)/
[2^\epsilon\Gamma(\epsilon+1/2)]$ to $\epsilon=0$.
Differentiating with respect to $v$ uses
$\int_0^\infty e^{-x\cosh v}K_{ir}(x)\,dx
=\pi\sin(rv)/[\sinh(\pi r)\sinh v]$ and proves (33).

For a nonzero output spin $J$, define

$$
\begin{aligned}
\mathcal E_{Jj}(u,v)
&=\int_{\mathbb R}A_{Jj}(r)\cos(rv)\cos(ru)\,dr,\\
A_{Jj}(r)
&=\frac{\coth(\pi r)}
{r|\zeta(1+2ir)|^2}
\tau_{ir}(|J|)\tau_{ir}(|j|).
\end{aligned}
\tag{34}
$$

The integral is understood in the $L^2$ Fourier sense. Multiplying the two Eisenstein Fourier coefficients in (4), (33), and the measure $dr/(4\pi)$ gives (34), since
$|\Xi(1+2ir)|^2=|\zeta(1+2ir)|^2/\cosh(\pi r)$.
The apparent origin singularity cancels:

$$
A_{Jj}(0)=\frac4\pi d(|J|)d(|j|).
\tag{35}
$$

At infinity, the reciprocal-zeta bound used above gives

$$
|A_{Jj}(r)|
\le C\,d(|J|)d(|j|)
\frac{\log^2(2+|r|)}{1+|r|}.
\tag{36}
$$

Thus, uniformly in $v$,

$$
\|\mathcal E_{Jj}(\,\cdot\,,v)\|_{H^s(\mathbb R)}
\le C_s d(|J|)d(|j|),
\qquad s<\frac12.
\tag{37}
$$

Subtracting the noncuspidal part of the canonical completion now gives its physical nonzero-row inverse:

$$
\boxed{
d\mu^{C_{j,v}}_J(u)
=\mathbf1_{J=j}\delta_v(du)
+H_{Jj}(u,v)\,du,
}
\tag{38}
$$

where

$$
H_{Jj}(u,v)=
Q_{J,j}(|J|\cosh u,|j|\cosh v)
-\mathcal E_{Jj}(u,v).
\tag{39}
$$

Here $Q$ is precisely the accepted canonical kernel. Its induced part is smooth on compact rapidity rectangles. The scalar row of (32) is identically zero.

The noncuspidal subtraction in this argument uses the canonical continuation at the scalar threshold; it is not an ordinary $L^2$ projection of the unadjusted $P_{j,v}$, which can have a $\sqrt y$ cusp term. Nonzero output rows have the nonsingular multiplier (34). Their identity (38) may equivalently be obtained with an Abel regularization of the spectral integral and then its $L^2$ limit from (37). It is an identity of inverse measures, rather than a formal interchange of an infinite cusp sum with inverse Laplace transformation.

In particular, (32) preserves the specified unit atom and introduces no other atoms. For a finite compact seed, its induced nonzero-row densities have absolute thermal convergence: the canonical part has the accepted polynomial kernel bound, and (37) controls the other part by rowwise Cauchy–Schwarz and an exponentially decaying thermal factor. The scalar row is zero. This supplies a direct infinite-cusp mechanism outside the finite-mode obstruction in [hyperbola reference](hyperbola-reference.md).

## Local interpolation with fixed Eisenstein data

Choose finitely many nonzero signed spin rows $F$, compact rapidity bands $K_j\Subset(0,\infty)$, and measurable windows $D_j\subset K_j$. On

$$
\mathscr H_D=\bigoplus_{j\in F}L^2(D_j,du),
\qquad
(H_Dh)_J(u)=
\sum_{j\in F}\int_{D_j}H_{Jj}(u,v)h_j(v)\,dv,
\tag{40}
$$

the kernel is Hilbert–Schmidt. Equation (37) and local boundedness of $Q$ give, uniformly for windows inside those fixed bands,

$$
\|H_D\|_{\rm HS}^2
\le C_{F,K}\sum_{j\in F}|D_j|.
\tag{41}
$$

Hence sufficiently small total window length makes $\|H_D\|<1$.

Let $\nu$ be any finite signed target measure supported in the windows. The same estimates ensure $H_D\nu\in\mathscr H_D$. Put

$$
h=-(I+H_D)^{-1}H_D\nu,\qquad
\sigma=\nu+h\,du.
\tag{42}
$$

The seed $\sigma$ has finite total variation and compact uncensored support. Its pure-cusp completion satisfies

$$
\boxed{
\left.\mu^{C_\sigma}\right|_D=\nu.
}
\tag{43}
$$

Indeed, restriction of (38) gives $\nu+h\,du+(H_D\nu+H_Dh)\,du$, and (42) cancels its continuous term. Globally its atomic part is exactly that of $\nu$; every other nonzero-row contribution is locally $L^2$, and its scalar row and Eisenstein component vanish.

For a finite positive integral atomic $\nu$, the prescribed windows therefore contain exactly those integral atoms. Parity symmetry can be imposed by pairing targets at $j$ and $-j$; it is not required for the argument.

There is a useful continuity estimate for atomic moves. On fixed compact physical rapidity bands,

$$
\|H_{Jj}(\,\cdot\,,v)-H_{Jj}(\,\cdot\,,w)\|_{L^2(K_J)}
\le C_\alpha |v-w|^\alpha,
\qquad 0<\alpha<\frac12.
\tag{44}
$$

For the Eisenstein term use
$|\cos(rv)-\cos(rw)|\le C_\alpha|r(v-w)|^\alpha$
and (36); the weighted square integral converges precisely for $\alpha<1/2$. The canonical kernel is locally Lipschitz. Thus $C_{j,v}-C_{j,w}$ performs the exact atomic move $\delta_v-\delta_w$ with a locally small continuous companion, zero scalar row, and unchanged Eisenstein data. An $L^2$ derivative in the seed energy is not claimed.

The local construction does not control the sign of the companion outside the chosen windows, and it does not remove a scalar continuum. Those are the remaining global obligations before it could yield a discrete positive integral modular spectrum.
