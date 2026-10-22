# Finite moment jet for the remaining nonreal pole

Every remaining nonreal macroscopic determinant pole admits a nonzero finite polynomial amplitude family on the genuine scales $H=B-t\sqrt a$. The primary integrated moment may vanish. A fixed finite set of its exact physical-shift moments cannot all vanish, and their weighted maximum loses at most a fixed power of $a$.

More precisely, for the entire finite group

$$
\mathcal U_{\rm ns}
=\{u=e^{i\theta}:\ \pi/3<|\theta|<\pi/2,
\ u\text{ is a nonreal determinant parameter}\},
$$

there is one finite integer $N$ and nonzero actual normalizations $\mathcal N_{u,a}$ such that

$$
\boxed{
\mathfrak P_{u,a}(t)
=\mathcal N_{u,a}
e^{4\pi(1+\Re u)t\sqrt a-C_ut^2}
\left[p_{u,a}(t)+O_T(a^{-1/2})\right].
}
$$

This holds uniformly for $u\in\mathcal U_{\rm ns}$ and $0<t_0\le t\le T$. The polynomials $p_{u,a}$ belong to a fixed compact family that excludes the zero polynomial. The normalizations have the same exponential rate as the actual absolute pole weight, in particular a rate strictly above $7.559623$. No primary-moment lower bound is assumed.

The [entry](../ENTRY.md) was read in full. The weights are the actual ones in [the complex Padé pole calculation](complex-pade-pole-weight.md), and their finite-degree deformation is controlled by [the root-motion theorem](finite-pade-root-motion.md). The already established exact Bessel branch structure is organized to a fixed finite order below; no new angle or numerical certificate is chosen. The poles in the wider fixed sector are already covered by [the integrated sector theorem](sector-integrated-pole.md). This new deduction awaits independent review.

## Exact analytic moment family

Fix one pole $z_a$ with limiting parameter $u\in\mathcal U_{\rm ns}$. Retain the complete complex row weight $\mathscr H_{z_a,a,r}(E)$ from the complex-weight note, its exact shift $\delta_J=J^2/(4\beta a)$, and $r_J=\delta_J/(ad)$. For a complex parameter $w$ define

$$
\mathcal L_{u,a}(w)
=\frac{e^\Lambda U_a(z_a)}{ad}
\sum_{J\ne0}\int
\mathscr H_{z_a,a,r_J}(E)e^{w\delta_J}
\,d\mu^{(1),>}_{a,J}(E).
\tag{1}
$$

The measure in (1) is the exact positive leading MWK measure, with its null factors and integer physical spin range retained. The signed MWK remainder will be restored below. Every sum in (1) has finite physical spin support at a fixed charge, so this is an entire function of $w$.

Put $g=\kappa a$ and choose the zero-shift endpoint phase

$$
\chi_{u,a}=\arg[U_a(z_a)\mathscr H_{z_a,a,0}(g)].
\tag{2}
$$

Use the positive normalization

$$
S_{u,a}
=\frac{e^\Lambda|U_a(z_a)|}{ad}\sqrt a
\int|\mathscr H_{z_a,a,0}(E)|\,d\mu^{(1),>}_{a,0}(E),
\qquad
M_{u,a}(w)=\frac{e^{-i\chi_{u,a}}\mathcal L_{u,a}(w)}{S_{u,a}}.
\tag{3}
$$

All factors in (3) are nonzero. The actual moment previously denoted $\mathcal L_{u,a}$ is (1) at

$$
w=\ell_u=2\pi/u.
\tag{4}
$$

Its derivatives are the exact weighted moments

$$
\mathcal L_{u,a}^{[k]}
:=\mathcal L_{u,a}^{(k)}(\ell_u)
=\frac{e^\Lambda U_a(z_a)}{ad}
\sum_{J\ne0}\int
\delta_J^k\mathscr H_{z_a,a,r_J}(E)e^{\ell_u\delta_J}
\,d\mu^{(1),>}_{a,J}(E).
\tag{5}
$$

No continuous shift density is substituted in these definitions.

