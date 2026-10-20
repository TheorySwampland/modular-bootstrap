# Quantitative endpoint control for a fixed repair family

The actual compact-band source of a near-null and threshold feature cannot have an arbitrarily long string of small endpoint derivatives: derivatives through order $O(C)$ control its coefficients with an $e^{O(C)}$ loss. This gives a quantitative input to a distant-reservoir analysis. The later [finite-window observation theorem](endpoint-gram.md) combines it with endpoint localization to obtain a lower function and derivative Gram $\exp[-O(C\log(CR))]$ for every $R\ge A(C+2)^P$ at integer cutoff.

The [entry](../ENTRY.md) was read in full. The source and threshold notation is from [feature compatibility](feature-compatibility.md), and the finite integer design is [augmented reserve](augmented-reserve.md). All limits below distinguish a fixed family from growing cutoff. The derivation is new and has not received separate independent review.

## Endpoint jet bound

Fix $0<\eta<1$. There are constants $A,B,K$, independent of $C\ge2$, such that the following holds for the actual accepted operator. Constants may depend on $\eta$ and on the absolute constant in the accepted band-inverse estimate. Let

$$
h\in\mathcal D_{C,\eta},\qquad
w=h-\alpha z_C|_{\mathcal B_C},\qquad
T=\|h\|_{\mathcal H_C}+|\alpha|.
\tag{1}
$$

Every source row has its analytic representative at $E=C$. With $N=\lceil KC\rceil$,

$$
\boxed{\quad
\max_{|J|<C}\max_{0\le k\le N}
\frac{C^k}{k!}\,|w_J^{(k)}(C)|
\ge e^{-BC}T.
\quad}
\tag{2}
$$

Thus the normalized endpoint-jet map has a lower singular-value bound $e^{-O(C)}$ when the parameter norm is the Hilbert norm of $h$ together with the scalar coefficient. This is a uniform statement as $C$ grows. No numerical value for the absolute constants in (2) is claimed.

### Complex source bound

Write $W_J(r)=w_J(r^2)$ and $r_0=\sqrt C$. The near-null relation gives

$$
h=R_C h',\qquad
\|h'\|_{\mathcal H_C}\le(1-\eta)^{-1}\|h\|_{\mathcal H_C}.
\tag{3}
$$

On the disk $|r-r_0|\le2\sqrt C$, one has $|r|\le3\sqrt C$ and $|r^2\pm J|\le10C$. The two cosine factors in a denominator summand are bounded by $\exp(4\pi\sqrt{20}\,C/m)$. Retaining the subtracted constant supplies the summable $m^{-2}$ factor. Cauchy–Schwarz against the source measure then gives an $e^{AC}$ bound for (3), after absorbing polynomial factors.

For the threshold feature use its bounded finite-measure formula, not a Hilbert-space bound on $t$. The complex kernel column defines a finite measure in the low band, with norm at most $e^{AC}$. Applying the accepted $\|\mathcal I_C\|\le e^{KC}$ and the finite-measure bound for $t$ yields the same type of estimate. Consequently

$$
\max_{|J|<C}\sup_{|r-r_0|\le2\sqrt C}|W_J(r)|
\le e^{AC}T.
\tag{4}
$$

The scalar square-root term is linear in $r$, so it causes no singularity in this disk.

### A lower bound somewhere in the source band

Normalize $T=1$ and put

$$
d=\max\left\{
\sup_{0\le r\le\sqrt C}|W_0(r)|,
\max_{0<|J|<C}\sup_{\sqrt{|J|}\le r\le\sqrt C}|W_J(r)|
\right\}.
$$

Since $h_0(0)=0$ and $z_{C,0}(0)=-1$, one has $|\alpha|=|W_0(0)|\le d$. The finite-measure inverse gives $\sup_{\mathcal B_C}|z_C|\le e^{A_0C}$. Hence

$$
|h_J(E)|\le d(1+e^{A_0C})=:b
\tag{5}
$$

