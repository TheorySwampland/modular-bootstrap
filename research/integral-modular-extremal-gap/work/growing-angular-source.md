# Source control on a growing angular span

The unchanged all-spin rational compensator has a strict source-energy
margin on an explicitly growing angular subspace. The bound uses the
actual energy Gram, including every cancellation between its basis
vectors.

Put \(B=\beta a\), where \(\beta=9/25\), and let
\(M=M(B)\to\infty\) satisfy \(M=o(B^{1/4})\).
For the genuine angular vectors \(F_{B,1},\ldots,F_{B,M}\) of
[growing-angular-gram.md](growing-angular-gram.md), define

$$
\begin{gathered}
P_B=I+R_{\Omega_B},\qquad
h_a^{\mathrm B}=(R\nu_a^{\mathrm B})_{\Omega_B},\\
\mathsf E_B=
\bigl(\langle F_{B,j},P_BF_{B,k}\rangle\bigr)_{j,k=1}^M,
\qquad
\mathsf I_a=
\bigl(\langle F_{B,j},h_a^{\mathrm B}\rangle\bigr)_{j=1}^M .
\end{gathered}
\tag{1}
$$

Then

$$
\boxed{
\begin{aligned}
\limsup_{a\to\infty}\frac1a
\log\sqrt{\mathsf I_a^*\mathsf E_B^{-1}\mathsf I_a}
&\le R_{\mathrm P},\\
R_{\mathrm P}
&=7.53921761558\ldots
<4\pi\sqrt\beta
=7.53982236861\ldots .
\end{aligned}}
\tag{2}
$$

Equivalently, the same upper bound holds for

$$
\sup_{0\ne F\in\operatorname{span}\{F_{B,1},\ldots,F_{B,M}\}}
\frac{|\langle F,h_a^{\mathrm B}\rangle|}
     {\sqrt{\langle F,P_BF\rangle}}.
\tag{3}
$$

The choice \(M=\lfloor B^{1/5}\rfloor\) is explicit.
This is a bound for the entire growing span, not just its individual
basis vectors. It does not bound the contribution of its complement to
the full inverse norm.

The [entry](../ENTRY.md) was read in full.
The inputs are the exact rowwise projection identity and complete-source
estimate in [angular-module-transport.md](angular-module-transport.md),
the uniform physical Gram and tail estimates in
[growing-angular-gram.md](growing-angular-gram.md), and the fixed transport
and low block in [window-block-transport.md](window-block-transport.md).
The deduction below extends the coefficient bound in the fixed-module
argument from polynomial size to uniform subexponential size.
It uses no new numerical certificate.

## Unchanged source and transport

Keep

$$
\begin{gathered}
\kappa=\frac3{20},\quad \beta=\frac9{25},\quad
s=\frac{23}{100},\quad z=\frac7{25},\quad
c=\frac{51}{200},\quad d=\frac1{40},\\
\Lambda=4\pi B,\qquad
t=E/B-1,\qquad \xi=(E/a-c)/d,\\
\sigma_a=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
          -\delta_{(\kappa a,0)},\qquad
\epsilon_0=10^{-3},\\
\sigma_{>,a}=\mathbf1_{E>\epsilon_0a}\sigma_a,\qquad
\sigma_{\le,a}=\sigma_a-\sigma_{>,a},\qquad
\nu_a^{\mathrm B}=-\sigma_a+w^{\mathrm B}d\omega .
\end{gathered}
\tag{4}
$$

The measure in (4) includes the full signed MWK source, every physical
spin row, and the unit atom.
The existing denominator and projection degree are

$$
\begin{gathered}
m_a=\lfloor .227a\rfloor,\qquad
K_a=\lfloor10^{-4}a\rfloor,\qquad
\deg L_a=k_a\le68,\\
D_a=L_a\,\mathcal P_\Lambda(t)t^{K_a}Q_{m_a,a},
\qquad
n_a=m_a+k_a+2K_a+68 .
\end{gathered}
\tag{5}
$$

Here \(L_a\) removes the exceptional zeros,
\(\mathcal P_\Lambda\) is the fixed-degree determinant polynomial,
and \(Q_{m_a,a}\) is the actual weighted Padé denominator for the
complete positive Stieltjes measure.
For all sufficiently large \(a\),
\(m_a\ge4K_a+k_a+135\).

With \(q_{\beta,J}=-(R\mathbf1_{\Omega_B}V_B)_J\), the actual
rowwise compensator is

