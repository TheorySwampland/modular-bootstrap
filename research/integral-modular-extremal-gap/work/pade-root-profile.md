# Actual Padé root profile at the fixed angle

The actual two-sided root comparison gives a full complex Padé profile. At the fixed angle used below, the scalar profile also controls every physical spin row: the total spin cost is less than $7.78j^2$, while the actual source supplies a penalty greater than $21j^2$. A rigorous enclosure of the compact contour maximum, together with an analytic bound on its unbounded tail, proves

$$
\boxed{
\|P_B^{-1/2}b_{a;\le3.4a}\|\le e^{7.5396a}
}
$$

for all sufficiently large $a$. The same bound holds for the complete added shell $3.3a<|r|\le3.4a$. Every cusp and Eisenstein column is retained. The exponent lies below $4\pi\sqrt{.36}$ by more than $.0002223$.

The [entry](../ENTRY.md) was read in full. The actual source is the unchanged member in [the tilted spectral shell](tilted-spectral-shell.md), with its original scalar finite augmentation and integer multiplicity, and the exactly translated nonzero-row Padé problem with common original target weight. The root comparison and reciprocal orthogonality are from [Padé root potential](pade-root-potential.md), and their uniform degree-dependent norm comparison is from the final section of [resolvent sampling](resolvent-sampling.md). The present deduction awaits independent review.

## Fixed parameter

Use

$$
\begin{gathered}
\beta=.36,\quad\kappa=.15,\quad s=.23,\quad z=.28,
\quad c=.255,\quad d=.025,\\
\lambda=.227,\quad k_0=.0001,\quad
\mu=\lambda+k_0=.2271,\quad\nu=.2272,\\
q=\frac34,\qquad\sigma=\sqrt{1-q^2}=\frac{\sqrt7}{4},
\qquad\alpha=\arccos q.
\end{gathered}
\tag{1}
$$

Here $m=\lfloor\lambda a\rfloor$, $K=\lfloor k_0a\rfloor$, and the unchanged common projection degree has $N/a\to\nu$. For a physical row put

$$
j=|J|/a\le\kappa,\qquad
\delta=\frac{j^2}{4\beta},\qquad b=\beta+\delta,
\qquad
w_j(v)=-qv+i\sigma\sqrt{v^2-j^2},\quad v\ge j.
\tag{2}
$$

The scalar contour is $w_0(v)=-qv+i\sigma v$. Let $r_{i,J}>b$ be the normalized energy roots of the actual Padé denominator, and use the normalization

$$
\mathcal Q_{J,a}(x)=\prod_{i=1}^m(r_{i,J}-x).
\tag{3}
$$

Only its ratios occur, so this normalization does not change the source.

## Paired actual root law

For $e\in\{s,z\}$ define

$$
r_e(t;b)=e+\frac{b-e}{t},\qquad 0<t\le1,
\qquad d\omega(t)=\frac{dt}{\pi\sqrt{t(1-t)}}.
\tag{4}
$$

The finite-charge Markov comparison brackets every ordered actual root by the ordered roots of the two reference problems:

$$
r^-_{i,J}\le r_{i,J}\le r^+_{i,J}.
\tag{5}
$$

The lower reference uses $e=z$ and the upper reference uses $e=s$. For each reference, the transformation $(r-e)^{-1}$ turns its degree-dependent orthogonality exactly into ordinary orthogonality for the corresponding positive reciprocal measure with an extra squared reciprocal factor. The strong actual sampling comparison applies to both: their original affine denominator roots are respectively $+1$ and $-1$.

The monic-norm and Joukowski argument from the root-potential note therefore proves that the normalized reciprocal coordinates

$$
t^-_{i,J}=\frac{b-z}{r^-_{i,J}-z},\qquad
t^+_{i,J}=\frac{b-s}{r^+_{i,J}-s}
\tag{6}
$$

both have empirical measure tending to $\omega$. The convergence is uniform for $0\le j\le\kappa$: all sampling and monic-norm constants are uniform on the compact interval $\beta\le b\le\beta+\kappa^2/(4\beta)$. Equivalently, a hypothetical nonuniform sequence has a convergent subsequence of $b$ and the same unique limiting zero law, a contradiction.