## Uniform analytic bound

The global actual row estimate and the leading MWK envelope are

$$
|\mathscr H_{z_a,a,r}(E)|
\le C_u e^{9.19\delta}|\mathscr H_{z_a,a,0}(E)|,
\qquad
\rho^{(1)}_{a,J}(ax)
\le C\rho^{(1)}_{a,0}(ax)e^{-q_x\delta_J},
\tag{6}
$$

where $q_x=2\pi\beta/x^{3/2}\ge q_*:=38.935$. Therefore the normalized analytic family is locally uniformly bounded in the fixed half-plane

$$
\Omega=\{w:\Re w<\eta\},\qquad \eta=q_*-9.19=29.745.
\tag{7}
$$

For example, integer Gaussian summation gives

$$
|M_{u,a}(w)|\le\frac{C}{\sqrt{\eta-\Re w}}
\tag{8}
$$

on every compact subset of (7), with a larger fixed constant if necessary. The constant is uniform over the finite group $\mathcal U_{\rm ns}$ and all sufficiently large charges. The same argument bounds every fixed derivative, either by inserting $\delta_J^k$ or by Cauchy's estimate.

The actual absolute moment $\mathcal V_{u,a}$ from the complex-weight note is comparable to $S_{u,a}$:

$$
0<c\le\mathcal V_{u,a}/S_{u,a}\le C<\infty.
\tag{9}
$$

The upper bound follows from (6); a fixed small physical shift interval gives the lower bound through the reverse bounded-shift comparison. All constants may be chosen uniformly over this finite pole group.

## One fixed negative evaluation

The fact that the angles are fixed and nonreal is sufficient here; a moderate derivative constant is unnecessary. Set

$$
G_{u,a,E}(\delta)
=\frac{\mathscr H_{z_a,a,r}(E)}{\mathscr H_{z_a,a,0}(E)},
\qquad r=\delta/(ad).
\tag{10}
$$

The exact root-motion and inverse-Stieltjes bounds imply

$$
G_{u,a,E}(0)=1,\qquad
|\partial_\delta\log G_{u,a,E}(\delta)|\le L,
\tag{11}
$$

with a finite constant independent of $a,E,\delta$ throughout the physical shift range and of $u\in\mathcal U_{\rm ns}$. One may take a sufficiently enlarged $L=20+7/h_*$, where $h_*:=\min_{u\in\mathcal U_{\rm ns}}\Re u>0$. Indeed, the positive-kernel bound for the full $WI/Q$ factor has the geometric multiplier $\sup_{v\ge0}|v/(v+A^2)|$, which is finite for each fixed nonreal angle and eventually at most $1/h_*$ throughout this finite group. The remaining source-denominator, product, turning, and Legendre terms have the fixed bounds already used in the sector theorem.

Let $d_0=1/(4L)$. The continuous logarithm fixed at zero in (11) gives

$$
\Re G_{u,a,E}(\delta)\ge\frac12\qquad(0\le\delta\le d_0),
\tag{12}
$$

while (6) bounds its modulus globally by $C e^{9.19\delta}$. Put $q^*=2\pi\beta/\epsilon_0^{3/2}$, so $q_x\le q^*$ on the retained source. Choose one fixed $W$ large enough that

$$
W\ge q^*,\qquad W^{-1}\le d_0,\qquad
\frac{C e^{-Wd_0}}{\sqrt{Wd_0}}\le\frac{e^{-2}}2.
\tag{13}
$$

This is a choice of an auxiliary Laplace evaluation point, not a change in the source or in the contour angle. For every function in (10) and every $q\in[q_*,q^*]$, equations (12)–(13) imply

$$
\begin{aligned}
\Re\int_0^\infty\delta^{-1/2}e^{-(q+W)\delta}G_{u,a,E}(\delta)\,d\delta
&\ge\frac12\int_0^{1/W}\delta^{-1/2}e^{-2W\delta}\,d\delta
-C\int_{d_0}^\infty\delta^{-1/2}e^{-W\delta}\,d\delta\\
&\ge\frac{e^{-2}}{2\sqrt W}>0.
\end{aligned}
\tag{14}
$$

