# Positive comparison for a coalescing quadratic packet

Date: 12 September 2026.

This note proves an obstruction for a fixed finite collection of quadratic packets whose rapidities approach a common value at separation of order $a^{-1/2}$, where $a=(c-1)/12$. Each magnitude carries one fixed positive odd Laguerre seed. Every real quadratic coefficient may depend arbitrarily on $a$.

A common positive combination of physical integer-spin labels matches the complete vacuum's mass and first iterate exactly, while retaining a strict second-iterate deficit. This excludes a positive vacuum action when the combined kernel is nonnegative above a gap $g\leq(2-\delta)a$. Exact matching removes dependence on coefficient sizes.

The result extends [the separated-rapidity obstruction](overlapping-packet-route.md) to the fixed-offset scaling below. It does not construct a modular spectrum, establish a new torus gap bound, or resolve Conjecture C. The seed degrees in this note are fixed; the growing-degree estimates of [the single-packet argument](even-packet-route.md) are not silently imported into this limit.

## Family and theorem

Set

$$
a=\frac{c-1}{12},\qquad E=\Delta-a,\qquad
x^2=E+J,\qquad y^2=E-J.
\tag{1}
$$

Fix $r\geq1$, fixed positive odd integers $n_1,\ldots,n_r$, a fixed $U\geq0$, and distinct fixed real offsets $v_1,\ldots,v_r$. Define

$$
u_i(a)=U+\frac{v_i}{\sqrt a}.
\tag{2}
$$

For $U>0$, the offsets may have either sign, and the $u_i$ are distinct positive magnitudes eventually. For $U=0$, require $0\leq v_1<\cdots<v_r$, so that they specify distinct nonnegative magnitudes.

For $q=e^{-u}$ define

$$
\begin{aligned}
F_{n,u}(x,y)&=-e^{-t_u}L_n(2t_u),\\
t_u&=\pi(qx^2+q^{-1}y^2)
=2\pi(E\cosh u-J\sinh u),\\
K_i&=\frac{F_{n_i,u_i}+F_{n_i,-u_i}}2.
\end{aligned}
\tag{3}
$$

Here $L_n$ is the ordinary Laguerre polynomial. With Fourier convention $e^{-2\pi i(x\xi+y\eta)}$, the radial Laguerre function has eigenvalue $(-1)^n$, and Fourier transform exchanges reciprocal squeezes. Thus $K_i$ is Fourier-odd. Its evenness in spin is a property of the functional and assumes no parity symmetry of the spectrum.

Use the exact operator

$$
\mathscr L
=\frac12\left[
x^2y^2+\frac{\partial_x^2\partial_y^2}{16\pi^4}
+a(x^2+y^2)-\frac a{4\pi^2}(\partial_x^2+\partial_y^2)
+2a^2
\right].
\tag{4}
$$

It commutes with Fourier transform and acts on Fourier-odd kernels as the odd projection of multiplication by $\Delta^2-J^2$. Indeed that multiplier is $x^2y^2+a(x^2+y^2)+a^2$, and (4) averages it with its Fourier conjugate. Even entire dependence on $x,y$ defines all evaluations below, including imaginary squared-momentum representatives of vacuum rows.

Retain the full vacuum action

$$
\mathcal V(H)
=H(-a,0)-H(1-a,1)-H(1-a,-1)+H(2-a,0).
\tag{5}
$$

Consider

$$
\mathcal K=\sum_{i=1}^r
(\gamma_i\mathscr L^2+\alpha_i\mathscr L+\beta_i)K_i,
\qquad \gamma_i,\alpha_i,\beta_i\in\mathbb R.
\tag{6}
$$

**Theorem.** For the fixed data above and every $\delta>0$, there is $a_0$ such that for every $a\geq a_0$, every coefficient choice in (6), and every $g\leq(2-\delta)a$, the two conditions

$$
\mathcal V(\mathcal K)>0
\tag{7}
$$

and

$$
\mathcal K(E,J)\geq0
\quad\text{for every}\quad
J\in\mathbb Z,\quad E+a>|J|,\quad E+a\geq g
\tag{8}
$$

cannot both hold.

