# Certified continuous inverse for the neutral seed

## Result

At the actual pilot parameters

$$
a=4,\qquad D=\frac35,\qquad C=\frac{36}{25},
\tag{NSI-1}
$$

the full continuous interior equation has a bounded right inverse after imposing the ten neutral moment conditions used by the second-moment version of the [affine-neutral seed pilot](affine-neutral-seed-pilot.py). This statement includes every arithmetic denominator and every physical input row in the shaped band. It does not assume positivity of a sampled matrix or an unspecified inverse constant.

Write $I=\Omega_D$, $X=\Omega_C\setminus\Omega_D$, and let $\mathcal H$ be the regular cosine kernel defined below. There is a linear operator $\mathcal R$ such that, for every interior residual $r$ in the weighted space specified below,

$$
q=\mathcal Rr\in\mathcal N,\qquad
(q+\mathcal Hq)|_I=r,\qquad
\|q\|_{H_C}<11181\|r\|_{H_D},
\tag{NSI-2}
$$

and, with the exterior representative of $q$ at the annulus boundary,

$$
\sup_X|q+\mathcal Hq|<50001\|r\|_{H_D}.
\tag{NSI-3}
$$

Thus an exactly neutral seed with interior residual norm at most $25$ and an annulus margin larger than $1250025$ can be corrected to an exact interior solution while preserving that margin's positivity. The protected atom and the vacuum are not part of $q$; they remain fixed. These are finite-charge results. They do not establish a large-charge family, the global exterior control and integer transfer required for a spectrum, or a new value of $\gamma_{\mathbb Z}$.

The reproducible interval calculation is [neutral-seed-inverse.py](neutral-seed-inverse.py), with its completed output in [neutral-seed-inverse.json](neutral-seed-inverse.json). The relevant preceding analytic setup is the neutral-source cancellation used in [hybrid-edge-completion.md](hybrid-edge-completion.md); this note supplies an actual continuous inverse and an actual annulus response bound.

## Space and constraint

Work in the parity-even sector. A function is represented by its rows $j=0,1,2$, with physical measure

$$
d\Omega_j=\eta_j\,d\omega_j,\qquad
\eta_0=1,\quad\eta_1=\eta_2=2,\qquad
d\omega_0=\frac{dE}{E},\quad
d\omega_j=\frac{dE}{\sqrt{E^2-j^2}}\quad(j>0).
\tag{NSI-4}
$$

The shaped row is $j\le E\le\tau(b,j)=b+j^2/(4b)$ when $j<2b$. Consequently $I$ contains rows $0,1$ and $\Omega_C$ contains rows $0,1,2$. Set $w_0(E)=E^{-1/2}$ and $w_j(E)=1$ for $j>0$, and define $H_b=L^2(\Omega_b,w\,d\Omega)$. In particular, the scalar norm is $\int_0^b|f_0(E)|^2E^{-3/2}\,dE$.

The closed subspace $\mathcal N\subset H_C$ consists of the functions satisfying

$$
\int E^kq_j(E)\,d\omega_j(E)=0
\quad(j=0,1,2;\ k=0,1,2),\qquad
\int\sqrt E\,q_0(E)\,\frac{dE}{E}=0.
\tag{NSI-5}
$$

All ten constraints are bounded on $H_C$. Their representers, up to harmless nonzero row factors, are

$$
L_0=(E^{1/2},E^{3/2},E^{5/2},E),\qquad
L_1=L_2=(1,E,E^2).
\tag{NSI-6}
$$

Let $L$ denote the column of representers, $G_L=L^*L$, and $\Pi=1-LG_L^{-1}L^*$ the orthogonal projection onto $\mathcal N$.

The scalar weight is useful here because both the row-mass constraint and the scalar square-root constraint have bounded representers, while the regular kernel remains Hilbert--Schmidt on the bounded band. No unbounded point evaluation on the interior Hilbert space is used in the annulus estimate.

## Kernel and finite operator

For signed physical spins, define

