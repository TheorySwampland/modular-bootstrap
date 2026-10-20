# Two-row endpoint observation for the actual repair feature

The full near-null and threshold response features are independent modulo row constants already on output rows $J=0$ and $J=1$. No cutoff-dependent enlargement of the output row set is needed. The proof isolates the upper source endpoint in the exact cosine-frequency distribution of the $m=1$ kernel. Every $m\ge2$ term, the continued arithmetic constant, and the scalar rank term have frequency support below these endpoints.

The proof also gives explicit symmetric and antisymmetric endpoint coefficients. Their frequency separation and leading diagonal factors have polynomial bounds in the cutoff. The later [finite-window observation theorem](endpoint-gram.md) controls the localization tails and gives the original two-row function and derivative Gram a lower bound $\exp[-O(C\log(CR))]$ on every fixed relative interval with $R\ge A(C+2)^P$, for integer $C$. Endpoint singularity separation alone is not that quantitative bound.

The [entry](../ENTRY.md) was read in full. The kernel normalization is [Section 3](../input/paper/sections/03-local-repair.tex). The representation of the threshold feature and its scalar endpoint behavior are established in [feature compatibility](feature-compatibility.md). The calculations below are derived here and have not received independent review.

## Source and frequency

Fix $C\ge2$ and put $n=\lceil C\rceil-1$. Consider source functions $w_j$ on $|j|<e<C$, for $-n\le j\le n$, real analytic on these open intervals and through the upper endpoint $C$. Allow

$$
w_0(e)=\alpha+b\sqrt e+O(e)
\qquad(e\downarrow0),
\tag{1}
$$

with an analytic-in-$e$ plus scalar square-root representative. Require $w_j$ to be bounded at each nonzero spin edge. These hypotheses hold for

$$
w=h-\alpha z_C,
\qquad h\in\mathcal D_{C,\eta},
\tag{2}
$$

where the sign and scalar constant in (1) follow from $h_0(e)=O(\sqrt e)$ and $z_{C,0}(e)=-1+O(\sqrt e)$.

For $j\ge0$ define

$$
\begin{aligned}
\lambda_j(e)&=2\pi\bigl(\sqrt{e+j}+\sqrt{e-j}\bigr),
&\lambda_j&=\lambda_j(C),\\
p_j(e)&=\sqrt{e^2-j^2},
&v_j&=\lambda'_j(C)=\frac{\lambda_j}{2p_j(C)},\\
\rho_j&=\frac{\sqrt{C+j}-\sqrt{C-j}}{\sqrt{C+j}+\sqrt{C-j}}
=\frac{j}{C+\sqrt{C^2-j^2}}\quad(j\ge1).
\end{aligned}
\tag{3}
$$

The endpoint frequencies are strictly ordered:

$$
\lambda_0>\lambda_1>\cdots>\lambda_n,
\qquad
\lambda_n>\mu_C:=\max\{2\pi\sqrt C,\,2\pi\sqrt{2n}\}.
\tag{4}
$$

The exact change of variable on the plus branch is especially simple:

$$
e_j(\xi)=\frac{\xi^2}{16\pi^2}+\frac{4\pi^2j^2}{\xi^2},
\qquad
\frac{de}{p_j(e)}=\frac{2\,d\xi}{\xi},
\qquad \xi=\lambda_j(e).
\tag{5}
$$

The symmetric and antisymmetric source combinations will be

$$
s_0=w_0,
\qquad s_j=w_j+w_{-j},
\qquad d_j=w_j-w_{-j}\quad(j\ge1).
\tag{6}
$$

## Exact cosine transmutation

For $a>0$, integer output spin $J$, and real $r$, the following identity is exact:

$$
\cos\bigl(a\sqrt{r^2+J}\bigr)
=\cos(ar)+\int_0^a K_{a,J}(t)\cos(rt)\,dt,
\tag{7}
$$

where

$$
K_{a,J}(t)
=\sum_{\ell\ge1}
\frac{(-J)^\ell a(a^2-t^2)^{\ell-1}}
{2^{2\ell-1}(\ell-1)!\ell!}.
\tag{8}
$$

The series is entire in $J$ and $t$. In Bessel notation it is

$$
K_{a,J}(t)
=-aJ\,
\frac{J_1\bigl(\sqrt{J(a^2-t^2)}\bigr)}
{\sqrt{J(a^2-t^2)}},
\qquad K_{a,J}(a)=-\frac{aJ}{2},
\tag{9}
$$

with the quotient interpreted by its entire series. Thus no square-root choice or restriction $J\ge0$ is involved. Formula (7) follows by integrating the series (8) term by term and comparing the Taylor coefficients in $J$ with the entire left side. The beta integral, or repeated integration by parts of $\int_0^a(a^2-t^2)^{\ell-1}\cos(rt)\,dt$, gives those coefficients directly.