The constants $r,n_i,U,v_i$ are fixed before taking $a$ large. The coefficients may depend arbitrarily on $a$. At each fixed $a$, all functionals are finite polynomials times finite sums of positive-temperature exponentials, so their actions on the usual convergent torus spectrum are ordinarily convergent.

## Exact comparison to construct

Put

$$
V_{i,m}=\mathcal V(\mathscr L^mK_i),\quad
W_i=-V_{i,0},\quad
R_i^{\rm v}=\frac{V_{i,1}}{V_{i,0}},\quad
S_i^{\rm v}=\frac{V_{i,2}}{V_{i,0}}-(R_i^{\rm v})^2.
\tag{9}
$$

We shall prove $W_i>0$ and construct finitely many allowed labels $z_\ell$ and positive real weights $\nu_\ell$, common to all packets, with

$$
\begin{aligned}
\sum_\ell\nu_\ell K_i(z_\ell)&=-V_{i,0},\\
\sum_\ell\nu_\ell(\mathscr LK_i)(z_\ell)&=-V_{i,1},\\
\sum_\ell\nu_\ell(\mathscr L^2K_i)(z_\ell)&<-V_{i,2}.
\end{aligned}
\tag{10}
$$

The first two identities will be exact at finite $a$. These weights combine primary sign tests; they are not asserted to be integer spectral multiplicities.

## Fixed-degree local estimate

Write $p=x^2/a$ and $s=y^2/a$. The exact conjugate of (4) by $e^{-\pi a(qp+q^{-1}s)}$ has the form

$$
\widetilde{\mathscr L}
=a^2\ell_q+a(D_q+b_q)+B_2+a^{-1}B_3+a^{-2}B_4,
\tag{11}
$$

where $B_j$ has differential order at most $j$, and

$$
\begin{aligned}
\ell_q(p,s)&=ps+\frac{1-q^2}{2}p+\frac{1-q^{-2}}2s+1,\\
D_q&=\frac1\pi\left[
p(q-q^{-1}s)\partial_p+s(q^{-1}-qp)\partial_s
\right],\\
b_q&=\frac{q(1-p)+q^{-1}(1-s)}{4\pi}.
\end{aligned}
\tag{12}
$$

The coefficients of all $B_j$ and their required derivatives are bounded on compact $(p,s,q)$ sets. To verify the expansion, one exact factor is

$$
e^{\pi a(qp+q^{-1}s)}
\frac{\partial_x^2}{4\pi^2}
e^{-\pi a(qp+q^{-1}s)}
=aq^2p-\frac q{2\pi}
-\frac{2q}{\pi}p\partial_p
+\frac1{2\pi^2a}\partial_p
+\frac p{\pi^2a}\partial_p^2.
\tag{13}
$$

Use its reciprocal $y$ counterpart and multiply in (4). Terms of orders $a^2$ and $a$ give (12); the remaining terms have the differential orders in (11).

For fixed odd $n$, the amplitude

$$
\phi_{n,q,a}
=-a^{-n}L_n\bigl(2\pi a(qp+q^{-1}s)\bigr)
=\frac{(2\pi)^n}{n!}(qp+q^{-1}s)^n+O(a^{-1})
\tag{14}
$$

has this expansion with all fixed-order derivatives on compact sets. Wherever $qp+q^{-1}s$ stays away from zero, its limit is nonzero, and all required amplitude quotients and derivatives stay bounded. The vacuum and primary neighborhoods below have this property.

For a branch, set

$$
R_q=\frac{\mathscr LF_{n,u}}{F_{n,u}},\qquad
S_q=\frac{\mathscr L^2F_{n,u}}{F_{n,u}}-R_q^2.
\tag{15}
$$

It follows that

$$
R_q=a^2\ell_q+O(a),\qquad
\partial^\kappa(R_q-a^2\ell_q)=O_\kappa(a),\qquad
S_q=a^3D_q\ell_q+O(a^2).
\tag{16}
$$

For the last assertion, use the exact identity

$$
S_q=\frac{[\widetilde{\mathscr L},R_q]\phi_{n,q,a}}
{\phi_{n,q,a}}.
\tag{17}
$$

