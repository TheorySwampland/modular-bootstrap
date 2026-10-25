# Finite representation of the physical initializer

The complete parity-even kernel, full MWK source, and fixed-support threshold anchor have a common separable representation. At $a=17/5$, the resulting interval certificate proves that the actual same-atom compact minimum initializer has a positive scalar boundary trace and negative spin-$\pm1$ boundary traces. Scalar and mixed rows use explicit Ramanujan coefficients; the nonzero-spin block retains every even Niebur order, the scalar rank term is included, and the full polar vacuum source is enclosed. The finite-charge result and its limits are recorded after the derivation.

The [entry](../ENTRY.md) was read in full. The canonical kernel and its scalar rank correction are fixed by [Section 3](../input/paper/sections/03-local-repair.tex); the four vacuum columns are fixed by [Appendix D](../input/paper/appendices/D-global-estimates.tex). The nonzero-spin expansion is [complete Niebur kernel](full-kernel-niebur-expansion.md), and the exact compact anchor is [intrinsic initialization](intrinsic-initialization.md). These new deductions await independent review.

## Convention

Fix

$$
a=\frac{17}{5},\qquad B=D=\frac{51}{100},\qquad
C=\frac{153}{125},\qquad \nu=\delta_{(D,0)}.
\tag{PFK-1}
$$

Use one common density on the rows $+j$ and $-j$. The corresponding Hilbert measure and threshold coefficient are

$$
d\mu_0=\frac{dE}{E},\qquad
d\mu_j=2\frac{dE}{\sqrt{E^2-j^2}}\quad(j>0),\qquad
c_0=-1,\quad c_j=2d(j).
\tag{PFK-2}
$$

Only $j=0,1,2$ occur in $I_C=\Omega_C$; $I_B$ contains only $j=0,1$. A nonzero row in $I_T$ has the coordinate range

$$
E=j\cosh u,\qquad 0\le u\le L_j(T),\qquad
L_j(T)=\max\!\left\{0,\log\frac{2T}{j}\right\}.
\tag{PFK-3}
$$

Rows with $j\ge2T$ have zero measure. With (PFK-2), the symmetric nonzero-spin kernel is one half of the combined signed-row kernel in the Niebur note. Using that combined kernel without this factor would count both input signs twice.

## Scalar and mixed coefficient

For $k\ge1$, define

$$
\begin{aligned}
C_k&=\frac{(-1)^k(16\pi^2)^k\zeta(2k)}{(2k)!\zeta(2k+1)},\\
L_{j,k}&=\frac{2(-1)^k(8\pi^2j)^k\sigma_{-2k}(j)}{(2k)!\zeta(2k+1)}.
\end{aligned}
\tag{PFK-4}
$$

Then the exact, locally normally convergent expansions are

