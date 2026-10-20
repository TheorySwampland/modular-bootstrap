# Explicit spinning source transport

The source-energy problem admits an explicit fully spinning compensator with linearly many matched moments. At the concrete parameters

$$
 \kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
 s=\frac14,\qquad z=\frac7{20},\qquad N=\lfloor a/3\rfloor,
 \tag{1}
$$

it lies exponentially inside the allowed box $|w|\le H_a/4$. Its transported leading source has zero mass in every spin row and zero scalar square-root moment. Consequently its induced field has no continued Kloosterman-zeta term or added scalar rank term. Every remaining arithmetic denominator is an ordinary finite Kloosterman sum, and the denominator tail has an explicit factorial bound.

For these same parameters, the actual MWK remainder, the prescribed unit atom, and the six threshold anchors have complete root-energy rate below $6.014884$, below the sufficient rate $4\pi\sqrt\beta=7.539823$. The leading source is the obstruction: the subsequent [actual near-null witness](correlated-energy.md) proves that this ordinary Legendre candidate cannot meet the inverse-energy criterion, at any degree allowed by its box. Its complete root-energy rate is at least $8.322115084$, above the cap. The source reduction and explicit field formulas below remain valid, but the conditional energy target is now ruled out for this candidate. Other bounded compensators remain open.

All statements use the accepted canonical kernel and the [shaped energy bounds](shaped-inverse.md). They do not assume that a finite numerical discretization captures the small eigenvalues of $P$.

## Transport formula

Fix $0<\kappa<s<z<\beta$, put $b=\kappa a$ and $B=\beta a$, and let $\mu^{(1)}_L$ be the positive denominator-one MWK measure on $0<e\le b$. Its numerator is

$$
 \rho^{(1)}_{a,J}(e)=2D_a(e+J)D_a(e-J),\qquad
 D_a(u)=\cosh(2\pi\sqrt{au})-\cosh(2\pi\sqrt{(a-2)u}).
 \tag{2}
$$

These are the exact formulas of accepted Appendix D, not a large-$a$ replacement of the leading density. At scalar zero they vanish sufficiently fast for all the following ordinary integrals to converge. Write

$$
 L=\sqrt z-\sqrt s,\qquad
 x(e)=\frac{2\sqrt{e/a}-\sqrt s-\sqrt z}{L},\qquad
 K_N(x,y)=\sum_{n=0}^N\frac{2n+1}{2}P_n(x)P_n(y),
 \tag{3}
$$

where $P_n$ is the Legendre polynomial. For $|J|\le b$ and $sa<e<za$, define

$$
 \boxed{
 w_J(e)=\frac{\sqrt{e^2-J^2}}{aL\sqrt{e/a}}
 \int_{|J|}^{b}K_N(x(e),x(E))\,d\mu^{(1)}_{L,J}(E).
 }
 \tag{4}
$$

Set $w_J=0$ elsewhere. The endpoint convention is immaterial for this density. The target lies inside $\Omega_B$ because $e\le za<B$. The map $x$ sends $[sa,za]$ onto $[-1,1]$ and has derivative $1/(aL\sqrt{e/a})$.

Legendre reproduction immediately gives, for every row and every polynomial $p$ of degree at most $N$,

$$
 \int_{sa}^{za}p\!\left(\sqrt{e/a}\right)w_J(e)\,d\omega_J(e)
 =\int_{|J|}^{b}p\!\left(\sqrt{E/a}\right)d\mu^{(1)}_{L,J}(E).
 \tag{5}
$$

In particular, for the signed leading source

$$
 \nu^{(1)}=-\mu^{(1)}_L+w\,d\omega,
 \tag{6}
$$

all moments $\int E^{k/2}d\nu^{(1)}_J$ vanish for $0\le k\le N$. For $N\ge1$, this includes every ordinary row mass and the scalar moment $m_g(\nu^{(1)})$. Thus $t(\nu^{(1)})=0$. It does **not** imply that the repaired threshold coefficient $z_{\nu^{(1)}}$ vanishes; its inverse contribution remains in the energy objective.

The formula uses all source spin rows. It is therefore outside the scalar-only compensation obstruction. No assertion is made that matching this finite family controls every small eigenmode of $P$.

## Box estimate

Put

$$
 Y=\frac{\sqrt z+\sqrt s}{\sqrt z-\sqrt s},\qquad
 \rho=Y+\sqrt{Y^2-1}.
 \tag{7}
$$

On the source interval, $-Y\le x(E)<-1$. On the target, $|P_n(x(e))|\le1$, while the elementary Legendre integral representation gives $|P_n(x(E))|\le\rho^n$. Consequently, if $M_J=\mu^{(1)}_{L,J}((0,b])$,

