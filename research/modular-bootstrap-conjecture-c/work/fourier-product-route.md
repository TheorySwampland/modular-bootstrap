# Fourier product route

Date: 11 September 2026. A rotated product of one-dimensional Fourier partners gives an exact spin-dependent modular functional. With Gaussian polynomial factors, the construction applies to the full Virasoro torus class through finite derivatives, including states with one chiral weight below \((c-1)/24\). Its mixed chiral sector becomes a polynomial modulus inequality on circles of integer radius.

Finite signed sums of these products span the entire finite \(S\)-derivative space after parity averaging. A single product is a more restrictive analytic ansatz. This note proves an arbitrary-degree tail constraint for a single product and excludes both affine quotient shortcuts. General odd-degree products, rational quotients, and signed sums remain open; no certificate for Conjecture C is obtained.

## Fourier convention

Set

\[
\xi=\frac{c-1}{24},\qquad a=2\xi,\qquad
E=\Delta-a,\qquad J=h-\bar h\in\mathbb Z.
\tag{1}
\]

Introduce squared momentum coordinates

\[
x^2=2(h-\xi)=E+J,\qquad
y^2=2(\bar h-\xi)=E-J.
\tag{2}
\]

Either coordinate can be imaginary. All functions used below are even entire functions of each coordinate, so their evaluation depends only on (2), without a square-root branch choice.

Use the Fourier convention

\[
\widehat f(\zeta)=\int_{\mathbb R^d}f(v)e^{-2\pi i v\cdot\zeta}\,dv.
\tag{3}
\]

For a real polynomial \(P\), let its Gaussian Fourier partner \(Q=\mathscr FP\) be defined by

\[
\widehat{\bigl(e^{-\pi v^2}P(v^2)\bigr)}(w)
=e^{-\pi w^2}Q(w^2).
\tag{4}
\]

This is an involution on real polynomials. An explicit monomial formula is

\[
\mathscr F(z^k)
=\sum_{j=0}^k
(-1)^j
\frac{(2k)!}{(2j)!(k-j)!(4\pi)^{k-j}}\,z^j.
\tag{5}
\]

It follows by differentiating the Fourier transform of \(e^{-\pi v^2}\). In particular, with \(\tau_0=1/(2\pi)\),

\[
\mathscr F(1)=1,\qquad
\mathscr F(z)=\tau_0-z,\qquad
\mathscr F(z^2)=z^2-6\tau_0z+3\tau_0^2.
\tag{6}
\]

The normalized Laguerre polynomials

\[
\ell_n(z)=L_n^{(-1/2)}(2\pi z)
\tag{7}
\]

diagonalize this involution:

\[
\mathscr F\ell_n=(-1)^n\ell_n.
\tag{8}
\]

For example, the Laguerre generating function gives

\[
\sum_{n\ge0}e^{-\pi v^2}\ell_n(v^2)t^n
=(1-t)^{-1/2}
\exp\!\left[-\pi v^2\frac{1+t}{1-t}\right].
\tag{9}
\]

The Fourier transform of the right side replaces \(t\) by \(-t\), proving (8) by coefficient comparison.

## Rotated product

Rotate by \(45^\circ\):

\[
r=\frac{x+y}{\sqrt2},\qquad
t=\frac{x-y}{\sqrt2}.
\tag{10}
\]

Here \(t\) is a momentum coordinate, unrelated to the generating variable in (9). Define

\[
\begin{aligned}
f_P(x,y)
={}&e^{-\pi(r^2+t^2)}
\bigl[Q(r^2)Q(t^2)-P(r^2)P(t^2)\bigr].
\end{aligned}
\tag{11}
\]

Orthogonal changes of coordinates commute with (3), and the one-dimensional Fourier involution interchanges \(P\) and \(Q\). Therefore

\[
\widehat f_P=-f_P.
\tag{12}
\]

The function is separately even in \(x,y\) and symmetric under their exchange. For instance, changing \(x\) to \(-x\) sends \((r,t)\) to \((-t,-r)\), leaving (11) unchanged.

