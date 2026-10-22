# Signed nonscalar sampling in a finite spectral window

The current shifted raw source has a quantitative finite-window estimate in every nonzero-spin Eisenstein and cuspidal channel. For the entire window $r_\ell\le2.4a$ and $|r|\le2.4a$, its actual shaped inverse-energy norm is eventually at most $e^{7.487a}$. The exponent is below the required cap $4\pi\sqrt{.36}=7.5398223686\ldots$ by more than $.0528$.

The proof keeps the complete signed sum over each row's infinite shifted zero set. A nonscalar spectral feature has only a negative-axis cut beginning at $-|J|$. Passing to the hyperbolic coordinate and shifting it by $i\pi/2$ converts that cut to the imaginary energy axis. There the positive-zero product absorbs every growing denominator factor, leaving only a frequency cost $e^{\pi|r|/2}$.

An elementary consequence of the accepted positive energy form bounds the total normalized Eisenstein and cusp coefficients in each row by a polynomial. Thus neither a separate cusp coefficient conjecture nor a diagonal norm of the source sample coefficients enters the final energy estimate. The untruncated high-frequency contribution remains open.

The [entry](../ENTRY.md) was read in full. Inputs are the full-kernel pre-trace representation in [Appendix B](../input/paper/appendices/B-inversion-repair.tex), the exact [shifted response interpolation](shifted-response-sampling.md), its [raw box estimate](shifted-transport-box.md), and the positive Legendre Laplace representation in [signed scalar Mellin sampling](scalar-signed-mellin.md). The imaginary-axis product absorption and the nonscalar spectral estimate are new and await independent review.

## Source and parameter

Keep

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad B=\beta a,\quad g=\kappa a,
\quad \epsilon_0=.001,\\
[s,z]=[.23,.28],\quad c=.255,\quad d=.025,
\quad \xi(E)=\frac{E/a-c}{d},\\
N/a\longrightarrow\nu=.2272,\qquad
D_a/a\longrightarrow\mu=.2271.
\end{gathered}
\tag{1}
$$

For $0<|J|\le\kappa a$, write $q=|J|$ and $j=J/a$. The shifted product and its actual samples are

$$
\delta_J=\frac{J^2}{4B},\qquad
\tau_J=B+\delta_J,\qquad
\Pi_J(E)=\Pi_B(E-\delta_J),\qquad
\lambda_{J,k}=E_k(B)+\delta_J>\tau_J.
\tag{2}
$$

Use the actual rowwise raw denominator

$$
P_J(E)=F_J(E)W_J(E),\qquad
W_J(E)=\prod_{\ell=1}^{D_a}(r_{\ell,J}-E),\qquad
r_{\ell,J}\ge\tau_J.
\tag{3}
$$

The degree of $F_J$ is uniformly bounded, and its source-to-target ratios have the uniform polynomial bound already required in the shifted box theorem. These hypotheses include the current fixed finite-coordinate augmentations. They imply

$$
\sup_{E\text{ in the retained source row}}
\frac{|F_J(-iy)|}{|F_J(E)|}
\le\operatorname{poly}(a)(1+|y|)^{d_0}
\tag{4}
$$

for a fixed $d_0$, uniformly in $J$. Indeed, apply fixed-degree polynomial norm equivalence to the target interval after scaling by $a$. This uses the existing ratio bound rather than assuming that fixed degree alone controls near-zero denominators.

Let $\sigma_J$ be the full MWK source on the retained physical interval

$$
\max\{|J|,\epsilon_0a\}<E\le g.
\tag{5}
$$

Its total variation is estimated using the accepted complete MWK bound, including its remainder and integrable spin-edge singularity. There is no nonzero-spin gap atom. Define

$$
\mathcal T_J f(E)=\frac{\Pi_J(E)}{P_J(E)}
\mathsf P_N\!\left(\frac{P_Jf}{\Pi_J}\right)(\xi(E)),
\qquad
\nu_J=(\mathcal T_J^*-I)\sigma_J.
\tag{6}
$$

The omitted low MWK block remains in the complete initialized source. It is not declared cancelled here.

The actual degree surplus gives the finite conditions

$$
\int\Pi_J(E)(E-E_*)^\ell\,d\nu_J(E)=0,
\qquad 0\le\ell<L,\qquad L=70.
\tag{7}
$$

Let $d_{J,k}$ be the exact shifted cardinal coefficients from that interpolation theorem. At fixed $a,J$ they obey