$$
\mathcal H_{jJ}(E,E')=
2\sum_{m\ge1}\frac{S(j,J;m)}m
\left[
\cos\!\left(\frac{2\pi\sqrt{(E+j)(E'+J)}}m\right)
\cos\!\left(\frac{2\pi\sqrt{(E-j)(E'-J)}}m\right)-1
\right].
\tag{NSI-7}
$$

Here $S(j,J;m)=\sum_{r\bmod m,(r,m)=1}\exp(2\pi i(jr+Jr^{-1})/m)$ is real. The elementary estimate $|S(j,J;m)|\le m$ makes this cosine-minus-one series absolutely convergent. For the parity representation, average the columns $J$ and $-J$ when $J>0$ and integrate against $d\Omega_J$ from (NSI-4). The resulting kernel is symmetric in the physical measure.

The continued constant term in each input row vanishes on $\mathcal N$ by its mass condition. The scalar rank term proportional to $\sqrt{EE'}$ vanishes by the last condition in (NSI-5). The total Taylor degrees $1$ and $2$ of (NSI-7) also vanish on $\mathcal N$, since their input dependence is polynomial of degree at most $2$. Therefore the actual neutral correction is governed by

$$
A=R_I(1+\mathcal H)\Pi:H_C\longrightarrow H_D,
\tag{NSI-8}
$$

without evaluating any continued nonzero-spin coefficient at $s=1/2$.

Take $K=40$ and $M=1200$. In (NSI-7), retain denominators $m\le M$ and total Taylor degrees $3\le n\le K$. Call the resulting polynomial kernel $\mathcal H_{K,M}$ and set $A_0=R_I(1+\mathcal H_{K,M})\Pi$. Its coefficients are evaluated with Arb intervals, including the Kloosterman sums. The finite computation uses $4096$ bits; lower precision can fail because the monomial Gram matrices are poorly conditioned.

The finite range required for $A_0A_0^*-1$ is contained in

$$
V_D=\operatorname{span}\{E^{i/2}\mathbf1_{j=0}:1\le i\le81\}
\oplus\operatorname{span}\{E^n\mathbf1_{j=1}:0\le n\le40\}.
\tag{NSI-9}
$$

It has dimension $122$. The corresponding full-band space $V_C$ adds the $41$ monomials on row $2$ and has dimension $163$. All constraint representers are included. The operator $A_0A_0^*$ is exactly the identity on $V_D^\perp$.

For completeness, the matrix in the certificate can be constructed without quadrature. Let $G_D,G_C$ be the weighted Gram matrices of these bases. Let $U_D$ embed physical monomials $E^n$, and let $V_D^{\rm emb},V_C^{\rm emb}$ embed their weighted duals $w^{-1}E^n$. Let $C_K$ be the symmetric physical polynomial coefficient matrix, and let $L_D,L_C$ be the constraint coefficient matrices. Define

$$
T=G_DU_DC_K,\qquad
Z=G_DL_D+T(V_C^{\rm emb})^TG_CL_C.
\tag{NSI-10}
$$

The bilinear-form matrix of $A_0A_0^*$ on $V_D$ is

$$
\begin{aligned}
F={}&G_D+T(V_D^{\rm emb})^TG_D+G_DV_D^{\rm emb}T^T\\
&+T(V_C^{\rm emb})^TG_CV_C^{\rm emb}T^T-ZG_L^{-1}Z^T.
\end{aligned}
\tag{NSI-11}
$$

Every Gram entry is an elementary integral. On a nonzero row, putting $t=\log(2b/j)$ and $E_*=\tau(b,j)$ gives the recurrence

$$
M_0=2t,\quad M_1=2\sqrt{E_*^2-j^2},\quad
M_n=\frac{2E_*^{n-1}\sqrt{E_*^2-j^2}}n+
\frac{(n-1)j^2}{n}M_{n-2}.
\tag{NSI-12}
$$

The factor $2$ is the parity multiplicity. Scalar moments are direct powers of $b$.

All $122$ interval LDL pivots of $F-8\cdot10^{-9}G_D$ are strictly positive. It follows, including the infinite-dimensional orthogonal complement, that

$$
A_0A_0^*\ge\mu I,\qquad \mu=8\cdot10^{-9}.
\tag{NSI-13}
$$

This is an operator coercivity certificate, rather than a sampled singular-value calculation.

## Full arithmetic tail

For $p\ge1$, write

$$
N_{w,p}(b)^2=\int_{\Omega_b}E^{2p}w\,d\Omega,
\qquad N_{w^{-1},p}(b)^2=\int_{\Omega_b}E^{2p}w^{-1}\,d\Omega,
\quad
T_K(z)=\frac{z^{2K+2}}{(2K+2)!}
\left(1-\frac{z^2}{(2K+3)(2K+4)}\right)^{-1}.
\tag{NSI-14}
$$

The displayed $T_K$ bounds the omitted positive even series whenever its denominator is positive. On $I\times\Omega_C$, the sum of the two cosine phases is at most $4\pi\sqrt{EE'}\le z=8\pi\sqrt{DC}$. Homogeneity and $EE'\le4DC$ then bound the Taylor remainder by a constant times $E^3E'^3$. Summing $|S|\le m$ gives

$$
\delta_{\rm Taylor}\le
\frac{2\zeta(2K+2)T_K(z)}{(4DC)^3}
N_{w,3}(D)N_{w^{-1},3}(C)
<9.078\cdot10^{-12}.
\tag{NSI-15}
$$

For the denominator tail, the first three total Taylor degrees have been removed using (NSI-5). The bound $\sum_{m>M}m^{-6}\le(5M^5)^{-1}$ gives the following convenient, deliberately loose estimate:

$$
\delta_{\rm arithmetic}\le
\frac{(8\pi)^6\cosh(z/(M+1))}{6!\,5M^5}
N_{w,3}(D)N_{w^{-1},3}(C)
<1.403\cdot10^{-10}.
\tag{NSI-16}
$$

For example, the elementary cosine-tail bound with $2(4\pi)^6$ in the numerator is already sufficient; (NSI-16) is larger by a factor $32$. This surplus is retained in the certificate. Projection by $\Pi$ has norm $1$, so (NSI-15)--(NSI-16) imply

$$
\|A-A_0\|\le\delta<1.494\cdot10^{-10},\qquad
\sqrt\mu-\delta>8.94425\cdot10^{-5}.
\tag{NSI-17}
$$

Set $\mathcal R_0=A_0^*(A_0A_0^*)^{-1}$ and

$$
\mathcal R=\mathcal R_0
\bigl[1+(A-A_0)\mathcal R_0\bigr]^{-1}.
\tag{NSI-18}
$$

The inverse in brackets is a convergent Neumann inverse. This constructs the actual right inverse, proves (NSI-2), and preserves all ten neutral constraints exactly.

## Annulus response

The pointwise annulus bound is obtained separately from the Hilbert-space norm. On $X$, the finite operator

$$
(1+\mathcal H_{K,M})\mathcal R_0
\tag{NSI-19}
$$

annihilates $V_D^\perp$ and has polynomial coefficients. If its row at $x\in X$ is written $n(x)F^{-1}G_D$ in the interior coefficient basis, its squared norm is $n(x)F^{-1}G_DF^{-1}n(x)^T$. This is a polynomial of degree at most $162$ in $\sqrt E$ on the scalar row, and at most $80$ in $E$ on a nonzero row. The script constructs this polynomial through interval matrix solves.

Each annulus row is split into $64$ equal intervals in its polynomial variable. Every Bernstein coefficient of the squared-norm polynomial is strictly below $50000^2$. The convex-hull property therefore proves the uniform finite-operator gain bound $50000$ over the whole annulus. The floating-point maxima printed in the JSON are display diagnostics; the interval comparisons with $50000^2$ are the certificate.

For the full output kernel, the largest actual band energy is $E_C=C+1/C$, since the largest physical row is $j=2$. Let $z_C=4\pi E_C$. The same elementary remainders give the uniform annulus functional error

$$
\eta_X\le
\left[
\frac{2\zeta(2K+2)T_K(z_C)}{E_C^3}
+\frac{(8\pi)^6E_C^3\cosh(z_C/(M+1))}{6!\,5M^5}
\right]N_{w^{-1},3}(C)
<5.289\cdot10^{-6}.
\tag{NSI-20}
$$

Combining the finite gain, this output error, and (NSI-18) proves

$$
\sup_{\|r\|_{H_D}=1}\sup_X|(1+\mathcal H)\mathcal Rr|
\le\frac{50000+\eta_X/\sqrt\mu}{1-\delta/\sqrt\mu}
<50000.143<50001.
\tag{NSI-21}
$$

This establishes (NSI-3) without interpreting $L^2$ control as pointwise control.

## Reproduction and limitation

From the research unit directory, run:

```sh
uv run --with python-flint work/neutral-seed-inverse.py
```

The default calculation takes about half a minute on the recorded machine. The optional `--export-kernel <path>` writes the finite polynomial coefficient matrix as full-precision Arb interval strings, allowing a separate seed-residual calculation to use exactly the same arithmetic kernel.

The certificate supplies the continuous inverse needed by the actual $a=4$ affine-neutral construction. Certifying a particular seed still requires its exact moment projection, its continuous interior residual norm, and its continuous annulus margin. A finite-charge success by itself does not control the weighted deficit as $a\to\infty$; that remains the substantive large-charge question.
