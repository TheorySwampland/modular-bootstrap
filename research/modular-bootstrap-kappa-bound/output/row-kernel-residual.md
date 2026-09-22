# Direct kernel residual of the row interpolant

The explicit separate-row Legendre repair admits a stronger direct regular-kernel bound than a generic operator norm. At degree \(L=\lfloor a/4\rfloor\), the exponent upper bound for \(Q_Cf\) improves by more than \(3/20\). For the scalar square-root variant with \(L=\lfloor a/8\rfloor\), the full \(R_Cf\) bound improves by more than \(1/5\), because that construction also removes the scalar rank term.

These improvements do not yet give the required full-energy exponent. The proof bounds source and interpolant contributions separately. It does not quantify their signed cancellation. A separate exact Bessel-coefficient argument also shows why uniformly approximating the kernel on the whole input support cannot supply exponentially small errors at the currently matched degrees; this is not a lower bound on the actual signed residual.

## Input and exact cancellation

Use the actual source and the two explicit outputs in [row polynomial cost](row-polynomial-cost.md), with

\[
\kappa=1/10,\quad\gamma=1/4,\quad b=\kappa a,\quad C=\gamma a,
\quad\alpha=9/40,\quad v=6/25,\quad I_a=(\alpha a,va).
\tag{1}
\]

The source is \(n=-\mathbf1_{0<E\le b}q_a^{\mathrm{vac}}\). Let \(M_J=\int|n_J|\,d\omega_J\) and \(T_n=\sum_JM_J\). The inherited vacuum bound gives

\[
T_n\le3300ab^2e^{S_0a},\qquad S_0=4\pi\sqrt\kappa=4\pi/\sqrt{10}.
\tag{2}
\]

All input rows have \(|J|\le b\). The ordinary output f is either \(n+r\), with degree-L energy interpolation on every row, or \(n+\widetilde r\), with the scalar interpolation in \(s=\sqrt E\) of degree \(D=2L+1\). Every row satisfies the ordinary zero-moment equations through energy degree L, including mass zero. These ordinary integrals exist; a scalar constant is not promoted to a Hilbert test.

Write the exact canonical kernel, as in [spin-opening module](spin-opening-module.md), as

\[
R=Q+12g_C\otimes g_C,\qquad
Q_{jJ}(e,E)=2\mathbf1_{jJ\ne0}Z_{j,J}(1/2)+K_{jJ}(e,E),
\]

\[
K_{jJ}(e,E)=2\sum_{s\ge1}\frac{S(j,J;s)}s
\left[
\cos\frac{2\pi\sqrt{(e+j)(E+J)}}s
\cos\frac{2\pi\sqrt{(e-j)(E-J)}}s-1
\right].
\tag{3}
\]

The cosine factors mean their entire even power series. Row mass zero gives \(Qf=Kf\) exactly. For the square-root interpolant, \(\langle g_C,f\rangle=0\) as well, so \(Rf=Qf\). For the ordinary energy interpolant, the scalar rank contribution must still be retained unless separately canceled. None of these identities is asserted for the inverse seed \(P_C^{-1}f\).

The output is always the entire shaped band \(\Omega_C\). Its geometry gives

\[
\sqrt{e+j}+\sqrt{e-j}\le2\sqrt C,
\qquad
\sum_j\int_{\Omega_C}e^2\,d\omega_j\le3(2C)^3.
\tag{4}
\]

The first inequality follows from the boundary \(e=C+j^2/(4C)\); the second is the inherited cumulative moment bound. Retaining an output factor e below handles the scalar \(de/e\) endpoint in the Hilbert norm.

## A fixed shell ellipse

Write \(E=a(c+hx)\), with \(c=93/400\), \(h=3/400\). Take the Bernstein ellipse \(x=(z+z^{-1})/2\), \(|z|=6\). On its filled interior,

\[
\operatorname{Re}(E\pm J)\ge\frac7{64}a,\qquad
|E\pm J|\le A_6a,\qquad A_6=\frac{569}{1600}.
\tag{5}
\]