The $a^2$ multiplication term commutes with $R_q$. The first-order part contributes $aD_qR_q=a^3D_q\ell_q+O(a^2)$. Every remaining differential commutator is $O(a^2)$ because the amplitude derivatives are bounded. This uses no positivity assumption about $S_q$.

All estimates are uniform for the fixed finite seed set and the compact coordinate and rapidity sets under discussion.

## Complete vacuum estimate

Define

$$
D(u)=(1-e^{-2\pi e^{-u}})(1-e^{-2\pi e^u})>0,\qquad
\lambda(u)=1+\cosh(2u).
\tag{18}
$$

The four vacuum rows in $(p,s)$ coordinates are

$$
(-1,-1),\quad(-1+2/a,-1),\quad
(-1,-1+2/a),\quad(-1+2/a,-1+2/a).
\tag{19}
$$

At the first row the Gaussian is $e^{2\pi a\cosh u}$ and

$$
-L_n(-4\pi a\cosh u)
=-\frac{(4\pi a\cosh u)^n}{n!}[1+O(a^{-1})].
\tag{20}
$$

The other rows multiply the Gaussian by $e^{-2\pi e^{-u}}$, $e^{-2\pi e^u}$, and their product. Their amplitude ratios are $1+O(a^{-1})$. The complete null subtraction yields

$$
W_i=
\frac{(4\pi a\cosh u_i)^{n_i}}{n_i!}
e^{2\pi a\cosh u_i}[D(u_i)+O(a^{-1})]>0.
\tag{21}
$$

There is no factor $1/2$ here: reciprocal branches have exactly equal complete vacuum actions, including all iterates, because coordinate exchange commutes with $\mathscr L$ and swaps the two middle null rows.

Direct evaluation of (12) gives

$$
\ell_q(-1,-1)=\lambda(u),\qquad
(D_q\ell_q)(-1,-1)=\frac{4\cosh^3u}{\pi}.
\tag{22}
$$

Normalize the four signed branch contributions by their complete sum. Their weights sum to one and have bounded total variation by (18)–(21). Every row has first ratio $a^2\lambda(u)+O(a)$, their first-ratio spread is $O(a)$, and each intrinsic variance is $4a^3\cosh^3u/\pi+O(a^2)$ by (16). The exact algebraic variance identity for this signed combination adds only $O(a^2)$ from its first-ratio spread. Hence

$$
R_i^{\rm v}=a^2\lambda(u_i)+O(a),\qquad
S_i^{\rm v}=\frac{4\cosh^3u_i}{\pi}a^3+O(a^2).
\tag{23}
$$

This retains all four null terms and does not interpret their signed weights as a positive measure.

## Local coordinate and exact normalization

Put

$$
H=\cosh U,\quad S=\sinh U,\quad
C=\cosh(2U),\quad T=\sinh(2U),
\tag{24}
$$

and write

$$
E=aC+\sqrt a\,X,\qquad J=aT+\sqrt a\,Y.
\tag{25}
$$

For $U>0$, also use

$$
Z=HY-SX,\qquad W=HX-SY,\qquad
X=HW+SZ,\quad Y=SW+HZ.
\tag{26}
$$

The coordinate $W$ is distinct from the packet mass $W_i$. Define the strictly positive common label amplitude by the exact formula

$$
A_a(E,J)=
\begin{cases}
\displaystyle
\frac{\exp[-4\pi aH-2\pi\sqrt a\,W]}{2D(U)},&U>0,\\[6pt]
\displaystyle
\frac{\exp[-4\pi a-2\pi\sqrt a\,X]}{D(0)},&U=0.
\end{cases}
\tag{27}
$$

Always compute these coordinates from the actual label $(E,J)$, including after integer rounding.

Define exact finite-$a$ rows using the complete vacuum quantities (9):

$$
\begin{aligned}
f_{i,a}&=\frac{K_i}{W_iA_a},\\
g_{i,a}&=\frac{\mathscr LK_i-R_i^{\rm v}K_i}
{a^{3/2}W_iA_a},\\
h_{i,a}&=\frac{\mathscr L^2K_i-2R_i^{\rm v}\mathscr LK_i
+(R_i^{\rm v})^2K_i}{a^3W_iA_a}.
\end{aligned}
\tag{28}
$$

