# Finite polynomial model of the full inverse response

The full inverse-only source energy has an exponentially accurate finite matrix model involving ordinary row moments of the actual signed source. The model retains every active integer-spin row, the continued arithmetic term, and the scalar rank correction. A Schur complement makes the omitted operator coupling enter quadratically. Consequently the first polynomial truncation needs error smaller than \(e^{-4\pi B}\), rather than \(e^{-8\pi B}\), despite the latter scale of the smallest eigenvalue.

The explicit choices \(N=\lceil41B\rceil\) and \(N'=\lceil46B\rceil\) suffice. The first supplies the finite source coordinates and Galerkin space; the second supplies an entirely finite polynomial matrix with exponentially small relative error. For the current source at \(B=.36a\), the additive root-energy error has upper rate \(5.784581\), strictly below the required \(7.539822\ldots\). The remaining problem is therefore a specific positive matrix contraction in the actual source moments. No bound for that contraction is proved here, and the current weighted rational transport is not asserted to reproduce these ordinary moments.

The [entry](../ENTRY.md) was read in full. The inputs are the exact full kernel and its positive band compression in [Section 3 of the accepted paper](../input/paper/sections/03-local-repair.tex), the sharp inverse rate in [derivative-window-energy.md](derivative-window-energy.md), and the actual source variation bound in [threshold-source-reduction.md](threshold-source-reduction.md). The finite approximation and Schur estimate below are new deductions awaiting independent review. Only this note was edited in this batch.

## Domain and kernel

Let \(B\ge2\), and write

\[
\begin{aligned}
\Omega_B
&=\{(E,J):E>0,\ E\ge |J|,\
       \sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\},\\
\tau_J&=B+\frac{J^2}{4B},\qquad
\mathcal A_B=\{J\in\mathbb Z:|J|<2B\},\\
\mathcal H_B&=L^2(\Omega_B,d\omega),\qquad
P=I+R_{\Omega_B}.
\end{aligned}
\tag{1}
\]

The reference measures are \(d\omega_0=dE/E\) and \(d\omega_J=dE/\sqrt{E^2-J^2}\) for \(J\ne0\). Rows with \(|J|=2B\) have zero Hilbert interval and are excluded from \(\mathcal A_B\). Put

\[
\lambda_B=\inf\operatorname{spec}P>0.
\]

The accepted sharp inverse estimate is

\[
\lambda_B\ge\exp[-8\pi B-o(B)].
\tag{2}
\]

Decompose the full symmetric kernel exactly as

\[
\begin{aligned}
R_{J,J'}(E,E')
&=Z_{J,J'}+H_{J,J'}(E,E')
+12g_J(E)g_{J'}(E'),\\
Z_{J,J'}&=2\mathbf1_{JJ'\ne0}\mathcal Z_{J,J'}(1/2),
\qquad g_J(E)=\mathbf1_{J=0}\sqrt E,\\
H_{J,J'}(E,E')
&=2\sum_{m\ge1}\frac{S(J,J';m)}m
\left[
\cos\!\left(\frac{2\pi}{m}
 \sqrt{(E+J)(E'+J')}\right)
\cos\!\left(\frac{2\pi}{m}
 \sqrt{(E-J)(E'-J')}\right)-1
\right].
\end{aligned}
\tag{3}
\]

The notation \(\mathcal Z\) is the paper's full arithmetic zeta function. The \(s=1/2\) value in \(Z\) is its accepted continuation. For every integer \(k\ge1\), the value \(\mathcal Z(k+1/2)\) is given by an absolutely convergent series. Neither arithmetic part is replaced by a single denominator.

## Symmetric polynomial truncation

Truncate the total cosine power at \(r+s\le N\):

\[
\begin{aligned}
H^{[N]}_{J,J'}(E,E')
={}&2\sum_{k=1}^N(-1)^k(2\pi)^{2k}
\mathcal Z_{J,J'}(k+1/2)\\
&\quad\times
\sum_{r=0}^k
\frac{
 [(E+J)(E'+J')]^r
 [(E-J)(E'-J')]^{k-r}
}{(2r)!(2k-2r)!},\\
R^{[N]}&=Z+H^{[N]}+12g\otimes g.
\end{aligned}
\tag{4}
\]

This is exactly symmetric and has degree at most \(N\) in each energy, apart from the retained square-root rank term. It follows directly by multiplying the two cosine series and then summing over \(m\). At scalar output, every term of \(H^{[N]}\) contains a positive power of \(E\); the scalar origin is not replaced by a nonintegrable constant.

For an explicit remainder, set

\[
L_B=8\pi B,\qquad
q_{B,N}=\frac{L_B^2}{(2N+3)(2N+4)},
\]

and, whenever \(q_{B,N}<1\), define

\[
T_{B,N}
=\frac{2\zeta(2N+2)}{1-q_{B,N}}\,
\frac{L_B^{2N+2}}{(2N+2)!}.
\tag{5}
\]

Here \(\zeta\) without arithmetic subscripts is the ordinary Riemann zeta function. On the entire physical product \(\Omega_B\times\Omega_B\),

\[
\boxed{
|R_{J,J'}(E,E')-R^{[N]}_{J,J'}(E,E')|
\le\frac{EE'}{4B^2}\,T_{B,N}.
}
\tag{6}
\]

To prove this, let \(u,v\ge0\) denote the two cosine arguments at a fixed denominator \(m\). Cauchy–Schwarz gives

\[
u+v\le\frac{4\pi\sqrt{EE'}}m\le\frac{8\pi B}m.
\tag{7}
\]

The absolute sum of the degree-\(2k\) terms in the product is at most \((u+v)^{2k}/(2k)!\). Using \(|S(J,J';m)|\le m\), the omitted terms are therefore bounded by

\[
2\sum_{k>N}\zeta(2k)
\frac{(4\pi\sqrt{EE'})^{2k}}{(2k)!}.
\tag{8}
\]

For \(k\ge N+1\), factor out \(EE'/(4B^2)\) and bound the remaining energy powers by \(L_B^{2k}\). Successive factorial terms have ratio at most \(q_{B,N}\), which proves (6). The factor \(EE'\) is important: (6) remains square-integrable at both scalar origins.

## Operator and finite-measure error

Define

\[
\begin{aligned}
M_1(B)&=\int_{\Omega_B}E\,d\omega\\
&=B+2\sum_{1\le j<2B}
 \left(B-\frac{j^2}{4B}\right)
=\frac83B^2+O(1),\\
M_2(B)&=\int_{\Omega_B}E^2\,d\omega
\le2B\,M_1(B)=O(B^3).
\end{aligned}
\tag{9}
\]

Equation (6) gives the explicit Hilbert–Schmidt bound

\[
\|R_{\Omega_B}-R^{[N]}_{\Omega_B}\|
\le
\|R_{\Omega_B}-R^{[N]}_{\Omega_B}\|_{\mathrm{HS}}
\le
\eta_{B,N}:=\frac{M_2(B)}{4B^2}T_{B,N}
=O(BT_{B,N}).
\tag{10}
\]

Let \(\nu\) be any finite signed source supported in \(\Omega_B\), with no origin atom, and put

\[
h=(R\nu)_{\Omega_B},\qquad
b_N=(R^{[N]}\nu)_{\Omega_B}.
\]

The same pointwise bound, applied before integrating the source, gives

\[
\boxed{
\|h-b_N\|
\le
\delta_{B,N}(\nu)
:=
\frac{\sqrt{M_2(B)}}{4B^2}T_{B,N}
\int E'\,d|\nu|(E',J')
\le C\sqrt B\,T_{B,N}\|\nu\|_{\mathrm{TV}}.
}
\tag{11}
\]

This uses ordinary finite-measure pairings and applies to atoms. No Hilbert norm is assigned to \(\nu\).

## Exact positive finite matrix

Use the finite-dimensional subspace

\[
\begin{aligned}
\mathcal V_{B,N}
={}&
\bigoplus_{\substack{J\in\mathcal A_B\\J\ne0}}
\operatorname{span}\{1,E,\ldots,E^N\}\big|_J\\
&\quad\oplus
\operatorname{span}\{\sqrt E,E,\ldots,E^N\}\big|_0 .
\end{aligned}
\tag{12}
\]

Its dimension is

\[
d_{B,N}=|\mathcal A_B|(N+1)\le(4B+1)(N+1).
\tag{13}
\]

The scalar constant is absent. The energy-independent arithmetic term on the nonzero rows and the exact scalar rank term both have their ranges in (12). Thus \(R^{[N]}\mathcal H_B\subset\mathcal V_{B,N}\), and also \(b_N\in\mathcal V_{B,N}\).

Let \(\Pi\) be the orthogonal projection onto \(\mathcal V_{B,N}\). In any orthonormal basis \(\{\phi_i\}_{i=1}^{d_{B,N}}\), define

\[
\begin{aligned}
M_{ij}&=\langle\phi_i,P\phi_j\rangle
=\delta_{ij}+\langle\phi_i,R\phi_j\rangle,\\
\mathbf b_i&=\langle\phi_i,b_N\rangle,\qquad
\mathcal E_{B,N}(\nu)^2=\mathbf b^*M^{-1}\mathbf b.
\end{aligned}
\tag{14}
\]

The matrix \(M\) is the exact compression of the full operator, so

\[
M\ge\lambda_B I.
\tag{15}
\]

Only the following source moments are needed to construct \(\mathbf b\):

\[
\mu_{J,k}=\int E^k\,d\nu_J(E)
\quad(0\le k\le N),\qquad
\mu_{0,1/2}=\int\sqrt E\,d\nu_0(E).
\tag{16}
\]

Indeed, integration of (4) replaces each input factor by

\[
\int(E'+J')^r(E'-J')^{k-r}\,d\nu_{J'}(E'),
\tag{17}
\]

which is a linear combination of \(\mu_{J',\ell}\), \(0\le\ell\le k\). The continued arithmetic part uses the nonzero-row masses \(\mu_{J',0}\), and the scalar rank term uses \(\mu_{0,1/2}\). Formula (14) is therefore a finite quadratic expression in the actual signed source moments, with no discarded spin or scalar coordinate.

## Quadratic Schur error

Set \(\eta=\eta_{B,N}<1\). Since \((I-\Pi)R^{[N]}=0\), (10) implies

\[
\|(I-\Pi)R\|\le\eta.
\tag{18}
\]

In the orthogonal decomposition \(\mathcal H_B=\mathcal V_{B,N}\oplus\mathcal V_{B,N}^{\perp}\), write

\[
P=
\begin{pmatrix}
M&K^*\\
K&C
\end{pmatrix}.
\]

Then

\[
\|K\|\le\eta,\qquad
\|C-I\|\le\eta,\qquad C\ge(1-\eta)I.
\tag{19}
\]

The exact Schur complement on the finite subspace is

\[
S=M-K^*C^{-1}K.
\]

Consequently

\[
0\le M-S\le\frac{\eta^2}{1-\eta}I.
\tag{20}
\]

Put

\[
\vartheta_{B,N}
=\frac{\eta_{B,N}^2}{(1-\eta_{B,N})\lambda_B}.
\tag{21}
\]

If \(\vartheta_{B,N}<1\), then

\[
(1-\vartheta_{B,N})M\le S\le M.
\tag{22}
\]

For a vector supported in the finite subspace, block inversion therefore gives

\[
\mathcal E_{B,N}(\nu)
\le\|P^{-1/2}b_N\|
\le(1-\vartheta_{B,N})^{-1/2}\mathcal E_{B,N}(\nu).
\tag{23}
\]

Finally define the actual inverse-only root energy and its additive error bound by

\[
F_B(\nu)=\|P^{-1/2}h\|,\qquad
\epsilon_{B,N}(\nu)=\lambda_B^{-1/2}\delta_{B,N}(\nu).
\]

The triangle inequality and (11) prove

\[
\boxed{
\max\{0,\mathcal E_{B,N}(\nu)-\epsilon_{B,N}(\nu)\}
\le F_B(\nu)
\le
(1-\vartheta_{B,N})^{-1/2}\mathcal E_{B,N}(\nu)
+\epsilon_{B,N}(\nu).
}
\tag{24}
\]

The quadratic coupling in (20) is the useful gain. Replacing the whole operator by \(I+\Pi R\Pi\) and comparing it directly with \(P\) would use an error of order \(\eta/\lambda_B\). The finite-block comparison (24) only uses \(\eta^2/\lambda_B\), while retaining the separate source error.

## Explicit degree and current source

For \(N=\lceil tB\rceil\) with fixed \(t>4\pi e\), Stirling's formula in (5) gives

\[
T_{B,N}=\exp[-I(t)B+o(B)],
\qquad
I(t)=2t\log\frac{t}{4\pi e}.
\tag{25}
\]

Take

\[
N=\lceil41B\rceil,\qquad
I(41)=14.96892121827\ldots>4\pi.
\tag{26}
\]

The strict inequality does not rely on the displayed decimal. For example, \(\pi<22/7\), \(e<11/4\), and \(\log(1+x)\ge x-x^2/2\) imply

\[
I(41)>
82\left[\frac{45}{242}
-\frac12\left(\frac{45}{242}\right)^2\right]
>\frac{88}{7}>4\pi.
\tag{27}
\]

Combining (2), (10), (11), and (25) gives

\[
\begin{aligned}
\vartheta_{B,N}
&\le\exp[-(2I(41)-8\pi)B+o(B)],\\
\epsilon_{B,N}(\nu)
&\le\exp[-(I(41)-4\pi)B+o(B)]
\|\nu\|_{\mathrm{TV}}.
\end{aligned}
\tag{28}
\]

Thus the relative Schur error tends exponentially to zero. The model has \(d_{B,N}=O(B^2)\) coordinates, with the explicit upper count \(d_{B,N}\le(4B+1)(\lceil41B\rceil+1)\).

For the unchanged source of [window-block-transport.md](window-block-transport.md),

\[
\begin{aligned}
B&=\beta a,\qquad \beta=\frac9{25},\qquad
\kappa=\frac3{20},\qquad z=\frac7{25},\\
\nu_a&=-\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
+\delta_{(\kappa a,0)}+w^{\mathrm B}d\omega ,
\end{aligned}
\tag{29}
\]

the entire support lies in \(\Omega_B\), and the established total-variation estimate is

\[
\limsup_{a\to\infty}\frac1a\log\|\nu_a\|_{\mathrm{TV}}
\le4\pi\sqrt z.
\tag{30}
\]

Therefore

\[
\begin{aligned}
\limsup_{a\to\infty}\frac1a\log\epsilon_{B,N}(\nu_a)
&\le4\pi\sqrt z-\beta(I(41)-4\pi)\\
&=5.78458008824\ldots
<4\pi\sqrt\beta=7.53982236861\ldots .
\end{aligned}
\tag{31}
\]

In particular, (24) makes a strict inverse-energy margin equivalent to the finite matrix condition

\[
\boxed{
\limsup_{a\to\infty}\frac1{2a}
\log\bigl(\mathbf b_a^*M_a^{-1}\mathbf b_a\bigr)
<4\pi\sqrt\beta .
}
\tag{32}
\]

This equivalence follows because the additive error in both directions has the strictly smaller rate (31), and the multiplicative error tends to one. It does not assert that (32) holds.

## Entirely finite matrix coefficient

The exact matrix \(M\) in (14) can itself be enclosed by finite polynomial matrices. Keep the space \(\mathcal V_{B,N}\) with \(N=\lceil41B\rceil\), but take a second kernel truncation

\[
N'=\lceil46B\rceil,\qquad
\widehat M_{ij}
=\langle\phi_i,(I+R^{[N']})\phi_j\rangle,\qquad
\eta'=\eta_{B,N'}.
\tag{33}
\]

Equation (10) gives the exact Loewner enclosure

\[
\widehat M-\eta'I\le M\le\widehat M+\eta'I.
\tag{34}
\]

Now

\[
I(46)=27.38077775582\ldots>8\pi,
\]

with an elementary certificate

\[
I(46)>
92\left[\frac{40}{121}
-\frac12\left(\frac{40}{121}\right)^2\right]
>\frac{176}{7}>8\pi,
\]

so

\[
\frac{\eta'}{\lambda_B}
\le\exp[-(I(46)-8\pi)B+o(B)]\longrightarrow0.
\tag{35}
\]

Thus \(\widehat M\) is positive definite for all sufficiently large \(B\), and its contraction \(\mathbf b^*\widehat M^{-1}\mathbf b\) differs from \(\mathbf b^*M^{-1}\mathbf b\) by a multiplicative factor tending exponentially to one. The exact enclosure (34) is available whenever a finite-cutoff certification is desired. The asymptotic input (2) does not by itself give a numerical value for the first admissible cutoff.

All entries in (33) are finite sums of the arithmetic values in (4), the retained continued value \(\mathcal Z(1/2)\), and explicit reference moments. On a nonzero row, put

\[
E=|J|\cosh r,\qquad
0\le r\le\log\frac{2B}{|J|},
\qquad d\omega_J=dr.
\tag{36}
\]

For every integer \(k\ge0\),

\[
\int_{|J|}^{\tau_J}E^k\,d\omega_J
=|J|^k\int_0^{\log(2B/|J|)}\cosh^k r\,dr.
\tag{37}
\]

Expanding \(\cosh^k r\) makes this a finite expression in exponentials and, when needed, the interval length. Scalar moments are

\[
\int_0^B E^\alpha\,d\omega_0
=\frac{B^\alpha}{\alpha}\qquad(\alpha>0),
\tag{38}
\]

which also handles every pairing with the \(\sqrt E\) coordinate.

One may use these monomial bases directly, with their positive Gram matrix \(G\), instead of first orthonormalizing. If \(A\) is the resulting quadratic-form matrix for \(P\), then \(\widehat A\pm\eta'G\) encloses \(A\). For the covector \(\ell_i=\langle\psi_i,b_N\rangle\), the contraction is \(\ell^*A^{-1}\ell\). This is the same quantity as (14). It gives a finite generalized positive-matrix problem without unresolved Fredholm entries. Each arithmetic value remains the full specified value; numerical arithmetic evaluation would require its own accuracy control.

Using the dimensionless basis \((E/B)^k\), with \(\sqrt{E/B}\) in the scalar row, removes the artificial \(B^N\) scale from coordinates and Gram entries without changing the generalized contraction; this does not assert improved conditioning.

## Relation to the existing transport

The retained-source projection used by \(w^{\mathrm B}\) exactly reproduces the weighted rational coordinates

\[
\frac{q_{\beta,J}(E)}{D_a(\xi(E/a))}
\,p(\xi(E/a)),
\qquad \deg p\le n,
\tag{39}
\]

with the explicitly retained low-energy source treated separately. It does not state reproduction of the ordinary moments (16). In particular, representing \(E^k\) by (39) would require \(D_a(\xi)E^k/q_{\beta,J}(E)\) to be an admissible polynomial, which is not supplied by the transport identity. The scalar square-root moment is a separate coordinate as well.

The degree in this conservative model is \(N=14.76a+O(1)\), whereas the current projection degree is \(n=.2272a+O(1)\). This comparison is not a lower bound on the necessary degree or an impossibility theorem for the existing source. The polynomial model is deliberately uniform over the full operator; the actual source may benefit from further cancellation. What remains is an estimate for the finite contraction in (32), or a sharper adapted model that proves such an estimate from the known weighted transport. The reduction alone supplies neither a positive initialization nor an improved bound on \(\gamma_{\mathbb Z}\).
