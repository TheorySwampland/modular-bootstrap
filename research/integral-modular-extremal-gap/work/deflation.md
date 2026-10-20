# Exact deflation and a raw-kernel approximation obstruction

The accepted band operator has only finitely many modes on which its inverse is large. Matching those modes exactly removes the exponential inverse norm, and matching one further function removes the threshold anchor. Ordinary-polynomial reserve alone does not imply a reserve for the augmented function space. The later [distant-reserve theorem](augmented-reserve.md) supplies compatible exact integer designs for each fixed finite family using an arbitrarily distant actual-input reservoir. The [finite-row enlargement theorem](feature-compatibility.md) removes the compatibility condition for these full deflation and threshold features at any fixed spectral threshold. Uniform reservoir location, enlarged row count and complete cascade response remain unresolved. Separately, the raw canonical kernel on the long input band has a rigorous polynomial-approximation obstruction at degree proportional to the currently available degree. This obstruction concerns a uniform raw-kernel estimate, not the complete Schur complement or correlated integer designs.

The [entry](../ENTRY.md) was read in full. The operator, kernel, and finite-measure inverse below are those of [Section 3](../input/paper/sections/03-local-repair.tex) and [Appendix B](../input/paper/appendices/B-inversion-repair.tex). The input reserve is [the actual-input reserve](input-reserve.md).

The deflation identity, analytic rank upper bound, reserve counterexample, and raw-kernel lower bound below are derived here. The last uses the cited standard Bessel turning-point asymptotic. These derivations have not received a separate independent review. Integer designs with the required complete response on the original proportional initialization band remain unproved.

## Deflation

Write $P_C=I+R_C$ on $\mathcal H_C$ and fix $0<\eta<1$. Let $\mathcal D_{C,\eta}$ be its spectral subspace for eigenvalues in $(0,\eta)$. These are isolated eigenvalues of finite multiplicity because $R_C$ is compact and $P_C$ is strictly positive. With an orthonormal real eigenbasis $\phi_1,\ldots,\phi_q$ and eigenvalues $\lambda_l$, the Hilbert–Schmidt bound gives

\[
q\le\frac{\|R_C\|_{\mathrm{HS}}^2}{(1-\eta)^2}
\le\frac{K C^4\log^2(2+C)}{(1-\eta)^2}.
\tag{1}
\]

The functions have continuous representatives on every physical input row, including positive spin edges, from

\[
\phi_l(E',J')=\frac{1}{\lambda_l-1}
\sum_J\int R_{J',J}(E',E)\phi_{l,J}(E)\,d\omega_J(E).
\tag{2}
\]

Thus they can be integrated against finite atomic input measures. For a finite signed input $\nu$, symmetry and the integrable kernel bounds imply

\[
\langle\phi_l,(R\nu)_{\le C}\rangle
=(\lambda_l-1)\int\phi_l\,d\nu.
\tag{3}
\]

Consequently, if all $q$ moments on the right vanish and $h=(R\nu)_{\le C}$, then

\[
u=P_C^{-1}h\perp\mathcal D_{C,\eta},\qquad
\|u\|_{\mathcal H_C}\le\eta^{-1}\|h\|_{\mathcal H_C}.
\tag{4}
\]

This is an exact removal of the $e^{K C}$ inverse factor, not an approximation to it. In particular, the finite-measure identities from Appendix B give

\[
\|u\,d\omega\|_{\mathrm{TV}}
\le \|h\,d\omega\|_{\mathrm{TV}}
+K C^{5/2}\log(2+C)\,\eta^{-1}\|h\|_{\mathcal H_C}.
\tag{5}
\]

The scalar singularity of $d\omega_0$ causes no problem in (5), since this uses $u\,d\omega=h\,d\omega-(R_Cu)\,d\omega$, rather than an invalid $L^2$ to $L^1$ embedding at zero.

Define the threshold response on input points by

\[
z_C(E',J')=t\bigl(\mathcal I_C[\delta_{(E',J')}]\bigr).
\tag{6}
\]

This is the function denoted $\zeta_C$ in the source, also on inputs inside the band. If additionally $\int z_C\,d\nu=0$, then $w=\mathcal I_C\nu=\nu-u\,d\omega$ already has zero threshold and the complete exterior response has no anchor:

\[
r_{C,J}[\nu](E)=(R\nu)_J(E)-(R[u\,d\omega])_J(E),\qquad E>C.
\tag{7}
\]

The exterior kernel vector has norm at most $K C\log(2+C)\sqrt E$ in $\mathcal H_C$. Therefore

\[
|r_{C,J}[\nu](E)|
\le |(R\nu)_J(E)|
+K C\log(2+C)\sqrt E\,\eta^{-1}\|(R\nu)_{\le C}\|_{\mathcal H_C}.
\tag{8}
\]