$$
 |w_J(e)|\le\frac{z}{2L\sqrt s}(N+1)^2\rho^N M_J,
 \qquad
 \int|w_J|\,d\omega_J\le(N+1)^2\rho^N M_J.
 \tag{8}
$$

Uniformly for $|J|\le b$, the source mass obeys

$$
 M_J\le\operatorname{poly}(a)
 \exp\!\left[2\pi\sqrt a\left(\sqrt{b+J}+\sqrt{b-J}\right)\right].
 \tag{9}
$$

For $J\ne0$, use (2), monotonicity in $e$, and $\int_{|J|}^{b}d\omega_J\le\log(2b)$. The scalar estimate follows from $D_a(e)=O(ae)e^{2\pi\sqrt{ae}}$ near zero, or directly from the accepted scalar vacuum bound. This supplies a polynomial bound uniform down to $J=0$.

For $0\le j\le\kappa$, the function

$$
 \sqrt{s+j}+\sqrt{s-j}-\sqrt{\kappa+j}-\sqrt{\kappa-j}
$$

is minimized at $j=0$. Indeed, the absolute value of the negative $j$-derivative of $\sqrt{x+j}+\sqrt{x-j}$ decreases with $x$. Hence its minimum is $2(\sqrt s-\sqrt\kappa)$. With

$$
 H_{a,J}(e)=\epsilon(a+e+1)^{-10}
 e^{2\pi\sqrt a(\sqrt{e+J}+\sqrt{e-J})},
$$

(8)–(9) give

$$
 \limsup_{a\to\infty}\frac1a\log\|w/H_a\|_\infty
 \le\lambda\log\rho-4\pi(\sqrt s-\sqrt\kappa)
 \quad\text{when }N/a\to\lambda.
 \tag{10}
$$

Thus any $\lambda\log\rho<4\pi(\sqrt s-\sqrt\kappa)$ makes (4) an admissible compensator for all sufficiently large $a$.

For (1), $\rho=23.790125319\ldots$ and the right side of (10) is $-0.359827365\ldots$. There is also a simple strict certificate independent of these decimal values. Since $\sqrt{7/20}>13/22$, one has $Y<12$ and $\rho<24$. The inequalities $\sqrt{3/20}<0.388$, $\pi>3.14$, and $\log24<3.18$ show that the margin in (10) is greater than $0.34672$. In particular $|w|\le H_a/4$ eventually.

## Explicit source field

Because the row masses vanish, the term $2\mathbf1_{jJ\ne0}\mathcal Z_{j,J}(1/2)$ integrates to zero against $\nu^{(1)}$ in each input row. Because its scalar square-root moment vanishes, the term $12g_jg_J$ does too. Therefore the actual induced field is exactly

$$
 \begin{aligned}
 (R\nu^{(1)})_j(e)
 =2\sum_{|J|\le b}\sum_{m=1}^{\infty}\frac{S(j,J;m)}m
 \int\bigg[&\cos\!\left(\frac{2\pi}{m}\sqrt{(e+j)(E+J)}\right)\\
 &\times\cos\!\left(\frac{2\pi}{m}\sqrt{(e-j)(E-J)}\right)-1\bigg]
 d\nu^{(1)}_J(E).
 \end{aligned}
 \tag{11}
$$

The subtraction of one is retained, as in the canonical kernel. Formula (11) has no continued arithmetic constants in its source data. The full operator $P$ still contains them; this observation does not by itself provide an arithmetic-free inverse.

There is an improved denominator truncation bound. Let $K=\lfloor N/2\rfloor$, let $M\ge1$ be an integer, and let $r^{(M)}$ denote (11) with $m\le M$. For physical output $e\ge|j|$,

$$
 \boxed{
 |(R\nu^{(1)})_j(e)-r^{(M)}_j(e)|
 \le\frac{2\|\nu^{(1)}\|_{\rm TV}}{(2K+2)!(2K+1)M^{2K+1}}
       (4\pi\sqrt{eza})^{2K+2}.
 }
 \tag{12}
$$

To prove this, expand the cosine product in $m^{-2}$. Its coefficient at order $m^{-2k}$ is a polynomial of degree at most $k$ in $E$, with $J$ fixed. Every coefficient through $k=K$ integrates to zero by (5). Writing the product as the average of the cosines of the sum and difference of its two arguments gives the ordinary real Taylor remainder bounded by

$$
 \frac{(4\pi\sqrt{eza}/m)^{2K+2}}{(2K+2)!}.
