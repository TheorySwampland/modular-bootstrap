# Finite-window observation of the two-row response

The full near-null and threshold response has a quantitative lower Gram bound on every sufficiently distant fixed relative radius interval. For integer cutoff $C$, the first radius is bounded by a fixed power of $C$. The normalized lower bound is $\exp[-O(C\log(CR))]$. The same statement holds for the radius derivative, and hence gives an energy-derivative Gram bound for node movements.

The proof uses one positive frequency endpoint at a time. Its localized response is a complex carrier times a single Laurent polynomial; no simultaneous conditioning of the $O(C)$ carriers is needed. A finite-order smooth cutoff controls the localization tails, including the part of the convolution outside the observation interval. The arithmetic terms of lower frequency are annihilated by the multiplier, and their contribution to those exterior tails is included in the global response bound.

The [entry](../ENTRY.md) was read in full. This note continues [endpoint reserve](endpoint-reserve.md) and [quantitative reservoir](quantitative-reservoir.md), using the accepted kernel and band inverse from [Section 3](../input/paper/sections/03-local-repair.tex) and [Appendix B](../input/paper/appendices/B-inversion-repair.tex). The estimates below are derived here and have not received separate independent review. They do not prove convergence of the infinite integral-spectrum construction or a new bound on $\gamma_{\mathbb Z}$.

## Statement

Fix $0<\eta<1$ and $0<\epsilon\le1$. Let $C\ge2$ be an integer, let $h\in\mathcal D_{C,\eta}$, and let $\alpha\in\mathbb R$. On output rows $J=0,1$ put

$$
\begin{aligned}
F_J(E)&=(R[h\,d\omega])_J(E)+\alpha z_{C,J}(E),\\
\Psi_J(r)&=F_J(r^2),\\
T^2&=\|h\|_{\mathcal H_C}^2+|\alpha|^2.
\end{aligned}
\tag{1}
$$

The identity $\Psi_J(r)=F_J(r^2)$ in (1) initially means $r>0$. Elsewhere $\Psi_J$ denotes its unique entire continuation: the scalar rank term proportional to $\sqrt E$ continues as a multiple of $r$, not $|r|$. The same convention applies to $w_j(z^2)$ below. The source integral is over $|j|<e<C$. There are constants $A,P,B,K>0$, depending only on $\eta$, $\epsilon$, and the accepted absolute kernel and inverse constants, such that, for

$$
N_C=\lceil KC\rceil,
\qquad R\ge A(C+2)^P,
\qquad I_R=[R,(1+\epsilon)R],
\tag{2}
$$

one has, for $q=0,1$,

