# Quantitative growing modular jet

Date: 2026-09-12. Status: quantitative finite-constraint theorem; no complete torus spectrum is constructed.

The fixed-order construction of [finite-jet-route.md](finite-jet-route.md) extends uniformly to a small linear range of derivative orders. Its gap loss is explicitly controlled by \(\sqrt{aD}\), with an additional logarithmic term. As a consequence, every sublinear schedule \(D=o(c)\) that is eventually at least three, including the explicit choice \(D=\lfloor a/\log a\rfloor\), retains asymptotic supremal gap slope \(1/6\) in the finite-jet relaxation.

The proof does not extrapolate convergence of fixed-degree Gaussian moments. It obtains the growing-degree Gram bound directly from a positive central density and interpolation on actual integer-spin rows. Rectangular interpolation frames replace the selection of a square minor, so the number of rows does not create an uncontrolled determinant loss.

## Quantified statement

Put \(a=(c-1)/12\). The \(D\)-jet relaxation is the class defined in [finite-jet-route.md](finite-jet-route.md): the exact Virasoro vacuum, positive integer primary multiplicities, integer spin, strict \(h,\bar h>0\), local finiteness and all-temperature convergence are retained, while full \(S\) crossing is replaced by its complete mixed jet through total order \(D\) at \(i\). Its gap supremum \(G_D(c)\) allows finite or infinite primary support.

Use the conservative absolute constants

$$
K=100,\qquad \delta=10^{-8}.
\tag{1}
$$

**Theorem.** There is an absolute \(a_0\) such that, for every real \(a\geq a_0\) and every integer

$$
1\leq D\leq\delta a,
$$

there is a finite positive integer \(D\)-jet spectrum with at most \(2(D+1)^2\) labeled primary terms and gap

$$
g\geq2a-L,
\qquad L=100\sqrt{a(D+\log a)}.
\tag{2}
$$

The threshold \(a_0\) is independent of \(D\). All estimates below hold after imposing absolute lower thresholds on \(a\); one may first require \(a\geq10^{12}\), which gives \(\log a/a\leq10^{-8}\), and enlarge this absolute threshold for the displayed elementary constant inequalities. In particular \(L\leq a/50\) in the stated range.

For every integer-valued schedule \(D(a)\geq3\) with \(D(a)=o(a)\), the theorem and the scalar cubic upper bound give

$$
2a-100\sqrt{a(D(a)+\log a)}
\leq G_{D(a)}(c)\leq2a+O(1),
\qquad
\lim_{c\to\infty}\frac{G_{D(a)}(c)}c=\frac16.
\tag{3}
$$

The same limit holds for the finite-support supremum. The \(O(1)\) in the upper bound comes from one fixed scalar cubic and is independent of \(D\geq3\).

An explicit example is \(D(a)=\lfloor a/\log a\rfloor\). Once this schedule enters the range \(D\leq\delta a\), the lower-bound gap loss is \(100a/\sqrt{\log a}\,[1+o(1)]\). The theorem also covers slower sublinear schedules tending closer to a linear order. It does not assert slope \(1/6\) for a fixed positive limiting ratio \(D/a\): (2) then retains a nonzero fractional gap loss.

## Exact reference measure and scale

Use the positive continuous \(S\)-vacuum density and its integer-spin sampling from the preceding note:

$$
\begin{aligned}
f_a(t)&=t^{-1/2}e^{\pi a/t}(1-e^{-2\pi/t}),\\
r_a(v)&=\sqrt2\,v^{-1/2}
\left[\cosh(2\pi\sqrt{2av})-
\cosh(2\pi\sqrt{2(a-2)v})\right],\\
\nu_a(E,J)&=\frac12r_a((E+J)/2)r_a((E-J)/2)\mathbf1_{E>|J|},\\
N_a&=f_a(1)^2=e^{2\pi a}(1-e^{-2\pi})^2,\\
d\rho_a&=N_a^{-1}\nu_a(E,J)e^{-2\pi E}\,dE\,dJ,\\
d\widetilde\rho_a&=N_a^{-1}\sum_{j\in\mathbb Z}
\nu_a(E,j)e^{-2\pi E}\,dE\,\delta_j(dJ).
\end{aligned}
\tag{4}
$$

The continuous measure is a probability measure; the sampled measure is not renormalized. Its constant moment is corrected along with the others. Matching the continuous moments of every polynomial in \(E,J\) of degree at most \(D\) imposes the full mixed \(S\)-jet, by the exact \(V+V\circ S\) identity and unsymmetrized Laguerre transfer in the preceding note.