This marginal convergence also fixes the required pairing. Both lists in (6) are in decreasing order when the energy roots in (5) are in increasing order. On the compact interval $[0,1]$, weak convergence implies convergence in Wasserstein distance of order one. Coupling each ordered list to the same decreasing arcsine quantiles gives

$$
\frac1m\sum_i|t^-_{i,J}-t^+_{i,J}|=o(1)
\tag{7}
$$

uniformly in $j$. Thus their paired empirical measure converges to the diagonal law $(t,t)_*\omega$. The same conclusion holds for any uniformly equicontinuous family of functions of the paired reciprocal coordinates. This step preserves the correspondence of the two finite-charge root brackets; separate unpaired integrals would not suffice.

## Complex endpoint profile

For a complex $w$ and a real $r>\kappa$, put

$$
f_r(w)=\log\frac{|r+w|}{r-\kappa}.
\tag{8}
$$

The maximum of $f_r(w)$ over any closed positive-root interval is attained at an endpoint. Indeed, with $y=(r-\kappa)^{-1}$,

$$
e^{2f_r(w)}=1+2\operatorname{Re}(w+\kappa)y+|w+\kappa|^2y^2
\tag{9}
$$

is convex in $y$, and the logarithm is increasing. Applying (9) root by root in (5) gives the exact finite-charge inequality

$$
\frac1m\log\left|
\frac{\mathcal Q_{J,a}(-w)}{\mathcal Q_{J,a}(\kappa)}
\right|
\le\frac1m\sum_i
\max\{f_{r^-_{i,J}}(w),f_{r^+_{i,J}}(w)\}.
\tag{10}
$$

Define the reference endpoint functions without a singular reciprocal coordinate:

$$
\begin{aligned}
F_{e,b,j}(t;v)
={}&\frac12\log\!\left[
\bigl(b-e+(e-qv)t\bigr)^2
+\sigma^2(v^2-j^2)t^2\right]\\
&-\log\bigl[b-e+(e-\kappa)t\bigr].
\end{aligned}
\tag{11}
$$

They equal $f_{r_e(t;b)}(w_j(v))$ for $t>0$ and extend continuously with value zero at $t=0$. There is no zero in their complex numerator on the allowed domain: for every $r\ge b$,

$$
|r+w_j(v)|^2
=(v-qr)^2+\sigma^2(r^2-j^2)
\ge\sigma^2(\beta^2-\kappa^2)>0.
\tag{12}
$$

Set

$$
\mathcal P_{b,j}(v)=
\int_0^1\max_{e\in\{s,z\}}F_{e,b,j}(t;v)\,d\omega(t),
\qquad
\mathcal P(v)=\mathcal P_{\beta,0}(v).
\tag{13}
$$

Equations (7), (10), and uniform continuity of (11) now give the actual-root theorem

$$
\boxed{
\frac1m\log\left|
\frac{\mathcal Q_{J,a}(-w_j(v))}{\mathcal Q_{J,a}(\kappa)}
\right|
\le\mathcal P_{b,j}(v)+o(1).
}
\tag{14}
$$

The error is uniform over all used rows and $j\le v\le V$ for each fixed $V$. In particular, it is uniform on the compact contour needed below, $v\le2$. The theorem concerns the actual denominator through its finite-charge bracket and sampling theorem; the limiting profile is an upper estimate, not a replacement of that denominator.

For integration or a certified enclosure, the substitution $t=\sin^2(\vartheta/2)$ removes the arcsine weight:

$$
\mathcal P(v)=\frac1\pi\int_0^\pi
\max_{e\in\{s,z\}}
F_{e,\beta,0}(\sin^2(\vartheta/2);v)\,d\vartheta.
\tag{15}
$$

## Uniform profile comparison in spin

First hold a root $r$ fixed. Its numerator decreases when the scalar ray is replaced by the hyperbola:

$$
|r+w_j(v)|^2=|r+w_0(v)|^2-\sigma^2j^2.
\tag{16}
$$

Consequently $\mathcal P_{b,j}(v)\le\mathcal P_{b,0}(v)$. It remains to compare the scalar profiles with $b$ and $\beta$. For $r=r_e(t;b)$,

$$
\left|\partial_b f_r(w_0(v))\right|
\le\frac1t\left(\frac1{|r+w_0(v)|}+\frac1{r-\kappa}\right).
\tag{17}
$$

Since $|r+w_0(v)|\ge\sigma r$, $tr=b-e+et\ge\beta-z$, and $t(r-\kappa)=b-e+(e-\kappa)t\ge\beta-z$, the right side is at most

$$
D_{\mathcal P}
=\frac{1+\sigma^{-1}}{\beta-z}
=\frac{25}{2}\left(1+\frac4{\sqrt7}\right)<31.4.
\tag{18}
$$

The maximum of two functions with the same Lipschitz constant has that constant as well. Integrating (17) from $\beta$ to $b$ in (13), and using (16), proves the global-in-$v$ bound

$$
\boxed{
\lambda\mathcal P_{b,j}(v)
\le\lambda\mathcal P(v)
+\frac{\lambda D_{\mathcal P}}{4\beta}j^2
<\lambda\mathcal P(v)+4.95j^2.
}
\tag{19}
$$

This order of comparison avoids paying for the smaller imaginary part inside the root-shift derivative.

## Exact complex Legendre comparison

Define

$$
\eta_j(v)=\operatorname{Re}\operatorname{arcosh}
\frac{c+w_j(v)}d,
\qquad C_j=|c+w_j(v)|.
\tag{20}
$$

The branch has positive real part and is continued from the positive real axis through the upper half-plane. Completing a square gives

$$
C_j^2=(v-cq)^2+\sigma^2(c^2-j^2)
\ge\sigma^2(c^2-\kappa^2)>d^2.
\tag{21}
$$

For $Z=X+iY$, $|Z|>d$, the convergent exterior expansion is

$$
\operatorname{arcosh}(Z/d)
=\log(2Z/d)-\sum_{n\ge1}\frac{b_n}{2n}(d/Z)^{2n},
\qquad b_n=4^{-n}\binom{2n}{n}.
\tag{22}
$$

Let $C=|Z|$. Differentiating its real part with respect to $Y^2$ is legitimate term by term on every region $C\ge C_*>d$. The elementary inequality $|\sin(k\varphi)|\le k|\sin\varphi|$ gives

$$
\left|\partial_{Y^2}\operatorname{Re}(Z^{-2n})\right|
\le n(2n+1)C^{-2n-2}.
\tag{23}
$$

The expression extends continuously to $Y=0$ where it is needed here. Since

$$
\sum_{n\ge0}(2n+1)b_n x^n=(1-x)^{-3/2},
\tag{24}
$$

equations (22)–(24) yield

$$
\left|\partial_{Y^2}\operatorname{Re}\operatorname{arcosh}(Z/d)\right|
\le\frac1{2C^2}(1-d^2/C^2)^{-3/2}.
\tag{25}
$$

At fixed $v$, the squared imaginary part drops by exactly $\sigma^2j^2$ between $w_0$ and $w_j$, while (21) bounds the modulus throughout that segment. Hence

$$
\boxed{
\nu[\eta_0(v)-\eta_j(v)]
\le D_{\mathrm L}j^2<2.82j^2,
\quad
D_{\mathrm L}=
\frac{\nu}{2(c^2-\kappa^2)}
\left(1-\frac{d^2}{\sigma^2(c^2-\kappa^2)}\right)^{-3/2}.
}
\tag{26}
$$

The constant is $2.8118643776\ldots$. This retains the exact scalar $\eta_0$; there is no uniform logarithmic-approximation error in the compact scalar profile.

## Remaining spin factor

Put

$$
R_j=|b+w_j(v)|,\quad R=|\beta+w_0(v)|,
\qquad T_j=\operatorname{Re}\sqrt{\beta(b+w_j(v))},
\quad T=T_0.
\tag{27}
$$