The tail inequality uses $\int_d^\infty\delta^{-1/2}e^{-s\delta}\,d\delta\le e^{-sd}/(s\sqrt d)$. The integral notation in (14) is only an intermediate quadrature estimate. The exact central spin expansion, its global Gaussian bound, and (11) make its Riemann-sum approximation uniform for these charge-dependent functions. The physical upper shift is of order $a$, uniformly for $E\ge\epsilon_0a$; its omitted tail is exponentially small. Excluding the single scalar row changes the normalized sum by $O(a^{-1/2})$.

Finally, the zero-shift source weight concentrates at $g$ with a fixed physical exponential tail, and

$$
\partial_E\arg\mathscr H_{z_a,a,0}(E)=O(a^{-1})
\tag{15}
$$

for every fixed nonreal pole. These statements use only the source denominator and the exact exterior Legendre formula; the endpoint argument in the sector theorem applies unchanged outside that sector. On $[g-\log a,g]$ all zero-shift phases therefore align with (2), and the complementary absolute mass is $o(1)$ of (3).

Combining (14), the exact integer-spin approximation, and this endpoint alignment gives one uniform lower bound

$$
\boxed{\Re M_{u,a}(-W)\ge c_W>0}
\tag{16}
$$

for every remaining nonreal pole and all sufficiently large $a$. For example, after enlarging $a_0$, a smaller constant than $\sqrt\beta e^{-2}/(4\sqrt W)$ may be used. No limiting Padé shift profile or limiting complex moment is invoked.

## Uniform finite moment jet

Equations (8) and (16) imply a uniform bound on the possible zero order of the normalized moment at every $\ell_u$. Here is a direct quantitative choice of the order.

Enlarge the fixed $W$ in (13) if necessary. Since $\Re\ell_u<\pi$ and $|\ell_u|=2\pi$, the disk centered at $-W$ with radius $r_0=W+5$ contains all the $\ell_u$ and a fixed neighborhood of each. Let

$$
R_0=W+\eta/2>r_0.
\tag{17}
$$

The larger closed disk remains inside $\Omega$. Equation (8) bounds every $M_{u,a}$ there by one constant $M_0$. Jensen's formula centered at $-W$, together with (16), bounds its number of zeros in the smaller disk, counting multiplicity, by

$$
\frac{\log(M_0/c_W)}{\log(R_0/r_0)}.
\tag{18}
$$

Choose a finite integer $N$ larger than this quantity. There is then a constant $c_{
\rm jet}>0$ such that

$$
\boxed{
\max_{0\le k\le N}|M_{u,a}^{(k)}(\ell_u)|\ge c_{
\rm jet}
}
\tag{19}
$$

uniformly over the entire group and all large $a$. To prove the quantitative lower bound, suppose it failed. Since the group is finite, take a subsequence with one fixed $u$. Local boundedness gives a locally uniformly convergent analytic subsequence. Its limit still satisfies (16), but all derivatives through order $N$ vanish at $\ell_u$, contradicting (18). This also shows why the result is stronger than merely saying that each separate Laplace transform is not identically zero.

By (3), (5), and (9), the theorem can be stated directly for the actual integrated moments:

$$
\boxed{
\max_{0\le k\le N}|\mathcal L_{u,a}^{[k]}|
\ge c\,\mathcal V_{u,a},
\qquad
|\mathcal L_{u,a}^{[k]}|\le C_k\mathcal V_{u,a}
\quad(k\text{ fixed}).
}
\tag{20}
$$

The index attaining the maximum may depend on $a$. The theorem does not require the primary moment $k=0$ to be nonzero.

## The finite polynomial amplitude

Let $\varepsilon=a^{-1/2}$, retain the exact Bessel constants $D_u\ne0$ and $r_u\in\{0,1\}$ from the macroscopic pole note, and put

