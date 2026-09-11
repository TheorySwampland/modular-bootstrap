# Linear-order reference moment geometry

Date: 2026-09-12. Status: quantitative bounds for the full reference moment problem; no upper certificate for the actual modular jet relaxation.

The construction in [growing-jet-route.md](growing-jet-route.md) fixes every polynomial moment of one positive continuous reference measure. This is stronger than fixing the full mixed modular crossing jet. At a linear derivative order, the stronger problem has a controlled transition: every fixed positive ratio of derivative order to \(a=(c-1)/12\) forces a strict fractional loss from reference support energy \(E=a\). Conversely, positive quadrature matches the complete two-variable reference moment vector with a positive support floor throughout an explicit linear range. The upper bound remains valid when spins are restricted to integers; the quadrature lower bound has real spins and real weights.

These two statements locate a limitation of the reference construction. The even modular moments are free in the actual crossing problem, so the upper bound below does not bound the actual jet supremum \(G_D(c)\), and neither statement resolves Conjecture C.

## Statement and distinction of classes

Let \(a>2\), \(E=\Delta-a\), and \(J=h-\bar h\). Use the probability measure

$$
\begin{aligned}
r_a(v)&=\sqrt2\,v^{-1/2}
\left[\cosh(2\pi\sqrt{2av})-
\cosh(2\pi\sqrt{2(a-2)v})\right],\\
\nu_a(E,J)&=\frac12r_a((E+J)/2)r_a((E-J)/2)
\mathbf1_{E>|J|},\\
N_a&=e^{2\pi a}(1-e^{-2\pi})^2,\\
d\rho_a&=N_a^{-1}\nu_a(E,J)e^{-2\pi E}\,dE\,dJ.
\end{aligned}
\tag{1}
$$

For \(A=\mathbb R\) or \(\mathbb Z\), define \(F_D^A(a)\) as the supremum of zero and all \(G\geq0\) for which a finite positive measure \(\mu\) satisfies

$$
\operatorname{supp}\mu\subset
\{E\geq G,\ J\in A,\ |J|<E+a\},
\qquad
\int P\,d\mu=\int P\,d\rho_a
\quad(\deg P\leq D).
\tag{2}
$$

Here finite means finite total mass, not necessarily finite support; all specified moments are required to exist. The constant moment fixes the mass to one. The lower construction below has finite support. Real positive weights in this definition are not integer physical multiplicities. Clearly \(F_D^{\mathbb Z}\leq F_D^{\mathbb R}\).

**Reference upper bound.** If \(D=D(a)\) and \(D/a\to\kappa>0\), then

$$
\limsup_{a\to\infty}\frac{F_D^{\mathbb R}(a)}a
\leq U(\kappa):=
\left(1-e^{-4\pi/\kappa}\right)^2<1.
\tag{3}
$$

The same upper bound holds for \(F_D^{\mathbb Z}\), and for any subclass imposing integer multiplicities after undoing the canonical normalization. More generally, whenever \(0<t<1\) and

$$
\kappa>
\frac{2\pi(1+t)}{-\log t},
\tag{4}
$$

the right side of (3) may be replaced by \((1-t)^2\). The simple choice \(t=e^{-4\pi/\kappa}\) proves (3).

**Full mixed real-spin lower bound.** If \(0<\kappa<\pi/2\), let \(r_\kappa\in(1/2,1)\) be the unique solution of

$$
\kappa=4\pi r_\kappa(1-r_\kappa)^2.
$$

Then

$$
\liminf_{a\to\infty}\frac{F_D^{\mathbb R}(a)}a
\geq L(\kappa):=r_\kappa^2(2r_\kappa-1)>0.
\tag{5}
$$

A tensor quadrature with at most \((\lfloor D/2\rfloor+1)^2\) nodes proves this, matching all mixed moments through degree \(D\). Every node even satisfies the stronger condition \(E>|J|\). No integer-spin or integer-multiplicity conclusion is drawn from (5).

