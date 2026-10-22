# Spectral divided difference and an actual positivity obstruction

The complete signed spectral contraction has an exact positive-square divided-difference representation for the actual translated Padé denominator. Its canonical multiplier is fixed by the paired Bessel transfer, so no arbitrary values at the Padé roots are introduced. The representation retains the full source and target singularities as well as the determinant poles and turning cut.

There is a concrete obstruction to using global convexity of order \(m\) to make this representation positive. For the actual row \(J=\lfloor7a/50\rfloor\), the zeroth genuine window multiplier for the full signed MWK source has more than \(.243a-O(\sqrt a)\) distinct zeros inside every retained packet interval. More strongly, it has more than \(.240a-O_\epsilon(1)\) zeros in the fixed annulus \(\epsilon\le p-p_0\le8\), for every fixed \(0<\epsilon\le10^{-4}\). Since \(m=\lfloor.227a\rfloor\), its \(m\)-th divided differences cannot all have one sign. This remains true after any polynomial of degree less than \(m\) is subtracted. The conclusion concerns all real interpolation tuples; it does not determine the sign for the single prescribed tuple of actual Padé roots, or after the complete spin sum.

The [entry](../ENTRY.md) was read in full. The actual packet is [joint-spectral-packet.md](joint-spectral-packet.md), its positive orthogonality is [resolvent-orthogonality.md](resolvent-orthogonality.md), and the paired transfer and complete singular contour are [turning-cut-distribution.md](turning-cut-distribution.md) and [joint-pole-cut-contour.md](joint-pole-cut-contour.md). Only this new note is changed here. No packet bound or lower obstruction to the full candidate is asserted.

## Exact orthogonality identity

Fix a physical nonzero spin \(J\), and abbreviate
\[
\begin{gathered}
\delta=\frac{J^2}{4B},\qquad r=\frac{\delta}{ad},\qquad
b=p_0+r,\qquad Q=Q_{r,a},\qquad W=W_{r,a},\\
\mu_r=\sum_{n\ge1}h_{n,a}\delta_{q_n},\qquad
q_n=p_{n,a}+r,\qquad d\tau_r(p)=\frac{d\mu_r(p)}{W(p)}.
\tag{1}
\end{gathered}
\]
Here \(W\) is the monic product of the \(2m+1\) actual target error zeros. Thus \(W(p)>0\) on the complete positive spectral support. The measure \(\tau_r\) is positive, has finite moments through degree \(2m\), and
\[
\int Q(p)L(p)\,d\tau_r(p)=0
\qquad(\deg L\le m-1).
\tag{2}
\]
All roots \(\zeta_1<\cdots<\zeta_m\) of \(Q\) are simple and greater than \(b\).

Let \(\phi\) have prescribed finite values at these roots and at the spectral nodes, and suppose
\[
\int |Q(p)\phi(p)|\,d\tau_r(p)<\infty.
\tag{3}
\]
Let \(L_\phi\) be its degree-at-most-\(m-1\) interpolation polynomial at the \(\zeta_i\). Newton interpolation gives
\[
\phi(p)-L_\phi(p)
=Q(p)[\zeta_1,\ldots,\zeta_m,p]\phi.
\tag{4}
\]
Consequently,
\[
\boxed{
\int Q(p)\phi(p)\,d\tau_r(p)
=\int Q(p)^2[\zeta_1,\ldots,\zeta_m,p]\phi\,d\tau_r(p).
}
\tag{5}
\]
Both integrals are absolutely convergent: the interpolation term only uses moments through degree \(2m-1\). If a root coincides with a spectral node, use the confluent divided difference when \(\phi\) is smooth; the corresponding term on both sides vanishes because \(Q(p)=0\).

Equation (5) uses the full infinite orthogonality measure. It is not an orthogonality identity for a truncated spectral measure.

## Canonical actual multiplier