$$
|d_{J,k}|\le C_{a,J}(1+\lambda_{J,k})^{-71/4}
\tag{8}
$$

for all sufficiently large $k$. In particular, every sample sum below is absolutely convergent. Uniform large-charge bounds will come from its signed branch representation, not from the constant in (8).

## Normalized physical spectral feature

For $E>q$, put

$$
U_{q,r}(E)=\cos\!\left(r\operatorname{arcosh}(E/q)\right).
\tag{9}
$$

The elementary inverse $K$-Bessel identity is

$$
K_{ir}(2\pi qy)
=\int_q^\infty e^{-2\pi yE}U_{q,r}(E)
\frac{dE}{\sqrt{E^2-q^2}}.
\tag{10}
$$

It follows directly by setting $E=q\cosh u$ in the positive-rapidity integral for $K_{ir}$.

Use the same common Eisenstein phase as the scalar feature

$$
\Phi_{0,r}(E)=E^{-ir}+K(r)E^{ir},\qquad
K(r)=2^{2ir}\frac{\zeta(2ir)}{\zeta(-2ir)}.
\tag{11}
$$

Then the nonzero-spin normalized feature is exactly

$$
\boxed{
\Phi_{J,r}(E)=\gamma_J(r)U_{q,r}(E),\qquad
\gamma_J(r)=
\frac{2(2q)^{ir}\sigma_{-2ir}(q)}{\zeta(-2ir)}.
}
\tag{12}
$$

For clarity, the usual Eisenstein Fourier coefficient before energy normalization is

$$
\rho_J^{\rm E}(r)=
\frac{2q^{ir}\sigma_{-2ir}(q)}{\xi(1+2ir)}.
\tag{13}
$$

Multiplication by the accepted positive pre-trace factor

$$
\sqrt{h_{1/2}(r)}=|\Gamma(ir)|
\tag{14}
$$

and division by the scalar first-coefficient phase

$$
u(r)=\frac{|\Gamma(ir)|(2\pi)^{-ir}}{\Gamma(-ir)}
\tag{15}
$$

turn (13) into

$$
\rho_J^{\rm E}(r)\Gamma(-ir)(2\pi)^{ir}
=\frac{2(2q)^{ir}\sigma_{-2ir}(q)}{\zeta(-2ir)},
\tag{16}
$$

using $\xi(1+2ir)=\xi(-2ir)=\pi^{ir}\Gamma(-ir)\zeta(-2ir)$. The value at zero is obtained by continuity. In particular, no omitted gamma exponential is inserted into (12).

For the orthonormal cusp basis normalized by

$$
U_\ell(x+iy)=\sqrt y\sum_{J\ne0}
\rho_\ell(J)K_{ir_\ell}(2\pi|J|y)e^{2\pi iJx},
\tag{17}
$$

the normalized energy feature is

$$
\boxed{
\Psi_{\ell,J}(E)=c_{\ell,J}U_{q,r_\ell}(E),\qquad
c_{\ell,J}=|\Gamma(ir_\ell)|\rho_\ell(J).
}
\tag{18}
$$

All cusp parities and all joint columns at a repeated eigenvalue are retained. The accepted pre-trace representation contains the complete arithmetic kernel and scalar rank correction.

## Polynomial coefficient bound from positivity

The normalized spectral coefficients have a useful bound requiring no separate Fourier-coefficient theorem. For every $q\ge1$ and $R\ge0$,

$$
\boxed{
\sum_{r_\ell\le R}|c_{\ell,J}|^2
+\frac1{4\pi}\int_{-R}^{R}|\gamma_J(r)|^2\,dr
\le C q^3(R+1).
}
\tag{19}
$$

To prove this, put $b=(R+1)^{-1}$ and choose a Hilbert-space test supported on the single row $J$, with density $b^{-1}$ on the rapidity interval $0<u<b$. Since $d\omega_J=du$, its squared norm is $b^{-1}$. Its energy support lies below $q\cosh1<2q$.

For $|r|\le R$, its cosine transform is

$$
\frac1b\int_0^b\cos(ru)\,du
=\frac{\sin(rb)}{rb}\ge\sin1>0.
\tag{20}
$$

Every spectral summand is nonnegative. The full accepted bound

$$
\langle f,P_{2q}f\rangle
\le\|P_{2q}\|\|f\|^2
\le Cq^3(R+1)
\tag{21}
$$

therefore proves (19). A smooth approximation gives the same conclusion if the spectral identity is first stated on a smooth core. This argument simultaneously bounds the cusp sum and Eisenstein integral in the actual normalization.