Indeed \(\cosh(\log6)=37/12\), \(\sinh(\log6)=35/12\), and \(|J|\le a/10\). For \(\operatorname{Re}z>0\),
\(|\operatorname{Im}\sqrt z|\le|\operatorname{Im}z|/(2\sqrt{\operatorname{Re}z})\). Combining this with (4) bounds the sum of imaginary parts of the two cosine arguments by \(A_*a/s\), where

\[
A_*=
\frac{2\pi\sqrt\gamma\,h\sinh(\log6)}{\sqrt{7/64}}
=\frac{\pi\sqrt7}{40}.
\tag{6}
\]

The elementary inequalities
\(|\cos z|\le e^{|\operatorname{Im}z|}\) and
\(|\cos z-1|\le|z|^2e^{|\operatorname{Im}z|}/2\)
give an intact-bracket bound

\[
\left|\cos z_+\cos z_--1\right|
\le\frac{4\pi^2 eA_6a}{s^2}e^{A_*a/s}.
\]

Use \(|S(j,J;s)|\le s\) and \(\sum s^{-2}=\pi^2/6\). The complete arithmetic kernel therefore obeys the finite ellipse bound

\[
\boxed{
\sup_{x\in\mathcal E_6}|K_{jJ}(e,a(c+hx))|
\le\mathfrak M(e,a):=
\frac{4\pi^4}{3}eA_6a\,e^{A_*a}.}
\tag{7}
\]

This proves normal convergence on the ellipse as well. On the physical source interval, the simpler real bound is

\[
|K_{jJ}(e,E)|\le\frac{8\pi^4}{3}eE
\le\frac{8\pi^4}{3}eb.
\tag{8}
\]

## Actual Legendre coefficient bound

For fixed output \((e,j)\) and input spin J, let

\[
\widehat K_{J,k}(e,j)
=\frac{2k+1}{2}\int_{-1}^{1}
K_{jJ}(e,a(c+hx))P_k(x)\,dx.
\]

An analytic function bounded by \(\mathfrak M\) on \(\mathcal E_\rho\) has a Chebyshev polynomial approximation of degree k−1 with error at most
\(2\mathfrak M\rho^{1-k}/(\rho-1)\). This follows by the Laurent-series Cauchy bound for its Chebyshev coefficients and a geometric tail sum. Orthogonality of \(P_k\) to smaller-degree polynomials and \(|P_k|\le1\) imply, at \(\rho=6\),

\[
\boxed{
|\widehat K_{J,k}(e,j)|
\le\frac{12}{5}(2k+1)\mathfrak M(e,a)6^{-k}
\qquad(k\ge0).}
\tag{9}
\]

For k=0 the right side exceeds the direct supremum bound, so the same formula holds.

The actual row interpolant in the cost theorem has source coefficients \(\mu_{J,k}\), with \(|\mu_{J,k}|\le M_J62^k\), and ordinary shell density
\(-d_a^{-1}\sum_{k=0}^L(2k+1)\mu_{J,k}P_k\). Its exact kernel pairing is consequently

\[
\int K_{jJ}(e,E)r_J(E)\,d\omega_J(E)
=-\sum_{k=0}^{L}\mu_{J,k}\widehat K_{J,k}(e,j).
\tag{10}
\]

There is no unspecified polynomial fit in (10). Using (7)–(10), and \(\sum_{k=0}^L(2k+1)=(L+1)^2\), proves

\[
\boxed{
|(Qf)_j(e)|\le
\frac{8\pi^4}{3}eaT_n
\left[\kappa+
\frac65 A_6(L+1)^2(31/3)^L e^{A_*a}\right].}
\tag{11}
\]

Multiplying the right side's coefficient of e by \(\sqrt3(2C)^{3/2}\) gives an explicit bound for \(\|Q_Cf\|_{\mathcal H_C}\). All energies, all output spins, and all arithmetic denominators are included.