The exact comparison from [the adaptive angle theorem](adaptive-spectral-angle.md) gives $T_j\ge T$. For completeness, at fixed $v$ set $A=\beta(2q^2-1)+\delta-qv$. Then

$$
R_j^2-A^2=\sigma^2(v-2\beta q)^2,
\qquad
\partial_\delta T_j^2=\frac\beta2(1+A/R_j)\ge0.
\tag{28}
$$

The $K$ turning roots have a smaller explicit spin cost. Direct expansion shows

$$
R_j^2-R^2
=j^2\left[q^2-\frac12-\frac{qv}{2\beta}
+\frac{j^2}{16\beta^2}\right]\le\frac{j^2}{16}.
\tag{29}
$$

Here $v\ge j$ and $j\le\kappa<8\beta q$. Since $R^2\ge\beta^2\sigma^2$ and $b-\kappa\ge\beta-\kappa$,

$$
\log\frac{R_j}{b-\kappa}
\le\log\frac R{\beta-\kappa}
+\frac{j^2}{32\beta^2\sigma^2}.
\tag{30}
$$

After multiplication by $k_0$, this cost is less than $.00006j^2$. Thus (19), (26), and (30) have total cost

$$
4.95+2.82+.00006<7.78.
\tag{31}
$$

The actual source satisfies $\Phi_j(x)\le\Phi_0(x)-21j^2$ throughout $j\le x\le\kappa$, including its retained MWK remainder at the same exponential rate. The net spin penalty is therefore greater than $13.22j^2$. Floors, the scalar fixed-degree augmentation, and the bounded degree surplus have zero exponential rate. They contribute the same uniform polynomial factors as in the existing contour theorem.

## Scalar phase

Keep the original endpoint constant

$$
B_0=\Phi_0(\kappa)+\nu\operatorname{arcosh}4.2,
\qquad
\Phi_0(x)=4\pi[\sqrt x+\sqrt{\beta(\beta-x)}-\beta].
\tag{32}
$$

For $0\le v\le2$, define the full scalar phase

$$
\boxed{
\mathcal V(v)=
B_0+\lambda\mathcal P(v)
+k_0\log\frac{R(v)}{\beta-\kappa}
-4\pi[T(v)-\beta]-\nu\eta_0(v).
}
\tag{33}
$$

The actual branch integrand in every used row is bounded by a polynomial factor times

$$
\exp\{a[\mathcal V(v)-13.22j^2+o(1)]\},
\qquad j\le v\le2,
\tag{34}
$$

uniformly on this compact range. The source integral uses its usual increasing endpoint phase; replacing the positive Padé denominator at a source point $x\le\kappa$ by its value at $\kappa$ is an upper bound. Thus (33) retains the unchanged source normalization.

There is no singularity at $v=0$. Formula (11) is continuous there, while $(c+w_0(0))/d=c/d>1$, and (21) separates the full contour from the Legendre cut. The following certificate covers the entire closed interval $[0,2]$, using the integral (15) and the exact real part in (20).

## Compact profile certificate

The [producer](pade-root-profile-certificate.py) and [recorded certificate](pade-root-profile-certificate.json) use Arb real balls at 100-bit precision, through `python-flint` version `0.9.0`. The certificate bounds the whole interval $[0,2]$ at the single fixed angle $q=3/4$. Its midpoint evaluations are accompanied by integral error bounds and Lipschitz enclosures, so they certify the intervening points as well.

Here are the analytic constants supplied to that producer. Write $t=\sin^2\psi$, $0\le\psi\le\pi/2$, and abbreviate $A=\beta-e$, $B=e+w_0(v)$, $a_e=e-\kappa$. Then

$$
F_{e,\beta,0}=\log|A+Bt|-\log(A+a_e t),
\quad A\ge.08,\quad |B|\le2.28,\quad 0<a_e\le.13.
\tag{34a}
$$

The first denominator obeys $|A+Bt|\ge\sigma(A+et)\ge.08\sigma$. Therefore