It suffices to find positive $w_\ell$ satisfying

$$
\sum_\ell w_\ell f_{i,a}(z_\ell)=1,\qquad
\sum_\ell w_\ell g_{i,a}(z_\ell)=0,\qquad
\sum_\ell w_\ell h_{i,a}(z_\ell)<\frac{S_i^{\rm v}}{a^3}.
\tag{29}
$$

Then $\nu_\ell=w_\ell/A_a(z_\ell)$ gives (10) exactly.

## Positive-rapidity limit

Assume $U>0$. On a compact $(X,Y)$ set, the branch with $t_i=2\pi(E\cosh u_i-J\sinh u_i)$ dominates its reciprocal. Their Gaussian ratio is

$$
e^{-4\pi J\sinh u_i}
=\exp[-8\pi aHS^2+O(\sqrt a)].
\tag{30}
$$

Fixed polynomial degrees and finitely many iterates preserve this exponential suppression.

Taylor expansion gives

$$
\begin{aligned}
&E\cosh u_i-J\sinh u_i+a\cosh u_i\\
&\qquad=2aH+\sqrt a\,W+Hv_i^2-v_iZ+O(a^{-1/2}).
\end{aligned}
\tag{31}
$$

The dominant primary-to-vacuum polynomial amplitude ratio is $1+O(a^{-1/2})$, since

$$
\frac{E\cosh u_i-J\sinh u_i}{a\cosh u_i}
=1+O(a^{-1/2})
\tag{32}
$$

and the degrees are fixed. Also $D(u_i)=D(U)+O(a^{-1/2})$. The factor $1/2$ for the single surviving primary branch is included in (27). Thus

$$
f_{i,a}=f_i+O(a^{-1/2}),\qquad
f_i(Z,W)=e^{2\pi v_iZ-2\pi Hv_i^2}.
\tag{33}
$$

In variables $e=E/a$ and $j=J/a$, the symbol is

$$
\ell_u(e,j)=e^2-j^2+(1-\cosh2u)e+\sinh2u\,j+1.
\tag{34}
$$

At $(e,j,u)=(C,T,U)$,

$$
\ell_u=\lambda(U),\quad
\partial_e\ell_u=1+C=2H^2,\quad
\partial_j\ell_u=-T=-2HS,\quad
\partial_u\ell_u=0.
\tag{35}
$$

Because $\lambda'(U)=2T$, (16), (23), and (35) imply

$$
\frac{(\mathscr LK_i)/K_i-R_i^{\rm v}}{a^{3/2}}
=2H(W-2Sv_i)+O(a^{-1/2}).
\tag{36}
$$

At $(p,s,q)=(e^{2U},e^{-2U},e^{-U})$, the vector field $D_q$ vanishes. At displaced compact nodes it is $O(a^{-1/2})$, so the dominant branch has intrinsic variance $O(a^{5/2})$ by (16). The reciprocal branch changes the symmetrized variance only by an exponentially small factor times a fixed power of $a$. Therefore, with

$$
R_i=\frac{\mathscr LK_i}{K_i},\qquad
S_i=\frac{\mathscr L^2K_i}{K_i}-R_i^2,
\tag{37}
$$

one has $S_i/a^3=O(a^{-1/2})$. The exact identity

$$
h_{i,a}
=f_{i,a}\left[
\left(\frac{R_i-R_i^{\rm v}}{a^{3/2}}\right)^2+
\frac{S_i}{a^3}
\right]
\tag{38}
$$

then gives, uniformly on compact scaled sets,

$$
g_{i,a}=g_i+O(a^{-1/2}),\qquad
h_{i,a}=h_i+O(a^{-1/2}),
\tag{39}
$$

where

$$
g_i=2H(W-2Sv_i)f_i,\qquad
h_i=4H^2(W-2Sv_i)^2f_i=\frac{g_i^2}{f_i}.
\tag{40}
$$

The finite-$a$ row $h_{i,a}$ is not replaced by $g_{i,a}^2/f_{i,a}$; the intrinsic variance in (38) is retained before taking the limit.

## Positive-rapidity Gaussian comparison