$$
w^{\mathrm B}_J(E)
=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{D_a(\xi(E/a))}{q_{\beta,J}(E)}
\int K_{n_a}(\xi(E/a),\xi(y/a))
\frac{q_{\beta,J}(y)}{D_a(\xi(y/a))}
\,d\sigma_{>,a,J}(y),
\qquad sa<E<za .
\tag{6}
$$

It vanishes elsewhere. Its previously established box margin is
greater than \(0.00037\), and its fixed polynomially weighted total
variation has exponential rate at most \(4\pi\sqrt z<6.65\).
Nothing in the growing-span argument changes (5) or (6).

## Uniform coefficient reduction

For completeness, the growing family has

$$
\begin{gathered}
\nu=8M+32,\qquad R_*=10^4(M+1)^2,\\
v_{\nu,B}=(f_{\nu,B}-\mathcal Hf_{\nu,B})/d_\nu,\qquad
d_\nu=I_\nu(\Lambda)-I_{\nu+1}(\Lambda),\\
V_{B,j}=
\frac{H_{4j}(\mathsf a^\dagger)v_{\nu,B}}
     {2^{4j}(2R_*)^{2j}},
\qquad
F_{B,j}=\mathbf1_{\Omega_B}V_{B,j},
\qquad 1\le j\le M .
\end{gathered}
\tag{7}
$$

The harmonic polynomial is \(H_\ell(p)=\operatorname{Re}(p_L+ip_R)^\ell\),
and \(\mathsf a^\dagger=p-(2\pi)^{-1}\nabla_p\).
These are genuine null vectors for the full corrected kernel:
\((I+R)V_{B,j}=0\).
Their scalar trace vanishes at the origin, so they belong to the actual
Hilbert and completion domains.

Use the same two-function basis as the transport:

$$
Z=
\begin{pmatrix}
j_{33}(\Lambda^2t)\\
\Lambda j_{34}(\Lambda^2t)
\end{pmatrix},
\qquad
C=\frac{\Lambda^{33}}{I_{33}(\Lambda)-I_{34}(\Lambda)}.
\tag{8}
$$

The companion Gram note proves the exact representation

$$
V_{B,j,J}(E)=C\,t^{-r}\mathsf T_{j,J}(t,\Lambda)Z,\qquad
r=12M,\qquad
\deg_t\mathsf T_{j,J}\le22M+32,
\tag{9}
$$

with the uniform coefficient bound

$$
\sup_{\substack{1\le j\le M\\ |J|\le\kappa a}}
\|\mathsf T_{j,J}\|_{\mathrm{coeff},1}
\le \exp[C_1(M+1)\log(2+B)] .
\tag{10}
$$

The constants are independent of \(j,J,a,M\) in the specified range.
One can see the degree budget directly from

$$
T_{n+1}=t^{-1}
\left[\frac{2(n+1)}{\Lambda}T_n-T_{n-1}\right],
\qquad
f_{n,B}=(-t)^nT_{n-1},
\qquad T_n=\mathcal Hf_{n,B}.
\tag{11}
$$

All orders used in (7) lie between \(32\) and \(12M+32\).
A common factor \(t^{12M}\) clears their poles, the compact seed
adds degree at most \(8M+32\), and the rowwise harmonic polynomial
adds degree at most \(2M\).
The uniform Bessel normalization gives
\(d_{33}/d_\nu=O(1)\); recurrence and harmonic coefficients cost
only the right side of (10).

Because \(M=o(B^{1/4})\), the unchanged algebraic criterion is
satisfied eventually:

$$
r\le K_a,\qquad
(22M+32)-r=10M+32\le K_a+33 .
\tag{12}
$$

Let \(U_0,U_1\) be the original window and its parameter-derivative
coefficient rows. Thus
\(\widetilde v_B=CU_0Z\),
\(\partial_\Lambda\widetilde v_B=CU_1Z\), and
\(\det(U_0,U_1)=-\mathcal P_\Lambda/(2t)\).
Write

$$
t^{-r}\mathsf T_{j,J}
=a_{j,J}U_0+b_{j,J}U_1,\qquad
\mathcal R_{j,J}
=\frac{V_{B,j,J}}{\widetilde v_B}
=a_{j,J}+b_{j,J}\frac{\partial_\Lambda\widetilde v_B}
                                  {\widetilde v_B}.
\tag{13}
$$