$$
\lambda_1=\frac{\pi(1-u^2)}{\beta u^3}\ne0,
\qquad
\lambda_2=\frac{\pi}{2\beta u^3},
\qquad
H_k(t)=[z^k]\exp(\lambda_1tz+\lambda_2z^2).
\tag{21}
$$

Here $H_{-1}=0$. Define the fixed polynomials

$$
P_{u,k}(t)=
\begin{cases}
H_k(t),&r_u=0,\\
tH_k(t)+(1-u^2)^{-1}H_{k-1}(t),&r_u=1.
\end{cases}
\tag{22}
$$

They have degree $k+r_u$ and leading coefficient $\lambda_1^k/k!$. In particular they are linearly independent.

For clarity, the origin of these polynomials is an order bookkeeping consequence of the exact analytic branch, not a further choice of local model. After its common scale exponential and $e^{\ell_u\delta}$ have been removed, the minus-branch phase begins with

$$
\varepsilon\lambda_1t\delta
+\varepsilon^2\lambda_2\delta^2.
\tag{23}
$$

The second coefficient follows from $\partial_E^2\phi_-=\pi/(H u_H^3)$. A term $\delta^j$ with $j\ge3$ first occurs at order $\varepsilon^{2j-2}$, which is strictly higher than its moment degree. Higher terms in the coefficient of $\delta$ also have order higher than one. The zero-shift scale corrections, such as $\varepsilon t^3$, have moment degree zero.

When the minus prefactor is nonzero, its energy corrections likewise have order greater than their moment degree. When that prefactor vanishes, the exact simple zero retained in the paired-residue calculation gives, after extracting $a^{1/2}$,

$$
t+\varepsilon\frac{\delta}{1-u^2}
\tag{24}
$$

at the lowest orders with equal order and moment degree. Every other prefactor correction has strictly larger order than moment degree. The positive sign in (24) follows by differentiating $u_H(\zeta_a+\delta)$ in energy and dividing its coefficient by the scale-displacement coefficient of the same simple zero.

Thus the coefficient at order $\varepsilon^n$ contains only moments $\delta^k$ with $k\le n$. The coefficient with $k=n$ is exactly (22), obtained by combining (23) and (24). The actual pole-location and branch-coefficient corrections start at order $a^{-1}=\varepsilon^2$ and do not alter this diagonal coefficient.

The fixed-order asymptotic expansions underlying the exact Bessel formulas are available to every fixed finite order, with uniform differentiated remainders on a fixed nonreal sector. Consequently, for the fixed $N$ in (19), the exact paired residue has the form

$$
\begin{aligned}
\frac{\mathcal J_a(B-t\sqrt a,\delta)}
{D_u a^{r_u/2}e^{4\pi(1+\Re u)t\sqrt a-C_ut^2+\ell_u\delta}}
={}&\sum_{n=0}^{N}\varepsilon^n
\sum_{k=0}^{n}p_{u;n,k}(t)\delta^k\\
&+O_T\bigl(\varepsilon^{N+1}(1+\delta)^{M_N}\bigr),
\end{aligned}
\tag{25}
$$

on each logarithmic shift range. Here $M_N$ is fixed, the $p_{u;n,k}$ are fixed polynomials, and $p_{u;k,k}=P_{u,k}$. There are no inverse powers of $t$ because the full leading factor $t^{r_u}$ remains inside the amplitude. The suppressed plus branch is smaller than every fixed power of $\varepsilon$ uniformly for $t\in[t_0,T]$, since the finite group has $h_*>0$.

The remainder in (25) integrates uniformly. The actual row envelope and Gaussian estimate control every fixed moment of $1+\delta$. On the complementary shifts, the established full-range Bessel bound

$$
|\mathcal J_a(B-t\sqrt a,\delta)|
\le C_Ta^L e^{4\pi(1+\Re u)t\sqrt a}e^{6.5\delta}
\tag{26}
$$

allows the logarithmic cutoff constant to be chosen large enough for an error $O(\varepsilon^{N+1})S_{u,a}$ after the common scale factor is removed. The strict gap $q_*-9.19-6.5>0$ is uniform. The signed MWK remainder has its established exponential deficit; fixed moment insertions and the eventual polynomial normalization below preserve that deficit.