The rotation gives \(rt=J\) and \(r^2+t^2=2E\). Thus the unordered pair \(\{r^2,t^2\}\) is

\[
z_\pm=E\pm\sqrt{E^2-J^2},\qquad
z_++z_-=2E,\qquad z_+z_-=J^2.
\tag{13}
\]

Consequently,

\[
f_P(x,y)=e^{-2\pi E}H_P(E,J),
\qquad
H_P(E,J)=Q(z_+)Q(z_-)-P(z_+)P(z_-).
\tag{14}
\]

The expression is a symmetric polynomial in \(z_\pm\), hence a real polynomial in \(E,J^2\). Formula (14) extends as a polynomial identity to imaginary momenta, including the vacuum. It does not define a Fourier integral over an imaginary spectral contour.

For a proposed gap \(g>a\), put \(G=g-a>0\). The complete primary sign domain is

\[
E\ge G,\qquad J\in\mathbb Z,\qquad |J|<E+a.
\tag{15}
\]

It has two parts:

* If \(E\ge|J|\), then \(z_\pm\ge0\), with \(z_+z_-=J^2\). The product is the square of an integer, rather than an arbitrary positive real number.
* If \(E<|J|<E+a\), then \(z_-\) and \(z_+\) are conjugate. Writing \(z=E+i\sqrt{J^2-E^2}\),

\[
|z|=|J|\in\mathbb Z,\qquad
\operatorname{Re}z\ge G,\qquad
0<|z|-\operatorname{Re}z<a,
\tag{16}
\]

and the action becomes

\[
H_P(E,J)=|Q(z)|^2-|P(z)|^2.
\tag{17}
\]

Only these portions of circles of integer radius are required in the mixed sector. Requiring the inequality on a two-dimensional complex region would strengthen the problem and must not be substituted in a no-go argument without notice. The assumption that \(P\) has real coefficients is used in (17).

## Exact modular action

The [rotating route](rotating-route.md) proves from all-temperature convergence and physical modular \(S\) that the character series has a holomorphic extension to two independent upper-half-plane variables, satisfying simultaneous \(S\). Its reduced primary block at positive temperatures \(y_L,y_R\) is

\[
K_{y_L,y_R}(x,y)
=(y_Ly_R)^{1/4}
e^{-\pi y_Lx^2-\pi y_Ry^2}.
\tag{18}
\]

Let \(b=(y_L-1)/(y_L+1)\). The one-variable generating identity can be written

\[
\sum_{n\ge0}e^{-\pi x^2}\ell_n(x^2)b^n
=(1-b^2)^{-1/4}\,y_L^{1/4}e^{-\pi y_Lx^2},
\qquad y_L=\frac{1+b}{1-b}.
\tag{19}
\]

The multiplier is even in \(b\), and \(S\) sends \(b\) to \(-b\). Use an independent variable for the right factor. Every coefficient of odd total degree is therefore an exact finite \(S\)-odd derivative functional on the full reduced partition function.

Products \(e^{-\pi(x^2+y^2)}\ell_p(x^2)\ell_q(y^2)\) form a basis of Gaussian polynomials separately even in \(x,y\). Their Fourier eigenvalue is \((-1)^{p+q}\). Thus any finite Gaussian polynomial with Fourier eigenvalue \(-1\), including (11), is a finite linear combination of the exact odd coefficients of (19).

This proves the exact modular sum rule for (14). It does not require the raw primary counting measure to be tempered. At fixed \(c\) and finite polynomial degree, (14) is bounded on the physical domain by a polynomial in \(\Delta\) times \(e^{-2\pi\Delta}\), with a \(c\)-dependent constant. The defining all-temperature convergence absorbs that polynomial and justifies every finite derivative and sum interchange.

The vacuum null factors give the four virtual rows

\[
(\Delta,J)=(0,0),(1,1),(1,-1),(2,0),
\qquad \text{coefficients }1,-1,-1,1.
\tag{20}
\]

With \(q_0=e^{-2\pi}\), the exact vacuum action is