The new physical scale and polynomial coordinates are

$$
S=\sqrt{aD},\qquad
\xi=\frac{E-a}{S},\qquad \upsilon=\frac J S.
\tag{5}
$$

Let \(p\in\mathbb R^M\) be all monomials \(\xi^r\upsilon^s\) with \(r+s\leq D\), including one, where \(M=\binom{D+2}{2}\). Coefficient vectors and moment vectors use Euclidean norm. This degree-dependent scale is essential for the estimates.

## Uniform moment and tail estimates

For real \(\lambda,\mu\) with \(|\lambda|+|\mu|\leq1\), the exact centered transform is

$$
\int e^{\lambda(E-a)+\mu J}\,d\rho_a
=e^{-a\lambda}
\frac{f_a(1-(\lambda+\mu)/(2\pi))
f_a(1-(\lambda-\mu)/(2\pi))}{N_a}.
\tag{6}
$$

Writing \(u_\pm=(\lambda\pm\mu)/(2\pi)\), the identity

$$
(1-u)^{-1}=1+u+\frac{u^2}{1-u}
$$

cancels the linear term \(a\lambda\) exactly. Since \(|u_\pm|\leq1/(2\pi)<1/4\), the remaining leading exponent is bounded by \(2a(\lambda^2+\mu^2)\). On \(1-1/(2\pi)\leq t\leq1+1/(2\pi)\), the logarithmic derivative of \(t^{-1/2}(1-e^{-2\pi/t})\) has absolute value below two. This bounds the remaining logarithm by \(2(|\lambda|+|\mu|)\).

The exact periodization identity is

$$
\sum_j\int\nu_a(E,j)e^{-\pi(y_L+y_R)E-\pi(y_L-y_R)j}\,dE
=\sum_{n\in\mathbb Z}f_a(y_L-in)f_a(y_R+in).
\tag{7}
$$

On the compact real temperature set used in (6), the nonzero translates are uniformly exponentially smaller than the zero translate. This follows from

$$
|f_a(t-in)|\leq2\pi|t-in|^{-3/2}
e^{\pi a\operatorname{Re}(t-in)^{-1}},\qquad n\ne0,
\tag{8}
$$

and the positive reciprocal gap \(1/t-t/(t^2+1)\). Thus, for sufficiently large absolute \(a\), both measures in (4) satisfy the common upper bound

$$
\int e^{\lambda(E-a)+\mu J}\,d\rho
\leq2\exp\left[2a(\lambda^2+\mu^2)+2(|\lambda|+|\mu|)\right],
\quad \rho=\rho_a,\widetilde\rho_a.
\tag{9}
$$

This estimate supplies growing-degree moment bounds directly. Put \(W=(|E-a|+|J|)/S\). For \(1\leq m\leq4D\), use \(x^m\leq m!t^{-m}e^{tx}\) and

$$
t=\sqrt{\frac{m}{8a}}.
$$

The four signed transforms in (9) bound \(e^{t(|E-a|+|J|)}\). Since \(D\leq a/100\), one has \(2t\leq1\), and

$$
\int W^m\,d\rho
\leq8e\left(e^{1/2}\sqrt{\frac{8m}{D}}\right)^m
\leq e^{14D}.
\tag{10}
$$

Here \(m!\leq m^m\), \(m/D\leq4\), and \(e^{1/2}\sqrt{32}<10\) suffice for the last bound. In particular each monomial \(p_k\) satisfies

$$
\int |p_k|^2\,d\rho\leq e^{20D}.
\tag{11}
$$

Define the compact cutoff and sampled measure

$$
\mathcal B=\{|E-a|\leq L,\ |J|\leq L\},
\qquad \sigma=\mathbf1_{\mathcal B}\widetilde\rho_a.
\tag{12}
$$

Taking one of \(\lambda,\mu\) equal to \(\pm L/(8a)\) and the other zero in (9), Chernoff's inequality gives, for \(L\geq8\) and \(L\leq a/50\),

$$
\widetilde\rho_a(\mathcal B^c)\leq8e^{-L^2/(32a)}.
$$

Cauchy–Schwarz, (11), and \(\sqrt M\leq D+1\) now yield

$$
\left\|\int p\,d\widetilde\rho_a-\int p\,d\sigma\right\|
\leq e^{12D-L^2/(64a)}.
\tag{13}
$$

The exponent \(L^2/(64a)=156.25(D+\log a)\) will dominate every correction cost below.

### Integer sampling through degree \(2D\)