Equations (3)–(8) prove the exact finite-dimensional deflation statement. Matching ordinary row masses alone cancels $t(\nu)$; it does not cancel $t(\mathcal I_C\nu)$, so (6) cannot be omitted.

## Analytic rank

The mode count in (1) can be reduced to $O(C^2)$ at any fixed $\eta<1$. This remains an upper bound; it is not a claim that that many near-null modes exist.

Separate the rank-one term $12g\otimes g$ and Taylor expand $Q_{J,J'}(E,E')$ in the output variable $E$ at zero through degree $k$, keeping the coefficients as functions of $(E',J')$. On $|E|\le4C$, $|J|<C$, and physical $0<E'\le C$, the cosine series give

\[
|Q_{J,J'}(E,E')|\le K C E'\exp(A C),
\qquad A=4\pi\sqrt{10}.
\tag{9}
\]

Indeed $|E\pm J|\le5C$, $E'\pm J'\le2E'\le2C$, and the two cosine factors have combined exponential bound $\exp(A C/m)$. Retaining the subtracted $1$ gives the summable $m^{-2}$ factor. The arithmetic term is bounded by $K|JJ'|\le KCE'$ and is constant in $E$.

In the scalar output row $Q_{0,J'}(0,E')=0$. Hence the Taylor error there has an additional factor $E/C$; the nonzero rows have $E\ge1$. Cauchy's estimate therefore bounds the remainder on the physical band by