Set \(w=a(c+dq)\), \(E'=w-\delta\), and
\[
T(q)=B+\delta-w,\qquad
U_\delta(w)=\mathscr F_B(E'),\qquad
f(E')=V_B^I(E'),\qquad g(E')=V_B^K(E').
\tag{6}
\]
A dot is the base \(\Lambda=4\pi B\) derivative at fixed \(E'\), and
\[
\mathscr W_B=f\dot g-g\dot f.
\]
Keep the actual full signed source transform
\[
S_J(q)=\int
\frac{\Pi_B(E-\delta)}{P_J(E)}
\mathcal K_N(q,\xi(E))\,d\mu_{a,J}^{>}(E).
\tag{7}
\]
For the fixed genuine jet \(V_j\), let \(b_{j,\delta}\) be the exact paired coefficient. Define
\[
\boxed{
\phi_{J,j}(q)
=-\frac{W(q)T(q)^K U_\delta(w)(q_a+r-q)}{4\pi a}
\,b_{j,\delta}(q)S_J(q).
}
\tag{8}
\]
This specifies the values at the Padé roots, as well as the node values. It does not analytically continue the quotient \(1/\Pi'_B\), which would introduce unrelated real poles.

At a base spectral zero \(E_n\), the exact identities are
\[
 b_{j,\delta}(q_n)
=-\frac{g(E_n)V_j(E_n+\delta)}{\mathscr W_B(E_n)},
\qquad
h_{n,a}\Pi'_B(E_n)
=\frac{4\pi\mathscr W_B(E_n)}
{d(q_a-p_{n,a})g(E_n)U(E_n)}.
\tag{9}
\]
The second identity follows by matching the positive-resolvent residue to the residue of \(\dot f/f\). At a critical collision, the products in (8)–(10) are interpreted by their continuous cancellation. The [removable-pole proof](removable-real-determinant-pole.md) supplies this continuation.

Substitution gives precisely
\[
\boxed{
\phi_{J,j}(q_n)
=\frac{W(q_n)T(q_n)^K S_J(q_n)V_j(E_n+\delta)}
{ad\,h_{n,a}\Pi'_B(E_n)}.
}
\tag{10}
\]
Thus the actual source-weighted sample coefficient satisfies
\[
\mathcal A_{J,n}^{(j)}
=\frac{h_{n,a}Q(q_n)}{W(q_n)}\phi_{J,j}(q_n),
\tag{11}
\]
and the complete nonscalar contraction is exactly
\[
\boxed{
\mathfrak B^{\rm ns}_{j,a}
=e^\Lambda\sum_{J\ne0}
\int Q_{r_J,a}(p)^2
[\zeta_{1,J},\ldots,\zeta_{m,J},p]\phi_{J,j}
\,d\tau_{r_J}(p).
}
\tag{12}
\]
The existing absolute spectral-tail estimate verifies (3) for every fixed jet. The complete signed measure in (7) is retained before the integration in (12).

## Cauchy representation with every singular set retained

Write \(E_r=QF_r-A_r\), and define
\[
I_r(z)=\int\frac{Q(p)^2}{p-z}\,d\tau_r(p),\qquad
M_r(z)=\int\frac{Q(p)}{p-z}\,d\tau_r(p).
\]
The actual orthogonality identities give
\[
\boxed{
M_r(z)=\frac{E_r(z)}{W(z)}=\frac{I_r(z)}{Q(z)}.
}
\tag{13}
\]
With the canonical multiplier (8), the exact complete-error formula is
\[
\boxed{\phi_{J,j}(z)M_r(z)=-Z_{j,\delta}(z)S_J(z).}
\tag{14}
\]

The singular set of \(\phi\) consists of its surviving determinant poles, the finite turning cut with its endpoints, and the compact source and target singular sets carried by \(S_J\). The factor \(q_a+r-z\) removes the real determinant pole. There is no pole at a positive spectral point or at a Padé root. Let \(\Sigma\) be a union of positively oriented contours enclosing all those singular sets and no positive spectral point or Padé root. The geometric separation established for the joint contour permits this choice for each fixed \(a,J\).

For completeness, the contour at infinity vanishes in the divided-difference formula. The actual projected source kernel gives
\(S_J(z)=O(z^{-N-2})\). The paired fixed-jet coefficient has only algebraic growth \(b_{j,\delta}(z)=O(z^{C_j})\) at infinity, as proved using the two-wave cancellation in [finite-shift-pole-reduction.md](finite-shift-pole-reduction.md). For each fixed \(a\), its physical displacement \(\delta\) is finite; no bound uniform in \(a\) is needed for this contour identity. Since \(\deg U=k_a+1\), \(\deg W=2m+1\), and \(N=m+k_a+2K+208\),
\[
\phi_{J,j}(z)=O\!\left(z^{m-K-207+C_j}\right).
\tag{15}
\]
For sufficiently large \(a\), this is \(O(z^{m-2})\). The residue theorem applied to the interpolation-node contour therefore yields
\[
\boxed{
[\zeta_1,\ldots,\zeta_m,p]\phi
=\frac1{2\pi i}\oint_\Sigma
\frac{\phi(z)}{Q(z)(p-z)}\,dz.
}
\tag{16}
\]
A confluent value follows by continuity. The sign can also be checked on \(\phi(x)=(s-x)^{-1}\): both sides equal \([\prod_i(s-\zeta_i)(s-p)]^{-1}\).

Integrating against \(Q^2d\tau_r\) is legitimate because \(\Sigma\) is compact and separated from the spectral support, while \(\int Q^2d\tau_r<\infty\). Equations (13)–(16) give
\[
\boxed{
\int Q\phi\,d\tau_r
=\frac1{2\pi i}\oint_\Sigma\phi(z)\frac{E_r(z)}{W(z)}\,dz
=-\frac1{2\pi i}\oint_\Sigma Z_{j,\delta}(z)S_J(z)\,dz.
}
\tag{17}
\]
Splitting \(\Sigma\) into the determinant/turning component and the source/target component recovers the joint pole-plus-cut term and the prescribed direct-and-projection term. In particular, dropping the source/target contours would change the actual sample contraction. Every finite endpoint principal part is retained in (16)–(17).

## Finite packet

For the exact cutoff \(R\), define on the real spectral half-line
\[
\phi_{J,j}^{R}(p)
=\mathbf1_{p<b+R}\phi_{J,j}(p),
\tag{18}
\]
using the same convention at an interpolation root if needed. Equation (5) gives the exact finite packet representation
\[
\boxed{
\mathfrak S_{j,a}(R)
=e^\Lambda\sum_{J\ne0}\int Q_{r_J,a}(p)^2
[\zeta_{1,J},\ldots,\zeta_{m,J},p]\phi_{J,j}^{R}
\,d\tau_{r_J}(p).
}
\tag{19}
\]
The integral in (19) is still over the full infinite measure. For \(p\ge b+R\), its divided difference generally equals \(-L_{\phi^R}(p)/Q(p)\), rather than zero. Those terms supply the orthogonality correction. The hard cutoff has no holomorphic continuation, so (16) cannot be applied to it without retaining an additional cutoff contribution. Alternatively, use the full analytic formula (12) and the already established absolute tail bound.

## An actual row with too many zeros

Consider the zeroth genuine jet \(j=0\), and take the physical row
\[
J_a=\lfloor7a/50\rfloor,\qquad
r_a\longrightarrow r_*:=\frac{(7/50)^2}{4\beta d}=\frac{49}{90}.
\tag{20}
\]
This row lies strictly below the retained endpoint \(\kappa a=.15a\). Put
\[
p=p_0+u,
\qquad q=b+u,
\qquad E'=B+ad u,
\qquad u\in[a^{-1},8].
\tag{21}
\]
The two positive Bessel arguments are
\[
y=4\pi a\sqrt{\beta d}\sqrt u,
\qquad y_+=4\pi a\sqrt{\beta d}\sqrt{u+r_a}.
\tag{22}
\]
They both tend to infinity uniformly on (21). Also
\[
0\le t=\frac{y^2}{\Lambda^2},\quad
 t_+=\frac{y_+^2}{\Lambda^2}
\le\frac d\beta(8+r_a)<\frac23
\tag{23}
\]
for all sufficiently large \(a\).

Use the exact polynomials
\[
A(t)=1-\alpha_\Lambda t^{33},\qquad
N(t)=\alpha_\Lambda-t^{33}-\frac{66\alpha_\Lambda}{\Lambda}t^{32},
\qquad \alpha_\Lambda=\frac{67}{65}+O(\Lambda^{-1}).
\tag{24}
\]
Both \(A\) and \(N\) are positive and bounded away from zero on (23), uniformly for large \(a\). Define the two real combinations
\[
\begin{aligned}
\mathcal J_\Lambda(y)&=\Lambda A(t)J_{34}(y)-yN(t)J_{33}(y),\\
\mathcal Y_\Lambda(y)&=\Lambda A(t)Y_{34}(y)-yN(t)Y_{33}(y).
\end{aligned}
\tag{25}
\]
They never vanish simultaneously. Indeed, the determinant of the adjacent-order \(J/Y\) pair is nonzero by the [exact Bessel cross-product identity](https://dlmf.nist.gov/10.5.E2), while their coefficient vector is nonzero.

The exact continuation of the two window branches on this ray has the form
\[
V_B^I(E')=C_B y^{-34}\mathcal J_\Lambda(y),
\qquad
V_B^K(E')=\frac\pi2 C_B y^{-34}
\bigl[\mathcal Y_\Lambda(y)+i\mathcal J_\Lambda(y)\bigr],
\tag{26}
\]
for one boundary convention; changing the boundary convention adds a constant multiple of the first branch and does not change the cross determinant. Formula (26) follows from the [modified-Bessel connection formula](https://dlmf.nist.gov/10.27.E8). In particular, the numerator of \(b_{0,\delta}\) is a nonzero prefactor times
\[
\mathcal J_\Lambda(y)\mathcal Y_\Lambda(y_+)
-\mathcal Y_\Lambda(y)\mathcal J_\Lambda(y_+).
\tag{27}
\]

Let \(\psi_\Lambda(y)\) be a continuous argument of
\(\mathcal J_\Lambda(y)+i\mathcal Y_\Lambda(y)\). The [fixed-order real Bessel expansion](https://dlmf.nist.gov/10.17) gives, with \(\chi=y-33\pi/2-\pi/4\),
\[
\mathcal J_\Lambda(y)+i\mathcal Y_\Lambda(y)
=\sqrt{\frac2{\pi y}}e^{i\chi}
[-yN(t)-i\Lambda A(t)]\bigl(1+O(y^{-1})\bigr).
\tag{28}
\]
The error is relative and uniform on (23), since the coefficient norm is bounded below by a fixed multiple of \(\Lambda\). The coefficient in brackets remains in one quadrant. Thus a continuous choice of argument in (28) has a bounded correction to \(y\), with no accumulating winding ambiguity. It follows uniformly on (21) that
\[
D_a(u):=\psi_\Lambda(y_+)-\psi_\Lambda(y)
=4\pi a\sqrt{\beta d}
\bigl(\sqrt{u+r_a}-\sqrt u\bigr)+O(1).
\tag{29}
\]
Equation (27) vanishes exactly when \(D_a(u)\in\pi\mathbb Z\).

At the endpoints,
\[
\begin{aligned}
\frac{D_a(a^{-1})}{\pi}
&=2|J_a|-4\sqrt{\beta d}\sqrt a+O(1),\\
\frac{D_a(8)}{\pi}
&=4a\sqrt{\beta d}
\bigl(\sqrt{8+r_*}-\sqrt8\bigr)+O(1).
\end{aligned}
\tag{30}
\]
Continuity alone now supplies a distinct zero for every integer level strictly between these endpoint values. No monotonicity approximation is needed. Their number is at least
\[
\begin{aligned}
&\left[\frac7{25}
-4\sqrt{\beta d}\bigl(\sqrt{8+49/90}-\sqrt8\bigr)\right]a
-O(\sqrt a)\\
&\hspace{15mm}=.2440786592\ldots\,a-O(\sqrt a)
>.243a-O(\sqrt a).
\tag{31}
\end{aligned}
\]
The last strict bound is elementary: \(\sqrt{\beta d}<.095\), \(49/90<.545\), and \(\sqrt8>2.8\), so
\[
4\sqrt{\beta d}\bigl(\sqrt{8+49/90}-\sqrt8\bigr)
=\frac{4\sqrt{\beta d}(49/90)}{\sqrt{8+49/90}+\sqrt8}<.037.
\]

On the interval (21), the base determinant has no real zero: its unique positive real zero has \(t=1+O(a^{-1})\), whereas (23) stays below \(2/3\). Hence all zeros counted in (31) are genuine zeros of \(b_{0,\delta}\). They are also zeros of the canonical multiplier (8). Every allowed packet cutoff has \(R\ge2p_0=8.4\), so this entire zero count lies strictly within the retained packet.

The same argument is stronger on any fixed annulus \(\epsilon\le u\le8\), where \(0<\epsilon\le10^{-4}\) is fixed before \(a\to\infty\). Both Bessel arguments are then of order \(a\), and the number of distinct zeros is at least
\[
\begin{aligned}
c(\epsilon)a-O_\epsilon(1),\qquad
c(\epsilon)
&=4\sqrt{\beta d}\left[
\sqrt{\epsilon+49/90}-\sqrt\epsilon
-\sqrt{8+49/90}+\sqrt8\right]\\
&\ge c(0)-4\sqrt{\beta d}\sqrt\epsilon
>.244-.0038>.240.
\end{aligned}
\tag{31a}
\]
Here \(c(0)>.244\) follows directly by rational bounds in (31): use \(\sqrt{\beta d}<.095\), \(49/90<.5445\), \(\sqrt{8+49/90}>2.923\), and \(\sqrt8>2.828\). Thus the obstruction survives removal of an arbitrarily small fixed lower spectral tail. The threshold for sufficiently large \(a\) may depend on the chosen \(\epsilon\), as required by this order of limits.

## Consequence for positivity

First replace only the source measure in (7) by its actual positive leading MWK density, and denote the result by \(S_J^{(1)}\). This transform is nonzero on \(q>b\): \(P_J(E)\) has the constant source sign \((-1)^m\), \(\Pi_B(E-\delta)>0\), and the exact exterior Legendre remainder kernel has constant sign \((-1)^N\). Thus
\[
(-1)^{N+m}S_J^{(1)}(q)>0\qquad(q>b).
\tag{32}
\]
In fact, after this sign normalization it is a positive Laplace mixture and is completely monotone, but only strict nonvanishing is needed here. The [full-source high-spin estimate](spectral-source-stieltjes.md) proves, for the precise row (20),
\[
|S_{J_a}^{\rm rem}(q)|
\le e^{-1.4a}|S_{J_a}^{(1)}(q)|
\qquad(q>1)
\tag{32a}
\]
uniformly for all sufficiently large \(a\). Its proof integrates the actual spin-edge singularity in total variation. Thus the full signed source transform has the same strict sign as (32) on the entire interval used above. This is a sign statement for the transform, not a claim that its full signed representing measure is positive or that every derivative is completely monotone.

Both canonical multipliers \(\phi^{(1)}_{J_a,0}\) and \(\phi_{J_a,0}\) are therefore real analytic and not identically zero on \((b,b+8)\), and each has more than \(m\) distinct zeros there by (31). The same statement holds strictly inside every fixed interval \((b+\epsilon,b+8)\) covered by (31a), after discarding at most its two endpoint zeros.

A nonzero real analytic function with \(m+1\) distinct zeros cannot have all its order-\(m\) divided differences of one sign on their interval. To see this, suppose the derivative \(\phi^{(m)}\) has one weak sign. The Hermite–Genocchi formula writes the divided difference at those \(m+1\) zeros as a positive simplex average of \(\phi^{(m)}\). Its value is zero, so the derivative vanishes throughout the interior of their convex hull. Analyticity then makes \(\phi\) a polynomial of degree less than \(m\), and its \(m+1\) zeros force it to vanish identically, a contradiction. Conversely, a common sign of all order-\(m\) divided differences forces that sign for the derivative by coalescing the interpolation nodes.

Therefore, for all sufficiently large \(a\),
\[
\boxed{
\phi_{J_a,0}\text{ has both positive and negative order-}m
\text{ divided differences inside }(b+\epsilon,b+8),
\quad 0<\epsilon\le10^{-4}\text{ fixed}.
}
\tag{33}
\]
Equivalently, its \(m\)-th derivative takes both signs there. The same conclusion holds for the positive leading source alone. Subtracting any polynomial of degree at most \(m-1\) changes neither conclusion. Thus the obstruction survives the polynomial terms killed by orthogonality and applies to an actual physical row with its full signed MWK source. The proof only needs the nontriviality of the source transform; (32a) supplies the stronger strict-sign statement.

The result rules out a uniform rowwise proof based on global order-\(m\) convexity. It does not prove that
\([\zeta_{1,J},\ldots,\zeta_{m,J},p]\phi_{J,j}\) changes sign for the one prescribed root tuple: that is a weaker property than the sign of every divided difference. Nor does it control cancellations between different spin rows, whose actual Padé roots differ. Those two questions remain open for the full packet (19).