Put $a=2\pi\sqrt{e+j}$ and $b=2\pi\sqrt{e-j}$. The $m=1$ contribution before the subtracted constant is

$$
2\cos\bigl(a\sqrt{r^2+J}\bigr)
\cos\bigl(b\sqrt{r^2-J}\bigr).
\tag{10}
$$

Its positive cosine-frequency distribution has an atom of weight one at $\xi=a+b$. In the interval $|a-b|<\xi<a+b$, its ordinary density is

$$
\begin{aligned}
H_{J;a,b}(\xi)={}&K_{a,J}(\xi-b)+K_{b,-J}(\xi-a)\\
&+\int_{\xi-b}^{a}K_{a,J}(t)K_{b,-J}(\xi-t)\,dt.
\end{aligned}
\tag{11}
$$

Here $K$ is even in its second variable, so (11) also applies when the displayed arguments or integration limit are negative. One proof expands the product (7) and uses $2\cos(rt)\cos(ru)=\cos(r(t+u))+\cos(r(t-u))$. Equivalently, convolve the even frequency measures supported on $[-a,a]$ and $[-b,b]$. The condition $\xi>|a-b|$ makes the convolution interval exactly $[\xi-b,a]$.

The upper-edge value is

$$
H_{J;a,b}(a+b)=-\frac{J(a-b)}2.
\tag{12}
$$

This term changes sign when the source spin changes from $j$ to $-j$. It is the term that row $1$ observes after row $0$ has removed the symmetric source.

## Arithmetic separation

For fixed output spin $J$, every $m$ summand is entire in $r$. Its exponential type is at most

$$
\frac{2\pi}{m}\bigl(\sqrt{e+j}+\sqrt{e-j}\bigr)
\le\frac{4\pi\sqrt C}{m}.
\tag{13}
$$

The elementary bound

$$
\bigl|\operatorname{Im}\sqrt{z^2\pm J}\bigr|
\le |\operatorname{Im}z|+\sqrt{|J|}
$$

and the subtraction inside the kernel give a common polynomial real-axis bound with a summable $m^{-2}$ factor. The trivial arithmetic bound $|S(J,j;m)|\le m$ suffices. The source integral is convergent because the subtraction supplies a factor $e$ in the scalar source row. Therefore the full $m\ge2$ contribution has exponential type at most $2\pi\sqrt C$ and polynomial growth on the real line.

Its distributional Fourier transform is consequently supported in $[-2\pi\sqrt C,2\pi\sqrt C]$. The compact-support fact used here has an elementary contour proof: pair the Fourier transform with a smooth compactly supported test beyond the claimed type, write the pairing using its inverse transform, and shift the real contour vertically. The inverse transform decays faster than the entire function grows, so the pairing vanishes. This avoids any termwise absolute summation of unsubtracted constants.

The continued arithmetic term $2\mathbf1_{Jj\ne0}\mathcal Z_{J,j}(1/2)$ is constant in $r$, and its Fourier transform is supported at zero. The added scalar rank term is a multiple of $r$, whose distributional Fourier transform is also supported at zero. In particular, no lower bound or cancellation estimate for a Kloosterman sum or zeta value is required here.

For the $m=1$ term, the internal frequency satisfies

$$
|a-b|\le2\pi\sqrt{2|j|}\le\mu_C.
\tag{14}
$$

Thus the interval $(\mu_C,\infty)$ contains only the upper plus-branch contribution of $m=1$. The transmutation density (11) is analytic there away from the finitely many upper source endpoints $\lambda_j$.

## Row zero

Write $q_J(r)=(Q[w\,d\omega])_J(r^2)$. On the positive frequency interval $(\mu_C,\infty)$, the exact cosine-frequency density of $q_0$ is

$$
G_0(\xi)=\sum_{j=0}^{n}
\frac{2s_j(e_j(\xi))}{\xi}\,
\mathbf1_{\xi<\lambda_j}.
\tag{15}
$$

Indeed $K_{a,0}=0$, so the $m=1$ kernel is the sum of the plus and minus cosines, minus its constant. Formula (5) gives (15), while the minus branch lies below $\mu_C$.

Suppose $(R[w\,d\omega])_0(E)$ is constant for physical $E>0$. Its entire continuation in $r$ is the even function $q_0(r)$ plus the odd scalar rank term. Equality to a constant on the positive real axis and the identity theorem imply that the odd coefficient vanishes and $q_0$ is constant. Hence $G_0=0$ on $(\mu_C,\infty)$.