## Signed row sum and its cut

Define the complete signed cosine sum

$$
A_J(r)=\sum_{k\ge1}d_{J,k}U_{q,r}(\lambda_{J,k}).
\tag{22}
$$

Although $\operatorname{arcosh}(E/q)$ has a branch at $E=q$, the cosine removes it. The function in (9) continues analytically through $(-q,q)$ and has only the cut $(-\infty,-q]$. At $E=-t$, $t>q$, its jump is

$$
U_{q,r}(-t+i0)-U_{q,r}(-t-i0)
=-2i\sinh(\pi r)
\sin\!\left(r\operatorname{arcosh}(t/q)\right).
\tag{23}
$$

The branch point $-q$ contributes no small-circle term: the function is bounded there and its jump vanishes with the square root of the distance. At complex infinity it has zero square-root exponential type, so the same regularized large-circle interpolation argument applies. Pairing with (7) yields

$$
\boxed{
\begin{aligned}
A_J(r)
&=\int U_{q,r}(E)\,d\nu_J(E)+C_J(r),\\
C_J(r)
&=-\frac{\sinh(\pi r)}\pi
\int_q^\infty
\sin\!\left(r\operatorname{arcosh}(t/q)\right)
G_J(t)\,dt,\\
G_J(t)&=\frac{H_J(t)}{\Pi_J(-t)},\qquad
H_J(t)=\int\frac{\Pi_J(E)}{E+t}\,d\nu_J(E).
\end{aligned}
}
\tag{24}
$$

The exact source identity is

$$
H_J(t)=
-P_J(-t)
\int\frac{\Pi_J(E)}{P_J(E)}
\ell_N(E,t)\,d\sigma_J(E),
\tag{25}
$$

where $\ell_N$ is the Legendre residual in [signed scalar Mellin sampling](scalar-signed-mellin.md). Its positive Laplace representation gives

$$
|\ell_N(E,t)|\le\ell_N(E,\operatorname{Re}t)
\le\ell_N(E,0),\qquad\operatorname{Re}t\ge0.
\tag{26}
$$

Thus the actual signed source is retained before any estimate of the branch integral. No independent choices of the exterior sample values enter (24).

## Imaginary-axis absorption

Let

$$
n_a=\#\{k:E_k(B)\le2B\}.
\tag{27}
$$

The uniform actual zero count gives $n_a=4B+O(1)=(1.44+o(1))a$. Also

$$
E_k+\delta_J\le Q_*B
\quad(E_k\le2B),\qquad
Q_*=2+\frac{\kappa^2}{4\beta^2}<2.05.
\tag{28}
$$

Consequently, for real $y$,

$$
\begin{aligned}
|\Pi_J(-iy)|
&=\Pi_B(-\delta_J)
\prod_k\left(1+\frac{y^2}{(E_k+\delta_J)^2}\right)^{1/2}\\
&\ge\Pi_B(-\delta_J)
\left(1+\frac{y^2}{B^2}\right)^{n_a/(2Q_*^2)}.
\end{aligned}
\tag{29}
$$

The last step uses $\log(1+x/Q_*^2)\ge Q_*^{-2}\log(1+x)$. The growing denominator has the matching upper bound

$$
\frac{|W_J(-iy)|}{W_J(0)}
\le\left(1+\frac{y^2}{B^2}\right)^{D_a/2}.
\tag{30}
$$

There is a strict degree surplus:

$$
\frac{n_a}{Q_*^2}-D_a>.11a
\tag{31}
$$

for all sufficiently large $a$. For example, use $n_a>1.43a$, $D_a<.228a$, and $Q_*<2.05$. Thus every fixed polynomial moment of the remaining factor

$$
\left(1+\frac{y^2}{B^2}\right)^{-(n_a/Q_*^2-D_a)/2}
\tag{32}
$$

has only a polynomial cost in $a$. One may simply dominate it by a sufficiently large fixed negative power once $a$ is large; no growing-order moment estimate is needed.

Equations (4), (25), (26), (29), and (30) therefore give

$$
\int_\mathbb R|G_J(iy)|\,dy
\le\operatorname{poly}(a)
\int
\Pi_J(E)\frac{W_J(0)}{W_J(E)}
\ell_N(E,0)\,d|\sigma_J|(E).
\tag{33}
$$

The favorable factor $\Pi_B(-\delta_J)^{-1}\le1$ was discarded. Every remaining constant is uniform in the used rows.

