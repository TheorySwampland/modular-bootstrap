# Resolvent norm and inverse-energy interface

The positive window-resolvent measure does define an explicit entire-function Hilbert space, with an exact reproducing kernel and sampling norm. Its sampling weights are reciprocal derivative weights, rather than the positive residues themselves. This space is a proper subspace of the generic compact-band function class at the window's critical bandwidth: the positive-zero product gives a nonzero square-integrable function that vanishes at every resolvent node.

There is also an exact obstruction to controlling the full modular inverse energy by radial source data. A six-atom source can annihilate every radial test, every ordinary row mass, and the scalar square-root moment while retaining strictly positive inverse energy. These statements do not exclude a bound for the particular transported MWK source. They identify the extra restrictions such a bound must use.

The unit's [entry](../ENTRY.md) was reread in full on 2026-10-20. The accepted inputs are the [positive resolvent](resolvent-orthogonality.md), [actual-node sampling theorem](resolvent-sampling.md), [global zero theorem](real-zero.md), and the canonical kernel and positive inverse in [Section 3](../input/paper/sections/03-local-repair.tex). No earlier result or numerical certificate is rechecked here.

## Entire Cauchy space

At one fixed sufficiently large \(a\), retain the actual positive measure

\[
\mu_a=\sum_{n\ge1}h_{n,a}\delta_{p_{n,a}},
\qquad
h_{n,a}=\beta^{-1}(1+O(a^{-1}))>0,
\qquad
p_{n,a}\asymp1+(n/a)^2,
\tag{1}
\]

where \(\beta=9/25\). Its Stieltjes transform is

\[
F_a(z)=\sum_{n\ge1}\frac{h_{n,a}}{p_{n,a}-z}.
\tag{2}
\]

The zeros \(p_{n,a}>p_0=21/5\) are simple. Since \(\sum_n p_{n,a}^{-1}<\infty\), the real entire product

\[
\mathcal A_a(z)=\prod_{n\ge1}\left(1-\frac z{p_{n,a}}\right)
\tag{3}
\]

converges normally. Define the Hilbert space

\[
\mathscr D_a=
\left\{
G(z)=\mathcal A_a(z)
\sum_{n\ge1}\frac{h_{n,a}c_n}{p_{n,a}-z}
:\ \sum_nh_{n,a}|c_n|^2<\infty
\right\},
\qquad
\|G\|_{\mathscr D_a}^2=\sum_nh_{n,a}|c_n|^2.
\tag{4}
\]

The Cauchy series converges locally uniformly away from its poles by Cauchy–Schwarz and \(\sum_nh_{n,a}|p_{n,a}-z|^{-2}<\infty\). Multiplication by \(\mathcal A_a\) removes all poles. The coefficients are unique, since

\[
G(p_{n,a})
=-h_{n,a}c_n\mathcal A_a'(p_{n,a}).
\tag{5}
\]

In particular, (4) is a complete Hilbert space of entire functions with continuous point evaluations. Its exact reproducing kernel is

\[
\boxed{
\mathscr K_a(z,w)
=\mathcal A_a(z)\overline{\mathcal A_a(w)}
\sum_{n\ge1}
\frac{h_{n,a}}
{(p_{n,a}-z)(p_{n,a}-\overline w)}.
}
\tag{6}
\]

The apparent singularities at nodes are removable. Formula (5) gives the sampling norm