Choose a fixed

$$
0<\tau^2<\frac1{\pi H}.
\tag{41}
$$

Let $Z$ and $\xi$ be independent centered Gaussians with variances $H/\pi$ and $\tau^2$, and set

$$
W=\frac SH Z+\xi.
\tag{42}
$$

The resulting Gaussian measure $\mu$ has positive density everywhere on the $(Z,W)$ plane. Exponential tilting gives

$$
\int f_i\,d\mu
=e^{-2\pi Hv_i^2}
\exp\left[\frac{(2\pi v_i)^2}{2}\frac H\pi\right]=1.
\tag{43}
$$

Under this normalized tilt,

$$
\mathbb E_i Z=2Hv_i,\quad
\mathbb E_i W=2Sv_i,\quad
\operatorname{Var}_iW=\frac{S^2}{\pi H}+\tau^2.
\tag{44}
$$

Consequently

$$
\int g_i\,d\mu=0,\qquad
\int h_i\,d\mu=m:=\frac{4HS^2}{\pi}+4H^2\tau^2.
\tag{45}
$$

The vacuum limit has

$$
B=\frac{4H^3}{\pi},\qquad
B-m=4H^2\left(\frac1{\pi H}-\tau^2\right)>0.
\tag{46}
$$

All $f_i,g_i,h_i$ are absolutely integrable. The positive noise variance provides full-dimensional support for exact moment correction.

## Zero-rapidity limit and comparison

Let $U=0$. Then $E=a+\sqrt aX$, $J=\sqrt aY$, $u_i=v_i/\sqrt a$, and both reciprocal branches survive. Their exponent expansions are

$$
E\cosh u_i\mp J\sinh u_i+a\cosh u_i
=2a+\sqrt aX+v_i^2\mp v_iY+O(a^{-1/2}).
\tag{47}
$$

The symmetrized sum, with the second normalization in (27), gives

$$
f_{i,a}=f_i+O(a^{-1/2}),\qquad
f_i(X,Y)=e^{-2\pi v_i^2}\cosh(2\pi v_iY).
\tag{48}
$$

There is no extra factor $1/2$ in that common amplitude: the two surviving branches together give the hyperbolic cosine.

Expand (34) at $(e,j,u)=(1,0,0)$. By (16) and (23), both branches have

$$
\frac{R_i-R_i^{\rm v}}{a^{3/2}}
=2X+O(a^{-1/2}).
\tag{49}
$$

Each branch has $D_q\ell_q=O(a^{-1/2})$ near $(p,s,q)=(1,1,1)$. Their first ratios differ by only $O(a)$: the difference of their symbols is $2\sinh(2u_i)j=O(a^{-1})$, and each remainder in (16) is $O(a)$. Both branch kernels are positive here for large $a$. The exact mixture variance is their positive average intrinsic variance plus the first-ratio variance, the latter being $O(a^2)$. Thus the symmetrized $S_i/a^3$ is $O(a^{-1/2})$ as well.

It follows that

$$
g_{i,a}=g_i+O(a^{-1/2}),\qquad
h_{i,a}=h_i+O(a^{-1/2}),\qquad
g_i=2Xf_i,\qquad h_i=4X^2f_i.
\tag{50}
$$

Take independent centered Gaussians with

$$
\operatorname{Var}Y=\frac1\pi,\qquad
\operatorname{Var}X=\tau^2,\qquad 0<\tau^2<\frac1\pi.
\tag{51}
$$

Then

$$
\int f_i\,d\mu=1,\qquad
\int g_i\,d\mu=0,\qquad
\int h_i\,d\mu=4\tau^2<\frac4\pi=B.
\tag{52}
$$

The measure has positive density everywhere. If nonnegative-spin nodes are preferred, folding $Y$ to $|Y|$ preserves these moments because the functions are even in $Y$. The construction below also works on open rectangles with $Y>0$. This restriction is not needed for the theorem.

## Positive finite moment lemma

**Lemma.** Let $\mu$ be a finite positive measure with positive density everywhere on $\mathbb R^2$. Let the components of $F=(F_1,\ldots,F_d)$ and the functions $h_1,\ldots,h_r$ be continuous and absolutely $\mu$-integrable. Suppose the components of $F$ are linearly independent as functions, and

