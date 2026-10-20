# A joint radial and angular energy Gram

The actual repair form admits a growing family with several independent radial profiles at every angular order, including angular order zero. The proof retains the integer-spin rows and controls the smallest eigenvalue of the joint Gram.

Fix \(0<\eta<1/4\), and let

$$
 M=\lfloor B^\eta\rfloor,\qquad
 N\longrightarrow\infty,\qquad N=o(\log B).
 \tag{1}
$$

For example, \(N=\lfloor\log B/\log\log B\rfloor\) is allowed for sufficiently large \(B\). The construction below gives

$$
 d_B=(M+1)(N+1)
 \tag{2}
$$

genuine full-kernel null traces. Their compressions \(F_\alpha\) to the unchanged \(\Omega_B\) have the actual energy Gram

$$
 \mathsf E_B=
 \big(\langle F_\alpha,(I+R_{\Omega_B})F_{\alpha'}\rangle\big)_{\alpha,\alpha'}
 \tag{3}
$$

with the uniform estimate

$$
 \boxed{\displaystyle
 e^{-8\pi B-o(B)}\|c\|_2^2
 \le c^*\mathsf E_Bc
 \le e^{-8\pi B+o(B)}\|c\|_2^2.}
 \tag{4}
$$

All error terms in (4) are independent of \(c\). The existing all-spin Padé compensator controls its complete source projection onto this whole \(d_B\)-dimensional span at root-energy rate

$$
 \rho_*=7.53921761558\ldots
 <4\pi\sqrt{9/25}=7.53982236861\ldots .
 \tag{5}
$$

The radial excitation count in (1) is growing, but is still much smaller than the radial scale relevant to fixed changes of the macroscopic window parameter. The theorem does not control the full inverse complement.

The [entry](../ENTRY.md) was read in full. This note uses the actual null closure in [angular-null-window.md](angular-null-window.md), the uniform Bessel lemma and integer-row sampling theorem in [growing-angular-gram.md](growing-angular-gram.md), and the complete-source projection argument in [growing-angular-source.md](growing-angular-source.md). The new step is a uniform comparison of the radial Gram with a polynomial Gram after exact creator normal ordering.

## Operator and origin condition

Write

$$
 E=\frac{p_L^2+p_R^2}{2},\qquad
 J=\frac{p_L^2-p_R^2}{2},\qquad
 \mathsf a^\dagger=p-\mathfrak c\nabla_p,\qquad
 \mathfrak c=\frac1{2\pi},
 \qquad
 H_\ell(p)=\operatorname{Re}(p_L+ip_R)^\ell.
 \tag{6}
$$

The radial creator is

$$
 \mathsf C=\mathsf a^\dagger\cdot\mathsf a^\dagger.
 \tag{7}
$$

All creator components commute. Under Fourier transformation,
\(\mathsf a^\dagger\) acquires the factor \(-i\), so
\(H_{4m}(\mathsf a^\dagger)\mathsf C^{2n}\) commutes with Fourier transformation. Thus it preserves Fourier oddness.

Define

$$
 D=M+N+2,\qquad
 \nu=8D+32,\qquad
 \Lambda=4\pi B,\qquad
 R_*=10^4(D+1)^2,
 \tag{8}
$$

and use the exact radial seed and transform

$$
 \begin{aligned}
 f_{\nu,B}(E)
 &=\mathbf1_{E\le B}(1-E/B)^{\nu/2}
          I_\nu(\Lambda\sqrt{1-E/B}),\\
 T_{\nu,B}&=\mathcal Hf_{\nu,B},\qquad
 d_\nu=I_\nu(\Lambda)-I_{\nu+1}(\Lambda),\\
 v_\nu&=(f_{\nu,B}-T_{\nu,B})/d_\nu.
 \end{aligned}
 \tag{9}
$$

The fixed \(B\) is suppressed in \(v_\nu\). It is Fourier odd and satisfies \(v_\nu(0)=1\) exactly.

For \(1\le m\le M\), \(0\le n\le N\), set

$$
 V_{m,n}=
 \frac{H_{4m}(\mathsf a^\dagger)\mathsf C^{2n}v_\nu}
 {2^{4m}(2R_*)^{2m}(8R_*)^{2n}}.
 \tag{10}
$$

The harmonic factor makes its value at the origin zero.

For angular order zero, define

$$
 B_k=(8R_*)^{-k}\mathsf C^k v_\nu,\qquad
 V_{0,n}=B_{2n}-B_{2n}(0)v_\nu,
 \qquad 1\le n\le N+1.
 \tag{11}
$$

The subtraction in (11) is exact and is required because \(v_\nu(0)=1\). The resulting functions are Fourier odd and vanish at the origin.

All vectors are separately even in \(p_L,p_R\), symmetric in the spin, and vanish sufficiently rapidly at the scalar origin to define Hilbert traces. For (11), the scalar trace is \(O(E)\). For (10), it is \(O(E^{2m})\). The full scalar rank contribution of \(R\) is retained in the quadratic form.

The maximal creator differential order is at most \(4D\). Since the compact seed vanishes to order \(\nu\) at \(E=B\), at least \(4D+31\) continuous derivatives remain. The smooth approximation argument of the accepted null closure therefore applies at each finite \(B\). With the reference measures

$$
 d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}},\qquad
 d\omega_0(E)=\frac{dE}{E},
 \tag{12}
