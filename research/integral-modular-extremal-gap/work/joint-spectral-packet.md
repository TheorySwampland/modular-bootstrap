# A finite spectral packet for the joint pole and cut source

The complete nonscalar pole-plus-cut expression can be transferred to the actual positive-zero sample sum, with every spectral crossing term retained. The far part of this sample sum has an absolute exponential bound of the form \(C_\infty-\rho\log R\), where \(\rho=.0001\) and \(R\) is a fixed lower cutoff in the positive spectral coordinate. Thus a sufficiently large fixed cutoff makes the entire omitted tail smaller than any prescribed exponential rate.

The remaining term is an explicit signed packet containing \(O_R(a)\) actual positive spectral nodes per row and the full integer MWK source. No estimate below the required cap, and no lower obstruction, is proved for that packet. In particular, the surviving finite determinant-pole columns cannot be used as a lower bound for this joint expression. Their signed interaction with the complete turning cut remains present in the packet.

The [entry](../ENTRY.md) was read in full. The local whole-Padé-error contour is [joint-pole-cut-contour.md](joint-pole-cut-contour.md); its real determinant pole is removable by [removable-real-determinant-pole.md](removable-real-determinant-pole.md). The prescribed sample coefficient is already defined in [shifted-response-sampling.md](shifted-response-sampling.md). The new quantitative part here is a uniform absolute tail estimate for the genuine-window contraction, together with its exact relation to the joint pole-and-cut ledger. No source, row denominator, projection degree, or scalar multiplicity is changed.

## Physical spectral crossing

Use the fixed candidate parameters

$$
\begin{gathered}
\beta=.36,\quad \kappa=.15,\quad c=.255,\quad d=.025,
\quad p_0=4.2,\\
B=\beta a,\quad \Lambda=4\pi B,\quad
m=\lfloor\lambda a\rfloor,\quad K=\lfloor\rho a\rfloor,
\quad \lambda=.227,\quad \rho=.0001,\\
N=m+k_a+2K+208,\qquad \nu=\lambda+2\rho=.2272.
\end{gathered}
\tag{1}
$$

For a nonzero physical spin \(J\), let

$$
\begin{gathered}
\delta_J=\frac{J^2}{4B},\quad r_J=\frac{\delta_J}{ad},\quad
P_J(E)=(B+\delta_J-E)^KQ_{r_J,a}(\xi(E)),\\
\xi(E)=(E/a-c)/d,\quad
\lambda_{J,n}=E_n(B)+\delta_J,\quad
p_{n,a}=\frac{E_n(B)/a-c}{d},\quad
q_{J,n}=p_{n,a}+r_J.
\end{gathered}
\tag{2}
$$

All \(E_n(B)>B\) are the actual simple positive zeros of \(\Pi_B\). Define the exact row source transform

$$
S_J(q)=\int
\frac{\Pi_B(E-\delta_J)}{P_J(E)}
\mathcal K_N(q,\xi(E))\,d\mu_{a,J}^{>}(E).
\tag{3}
$$

The full signed MWK measure is used in (3). Its physical support has \(\epsilon_0a<E\le\kappa a\), \(|J|\le E\), and \(0\le r_J\le5/8\).

Let \(Y_{j,J},Z_{j,J}\) be the exact rational model and complete Padé error for a fixed genuine scale jet. Their physical sum is

$$
Y_{j,J}(q)+Z_{j,J}(q)
=\frac{P_J(w)V_j(w)}{\Pi_B(w-\delta_J)},
\qquad w=a(c+dq).
\tag{4}
$$

The algebraic model \(Y\) has no positive spectral pole. This remains true at a collision with the removable real determinant zero; the divisibility proof in the cited note applies before any quotient by the physical window is taken. Therefore the positive spectral principal part of \(Z\) is exactly