$$

Here Cauchy–Schwarz gives $\sqrt{(e+j)(E+J)}+\sqrt{(e-j)(E-J)}\le2\sqrt{eE}\le2\sqrt{eza}$. Finally use $|S(j,J;m)|/m\le1$ and $\sum_{m>M}m^{-2K-2}\le M^{-2K-1}/(2K+1)$. In particular, the bound retains vanishing at scalar output zero. It is valid for the actual transported source, including the signed profile (4).

The finitely many source integrals in (4), (11) involve only the exact positive density (2). Standard substitutions $E=\sqrt{J^2+t^2}$ for $J\ne0$ and $E=u^2$ for $J=0$ remove the reference-measure endpoint singularities. This gives explicit smooth integrals for a controlled source-field computation. The inverse-energy calculation still requires certified control of $P^{-1}$.

## Harmless omitted source

Define the complete nonraw source seminorm

$$
 \mathcal E_B(\nu)^2
 =\langle R_\Omega\nu,P^{-1}R_\Omega\nu\rangle
       +|z_\nu|^2Q(\theta).
 \tag{13}
$$

It is the Hilbert norm of the linear nonraw seed map, so it satisfies the triangle inequality. Fix $q>4\pi$, then choose the remote observation parameter and its anchor $\theta$ once as in the shaped theorem. The shaped input-column estimate and the normalized-anchor cancellation imply

$$
 \mathcal E_B(\nu)
 \le\operatorname{poly}(B)e^{o(B)}
 \sum_J\int e^{q\sqrt{B^2-BE+J^2/4}}\,d|\nu_J|(E)
 \tag{14}
$$

for physical sources supported in $\Omega_B$. This follows directly from $\sqrt{Q(f_{E,J})}\le\operatorname{poly}(B)e^{q\sqrt{B(\tau_J-E)}}$, $|\zeta_J(E)|\le\operatorname{poly}(B)\sqrt{I_B}e^{q\sqrt{B(\tau_J-E)}}$, and $Q(\theta)\le\operatorname{poly}(B)/I_B$; no exterior estimate is substituted for an energy estimate.

Let $\mu^{\rm rem}_L=\mu^{\rm MWK}_L-\mu^{(1)}_L$. Accepted Appendix D gives

$$
 |\rho^{\rm rem}_{a,J}(E)|\le CaE e^{2\pi\sqrt{aE}}.
 \tag{15}
$$

For nonzero spin this holds on every physical row, since $E\ge|J|\ge1$. At scalar output the continued arithmetic term is absent, and the same normally convergent $m\ge2$ argument proves (15) for all $E>0$. Hence the ordinary total-variation integrals have only polynomial prefactors.

Write $x=E/a$ and $j=J/a$. Since $|j|\le x\le\kappa<2\beta$,

$$
 \sqrt{\beta^2-\beta x+j^2/4}\le\beta-x/2.
$$

For $\kappa\le(2\pi/q)^2$, (14) therefore gives

$$
 \limsup_{a\to\infty}\frac1a\log\mathcal E_{\beta a}(\mu^{\rm rem}_L)
 \le\max_{0\le x\le\kappa}
 \left[2\pi\sqrt x+q(\beta-x/2)\right]
 =2\pi\sqrt\kappa+q(\beta-\kappa/2).
 \tag{16}
$$

The maximum is at $\kappa$, because the derivative is $\pi/\sqrt x-q/2\ge0$ in this range. In general the maximizing point is $\min\{\kappa,(2\pi/q)^2\}$. The unit atom and the six threshold anchors obey respectively

$$
 \limsup\frac1a\log\mathcal E_{\beta a}(\delta_{(b,0)})
 \le q\sqrt{\beta(\beta-\kappa)},\qquad
 \limsup\frac1a\log\bigl(6\sqrt{Q(\theta)}\bigr)\le q\beta.
 \tag{17}
$$

For the latter, use the normalized evaluation bound at scalar zero, $\zeta_0(0)=-1$, to obtain $I_B^{-1/2}\le\operatorname{poly}(B)e^{qB}$. Keep this same $q$ and anchor in all three estimates. Varying $q$ can vary the anchor; no endpoint limsup statement for one fixed anchor is inferred by sending $q$ to $4\pi$.

At (1), choose $q=4\pi+10^{-6}$ once. The three bounds in (16)–(17) are

$$
 6.014883116\ldots,\qquad3.455180948\ldots,
 \qquad4.523893781\ldots,
 \tag{18}
$$