\[
\boxed{
\Lambda_P^{\mathrm{vac}}
=e^{2\pi a}
\bigl[
H_P(-a,0)-2q_0H_P(1-a,1)+q_0^2H_P(2-a,0)
\bigr].
}
\tag{21}
\]

For example, the first row evaluates the unordered arguments \(\{0,-2a\}\); the middle row uses \(\{1-a+\sqrt{a(a-2)},1-a-\sqrt{a(a-2)}\}\); and the last uses \(\{0,4-2a\}\). The polynomial formula remains valid when the middle arguments are conjugate.

For every spectrum in \(\mathcal T_c\),

\[
\Lambda_P^{\mathrm{vac}}
+\sum_\alpha d_\alpha e^{-2\pi E_\alpha}
H_P(E_\alpha,J_\alpha)=0.
\tag{22}
\]

The same holds for finite real linear combinations of the kernels. A certificate at gap \(g\) would have strictly positive vacuum action and nonnegative primary action throughout (15). Parity symmetry of the original spectrum is not needed: the constructed action is even in \(J\), and (22) follows by applying the functional to the original spectrum or its auxiliary parity average.

## Product decomposition and finite span

Put

\[
A=\frac{P+Q}{2},\qquad B=\frac{P-Q}{2}.
\tag{23}
\]

Then \(A\) lies in the even-index Laguerre span and \(B\) in the odd-index span. Conversely, every such real pair gives a kernel by taking \(P=A+B\), \(Q=A-B\). The action is

\[
H_P(E,J)
=-2\bigl[A(z_+)B(z_-)+B(z_+)A(z_-)\bigr].
\tag{24}
\]

On the discrete mixed circles it reduces to

\[
H_P(E,J)=-4\operatorname{Re}\bigl(A(z)\overline{B(z)}\bigr).
\tag{25}
\]

**Proposition 1.** Finite real linear combinations of the products (11) span every separately-even, exchange-symmetric, finite Gaussian polynomial with Fourier eigenvalue \(-1\). Equivalently, they span the finite \(S\)-derivative kernel space after parity averaging.

**Proof.** The group generated by separate coordinate reflections and exchange is preserved by the rotation (10). In fact, reflection of \(r\) negates and exchanges \(x,y\), reflection of \(t\) exchanges \(x,y\), and exchange of \(r,t\) reflects \(y\). Thus a polynomial with the stated symmetries has them in either coordinate system.

Expand in the rotated Laguerre basis \(e^{-\pi(r^2+t^2)}\ell_p(r^2)\ell_q(t^2)\). Exchange symmetry makes the coefficient matrix symmetric; eigenvalue \(-1\) permits only entries with \(p+q\) odd. These are precisely the symmetric cross terms between even and odd indices. Every finite real matrix of such cross coefficients is a sum of rank-one matrices. Each symmetric rank-one cross term has the form (24), for suitable \(A,B\). Equations (18)–(19) identify this space with the finite \(S\)-odd derivatives. \(\square\)

The proposition is a statement about a finite linear span. It neither makes one product complete nor proves completeness for an arbitrary infinite analytic-functional topology. The coefficients in the linear combination can be signed. No positivity claim about the individual products follows from positivity of their sum.

## Arbitrary-degree tail constraint

**Proposition 2.** Suppose a nonzero single-product kernel (24) is nonnegative for every primary in (15), for some fixed \(a>0\) and finite \(G>0\). Then

\[
\deg B>\deg A.
\tag{26}
\]

Moreover, \(A\) has one sign on \([0,\infty)\). After replacing both \(A,B\) by their negatives if necessary, one can take

\[
A(r)\ge0\quad(r\ge0),\qquad
\operatorname{lead}(B)<0.
\tag{27}
\]

In particular, every even-degree single polynomial \(P\) gives either a zero kernel or one that fails global primary positivity, irrespective of its proposed gap.

**Proof.** The nonzero polynomials \(A,B\) have degrees of opposite parity, so they cannot have equal degree. Fix any \(r>0\), take actual integer spins \(J=N\), and set

\[
z_-=r,\qquad z_+=N^2/r,\qquad
E_N=\frac12(r+N^2/r).
\tag{28}
\]