## Full-source rate

Put

$$
\begin{aligned}
S(x,j)&=2\pi(\sqrt{x+j}+\sqrt{x-j}),\\
f_j(x)&=4\pi\sqrt{\beta^2-\beta x+j^2/4}-4\pi\beta,\\
h(x)&=\operatorname{arcosh}\frac{c-x}{d},\qquad
\Phi_j(x)=S(x,j)+f_j(x).
\end{aligned}
\tag{34}
$$

On the physical source, $|j|\le x\le\kappa$, the shifted product has the uniform action

$$
\log\Pi_J(ax)=af_j(x)+O(1).
\tag{35}
$$

The total source phase decreases with spin:

$$
\boxed{\Phi_j(x)\le\Phi_0(x).}
\tag{36}
$$

Indeed, with $v=j^2$,

$$
\partial_v\Phi_{\sqrt v}(x)
\le-\frac\pi{2x^{3/2}}
+\frac\pi{2\sqrt{\beta(\beta-x)}}<0.
\tag{37}
$$

The first inequality follows from the exact entropy derivative and

$$
\sqrt{x^2-v}\bigl(\sqrt{x+\sqrt v}+\sqrt{x-\sqrt v}\bigr)
\le2x^{3/2}.
$$

The last inequality follows from $x^3\le\kappa^3<\beta(\beta-\kappa)\le\beta(\beta-x)$. Continuity covers the physical spin edge.

For the other factors in (33),

$$
\frac{W_J(0)}{W_J(E)}
\le\left(\frac\beta{\beta-\kappa}\right)^{D_a},
\qquad
\ell_N(ax,0)
\le\operatorname{poly}(a)e^{N[h(x)-h(0)]}.
\tag{38}
$$

The full MWK total variation contributes entropy $S(x,j)$, with only polynomial cost from the integrable row-edge singularity. Equations (35)–(38), and the established monotonicity of $\Phi_0(x)+\nu h(x)$ on the retained source, show that the maximum is at $x=\kappa$. Hence

$$
\boxed{
\sup_{0<|J|\le\kappa a}
\int_\mathbb R|G_J(iy)|\,dy
\le\exp[(C_{\rm cut}+o(1))a],
}
\tag{39}
$$

where the complete source rate is exactly the scalar upper value

$$
\begin{aligned}
C_{\rm cut}
&=4\pi\sqrt\kappa+f_0(\kappa)
+\mu\log\frac\beta{\beta-\kappa}
+\nu[h(\kappa)-h(0)]\\
&=3.716289759211\ldots .
\end{aligned}
\tag{40}
$$

The error in (39) is uniform in every used integer row. All nonzero-spin MWK terms, including the actual remainder, were included through total variation.

## Exact hyperbolic contour shift

In the cut integral of (24), set $t=q\cosh w$ and define

$$
g_J(w)=q\sinh w\,G_J(q\cosh w).
\tag{41}
$$

This is odd and analytic on the closed strip $|\operatorname{Im}w|\le\pi/2$. On its boundary $\operatorname{Re}(q\cosh w)=0$; no pole of $G_J$ lies there, and $G_J$ is regular at zero because the retained source is separated from zero.

The vertical sides in the strip deformation vanish. To check the endpoint uniformly in the contour angle, for any $\operatorname{Re}t\ge0$,

$$
\left|1+\frac{t}{E_k+\delta_J}\right|^2
\ge1+\frac{|t|^2}{(E_k+\delta_J)^2}.
\tag{42}
$$

Thus the same finite-product lower bound as (29) holds with $|t|$. The denominator is polynomial of degree $D_a+O(1)$ and $|\ell_N(E,t)|\le\ell_N(E,0)$. The strict degree gap (31) therefore dominates both that polynomial and the Jacobian at both ends of the strip. This proves the deformation directly at $\pi/2$, rather than assuming a limit from smaller angles.

For $r\ge0$, oddness and the shift $w\mapsto w+i\pi/2$ give the exact identity

$$
\boxed{
\begin{aligned}
&\int_q^\infty
\sin\!\left(r\operatorname{arcosh}(t/q)\right)G_J(t)\,dt\\
&\quad=\frac1{2i}\int_\mathbb R e^{irw}g_J(w)\,dw\\
&\quad=\frac12e^{-\pi r/2}
\int_\mathbb R
e^{ir\operatorname{arsinh}(y/q)}G_J(iy)\,dy.
\end{aligned}
}
\tag{43}
$$