The degree dependence of the sampling error is also explicit. Consider the difference between the two centered transforms on the complex polydisc \(|\lambda|,|\mu|\leq1/100\). The shifted temperatures in (7) are within \(1/(100\pi)\) of one. For every \(n\ne0\), their reciprocal real parts sum to less than \(1.01\), whereas \(N_a\) has exponent \(2\pi a\). The centering factor costs at most \(e^{a/100}\). The \(|n|^{-3}\) bound in (8) therefore gives an absolute transform difference at most \(e^{-2a}\) for sufficiently large absolute \(a\).

Cauchy's formula gives a moment of total degree \(k=r+s\) an error at most

$$
r!s!100^kS^{-k}e^{-2a}.
$$

For \(k\leq2D\) and \(D\leq a/100\),

$$
r!s!S^{-k}\leq(2D/S)^k\leq1.
$$

Consequently the vector of all monomial errors through degree \(2D\) is bounded by

$$
e^{12D-2a}.
\tag{14}
$$

The construction below needs only the degree-\(D\) part of this estimate. No growing-degree Gaussian Gram approximation is inferred from (14).

## Direct positive Gram bound

Let

$$
G=\int pp^{\mathsf T}\,d\sigma.
$$

We prove

$$
\lambda_{\min}(G)\geq a^{-1/2}e^{-64D}.
\tag{15}
$$

On the physical core \(0\leq E-a\leq S\), \(0\leq J\leq S\), the explicit cosh difference in (4) gives the pointwise lower bound

$$
N_a^{-1}\nu_a(E,J)e^{-2\pi E}
\geq\frac1{64a}\exp\left[-\frac{4\pi((E-a)^2+J^2)}a\right]
\geq\frac1{64a}e^{-8\pi D}.
\tag{16}
$$

One elementary verification uses \(E\pm J\in[a/2,3a/2]\), the positive fixed lower bound on each null subtraction, and

$$
\sqrt{1+u}\geq1+\frac u2-u^2,\qquad |u|\leq\frac12.
$$

Indeed the cosh exponents differ by
\(4\pi\sqrt{E\pm J}/(\sqrt a+\sqrt{a-2})\), bounded away from zero on this core. Each cosh difference is at least one quarter of its growing exponential for large absolute \(a\). Substitution gives (16), with room in the constant \(64\). In the coordinate \(\xi\), each selected integer-spin row thus has density at least \(\sqrt{D/a}\,e^{-8\pi D}/64\).

Choose the actual integer-spin tensor grid

$$
\xi_i=\frac iD,\qquad
q=\left\lfloor\sqrt{\frac aD}\right\rfloor,\qquad
J_j=jq,\qquad \upsilon_j=\frac{jq}{S},
\quad 0\leq i,j\leq D.
\tag{17}
$$

The \(\upsilon\)-spacing lies between \(1/(2D)\) and \(1/D\); every node belongs to the core. Let \(Q=(D+1)^2\). A univariate Lagrange polynomial on either node set has coefficient \(\ell^1\) norm at most \((8e)^D\). To see this, its numerator has coefficient norm at most \(2^D\), and its denominator is at least \((2D)^{-D}i!(D-i)!\); use \(D!\geq(D/e)^D\) and \(\binom Di\leq2^D\).

Tensor interpolation, valid also for the total-degree subspace, implies that a polynomial with coefficient Euclidean norm one has some grid value of absolute size at least

$$
b_D=Q^{-1}(8e)^{-2D}\geq e^{-8D}.
\tag{18}
$$

On \([0,1]^2\), its \(\xi\)-derivative has absolute value at most \(D(D+1)\). A one-sided interval inside \([0,1]\) of length \(b_D/[4D(D+1)]\), adjacent to that grid point, retains absolute value at least \(b_D/2\). Integrating its square on the corresponding actual integer-spin row using (16) gives

$$
\int P^2\,d\sigma
\geq\frac{\sqrt D}{1024\sqrt a\,D(D+1)}
e^{-8\pi D}b_D^3
\geq a^{-1/2}e^{-64D}.
$$

For the final inequality, \(b_D\geq e^{-8D}\), \(D(D+1)\leq2D^2\), and \(2048D^{3/2}\leq e^{10D}\) suffice. This proves (15) with no derivative-order-dependent limit hidden in \(a_0\).

The same interpolation argument gives a rectangular evaluation frame. If \(A\) has the \(Q\) columns \(p(\xi_i,\upsilon_j)\), then

$$
\|A^{\mathsf T}v\|\geq e^{-8D}\|v\|.
\tag{19}
$$