$$
\begin{aligned}
|\partial_t F_e|
&\le\frac{2.28}{.08\sigma}+\frac{.13}{.08}<45,\\
|\partial_t^2 F_e|
&\le\left(\frac{2.28}{.08\sigma}\right)^2
+\left(\frac{.13}{.08}\right)^2<1860.
\end{aligned}
\tag{34b}
$$

Using $|t'(\psi)|\le1$ and $|t''(\psi)|\le2$, one may take the outward bounds $M_1=50$ and $M_2=2100$ for the first and second $\psi$ derivatives of either endpoint function.

Their maximum has at most one switch in the open integration interval. To see this, put $y_e=(r_e(t;\beta)-\kappa)^{-1}$ and $D=|w_0(v)+\kappa|^2$. For $0<t<1$ one has $y_z>y_s$, and

$$
e^{2F_z}-e^{2F_s}
=(y_z-y_s)\left[2(\kappa-qv)+D(y_z+y_s)\right].
\tag{34c}
$$

Both $y_e$ increase strictly in $t$, so the bracket is strictly increasing and can change sign only once. Each smooth midpoint cell has integral error at most $M_2h^3/24$. If one cell contains the switch, the maximum is still $M_1$-Lipschitz there and its midpoint error is at most $M_1h^2/4$. After normalizing the integral by $2/\pi$, the composite midpoint rule with $n_\psi=1024$ and $h=\pi/(2n_\psi)$ has profile error at most

$$
\varepsilon_{\mathrm P}
=h^2\left(\frac{2100}{24}+\frac{50}{2\pi}\right)
=.0002246213439548167\ldots .
\tag{34d}
$$

If the switch lies at a cell boundary, both adjacent cells are smooth in their interiors and the same bound remains valid.

The scalar phase is globally Lipschitz on $[0,2]$, with an explicit constant below $15$. The profile has Lipschitz constant at most $(\sigma\beta)^{-1}<19$, since $|\partial_v f_r(w_0(v))|\le|r+w_0(v)|^{-1}$. The other three variable terms satisfy