If \(L=\lfloor\eta a\rfloor\), (2) and (11) give

\[
\boxed{
\limsup a^{-1}\log\|Q_Cf\|
\le\chi_{\rm poly}:=S_0+A_*+\eta\log(31/3).}
\tag{12}
\]

The generic norm estimate combined with this interpolant's known norm bound instead gives \(z_{\rm poly}=S_0+\eta\log62\). At \(\eta=1/4\), the improvement between these two upper exponents is

\[
z_{\rm poly}-\chi_{\rm poly}
=\tfrac14\log6-\frac{\pi\sqrt7}{40}>\frac3{20}.
\tag{13}
\]

For an exact elementary margin, \(\log6>3/2\) follows from \(\mathrm e<3\) and \(\sqrt3<2\), while \(\pi<22/7\), \(\sqrt7<8/3\) give \(A_*<22/105\). Thus the difference exceeds \(3/8-22/105=139/840>3/20\). This compares proved absolute upper rates and does not identify the actual residual exponent. A relative bound on \(\|Qf\|/\|f\|\) would require additional information.

## Scalar square-root interpolant

Keep the nonzero-row estimate, but on the scalar row put \(s=\sqrt E\) and use the degree-D Legendre interpolant on \((\sqrt{\alpha a},\sqrt{va})\), where \(D=2L+1\). Define

\[
A_s=\frac{35\pi}{12}(\sqrt v-\sqrt\alpha),\qquad
Z_s=\frac{49\sqrt v-25\sqrt\alpha}{24}.
\tag{14}
\]

On its parameter-six ellipse, \(|s|\le Z_s\sqrt a\). The cosine arguments in (3) are linear in s for scalar input. Their total imaginary part is at most \(A_sa/q\) for denominator q. The same intact-bracket proof gives

\[
\sup_{\mathcal E_6}|K_{j0}(e,s^2)|
\le\frac{4\pi^4}{3}eaZ_s^2e^{A_sa}.
\]

The source coefficients now satisfy \(|\widetilde\mu_k|\le M_0 124^k\). Repeating (9)–(10), and writing \(T_{n,\ne0}=T_n-M_0\), gives

\[
\boxed{
\begin{aligned}
|(Q\widetilde f)_j(e)|\le\frac{8\pi^4}{3}ea
\bigl[&\kappa T_n
+\tfrac65A_6T_{n,\ne0}(L+1)^2(31/3)^Le^{A_*a}\\
&+\tfrac65Z_s^2M_0(D+1)^2(62/3)^De^{A_sa}\bigr].
\end{aligned}}
\tag{15}
\]

Again multiply the coefficient of e by \(\sqrt3(2C)^{3/2}\) for the full Hilbert norm. Here \(R_C\widetilde f=Q_C\widetilde f\), so this is already the complete direct kernel residual. Its rate satisfies

\[
\boxed{
\limsup a^{-1}\log\|R_C\widetilde f\|
\le\chi_{\sqrt{\phantom E}}:=S_0+
\max\{A_*+\eta\log(31/3),\ A_s+2\eta\log(62/3)\}.}
\tag{16}
\]

At \(\eta=1/8\), this improves the previous bound \(z_{\sqrt{\phantom E}}=S_0+\tfrac14\log124\) by more than \(1/5\). For the scalar term the gain is \(\tfrac14\log6-A_s\). Since \(\sqrt v>12/25\), \(\sqrt\alpha>47/100\), one has \(\sqrt v-\sqrt\alpha=(v-\alpha)/(\sqrt v+\sqrt\alpha)<3/190\), and hence \(A_s<11/76<3/20\). The gain exceeds \(3/8-3/20=9/40>1/5\). For the nonzero-row term,

\[
\tfrac14\log124-\tfrac18\log(31/3)-A_*
=\tfrac18\log1488-A_*>
\tfrac34-\tfrac{22}{105}>\tfrac15,
\]

using \(1488>6^4\) and \(\log6>3/2\).

## A general moment-only remainder and degree scale