For orientation, \(L(\kappa)=1-2\sqrt{\kappa/\pi}+O(\kappa)\) as \(\kappa\downarrow0\), while the upper deficit \(1-U(\kappa)\) is exponentially small in \(1/\kappa\). These bounds do not coincide and do not identify the optimal reference support floor. They do prove that fixing the entire reference vector cannot retain slope \(\Delta/c\to1/6\) at any fixed positive linear ratio \(D/a\).

## Full tensor localizer

Let \(\mathcal P_n\) be the real polynomials in \(E,J\) of total degree at most \(n\). If \(2n+1\leq D\), any measure in (2) obeys

$$
0\leq\int(E-G)P^2\,d\mu
=\int(E-G)P^2\,d\rho_a,
\qquad P\in\mathcal P_n.
$$

Consequently

$$
G\leq\Lambda_n(a):=
\min_{0\ne P\in\mathcal P_n}
\frac{\int EP^2\,d\rho_a}{\int P^2\,d\rho_a}.
\tag{6}
$$

The Gram denominator is positive definite because \(\rho_a\) has positive density on an open set. Equation (6) is a generalized eigenvalue bound using exact moments. Restricting to \(P=P(E)\) gives a possibly weaker bound and is enough for (3).

The full spin tensor has a direct orthogonal-polynomial representation. Set

$$
z_L=E+J,\qquad z_R=E-J.
$$

Then \(\rho_a=d\chi_a(z_L)d\chi_a(z_R)\), where

$$
d\chi_a(z)=\frac{w_a(z)}{f_a(1)}\,dz,
\quad
w_a(z)=z^{-1/2}e^{-\pi z}
\left[\cosh(2\pi\sqrt{az})-
\cosh(2\pi\sqrt{(a-2)z})\right],
\quad
f_a(y)=y^{-1/2}e^{\pi a/y}(1-e^{-2\pi/y}).
\tag{7}
$$

Let \(q_k\) be the orthonormal polynomials for \(\chi_a\), and let \(J^{(a)}\) denote their infinite Jacobi matrix for multiplication by \(z\). In the orthonormal basis \(q_p(z_L)q_q(z_R)\), \(p+q\leq n\), the matrix in (6) is precisely

$$
\frac12\Pi_n
\left(J^{(a)}\otimes I+I\otimes J^{(a)}\right)\Pi_n,
\tag{8}
$$

restricted to that total-degree subspace. Thus no scalar reduction, spin parity assumption or omission of mixed monomials is implicit in (6). This matrix provides a controlled formulation, but its smallest eigenvalue is only a necessary support bound; no multivariate truncated-moment sufficiency theorem is asserted.

## A Laguerre polynomial that detects a lower energy

The scalar marginal of (1) is

$$
\frac{d\rho_{a,E}}{dE}
=\frac{2\pi e^{-2\pi E}}{N_a}
\left[I_0(4\pi\sqrt{aE})
-2I_0(4\pi\sqrt{(a-1)E})
+I_0(4\pi\sqrt{(a-2)E})\right],
\qquad E>0.
\tag{9}
$$

For example, this follows by expanding the Laplace transform

$$
\int e^{-2\pi(y-1)E}\,d\rho_{a,E}(E)
=\frac{f_a(y)^2}{N_a}
$$

and using

$$
\int_0^\infty2\pi e^{-2\pi yE}I_0(4\pi\sqrt{bE})\,dE
=y^{-1}e^{2\pi b/y}.
$$

The last identity follows term by term from the positive power series of \(I_0\). The bracket in (9) is positive: it is a second finite difference of a function whose power series in its parameter has nonnegative second derivative. It is bounded above by \(I_0(4\pi\sqrt{aE})\), since \(I_0\) is increasing on the positive axis. As \(I_0(x)\leq e^x\), completing a square gives the global bound

$$
\frac{d\rho_{a,E}}{dE}
\leq C e^{2\pi a}e^{-\pi E},
\qquad
C=\frac{2\pi}{(1-e^{-2\pi})^2},
\tag{10}
$$

