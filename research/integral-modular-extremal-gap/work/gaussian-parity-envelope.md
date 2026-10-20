# Exact parity envelope for a fixed Gaussian family

Date: 2026-10-20. Status: exact obstruction for a specified constructive family, proved by a positive finite interpolation witness. The Gaussian evaluation locations, the number of locations, and the derivative orders are fixed as \(a\to\infty\). Their real coefficients may depend arbitrarily on \(a\), including exponentially large amplitudes and exponentially precise cancellations.

For every fixed \(\kappa<1\), a nonzero functional in this family that is nonnegative on the whole primary cone above \(E=\kappa a\) has strictly negative complete vacuum action for all sufficiently large \(a\). In particular, the signed parity-envelope excess from [parity-functional.md](parity-functional.md) is strictly negative:

\[
\boxed{\frac{q_a(\kappa a)}{R_a}-1<0.}
\tag{1}
\]

This resolves the cancellation question for the fixed finite Gaussian family, rather than only comparing its leading rates. It does not cover a growing number of evaluations, growing derivative order, or charge-dependent evaluation locations. It supplies no new spectral upper bound.

The [entry](../ENTRY.md) was read in full. No numerical scan, previous certificate replay, or numerical computation was used.

## Family and complete vacuum

Write

\[
B_t(E)=\sqrt t\,e^{-2\pi tE}
-\frac1{\sqrt t}e^{-2\pi E/t},\qquad t>0.
\tag{2}
\]

Let \(\mathcal F\) be the span of finitely many derivatives

\[
\left.\partial_t^k B_t(E)\right|_{t=t_i},
\qquad 0\le k\le D_i,
\tag{3}
\]

and let \(\mathcal G\) be an independently chosen finite span of

\[
\left.\partial_s^k B_s(E/2)\right|_{s=s_j},
\qquad 0\le k\le H_j.
\tag{4}
\]

All \(t_i,s_j>0\) and all orders are fixed. Taking a larger jet than the one actually used only enlarges the permitted family, so (3)–(4) also cover any fixed finite selection of derivatives. The coefficients of \(F_a\in\mathcal F\) and \(G_a\in\mathcal G\) are unrestricted functions of \(a\).

The exact integer-spin kernel and its complete vacuum action are

\[
K_a(E,J)=F_a(E)+(-1)^J G_a(E),
\]

\[
\begin{aligned}
\mathcal V_a[K_a]={}&
F_a(-a)-2F_a(1-a)+F_a(2-a)\\
&+G_a(-a)+2G_a(1-a)+G_a(2-a).
\end{aligned}
\tag{5}
\]

For \(E\ge1\), the primary cone is precisely

\[
F_a(E)\ge |G_a(E)|.
\tag{6}
\]

In particular both spins \(J=0\) and \(J=1\) are allowed. We will construct a witness using only these two spins.

The positive radial weights from the complete vacuum Fourier identity are

\[
\begin{aligned}
w_{\rm th}(E)={}&I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})
+I_0(4\pi\sqrt{(a-2)E}),\\
w_{\rm par}(E)={}&\frac12\left[
I_0(2\pi\sqrt{aE})
+2I_0(2\pi\sqrt{(a-1)E})
+I_0(2\pi\sqrt{(a-2)E})\right].
\end{aligned}
\tag{7}
\]

Here \(w_{\rm th}>0\) for \(E>0\) and \(w_{\rm par}>0\) for \(E\ge0\). Positivity of the first weight follows from its angular representation as the product of two positive cosh differences, not from a sign assumption about the displayed Bessel combination. Define

\[
\mathcal L_{\rm th}[f]=2\pi\int_0^\infty f(E)w_{\rm th}(E)\,dE,
\qquad
\mathcal L_{\rm par}[g]=2\pi\int_0^\infty g(E)w_{\rm par}(E)\,dE.
\tag{8}
\]

For \(F\in\mathcal F\), \(G\in\mathcal G\), the exact identity is

\[
-\mathcal V_a[F+(-1)^J G]
=\mathcal L_{\rm th}[F]+\mathcal L_{\rm par}[G].
\tag{9}
\]