The retained source and target occupy fixed compact subsets of
\(-1<t<0\). On them \(\mathcal P_\Lambda\) is uniformly nonzero,
the fixed coefficient rows and logarithmic derivative have polynomial
size, and \(t^{-r}\) costs \(e^{O(M)}\).
Cramer's rule and (10) therefore imply

$$
\sup_{j,J,E}
\bigl(|a_{j,J}|+|b_{j,J}|+|\mathcal R_{j,J}|\bigr)
\le e^{\eta_a},
\qquad
\eta_a=O((M+1)\log(2+a))=o(a).
\tag{14}
$$

This size estimate is separate from the degree count.
All ratios in (13) and (14) are restricted to
\(\epsilon_0a<E\le\kappa a\) and \(sa<E<za\).

The exact rowwise identity from the fixed-module argument now applies
with no modification:

$$
\boxed{
\mathcal R_{j,J}
-\frac{\Pi_{n_a}(D_a\mathcal R_{j,J})}{D_a}
=\frac{b_{j,J}}{4\pi a}(q_a-\xi)\mathscr E_a(\xi),
\qquad
\mathscr E_a=F_a-\frac{A_{m_a,a}}{Q_{m_a,a}} .
}
\tag{15}
$$

In (15), \(F_a\) denotes the complete Stieltjes function.
The identity follows from the exact weighted orthogonality through
degree \(2m_a\); it is not an asymptotic approximation of the Bessel
orders or of the spin rows.

## Complete source coordinate

The uniform tail estimates in the Gram construction give