These are allowed primaries for all sufficiently large integers \(N\): \(E_N\ge G\) and \(N<E_N+a\).

If \(\deg A>\deg B\), divide (24) along (28) by \(z_+^{\deg A}\) and let \(N\to\infty\). Positivity forces

\[
-\operatorname{lead}(A) B(r)\ge0
\qquad(r>0).
\tag{29}
\]

Hence \(e^{-\pi v^2}B(v^2)\) has one sign on the real line. But its Fourier eigenvalue is \(-1\), giving

\[
\int_{\mathbb R}e^{-\pi v^2}B(v^2)\,dv=-B(0).
\tag{30}
\]

A continuous nonzero function of one sign cannot satisfy this equality: the integral has that sign strictly, while the right side has the opposite weak sign. This contradiction proves (26).

When \(\deg B>\deg A\), the same limit instead gives \(-\operatorname{lead}(B)A(r)\ge0\) for every \(r>0\). Continuity and simultaneous sign reversal yield (27). If \(P\) has even degree, its highest Laguerre term belongs to \(A\), so (26) excludes it. \(\square\)

The proof uses only actual integer spins. It imposes neither continuum spin positivity nor an additional chiral-weight gap. It concerns one product; cancellation between several products can remove the offending leading term.

The surviving positive \(A\) has a useful continuation property:

\[
e^{\pi s}A(-s)
=\int_{\mathbb R}e^{-\pi v^2}A(v^2)e^{2\pi\sqrt s\,v}\,dv>0
\qquad(s\ge0).
\tag{31}
\]

This follows by extending its self-Fourier Gaussian identity to the imaginary argument \(i\sqrt s\). Gaussian decay justifies the integral for every finite \(s\). Thus \(A(-s)>0\), including \(A(0)>0\). For the Fourier-odd partner,

\[
\frac{B(-s)}{A(-s)}
=-
\frac{\displaystyle\int_{\mathbb R}e^{-\pi v^2}B(v^2)e^{2\pi\sqrt s\,v}\,dv}
{\displaystyle\int_{\mathbb R}e^{-\pi v^2}A(v^2)e^{2\pi\sqrt s\,v}\,dv}.
\tag{32}
\]

This exact identity relates imaginary-momentum vacuum values to a real positive weighted average. No near-\(C\) obstruction or successful sign construction has yet been deduced from it.

## Coefficient and affine restriction

If \(P(z)=p_nz^n+p_{n-1}z^{n-1}+\cdots\) has degree \(n\ge1\), equation (5) gives

\[
q_n=(-1)^np_n,\qquad
q_{n-1}=(-1)^{n-1}
\left[p_{n-1}+\frac{n(n-\frac12)}{\pi}p_n\right].
\tag{33}
\]

The homogeneous component of total degree \(2n-1\) of \(H_P\), in \(E,J\), is therefore

\[
-2E\,p_n
\left[2p_{n-1}+\frac{n(n-\frac12)}{\pi}p_n\right]
J^{2n-2}.
\tag{34}
\]

For example, taking \(J=N\) and \(E=N/\theta\) with any fixed \(0<\theta<1\) uses allowed integer spins at large \(N\). Global primary positivity requires

\[
p_n\left[2p_{n-1}+\frac{n(n-\frac12)}{\pi}p_n\right]\le0.
\tag{35}
\]

If this coefficient vanishes, lower-degree terms must be examined. The condition does not exclude a general polynomial because \(p_{n-1}\) is adjustable. The monomial \(P=z^n\) has the wrong sign in (34) for the displayed orientation.

Neither orientation of an affine quotient produces a certificate:

* If \(A/B\) is nonconstant affine, then \(\deg A=\deg B+1\), directly contradicting Proposition 2.
* Suppose \(B/A=\lambda z+\mu\), with \(\lambda\ne0\). The recurrence

\[
z\ell_n(z)=
\frac{-(n+1)\ell_{n+1}(z)
+(2n+\frac12)\ell_n(z)
-(n-\frac12)\ell_{n-1}(z)}
{2\pi}
\tag{36}
\]