For comparison, let f be any ordinary numerator with the same input support and separate-row moments through L. Write \(T_f=\sum_J\int|f_J|\,d\omega_J\). On each row use the larger interval \([|J|,va]\), with ellipse parameter \(\rho=e^t>1\). If \(\ell_J=va-|J|\), then

\[
|\operatorname{Im}\sqrt{E\pm J}|
\le\sqrt{\ell_J}\sinh(t/2).
\]

For the opening factor this follows from the ellipse parametrization. Adding the positive real shift \(2|J|\) decreases \(|\operatorname{Im}\sqrt z|\), giving the other factor. Together with (4), \(|E\pm J|\le(v+\kappa)a\cosh^2(t/2)\), and the same arithmetic sum, Chebyshev truncation and moment cancellation imply

\[
\boxed{
|(Qf)_j(e)|\le
\frac{8\pi^4}{3}(v+\kappa)aeT_f
\frac{\cosh^2(t/2)}{e^t-1}
\exp\{\xi a\sinh(t/2)-Lt\},
\quad \xi=4\pi\sqrt{\gamma v}.}
\tag{17}
\]

This bound has explicit finite constants and the same Hilbert conversion as (11). For \(L/a\to\eta\), optimizing its exponential part gives a suppression rate

\[
\mathcal D(\eta)=
\begin{cases}
0,&\eta\le q_v,\\
2\bigl[\eta\operatorname{arcosh}(\eta/q_v)
-\sqrt{\eta^2-q_v^2}\bigr],&\eta>q_v,
\end{cases}
\qquad q_v=2\pi\sqrt{\gamma v}=\frac{\pi\sqrt6}{5}.
\tag{18}
\]

When \(\eta\le q_v\), taking \(t=1/a\) keeps the remaining factor polynomial but yields no exponential suppression. This degree threshold belongs to this full-interval ellipse bound; it is not claimed to be the optimal degree on the disconnected support. The actual Riesz estimate (12) is better at the available degrees because it uses the known interpolation coefficients instead of arbitrary signed input variation.

## A genuine uniform-approximation obstruction

There is also an obstruction on the source interval itself. In the scalar block,

\[
Q_{00}(e,E)=\sum_{s\ge1}\frac{\varphi(s)}s
\left[\cos\frac{4\pi\sqrt{eE}}s-1\right].
\tag{19}
\]

For \(E=b(1+x)/2\), the Chebyshev coefficient of degree n≥1 is

\[
a_n(e)=2(-1)^n\sum_{s\ge1}\frac{\varphi(s)}s
J_{2n}\left(\frac{4\pi\sqrt{eb}}s\right).
\tag{20}
\]