on the physical band. Independently, (3) and the real kernel estimate imply

$$
|h_0(E)|\le L_C\sqrt E\,\|h\|_{\mathcal H_C},
\qquad L_C\le\operatorname{poly}_\eta(C).
\tag{6}
$$

The nonzero-row reference mass is $O(C)$, because $\sum_{1\le|J|<C}\operatorname{arcosh}(C/|J|)=O(C)$. Combining (5) and (6), and using $\|h\|\le1$, gives, whenever $b\le L_C\sqrt C$,

$$
\|h\|_{\mathcal H_C}^2
\le b^2\left[O(C)+1+\log\left(\frac{CL_C^2}{b^2}\right)\right].
\tag{7}
$$

The scalar term here is obtained by integrating $\min\{b^2,L_C^2E\}/E$. Choosing a sufficiently large constant $B_0$, the assumption $d<e^{-B_0C}$ makes the right side of (7) less than $1/4$ and also gives $|\alpha|<1/2$, contradicting $T=1$. Thus

$$
d\ge e^{-B_0C}.
\tag{8}
$$

This argument handles the infinite scalar reference mass explicitly; it does not use an invalid uniform-to-Hilbert norm estimate at zero.

### Transfer to endpoint derivatives

Write the Taylor expansion at $r_0$ as

$$
W_J(r_0+\sqrt C\,t)=\sum_{k\ge0}b_{J,k}t^k,
\qquad
b_{J,k}=\frac{C^{k/2}}{k!}\,W_J^{(k)}(r_0).
$$

By (4), $|b_{J,k}|\le e^{AC}2^{-k}T$. On the source interval, $-1\le t\le0$. Taking $N=KC$ with $K$ large enough makes the tail smaller than half the lower bound (8). Therefore

$$
\max_{J,k\le N}|b_{J,k}|\ge e^{-B_1C}T.
\tag{9}
$$

To return to energy derivatives, put $a_{J,l}=C^lw_J^{(l)}(C)/l!$. Since $E=C(1+t)^2$,

$$
\sum_{k\ge0}b_{J,k}t^k
=\sum_{l\ge0}a_{J,l}(2t+t^2)^l.
\tag{10}
$$

For $k\le N$, only $l\le k$ enter, and the sum of the absolute coefficients in this triangular change is at most $3^{k+1}$. Equations (9) and (10) prove (2).

## Relation to the high-frequency endpoint

For a source row $j$, the upper endpoint of the $m=1$ sum phase is

$$
\lambda_j=2\pi\left(\sqrt{C+j}+\sqrt{C-j}\right),
\qquad
v_j=\lambda'_j(C)=\frac{\lambda_j}{2\sqrt{C^2-j^2}}.
\tag{11}
$$

These endpoints lie above every $m\ge2$ frequency and every $m=1$ difference-phase frequency. The arithmetic constant and scalar rank term have frequency zero. The exact change of variable along the sum phase is $d\omega_j=2d\lambda/\lambda$.

For integer $C$, the distinct endpoints indexed by $|j|$ have separation at least $\pi/(2C^{3/2})$. The antisymmetric distinction between $j$ and $-j$ in output row $1$ has factor

$$
\rho_j=\frac{j}{C+\sqrt{C^2-j^2}}\ge\frac{j}{2C}.
\tag{12}
$$

The accompanying [endpoint analysis](endpoint-reserve.md) proves that output rows $0$ and $1$ already distinguish the full source family modulo row constants. This makes the row selection in [feature compatibility](feature-compatibility.md) explicit for the actual kernel. The resulting endpoint jets are converted to a quantitative lower Gram on a distant finite real interval in [finite-window observation](endpoint-gram.md).

The distinction matters. A nonzero endpoint jet gives a nonzero algebraic oscillatory term after frequency localization. A formal leading term alone does not prove a lower bound for the complete unfiltered feature family. The [finite-window proof](endpoint-gram.md) includes the exterior convolution tail and the endpoint-expansion remainder, and isolates one positive carrier so that only a single Laurent polynomial needs conditioning. Passing its Lebesgue Gram bound to a finite reserve for the actual modular input still requires the thermal comparison and tail estimates.