No square minor is selected.

## Positive corrections and reserved tensor anchors

Set \(m=\int p\,d\rho_a\). The first correction is

$$
b=G^{-1}\left(m-\int p\,d\sigma\right),\qquad q_1=p^{\mathsf T}b.
\tag{20}
$$

On the cutoff box, put

$$
R=\frac LS=100\sqrt{1+\frac{\log a}{D}}.
$$

Since \(D\log(1+\log a/D)\leq\log a\),

$$
\sup_{\mathcal B}\|p\|\leq\sqrt M R^D
\leq(D+1)100^D\sqrt a.
\tag{21}
$$

Equations (13)–(15) and (21) give the explicit bound

$$
\sup_{\mathcal B}|q_1|
\leq a e^{82D}
\left[e^{-156.25(D+\log a)}+e^{-2a}\right]
<\frac18
\tag{22}
$$

for sufficiently large absolute \(a\) in the stated range. Here \(64+12+\log100+\log2<82\).

Reserve all \(Q\) tensor nodes (17), with physical energies \(E_i=a+S\xi_i\), and give each the equal normalized thermal weight

$$
\eta=\left[16a e^{64D}QM\,100^D\right]^{-1}.
\tag{23}
$$

Define a second additive correction by

$$
b_2=-\eta G^{-1}\sum_{i,j}p(\xi_i,\upsilon_j),
\qquad q_2=p^{\mathsf T}b_2.
$$

Equations (15), (21), and \(\|p(\xi_i,\upsilon_j)\|\leq\sqrt M\) imply

$$
\sup_{\mathcal B}|q_2|\leq\frac1{16}.
$$

Thus the additive density

$$
(1+q_1+q_2)\,d\sigma
\tag{24}
$$

is positive and has exact moment vector \(m-\eta\sum_{i,j}p(\xi_i,\upsilon_j)\). The constant moment is included, so its mass is \(1-Q\eta>0\).

Compact Carathéodory represents (24) by at most \(M\) positive atoms at integer-spin points of \(\mathcal B\). Adding the \(Q\) reserved anchors gives at most \(M+Q\leq2(D+1)^2\) labeled nodes, with exact continuous moments through degree \(D\). Every reserved labeled atom retains weight exactly \(\eta\). A coincident cubature atom may be kept separately labeled during the correction.

## Exact integer rounding with a rectangular Jacobian

If \(w_k\) is a cubature weight, its physical multiplicity is \(d_k^*=N_aw_ke^{2\pi E_k}\). Round every multiplicity upward to \(n_k=\lceil d_k^*\rceil\). All multiplicities are positive integers and all spins remain integer. The normalized residual moment vector satisfies

$$
\|r\|\leq4(D+1)^3 100^D\sqrt a
\exp[-4\pi a+2\pi L]=:\epsilon.
\tag{25}
$$

The factor \(e^{-4\pi a}\) uses both the canonical Boltzmann weight and the normalization \(N_a\). The lower support energy is \(a-L\); the remaining factors follow from (21) and at most \(2(D+1)^2\) rounded nodes.

The energy derivative on the polynomial space is

$$
\mathcal L=S^{-1}\partial_\xi-2\pi.
$$

In coefficient Euclidean norm, \(\|S^{-1}\partial_\xi\|\leq D/S=\sqrt{D/a}\leq1/10\), so

$$
\|\mathcal L\|\leq2\pi+1/10,
\qquad
\|\mathcal L^{-1}\|\leq(2\pi-1/10)^{-1}.
\tag{26}
$$

The inverse follows either from the finite Neumann series or from its geometric norm bound. Together with (19), this bounds the unrounded rectangular energy Jacobian below by \((2\pi-1/10)\eta e^{-8D}\).

At an anchor, \(E_i\geq a\), so its rounded normalized thermal weight differs from \(\eta\) by at most \(2e^{-4\pi a}\). The resulting Jacobian perturbation has norm at most \(14(D+1)^2e^{-4\pi a}\), using the Frobenius bound on its evaluation matrix. Therefore the exact rounded Jacobian \(J\) has a right inverse \(B\) satisfying

$$
JB=I_M,\qquad \|B\|\leq2\eta^{-1}e^{8D}.
\tag{27}
$$

This holds uniformly for sufficiently large absolute \(a\). In particular

$$
\eta^{-1}\leq16a e^{72D},
$$

and the ratio of the perturbation to the unrounded lower frame bound tends to zero uniformly in \(D\leq10^{-8}a\).