\[
\boxed{
\|G\|_{\mathscr D_a}^2
=\sum_{n\ge1}
\frac{|G(p_{n,a})|^2}
{h_{n,a}|\mathcal A_a'(p_{n,a})|^2}.
}
\tag{7}
\]

Thus the weights \(h_{n,a}\) are positive Cauchy residues. They are not the sampling weights for entire functions in this realization. Those weights are \(1/(h_{n,a}|\mathcal A_a'(p_{n,a})|^2)\).

This construction also has the de Branges zero-division property, directly. If \(G(w)=0\) at a nonreal \(w\), then

\[
\frac{z-\overline w}{z-w}G(z)
=\mathcal A_a(z)\sum_n
\frac{h_{n,a}c_n}{p_{n,a}-z}
\frac{p_{n,a}-\overline w}{p_{n,a}-w}.
\tag{8}
\]

Every coefficient multiplier on the right has modulus one. The operation therefore preserves the norm. Complex conjugation preserves the norm as well. Equivalently, \(\mathcal B_a=\mathcal A_aF_a\) is entire and
\(\operatorname{Im}F_a(z)>0\) in the upper half-plane, so
\(\mathcal A_a-i\mathcal B_a\) is a Hermite–Biehler function. The usual de Branges kernel agrees with (6) up to its conventional factor of \(\pi\).

This is an exact Hilbert-space construction from the actual infinite measure, with no continuous surrogate. It does not yet identify \(\mathscr D_a\) with a modular inverse-response space.

## Critical sampling has a nonzero null function

Let \(B=\beta a\), \(d=1/40\), \(c=51/200\), and put

\[
\Omega=4\pi\sqrt{\beta d}=\frac{\pi}{\delta},
\qquad
t_{n,a}=a\sqrt{p_{n,a}-p_0},
\qquad
\mathscr A_a(t)=\mathcal A_a\!\left(p_0+(t/a)^2\right).
\tag{9}
\]

The actual nodes have spacing \(\delta\) up to bounded discrepancy. The accepted sampling theorem gives a lower frame bound strictly below \(\Omega\). At the critical bandwidth \(\Omega\), the following explicit obstruction occurs:

\[
\mathscr A_a(\pm t_{n,a})=0
\quad\text{for every }n,
\qquad
0<\|\mathscr A_a\|_{L^2(\mathbb R)}<\infty,
\tag{10}
\]

and \(\mathscr A_a\) is entire of exponential type \(\Omega\).

Here is the required integrability argument. In the accepted factorization,

\[
\widetilde v_B(E)
=C(B)\,E\,\mathsf H_B(E)
\prod_{n\ge1}\left(1-\frac E{E_n(B)}\right),
\qquad
k=\deg\mathsf H_B\le68,
\tag{11}
\]

the polynomial contains the two nonzero origin zeros and every nonreal zero. For all sufficiently large \(B\), one also has

\[
k\ge34.
\tag{12}
\]

To see this lower bound, use the already established locally uniform characteristic limit in [the origin-contour analysis, equation (14)](rational-pole.md):

\[
P(u)=u^{67}-\alpha_0u^{66}+\alpha_0u-1,
\qquad
\alpha_0=\frac{67}{65}.
\tag{13}
\]

Its nontrivial unit-circle roots are simple. With \(r=65/67\), their equation is
\(u^{66}=(u-r)/(1-ru)\). On \(u=e^{i\theta}\), the phase difference is strictly increasing for \(0<\theta<2\pi\). At \(\theta=\pi/2\), the argument of
\((i-r)/(1-ri)\) lies strictly between \(\pi/2\) and \(\pi\). Thus the phase difference lies between \(32\pi\) and \(32.5\pi\), and there are exactly sixteen nontrivial roots in the upper right quadrant. Their conjugates give sixteen more in the lower right quadrant.

The locally uniform limit and Rouché's theorem produce thirty-two corresponding nonreal window zeros, using \(E=B(1-u^2)\). This map is injective in the right half-plane. Together with the two origin zeros, they prove (12). Only this lower count is needed; no exact classification of every exceptional zero is asserted.

Under \(E=B+(d/a)t^2\), the Bessel argument in \(\widetilde v_B\) is \(\Omega t\). Its explicit formula is a polynomial of degree at most \(66\) in \(t\) times \(J_{34}(\Omega t)/(\Omega t)^{34}\), plus another such polynomial times \(J_{33}(\Omega t)/(\Omega t)^{33}\). At fixed \(a\), the real Bessel asymptotic therefore gives

\[
|\widetilde v_B(B+(d/a)t^2)|
\le C_a(1+|t|)^{65/2}.
\tag{14}
\]

The product \(\mathcal A_a\), after the affine energy change, differs from \(\widetilde v_B/(E\mathsf H_B)\) by a nonzero constant. Consequently

\[
|\mathscr A_a(t)|
\le C_a(1+|t|)^{61/2-2k}
\le C_a(1+|t|)^{-75/2}
\quad(|t|\text{ sufficiently large}).
\tag{15}
\]

The same explicit Bessel formula gives an entire exponential-type bound
\(C_a(1+|t|)^{M_a}e^{\Omega|\operatorname{Im}t|}\); division by the finite polynomial does not change the exponential type. The leading Bessel term has nonzero coefficient, so the type is exactly \(\Omega\). These bounds prove (10). They also give Fourier support in \([-\Omega,\Omega]\): the standard contour-shift argument against smooth Fourier tests supported outside that interval applies to this entire polynomial-growth bound.

It follows that no positive weights on these nodes can give a lower sampling bound for the whole critical Paley–Wiener space. Even the unweighted sample sum of \(\mathscr A_a\) is exactly zero. This does not contradict the accepted strict-bandwidth theorem.

There is no contradiction with (7), either. The product \(\mathcal A_a\) itself is not an element of \(\mathscr D_a\): its sample values all vanish, so (5) would force every coefficient to vanish. Thus the entire Cauchy space carries an additional restriction beyond critical bandwidth. Establishing that restriction for actual inverse responses is a separate obligation.

## Actual inverse-response kernel

Write \(\mathcal H_\Omega=L^2(\Omega_B,d\omega)\) and \(P_\Omega=I+R_\Omega>0\). For a physical input point \(z=(E,J)\), put

\[
r_z=(R\delta_z)_\Omega.
\]

The exact kernel for the first inverse-energy term is

\[
\boxed{
\mathcal K_\Omega(z,z')
=\langle r_z,P_\Omega^{-1}r_{z'}\rangle_{\mathcal H_\Omega}.
}
\tag{16}
\]

For finite signed sources \(\nu\), all these integrals are ordinary convergent integrals and

\[
\|P_\Omega^{-1/2}(R\nu)_\Omega\|^2
=\iint\mathcal K_\Omega(z,z')\,d\nu(z)\,d\nu(z').
\tag{17}
\]

The normalized threshold contribution adds the separate positive kernel
\(Q(\theta)\zeta_\Omega(z)\overline{\zeta_\Omega(z')}\). It cannot cancel (17).

A proposed upper comparison with a model kernel must therefore be a positive-semidefinite kernel inequality on the allowed source class. Pointwise bounds on individual entries, or control of one scalar observable, do not imply that inequality. In the asymptotic application, the comparison constant must also have the required subexponential or explicitly controlled exponential rate.

For scalar output, the exact decomposition is

\[
(Rf)_0(e)=(Qf)_0(e)+12\sqrt e\,m_g(f),
\qquad
m_g(f)=\int\sqrt E\,f_0(E)\,d\omega_0(E).
\tag{18}
\]

The first term is entire in \(e\); the second is an explicit square-root term. An exact identification of the whole scalar response with an entire space such as \(\mathscr D_a\) must remove or separately include that rank-one coordinate. Restricting to \(m_g(f)=0\) removes this particular mismatch, but does not establish the remaining identification.

## Full-spin energy is not controlled by radial data

The failure persists after both elementary moment constraints used by the polynomial transport are imposed. Take \(B\ge16\), and define

\[
\sigma=\delta_4-2\delta_9+\delta_{16},
\qquad
\nu_0=\sigma,\qquad
\nu_1=-\sigma,\qquad
\nu_J=0\quad(J\notin\{0,1\}).
\tag{19}
\]

All input points are physical and lie in \(\Omega_B\). For every radial test \(F(E)\),

\[
\sum_J\int F(E)\,d\nu_J(E)=0.
\tag{20}
\]

Moreover,

\[
\nu_J(1)=0\quad\text{for every }J,
\qquad
m_g(\nu)=2-6+4=0.
\tag{21}
\]

Nevertheless the inverse energy is strictly positive. At scalar output \(e\downarrow0\), the canonical cosine kernel gives

\[
Q_{0,J}(e,E)
=-8\pi^2 eE
\sum_{m\ge1}\frac{S(0,J;m)}{m^3}
+O_E(e^2).
\tag{22}
\]

The expansion is justified termwise by the absolutely summable remainder; the finitely many input energies keep its bound uniform here. Since

\[
S(0,0;m)=\varphi(m),\qquad
S(0,1;m)=\mu(m),
\]

the elementary divisor-series identities give

\[
\sum_m\frac{\varphi(m)}{m^3}
=\frac{\zeta(2)}{\zeta(3)},
\qquad
\sum_m\frac{\mu(m)}{m^3}
=\frac1{\zeta(3)}.
\tag{23}
\]

Using \(\int E\,d\sigma=2\) and (21), one obtains

\[
\boxed{
(R\nu)_0(e)
=-16\pi^2\frac{\zeta(2)-1}{\zeta(3)}\,e+O(e^2)
\ne0.
}
\tag{24}
\]

Thus \((R\nu)_\Omega\ne0\), and strict positivity of \(P_\Omega^{-1}\) proves

\[
\|P_\Omega^{-1/2}(R\nu)_\Omega\|^2>0.
\tag{25}
\]

Every norm formed solely from radial source observations vanishes on (19), including any scalar-window residue or interpolation data formed by pairing a function of \(E\) with the spin-summed source. Adding all ordinary row masses and the scalar square-root moment still gives zero. Consequently none of those data can universally dominate the full inverse energy.

This example concerns an arbitrary signed physical source. It does not show that the particular MWK clearing source and its actual transport contain this invisible direction, nor that a source-specific estimate fails. Such an estimate must use additional information about their spin dependence.

## Remaining interface

The scalar Padé square error already has the Christoffel extremal interpretation recorded in [the error-rate analysis](pade-error-rate.md). It is a norm in a weighted polynomial space built from \(\mu_a\); it controls the one logarithmic-derivative window for which the Stieltjes representation was derived.

An upgrade to the actual inverse needs two additional inputs: a source-specific treatment of angular directions, and an embedding of the relevant radial response class into the appropriate entire Cauchy space, including its sampling weights and finite extra coordinates. The critical sample-null function proves that matching bandwidth alone does not establish this embedding. The six-atom example proves that radial data and the stated elementary moments cannot establish a universal full-spin bound. Neither conclusion rejects a more restrictive bridge for the actual transported source, and neither changes the current physical gap bracket.