Near a particular $\lambda_j$, every summand in (15) other than the $j$th is analytic across the endpoint. The $j$th summand is an analytic germ multiplied by the indicator of the left half-interval. It can be analytic across the endpoint only if that germ vanishes. Consequently $s_j$ vanishes near $C$, and analyticity gives

$$
w_0=0,
\qquad w_{-j}=-w_j\quad(1\le j\le n).
\tag{16}
$$

This conclusion includes all upper endpoint derivatives, not only the endpoint value. For an antisymmetric source, row zero is in fact blind to every denominator: $S(0,j;m)$ is the Ramanujan sum and is unchanged by $j\mapsto-j$.

## Row one

Assume (16). The atoms at the plus frequency cancel between $j$ and $-j$. By (11), the positive-frequency density of $q_1$ above $\mu_C$ is

$$
G_1(\xi)=\sum_{j=1}^{n}
\mathbf1_{\xi<\lambda_j}
\int_{\xi}^{\lambda_j}
B_j(\xi,\lambda)d_j(e_j(\lambda))\,d\lambda,
\tag{17}
$$

where, with $a=2\pi\sqrt{e_j(\lambda)+j}$ and $b=2\pi\sqrt{e_j(\lambda)-j}$,

$$
B_j(\xi,\lambda)
=\frac{H_{1;a,b}(\xi)-H_{1;b,a}(\xi)}{\lambda}.
\tag{18}
$$

This kernel is analytic near each diagonal point $(\lambda_j,\lambda_j)$ and

$$
B_j(\lambda_j,\lambda_j)=-\rho_j\ne0.
\tag{19}
$$

If the row-one response is constant, then $G_1=0$ above $\mu_C$. At each distinct endpoint, the corresponding Volterra integral in (17) must therefore vanish as an analytic germ. Differentiating this integral yields a second-kind Volterra equation with nonzero diagonal coefficient (19). On a sufficiently short interval below $\lambda_j$, its supremum norm estimate forces $d_j=0$. Equivalently, the first nonzero source Taylor coefficient would give a nonzero first unmatched derivative at the endpoint. Analytic continuation then gives $d_j=0$ throughout the source row.

Together with (16), this proves the following statement:

$$
\boxed{\quad
(R[w\,d\omega])_0\text{ and }(R[w\,d\omega])_1
\text{ both row-constant}
\quad\Longrightarrow\quad w=0.
\quad}
\tag{20}
$$

For the original response family, the threshold identity gives

$$
R[h\,d\omega]+\alpha z_C
=R[(h-\alpha z_C)\,d\omega]+\alpha c.
\tag{21}
$$

Thus row-constant response on rows $0$ and $1$ implies $w=0$. Taking the scalar limit in (1) gives $\alpha=0$, and then $h=0$. The derivatives of the full near-null and threshold response features are therefore independent on the fixed row set $\{0,1\}$.

## Endpoint coefficient

The singularity calculation also makes the first nonzero endpoint term explicit. Apply a smooth frequency cutoff which equals one near $\lambda_j$, vanishes near every other endpoint, and is supported above $\mu_C$. Any remaining analytic-frequency background has a smooth compactly supported density and contributes faster-than-any-power decay in real $r$.

Suppose first that $s_j^{(\ell)}(C)=0$ for $\ell<k$. The row-zero contribution of this endpoint begins with

$$
\frac{2(-1)^k}{\lambda_j}
s_j^{(k)}(C)v_j^{-k}
\operatorname{Re}\left[
\frac{e^{i\lambda_jr}}{(ir)^{k+1}}
\right].
\tag{22}
$$

For $k=0$ this is $2s_j(C)\sin(\lambda_jr)/(\lambda_jr)$. To derive (22), put $u=\lambda_j-\xi$ in (15). Its first nonzero one-sided density term is

$$
\frac{2(-1)^k s_j^{(k)}(C)}
{\lambda_j k!v_j^k}\,u^k,
$$

and integration by parts gives the displayed oscillatory term. With fixed $C$ and source, the remainder after this first term is $O(r^{-k-2})$.

After the symmetric source has vanished, suppose $d_j^{(\ell)}(C)=0$ for $\ell<k$. The row-one endpoint contribution begins with

$$
-\rho_j(-1)^k d_j^{(k)}(C)v_j^{-k}
\operatorname{Re}\left[
\frac{e^{i\lambda_jr}}{(ir)^{k+2}}
\right].
\tag{23}
$$

For $k=0$ this is $\rho_jd_j(C)\cos(\lambda_jr)/r^2$. The first nonzero density term in (17) is

$$
-\frac{\rho_j(-1)^k d_j^{(k)}(C)}
{(k+1)!v_j^k}\,u^{k+1}.
$$