Every interchange here is automatic for a finite collection of Gaussian derivatives. Both null subtractions are retained in (5), (7), and (9).

## Exact Laplace transform

It is useful to treat the two sectors together. Set

\[
\begin{array}{c|c|c}
\text{sector}&\nu&A_a(t)\\ \hline
\text{thermal}&2\pi&
\displaystyle t^{-1}e^{2\pi a/t}(1-e^{-2\pi/t})^2\\[2mm]
\text{parity}&\pi&
\displaystyle t^{-1}e^{\pi a/t}(1+e^{-\pi/t})^2 .
\end{array}
\tag{10}
\]

In its respective sector, \(\mathcal L\) satisfies

\[
\mathcal L[e^{-\nu tE}]=A_a(t).
\tag{11}
\]

For example,

\[
\int_0^\infty e^{-bE}I_0(2c\sqrt E)\,dE
=\frac1b e^{c^2/b},\qquad b>0.
\tag{12}
\]

This follows by termwise integration of the nonnegative power series for \(I_0\), giving \(\sum_{n\ge0}c^{2n}/(n!b^{n+1})\). The defining series is recorded in [DLMF 10.25.2](https://dlmf.nist.gov/10.25#E2). Applying (12) to each term in (7) proves (10)–(11).

Normalize the crossing response as

\[
h_t(E)=e^{-\nu tE}-t^{-1}e^{-\nu E/t}.
\tag{13}
\]

Multiplication by \(t^{-1/2}\) changes neither the full finite jet span at a fixed \(t\) nor its dimension. Consequently (13) generates the same jet spaces as (3) and (4). Its exact target is

\[
\mathcal L[h_t]=A_a(t)-t^{-1}A_a(1/t).
\tag{14}
\]

The relation \(B_{1/t}=-B_t\), together with the chain rule, allows every evaluation location greater than one to be replaced by its reciprocal. We may therefore assume all distinct locations lie in \((0,1]\). At a location below one, the second term in (14), and every fixed number of its derivatives, is exponentially smaller than \(A_a(t)\).

## Positive interpolation in one sector

We first construct an exact positive quadrature for either \(\mathcal L\) on its fixed jet space. This construction also makes the evaluation map at the selected nodes injective.

### Centered row

For a location \(t_i<1\), put

\[
E_i=\frac{a}{t_i^2}.
\]

Replace the ordinary jet rows by the invertible triangular combinations

\[
\phi_{i,k}(E)=
\left.
\left(-\frac1{\nu\sqrt a}\right)^k
(\partial_t+\nu E_i)^k h_t(E)
\right|_{t=t_i},
\qquad 0\le k\le D_i.
\tag{15}
\]

Here \(E_i\) is held constant during the indicated differentiation. The first Gaussian in (13) gives exactly

\[
\left(\frac{E-E_i}{\sqrt a}\right)^k e^{-\nu t_i E}.
\tag{16}
\]

The crossed Gaussian supplies the remaining term. Its derivatives have only polynomial factors in \(a,E\), since the derivative order is fixed.

At the self-dual location \(t_i=1\), every original jet is a polynomial in \(E\), of bounded degree, times \(e^{-\nu E}\). Enlarge that block to all such polynomials through the largest required degree and use the rows

\[
\phi_{i,k}(E)=
\left(\frac{E-a}{\sqrt a}\right)^k e^{-\nu E},
\qquad 0\le k\le D_i.
\tag{17}
\]

This enlargement is used only for interpolation. The vacuum identity (9) is invoked on the original crossing space, not asserted for arbitrary functions in the enlarged block.

### Gaussian target moment

For \(t_i<1\), divide \(\mathcal L[\phi_{i,k}]\) by \(A_a(t_i)\). The centered derivatives of the first term in (14) have exponential generating function

\[
\exp\!\left(-\frac{zE_i}{\sqrt a}\right)
\frac{A_a(t_i-z/(\nu\sqrt a))}{A_a(t_i)}.
\tag{18}
\]

Locally uniformly for complex \(z\), its logarithm tends to

\[
\frac{z^2}{\nu t_i^3}.
\tag{19}
\]

Indeed, the \(O(\sqrt a)\) term from expanding \(\nu a/(t_i-z/(\nu\sqrt a))\) is canceled by the prefactor in (18), its quadratic term is (19), and all higher terms tend to zero. The nonexponential factor

\[
t^{-1}(1\mp e^{-\nu/t})^2
\]

is analytic and nonzero near the fixed positive \(t_i\), so its ratio in (18) tends locally uniformly to one. The differentiated crossed term in (14) is exponentially negligible when \(t_i<1\).

For the self-dual rows (17), exactly the same argument applies directly to (11), with \(t_i=1\). Thus in all blocks,

\[
\frac{\mathcal L[\phi_{i,k}]}{A_a(t_i)}
\longrightarrow m_{i,k},
\tag{20}
\]

where \(m_{i,k}\) is the \(k\)-th moment of the centered real Gaussian with variance

\[
\sigma_i^2=\frac{2}{\nu t_i^3}.
\tag{21}
\]

In particular the variance is \(1/(\pi t_i^3)\) thermally and \(2/(\pi t_i^3)\) in the parity sector. Local uniform convergence in (18) justifies extraction of every fixed moment; no saddle remainder is being used as an exact identity.

### Node and positive weight

For block \(i\), choose \(D_i+1\) Gaussian quadrature nodes \(z_{i,\ell}\) and positive weights \(\omega_{i,\ell}\) for the Gaussian (21). They match its moments at least through degree \(D_i\):

\[
\sum_{\ell=0}^{D_i}\omega_{i,\ell}z_{i,\ell}^k=m_{i,k},
\qquad 0\le k\le D_i.
\tag{22}
\]

The nodes are real and distinct, and all weights are strictly positive. These are the usual finite Gaussian quadrature properties; see [DLMF 3.5(v)](https://dlmf.nist.gov/3.5#v). They also follow directly from orthogonal-polynomial division and the identity expressing each quadrature weight as the integral of the square of its Lagrange cardinal polynomial.

Set the actual energy nodes and positive column scales to

\[
E_{i,\ell}=\frac{a}{t_i^2}+\sqrt a\,z_{i,\ell},
\qquad
W_{i,\ell}=A_a(t_i)e^{\nu t_iE_{i,\ell}}.
\tag{23}
\]

For every fixed \(\kappa<1\), all these nodes satisfy

\[
E_{i,\ell}>\kappa a,\qquad E_{i,\ell}>1
\tag{24}
\]

once \(a\) is sufficiently large. If there is no self-dual location, they are in fact greater than \(a\) eventually.

Form the square matrix

\[
M_{(i,k),(j,\ell)}
=\frac{\phi_{i,k}(E_{j,\ell})W_{j,\ell}}{A_a(t_i)}.
\tag{25}
\]

For \(i=j\), the first Gaussian term gives exactly \(z_{i,\ell}^k\). The crossed term vanishes exponentially, when present. For \(i\ne j\), the leading exponent of the first term is

\[
\nu a\left(\frac2{t_j}-\frac{t_i}{t_j^2}-\frac1{t_i}\right)
=-\frac{\nu a(t_i-t_j)^2}{t_i t_j^2}.
\tag{26}
\]

The \(O(\sqrt a)\) shifts in (23) and the fixed derivative factors do not alter its strict exponential decay. For a crossed term, which occurs only in a row with \(t_i<1\), the leading exponent is

\[
\frac{\nu a(2t_it_j-1-t_j^2)}{t_i t_j^2}<0.
\tag{27}
\]

The strict inequality follows from \(t_i<1\), \(t_j\le1\), and
\(2t_j\le1+t_j^2\). This also proves exponential decay of the crossed term within its own block.

Consequently \(M\) converges to the block diagonal matrix with blocks

\[
V_i=(z_{i,\ell}^k)_{0\le k,\ell\le D_i},
\tag{28}
\]

each an invertible Vandermonde matrix. By (20), the normalized target vector converges to the Gaussian moment vector. Solve the exact finite system

\[
Mc=\left(\frac{\mathcal L[\phi_{i,k}]}{A_a(t_i)}\right)_{i,k}.
\tag{29}
\]

Its solution converges to the vector of strictly positive weights in (22). Hence every \(c_{i,\ell}\) is strictly positive for all sufficiently large \(a\). The actual weights

\[
w_{i,\ell}=W_{i,\ell}c_{i,\ell}>0
\tag{30}
\]

give an **exact** quadrature

\[
\mathcal L[f]=\sum_{i,\ell}w_{i,\ell}f(E_{i,\ell})
\tag{31}
\]

for the enlarged jet space. Furthermore, evaluation at these nodes is injective because the square matrix (25) is invertible.

The same argument permits a perturbation of the target vector that is \(o(A_a(t_i))\) in each block row: the new solution still converges to the same strictly positive vector. This robustness will combine the two sectors.

## Joint positive primary witness

Apply the preceding construction first to the parity sector. Denote its nodes by \(P_b\), its positive weights by \(v_b\), and its parameters by \(s_j\). Then

\[
\mathcal L_{\rm par}[G]=\sum_b v_bG(P_b)
\tag{32}
\]

exactly on its enlarged jet space. Put each of these atoms at the even spin \(J=0\). It also contributes \(\sum_bv_bF(P_b)\) to the thermal moments.

This unwanted thermal contribution is exponentially small relative to each thermal row target. To see this, a parity column at a node

\[
P_b=\frac{a}{s_j^2}+O(\sqrt a)
\]

has weight \(v_b=\exp(2\pi a/s_j+O(\sqrt a))\) times a fixed bounded prefactor. A first-Gaussian thermal row at \(t_i\), divided by \(A_a^{\rm th}(t_i)\), therefore has exponent

\[
2\pi a\left(\frac1{s_j}-\frac{t_i}{s_j^2}-\frac1{t_i}\right)
<0.
\tag{33}
\]

Indeed,

\[
\frac{t_i}{s_j^2}+\frac1{t_i}\ge\frac2{s_j},
\]

so the expression in parentheses in (33) is at most \(-1/s_j\). A crossed thermal Gaussian decays even faster, because \(1/t_i>t_i\); centered derivative factors are only polynomial. This includes the self-dual thermal polynomial block.

Now use the thermal matrix (25) with the modified exact targets

\[
\mathcal L_{\rm th}[\phi_{i,k}]
-\sum_bv_b\phi_{i,k}(P_b).
\tag{34}
\]

After normalization, (33) makes this an exponentially small perturbation of (29). Its exact solution gives strictly positive thermal weights \(w_b\) at the thermal nodes \(T_b\), with

\[
\mathcal L_{\rm th}[F]
=\sum_b w_bF(T_b)+\sum_bv_bF(P_b)
\tag{35}
\]

throughout the enlarged thermal space.

At each \(T_b\), split \(w_b\) equally between \(J=0\) and \(J=1\). Their parity contributions cancel exactly. Combining (9), (32), and (35) gives the required positive primary witness:

\[
\boxed{
-\mathcal V_a[K]
=\sum_b\frac{w_b}{2}
\bigl[K(T_b,0)+K(T_b,1)\bigr]
+\sum_bv_bK(P_b,0).
}
\tag{36}
\]

Every coefficient is strictly positive. Every node lies above \(\kappa a\), and every displayed spin is allowed there. The equality is exact for the entire fixed family, simultaneously, once \(a\) is sufficiently large. The weights and nodes may depend on \(a\); the functional coefficients do not enter their construction.

This is a witness for the finite set of tested crossing equations. It is not asserted to be a full modular spectrum, and its positive weights are not asserted to be integral.

## Strict cone obstruction and envelope sign

Suppose \(K\) is nonnegative on all allowed primaries with \(E\ge\kappa a\). Equation (36) gives \(\mathcal V_a[K]\le0\).

The inequality is strict for every nonzero kernel in the family. If equality held, positivity of the weights would force

\[
K(T_b,0)=K(T_b,1)=0
\]

at every thermal interpolation node. Thus \(F(T_b)=0\) at every such node. Injectivity of thermal evaluation, proved through (25)–(28), implies \(F\equiv0\). The remaining equalities \(K(P_b,0)=0\), together with injectivity of parity evaluation, imply \(G\equiv0\). Empty sector spaces cause no difficulty; their corresponding sums and steps are simply omitted.

We have proved:

**Theorem.** Fix the finite evaluation locations and derivative orders in (3)–(4), and fix \(\kappa<1\). For all sufficiently large \(a\), every nonzero kernel from this family satisfying the full integer-spin primary cone above \(\kappa a\) obeys

\[
\boxed{\mathcal V_a[K]<0.}
\tag{37}
\]

There is no assumption on the charge dependence or size of its coefficients.

To apply this to the exact envelope criterion, suppose

\[
F(E)\ge0\ (E\ge g),\qquad
V_F<0,\qquad V_G>0,
\]

\[
q_a(g)=\inf_{\substack{E\ge g\\G(E)\ne0}}
\frac{F(E)}{|G(E)|},
\qquad
R_a=-\frac{V_F}{V_G}>0,
\qquad g=\kappa a.
\tag{38}
\]

If \(q_a(g)\ge R_a\), then
\(K=F+R_a(-1)^JG\) satisfies the primary cone and has complete vacuum action exactly zero. It is nonzero because \(V_F<0\). This contradicts (37). Therefore

\[
q_a(\kappa a)<R_a
\tag{39}
\]

for all sufficiently large \(a\). This proves (1), including its strict sign at the scale where leading-rate comparisons leave the question open.

## Single evaluation check

For a single pair, the mismatch can also be seen directly. Choose

\[
F(E)=B_t(E),\qquad G(E)=-B_s(E/2),
\qquad 0<t,s<1.
\tag{40}
\]

Both have the required vacuum orientations for large \(a\). The exact vacuum magnitudes are

\[
\begin{aligned}
-V_F={}&t^{-1/2}e^{2\pi a/t}(1-e^{-2\pi/t})^2
-t^{1/2}e^{2\pi at}(1-e^{-2\pi t})^2,\\
V_G={}&s^{-1/2}e^{\pi a/s}(1+e^{-\pi/s})^2
-s^{1/2}e^{\pi as}(1+e^{-\pi s})^2.
\end{aligned}
\tag{41}
\]

The unbounded energy tail already forces \(s\ge2t\) for a positive envelope. If \(s<2t\), then \(q_a(g)=0\). If \(s=2t\), the ratio stays bounded at infinity while \(R_a\) grows exponentially. If \(s>2t\), then for every fixed \(\kappa>0\) the ratio \(F(E)/|G(E)|\) is increasing throughout \(E\ge\kappa a\) for all sufficiently large \(a\): its logarithmic derivative tends uniformly there to \(\pi(s-2t)>0\). Consequently

\[
\lim_{a\to\infty}\frac1a\log\frac{q_a(\kappa a)}{R_a}
=\pi\left[\kappa(s-2t)-\left(\frac2t-\frac1s\right)\right].
\tag{42}
\]

A positive window cannot occur below

\[
\kappa_{\rm pair}(t,s)=
\frac{2/t-1/s}{s-2t}.
\tag{43}
\]

Writing \(x=s/t>2\) and using \(s<1\),

\[
\kappa_{\rm pair}(t,s)>
\frac{x(2x-1)}{x-2}
=2x+3+\frac6{x-2}
\ge7+4\sqrt3.
\tag{44}
\]

The infimum is approached at \(x=2+\sqrt3\), \(s\uparrow1\). Thus a single fixed evaluation pair is particularly ineffective. The theorem above is stronger in the relevant sense: arbitrary signed finite combinations and fixed derivatives still have a strictly negative envelope excess at every \(\kappa<1\), with all exponential cancellations included.

## Scope of the next branch

The obstruction fixes the evaluation locations, their number, and their derivative orders before taking \(a\to\infty\). It allows arbitrary charge-dependent coefficients and proves an exact sign, so changing only the exponential relative amplitude within that fixed space cannot overcome it.

The proof gives no uniform estimate as the dimension or derivative order grows. It also does not control evaluation locations that move or coalesce with charge. Those changes can destroy the fixed Vandermonde blocks or their separation. Non-evaluation contour families likewise require a different argument.

Thus a constructive continuation must change the function space itself, or supply a coupled-sector architecture outside the present two-sector finite Gaussian family. The finite positive witness is not a lower construction for the full modular problem, and it does not determine the sharp asymptotic constant.