$$
\boxed{\quad
\inf_{b_0,b_1\in\mathbb C}
\frac1R\sum_{J=0}^{1}\int_{I_R}
\left|\partial_r^q\Psi_J(r)-b_J\right|^2dr
\ge (C+2)^{-BC}R^{-2(N_C+2)}T^2
\ge e^{-B' C\log((C+2)R)}T^2.
\quad}
\tag{3}
$$

Increasing $B$ or $B'$ absorbs fixed constants. The infimum simply records that constant row responses cannot hide the observed endpoint; it can be omitted. For the radius derivative, $\partial_r\Psi_J(r)=2rF'_J(r^2)$. Thus (3), with $b_J=0$, also gives

$$
\boxed{\quad
\sum_{J=0}^{1}\int_{R^2}^{(1+\epsilon)^2R^2}|F'_J(E)|^2dE
\ge \frac1{2(1+\epsilon)}
(C+2)^{-BC}R^{-2(N_C+2)}T^2.
\quad}
\tag{4}
$$

These are Gram lower bounds for the original, unfiltered functions. The observation interval lies in both physical rows because $R\ge2$. The proof uses their entire continuation outside that interval only to control the convolution tail; it does not assign physical spectral mass there.

The dependence of $A,P,B,K$ is independent of the dimension of $\mathcal D_{C,\eta}$ and of the vector $(h,\alpha)$. The integer-cutoff assumption supplies a uniform gap from the lowest upper endpoint to every internal frequency. For a noninteger cutoff, the corresponding constants must additionally track its distance above the largest source spin.

## Uniform endpoint data

The threshold identity gives

$$
F=R[w\,d\omega]+\alpha c,
\qquad w=h-\alpha z_C|_{\mathcal B_C}.
\tag{5}
$$

The source estimate in [quantitative reservoir](quantitative-reservoir.md), equations (2) and (4), supplies

$$
\max_{|j|<C}\max_{k\le N_C}
\frac{C^k|w_j^{(k)}(C)|}{k!}
\ge e^{-A_1C}T,
\qquad
\max_{|j|<C}\sup_{|z-\sqrt C|\le2\sqrt C}
|w_j(z^2)|\le e^{A_1C}T.
\tag{6}
$$

Changing between $\|h\|+|\alpha|$ and $T$ changes only an absolute factor.

For $0\le j<C$ define

$$
\lambda_j=2\pi\bigl(\sqrt{C+j}+\sqrt{C-j}\bigr),
\qquad
\mu_C=\max\{2\pi\sqrt C,\,2\pi\sqrt{2(C-1)}\}.
\tag{7}
$$

The endpoints satisfy $\lambda_j-\lambda_{j+1}\ge\pi(2j+1)/(2C^{3/2})$ and $\lambda_{C-1}-\mu_C\ge c_0>0$. Choose once and for all

$$
\delta_C=c_1(C+2)^{-4},
\tag{8}
$$

with $c_1>0$ sufficiently small. The disks $|\xi-\lambda_j|<4\delta_C$ are disjoint and lie above $\mu_C$.

Use exponential-frequency normalization

$$
\Psi_J(r)=\int e^{ir\xi}\,d\widehat\Psi_J(\xi)
\tag{9}
$$

in the sense of tempered distributions. Near each positive $\lambda_j$, the restriction of this distribution is an ordinary density of the form

$$
H_{J,j}(x)+\mathbf1_{x<0}G_{J,j}(x),
\qquad x=\xi-\lambda_j.
\tag{10}
$$

Both functions in (10) are holomorphic on $|x|<4\delta_C$ and obey

$$
\sup_{|x|<4\delta_C}
\bigl(|H_{J,j}(x)|+|G_{J,j}(x)|\bigr)
\le e^{A_2C}T.
\tag{11}
$$

The factor one-half between an exponential-frequency density at a positive frequency and the positive cosine density in [endpoint reserve](endpoint-reserve.md) is included in $G$ and $H$.

Here is why (11) has uniform cutoff dependence. The plus-branch coordinate is

$$
e_j(\xi)=\frac{\xi^2}{16\pi^2}+
\frac{4\pi^2j^2}{\xi^2},
\qquad \frac{de}{\sqrt{e^2-j^2}}=\frac{2\,d\xi}{\xi}.
\tag{12}
$$

On the indicated disks, $\xi\asymp\sqrt C$ and derivatives of these algebraic functions have polynomial bounds in $C$. At an upper endpoint, $e_j=C$ and $C-j\ge1$. For a background term from a higher endpoint, the real segment of integration stays above $\mu_C$; the identity

$$
e_j(\xi)-j=
\left(\frac{\xi}{4\pi}-\frac{2\pi j}{\xi}\right)^2
\tag{13}
$$

and the fixed gap from the internal frequency keep its square roots away from their branch points. A complex displacement of size $O(C^{-4})$ changes $e_j$ by at most $O(C^{-7/2})$. The square-root representatives therefore stay inside the disk used in (6).

The transmutation kernels are given by the entire series in [endpoint reserve](endpoint-reserve.md), equation (8). Along these paths, $|a|,|b|,|t|\le K\sqrt C$, and the series gives the explicit bound

$$
|K_{a,\pm1}(t)|\le\frac{|a|}{2}
\exp\!\left(\sqrt{|a^2-t^2|}\right)
\le K\sqrt C\,e^{K\sqrt C}.
$$

Indeed $\sum_{k\ge0}x^k/[k!(k+1)!]\le e^{2\sqrt x}$ for $x\ge0$. The convolution path lengths are $O(\sqrt C)$; products of two such kernels, together with (6), are therefore bounded by $e^{A C}$. The direct density and the Volterra integrals defining the local germ consequently have the bound (11). Summing over fewer than $2C$ source rows changes only the constant in the exponent. The analytic background $H$ includes all other upper endpoints; their discontinuities lie outside the disk, but their values are retained in (11).

The triangular conversion of source jets to two-row endpoint jets in [endpoint reserve](endpoint-reserve.md), equation (26), combines with (6) to give

$$
\max_{J\in\{0,1\}}\max_{0\le j<C}
\max_{0\le k\le N_C+1}|G_{J,j}^{(k)}(0)|
\ge (C+2)^{-\beta C}T.
\tag{14}
$$

One may start with Taylor coefficients $G^{(k)}(0)/k!$; passing to derivatives cannot reduce their maximum. The extra derivative order observes the antisymmetric source through the row-one Volterra diagonal $-\rho_j$, where $\rho_j\ge j/(2C)$.

For $q=1$, replace $G_{J,j}(x)$ and $H_{J,j}(x)$ by

$$
i(\lambda_j+x)G_{J,j}(x),
\qquad i(\lambda_j+x)H_{J,j}(x).
\tag{15}
$$

This is exactly the frequency density of $\partial_r\Psi_J$. The inverse factor $[i(\lambda_j+x)]^{-1}$ is analytic on the same disks with polynomial bounds. The finite triangular conversion of jets through order $N_C+1$ costs at most $\exp[O(C\log(C+2))]$. Thus (11) and (14), with larger constants, hold for both $q=0$ and $q=1$.

Finally, both families have a common global real-axis bound

$$
|\partial_r^q\Psi_J(r)|
\le e^{A_3C}(1+|r|)^2T,
\qquad r\in\mathbb R,\quad J=0,1,\quad q=0,1.
\tag{16}
$$

For physical energies this follows from the accepted compact-source kernel bound and $\int\sqrt e\,|w_j(e)|d\omega_j(e)<\infty$. The scalar constant in $w_0$ is harmless in this weighted integral. On the bounded nonphysical interval of row one, retain the subtraction in the denominator sum and use the entire cosine series. For the radius derivative, use the same sum on a unit-width complex strip and Cauchy's estimate. Its quadratic polynomial factor and $m^{-2}$ summability give (16). The continued arithmetic constant and scalar rank term obey the same bound.

## A local frequency lemma

The following lemma makes the transfer from a localized endpoint to an unfiltered interval explicit. It only requires a local frequency description and a global polynomial bound; it does not require an absolute sum of the full frequency distribution.

Suppose $u$ is a tempered function with $M\ge0$ and

$$
|u(r)|\le A_0(1+|r|)^M.
\tag{17}
$$

Near one positive frequency $\lambda$, suppose its exponential-frequency distribution has density $H(x)+\mathbf1_{x<0}G(x)$, where $H,G$ are holomorphic on $|x|<4\delta$ and bounded there by $A$. Assume $0<\delta\le1$ and

$$
\max_{0\le k\le n}|G^{(k)}(0)|\ge b.
\tag{18}
$$

For $I=[R,2R]$, $R\ge2$, and an integer $L>n+M+2$, there are absolute constants $D,K_0$ such that

$$
\begin{aligned}
\|u\|_{L^2(I)}
\ge{}&D^{-L-1}bR^{-n-1/2}\\
&-K_0\max(A,A_0)\delta R^{M+3/2}
\left(\frac{K_0L}{\delta R}\right)^L.
\end{aligned}
\tag{19}
$$

The same result holds on $I=[R,(1+\epsilon)R]$, with $D,K_0$ depending only on the fixed $\epsilon>0$.

### Cutoff and convolution tail

There is a smooth multiplier $0\le\chi_L\le1$, supported in $|\xi-\lambda|<\delta$, equal to one for $|\xi-\lambda|\le\delta/2$, and satisfying

$$
\|\chi_L^{(\ell)}\|_\infty
\le\left(\frac{K_0L}{\delta}\right)^\ell,
\qquad 0\le\ell\le L.
\tag{20}
$$

For example, convolve the indicator of $[-3/4,3/4]$ with $L+2$ normalized boxes of half-width $[8(L+2)]^{-1}$ and one fixed smooth probability bump supported in $[-1/16,1/16]$, then scale by $\delta$ and translate by $\lambda$. The resulting function is one on $[-9/16,9/16]$ and supported in $[-15/16,15/16]$ before scaling. Distribute $\ell$ derivatives onto distinct box factors; each derivative has total variation $8(L+2)$. This proves (20).

The convolution kernel

$$
k_L(t)=\frac1{2\pi}\int e^{it\xi}\chi_L(\xi)d\xi
$$

satisfies, by $L$ integrations by parts,

$$
|k_L(t)|\le K_0\delta
\min\left\{1,\left(\frac{K_0L}{\delta|t|}\right)^L\right\}.
\tag{21}
$$

Let $I^\circ=[5R/4,7R/4]$ and $v=\chi_L(D)u$. For $r\in I^\circ$ and $s\notin I$, one has $|r-s|\ge R/4$ and $1+|s|\le11|r-s|$. Equations (17) and (21) therefore give

$$
\|k_L*(u\mathbf1_{\mathbb R\setminus I})\|_{L^2(I^\circ)}
\le K_0A_0\delta R^{M+3/2}
\left(\frac{K_0L}{\delta R}\right)^L.
\tag{22}
$$

The multiplier has $L^2$ operator norm at most one by Plancherel. Applying it to $u\mathbf1_I$, which is in $L^2$, proves

$$
\|v\|_{L^2(I^\circ)}
\le\|u\|_{L^2(I)}+
K_0A_0\delta R^{M+3/2}
\left(\frac{K_0L}{\delta R}\right)^L.
\tag{23}
$$

No global $L^2$ assumption on $u$ is used. For a relative window of width $\epsilon R$, take its middle half; the separation in (22) is $\epsilon R/4$ and changes $K_0$ by a constant depending on $\epsilon$.

### Endpoint expansion with remainder

The frequency description and the support of $\chi_L$ give exactly

$$
v(r)=e^{i\lambda r}\left[
\int_{-\delta}^{\delta}e^{irx}\chi_L(\lambda+x)H(x)dx
+\int_{-\delta}^{0}e^{irx}\chi_L(\lambda+x)G(x)dx
\right].
\tag{24}
$$

Integrate both terms $L$ times. The cutoff kills all outer boundary terms and equals one near zero. Hence

$$
v(r)=e^{i\lambda r}\sum_{k=0}^{L-1}a_kr^{-k-1}+\mathcal E_L(r),
\qquad
a_k=\frac{(-1)^kG^{(k)}(0)}{i^{k+1}}.
\tag{25}
$$

Cauchy's estimate on disks of radius $2\delta$ centered at real $|x|\le\delta$ bounds the $j$th derivatives of $G,H$ by $Aj!(2\delta)^{-j}$. Combining this with (20) and Leibniz's rule yields

$$
|\mathcal E_L(r)|
\le K_0A\delta
\left(\frac{K_0L}{\delta |r|}\right)^L.
\tag{26}
$$

This bound controls the analytic background as well as the endpoint remainder. The derivatives through order $L$ are justified by the holomorphic bound; the first $n$ derivatives alone would not suffice.

### Laurent-polynomial conditioning

Set $P(x)=\sum_{k=0}^{L-1}a_kR^{-k-1}x^{k+1}$. On $I^\circ$,

$$
\left\|e^{i\lambda r}P(R/r)\right\|_{L^2(I^\circ)}
=\sqrt R\left\|P(1/t)\right\|_{L^2([5/4,7/4])}.
\tag{27}
$$

The carrier has modulus one. On the fixed interval $x\in[4/7,4/5]$, a polynomial of degree at most $L$ satisfies

$$
\max_k|[x^k]P|
\le D^{L+1}\|P(1/t)\|_{L^2([5/4,7/4])}.
\tag{28}
$$

For completeness, write $x=24/35+(4/35)y$ and expand in Legendre polynomials. Orthogonality bounds the expansion coefficients by a polynomial in $L$ times the $L^2$ norm. The coefficient $\ell^1$ norm of the degree-$j$ Legendre polynomial is at most $3^j$, by its three-term recurrence. Substitution of $y=(35x-24)/4$ increases this by at most another fixed factor to the $j$th power. Summing over $j\le L$ proves (28), after increasing $D$ to absorb the polynomial factor. The Jacobian in $x=1/t$ is bounded above and below on the fixed interval. The same proof works for every fixed positive relative-window width.

Some coefficient in (27) with index at most $n+1$ has magnitude at least $bR^{-n-1}$. Therefore (27)–(28) give the main term in (19). Subtract the errors (22) and (26) to finish the proof.

## Polynomial first radius

Apply the lemma with

$$
n=N_C+1,\qquad M=2,\qquad
A,A_0\le e^{a_0C}T,\qquad
b\ge(C+2)^{-\beta C}T,\qquad
\delta=\delta_C.
\tag{29}
$$

For a nonzero parameter vector, divide by $T$ first. For each vector, (14) selects a row and an endpoint; all constants and all observation intervals are common to the family.

Choose

$$
L=2(n+M+C+2).
\tag{30}
$$

The error in (19) is at most half its main term whenever

$$
R^{L-n-M-2}
\ge 2K_0\max(A,A_0)\delta\,b^{-1}
D^{L+1}\left(\frac{K_0L}{\delta}\right)^L.
\tag{31}
$$

The dependence on $T$ cancels. A sufficient explicit condition is

$$
R\ge K_1e^{a_0}
\left(\frac L{\delta_C}\right)^2(C+2)^\beta,
\tag{32}
$$

with $K_1$ depending only on $\epsilon$ and the absolute constants. Indeed $L/(L-n-M-2)<2$, $(L+1)/(L-n-M-2)$ is bounded, and $C/(L-n-M-2)\le1$. Since $L=O_\eta(C)$ and $\delta_C\asymp(C+2)^{-4}$, (32) has the form $R\ge A(C+2)^P$ with, for example, $P=10+\beta$ after enlarging $A$. All these exponents are fixed once $\eta$, $\epsilon$, and the accepted constants are fixed.

Equation (19) now gives

$$
R^{-1/2}\|u\|_{L^2(I_R)}
\ge\tfrac12D^{-L-1}(C+2)^{-\beta C}R^{-N_C-2}T.
\tag{33}
$$

Squaring and absorbing $D^{O(L)}$ proves (3) without its infimum. To obtain the infimum, subtract from each observed row its mean on $I_R$. This is the minimizing constant and has magnitude at most $e^{A_3C}(1+(1+\epsilon)^2R^2)T$, by (16). Its frequency is zero, so it does not alter (10), (14), or the localized function. In the exterior convolution estimate, $|r-s|\ge\epsilon R/4$ bounds both $R$ and $1+|s|$ by constants times $|r-s|$. The extra constant is therefore covered by the same tail estimate with $M=2$ and a larger $K_0$. This proves the stated infimum. Equation (4) follows by the change of variable $E=r^2$.

## Where the arithmetic contribution enters

The local multiplier is supported above $\mu_C$. Every $m\ge2$ denominator term has frequency support at most $2\pi\sqrt C$, while every internal $m=1$ frequency is at most $2\pi\sqrt{2(C-1)}$. The continued arithmetic constant and the scalar rank term have frequency support at zero. They are therefore removed exactly in (24).

This exact removal is a statement about the global multiplier. It does not justify omitting their effect from a finite observation interval. That effect is included through the full-function bound (16) in the exterior-tail estimate (22). The analytic background from other upper endpoints is also retained and controlled in (26). No sign estimate, separate absolute sum of unsubtracted constants, or lower bound for any Kloosterman coefficient is used.

## A source-dependent version

Before replacing endpoint data by their worst uniform lower bound, the proof gives a more informative inequality. Let $G^{(q)}_{J,j}$ denote the germ in (10) for $\partial_r^q\Psi_J$, and define

$$
\mathcal A_{L,R}^{(q)}(h,\alpha)
=\max_{J,j}\max_{0\le k<L}
|\partial_x^kG^{(q)}_{J,j}(0)|R^{-k-1}.
\tag{34}
$$

For every integer $L\ge4$ and $R\ge2$,

$$
\begin{aligned}
R^{-1/2}\left(\sum_{J=0}^{1}
\|\partial_r^q\Psi_J\|_{L^2(I_R)}^2\right)^{1/2}
\ge{}&D^{-L-1}\mathcal A_{L,R}^{(q)}(h,\alpha)\\
&-K_0e^{a_0C}T\delta_CR^3
\left(\frac{K_0L}{\delta_CR}\right)^L.
\end{aligned}
\tag{35}
$$

If the right side is negative the inequality is simply uninformative. Formula (35) retains the actual derivative order and size of the endpoint signal. In particular, it need not charge every direction the worst power $R^{-N_C-2}$. The same inequality holds modulo row constants by the preceding argument.

The narrow-cell target identity in [quantitative reservoir](quantitative-reservoir.md), equation (14), can be compared to these retained coefficients. This observation does not resolve the joint target metric: multiplication by different near-null eigenvalues need not preserve a small endpoint-jet vector, and the threshold coordinate remains coupled. No estimate for that missing joint correlation is asserted here.

## Consequence and remaining limit

For the actual near-null and threshold family, (3) replaces the ineffective real-radius nondecay subsequence in [augmented reserve](augmented-reserve.md) by every radius above a polynomial threshold, at the displayed quantitative loss. The thermal comparison with the actual modular input and finite-band tail truncation are separate steps; the present theorem is a Lebesgue Gram bound for the original response and its derivative.

The logarithm of the inverse loss is $O(C\log(CR))$. Even a polynomial choice of $R$ therefore costs $O(C\log C)$, exceeding the currently available cascade budget proportional to $C$. A bound on the correlated rounding target or cancellation in the complete repaired response is still required. The polynomial first-radius bound closes this particular finite-window observation gap, without closing the integral-spectrum construction.
