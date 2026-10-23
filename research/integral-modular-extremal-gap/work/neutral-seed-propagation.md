# Quantitative propagation for the neutral seed inverse

## Result

Fix a ratio $\rho>1$, put $C=\rho D$, and suppose $D\ge1$. Use parity-even physical rows, the scalar weight $w_0(E)=E^{-1/2}$, and $w_j(E)=1$ for $j>0$. Impose row moments of orders $0,1,2$ and the scalar square-root moment, exactly as in the [finite-charge inverse certificate](neutral-seed-inverse.md). The full continuous neutral map

$$
A_D=R_{\Omega_D}(1+\mathcal H)\Pi_C:H_C\longrightarrow H_D
\tag{NSP-1}
$$

has a right inverse $\mathcal R_D$ with the following actual bounds:

$$
\|\mathcal R_D\|\le\Lambda_\rho(D),\qquad
\|\mathcal R_Dr\|_{\rm TV}\le\sqrt{6\rho D}\,\Lambda_\rho(D)\|r\|_{H_D},
\tag{NSP-2}
$$

and

$$
\sup_{\Omega_C\setminus\Omega_D}
|(1+\mathcal H)\mathcal R_Dr|
\le J_\rho(D)\Lambda_\rho(D)^2\|r\|_{H_D}.
\tag{NSP-3}
$$

All quantities on the right are given explicitly below. In particular,

$$
\log\Lambda_\rho(D)=L_\rho D+O_\rho(\log D),\qquad
\log\bigl(J_\rho(D)\Lambda_\rho(D)^2\bigr)
=2L_\rho D+O_\rho(\log D)
\tag{NSP-4}
$$

for an explicit finite $L_\rho$. No continued arithmetic coefficient at $s=1/2$ occurs. The constants are uniform when a spin row opens arbitrarily close to the outer band boundary. The statement is for fixed $\rho>1$; it does not assert uniformity as $\rho\downarrow1$.

This proves an exponential, rather than merely qualitative, inverse estimate for the actual all-row neutral problem. The constants are deliberately generous. This estimate alone does not show that an initial seed or its corrected total variation fits a Cardy exponent. In particular, it does not establish a new asymptotic integral gap.

## Measure and operator

The row $j$ of $\Omega_b$ is

$$
|j|\le E\le\tau(b,j)=b+\frac{j^2}{4b},\qquad |j|<2b.
\tag{NSP-5}
$$

Represent parity-even functions on $j\ge0$ and use $d\Omega_j=\eta_jd\omega_j$, where $\eta_0=1$, $\eta_j=2$ for $j>0$, $d\omega_0=dE/E$, and $d\omega_j=dE/\sqrt{E^2-j^2}$ otherwise. Write

$$
H_b=L^2(\Omega_b,w\,d\Omega),\qquad
d\nu=w^{-1}d\Omega.
\tag{NSP-6}
$$

The neutral subspace is the kernel of every row functional $q_j\mapsto\int E^kq_j\,d\omega_j$ for $k=0,1,2$, together with $q_0\mapsto\int\sqrt E\,q_0\,dE/E$. Let $\Pi_C$ be its orthogonal projection. The representers are $w^{-1}E^k$ on each row and $w_0^{-1}\sqrt E=E$ on the scalar row. These functionals are bounded on $H_C$.

The kernel $\mathcal H$ is the absolutely convergent cosine-minus-one kernel (NSI-7) in [neutral-seed-inverse.md](neutral-seed-inverse.md), averaged over opposite input spins and integrated against $d\Omega$. It is symmetric in the physical measure. Its Hilbert-space adjoint is

$$
\mathcal H^*=w^{-1}\mathcal H w.
\tag{NSP-7}
$$

Row mass cancels the continued constant, and the scalar square-root moment cancels the scalar rank term. Thus (NSP-1) is the actual neutral correction map. No approximation of the arithmetic kernel is made in this note.

## Polynomial real-axis bound