$$
\begin{aligned}
Q_{0,0}(E,E')&=\sum_{k\ge1}C_k E^kE'^k,\\
Q_{j,0}(E,E')&=\sum_{k\ge1}L_{j,k}T_k(E/j)E'^k,\\
Q_{0,j}(E,E')&=\sum_{k\ge1}L_{j,k}E^kT_k(E'/j),\\
R_{0,0}(E,E')&=Q_{0,0}(E,E')+12\sqrt E\sqrt{E'}.
\end{aligned}
\tag{PFK-5}
$$

The last line is used only for physical scalar arguments. The other blocks of $R$ agree with $Q$.

For the scalar block, the canonical product-to-sum formula gives

$$
Q_{0,0}(E,E')
=\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\!\left(\frac{4\pi\sqrt{EE'}}m\right)-1\right].
$$

Expanding the cosine and using $\sum_m\varphi(m)m^{-2k-1}=\zeta(2k)/\zeta(2k+1)$ proves the first line of (PFK-5). For the mixed block, write $E=j\cosh u$. The sum and difference of the two cosine arguments are $(2\pi/m)\sqrt{2jE'}e^{\pm u/2}$. Their even power series give $T_k(E/j)=\cosh(ku)$, and

$$
\sum_{m\ge1}\frac{S(j,0;m)}{m^{2k+1}}
=\frac{\sigma_{-2k}(j)}{\zeta(2k+1)}.
$$

This proves the mixed coefficient, including its factor $2$. Symmetry gives the third line of (PFK-5). The displayed power series also continue these $Q$ columns to negative scalar input energies without a square-root branch choice.

## Common finite basis

Let $a_k^+(n)$ denote the even Niebur coefficient from the complete-kernel note, including odd values of the order $k$, and put

$$
A_k(i,j)=\sum_{d\mid\gcd(i,j)}a_k^+(ij/d^2).
\tag{PFK-6}
$$

The symmetric even kernel on positive rows is

$$
\mathcal R_{ij}(E,E')
=A_0(i,j)+2\sum_{k\ge1}(-1)^kA_k(i,j)T_k(E/i)T_k(E'/j).
\tag{PFK-7}
$$

Here $\mathcal R_{ij}=(R_{i,j}+R_{i,-j})/2$, while $\mathcal R_{0j}=R_{0j}$ and $\mathcal R_{j0}=R_{j0}$. At the current cutoffs only $a_k^+(1),a_k^+(2),a_k^+(4)$ are needed, with $A_k(2,2)=a_k^+(4)+a_k^+(1)$.

Truncate every series after order $K$. Define the global feature vector $\Phi$ on all three rows in $I_C$ by the row-supported functions

$$
\Phi_{0,*}=\sqrt E,\qquad
\Phi_{0,k}=E^k\ (1\le k\le K),\qquad
\Phi_{j,k}=T_k(E/j)\ (j=1,2,\ 0\le k\le K).
\tag{PFK-8}
$$

Then

$$
\mathcal R_K(x,y)=\Phi(x)^{\mathsf T}M\Phi(y)
\tag{PFK-9}
$$

with real symmetric $M$. Its nonzero entries are the scalar rank coefficient $M_{0*,0*}=12$, scalar coefficients $M_{0k,0k}=C_k$, mixed coefficients $M_{0k,jk}=M_{jk,0k}=L_{j,k}$, and positive-row coefficients $M_{i0,j0}=A_0(i,j)$ and $M_{ik,jk}=2(-1)^kA_k(i,j)$ for $k\ge1$. All different-order entries vanish.

For $T=B,C$, set

$$
G_T=\int_{I_T}\Phi\Phi^{\mathsf T}d\mu,
\qquad q_T=\int_{I_T}\Phi c\,d\mu.
\tag{PFK-10}
$$

These are finite ordinary integrals, although $c$ itself is not a scalar Hilbert vector. Scalar entries are

$$
\begin{gathered}
(G_T)_{0k,0\ell}=\frac{T^{k+\ell}}{k+\ell},\quad
(G_T)_{0*,0k}=\frac{T^{k+1/2}}{k+1/2},\quad
(G_T)_{0*,0*}=T,\\
(q_T)_{0k}=-\frac{T^k}{k},\qquad(q_T)_{0*}=-2\sqrt T.
\end{gathered}
\tag{PFK-11}
$$

With $S_0(L)=L$ and $S_m(L)=\sinh(mL)/m$ for $m>0$, the positive-row entries are

$$
(G_T)_{jk,j\ell}=S_{k+\ell}(L_j(T))+S_{|k-\ell|}(L_j(T)),
\qquad(q_T)_{jk}=2c_jS_k(L_j(T)).
\tag{PFK-12}
$$

Entries joining different rows vanish. The entire $j=2$ block of $G_B$ and $q_B$ is zero. Keeping that block in the global feature vector is useful for exterior evaluation; a coercivity test at $B$ must restrict to the active feature space.

On an independent active basis, if $G_T=LL^{\mathsf T}$ is a Cholesky factorization, the compressed operator has finite matrix $I+L^{\mathsf T}ML$ in an orthonormal basis and equals the identity on the orthogonal complement. A certified lower eigenvalue bound for this matrix, capped above by $1$, therefore certifies $\widehat P_T\ge\mu_T I$.

For stable assembly near a row birth, the raw $T_k$ basis can be replaced exactly. Put $\Delta_j(T)=T+j^2/(4T)-j$ and $w=(E-j)/\Delta_j(T)$. For $n\ge1$,

$$
T_n\!\left(1+\frac{\Delta_j(T)}j w\right)
=\sum_{r=0}^n
\frac{n(n+r-1)!2^r}{(n-r)!(2r)!}
\left(\frac{\Delta_j(T)}j\right)^r w^r.
\tag{PFK-13}
$$

The $r=0$ coefficient is $1$; $T_0=1$ separately. The normalized moments have the positive-integral representation

$$
\int_{I_T\cap\{j\}}w^m d\mu_j
=\frac{2\sqrt{\Delta_j(T)/(2j)}}{m+1/2}
{}_2F_1\!\left(\frac12,m+\frac12;m+\frac32;-\frac{\Delta_j(T)}{2j}\right).
\tag{PFK-14}
$$

Thus changing coordinates does not change the operator or its capacity. It avoids representing the very short $j=1$ row at $B=.51$ by nearly coincident raw Chebyshev functions.

## Complete forcing

The MWK continuum is the exact four-column combination

$$
\rho_a^{\rm MWK}(x)
=Q(x;{-a},0)+Q(x;2-a,0)-Q(x;1-a,1)-Q(x;1-a,-1).
\tag{PFK-15}
$$

Its threshold is $-6$. These are $Q$ columns: inserting negative scalar energies into the rank term of $R$ would change the source and introduce an irrelevant imaginary square root.

Let $h=\rho_a^{\rm MWK}+R\nu$. Its truncated version is $h_K(x)=\Phi(x)^{\mathsf T}b$, with coefficients

$$
\begin{aligned}
b_{0,*}&=12\sqrt D,\\
b_{0,k}&=C_k\bigl[(-a)^k+(2-a)^k+D^k\bigr]
-\frac{4(-1)^k(8\pi^2)^kT_k(1-a)}{(2k)!\zeta(2k+1)},\\
b_{j,0}&=-2a_0^+(j),\\
b_{j,k}&=L_{j,k}\bigl[(-a)^k+(2-a)^k+D^k\bigr]
-4(-1)^ka_k^+(j)T_k(1-a),\qquad j=1,2.
\end{aligned}
\tag{PFK-16}
$$

The protected atom remains separate from the density. Since $a>2$, one may use $T_k(1-a)=(-1)^kT_k(a-1)$ and $(-a)^k+(2-a)^k=(-1)^k[a^k+(a-2)^k]$ to evaluate the vacuum contributions with real quantities.

## Capacity and boundary value

For the finite operator define

$$
z_T=(I+MG_T)^{-1}Mq_T,\qquad
\zeta_{T,K}(x)=c(x)-\Phi(x)^{\mathsf T}z_T.
\tag{PFK-17}
$$

The exact finite-model capacity is

$$
\boxed{\Gamma_K=H_{B,C}+q_B^{\mathsf T}z_B-q_C^{\mathsf T}z_C,}
\qquad
H_{B,C}=\int_{I_C\setminus I_B}c^2d\mu
=9\log(C/B)+32\log C.
\tag{PFK-18}
$$

The compact anchor has density

$$
\theta_K(x)=
\frac{\mathbf1_{I_C}(x)\zeta_{C,K}(x)-\mathbf1_{I_B}(x)\zeta_{B,K}(x)}{\Gamma_K}.
\tag{PFK-19}
$$

The scalar constants cancel on $I_B$ before integration. Thus (PFK-18) never subtracts two divergent integrals of $c^2$ at zero. The signs agree with the actual identity $\theta_{B,C}=(\eta_C-\eta_B)/(\mathfrak c_B-\mathfrak c_C)$.

Indeed, $(I+\mathcal R_T)\zeta_{T,K}=c$ in the ordinary sense, and the difference in the numerator of (PFK-19) has zero complete response on $I_B$ and response $\zeta_{B,K}$ on $I_C\setminus I_B$. Its threshold is (PFK-18), and its energy equals that threshold. If the finite compressed operator is positive, this is its minimum-energy compact anchor.

The finite clearing solution and threshold multiplier are

$$
u=(I+MG_B)^{-1}b,\qquad
q_K^0=-\mathbf1_{I_B}\Phi^{\mathsf T}u,\qquad
\tau_K=7+q_B^{\mathsf T}u.
\tag{PFK-20}
$$

The constant $7$ is $6-c_0$, because the protected atom has unit weight and threshold $c_0=-1$. Although $q_K^0$ is supported in $I_B$, the vector $u$ uses the global $I_C$ basis. In particular its $j=2$ component is the analytic exterior continuation of $h_K-\mathcal R_{K,\cdot B}P_{B,K}^{-1}h_K$; it is not an additional density on the absent $j=2$ row of $I_B$.

The finite norms needed below are $\|\widehat u_B\|^2=u^{\mathsf T}G_Bu$ and $\|\widehat v_T\|^2=z_T^{\mathsf T}G_Tz_T$. The ordinary quadratic quantity $t(\widehat a_T)$ is $q_T^{\mathsf T}Mq_T$.

On the annulus, including exterior boundary traces,

$$
\boxed{r_K(x)=\Phi(x)^{\mathsf T}u
+\frac{\tau_K}{\Gamma_K}\bigl[c(x)-\Phi(x)^{\mathsf T}z_B\bigr].}
\tag{PFK-21}
$$

The two active boundary evaluations are $(E,j)=(B,0)$ and $(B+1/(4B),1)$. Equation (PFK-21) includes the direct anchor density. It describes the truncated model until the following error bounds have been supplied.

## Factorial remainder

Set $r=2K+2$. For $z\ge0$, define

$$
\mathcal H_r(z)=\frac{z^r}{r!}\left(1-\frac{z^2}{(r+1)(r+2)}\right)^{-1},
\qquad
\mathcal I_r(z)=I_r(z)\left(1-\frac{z^2}{4(r+1)(r+2)}\right)^{-1},
\tag{PFK-22}
$$

whenever the respective denominator is positive. These bound $\sum_{k>K}z^{2k}/(2k)!$ and $\sum_{k>K}I_{2k}(z)$. Their bounds follow term by term from the corresponding factorial ratios.

For scalar energies $|E|\le U$, $|E'|\le V$, (PFK-5) gives

$$
|Q_{00}-Q_{00,K}|
\le\zeta(r)\mathcal H_r(4\pi\sqrt{UV})
\left(\frac{|E|}{U}\frac{|E'|}{V}\right)^{K+1}.
\tag{PFK-23}
$$

For output on the positive-spin row $j$ of $I_U$, and scalar input $|E'|\le V$,

$$
|Q_{j0}-Q_{j0,K}|
\le2\sigma_{-r}(j)\mathcal H_r(4\pi\sqrt{UV})
\left(\frac{|E'|}{V}\right)^{K+1}.
\tag{PFK-24}
$$

Here $|T_k(E/j)|\le(2U/j)^k$, $\sigma_{-2k}(j)\le\sigma_{-r}(j)$, and $\zeta(2k+1)\ge1$ were used. The transposed bound retains the corresponding scalar-output factor. These factors are essential for integration against $dE/E$.

For a real spin-$J$ input with $|E'|\ge J$, define

$$
V_{\rm eff}(E',J)=\frac{|E'|+\sqrt{E'^2-J^2}}2.
\tag{PFK-25}
$$

For $|E'|\le J$ one can instead take $V_{\rm eff}=J/2$. Then $|T_k(E'/J)|\le(2V_{\rm eff}/J)^k$, so (PFK-24) transposed applies to polar mixed columns as well. The symmetric positive-row remainder is

$$
|\mathcal R_{ij}-\mathcal R_{ij,K}|
\le4\zeta(r)\sum_{d\mid\gcd(i,j)}
\mathcal I_r(8\pi\sqrt{UV}/d),
\tag{PFK-26}
$$

for physical output cutoff $U$ and physical or effective input cutoff $V$. The combined pair of input signs has twice this bound. This is the complete Niebur-kernel remainder, including every arithmetic denominator.

If the even coefficients have certified errors $\epsilon_k(n)$, add to (PFK-26)

$$
\delta A_0(i,j)+2\sum_{k=1}^K
\cosh(kL_i(U))\cosh(kL_j(V))\delta A_k(i,j),
\qquad
\delta A_k(i,j)=\sum_{d\mid\gcd(i,j)}\epsilon_k(ij/d^2),
\tag{PFK-27}
$$

with the hyperbolic input parameter replaced by $\operatorname{arcosh}(|E'|/J)$ for a polar column. No odd Dirichlet coefficient substitutes for an even coefficient in this formula.

For the full forcing, put

$$
V_p=\frac{a-1+\sqrt{(a-1)^2-1}}2,
\qquad \mathcal V=\{a,a-2,D\}.
\tag{PFK-28}
$$

On $I_C$, pure truncation errors in (PFK-16) obey

$$
\begin{aligned}
|h_0-h_{0,K}|&\le e_{h,0}(E/C)^{K+1},\\
e_{h,0}&=\zeta(r)\sum_{V\in\mathcal V}\mathcal H_r(4\pi\sqrt{CV})
+4\mathcal H_r(4\pi\sqrt{CV_p}),\\
|h_j-h_{j,K}|&\le e_{h,j},\\
e_{h,j}&=2\sigma_{-r}(j)\sum_{V\in\mathcal V}\mathcal H_r(4\pi\sqrt{CV})
+8\zeta(r)\mathcal I_r(8\pi\sqrt{CV_p}),\qquad j=1,2.
\end{aligned}
\tag{PFK-29}
$$

The scalar rank contribution of the protected atom is exact. For coefficient-enclosure errors, add $2\epsilon_0(j)+4\sum_{k=1}^K\epsilon_k(j)\cosh(kL_j(C))\cosh(k\operatorname{arcosh}(a-1))$ to $e_{h,j}$. Finite arithmetic evaluation errors in the scalar and mixed coefficients can be included separately with their retained powers of $E$.

## Error propagation

Here is one sufficient certificate, keeping the threshold functional away from an invalid scalar Hilbert pairing. A hat denotes a completely specified finite model, including its chosen coefficient values. Suppose an entrywise nonnegative symmetric matrix $e_{ij}$ and functions $w_i$ satisfy

$$
|\mathcal R(x,y)-\widehat{\mathcal R}(x,y)|
\le e_{ij}w_i(x)w_j(y),\qquad
|h(x)-\widehat h(x)|\le e_{h,i}w_i(x)
\tag{PFK-30}
$$

on row $i$ and row $j$ of $I_C$. For the truncation and even-coefficient errors above, take $w_0(E)=(E/C)^{K+1}$ and $w_1=w_2=1$. Additional finite evaluation errors with lower scalar powers can be handled by a sum of such envelopes, or by a common weaker integrable weight.

For $T=B,C$ set

$$
s_i(T)=\int_{I_T\cap\{i\}}w_i^2d\mu,
\qquad \ell_i(T)=\int_{I_T\cap\{i\}}|c_i|w_i d\mu,
\qquad A_i(T)=\sum_j e_{ij}\ell_j(T).
\tag{PFK-31}
$$

For the stated weights, $s_0(T)=(T/C)^{2K+2}/(2K+2)$, $\ell_0(T)=(T/C)^{K+1}/(K+1)$, $s_j(T)=2L_j(T)$, and $\ell_j(T)=|c_j|s_j(T)$. Define

$$
\begin{aligned}
\delta_T^2&=\sum_{i,j}e_{ij}^2s_i(T)s_j(T),\\
\epsilon_{a,T}^2&=\sum_i A_i(T)^2s_i(T),\qquad
\epsilon_{ta,T}=\sum_i\ell_i(T)A_i(T),\\
\epsilon_{h,T}^2&=\sum_i e_{h,i}^2s_i(T),\qquad
\epsilon_{th,T}=\sum_i e_{h,i}\ell_i(T).
\end{aligned}
\tag{PFK-32}
$$

Then $\delta_T$ bounds the compressed operator error, by its Hilbert--Schmidt norm. Let $a_T=\mathcal R_{TT}c$, an ordinary convergent integral which is a Hilbert vector. The quantities $\epsilon_{a,T}$ and $\epsilon_{ta,T}$ bound $\|a_T-\widehat a_T\|$ and $|t(a_T-\widehat a_T)|$ respectively; the corresponding source bounds have the same interpretation.

Suppose $\widehat P_T\ge\mu_T I$ is certified on the actual active space and $\delta_T<\mu_T$. Put

$$
\widehat v_T=\widehat P_T^{-1}\widehat a_T,
\qquad
\epsilon_{v,T}=\frac{\epsilon_{a,T}+\delta_T\|\widehat v_T\|}{\mu_T-\delta_T}.
\tag{PFK-33}
$$

This bounds $\|v_T-\widehat v_T\|$ for $v_T=P_T^{-1}a_T$. Since $v_T+\mathcal R_{TT}v_T=a_T$, the ordinary threshold identity is

$$
t(v_T)=t(a_T)-\langle a_T,v_T\rangle.
\tag{PFK-34}
$$

Consequently

$$
\begin{aligned}
\epsilon_{tv,T}
&=\epsilon_{ta,T}+2\epsilon_{a,T}\|\widehat v_T\|
+\delta_T\|\widehat v_T\|^2
+\frac{(\epsilon_{a,T}+\delta_T\|\widehat v_T\|)^2}{\mu_T-\delta_T},\\
|\Gamma-\widehat\Gamma|
&\le\epsilon_\Gamma:=\epsilon_{tv,B}+\epsilon_{tv,C}.
\end{aligned}
\tag{PFK-35}
$$

This uses a posteriori quadratic error rather than multiplying the inverse error by the full source norm. In detail, write $\Delta=P_T-\widehat P_T$, $\delta a=a_T-\widehat a_T$, and $r_a=\delta a-\Delta\widehat v_T$. Then

$$
\langle a_T,P_T^{-1}a_T\rangle
-\langle\widehat a_T,\widehat P_T^{-1}\widehat a_T\rangle
=2\langle\delta a,\widehat v_T\rangle
-\langle\widehat v_T,\Delta\widehat v_T\rangle
+\langle r_a,P_T^{-1}r_a\rangle.
$$

The last term is nonnegative and at most $\|r_a\|^2/(\mu_T-\delta_T)$. Equation (PFK-34) gives (PFK-35). Here $\Gamma=H_{B,C}+t(v_B)-t(v_C)$ is the actual capacity difference. Thus a small positive computed $\widehat\Gamma$ must exceed its absolute error bound; positivity of a rounded decimal is insufficient.

For the actual clearing solution $u_B=P_B^{-1}h|_{I_B}$, let $\widehat u_B=\widehat P_B^{-1}\widehat h$ and put

$$
\begin{aligned}
\epsilon_u&=\frac{\epsilon_{h,B}+\delta_B\|\widehat u_B\|}{\mu_B-\delta_B},\\
\epsilon_\tau&=\epsilon_{th,B}
+\epsilon_{a,B}\|\widehat u_B\|+\epsilon_{h,B}\|\widehat v_B\|
+\delta_B\|\widehat u_B\|\|\widehat v_B\|\\
&\quad+
\frac{(\epsilon_{a,B}+\delta_B\|\widehat v_B\|)
(\epsilon_{h,B}+\delta_B\|\widehat u_B\|)}{\mu_B-\delta_B}.
\end{aligned}
\tag{PFK-36}
$$

The second inequality follows from $t(u_B)=t(h)-\langle a_B,u_B\rangle$. Its bilinear error identity, with $r_h=(h-\widehat h)-\Delta\widehat u_B$, is

$$
\langle a_B,P_B^{-1}h\rangle
-\langle\widehat a_B,\widehat P_B^{-1}\widehat h\rangle
=\langle\delta a,\widehat u_B\rangle
+\langle\widehat v_B,h-\widehat h\rangle
-\langle\widehat v_B,\Delta\widehat u_B\rangle
+\langle r_a,P_B^{-1}r_h\rangle.
$$

This certifies $\tau=7+t(u_B)$ without applying Hilbert Cauchy--Schwarz directly to $c$.

At an observation $x$ in row $i$ of $I_C\setminus I_B$, including its exterior boundary trace, let

$$
\begin{gathered}
\epsilon_R(x)=w_i(x)\left(\sum_j e_{ij}^2s_j(B)\right)^{1/2},\qquad
\epsilon_a(x)=w_i(x)A_i(B),\\
M_R(x)=\|\widehat{\mathcal R}(x,\cdot)\|_{L^2(I_B,d\mu)}.
\end{gathered}
\tag{PFK-37}
$$

In the finite representation, $M_R(x)^2=\Phi(x)^{\mathsf T}MG_BM\Phi(x)$.

The screened-source error and price error are bounded by

$$
\begin{aligned}
\epsilon_s(x)&=e_{h,i}w_i(x)+\epsilon_R(x)\|\widehat u_B\|
+(M_R(x)+\epsilon_R(x))\epsilon_u,\\
\epsilon_\zeta(x)&=\epsilon_a(x)+\epsilon_R(x)\|\widehat v_B\|
+(M_R(x)+\epsilon_R(x))\epsilon_{v,B}.
\end{aligned}
\tag{PFK-38}
$$

For the second line use $\zeta_B(x)=c_i-a_B(x)+\mathcal R_{xB}v_B$, where $a_B(x)=\int_{I_B}\mathcal R(x,y)c(y)d\mu(y)$. If $\widehat\Gamma>\epsilon_\Gamma$, define

$$
\widehat\lambda=\widehat\tau/\widehat\Gamma,
\qquad
\epsilon_\lambda=
\frac{\epsilon_\tau+|\widehat\lambda|\epsilon_\Gamma}{\widehat\Gamma-\epsilon_\Gamma}.
$$

The final ordinary continuum certificate is

$$
\boxed{|r_B(x)-\widehat r_B(x)|
\le\epsilon_s(x)+|\widehat\lambda|\epsilon_\zeta(x)
+\bigl(|\widehat\zeta_B(x)|+\epsilon_\zeta(x)\bigr)\epsilon_\lambda.}
\tag{PFK-39}
$$

Any finite linear-solve or arithmetic-rounding residual must also be enclosed, either in the hatted quantities or in these error budgets. The factorial kernel representation alone certifies neither $\mu_T$ nor the capacity denominator nor an actual boundary sign. The following computation supplies all of those bounds and then applies (PFK-39), retaining the protected atom and the exact threshold constraint.

## Certified finite case

The producer [physical-finite-kernel.py](physical-finite-kernel.py) consumes the 153 certified all-even coefficient balls in [physical-niebur-coefficient.json](physical-niebur-coefficient.json), whose generation and stabilization are described in [the coefficient note](physical-niebur-coefficient.md). It keeps orders $0$ through $50$ and uses 300-digit Arb arithmetic for the physical matrices, source, inverse, capacity, and error propagation. The complete record is [physical-finite-kernel.json](physical-finite-kernel.json).

The implemented basis is normalized separately on each band: $(E/T)^{1/2},(E/T)^k$ in the scalar row, and $w^k$ with (PFK-13)–(PFK-14) in a nonzero row. The finite kernel matrix is made exactly symmetric before its midpoint is selected. Its interval coefficient errors are retained separately. The scalar truncation envelope is weakened to the common integrable weight $E/T$ when assembling the error bounds; this is conservative and avoids any use of an infinite scalar reference mass.

The positive-form interval tests certify

$$
(1-10^{-10})G_T+G_T\widehat M_TG_T>0,
\qquad T=B,C,
\tag{PFK-40}
$$

with all 102 and 153 LDL pivots positive respectively. The finite operator equals the identity on the orthogonal complement of its feature range, so (PFK-40) gives $\widehat P_T\ge10^{-10}I$. The full compressed-operator error bounds are

$$
\delta_B<9.883\times10^{-50},\qquad
\delta_C<2.227\times10^{-35}.
\tag{PFK-41}
$$

Thus both actual operators retain a strictly positive certified coercivity margin. The full forcing errors satisfy $\epsilon_{h,B}<1.773\times10^{-38}$ and $\epsilon_{h,C}<2.096\times10^{-18}$. The larger outer source error comes from the scalar polar-vacuum power-series tail; no cosine denominator or continued constant has been omitted.

The ordinary capacity and threshold calculations give

$$
\begin{aligned}
\Gamma&=2.605347594156313402944977\times10^{-8}
\ \pm 5.44\times10^{-33},\\
\tau&=-3006.4165349119524198306222880609096589091
\ \pm5.55\times10^{-38}.
\end{aligned}
\tag{PFK-42}
$$

In particular, the capacity denominator is certified positive. Propagating these intervals and the complete inverse/source errors to the boundary gives

$$
\begin{aligned}
v_0(D)&=84962501.11594150518948535\ \pm6\times10^{-18}>0,\\
v_{1}(D)=v_{-1}(D)
&=-9536620.094706383698296713\ \pm8\times10^{-19}<0.
\end{aligned}
\tag{PFK-43}
$$

The evaluation points are $(D,0)$ and $(D+1/(4D),\pm1)$, with $D+1/(4D)=1.000196078431372549\ldots$. These are exterior traces of the regular continuum. The protected unit atom at $(D,0)$ remains a separate ordinary atom and is not included in the displayed scalar density. The source has exactly the prescribed threshold $t(\nu+p_Bd\omega)=6$, zero continuum on $I_B$, and the same fixed protected atom used throughout the compact family.

The strict signs also persist on some right neighborhood of $B=D$ with the atom held fixed. Indeed, $D=.51$ is separated from the spin-row births, the two inverse operators have positive margins, and $\Gamma>0$; after putting the active rows on fixed coordinate intervals, their kernels and source depend continuously on $B$. The actual traces are therefore continuous there. This verifies the mixed-sign hypothesis of [causal cutoff control](cutoff-control-sign.md) locally at this finite charge. No explicit neighborhood width or uniform large-charge interval is certified.

## Initial positive-flow cost

The same intervals, without another inverse run, determine the initial right derivative in [obstacle boundary energy flow](obstacle-boundary-energy-flow.md). Only the two negative spin-one traces contribute to the positivity-only flow, whereas full clearing also pays for the positive scalar trace:

$$
\begin{aligned}
\mathcal E_a'(D+)&=\frac{2v_1(D)^2}{D}
=356655383650029.7834470585\ \pm8\times10^{-11},\\
J_C'(D+)&=\frac{v_0(D)^2+2v_1(D)^2}{D}
=14510825179486032.75334655\ \pm3\times10^{-9},\\
\frac{\mathcal E_a'(D+)}{J_C'(D+)}
&=0.02457857352965934947682740\ \pm9\times10^{-27}.
\end{aligned}
\tag{PFK-44}
$$

Thus the actual initial positivity-only energy derivative is about $2.45786\%$ of the full-clearing derivative at this charge. The factor $2$ retains both signed spin-one rows. The compiler records this derived arithmetic under `initial_right_flux`.

This is an actual finite-charge boundary certificate and a finite-charge comparison of the two initial costs. It is not a uniform asymptotic sign theorem, a construction of a positive finite-width obstacle repair, or a determination of $\gamma_{\mathbb Z}$.