$$
\left|\frac{R'}R\right|\le\frac1{2\beta\sigma}<2.1,
\qquad
|\eta_0'|\le\frac1{\sqrt{c^2\sigma^2-d^2}}<6,
\qquad
4\pi|T'|\le\frac{\pi(1+q)}\sigma<8.32.
\tag{34e}
$$

The first inequality follows by maximizing $|v-\beta q|/[(v-\beta q)^2+\beta^2\sigma^2]$. The second follows from the derivative of the complex inverse hyperbolic cosine and $|Z^2-d^2|\ge|Z|^2-d^2$. For the third, differentiate $T^2=\beta(R+\beta-qv)/2$ and use $|R'|\le1$ and $T\ge\beta\sigma$. Thus

$$
\operatorname{Lip}(\mathcal V)
\le .227(19)+.0001(2.1)+.2272(6)+8.32<15.
\tag{34f}
$$

At each dyadic interval center, the producer encloses (33) using the 1024 midpoint nodes, adds $\lambda\varepsilon_{\mathrm P}$, and adds $15$ times the interval radius. The complex Legendre real part is evaluated exactly through its confocal ellipse formula, with no logarithmic approximation. Every accepted interval is required, in ball arithmetic, to have upper bound strictly below $5.0822$.

The single recorded run used 1603 center evaluations and accepted 802 dyadic intervals, of maximum depth 15. The binary subdivision and an exact integer sum of their lengths verify coverage of all of $[0,2]$. The stored balls for every accepted interval are in the output. This proves

$$
\boxed{\sup_{0\le v\le2}\mathcal V(v)<5.0822.}
\tag{34g}
$$

The quadrature and coverage errors are part of this enclosure; it is not an inference from a sampled maximum.

## Unbounded contour tail

For $v\ge2$, discard the profile and use the exact finite-charge root-location bound. At this angle,

$$
R_j\ge\sigma(\beta-\delta)>b-\kappa,
\tag{35}
$$

because its left side is at least $.22778$ and the right side is at most $.225625$. For every actual growing root $r\ge b$, the convex-combination estimate consequently gives

$$
\frac{|r+w_j|}{r-\kappa}\le\frac{R_j}{b-\kappa}.
\tag{36}
$$

The total degree rate is now $\mu$. Its spin cost from (30) is less than $.126j^2$, and the exact Legendre cost remains less than $2.82j^2$. The source entropy again absorbs both. It suffices to bound the scalar root-location phase

$$
\mathcal M(v)=B_0+\mu\log\frac R{\beta-\kappa}
-4\pi(T-\beta)-\nu\eta_0.
\tag{37}
$$

For $v\ge2$ the following inequalities are elementary:

$$
R\le1.18v,\qquad C_0\ge.8725v,\qquad
T\ge\sqrt{.045(v+.36)},\qquad
\eta_0\ge\log(2C_0/d)-.001.
\tag{38}
$$

The product inequality follows from $R\ge v-\beta q$. For the last inequality, the ellipse identity gives $\eta_0\ge\operatorname{arcosh}(C_0/d)$ and $C_0/d\ge69.8$, so the loss from $\log(2C_0/d)$ is less than $.001$.

Since $\mu-\nu<0$ and $\log v\ge0$, equations (37)–(38) imply

$$
\boxed{
\mathcal M(v)
\le H_\infty-4\pi\left[
\sqrt{.045(v+.36)}-\sqrt{.1062}\right],
}
\tag{39}
$$

where

$$
\begin{aligned}
H_\infty={}&B_0+\mu\log(1.18/.21)-\nu\log69.8
+.001\nu-4\pi(\sqrt{.1062}-.36)\\
={}&4.1348175012\ldots<4.135.
\end{aligned}
\tag{40}
$$

The strict bound follows, for example, from the respective upper bounds $4.27847$, $.392012$, $-.964608$, $.0002272$, and $.428722$ for the five displayed terms. The retained square-root difference in (39) makes the entire infinite tail integrable against every fixed polynomial prefactor. Unlike (14), this tail argument is a uniform finite-charge root-support estimate and needs no uniform convergence of root measures on an unbounded contour.

## Complete spectral consequence

The certificate (34g) supplies

$$
\sup_{0\le v\le2}\mathcal V(v)<H_*=5.0822.
\tag{41}
$$

The exact signed scalar and nonscalar branch formulas, with frequency factor $e^{\alpha|r|}$, consequently give

$$
\limsup_{a\to\infty}\frac1a
\log\sup_{\substack{|r|\le\rho a\\ |J|\le\kappa a}}
|A_J(r)|
\le\max\{T_{\rm box},\ H_*+\rho\alpha,\ H_\infty+\rho\alpha\},
\tag{42}
$$

where $T_{\rm box}=4\pi\sqrt{.28}$ and the scalar notation means its existing Mellin feature. The same upper rate holds for the complete shaped inverse-energy norm by the established polynomial row-coefficient bound and full positive-form duality. Every cusp and Eisenstein column in the window is retained.

At $\rho=3.4$, $H_\infty<H_*$ and the recorded outward frequency enclosure gives

$$
H_*+3.4\arccos(3/4)
<7.53949644256562<7.5396<4\pi\sqrt{.36}.
\tag{43}
$$

The direct rate $T_{\rm box}$ is smaller as well. The strict difference between the leading rate and $7.5396$ absorbs the uniform $o(a)$ term in the actual-root theorem and every polynomial factor in the source, branch integral, row sum, and spectral coefficient trace. Hence, for all sufficiently large $a$,

$$
\boxed{
\|P_B^{-1/2}b_{a;\le3.4a}\|\le e^{7.5396a},
\qquad
\|P_B^{-1/2}b_{a;(3.3,3.4]}\|\le e^{7.5396a}.
}
\tag{44}
$$

These are complete-window and complete-shell statements for the actual fixed source. The remaining spectral range above $3.4a$ and the other outstanding initialization obligations are not addressed here.