For real physical arguments, set $z=4\pi\sqrt{EE'}$. The two cosine phases have sum at most $z/m$. Since $|S(j,J;m)|\le m$,

$$
|\mathcal H_{jJ}(E,E')|
\le\sum_{m\ge1}\min\left(4,\frac{z^2}{m^2}\right)
\le9z=36\pi\sqrt{EE'}.
\tag{NSP-8}
$$

For $z\le1$, use $\zeta(2)z^2\le9z$. For $z\ge1$, split at $\lceil z\rceil$: the first part is at most $8z$ and the remaining part is at most $z$. This bound also holds for the parity-averaged kernel.

Set $K_H=36\pi$. Elementary row integrals give, for $b\ge1$,

$$
\int_{\Omega_b}Ew\,d\Omega\le6b^2,
\qquad
\int_{\Omega_b}Ew^{-1}\,d\Omega\le5b^2,
\qquad
\int_{\Omega_b}E^2w\,d\Omega\le9b^3.
\tag{NSP-9}
$$

For example, the nonzero-row contribution to $\int E\,d\Omega$ is $2\sqrt{\tau(b,j)^2-j^2}=2b-j^2/(2b)\le2b$ per positive row; there are fewer than $2b$ such rows. The scalar contributions are $2\sqrt b$, $2b^{3/2}/3$, and $2b^{3/2}/3$ in the three displayed integrals respectively.

Consequently, with

$$
B_\rho(D)=1+K_H\sqrt{30}\,\rho D^2,
\tag{NSP-10}
$$

one has $\|(1+\mathcal H^*)R_{\Omega_D}^*\|\le B_\rho(D)$. The constraint projection cannot increase this Hilbert-space norm. In particular, the constraint coefficients below need no exponentially ill-conditioned Gram estimate.

## Adjoint equation and uniform observation interval

For $v\in H_D$, extend it by zero to $\Omega_C$, and define

$$
b=A_D^*v,\qquad h=wv,\qquad
\psi=(1-\Pi_C)(v+\mathcal H^*v),\qquad
p=w\psi,\qquad F=\mathcal Hh-p.
\tag{NSP-11}
$$

On an ordinary row, $p_j$ is a polynomial of degree at most $2$ in $E$. On the scalar row, $p_0$ lies in $\operatorname{span}\{1,\sqrt E,E,E^2\}$. Moreover, $\|\psi\|_{H_C}\le B_\rho(D)\|v\|_{H_D}$. The exact equations are

$$
b=v+w^{-1}F\quad\hbox{on }\Omega_D,
\qquad b=w^{-1}F\quad\hbox{on }\Omega_C\setminus\Omega_D.
\tag{NSP-12}
$$

Thus it suffices to propagate the observed analytic function $F$ from the annulus into the interior, using the measure $d\nu$.

Put

$$
d=\frac{(\rho-1)^2}{\rho},\quad
\ell=\frac d2,\quad \ell_0=\frac{\sqrt\rho-1}{2},\quad
B=2\rho,\quad B_0=\sqrt\rho,\quad
Q=\max\left(\frac{8B}{\ell},\frac{8B_0}{\ell_0}\right).
\tag{NSP-13}
$$

For each nonzero interior row $j<2D$, the annulus width satisfies

$$
\tau(C,j)-\tau(D,j)
=(\rho-1)D\left(1-\frac{j^2}{4\rho D^2}\right)\ge dD.
\tag{NSP-14}
$$

Choose its observation interval

$$
\tau(D,j)+\frac{dD}{4}\le E\le
\tau(D,j)+\frac{3dD}{4}.
\tag{NSP-15}
$$

In the coordinate $x=E/D$, this interval has length $\ell$, lies in $[0,B]$, and is separated from the threshold by $dD/4$. On it, $d\nu_j\ge dx/\rho$. Hence the unweighted observation norm is at most $\sqrt\rho\,\|b_j\|_{H_C}$.

For the scalar row use $u=\sqrt{E/D}$. Then $d\nu_0=2\sqrt D\,du$ exactly. Choose the middle half of $[1,\sqrt\rho]$ as observation interval, of length $\ell_0$. The origin has disappeared from the propagation measure: the scalar interior is the ordinary interval $0\le u\le1$.

## Explicit complex bound

Take the complex disk radii $4QB$ for $x=E/D$ and $4QB_0$ for $u=\sqrt{E/D}$, and set

$$
R=\max\{4QB,(4QB_0)^2\},\qquad
c=4\pi\sqrt{2(R+2)}.
\tag{NSP-16}
$$

Every resulting complex energy satisfies $|E|\le RD$. For a physical input $E'\le2D$, the absolute sum of the two complex cosine arguments is at most $4\pi\sqrt{(|E|+j)E'}$. The estimate $\cosh t-1\le t^2\cosh(t)/2$, followed by $|S|\le m$, proves

$$
|\mathcal Hh(E,j)|
\le48\pi^2\zeta(2)(R+2)D^{5/2}e^{cD}\|v\|_{H_D}.
\tag{NSP-17}
$$

Here $\int E'|h|\,d\Omega\le3D^{3/2}\|v\|_{H_D}$ follows from (NSP-9). The same bound applies to the entire function $u\mapsto\mathcal Hh(Du^2,0)$.

The finite-degree projection polynomial has a uniform complex bound as well. One explicit choice is

$$
P_0=\frac{5(16Q+3)^4}{\sqrt2\,\rho^{1/4}},\qquad
P_1=3\sqrt{\frac\rho\ell}
\left(1+\frac{4(R+B)}\ell\right)^2,\qquad
P=\max\{P_0,P_1\}.
\tag{NSP-18}
$$

Indeed, expand $p_j$ in shifted Legendre polynomials on (NSP-15), using its $L^2$ norm and $d\nu_j\ge dx/\rho$. For the scalar polynomial use the interval $0\le u\le\sqrt\rho$ and its degree at most $4$. The elementary complex bound $|P_n(z)|\le(2|z|+1)^n$ gives (NSP-18). The scalar estimate has the additional favorable factor $D^{-1/4}\le1$. Thus, on the stated disks, $|p_j|\le P B_\rho(D)\|v\|_{H_D}$ for every interior row. This argument uses only rows $j<2D$, whose full outer bands have uniform width; it does not invert a Gram matrix on a nearly empty outer row.

Define the explicit constant

$$
K=1+48\pi^2\zeta(2)(R+2)
+P\bigl(1+K_H\sqrt{30}\rho\bigr).
\tag{NSP-19}
$$

Equations (NSP-17)--(NSP-19) imply the common disk bound

$$
|F_j|\le K(1+D)^3e^{cD}\|v\|_{H_D}.
\tag{NSP-20}
$$

On the scalar disk this means $F_0(Du^2)$, which is entire in $u$, including its square-root projection term.

## Analytic propagation

The needed polynomial inequality is elementary. If $J\subset[0,B_*]$ has length $\ell_*$ and $P_N$ has degree at most $N$, expansion in the orthonormal shifted Legendre basis gives

$$
\sup_{[0,B_*]}|P_N|
\le\frac{N+1}{\sqrt{\ell_*}}
\left(\frac{8B_*}{\ell_*}\right)^N
\|P_N\|_{L^2(J)}.
\tag{NSP-21}
$$

For example, the mapped argument has modulus at most $2B_*/\ell_*$; the complex bound used above dominates every Legendre polynomial there. The sum of the squared normalization factors is $(N+1)^2/\ell_*$. This proves (NSP-21) for complex coefficients as well as real ones.

Approximate each entire $F_j$ by its degree-$N$ Taylor polynomial at zero in its scaled variable. Because its disk radius is $4Q$ times the real interval radius, the uniform approximation error is at most $2M(4Q)^{-N}$ when the disk bound is $M$. Combining this with (NSP-21) bounds the propagated approximation error by $4(N+1)M4^{-N}$.

The total interior propagation measure satisfies

$$
\nu(\Omega_D)=2\sqrt D+
2\sum_{1\le j<2D}\log\frac{2D}{j}\le6D.
\tag{NSP-22}
$$

The sum is bounded by the integral of the decreasing function $\log(2D/x)$ from $0$ to $2D$. Choose

$$
N(D)=\left\lceil
\frac{cD+4\log(1+D)+\log(8\sqrt6K)}{\log2}
\right\rceil.
\tag{NSP-23}
$$

Since $(N+1)4^{-N}\le2^{-N}$ for $N\ge1$, (NSP-20), (NSP-22), and (NSP-23) make the combined error in $L^2(\Omega_D,d\nu)$ at most $\|v\|_{H_D}/2$.

The observation part of the same calculation gives

$$
\|F\|_{L^2(\Omega_D,d\nu)}
\le (N+1)Q^N
\max\left\{\ell_0^{-1/2},
\sqrt{\frac{2\rho\log(2D)}\ell}\right\}
\|b\|_{H_C}+\frac12\|v\|_{H_D}.
\tag{NSP-24}
$$

For the nonzero rows, $\nu_j(\Omega_D)=2\log(2D/j)\le2\log(2D)$. For the scalar row the factors $2\sqrt D$ in the observation and interior norms cancel.

Using (NSP-12), define

$$
\Lambda_\rho(D)=2\left[
1+(N(D)+1)Q^{N(D)}
\max\left\{\ell_0^{-1/2},
\sqrt{\frac{2\rho\log(2D)}\ell}\right\}
\right].
\tag{NSP-25}
$$

Then $\|v\|_{H_D}\le\Lambda_\rho(D)\|A_D^*v\|_{H_C}$. Therefore $A_DA_D^*\ge\Lambda_\rho(D)^{-2}I$, and

$$
\mathcal R_D=A_D^*(A_DA_D^*)^{-1}
\tag{NSP-26}
$$

is an actual right inverse with norm at most $\Lambda_\rho(D)$. Its image is neutral because the image of $A_D^*$ is neutral. The total-variation statement in (NSP-2) follows from $\int_{\Omega_C}w^{-1}d\Omega\le6C$.

Finally, (NSP-23)--(NSP-25) give (NSP-4) with

$$
L_\rho=\frac{c\log Q}{\log2}.
\tag{NSP-27}
$$

## Annulus pointwise bound and opening row

It remains to justify a pointwise bound, rather than replacing it by the Hilbert-space estimate. Put

$$
U_\rho(D)=K_H\sqrt{12\rho}\,D^{3/2},\qquad
\chi=\sqrt{1+d/4},\qquad
T_\rho=1+\sqrt{15\chi}.
\tag{NSP-28}
$$

Equation (NSP-8) implies $\sup_{\Omega_C}|\mathcal Hh|\le U_\rho(D)\|v\|_{H_D}$. For an interior row, (NSP-18) controls its projection polynomial on the full real outer band, so on its annulus

$$
|A_D^*v|\le(1+\sqrt{2C})
\bigl(U_\rho(D)+PB_\rho(D)\bigr)\|v\|_{H_D}.
\tag{NSP-29}
$$

Consider instead a row $j\ge2D$ that exists only in the outer band. Its direct extended $v$ vanishes, and its adjoint value is $(1-P_{j,2})\mathcal Hh$, where $P_{j,2}$ is the physical $L^2$ projection onto polynomials of degree at most $2$. If its width is $s=\tau(C,j)-j$, then $s\le dD$. Under $E=j+sx$, its measure is a constant times

$$
x^{-1/2}\left(1+\frac{s}{2j}x\right)^{-1/2}dx,
\qquad 0\le x\le1,
\tag{NSP-30}
$$

whose variable factor lies between $\chi^{-1}$ and $1$, regardless of how small $s$ is. For the reference weight $x^{-1/2}dx$, the degree-$2$ projection kernel has diagonal at most $(1+5+9)/2=15/2$: use the normalized even Legendre polynomials $P_0(\sqrt x),P_2(\sqrt x),P_4(\sqrt x)$. Comparing weights then gives

$$
\|P_{j,2}\|_{L^\infty\to L^\infty}\le\sqrt{15\chi},
\qquad
\sup_{\text{outer-only row}}|A_D^*v|
\le T_\rho U_\rho(D)\|v\|_{H_D}.
\tag{NSP-31}
$$

This is why a nearly opened row introduces no inverse-width or fractional-part loss.

Also, for arbitrary $q\in H_C$,

$$
\sup_{\Omega_C}|\mathcal Hq|
\le K_H\sqrt{10}\,C^{3/2}\|q\|_{H_C}.
\tag{NSP-32}
$$

Combining (NSP-10), (NSP-29), (NSP-31), and (NSP-32), an explicit sufficient choice is

$$
\begin{aligned}
J_\rho(D)={}&(1+\sqrt{2C})
\bigl(U_\rho(D)+PB_\rho(D)\bigr)
+T_\rho U_\rho(D)\\
&+K_H\sqrt{10}\,C^{3/2}B_\rho(D).
\end{aligned}
\tag{NSP-33}
$$

It is polynomial in $D$. Apply this estimate to $v=(A_DA_D^*)^{-1}r$, whose norm is at most $\Lambda_\rho(D)^2\|r\|_{H_D}$, to obtain (NSP-3). The exterior representative supplied by this formula is continuous on each annulus row; values at its interface with the interior are taken from the exterior side.

## Consequence and remaining question

For a neutral approximate seed, the exact interior repair now has explicit total-variation and annulus costs. If its residual norm decays at rate $e^{-\sigma D+o(D)}$, these bounds give repair total variation at rate at most $e^{(L_\rho-\sigma)D+o(D)}$ and annulus response at rate at most $e^{(2L_\rho-\sigma)D+o(D)}$. The vacuum and a protected gap atom remain fixed because the repair is a neutral density in the finite band.

The real-axis estimate (NSP-8) also bounds the exterior response of a compact positive-energy seed in terms of its square-root energy moment; the separate [neutral-seed tail estimate](neutral-seed-tail.md) records that application. What remains is to obtain a growing-charge family whose initial mass, residual accuracy, and annulus margin satisfy the resulting budgets. The propagation theorem removes an unspecified continuous inverse from that question; it does not supply the missing family by itself.