$$
\begin{aligned}
Q_B(F_{B,j})
&\le e^{-2\Lambda+\eta'_a},\\
q_{j,J}:=-(RF_{B,j})_J
&=V_{B,j,J}+\delta_{j,J},\\
|\delta_{j,J}(E)|
&\le \sqrt E\,e^{-\Lambda+\eta'_a},
\qquad
\eta'_a=O((M+1)\log(2+a))=o(a).
\end{aligned}
\tag{16}
$$

The last bound holds uniformly on each fixed physical input band
\(E\le C_2B\), including the scalar origin.
The original window has the same estimate with a polynomial loss.
Consequently, on the retained source and target,

$$
q_{j,J}-q_{\beta,J}\mathcal R_{j,J}
=\delta_{j,J}-\delta_{\beta,J}\mathcal R_{j,J}
,
\qquad
\bigl|q_{j,J}-q_{\beta,J}\mathcal R_{j,J}\bigr|
\le\sqrt E\,e^{-\Lambda+o(a)}
\tag{17}
$$

uniformly in \(j,J\).
Substitute (6), use symmetry of the Legendre kernel, and then (15).
The exact source pairing has the form

$$
\begin{aligned}
\langle F_{B,j},h_a^{\mathrm B}\rangle
={}&
\sum_J\int
q_{\beta,J}
\frac{b_{j,J}}{4\pi a}(q_a-\xi)\mathscr E_a(\xi)
\,d\sigma_{>,a,J}\\
&+\langle F_{B,j},R_{\Omega_B}(-\sigma_{\le,a})\rangle
+\mathcal T_{a,j}.
\end{aligned}
\tag{18}
$$

The total variation bound for the complete source and target, together
with (17), gives

$$
\sup_{1\le j\le M}
e^\Lambda|\mathcal T_{a,j}|
\le \exp[(4\pi\sqrt z+o(1))a].
\tag{19}
$$

The retained low block is also uniform. Its established complete
augmented source norm has rate below \(5\), for a fixed anchor chosen
before the limit. Positivity and energy Cauchy--Schwarz, using (16),
give

$$
\sup_{1\le j\le M}
e^\Lambda
|\langle F_{B,j},R_{\Omega_B}(-\sigma_{\le,a})\rangle|
\le \exp[(5+o(1))a].
\tag{20}
$$

Thus the low block has not been discarded or evaluated by a ratio
through the scalar origin.

The same whole-source Padé estimate used for the fixed module is

$$
\begin{gathered}
\varepsilon_a\le\operatorname{poly}(a)e^{-2m_ag_*},
\qquad
g_*=1.724443763551885\ldots,\\
|\mathscr E_a(\xi(x))|
\le C_3\varepsilon_a
\left(\frac{s-x}{s-\kappa}\right)^{2m_a+1},
\qquad \epsilon_0\le x\le\kappa .
\end{gathered}
\tag{21}
$$

Its full MWK source exponent is maximized at \(x=\kappa\).
The uniform factor \(e^{\eta_a}\) in (14) leaves that exponential
rate unchanged. The same absolute estimate includes the MWK remainder,
the unit atom, all rows, and their integrable spin edges.
Replacing \(q_\beta\) by its interior value adds only a term with
normalized rate at most \(4\pi\sqrt\kappa<R_{\mathrm P}\).
Equations (18)--(21) prove the uniform coordinate estimate

$$
\boxed{
\sup_{1\le j\le M}
|\langle F_{B,j},h_a^{\mathrm B}\rangle|
\le
\exp\bigl[(R_{\mathrm P}-4\pi\beta)a+o(a)\bigr],
}
\tag{22}
$$

where

$$
R_{\mathrm P}
=4\pi\left[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}\right]
-2(.227)g_* .
\tag{23}
$$

The \(o(a)\) in (22) is common to every coordinate at that \(a\).
Only subexponential coefficient and tail losses have been added to the
accepted fixed-module estimate.

## Actual Gram contraction

The growing Gram theorem supplies a sequence \(\delta_a\to0\) such that

$$
e^{-8\pi\beta a-\delta_a a}\|u\|_2^2
\le u^*\mathsf E_Bu
\le e^{-8\pi\beta a+\delta_a a}\|u\|_2^2
\quad\text{for every }u\in\mathbb C^{M(B)}.
\tag{24}
$$

In particular \(\mathsf E_B\) is positive definite.
The lower inequality includes the actual integer-spin Hilbert Gram
and the shaped inverse bound; it does not follow merely from the
diagonal entries.

By (22), \(\log M=o(a)\), and (24),

$$
\begin{aligned}
\mathsf I_a^*\mathsf E_B^{-1}\mathsf I_a
&\le
e^{8\pi\beta a+\delta_a a}\|\mathsf I_a\|_2^2\\
&\le
M\exp\bigl[2R_{\mathrm P}a+o(a)\bigr]
=\exp\bigl[2R_{\mathrm P}a+o(a)\bigr].
\end{aligned}
\tag{25}
$$

This proves (2).
Equivalently, for every coefficient vector \(u\), even if its
coordinates are chosen to create near cancellation,

$$
|\langle \textstyle\sum_j u_jF_{B,j},h_a^{\mathrm B}\rangle|
\le
\exp[(R_{\mathrm P}+o(1))a]\,
\sqrt{Q_B(\textstyle\sum_j u_jF_{B,j})},
\tag{26}
$$

with a uniform \(o(1)\).
The small numerical margin in (2) is a strict asymptotic margin;
no effective finite-charge onset is asserted.

## Remaining inverse

Let \(\mathcal S_a=\operatorname{span}\{F_{B,1},\ldots,F_{B,M}\}\)
and \(v_a=P_B^{-1}h_a^{\mathrm B}\).
In the energy inner product
\(\langle f,g\rangle_Q=\langle f,P_Bg\rangle\), the quantity in
(2) is exactly the norm of the orthogonal projection of \(v_a\) onto
\(\mathcal S_a\).
The full inverse energy splits as

$$
\|P_B^{-1/2}h_a^{\mathrm B}\|^2
=
\mathsf I_a^*\mathsf E_B^{-1}\mathsf I_a
+\|v_a-\Pi_{\mathcal S_a}^{Q}v_a\|_Q^2 .
\tag{27}
$$

The second term remains uncontrolled.
Neither increasing dimension in (1) nor the common two-Bessel
representation proves that it is negligible.
In particular, no embedding of arbitrary actual inverse responses in a
Stieltjes Cauchy space has been assumed.

For this compensator, [threshold-source-reduction.md](threshold-source-reduction.md)
now reduces the complete threshold anchor to that same full inverse
problem. If
\(\mathcal F_a=\|P_B^{-1/2}h_a^{\mathrm B}\|\), then for every
fixed \(q>4\pi\), with its fixed remote anchor selected afterward,

$$
\limsup_{a\to\infty}\frac1a\log\sqrt{\mathcal J_{a,q}}
\le
\max\left\{
\limsup_{a\to\infty}\frac1a\log\mathcal F_a,\ R_{\mathrm P}
\right\}
+(q-4\pi)\beta .
\tag{28}
$$

Thus a strict full inverse-only margin would imply a strict complete
initialization margin, by choosing \(q\) sufficiently close to \(4\pi\)
and then fixing its remote multiplier before the limit.
The anchor is not an independent missing estimate here.
Equation (2) proves that the specified growing angular component lies
below the required rate; control of the remaining term in (27) is still
needed. No improved discrete integral gap follows at this stage.