shows that the even-index component of \((\lambda z+\mu)A\) can vanish only when \(A\) consists of one even Laguerre mode \(\ell_n\), with \(\mu=-\lambda(2n+\frac12)/(2\pi)\). The required one-sign property in Proposition 2 excludes every \(n>0\): each such Laguerre mode is orthogonal to the constant for the positive weight \(z^{-1/2}e^{-2\pi z}\) on \((0,\infty)\), so it changes sign. Thus \(A=A_0\) is constant and

\[
H_P(E,J)=2\lambda A_0^2(\tau_0-2E).
\tag{37}
\]

Primary positivity forces \(\lambda\le0\). Its vacuum action is

\[
2\lambda A_0^2e^{2\pi a}
\left[(1-q_0)^2(\tau_0+2a)+4q_0(1-q_0)\right]\le0.
\tag{38}
\]

It cannot strictly separate the vacuum. A nonzero constant quotient is incompatible with opposite Fourier parities.

These observations also exclude all single products with \(\deg P\le2\): even degree is covered by Proposition 2, and degree one reduces to (37). They do not exclude general rational quotients or odd degree at least three.

## Source and remaining target

The source mechanism is [Afkhami-Jeddi–Cohn–Hartman–Tajdini, arXiv:2006.04839v2, 3 February 2021](https://arxiv.org/html/2006.04839v2), §2.2 equations (2.15)–(2.16) and §3.2 equations (3.4)–(3.7). The version was current on 11 September 2026. The paper's \(c=1\) spinning functional starts with the self-convolution of a symmetric set and takes its Fourier transform minus itself. A \(45^\circ\) rotation makes the square example a product of one-dimensional triangle functions; its Fourier partner is a squared sinc function.

That published geometric construction concerns \(U(1)^c\) characters. Its compactly supported factor has no entire continuation to the imaginary Virasoro vacuum momenta, and ordinary Schwartz control alone does not supply the required absolute pairing with the Cardy-growing Virasoro primary measure. Equations (4)–(22) are the Gaussian polynomial adaptation proved here, rather than an application of the source's free-boson gap bound. The adaptation uses exact finite derivatives to settle convergence and analyticity directly.

For a fixed violating margin, the required domain is

\[
E\ge G=g-a\ge\epsilon c+\frac1{12},
\qquad J\in\mathbb Z,\qquad |J|<E+a.
\tag{39}
\]

A concrete next target is a real pair \(A_c,B_c\) in the opposite Laguerre parity spaces, or a finite signed sum of such pairs, with (24) nonnegative on (39) and (21) strictly positive. In the mixed sector this is the discrete-circle condition (25); in the real sector it is the paired condition (24) with \(z_+z_-=J^2\). The vacuum is tested by the exact four rows, not merely by the leading row at \((-a,0)\).

For a single product, Proposition 2 narrows the search to an odd highest degree and a one-signed Fourier-even factor. For signed sums, Proposition 1 gives a linear search equivalent to the finite parity-symmetric \(S\)-derivative problem. Neither statement provides a derivative-order bound, an asymptotic certificate, or an arbitrary-functional completeness theorem.

## Verification record

* The Gaussian Fourier normalization, rotated-coordinate identity, complex mixed sector, exact vacuum row, and finite-derivative realization were independently reconstructed.
* An independent checker verified the finite linear-span statement and its limitation to signed sums, preserving the distinction from a single product.
* The arbitrary-degree tail argument and both affine quotient exclusions were independently checked using actual integer spins.
* The top-coefficient normalization in (33)–(35) was separately derived by the lead and checked here.
* Exact rational checks in the scaled variable \(2\pi z\) verified the monomial Fourier involution and Laguerre eigenvalue through degree 16.
* Whole-file mathematical and source review passed. The final wording specifies \(n\ge1\) in the coefficient formula and allows its degree-\(2n-1\) component to vanish.
* Status: the note is accepted within its stated hypotheses and frozen after review. No global positivity certificate, numerical infeasibility theorem, or conclusion about Conjecture C is claimed.