$$
\int F\,d\mu=b,\qquad
\int h_i\,d\mu<B_i\quad(1\leq i\leq r).
\tag{53}
$$

There is a finite positive measure

$$
\nu_*=\sum_{\ell=1}^M w_\ell\delta_{q_\ell}
\tag{54}
$$

matching $F$ exactly and preserving every strict $h_i$ inequality. It can be chosen with $d$ reserve atoms whose evaluation columns are independent and whose weights are at least a fixed $\varepsilon>0$. One may take $M\leq2d+r+1$.

**Proof.** The vectors $F(q)$ span $\mathbb R^d$, since otherwise a nonzero linear functional annihilating their span would give a relation among the components. Choose distinct reserve points $q_1,\ldots,q_d$ with an invertible evaluation matrix. By continuity, choose small disjoint bounded neighborhoods $B_j$ so that

$$
A=\left[\int_{B_j}F\,d\mu\right]_{j=1}^d
\tag{55}
$$

is invertible. Indeed each column divided by $\mu(B_j)>0$ approaches $F(q_j)$ as the neighborhood shrinks.

Take compact sets $K_R$ increasing to $\mathbb R^2$ and containing these neighborhoods. Define

$$
\begin{aligned}
c&=A^{-1}\left[
\int_{K_R^c}F\,d\mu-\varepsilon\sum_{j=1}^dF(q_j)
\right],\\
\rho&=\mathbf1_{K_R}\mu+\sum_{j=1}^dc_j\mathbf1_{B_j}\mu.
\end{aligned}
\tag{56}
$$

First choose $\varepsilon>0$ sufficiently small, then choose $R$ sufficiently large. Absolute integrability makes the tail moments small, so $\|c\|_\infty<1/2$. Thus $\rho$ is positive with compact support; on every correction neighborhood its density is at least half the original density. The measure

$$
\rho+\varepsilon\sum_{j=1}^d\delta_{q_j}
\tag{57}
$$

has $F$ moment exactly $b$. Its $h_i$ moment differs from the original one by

$$
-\int_{K_R^c}h_i\,d\mu+
\sum_jc_j\int_{B_j}h_i\,d\mu+
\varepsilon\sum_jh_i(q_j).
\tag{58}
$$

These differences can be made smaller than half the minimum strict slack in (53), with the same order of choices.

Apply compact finite-dimensional convexity to $\rho$ for the $d+r$ functions $(F,h)$. Its moment vector divided by $\rho(\mathbb R^2)>0$ lies in the convex hull of the compact image of $K_R$. A convex combination in $\mathbb R^{d+r}$ reduces to at most $d+r+1$ points by eliminating affine dependencies, the elementary Carathéodory argument. Thus replace $\rho$ by at most that many positive atoms preserving all its $F$ and $h$ moments. Discard zero weights and retain the $d$ explicit reserve atoms in (57). This proves the lemma. Coincident atoms may be kept as labeled terms or combined; each reserve retains available weight at least $\varepsilon$.

No separate probability normalization is required. If one $F_j$ is the constant function one, total mass is already among the matched moments.

## Rank and finite-$a$ correction

Apply the lemma with $d=2r$,

$$
F=(f_1,\ldots,f_r,g_1,\ldots,g_r),\qquad
b=(1,\ldots,1,0,\ldots,0).
\tag{59}
$$

At $U>0$, a relation among these functions has the form

$$
\sum_i[\alpha_i+2H\beta_i(W-2Sv_i)]
e^{2\pi v_iZ-2\pi Hv_i^2}=0.
\tag{60}
$$

The coefficient of $W$ gives a relation among exponentials with distinct $v_i$. They are independent, since their first $r$ derivatives at a point give an invertible Vandermonde matrix. Hence all $\beta_i$ vanish; the same argument then gives all $\alpha_i=0$.

At $U=0$, first compare coefficients of $X$. The functions $\cosh(2\pi v_iY)$ are independent for distinct nonnegative $v_i$, including zero: their even derivatives of orders $0,2,\ldots,2r-2$ at zero give a Vandermonde matrix in the distinct $v_i^2$. Thus (59) has full rank in both cases.