In the last line $t=i q\sinh w=iy$ and $dt=i\,dy$. The original cut term is even in $r$, so the corresponding bound uses $|r|$. Since

$$
|\sinh(\pi r)|e^{-\pi|r|/2}
\le\tfrac12e^{\pi|r|/2},
\tag{44}
$$

equations (24), (39), and (43) prove

$$
|C_J(r)|
\le\exp\left[(C_{\rm cut}+o(1))a+\frac\pi2|r|\right]
\tag{45}
$$

uniformly for all used rows and $|r|\le\rho a$, for every fixed $\rho$.

The direct term in (24) has no frequency growth because $|U_{q,r}(E)|\le1$ on physical energies. The actual raw box bound and the full source envelope therefore imply

$$
\sup_{J\ne0,r\in\mathbb R}
\left|\int U_{q,r}\,d\nu_J\right|
\le e^{(T_{\rm box}+o(1))a},\qquad
T_{\rm box}=4\pi\sqrt z=6.649498305652\ldots .
\tag{46}
$$

Combining the two terms yields the complete signed-row estimate

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\substack{0<|J|\le\kappa a\\ |r|\le\rho a}}
|A_J(r)|
\le\Lambda_{\rm ns}(\rho)
:=\max\left\{T_{\rm box},\ C_{\rm cut}+\frac\pi2\rho\right\}.
}
\tag{47}
$$

This estimate concerns the full signed infinite sample sum on each row. The sample phases were combined before taking any absolute coefficient bound.

## Actual finite-window inverse energy

Let $\mathcal E_B f$ and $\mathcal U_B f$ be the normalized continuous and cusp maps from the accepted pre-trace representation. Their squared norms sum to the complete shaped form $Q_B(f)$. For the nonscalar sample source, define

$$
V^{\rm E}_a(r)=\sum_{J\ne0}\gamma_J(r)A_J(r),
\qquad
V^{\rm C}_{a,\ell}=\sum_{J\ne0}c_{\ell,J}A_J(r_\ell),
\tag{48}
$$

with all used source rows included. Its spectral truncation has dual norm bounded by

$$
\boxed{
\begin{aligned}
|\mathcal L^{\rm ns}_{a,R}(f)|
&\le\mathfrak C^{\rm ns}_a(R)\sqrt{Q_B(f)},\\
\mathfrak C^{\rm ns}_a(R)^2
&=\sum_{r_\ell\le R}|V^{\rm C}_{a,\ell}|^2
+\frac1{4\pi}\int_{-R}^{R}|V^{\rm E}_a(r)|^2\,dr.
\end{aligned}
}
\tag{49}
$$

This is the exact full positive-form normalization. For its representing band vector $b^{\rm ns}_{a,R}$, equivalently

$$
\|P_B^{-1/2}b^{\rm ns}_{a,R}\|
\le\mathfrak C^{\rm ns}_a(R).
\tag{50}
$$

Use Cauchy–Schwarz only over the $O(a)$ spin rows in (48), then apply the polynomial coefficient bound (19). For $R=\rho a$ this costs only a fixed polynomial in $a$. In particular,

$$
\mathfrak C^{\rm ns}_a(\rho a)
\le\operatorname{poly}(a)
\sup_{\substack{0<|J|\le\kappa a\\|r|\le\rho a}}|A_J(r)|.
\tag{51}
$$

The off-diagonal correlations between every pair of samples within each row remain in $A_J$; no diagonal sample norm was used. Equations (47), (50), and (51) now give

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\|P_B^{-1/2}b^{\rm ns}_{a,\rho a}\|
\le\Lambda_{\rm ns}(\rho).
}
\tag{52}
$$

For the explicit choice $\rho=2.4$,

$$
\Lambda_{\rm ns}(2.4)
=C_{\rm cut}+1.2\pi
=7.4862009435\ldots
<7.487<4\pi\sqrt\beta.
\tag{53}
$$

Hence, for all sufficiently large $a$,

$$
\boxed{
\|P_B^{-1/2}b^{\rm ns}_{a,2.4a}\|\le e^{7.487a}.
}
\tag{54}
$$

This proves the claimed finite-window estimate simultaneously for the nonscalar Eisenstein and cusp contributions and for arbitrary test functions in the shaped band. A full inverse bound still requires the high-frequency tail, the scalar sample contribution, the retained low source, and the scalar-cut coordinate in the complete interpolation identity. The presently proved estimate does not silently include those additional terms.