$$
\boxed{
\operatorname*{Res}_{q=q_{J,n}}Z_{j,J}(q)
=\frac{P_J(\lambda_{J,n})V_j(\lambda_{J,n})}
{ad\,\Pi'_B(E_n(B))}.
}
\tag{5}
$$

For generic nodes this can also be checked directly from the two-branch formula: at a base zero, \(b=-gV_j/\mathscr W\), \(\mathscr W=-g\partial_\Lambda f\), and the residue of \(\partial_\Lambda f/f\) supplies the remaining factor. Equation (4) proves (5) through every collision without assuming those individual quotients are regular.

Consequently, deforming a \(Z\)-only contour across such a node necessarily adds the residue in (5). The common base-coordinate contour of the joint-contour note combines all surviving determinant principal parts and the endpoint-complete turning cut. It excludes the positive nodes initially. The source-weighted contribution of a crossed node is

$$
\mathcal A_{J,n}^{(j)}
=\frac{P_J(\lambda_{J,n})S_J(q_{J,n})}
{ad\,\Pi'_B(E_n(B))}\,V_j(\lambda_{J,n}).
\tag{6}
$$

With the prescribed source convention \(\nu_J=(\mathcal T_J^*-I)\mu_{a,J}^{>}\), this is \(-d_{J,n}V_j(\lambda_{J,n})\), where \(d_{J,n}\) is the actual exterior interpolation coefficient. It is not an additional adjustable residue.

## Exact full contraction and finite packet

Applying the established positive-zero interpolation to the entire genuine window, followed by the actual Legendre transport, gives

$$
\boxed{
\mathfrak B^{\rm ns}_{j,a}
:=e^\Lambda\sum_{J\ne0}\int
(I-\mathcal T_J)V_j\,d\mu_{a,J}^{>}
=e^\Lambda\sum_{J\ne0}\sum_{n\ge1}
\mathcal A_{J,n}^{(j)}.
}
\tag{7}
$$

For each fixed \(j\), the polynomial reproduction condition holds for all sufficiently large \(a\); the spare degree \(K\) tends to infinity. Fixed additional powers associated with a scale derivative are absorbed by this margin. The tail estimate below also proves absolute convergence of (7), including after integration against the compact full source.

The same identity follows by deforming the joint \(Z\) contour and retaining all source and target Cauchy terms. Their combined contribution is the exact direct-and-projection error

$$
\mathfrak E^{\rm dp}_{j,a}
=e^\Lambda\sum_{J\ne0}\int
\frac{\Pi_J}{P_J}(Z_{j,J}-\Pi_NZ_{j,J})\,d\mu_{a,J}^{>}.
\tag{8}
$$

The orientation is fixed by the positive-node residue (5):

$$
\mathfrak P_{j,a}+\mathfrak C_{j,a}
=e^\Lambda\sum_{J\ne0}\sum_{n\ge1}
\mathcal A_{J,n}^{(j)}-\mathfrak E^{\rm dp}_{j,a}.
\tag{9}
$$

Both the target endpoint distributions and the finite upper cut endpoint are included in \(\mathfrak C\). Equation (9) does not replace it by its ordinary bulk jump.

For a fixed \(R\ge2p_0\), put

$$
\begin{aligned}
\mathfrak S_{j,a}(R)
&=e^\Lambda\sum_{J\ne0}
\sum_{p_{n,a}-p_0<R}\mathcal A_{J,n}^{(j)},\\
\mathfrak T_{j,a}(R)
&=e^\Lambda\sum_{J\ne0}
\sum_{p_{n,a}-p_0\ge R}\mathcal A_{J,n}^{(j)}.
\end{aligned}
\tag{10}
$$

This is an exact partition of the actual sample sum. The number of retained nodes is \(O_R(a)\), uniformly in the row, since the base nodes are shared. The cutoff is only a way to state the estimate; it changes no input to the transport.

## Uniform derivative lower bound at an actual zero

The normalization of the positive-zero product and the accepted zero geometry give

$$
\begin{gathered}
v_n=4\sqrt B\sqrt{E_n(B)-B}=n+O(1),\qquad
\inf_{n\ne k}|v_n-v_k|>c>0,\quad v_1>c,\\
\mathcal P_B(z):=
\Pi_B\!\left(B+\frac{z^2}{16B}\right)
=\prod_{n\ge1}\frac{v_n^2-z^2}{v_n^2+(4B)^2}.
\end{gathered}
\tag{11}
$$

The separation, including the first node, is proved for the actual sequence in [resolvent-sampling.md](resolvent-sampling.md). The count and normalized-product estimate in [window-derivative-bound.md](window-derivative-bound.md) imply

$$
e^{-\Lambda}(2+a+v_n)^{-C}
\le |\mathcal P_B(v_n+i)|
\le e^{-\Lambda}(2+a+v_n)^C,
\tag{12}
$$

after changing a fixed constant. The factor \(e^\pi\) in that note is absorbed into the constants.

At the actual zero, cancellation of its own factor in the product gives the exact ratio

$$
\begin{aligned}
\frac{|\mathcal P_B(v_n+i)|}{|\mathcal P_B'(v_n)|}
={}&\left|i-\frac1{2v_n}\right|
\prod_{k\ne n}
\sqrt{1+\frac1{(v_n-v_k)^2}}
\sqrt{1+\frac1{(v_n+v_k)^2}}.
\end{aligned}
\tag{13}
$$

Uniform separation bounds the logarithm of the product by a constant, using the convergent sum of inverse squares. Its first factor is also uniformly bounded. Since \(\Pi'_B(E_n)=(8B/v_n)\mathcal P_B'(v_n)\), (12)–(13) prove

$$
\boxed{
|\Pi'_B(E_n(B))|
\ge e^{-\Lambda}(2+a+v_n)^{-C'}.
}
\tag{14}
$$

This is uniform over the complete infinite sequence and all sufficiently large \(a\). The lower bound does not follow from a zero count alone; the actual separation in (11) is essential.

At a positive sample \(E_n(B)+\delta_J>B\), every fixed genuine jet is an ordinary real \(J\)-Bessel expression with fixed-order coefficient factors. The normalized window coefficient is \(e^{-\Lambda}\) times a polynomial in \(a\), and the real \(J\)-branch has no positive exponential. Equations (14) and the explicit fixed-order window formula therefore give

$$
\boxed{
\left|\frac{V_j(E_n(B)+\delta_J)}{\Pi'_B(E_n(B))}\right|
\le C_j(1+a)^{D_j}(1+p_{n,a}-p_0)^{D_j},
\qquad 0\le\delta_J\le a/64.
}
\tag{15}
$$

For the far tail used below, \(p_{n,a}-p_0\ge2p_0\), so no small Bessel-argument convention is needed. The same proof applies uniformly to moving windows \(H=B-t\sqrt a\), with \(t\) in any fixed bounded nonnegative interval, with an additional factor \(e^{O(\sqrt a)}\). Their samples remain on the real oscillatory side, and their normalization changes from \(e^{-4\pi B}\) to \(e^{-4\pi H}\).

## Absolute tail from the actual degree margin

Put \(u=p_{n,a}-p_0\ge R\ge2p_0\), \(b=p_0+r_J\), and \(q=q_{J,n}=b+u\). Every zero \(\zeta\) of the actual denominator satisfies \(\zeta>b\). For the retained source \(\xi\le-p_0\),

$$
\sup_{\zeta\ge b}\frac{|q-\zeta|}{|\xi-\zeta|}
=\max\!\left(1,\frac{u}{b-\xi}\right)
\le\frac{u}{2p_0}.
\tag{16}
$$

The turning-factor ratio obeys the same estimate because
\(B-E_n=-ad u\), \(B+\delta_J-E\ge a(\beta-\kappa)\), and
\((\beta-\kappa)/d=2p_0\). Consequently

$$
\boxed{
\left|\frac{P_J(\lambda_{J,n})}{P_J(E)}\right|
\le\left(\frac{u}{2p_0}\right)^{m+K}.
}
\tag{17}
$$

This uses the actual translated denominator only through its proved root support. No comparison polynomial or modified numerator is introduced.

The exact exterior Legendre formula and Rodrigues' positive integral imply

$$
|\mathcal K_N(q,\xi(E))|
\le\operatorname{poly}(a)
e^{Ng(E/a)}[2(q-1)]^{-N-1}
\le\operatorname{poly}(a)e^{Ng(E/a)}(2u)^{-N-1},
\tag{18}
$$

where \(g(x)=\operatorname{arcosh}((c-x)/d)\). For example,
\(Q_N^{\rm Leg}(q)=2^{-N-1}\int_{-1}^1(1-y^2)^N(q-y)^{-N-1}dy\), and the fixed source interval bounds the remaining factors in the Christoffel–Darboux formula.

Combining (15), (17), and (18), the absolute contribution of a node to the source integrand is at most

$$
\operatorname{poly}_j(a)
\Pi_B(E-\delta_J)e^{Ng(E/a)}
(2p_0)^{-m-K}2^{-N}
u^{-K+D_j-k_a-209}.
\tag{19}
$$

The actual node count is at most \(Ca\sqrt u+C\). Stieltjes integration therefore gives, for every fixed \(R\ge2p_0\),

$$
\sum_{p_{n,a}-p_0\ge R}
(p_{n,a}-p_0)^{-K+D_j-k_a-209}
\le\operatorname{poly}_j(a)
R^{-K+D_j-k_a-208+1/2}
\tag{20}
$$

for sufficiently large \(a\). A larger fixed power of \(R\) would give the same exponential rate. In particular, the infinite tail is absolutely summable before any signed cancellation is used.

The complete physical spin sum also remains explicit. The leading MWK density satisfies the established global envelope

$$
\Pi_B(E-\delta_J)\le C\Pi_B(E)e^{8.227\delta_J},\qquad
\rho^{(1)}_{a,J}(ax)\le C\rho^{(1)}_{a,0}(ax)e^{-q_x\delta_J},
\quad q_x=\frac{2\pi\beta}{x^{3/2}}>38.935.
\tag{21}
$$

Thus its weighted integer-spin sum costs only a polynomial. The signed MWK remainder is controlled in total variation by its accepted physical-interval envelope. Its half-entropy deficit, at each retained \(x\), is at least
\(2\pi\sqrt x-8.227x^2/(4\beta)>.19\). Its spin-edge factors are integrated using that envelope, rather than divided by the leading density at an edge. It is therefore smaller on the exponential scale used below.

After the prescribed factor \(e^\Lambda\), the remaining energy action is

$$
4\pi[\sqrt x+\sqrt{\beta(\beta-x)}]+\nu g(x).
\tag{22}
$$

Its maximum on \([\epsilon_0,\kappa]\) is at \(x=\kappa\), by the same strict derivative estimate used in the source ledger. Define the fixed constant

$$
C_\infty=
4\pi[\sqrt\kappa+\sqrt{\beta(\beta-\kappa)}]
+\nu g(\kappa)
-(\lambda+\rho)\log(2p_0)-\nu\log2.
\tag{23}
$$

Equations (19)–(22) establish the absolute, full-source tail bound

$$
\boxed{
\limsup_{a\to\infty}\frac1a\log
\left[
e^\Lambda\sum_{J\ne0}
\sum_{p_{n,a}-p_0\ge R}
\frac{|P_J(\lambda_{J,n})V_j(\lambda_{J,n})|}
{ad\,|\Pi'_B(E_n)|}
\int\frac{\Pi_J(E)}{|P_J(E)|}
|\mathcal K_N(q_{J,n},\xi(E))|\,d|\mu_{a,J}^{>}|(E)
\right]
\le C_\infty-\rho\log R.
}
\tag{24}
$$

The same rate holds uniformly for a fixed bounded moving-window grid \(H=B-t\sqrt a\), by the observation after (15). The cutoff \(R\) is fixed before \(a\to\infty\); no assertion uniform in an \(a\)-dependent cutoff is needed.

## Exact remaining signed estimate

Given any real rate \(L\), choose a fixed \(R\) so large that \(C_\infty-\rho\log R<L\). Equations (7), (10), and (24) then yield

$$
\mathfrak B^{\rm ns}_{j,a}=\mathfrak S_{j,a}(R)+\mathfrak T_{j,a}(R),
\qquad
\limsup_{a\to\infty}a^{-1}\log|\mathfrak T_{j,a}(R)|<L.
\tag{25}
$$

Combining this with the exact joint ledger gives

$$
\boxed{
\mathfrak P_{j,a}+\mathfrak C_{j,a}
=\mathfrak S_{j,a}(R)
-\mathfrak E^{\rm dp}_{j,a}
+\mathfrak T_{j,a}(R).
}
\tag{26}
$$

The accepted direct-and-projection bound is below \(7.522\). Taking \(L<7.522\), and then adding the separately prescribed scalar row and its selected atom, gives the complete fixed-jet diagnostic

$$
\mathfrak b_{j,a}=\mathfrak S_{j,a}(R)+\mathfrak E_{j,a}(R),
\qquad
\limsup_{a\to\infty}a^{-1}\log|\mathfrak E_{j,a}(R)|<7.522.
\tag{27}
$$

The coefficient of each retained sample in \(\mathfrak S\) still contains the full signed measure (3), the actual row denominator, and its actual sample value. The number of retained nodes grows linearly with \(a\); it is not a fixed-dimensional replacement for the determinant-pole family. Equation (24) bounds the discarded tail absolutely, but supplies no cancellation estimate for this finite packet. Proving a cap bound or a nonvanishing lower bound for precisely \(\mathfrak S_{j,a}(R)\), or for its genuine moving-window version, remains the required joint signed estimate.