The lemma supplies at most $5r+1$ nodes, positive weights, $2r$ independent reserve columns, and a fixed positive slack in every limiting second inequality. Convert its nodes to fixed $(X_\ell,Y_\ell)$ through (26) when $U>0$, and use them directly when $U=0$. For every $a$ set

$$
E_\ell(a)=aC+\sqrt aX_\ell,\qquad
J_\ell(a)=\operatorname{round}(aT+\sqrt aY_\ell).
\tag{61}
$$

The actual scaled coordinate is

$$
Y_{\ell,a}=\frac{J_\ell(a)-aT}{\sqrt a}
=Y_\ell+O(a^{-1/2}).
\tag{62}
$$

Evaluate the exact amplitude (27) and normalized rows (28) at $(X_\ell,Y_{\ell,a})$. This detail is necessary. At positive $U$, keeping the amplitude at the unrounded node would leave the column factor

$$
\frac{A_a(E_\ell,J_\ell)}
{A_a(aC+\sqrt aX_\ell,aT+\sqrt aY_\ell)}
=\exp[2\pi S(J_\ell-aT-\sqrt aY_\ell)],
\tag{63}
$$

which is bounded but need not tend to one.

All actual scaled nodes lie in a fixed compact set. The uniform estimates above and the explicit continuous limits give

$$
\begin{aligned}
F_a(z_\ell(a))&=F(q_\ell)+O(a^{-1/2}),\\
h_{i,a}(z_\ell(a))&=h_i(q_\ell)+O(a^{-1/2}),\\
S_i^{\rm v}/a^3&=B+O(a^{-1/2}),
\end{aligned}
\tag{64}
$$

where $F_a=(f_{1,a},\ldots,f_{r,a},g_{1,a},\ldots,g_{r,a})$ and $B$ is (46) or (52).

Let $M_a$ be the matrix of actual $F_a$ columns at the $2r$ reserve nodes. It converges to an invertible matrix, so $M_a^{-1}$ is uniformly bounded eventually. Keep every other weight fixed and correct only the reserve weights by

$$
\Delta w=M_a^{-1}\left[
b-\sum_{\ell=1}^M w_\ell F_a(z_\ell(a))
\right].
\tag{65}
$$

Because the limiting moments match $b$, the residual and $\Delta w$ are $O(a^{-1/2})$. Every reserve originally had weight at least $\varepsilon$, so all corrected weights remain positive. The mass and centered first rows now match exactly.

The second moments change by only $O(a^{-1/2})$, since there are finitely many bounded rows. Their fixed strict limiting slack and the last estimate in (64) give every second inequality in (29). Thus (29) holds exactly where equality is required, with a strict finite-$a$ second margin.

## Admissibility and coefficient sign

The fixed finite scaled support obeys

$$
E_\ell-|J_\ell|
\geq a(C-T)-O(\sqrt a)
=ae^{-2U}-O(\sqrt a)>0,
\tag{66}
$$

and

$$
\Delta_\ell=a+E_\ell
=a(1+C)+O(\sqrt a)\geq2a-O(\sqrt a).
\tag{67}
$$

The spins are actual integers, and all labels lie in the physical domain and above every $g\leq(2-\delta)a$ eventually.

Every branch here has a positive Laguerre argument of order $a$. The fixed odd-degree polynomial $-L_{n_i}$ is positive beyond its largest zero, so all comparison primary kernels are positive eventually. Equations (21), (27), and (65) give respectively $W_i>0$, $A_a>0$, and positive weights.

To determine the signs of $\gamma_i$, fix any sufficiently large $a$ before taking a large-energy limit. The rapidity magnitudes are then distinct constants. For $u_i>0$, use the allowed integer-spin ray

$$
J=j\to\infty,\qquad E=j\coth u_i.
\tag{68}
$$

The dominant exponent of packet $k$ is

$$
2\pi(E\cosh u_k-J\sinh u_k)
=\frac{2\pi j}{\sinh u_i}\cosh(u_k-u_i),
\tag{69}
$$