$$

every vector satisfies

$$
 \boxed{(I+R)V_{m,n}=0.}
 \tag{13}
$$

This is the full completed-kernel identity. The origin correction is made before applying it.

## Exact radial normal ordering

Let

$$
 A=1-\mathfrak c\,\partial_E,\qquad
 a_s(E)=2^{-s}A^s v_\nu(E).
 \tag{14}
$$

For a radial function \(h(E)\),

$$
 H_\ell(\mathsf a^\dagger)h(E)=H_\ell(p)A^\ell h(E).
 \tag{15}
$$

The radial action of \(\mathsf C\) on a harmonic of degree \(\ell\) is

$$
 \mathsf C[H_\ell(p)h(E)]
 =H_\ell(p)\mathcal C_\ell h(E),
 \qquad
 \mathcal C_\ell=2EA^2-2\mathfrak c(\ell+1)A.
 \tag{16}
$$

For instance, this follows from
\(\Delta[H_\ell h]=H_\ell[2Eh''+2(\ell+1)h']\)
and \(p\cdot\nabla[H_\ell h]=H_\ell[\ell h+2Eh']\).

The commutator \([A,E]=-\mathfrak c\) proves by induction the exact normal-order formula

$$
 \mathcal C_\ell^k
 =\sum_{j=0}^k
 (-2\mathfrak c)^{k-j}2^j
 \frac{k!}{j!}\binom{k+\ell}{k-j}
 E^j A^{k+j}.
 \tag{17}
$$

It is useful to put \(z=E/R_*\) and \(t=4\pi E\). Applying (17) to \(a_\ell\) gives

$$
 \boxed{\displaystyle
 (8R_*)^{-k}\mathcal C_\ell^k a_\ell
 =z^k\sum_{r=0}^k
 (-1)^r(k)_r\binom{k+\ell}{r}
 t^{-r}a_{\ell+2k-r}.}
 \tag{18}
$$

Here \((k)_r=k!/(k-r)!\). The apparent singularity at \(E=0\) is removable because the \(r\)-th term includes \(E^{k-r}\).

The absolute sum of the coefficients after the factor \(z^k\) is bounded by

$$
 \sum_{r=0}^k(k)_r\binom{k+\ell}{r}t^{-r}
 \le \exp\!\left(\frac{k(k+\ell)}t\right).
 \tag{19}
$$

Thus the radial operation is expressed entirely through the already controlled \(a_s\). No asymptotic remainder is differentiated.

## Uniform radial profile comparison

The uniform Bessel estimate from [growing-angular-gram.md](growing-angular-gram.md) is

$$
 a_s(E)=e^{-2\pi E}
 \left[s+1-4\pi E+
 O\!\left(\frac{(\nu+s+E+1)^3}{B}\right)\right],
 \tag{20}
$$

provided \((\nu+s+E+1)^2/B\) is sufficiently small. Its constant is independent of all growing orders.

On the shell

$$
 R_*\le E\le2R_*,
 \tag{21}
$$

all indices in (18) obey \(s\le4D\), and the smallness condition follows from
\(D^4/B=B^{4\eta-1+o(1)}\to0\).

The main Gaussian polynomial in (20) is
\(e^{-2\pi E}L_1^\ell(4\pi E)\) when \(s=\ell\).
Its radial creation law is exactly

$$
 \mathcal C_\ell^k
 [e^{-2\pi E}L_1^\ell(t)]
 =(-4\mathfrak c)^k(k+1)!\,
 e^{-2\pi E}L_{k+1}^\ell(t).
 \tag{22}
$$

The leading coefficient of \(L_d^\ell\) is \((-1)^d/d!\). Its finite series therefore gives

$$
 (-1)^dd!\,t^{-d}L_d^\ell(t)
 =\sum_{r=0}^d
 (-1)^r(d)_r\binom{d+\ell}{r}t^{-r}.
 \tag{23}
$$

Equations (18)–(23), with \(k\le2N+2\) and \(\ell\le4M\), imply the uniform normalized comparison

$$
 \frac{(8R_*)^{-k}\mathcal C_\ell^k a_\ell(E)}
 {-4\pi E e^{-2\pi E}}
 =z^k+\varepsilon_{\ell,k,B}(z),
 \tag{24}
$$

where

$$
 \sup_{1\le z\le2}|\varepsilon_{\ell,k,B}(z)|
 \le C2^k
 \left[\frac{N+1}{M}+\frac{D^4}{B}\right].
 \tag{25}
$$

For clarity, the polynomial error follows by bounding the nonleading part of (23) by
\(\exp[(k+1)(k+1+\ell)/t]-1=O((N+1)/M)\).
The Bessel error in (20) is \(e^{-2\pi E}O(R_*^3/B)\); after division by \(4\pi E e^{-2\pi E}\) and use of (19), its contribution is \(O(2^kR_*^2/B)\). These are precisely the two terms in (25).

The angular-zero subtraction also has a uniform bound. Evaluating (18) at \(E=0\) leaves only the \(r=k\) term, so

$$
 B_k(0)=\frac{(-1)^kk!}{(4\pi R_*)^k}a_k(0),
 \qquad
 a_k(0)=k+1+O\!\left(\frac{(\nu+k+1)^3}{B}\right).
 \tag{26}
$$

For even \(2\le k\le2N+2\), this yields
\(|B_k(0)|\le CR_*^{-2}\) for sufficiently large \(B\).
On the shell, \(v_\nu/[-4\pi E e^{-2\pi E}]\) is bounded by (20).
Consequently the same comparison for the corrected angular-zero modes adds only \(O(R_*^{-2})\).

Define radial profiles \(b_{m,n,B}(z)\) by

$$
 \begin{aligned}
 V_{m,n}(E,J)
 &=-4\pi E e^{-2\pi E}
 z^{2m}b_{m,n,B}(z)\cos(4m\theta_J),
 &&m\ge1,\ 0\le n\le N,\\
 V_{0,n}(E,J)
 &=-4\pi E e^{-2\pi E}b_{0,n,B}(z),
 &&1\le n\le N+1,
 \end{aligned}
 \tag{27}
$$

where \(J/E=\cos(2\theta_J)\). Then

$$
 \begin{aligned}
 b_{m,n,B}(z)&=z^{2n}+e_{m,n,B}(z),\\
 \sup_{m,n,z}|e_{m,n,B}(z)|
 &\le\delta_B:=
 C4^{N+1}
 \left[\frac{N+1}{M}+\frac{D^4}{B}+R_*^{-2}\right]\\
 &=B^{-\delta+o(1)},
 \qquad
 \delta=\min\{\eta,1-4\eta\}>0.
 \end{aligned}
 \tag{28}
$$

The final equality means an upper bound with that exponent. It uses \(N=o(\log B)\), and is uniform over the whole family.

## Radial Gram comparison

For either index set \(0\le n\le N\) or \(1\le n\le N+1\), the monomial Gram satisfies

$$
 \int_1^2\left|\sum_n c_nz^{2n}\right|^2dz
 \ge e^{-C(N+1)}\sum_n|c_n|^2.
 \tag{29}
$$

An elementary coefficient proof makes the loss explicit. Let \(P\) have degree \(d\le2N+2\), and expand it in shifted Legendre polynomials \(P_j(2z-3)\). Their coefficient \(\ell^1\) norms are at most \(11^j\), by the three-term recurrence; their squared \(L^2([1,2])\) norms are \(1/(2j+1)\). Cauchy–Schwarz therefore gives

$$
 \|\operatorname{coeff}P\|_2
 \le C(d+1)11^d\|P\|_{L^2([1,2])}.
 \tag{30}
$$

For a polynomial supported on the selected even powers, its coefficient norm is the Euclidean norm of the \(c_n\). This proves (29).

The perturbation from the exact profiles has operator norm at most
\(\sqrt{N+1}\,\delta_B\). Since (28) is polynomially small in \(B\), whereas \(e^{-C N}=B^{-o(1)}\), it is smaller than half the square root of the lower bound in (29) for sufficiently large \(B\). Thus, uniformly in every angular block,

$$
 \boxed{\displaystyle
 \int_1^2\left|\sum_n c_nb_{m,n,B}(z)\right|^2dz
 \ge e^{-C'(N+1)}\sum_n|c_n|^2.}
 \tag{31}
$$

This comparison handles the small Gram eigenvalues. Pointwise convergence of individual radial profiles alone would not prove (31).

## Actual integer-row Hilbert Gram

For noninteger \(E\), the physical angular nodes are

$$
 \theta_J=\tfrac12\arccos(J/E),\qquad |J|<E,\quad J\in\mathbb Z.
 \tag{32}
$$

The actual sampling theorem in [growing-angular-gram.md](growing-angular-gram.md) also holds with a constant angular term:

$$
 \sum_{|J|<E}
 \frac{\left|b_0+\sum_{m=1}^M b_m\cos(4m\theta_J)\right|^2}
 {\sqrt{E^2-J^2}}
 \ge c\sum_{m=0}^M|b_m|^2
 \quad(E\ge64\pi^2M^2).
 \tag{33}
$$

Indeed, the same Voronoi-cell estimate applies; the constant term has zero derivative and positive \(L^2\) norm. No continuous-spin measure replaces the sum in (33).

The shell (21) satisfies the sampling condition and lies in \(E<B\), hence in \(\Omega_B\), for sufficiently large \(B\). Apply (33) to the exact expansion (27). Since \(z^{2m}\ge1\), then integrate over the shell and use (31). For every coefficient array,

$$
 \begin{aligned}
 \left\|\sum_{m,n}c_{m,n}F_{m,n}\right\|^2
 &\ge
 cR_*^3e^{-8\pi R_*}
 e^{-C(N+1)}\sum_{m,n}|c_{m,n}|^2\\
 &\ge e^{-C'D^2}\|c\|_2^2.
 \end{aligned}
 \tag{34}
$$

The scalar origin and each spin opening remain part of the actual Hilbert space. The shell proof does not alter them; it simply obtains a lower bound from an interior region. Equation (34) proves independence of all \((M+1)(N+1)\) vectors.

## Exterior and energy Gram

Let \(W_{m,n}=\mathbf1_{\Omega_B^c}V_{m,n}\). Since the exterior has \(E\ge B\), the compact terms in every \(a_s\) vanish there. The exact identity (18) bounds a mixed exterior trace by

$$
 (E/R_*)^{2m+k}
 \exp\!\left[\frac{k(k+4m)}{4\pi E}\right]
 \max_{s\le4m+2k}|a_s(E)|.
 \tag{35}
$$

The exponential factor is uniformly bounded on \(E\ge B\). The order margin
\(\nu-(4m+2k)\ge4D+32\) leaves ample decay after the displayed powers of \(E\).
The same exact Bessel quotient bounds and all-spin annular measure estimate used in the previous angular theorem therefore give

$$
 \begin{aligned}
 \int(1+E)^2|W_{m,n}|\,d\omega
 &\le e^{-4\pi B+CD\log(2+B)},\\
 \|W_{m,n}\|^2
 &\le e^{-8\pi B+CD\log(2+B)}.
 \end{aligned}
 \tag{36}
$$

The angular-zero subtraction adds \(B_{2n}(0)\) times the exterior of \(v_\nu\); (26) bounds this by the same estimate.

The full kernel estimate
\(|R_{J,J'}(E,E')|\le C\log(2+E')\sqrt{EE'}\)
makes all exterior quadratic pairings absolutely convergent. Exact nullity (13), symmetry, and positive-band truncation imply

$$
 Q_{\Omega_B}\!\left(\sum_\alpha c_\alpha F_\alpha\right)
 =Q\!\left(\sum_\alpha c_\alpha W_\alpha\right)
 \le e^{-8\pi B+CD\log(2+B)}
 d_B\|c\|_2^2.
 \tag{37}
$$

Both \(D\log B\) and \(\log d_B\) are \(o(B)\).

For the lower bound, combine the sharp actual shaped inverse estimate
\(\|P_{\Omega_B}^{-1}\|\le e^{8\pi B+o(B)}\)
with (34):

$$
 Q_{\Omega_B}\!\left(\sum_\alpha c_\alpha F_\alpha\right)
 \ge
 \frac{\|\sum_\alpha c_\alpha F_\alpha\|^2}
 {\|P_{\Omega_B}^{-1}\|}
 \ge e^{-8\pi B-o(B)-CD^2}\|c\|_2^2.
 \tag{38}
$$

Since \(D^2=o(B)\), equations (37)–(38) prove (4). They also give the uniform full dual-tail estimate

$$
 q_\alpha:=-RF_\alpha=V_\alpha+RW_\alpha,\qquad
 |(RW_\alpha)_J(E)|
 \le\sqrt E\,e^{-4\pi B+CD\log(2+B)}
 \tag{39}
$$

on every fixed-multiple input band \(E\le C_1B\).

## Complete source projection

The profiles have a concrete coefficient budget in the same two-Bessel module as the unchanged compensator. Put \(t=E/B-1\), and use the exact recurrence

$$
 T_{j+1}=t^{-1}
 \left[\frac{2(j+1)}{\Lambda}T_j-T_{j-1}\right],
 \qquad
 f_j=(-t)^jT_{j-1}\quad(E<B).
 \tag{40}
$$

All indices generated by (18) lie between \(32\) and \(12D+32\). A common pole order \(r=12D\) clears their denominators. The compact factor adds at most \(\nu=8D+32\), and the harmonic and radial energy polynomials add at most \(2D\). In the notation of [angular-module-transport.md](angular-module-transport.md), every profile consequently has

$$
 \boxed{r=12D,\qquad d_*\le22D+32,\qquad
 \|\mathsf T_{\alpha,J}\|_{\mathrm{coeff},1}
 \le e^{CD\log(2+B)}.}
 \tag{41}
$$

The coefficient bound follows directly from the recurrence and the finite normal-order formula. The origin subtraction (26) has a smaller coefficient budget. It is uniform for all used source rows.

For \(B=\beta a\), \(\beta=9/25\), these quantities fit the unchanged budget \(K=\lfloor10^{-4}a\rfloor\):
\(r\le K\), \(d_*-r\le K+33\) eventually. The exact Padé residual identity thus holds for every profile. The complete-source estimate in [growing-angular-source.md](growing-angular-source.md) uses only this degree bound, subexponential coefficient size, the dual-tail bound (39), and the fixed low-source estimate. It gives uniformly

$$
 |\langle F_\alpha,h^{\mathrm B}_a\rangle|
 \le
 \exp[(\rho_*-4\pi\beta+o(1))a],
 \qquad
 h^{\mathrm B}_a=(R\nu^{\mathrm B}_a)_{\Omega_{\beta a}}.
 \tag{42}
$$

Here \(\nu^{\mathrm B}\) is the complete source of the same compensator, including the full signed MWK clearing measure and the prescribed scalar atom.

Let \(\mathsf I_\alpha=\langle F_\alpha,h^{\mathrm B}_a\rangle\). The exact inverse-energy norm of its projection onto this span is

$$
 \sup_{c\ne0}
 \frac{|\sum_\alpha\overline c_\alpha\mathsf I_\alpha|}
 {\sqrt{c^*\mathsf E_Bc}}
 =\sqrt{\mathsf I^*\mathsf E_B^{-1}\mathsf I}.
 \tag{43}
$$

Using the uniform Gram lower bound (4), the dimension \(d_B=e^{o(a)}\), and (42), one obtains

$$
 \boxed{\displaystyle
 \limsup_{a\to\infty}\frac1a
 \log\sqrt{\mathsf I^*\mathsf E_B^{-1}\mathsf I}
 \le\rho_*
 <4\pi\sqrt\beta.}
 \tag{44}
$$

The construction now controls several radial profiles in every angular block, including the purely radial block, with the actual completed kernel and actual integer-spin Gram.

It still does not give a uniform bound on the full inverse complement, angular orders proportional to \(B\), or a fixed macroscopic interval of radial window parameters. The [threshold-source reduction](threshold-source-reduction.md) already makes the anchor conditional on a strict full inverse-only estimate for this compensator; no separate anchor obstruction is asserted here.