whereas $4\pi\sqrt\beta=12\pi/5=7.539822369\ldots$. A coarse strict certificate uses only $q<5\pi$ and $\sqrt{3/20}<0.4$: (16) is less than $2.225\pi$, while the cap is $2.4\pi$. Also $(2\pi/q)^2>4/25>3/20$, verifying the monotonicity condition, and the other two rates are below $q\beta<1.8\pi$. The finite rational inequalities and descriptive numerical values are reproduced by [the constant checker](verify-source-energy.py).

The full initialization source is exactly

$$
 \nu_w=\nu^{(1)}-\mu^{\rm rem}_L+\delta_{(b,0)}.
$$

Consequently

$$
 \sqrt{\mathcal J_B(w)}
 \le\mathcal E_B(\nu^{(1)})+
       \mathcal E_B(\mu^{\rm rem}_L)+
       \mathcal E_B(\delta_{(b,0)})+6\sqrt{Q(\theta)}.
 \tag{19}
$$

Thus a bound $\limsup a^{-1}\log\mathcal E_{\beta a}(\nu^{(1)})<12\pi/5$ for this explicit candidate would establish the sufficient initialization criterion at $\kappa=3/20$. Formula (19) rigorously transfers such a bound from the exact denominator-one source to the actual full MWK initialization.

The established individual-column estimate does not prove that remaining bound. For example, combining (8) with a coarse column bound gives a transported-source contribution with rate at most

$$
 4\pi\sqrt\kappa+\frac13\log\rho
 +q\sqrt{\beta^2-\beta s+\kappa^2/4}
 =8.595743932\ldots,
$$

which exceeds $12\pi/5$. Cancellation inside the actual quadratic form, beyond separate total variations, is still necessary. The [attained dual and switching certificate](source-energy-dual.md) provide an independent way to improve or reject this candidate.

## Exact near-null projection identity

There is also a source-specific identity for the *full* restricted MWK density, which explains why simply replacing it by a generic positive source loses information. Let $\sigma_\Omega=\rho^{\rm MWK}_a\mathbf1_{\Omega_B}$, excluding the censored vacuum quartet and the scalar threshold atom. For real $f\in\mathcal H_{\Omega_B}$, symmetry and the accepted four-seed formula give exactly

$$
 \begin{aligned}
 \langle f,\sigma_\Omega\rangle=\mathcal V_a(f)
 ={}&(Qf)_0(-a)-(Qf)_1(1-a)\\
    &-(Qf)_{-1}(1-a)+(Qf)_0(2-a).
 \end{aligned}
 \tag{20}
$$

For $a>2$, this is the real part of the same four $R$ evaluations: the added scalar rank terms at the two negative arguments are purely imaginary, and the two nonzero-spin rank terms vanish. Directional propagation therefore gives, for fixed $\beta>0$ and $q>4\pi$,

$$
 |\mathcal V_a(f)|\le\operatorname{poly}(B)
 e^{q\sqrt{B(B+a)}}\sqrt{\langle f,Pf\rangle}.
 \tag{21}
$$

Indeed, the scalar input defect is at most $B+a$, and the nonzero-spin defect is $B+a-1+1/(4B)\le B+a$ for $B\ge2$. If $\Pi_{\le\varepsilon}$ is the spectral projection of $P$ onto $(0,\varepsilon]$, then

$$
 \|\Pi_{\le\varepsilon}\sigma_\Omega\|
 \le\operatorname{poly}(B)e^{q\sqrt{B(B+a)}}\sqrt\varepsilon.
 \tag{22}
$$

This is a genuine near-null suppression statement for the whole restricted source. It does not automatically survive the low-energy cutoff. Put $\sigma_L=\rho^{\rm MWK}_a\mathbf1_{0<e\le b}$ and $\sigma_M=\sigma_\Omega-\sigma_L$. For an eigenvector $Pf=\lambda f$ and any compensator supported in $\Omega_B$,

$$
 \langle f,R_\Omega(( -\sigma_L+w)\,d\omega+\delta_{(b,0)})\rangle
 =(1-\lambda)\left[\mathcal V_a(f)-\langle f,\sigma_M+w\rangle\right]
 +(Rf)_0(b).
 \tag{23}
$$

The leakage term in brackets is exact. Directly setting $w=-\sigma_M$ exceeds the $H_a/4$ box on interior regions by a polynomial factor and also uses a larger target than (1). Neither (22) nor (23) supplies the missing inverse-energy estimate. A formal identity involving the untruncated MWK measure and a global $R$ pairing would require additional regularization: its growing high-energy density is not integrable against the accepted polynomial bound for $Rf$. No such global pairing is used here.