because \(4\pi\sqrt{aE}-\pi E\leq4\pi a\). This deliberately coarse global domination avoids a growing-degree saddle approximation.

Fix \(0<t<1\), put \(B=\pi t/(1-t)\), and define

$$
Q(E)=e^{-BE},
\qquad
P_n(E)=(1-t)\sum_{k=0}^n t^k L_k^{(0)}(\pi E).
\tag{11}
$$

The Laguerre generating function says that the corresponding infinite sum equals \(Q\). With \(R_n=Q-P_n\) and \(m=n+1\), orthogonality and the three-term recurrence give the exact errors

$$
\begin{aligned}
\int_0^\infty R_n(E)^2e^{-\pi E}\,dE
&=\frac{(1-t)t^{2m}}{\pi(1+t)},\\
\int_0^\infty E R_n(E)^2e^{-\pi E}\,dE
&=\frac{(1-t)^2t^{2m}}{\pi^2}
\left[\frac{2m}{1+t}+\frac1{(1+t)^2}\right].
\end{aligned}
\tag{12}
$$

For clarity, the recurrence used is

$$
xL_k(x)=(2k+1)L_k(x)-(k+1)L_{k+1}(x)-kL_{k-1}(x).
$$

Insert the coefficients \((1-t)t^k\mathbf1_{k\geq m}\) and sum their geometric series. The resulting sums converge with the extra factor \(k\), which also justifies the weighted \(L^2\) passage from finite sums in the second equation of (12).

The tilted norm is exact. Writing \(s=(1-t)^{-1}\),

$$
A_a:=\int Q^2\,d\rho_{a,E}
=s^{-1}
\left[\frac{1-e^{-2\pi/s}}{1-e^{-2\pi}}\right]^2
e^{-2\pi ta},
\tag{13}
$$

and differentiation of this explicit formula gives

$$
\frac{\int E Q^2\,d\rho_{a,E}}{A_a}
=\frac a{s^2}+\frac1{2\pi s}
+\frac{2e^{-2\pi/s}}{s^2(1-e^{-2\pi/s})}.
\tag{14}
$$

Equations (10)–(13) imply, with constants depending only on fixed \(t\),

$$
\frac{\|R_n\|_{L^2(\rho_{a,E})}^2}{A_a}
\leq C_t\exp[2\pi(1+t)a+2m\log t],
$$

and the same bound multiplied by \(C_t(m+1)\) for the \(E\)-weighted squared norm. If \(n/a\to\lambda>0\) and

$$
\lambda>\frac{\pi(1+t)}{-\log t},
\tag{15}
$$

both relative errors are exponentially small, including their polynomial prefactors. Cauchy–Schwarz in the ordinary and \(E\)-weighted spaces, followed by (14), now gives

$$
\frac1a
\frac{\int E P_n^2\,d\rho_{a,E}}
{\int P_n^2\,d\rho_{a,E}}
\longrightarrow(1-t)^2.
\tag{16}
$$

Take \(n=\lfloor(D-1)/2\rfloor\). Equations (6), (15) and (16) prove (4). If \(D/a\to\kappa\), choose \(t=e^{-4\pi/\kappa}\); the limiting relative squared-error exponent divided by \(a\) is then

$$
2\pi(1+t)+\kappa\log t=-2\pi(1-t)<0.
$$

This proves (3) for every fixed \(\kappa>0\). The argument is uniform over all competing measures in (2): the Rayleigh quotient uses only the fixed reference moments.

For a prescribed reference energy target \(0<\gamma<1\), choosing \(t=1-\sqrt\gamma\) yields the sufficient linear ratio

$$
\kappa>
\frac{2\pi(2-\sqrt\gamma)}{-\log(1-\sqrt\gamma)}
=\frac{4\pi}{\sqrt\gamma}+O(1)
\quad(\gamma\downarrow0)
\tag{17}
$$

to obtain the upper reference floor \(\gamma a+o(a)\). Thus the mechanism is sensitive to \(E\simeq12\epsilon a\), the energy scale relevant to Conjecture C, but only when all the reference moments are fixed.