## Exact correlation for a narrow rounding cell

There is a useful correlation between a scalar eigenmode target and its endpoint derivatives. Let $h$ be a single eigenfunction, $P_Ch=\lambda h$, so that its low-band response is $R_Ch=(\lambda-1)h$. Let $\nu$ be a signed change in one source row on $[C-\ell,C]$, with zero total mass and cumulative discrepancy bounded by $D$. Define

$$
m_k=\int\left(\frac{E-C}{C}\right)^k\,d\nu(E).
$$

Integration by parts gives

$$
m_0=0,\qquad |m_k|\le D\left(\frac\ell C\right)^k\quad(k\ge1).
\tag{13}
$$

For any $\ell$ inside the analytic Taylor radius at $C$,

$$
\int(R_Ch)_j\,d\nu
=(\lambda-1)\sum_{k\ge1}
\frac{C^kh_j^{(k)}(C)}{k!}\,m_k.
\tag{14}
$$

This identity is exact. It shows that a direction whose first endpoint jets vanish also has a suppressed target for a sufficiently narrow, mass-balanced rounding cell.

For comparison, resolve the two source signs as in [endpoint analysis](endpoint-reserve.md) and apply the same Taylor calculation to a symmetric source combination $H_j$ (with $H_0=h_0$ in the scalar case). A first nonzero symmetric upper-endpoint derivative of order $k$ produces an oscillatory coefficient proportional to

$$
\frac2{\lambda_j}H_j^{(k)}(C)v_j^{-k}R^{-k-1}.
\tag{15}
$$

At the level of this single leading coefficient, the ratio of the corresponding Taylor target term for $H_j$ to (15) is bounded by

$$
D|\lambda-1|\frac{\lambda_jR}{2}
\frac{(\ell v_jR)^k}{k!}.
\tag{16}
$$

Thus the dimensionless width is $\ell v_jR$. For rows $|j|\le\theta C$ with fixed $\theta<1$, $v_j=O_\theta(C^{-1/2})$, so $\ell\lesssim\sqrt C/R$ prevents a power of $R$ from appearing in this comparison. Near the highest spin edge, $v_j$ can be of order one, and the corresponding sufficient width is $\ell\lesssim R^{-1}$. The factorial in (16) must not be discarded when comparing orders $k$ proportional to $C$.

This is not yet a bound for the joint whitened target. A linear combination of eigenfunctions with different eigenvalues is transformed by $R_C$ before it is evaluated on the low cell. Small endpoint jets of that combination need not remain small after the diagonal eigenvalue multiplication. The threshold coordinate adds a further coupled source. In particular, writing $w=h-\alpha z_C$ gives on the low band

$$
R_Ch+\alpha z_C=-w+P_Ch,
\tag{17}
$$

and the small Hilbert norm of $P_Ch$ does not by itself control it in a poorly conditioned endpoint-jet metric. Equations (13)–(17) identify the target correlation and the precise remaining obstruction; they do not remove it.

## Rate that is still needed

The [finite-window theorem](endpoint-gram.md) replaces the ineffective nondecay subsequence by every $R\ge A(C+2)^P$ at integer $C$, with inverse Gram cost $\exp[O(C\log(CR))]$. Its logarithmic cost is too large by itself for the current cascade budget proportional to $C$ when $R$ grows polynomially with $C$.

Closing that budget requires a bound on the actual correlated target in the Gram metric, or a cancellation estimate for the complete repaired response. The endpoint jet bound (2), explicit row selection, narrow-cell identity (14), and the source-dependent endpoint seminorm retained in [finite-window observation](endpoint-gram.md), equation (35), supply concrete ingredients. The first Lebesgue observation radius is now polynomially bounded; a sufficient uniform cascade rate and its full actual-input reservoir estimates remain unproved.