Define the nonzero actual normalization and its bounded coefficient vector by

$$
A_{u,a}=\max_{0\le k\le N}
\varepsilon^k|M_{u,a}^{(k)}(\ell_u)|,
\qquad
b_{u,k,a}=\frac{\varepsilon^kM_{u,a}^{(k)}(\ell_u)}{A_{u,a}}.
\tag{27}
$$

Then

$$
c\varepsilon^N\le A_{u,a}\le C_N,
\qquad\max_k|b_{u,k,a}|=1.
\tag{28}
$$

After integrating (25), every off-diagonal term with $n>k$ is bounded, relative to this normalization, by $C\varepsilon^{n-k}|b_{u,k,a}|=O(\varepsilon)$. Its integrated remainder is also $O(\varepsilon)$ by (28). Hence the complete signed actual pole column satisfies

$$
\boxed{
\frac{\mathfrak P_{u,a}(t)}
{\mathcal N_{u,a}e^{4\pi(1+\Re u)t\sqrt a-C_ut^2}}
=\sum_{k=0}^{N}b_{u,k,a}P_{u,k}(t)+O_T(\varepsilon),
\qquad
\mathcal N_{u,a}=D_u e^{i\chi_{u,a}}S_{u,a}a^{r_u/2}A_{u,a}.
}
\tag{29}
$$

This proves the claimed actual-column interface, including the case of a vanishing primary moment. The family of polynomials in (29) is compact and excludes zero because (22) is linearly independent and the coefficient maximum in (28) is one. On any fixed interval $[t_0,T]$, its supremum norm is therefore bounded below by a positive constant. The same holds on any fixed grid of $N+r_u+1$ distinct points, by polynomial interpolation. Since the pole group is finite, these lower bounds may be chosen uniformly over it.

The coefficient of $t\sqrt a$ in (29) is real: $u$ lies on the unit circle, so $(u+u^{-1})/2=\Re u$. The finite-charge correction $u_a-u=O(a^{-1})$ produces only an $O(a^{-1/2})$ imaginary frequency on this scale and is included in the remainder and higher polynomial coefficients. Charge-dependent phases that are independent of $t$ remain in $\mathcal N_{u,a}$. Thus no unretained oscillation of frequency $\sqrt a$ is sampled by the fixed grid.

## Exponential rate and separation scope

The zero-shift absolute normalization in (3) has the rate

$$
\begin{aligned}
R(u)={}&R_0+
2\lambda\int\log\frac{|A_Lu-\sqrt{p_0-x}|}
{A_\kappa+\sqrt{p_0-x}}\,d\tau(x)\\
&+\nu[\operatorname{arcosh}p_0-\mathfrak g(q_u)]
+\rho\log\frac\beta{\beta-\kappa},
\end{aligned}
\tag{30}
$$

with the constants and exterior branch convention of the sector theorem. This rate computation uses only the two-sided actual complex-weight comparison and endpoint concentration, so it applies to every fixed nonreal pole independently of primary-moment noncancellation. The measure-independent lower bound for (30), also proved there on the whole angular interval, gives $R(u)>7.559623$.

Equations (28)–(29) imply

$$
\boxed{
\lim_{a\to\infty}\frac1a\log|\mathcal N_{u,a}|
=R(u)>7.559623.
}
\tag{31}
$$

Thus no remaining nonreal column loses its exponential rate through arbitrarily high integrated-moment cancellation. The required finite polynomial order can be large; it is fixed independently of the charge and does not alter that rate.

For conjugate poles, the linear slopes agree, while the quadratic coefficients $C_u$ and $C_{\bar u}$ are distinct. Their amplitudes in (29) lie in compact nonzero polynomial families. This supplies the actual amplitude input for a finite oversampled separation argument with charge-dependent coefficients. It does not, by itself, estimate the sum with the full turning cut or assert a complete-source inverse obstruction. The real spectral pole is outside the off-support argument throughout this note.