The remainder in (23), at fixed source and cutoff, is $O(r^{-k-3})$. Without first setting the symmetric source to zero, the two row expansions form a triangular jet system: row zero determines the symmetric jets; their computed row-one contribution can then be subtracted to obtain the antisymmetric jets. No asymptotic claim that $q_1-q_0$ contains only the antisymmetric source is needed.

## Explicit cutoff dependence

For $0\le j<n$, differentiation of (3) as a function of real $j$ gives

$$
\lambda_j-\lambda_{j+1}
\ge\frac{\pi(2j+1)}{2C^{3/2}},
\qquad
\rho_j\ge\frac{j}{2C}\quad(j\ge1).
\tag{24}
$$

Indeed $-\partial_j\lambda_j=2\pi j/(p_j(C)(\sqrt{C+j}+\sqrt{C-j}))\ge\pi j/C^{3/2}$. The output row set is fixed, and the loss from distinguishing the source signs is at most polynomial in $C$ at the first jet.

For integer $C\ge2$, $n=C-1$ and the distance of the lowest upper endpoint from every internal endpoint has a positive absolute lower bound. For example,

$$
\lambda_{C-1}-2\pi\sqrt{2(C-1)}
=2\pi\bigl(\sqrt{2C-1}+1-\sqrt{2C-2}\bigr)>2\pi.
\tag{25}
$$

Also $\lambda_{C-1}>2\pi\sqrt{2C}$, so the distance from $2\pi\sqrt C$ is bounded below. One may therefore choose the individual endpoint cutoff widths as a fixed small multiple of $C^{-3/2}$. For noninteger cutoff, the separation from the internal frequency must also track $C-n$; it can shrink as $C$ approaches an integer from above.

At integer $C$, the change of coordinate (5) and the Volterra germ (18) have analytic neighborhoods with radii bounded below by a negative power of $C$. The kernels (8) on these neighborhoods have polynomial bounds after shrinking the neighborhoods by another fixed power of $C$: the Bessel-series arguments $a^2-t^2$ are then small. Since $\rho_j\ge(2C)^{-1}$, the local Volterra inverse is bounded on a yet smaller polynomial-radius neighborhood by its Neumann series. Consequently the finite jet conversion through order $N$ has a bound of the form

$$
\|\text{source jet}\|
\le \exp\!\bigl[K(N+1)\log(C+N+2)\bigr]
\|\text{two-row endpoint jet}\|,
\tag{26}
$$

for an absolute $K$, when source jets are $C^k w_j^{(k)}(C)/k!$, $0\le k\le N$, and endpoint jets include one-sided density Taylor coefficients through order $N+1$ in both rows. Equivalently, use oscillatory coefficients through the inverse power $r^{-N-2}$. The norms may be the Euclidean norms of these finite arrays. Polynomial factors from summing the $O(C)$ source rows can be absorbed in this bound. For density coefficients, one first subtracts the symmetric contribution found from row zero; the inverse construction just described controls this triangular step as well. Factors $k!$ in passing between density and oscillatory coefficients are also covered by (26).

In particular, the normalized source-jet lower bound $e^{-KC}$ through order $N=O(C)$ established in [quantitative reservoir](quantitative-reservoir.md) transfers to an endpoint coefficient lower bound $e^{-K'C\log(C+2)}$. This is a coefficient statement. The additional argument proving that every sufficiently distant fixed relative real-radius window observes it is [finite-window observation](endpoint-gram.md).

## Finite-window continuation

The proof bounds the required output row count by two and identifies the arithmetic-free endpoint data. A smooth frequency cutoff is a convolution over the whole real line, so its endpoint asymptotic cannot be transferred to a local Gram lower bound without controlling its tails. Uniformity through $N=O(C)$ also requires bounds on the integration-by-parts remainder and on the conditioning of the resulting oscillatory Laurent polynomials. These requirements are met in [finite-window observation](endpoint-gram.md): a cutoff around one positive endpoint gives a single complex carrier, its Laurent polynomial is controlled by elementary coefficient estimates, and its complete exterior convolution tail is bounded using the original response.

For fixed $\epsilon,\eta$ and integer $C\ge2$, the resulting normalized function and radius-derivative Gram is at least $\exp[-O(C\log(CR))]$ on every interval $[R,(1+\epsilon)R]$ with $R\ge A(C+2)^P$. The constants are independent of the source vector and feature dimension. Thermal comparison with the actual modular input, finite-band tail estimates, and the correlated cascade budget remain separate requirements. No conclusion on the infinite correction sequence or on $\gamma_{\mathbb Z}$ is asserted here.