This is the Jacobi–Anger identity [DLMF 10.12.3](https://dlmf.nist.gov/10.12.E3), with the half-angle substitution. Take \(n=L+1\) and \(e=n^2/(4\pi^2b)\). If \(L/a\to\eta\in(0,q_b)\), where

\[
q_b=2\pi\sqrt{\gamma\kappa}=\pi/\sqrt{10},
\tag{21}
\]

then \(e<C\) for all sufficiently large a, and the first Bessel term is \(J_{2n}(2n)\).

The fixed transition-parameter formula [DLMF 10.19.8](https://dlmf.nist.gov/10.19.E8), with \(P_0=1\) from [10.19.10](https://dlmf.nist.gov/10.19.E10), gives
\(J_m(m)\sim2^{1/3}\operatorname{Ai}(0)m^{-1/3}>0\). These primary formulas were inspected on 2026-09-23; DLMF version 1.2.8, released 2026-09-15. There is no varying transition parameter in this use.

The remaining arithmetic denominators are exponentially smaller. Directly from the absolute Bessel power series and \(m!\ge(m/\mathrm e)^m\), for m≥2,

\[
\sum_{s\ge2}\frac{\varphi(s)}s|J_m(m/s)|
\le\left(1+\frac2{m-1}\right)
e^{-(\log4-17/16)m}.
\tag{22}
\]

Indeed the individual term is at most
\((m/(2s))^m(m!)^{-1}\exp[m^2/(4s^2(m+1))]\); sum \(s^{-m}\) by its first term and an integral. The exponent in (22) is positive. Thus \(|a_n(e)|\ge c n^{-1/3}\) eventually. A degree-L polynomial has zero nth Chebyshev coefficient, while any bounded error has that coefficient at most twice its supremum norm. Consequently

\[
\boxed{
\sup_{0<e<C}\ \inf_{\deg p\le L}
\sup_{0\le E\le b}|Q_{00}(e,E)-p(E)|
\ge c_\eta a^{-1/3}.}
\tag{23}
\]

The source interval is contained in the actual input support, so a gap between the source and shell cannot remove this obstruction to an unweighted uniform bound. It still gives no lower bound on the signed pairing with the particular source and interpolant, or on an approximation weighted by their strongly varying densities.

The square-root variant has additional scalar moments and needs its own check. On \(s\in[0,\sqrt b]\), set \(x=2s/\sqrt b-1\) and \(w=2\pi\sqrt{eb}\). The nth Chebyshev coefficient of (19), as a function of s, is

\[
2\sum_{q\ge1}\frac{\varphi(q)}q
J_n(w/q)\cos(w/q+n\pi/2).
\tag{24}
\]

Choose \(n\in\{D+1,D+2\}\), and for each choice take w=n. The two primary cosine factors have arguments differing by \(1+\pi/2\); at least one has modulus at least \(\tfrac12\cos1>1/4\), by the sine difference identity. The same turning estimate and (22) give a lower bound of the form (23) for degree-D polynomials in \(\sqrt E\) whenever \(D/a\to\delta\in(0,q_b)\). The current \(D/a\to1/4\) qualifies, as do the ordinary degrees \(1/4\) and \(1/8\). This establishes failure of that uniform approximation route, not failure of the physical repair.

## Energy implication and remaining cancellation

The exact resolvent identity, with \(P_C=I+R_C\), is

\[
Q_{\mathrm{total}}(f)=\|f\|^2-\langle f,R_Cf\rangle
+\langle R_Cf,P_C^{-1}R_Cf\rangle.
\tag{25}
\]

For any proved finite coercivity bound \(P_C\succeq mI\),

\[
Q_{\mathrm{total}}(f)
\le\|f\|^2+\|f\|\|R_Cf\|+m^{-1}\|R_Cf\|^2.
\tag{26}
\]

For the square-root interpolant, (15) supplies the full residual in (26). With the inherited asymptotic inverse rate \(m^{-1}=e^{(2\pi+o(1))a}\), its present sufficient root-energy upper exponent is
\(\max\{z_{\sqrt{\phantom E}},\chi_{\sqrt{\phantom E}}+\pi\}\). It remains above \(2\pi\): the bound (16) already exceeds \(S_0>\pi\). This is a limitation of the established upper estimate, not an energy lower bound or infeasibility result. For the ordinary interpolant one must first include its uncanceled scalar rank term before applying (26).

The exact signed expression still available is (10) combined with the source term. Controlling their cancellation, or a suitably source-weighted polynomial remainder, is the unresolved step. The present note concerns \(Q_Cf\) and \(R_Cf\) directly; it does not replace them by \(R_CP_C^{-1}f\), establish a threshold equation, or construct a new feasible κ.

## Review

The full-interval ellipse estimate and the scalar turning-coefficient obstruction were independently derived. A complete independent read-only review of the assembled proof then recomputed the parameter-six ellipse geometry, intact arithmetic bracket, Legendre coefficient factor, both actual interpolant pairings, scalar square-root constants, Hilbert conversion, exact exponent margins, and resolvent application. A separate full root review checked the same formulas and the primary DLMF identities. Both reviews passed. No numerical matrix integral or parameter scan was performed; the upper-rate improvement and the uniform-approximation obstruction retain the distinct scopes stated above.