\[
|\mathcal E_{J,J'}(E,E')|
\le K C^{3/2}e^{A C}4^{-k}\sqrt{EE'}.
\tag{10}
\]

Using $\sum_J\int E\,d\omega_J\le KC^2$ gives

\[
\|\mathcal E\|_{\mathrm{HS}}
\le K C^{7/2}e^{A C}4^{-k}.
\tag{11}
\]

Choose $k=(A/\log4)C+O_\eta(\log(2+C))$ large enough that (11) is less than $1-\eta$. The approximating operator has range in the degree-$k$ polynomial space of each output row, together with $g$, hence rank at most

\[
r\le(2\lceil C\rceil+1)(k+1)+1=O_\eta(C^2).
\tag{12}
\]

If $q>r$, some unit vector in $\mathcal D_{C,\eta}$ lies in the kernel of this rank-$r$ approximation. Its $R_C$ image has norm greater than $1-\eta$, contradicting (11). Thus $q\le r$. For $C=10a$, the needed additional exact constraints have a proven quadratic upper bound in $a$; no exponential constraint count is needed.

The estimate is deliberately elementary. Its displayed leading Taylor degree is approximately $28.67C$, substantially larger than the available ordinary degree $0.4a$. Neither the rank count nor analyticity supplies the required integer-design reserve for the restricted eigenfunctions.

## Reserve obstruction

An arbitrarily large polynomial variation reserve does not guarantee that even one further analytic moment can be matched by integer atoms. The following counterexample concerns that implication; it is not asserted to be a modular spectrum or to use an eigenfunction of $P_C$.

Fix an interval $X$, a degree $N\ge1$, and any prescribed reserve size $B_0$. Choose $n=N+1$ distinct interior nodes whose evaluation functionals give an interior positive degree-$N$ moment functional, for example the $n$ Gaussian nodes for a positive uniform density on a smaller interval. Choose strictly positive nodal weights with integer total mass $M$ and at least one noninteger weight. Such weights can be obtained by a sufficiently small perturbation of large scaled Gaussian weights, preserving their sum. The perturbation keeps the normalized moment functional strictly positive on nonzero nonnegative degree-$N$ polynomials, by compactness in this finite-dimensional space. Scaling $M$ sufficiently large makes

\[
\Lambda(p)\ge B_0\operatorname{Var}_X p
\quad(p\in\Pi_N,\ p\ge0\text{ on }X).
\tag{13}
\]

Let the corresponding positive atomic measure be $\sigma=\sum_iw_i\delta_{x_i}$ and append the single nonnegative analytic function

\[
F(x)=\prod_{i=1}^{n}(x-x_i)^2.
\tag{14}
\]

Its $\sigma$ moment is zero. Any positive measure matching this moment is supported on the $n$ nodes. Matching the original moments through degree $N=n-1$ then uniquely fixes every weight, by the invertible Vandermonde matrix. Since some $w_i$ is not an integer, no integer measure can match both the original degree-$N$ moments and $F$.

Thus extra analyticity, finite dimension, and an exponentially large reserve for ordinary polynomials do not justify exact deflation moments. For the actual inverse eigenfunctions, one needs additional structure or an augmented variation inequality. The present argument does not show such an inequality is false for the actual modular input.

## Raw-kernel obstruction

There is a more specific obstruction for ordinary moments alone. Fix $b>0$ and let $E=ba+O(1)$ be scalar output. Take scalar input $E'\in[a,9a]$ and set

\[
E'=a(2+t)^2,\qquad -1\le t\le1,
\qquad z=4\pi\sqrt{aE}.
\tag{15}
\]

The actual scalar kernel is

\[
R_{0,0}(E,E')
=12\sqrt{aE}(2+t)
+\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\left(\frac{z(2+t)}m\right)-1\right],
\tag{16}
\]

where $S(0,0;m)=\varphi(m)$. The series converges uniformly on the interval, since its bracket is $O(z^2/m^2)$ and $\varphi(m)/m\le1$.

For $n\ge1$, normalize the Chebyshev coefficient by

\[
\widehat f_n=\frac2\pi\int_0^\pi
f(\cos\theta)\cos(n\theta)\,d\theta.
\tag{17}
\]

It satisfies $|\widehat f_n|\le2\|f\|_\infty$ and vanishes on polynomials of degree less than $n$. The cosine integral, or the power series for the exponential, gives

\[
\widehat{\cos(x(2+t))}_n
=2\cos(2x+n\pi/2)J_n(x).
\tag{18}
\]

Take $n_0=\lfloor z\rfloor$. For both $n=n_0$ and $n=n_0+1$, the Bessel turning-point expansion implies

\[
J_n(z)=2^{1/3}\operatorname{Ai}(0)z^{-1/3}+O(z^{-2/3}),
\tag{19}
\]

uniformly for these choices, and in particular $J_n(z)\ge c z^{-1/3}$ for large $z$. The uniform turning-point formulas are recorded in [DLMF 10.19.8](https://dlmf.nist.gov/10.19.E8) and [DLMF 10.20](https://dlmf.nist.gov/10.20). The two phase factors in (18) at consecutive $n$ are a cosine and a sine, up to signs, so one has absolute value at least $1/\sqrt2$.

All $m\ge2$ terms are exponentially smaller at either of these indices. Directly from the Bessel power series and $n!\ge(n/\mathrm e)^n$,

\[
|J_n(x)|\le
\left(\frac{\mathrm e x}{2n}\right)^n
\exp\left(\frac{x^2}{4(n+1)}\right).
\tag{20}
\]

For $z/n\le1.01$, inserting $x=z/m$ bounds this by

\[
e^{-0.3n}(2/m)^n\qquad(m\ge2).
\]

The coefficient sum of the $m\ge2$ part of (16) is therefore at most $6e^{-0.3n}$. The direct rank-one correction in (16) is linear in $t$ and contributes nothing for $n\ge2$. Combining (18)–(20), one of the two selected coefficients of the full kernel has absolute value at least $c z^{-1/3}$.

An ordinary input polynomial $p(E'/a)$ of degree $N$ becomes a polynomial of degree at most $2N$ in $t$. Consequently, whenever $2N<\lfloor z\rfloor$,

\[
\boxed{\displaystyle
\inf_{p\in\Pi_N}\sup_{a\le E'\le9a}
|R_{0,0}(E,E')-p(E'/a)|\ge c_b a^{-1/3}.}
\tag{21}
\]

For $C=10a$, choose $E=C+1$. The obstruction holds for every $N<(2\pi\sqrt{10}-o(1))a$, so in particular for $N=\lfloor0.4a\rfloor$. After multiplying by the proposed exterior envelope factor,

\[
e^{-7\sqrt{aE}}
\inf_{p\in\Pi_N}\|R_{0,0}(E,\cdot)-p(\cdot/a)\|_\infty
\ge c a^{-1/3}e^{-7\sqrt{10}a-O(1)}.
\tag{22}
\]

Since $7\sqrt{10}<12\pi$, this cannot meet the $O(e^{-12\pi a})$ raw-kernel approximation target associated with the total-mass cap in the input-reserve note. Removing the inverse exponential factor alone does not repair that particular estimate.

The complete repair kernel can differ substantially from the raw $R$ kernel in (21); its Schur-complement term may cancel the high coefficient. Moreover, moment-matched residuals selected in a correlated way can be much smaller than a total-variation estimate predicts. Equations (21)–(22) exclude only the route that separately bounds the raw response by full input mass times a uniform degree-$N$ polynomial approximation. No asymptotic lower slope follows, and no obstruction to all correlated designs is claimed.

For example, a correlated construction with cumulative-discrepancy rate $d=12\pi-(39\pi/8-(2/5)\log20)=23.582140566\ldots$ would face the smaller exponent comparison $d-7\sqrt{C/a}$ after the inverse and anchor costs had been removed. Its value is positive at $C=10a$ and negative at $C=12a$. This merely locates a possible sufficient-bound window; neither the positive value at $10a$ proves that actual correlated designs fail, nor does the negative value at $12a$ establish the missing enlarged-function reserve.