uniquely minimized at $k=i$. The reciprocal branch uses $\cosh(u_k+u_i)$ and does not remove this strict isolation. Exponential separation dominates all finite polynomial powers and all fixed-$a$ coefficient magnitudes.

Within packet $i$, the highest-degree term of $\mathscr L^mK_i$ along this ray is its positive leading odd-seed term multiplied by $(E^2-J^2)^m$. In (4), differentiating the Gaussian gives the same highest-degree $x^2y^2$ multiplier as the multiplication term. Terms differentiating the polynomial amplitude or containing $a$ have lower degree in the ray parameter. Iterating gives the stated factor for $m=2$. Therefore any nonzero $\gamma_i$ must be positive if (8) holds.

If $u_i=0$, the scalar ray $J=0$, $E\to\infty$ isolates that packet because every other magnitude has $\cosh u_k>1$, and gives the same conclusion. Hence

$$
\gamma_i\geq0\qquad(1\leq i\leq r).
\tag{70}
$$

No uniform separation rate as $a\to\infty$ is required: the argument first fixes $a$ and then uses the entire unbounded physical sign domain.

## Exact cancellation

With the corrected weights, put $\nu_\ell=w_\ell/A_a(z_\ell)>0$. The first two equations in (29) give exactly

$$
\sum_\ell\nu_\ell K_i=W_i,\qquad
\sum_\ell\nu_\ell\mathscr LK_i=W_iR_i^{\rm v}.
\tag{71}
$$

The centered second inequality gives

$$
\sum_\ell\nu_\ell\mathscr L^2K_i
<W_i[(R_i^{\rm v})^2+S_i^{\rm v}].
\tag{72}
$$

These are precisely (10). If (8) held, (70)–(72) would imply

$$
0\leq\sum_\ell\nu_\ell\mathcal K(z_\ell)
\leq-\mathcal V(\mathcal K).
\tag{73}
$$

The second inequality is strict when at least one $\gamma_i>0$. If they all vanish, it is an equality, which still excludes a positive vacuum action. The $\alpha_i$ and $\beta_i$ terms cancel exactly, packet by packet, without any unmatched error multiplied by an uncontrolled coefficient. This proves the theorem.

For a fixed proposed margin $0<\epsilon<1/12$ above the Conjecture C slope,

$$
\frac{(1/12+\epsilon)c}{a}\longrightarrow1+12\epsilon<2.
\tag{74}
$$

A suitable fixed $\delta>0$ therefore places that target in the excluded range. This conclusion concerns only the functional family (6).

## Scope and verification

The proof covers:

* A fixed finite number of magnitudes with rapidities exactly as in (2) and distinct fixed offsets.
* One fixed positive odd seed degree per magnitude.
* Positive fixed $U$ and $U=0$ with distinct nonnegative offsets.
* Arbitrary real quadratic coefficients depending on $a$.
* Exact complete vacuum matching and actual integer-spin comparison labels.

It does not establish uniformity when offsets themselves coalesce, packet count grows, seed degrees grow, the central rapidity varies with $a$, or several independently signed seeds occupy one magnitude. Higher iteration polynomials remain outside this theorem. Positive real comparison weights do not provide a modular spectrum or meet the integer-multiplicity and full modular-invariance requirements of a counterexample.

A separately proved [degree extension](coalescent-degree-route.md) retains the same obstruction when \(\max_i(n_i(a)+1)=o(\sqrt a)\). It supplies new uniform amplitude, null-row and mixture estimates; the fixed-degree error rates in this note are not used unchanged in that extension.

The local exponent, operator symbol, centered first row, intrinsic variance, four-null normalization, coefficient isolation, and exact cancellation were independently derived before writing this note. A subsidiary independent review proved the positive finite reserve lemma and finite-$a$ stability. The integer-rounding normalization issue is explicitly resolved in (63).

An independent complete-artifact review accepted the proof on 12 September 2026, checking both rapidity limits, the full signed null row, the reserve construction, actual-label normalization, eventual admissibility, coefficient isolation, and exact lower-coefficient cancellation. Its separate algebra audit verified the conjugated operator and commutator expansion. The accepted scope is precisely the fixed data in the theorem. Display-block separation, consecutive equation tags, and the requested Markdown bullet style were also checked.