## A positive full tensor quadrature

We first give an exact, degree-uniform comparison for the smallest Gaussian quadrature node of the chiral measure (7). Put \(b=a-2>0\). The positive-mixture identity

$$
w_a(z)=\pi\int_b^a
t^{-1/2}e^{-\pi z}\sinh(2\pi\sqrt{tz})\,dt
$$

implies the logarithmic derivative bound

$$
\frac{d}{dz}\log w_a(z)
>\pi\left(\sqrt{\frac bz}-1\right),
\qquad z>0.
\tag{18}
$$

Indeed each positive integrand has score

$$
\pi\left[\sqrt{\frac tz}\coth(2\pi\sqrt{tz})-1\right],
$$

and the score of a positive mixture is the weighted mean of its scores.

For any \(s>0\), compare with a Gaussian density \(G\) on the real line having

$$
m=b(3s-2s^{3/2}),\qquad
\sigma^2=\frac{2bs^{3/2}}\pi.
\tag{19}
$$

Writing \(u=z/(bs)\), equation (18) gives

$$
\frac d{dz}\log\frac{w_a(z)}{G(z)}
>\frac{\pi}{2\sqrt s}
\left(u+\frac2{\sqrt u}-3\right)\geq0.
\tag{20}
$$

The last inequality follows by minimizing the bracket over \(u>0\).

Here is the zero comparison, including the difference of supports. For a differentiable weight family \(w_\theta\), let \(p_n\) be its monic orthogonal polynomial, \(x_i\) a simple zero, \(q_i(z)=p_n(z)/(z-x_i)\), and \(H_\theta=\partial_\theta\log w_\theta\). Differentiating orthogonality yields

$$
x_i'(\theta)=
\frac{\int(z-x_i)
[H_\theta(z)-H_\theta(x_i)]q_i(z)^2w_\theta(z)\,dz}
{\int q_i(z)^2w_\theta(z)\,dz}.
\tag{21}
$$