Let \(t\in\mathbb R^Q\) displace only the reserved energies, holding the integer spins and rounded multiplicities fixed. Let \(F(t)\in\mathbb R^M\) be the normalized moment error, so \(F(0)=r\) and \(DF(0)=J\). On \(\|t\|_2\leq1\), each polynomial evaluation has norm at most \(e^{1/10}\sqrt M\), and each anchor thermal weight is at most \(2e^{2\pi}\eta\). Direct differentiation consequently gives the conservative bilinear Hessian bound

$$
\|D^2F(t)[u,v]\|
\leq10^5\eta(D+1)\|u\|_2\|v\|_2.
\tag{28}
$$

There is no extra factor \(Q\): each energy variable acts on only one column, and \(\sum_i|u_iv_i|\leq\|u\|_2\|v\|_2\).

Use the fixed-right-inverse Newton map on the range of \(B\). Its candidate radius is \(2\|B\|\epsilon\). The bounds above imply

$$
2\|B\|\epsilon\leq e^{-10a},
\qquad
2\|B\|^2\epsilon\,10^5\eta(D+1)<\frac12
\tag{29}
$$

for sufficiently large absolute \(a\), uniformly over the stated \(D\)-range. To inspect the exponential margin, the logarithms on the left are bounded by

$$
-4\pi a+2\pi L+100D+C\log a+C,
\tag{30}
$$

with an absolute constant \(C\). Here \(L\leq a/50\), \(100D\leq10^{-6}a\), and \(\log a=o(a)\); the remaining margin exceeds \(10a\). These inequalities involve no constant depending on the schedule \(D(a)\).

Taylor's formula and (28)–(29) now give a contraction and an exact root with

$$
F(t)=0,\qquad \|t\|_2\leq e^{-10a}.
\tag{31}
$$

The rectangular map causes no rank problem: choose \(B=J^{\mathsf T}(JJ^{\mathsf T})^{-1}\), restrict the fixed-point map to its range, and use \(JB=I_M\).

The anchors lie within the smaller core, at distance at least \(L-S\) from the lower cutoff; (31) preserves the support bound. All other nodes remain unchanged. Since \(L\leq a/50\), every final node has \(E>|J|\), hence strict \(h,\bar h>a/2\). Its dimension is at least \(2a-L\).

At each \(a,D\), matching the scaled moments is equivalent to matching all polynomial moments in \(E,J\) through degree \(D\). The exact kernel transfer from the fixed-jet note therefore proves every full mixed \(S\)-jet equation, with no parity restriction. This proves (2).

## Consequence and scope

The scalar first/third Laguerre upper bound in [finite-jet-route.md](finite-jet-route.md) is available at every order \(D\geq3\). Its coefficients depend on \(a\), not on the number of additional rows. It applies to infinite-support spectra by all-temperature absolute convergence. This proves (3), both for the general relaxation and for its finite-support subclass.

The distinction between the two conclusions matters. Equation (2) is uniform on a specified small linear band, but its lower gap coefficient there is weaker than \(1/6\). Equation (3) gives the sharp coefficient \(1/6\) for every sublinear schedule because its quantified loss divided by \(a\) tends to zero. The argument supplies no sharp result at a fixed positive linear order and does not constrain more general infinite functionals.

Every constructed witness has finite primary support and fails full thermal modularity at fixed \(c\): its reduced sum is \(O(\sqrt y)\) as \(y\downarrow0\), whereas the modular vacuum image grows as \(y^{-1/2}e^{2\pi a/y}\). The result is a limitation of the finite mixed-jet relaxation, including integrality. It does not resolve Conjecture C or construct an admissible torus spectrum.

## Verification

The positive-core interpolation strategy and its rectangular-frame estimates were independently developed with the thermal reviewer. The exact moment transform, degree-dependent tail bounds, both Gram corrections and integer contraction are displayed above to expose all growth in \(D\). The lead read the complete artifact and independently checked the constants, degree dependence and support preservation.

A separate reviewer then accepted the full written proof, with independent subreviews of degree-\(2D\) sampling, complete mixed-jet transfer, and the integer Jacobian, Hessian and contraction. The review explicitly checked the positive density exponent, actual-spin interpolation, both Gram corrections, uniformity of the absolute threshold, and the exponential costs in (29)–(30). Only reserved core energies move, so the exact lower cutoff is preserved without an additional unit loss. The uniform theorem, finite node count, strict weights, exact gap and every-sublinear-order consequence were accepted with no required correction. No numerical computation is used.