For example, pair the derivative of \(p_n\) with \(q_i\), use \(\dot p_n(x_i)=-p_n'(x_i)\dot x_i\), and subtract the zero integral \(H_\theta(x_i)\int p_nq_iw_\theta\). Increasing \(H_\theta\) therefore moves every ordered zero right.

First use \(w_\theta(z)=G(z)e^{-\theta\max(-z,0)}\) on the real line. Its score is continuous and nondecreasing, and all parameter derivatives of moments are locally dominated by Gaussian moments. As \(\theta\to\infty\), dominated convergence gives the Gaussian restricted to \(z>0\). Its moment matrices remain positive definite; hence the monic polynomials and their ordered zeros converge. Truncation at zero can only move the Gaussian zeros right.

Next interpolate on \(z>0\) with \(G^{1-\theta}w_a^\theta\), \(0\leq\theta\leq1\). Equation (20) and (21) move every zero right again. The necessary moment derivatives are dominated even at the endpoints: \(w_a(z)\asymp_a z^{1/2}\) near zero, its tail is exponential, and \(\log(w_a/G)=O_a(z^2)\) at infinity. Multiplication by any fixed polynomial is therefore integrable throughout this interpolation. This proof is carried out separately for every \(a,n\) and leaves no fixed-degree asymptotic assumption.

For the full Gaussian, the \(n\)-dimensional Jacobi matrix has diagonal \(m\) and off-diagonal entries \(\sigma\sqrt k\), \(1\leq k\leq n-1\). A row-sum bound puts its smallest eigenvalue at least \(m-2\sigma\sqrt{n-1}\). The smallest chiral Gaussian quadrature node \(z_{\min}^{(n)}\) consequently satisfies

$$
z_{\min}^{(n)}
\geq b(3s-2s^{3/2})
-2\sqrt{\frac{2b(n-1)s^{3/2}}\pi}.
\tag{22}
$$

If \(0<(n-1)/b<\pi/4\), let \(r\in(1/2,1)\) solve

$$
\frac{n-1}{b}=2\pi r(1-r)^2.
$$

The choice \(s=r^2\) in (22) gives

$$
z_{\min}^{(n)}\geq b r^2(2r-1)>0.
\tag{23}
$$

The endpoint \(n=1\) follows with \(r=1\). Ordinary Gaussian quadrature has positive weights and integrates every polynomial through degree \(2n-1\) exactly: divide by its degree-\(n\) orthogonal polynomial, then interpolate the remainder; the weight at a node equals the integral of its squared cardinal polynomial and is positive.

Take \(n=\lfloor D/2\rfloor+1\) and tensor two such rules. Every degree-\(D\) polynomial in \(E,J\) becomes a polynomial in \(z_L,z_R\) with each separate degree at most \(D\leq2n-1\). Thus the tensor rule matches the entire moment vector in (2). At each node,

$$
E=\frac{z_L+z_R}2\geq z_{\min}^{(n)},
\qquad
E>|J|=\frac{|z_L-z_R|}2.
$$

Passing to \(D/a\to\kappa<\pi/2\) in (23) proves (5).

## Integer spin and the actual crossing cone

The localizer (6) is nonnegative on every spin line above its energy cutoff, so its reference upper bound applies without change to integer-spin competitors. The quadrature nodes have spins \((z_i-z_j)/2\), which are generally real. Rounding these spins, or rounding their physical multiplicities, would require a new quantitative positivity and Jacobian argument at \(D\asymp a\). The small linear constant in [growing-jet-route.md](growing-jet-route.md) supplies no such estimate at \(\kappa\) of order one. The real-spin lower bound is not silently promoted to a \(T\)-exact spectrum.

There is a separate distinction on the upper side. Define

$$
H_{pq}(E,J)=L_p^{(-1/2)}(2\pi(E+J))
L_q^{(-1/2)}(2\pi(E-J)).
$$

The actual degree-\(D\) crossing equations fix the moments of these polynomials only when \(p+q\) is odd, with no symmetrization in \(p,q\). For the normalization (1), their prescribed moments are

$$
\int H_{pq}\,d\mu
=-\frac{\mathcal V_{H_{pq}}(a)}{(1-e^{-2\pi})^2},
\quad
\mathcal V_H(a)=H(-a,0)
-e^{-2\pi}[H(1-a,1)+H(1-a,-1)]
+e^{-4\pi}H(2-a,0).
\tag{24}
$$

Here \(d\mu=N_a^{-1}\sum d_\alpha e^{-2\pi E_\alpha}\delta_{(E_\alpha,J_\alpha)}\) for a physical spectrum. Its constant moment and the other even rows are not fixed by (24). The reference measure is one particular completion of those free moments.

In a finite moment formulation of actual crossing, both the Gram matrix and the \((E-G)\)-localizer matrix contain these unknown even moments. The proof of (3) instead evaluates every entry at its reference value. Equivalently, the polynomial \((E-G)P_n(E)^2\) used above generally has a nonzero even Laguerre projection. Its fixed-reference expectation cannot be inferred from crossing.

A genuine finite-jet upper certificate must lie in the odd span of (24), have positive vacuum action, and be nonnegative on all rays

$$
J\in\mathbb Z,\qquad E\geq G,\qquad E>|J|-a.
\tag{25}
$$

Determining the admissible even-moment completion, or producing an odd polynomial with a controlled sign on (25), remains the missing mechanism for turning this reference transition into an actual upper certificate. For the explicit polynomial used above, the direct odd projection has the wrong vacuum sign, as the next calculation shows.

### Failure of the direct odd projection

Let \(\mathscr S\) be the scalar polynomial involution defined by

$$
\mathscr S L_m^{(0)}(4\pi E)=(-1)^mL_m^{(0)}(4\pi E).
$$

Thus \(H-\mathscr SH\) belongs to the full odd crossing span. Put \(r=e^{-2\pi}\), and regard \(\mathcal V\) from (24) as a functional on scalar polynomials. The exact reference identity is

$$
\mathcal V_{\mathscr SH}(a)
=(1-r)^2\int H\,d\rho_{a,E}.
\tag{26}
$$

One direct verification uses the Laguerre generating series. Its integral against the unnormalized scalar canonical density is

$$
(1-z)^{-1}f_a\left(\frac{1+z}{1-z}\right)^2
=(1+z)^{-1}
\sum_{j=0}^2 c_j
\exp\left[-2\pi(j-a)\frac{1-z}{1+z}\right],
\qquad(c_0,c_1,c_2)=(1,-2,1).
$$

Expanding the right side by the same generating function gives \(e^{2\pi a}\sum_m(-z)^m\mathcal V_{L_m^{(0)}(4\pi E)}(a)\). This proves (26) coefficientwise near \(z=0\) and hence for every finite polynomial, including degrees depending on \(a\).

Use \(P_n\) from (11), with a fixed \(t\) satisfying (15), and put

$$
H(E)=(E-G)P_n(E)^2,
\qquad 0\leq G=O(a).
$$

On \(E<0\), the Laguerre monomial expansion shows \(P_n(E)\geq1-t\) and \(P_n'(E)\leq0\). Therefore \(A_j=-H(j-a)\), \(j=0,1,2\), are positive for \(a>2\) and obey \(A_0\geq A_1\geq A_2\). The vacuum has the bound

$$
\mathcal V_H(a)
=-A_0+2rA_1-r^2A_2
\leq-(1-2r)(a+G)(1-t)^2.
\tag{27}
$$

By (12)–(16), the integral on the right of (26) is \(O(a)e^{-2\pi ta}\). Consequently

$$
\mathcal V_{H-\mathscr SH}(a)<0
$$

for sufficiently large \(a\). At the same time \(H\) has degree \(2n+1\) and positive leading coefficient. Since \(\mathscr S\) acts by a minus sign on the highest degree of an odd-degree polynomial, \(H-\mathscr SH\) also has positive leading coefficient. Changing its overall sign to repair the vacuum therefore makes it negative on the large-\(E\) tail. Neither orientation gives an upper certificate on (25). This is a proved failure of this direct projection, not a claim about every odd completion or every linear-order functional.

## Source and verification

The Laguerre normalization, generating series, orthogonality and recurrence were checked against the [NIST DLMF generating function 18.12.13](https://dlmf.nist.gov/18.12.E13), [orthogonality table 18.3.1](https://dlmf.nist.gov/18.3), and [recurrence section 18.9](https://dlmf.nist.gov/18.9). The inspected DLMF release was version 1.2.7, dated 15 June 2026; accessed 12 September 2026. The exact tail sums and reference-measure estimates above are derived here.

The zero-motion identity is a form of Markov's theorem. The primary proof and hypotheses were checked in [Castillo–Costa–Rafaeli, *On Markov's theorem on zeros of orthogonal polynomials revisited*, Coimbra preprint 17–43](https://www.mat.uc.pt/preprints/ps/p1743.pdf), received 2 November 2017, Theorem 1.1 and equation (3.1). Equations (18)–(23) include the comparison proof and support passage needed for the present weights.

The scalar marginal, Laguerre weighted-tail identities, exact tilted mean and every-linear-ratio threshold received an independent derivation and a further algebraic review. The chiral-energy score inequality, Gaussian comparison, support passage, tensor degree count and optimized node bound were independently checked. The lead read the complete main argument, and a separate full-artifact reviewer accepted it with an additional independent check of (9)–(17). The direct odd-projection calculation received a separate coefficientwise Fourier and vacuum-sign review; the full-artifact reviewer then read and accepted its written insertion, including the growth and scope hypotheses. No mathematical correction was required. The artifact checker passed the selected Markdown and relative links, all 11 fixed input hashes, seven retained Python syntax checks and thirteen JSON parses. No numerical optimization, uncontrolled derivative asymptotic, varying-weight equilibrium assumption or integer-spin interpolation assertion is used.
