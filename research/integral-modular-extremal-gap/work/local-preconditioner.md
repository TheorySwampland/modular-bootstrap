# Local preconditioner

Every local diffusion generator commuting with the modular Fourier and phase operators is a constant drift and diffusion along Lorentz boosts. Requiring a differentiable analytic action that fixes the canonical vacuum makes that generator zero. This rules out a precise family of global positive preconditioners, including its modular Doob transforms. It does not classify general positive nonlocal kernels, and it gives no new bound on $\gamma_{\mathbb Z}$.

The [entry](../ENTRY.md) was reread for this batch. The exact operator interface and its distinction between a real Markov kernel and an analytic polar action are in [global preconditioner](global-preconditioner.md). The new result here solves the local generator equations, rather than assuming a classification of the full modular commutant.

## Generator theorem

Put

$$
Q(x,y)=x^2-y^2,\qquad
(\mathcal T f)(x,y)=e^{\pi iQ(x,y)}f(x,y),
$$

$$
(\mathcal F_Qf)(\xi,\eta)
=\int_{\mathbb R^2}e^{-2\pi i(x\xi-y\eta)}f(x,y)\,dx\,dy,
\qquad
\mathcal B=y\partial_x+x\partial_y.
$$

Consider a real differential operator

$$
Lf=\sum_{i,j=1}^2 a_{ij}(r)\partial_i\partial_jf
+\sum_{i=1}^2 b_i(r)\partial_if,
\qquad r=(x,y),
\tag{1}
$$

where $a=a^T$ is positive semidefinite and the coefficients are $C^3$. Assume the coefficients have sufficient growth control for $L:\mathcal S\to\mathcal S'$ and its polynomial commutators to be defined. Suppose

$$
L\mathcal F_Q=\mathcal F_QL,\qquad
L\mathcal T=\mathcal TL
\tag{2}
$$

on Schwartz tests, with the first identity interpreted distributionally.

**Theorem.** There are constants $c\ge0$ and $\beta\in\mathbb R$ such that

$$
\boxed{L=c\mathcal B^2+\beta\mathcal B.}
\tag{3}
$$

The constants may depend on the central charge. If $L$ also respects each separate sign reflection, as an operator on the separately even primary lift should, then $\beta=0$.

### Polynomial coefficient

A differential operator of order at most two satisfies

$$
[M_i,[M_j,[M_k,L]]]=0,
\qquad M_1f=xf,\quad M_2f=yf.
$$

Fourier conjugation turns coordinate multiplication into a nonzero constant multiple of the corresponding derivative. The first identity in (2) therefore gives

$$
[\partial_i,[\partial_j,[\partial_k,L]]]=0.
$$

Expanding this differential operator shows that all third partial derivatives of every coefficient in (1) vanish. Consequently all $a_{ij}$ and $b_i$ are polynomials of total degree at most two. This step is why no polynomial ansatz has to be assumed initially.

### Phase constraint

The first-derivative part of

$$
e^{-\pi iQ}L(e^{\pi iQ}f)-Lf
$$

is $2\pi i(a\nabla Q)\cdot\nabla f$. Hence

$$
a\nabla Q=0.
\tag{4}
$$

Its remaining zeroth-order part then gives $LQ=0$. Writing

$$
a=\begin{pmatrix}A&B\\B&C\end{pmatrix},
$$

equation (4) says

$$
Ax=By,\qquad Bx=Cy.
$$

Polynomial divisibility, together with the degree bound, forces

$$
a=c
\begin{pmatrix}
y^2&xy\\xy&x^2
\end{pmatrix},
\tag{5}
$$

with constant $c$. Positive semidefiniteness makes $c\ge0$. The equation $LQ=0$ becomes

$$
xb_1-yb_2=c(x^2-y^2).
$$

Another polynomial divisibility argument gives

$$
b=c(x,y)+q(x,y)(y,x),\qquad
q(x,y)=\beta+ux+vy.
$$

Thus

$$
L=c\mathcal B^2+(\beta+ux+vy)\mathcal B.
\tag{6}
$$

### Fourier constraint

The Lorentz vector field commutes with $\mathcal F_Q$. Moreover,

$$
\mathcal F_QM_x\mathcal F_Q^{-1}
=\frac{i}{2\pi}\partial_x,\qquad
\mathcal F_QM_y\mathcal F_Q^{-1}
=-\frac{i}{2\pi}\partial_y.
$$

Conjugating the last term of (6) therefore replaces

$$
(ux+vy)\mathcal B
\quad\text{by}\quad
\frac{i}{2\pi}(u\partial_x-v\partial_y)\mathcal B.
$$

The left expression is first order. The second-order symbol of the right expression is proportional to

$$
(u\zeta_x-v\zeta_y)(y\zeta_x+x\zeta_y).
$$

It vanishes identically only when $u=v=0$. This proves (3). Either separate sign reflection conjugates $\mathcal B$ to $-\mathcal B$, which proves the last assertion.

## Polar obstruction

For $a>2$, the canonical vacuum functional is

$$
\nu_a=
\bigl(\epsilon_{i\sqrt a}-\epsilon_{i\sqrt{a-2}}\bigr)
\otimes
\bigl(\epsilon_{i\sqrt a}-\epsilon_{i\sqrt{a-2}}\bigr),
\qquad
\epsilon_z(f)=\frac{f(z)+f(-z)}2.
\tag{7}
$$

It is supported at finitely many distinct nonreal points. The vector $(y,x)$ is nonzero at every one of them.

**Corollary.** Suppose a Markov semigroup $A_t$ has a generator satisfying the theorem. Suppose its action on polynomial-times-Gaussian entire tests has an analytic polar extension, differentiable at $t=0$, with

$$
\nu_a(A_tf)=\nu_a(f)
\tag{8}
$$

for all such tests and all sufficiently small $t\ge0$. Then $c=\beta=0$.

Indeed, differentiating (8) gives $\nu_a(Lf)=0$. At a chosen point in the finite support of $\nu_a$, polynomial-times-Gaussian tests can prescribe an arbitrary finite jet while making the jets through order two vanish at all the other support points. This is finite polynomial Hermite interpolation; the Gaussian factor is nonzero at every point. Prescribe zero gradient and a Hessian whose contraction with $(y,x)(y,x)^T$ is nonzero. Equation (3) then forces $c=0$. Prescribing a gradient with nonzero contraction against $(y,x)$ next forces $\beta=0$.

The argument uses the analytic action on the full Gaussian test algebra. If the operator is formulated only after separate even projection, its required sign symmetry already removes $\beta$, and an even version of the same second-jet test removes $c$.

This is a generator-level result. Fixing the vacuum only at one isolated time, without an analytic semigroup law or a differentiable polar action at zero, is not the hypothesis of the corollary.

## Analytic failure of boost diffusion

There is also a direct reason why the nonzero diffusion cannot supply the analytic interface. The Markov semigroup generated by (3) is explicitly

$$
(A_tf)(r)=
\mathbb E\,f(B_{S_t}r),\qquad
B_s=
\begin{pmatrix}
\cosh s&\sinh s\\
\sinh s&\cosh s
\end{pmatrix},
\qquad
S_t=\beta t+\sqrt{2c}\,W_t,
\tag{9}
$$

where $W_t$ is a standard real Brownian motion. This formula follows by differentiating the Lorentz flow; its coefficients give the globally defined linear stochastic differential equation associated with (3).

For $c>0$, this kernel also fails the uniform positive-gap support condition: a real scalar input $(z,z)$ with energy $E_0>0$ is sent to energies $E_0e^{2S_t}$ with support all of $(0,\infty)$. This is a kernel-level statement about its allowed inputs, not an assumption that every admissible spectrum contains a scalar primary.

Let $f(r)=e^{-\pi|r|^2}$ and restrict the input to the real null ray $r=(z,z)$. Then

$$
(A_tf)(z,z)=
\mathbb E\,e^{-2\pi z^2e^{2S_t}}.
$$

It is smooth at $z=0$. The coefficient of $z^{2n}$ in its formal Taylor series is

$$
\frac{(-2\pi)^n}{n!}
\exp(2n\beta t+4cn^2t).
\tag{10}
$$

For $c>0$ and $t>0$, these coefficients have zero radius of convergence. Thus $A_tf$ has no holomorphic extension to a neighborhood of the real origin, although $f$ is an entire Gaussian. The natural positive integral in (9) also diverges at every nonzero imaginary point on this ray:

$$
\mathbb E\,e^{+2\pi\rho^2e^{2S_t}}=\infty,
\qquad \rho>0.
$$

Therefore Brownian boost averaging does not act on the common entire Gaussian polar domain used by the canonical vacuum. A separately chosen continuation around a singularity would not establish that domain or the vacuum-fixing identity. The preceding polar corollary remains the relevant obstruction even when a different differentiable analytic realization is proposed.

## Doob transform

For a positive smooth function $h$, the conservative Doob transform of (3) is

$$
L^hf
=h^{-1}L(hf)-h^{-1}fLh
=c\mathcal B^2f+
\bigl[\beta+2c\,\mathcal B(\log h)\bigr]\mathcal Bf.
\tag{11}
$$

If this transformed operator retains the hypotheses of the generator theorem, including both modular commutators, it must again equal $c\mathcal B^2+\widetilde\beta\mathcal B$ with constant $\widetilde\beta$. Thus a Doob factor cannot introduce a confining rapidity drift while retaining the full interface. The polar corollary then excludes every nonzero transformed generator as before.

## Compact rapidity kernel

There is a separate nonlocal rigidity statement which permits signed kernels and derivatives of measures. Let $\kappa$ be a compactly supported distribution in boost time and define its analytic action directly by

$$
(A_\kappa f)(r)=\langle\kappa(t),f(B_t r)\rangle.
\tag{12}
$$

The compact support makes this action well-defined on entire Gaussian tests, including at imaginary input points. Every such operator commutes with $\mathcal F_Q$ and $\mathcal T$, but it need not be positive. Let $P$ denote separate-even projection and let

$$
\kappa_{\rm e}=\frac{\kappa+\check\kappa}{2},
\qquad
\check\kappa(t)=\kappa(-t)
$$

in the distributional sense. On separately even inputs, the physical compression $PA_\kappa P$ is the compression of $A_{\kappa_{\rm e}}$.

**Proposition.** If $\nu_aA_\kappa=\nu_a$ on polynomial multiples of the physical Gaussian tests, then

$$
\kappa_{\rm e}=\delta_0,
\qquad
PA_\kappa P=P.
\tag{13}
$$

In particular, signed compact rapidity kernels do not provide a vacuum-fixing physical smoothing operator.

To prove this, first isolate the scalar part of the vacuum by multiplying tests by

$$
p(Q)=1-\frac{Q^2}{4}.
$$

The scalar terms of (7) have $Q=0$, while the two mixed terms have $Q=\pm2$. Multiplication by $p(Q)$ commutes with (12), since boosts preserve $Q$. Thus vacuum fixation implies fixation of the scalar part alone.

Write

$$
s_a=\frac12\log a,\qquad
s_b=\frac12\log(a-2),\qquad
\mu_a=\delta_{s_a}+\delta_{s_b}.
$$

The two imaginary null branches are $i e^s(1,\sigma)$, $\sigma=\pm1$. Boost time $t$ shifts their rapidities by $\sigma t$. Separate-even tests identify the two branches, so their scalar trace after applying $A_\kappa$ is described by $\kappa_{\rm e}*\mu_a$. Both atoms of $\mu_a$ have positive coefficients.

Consequently

$$
w=\kappa_{\rm e}*\mu_a-\mu_a
$$

is a compactly supported distribution satisfying

$$
\langle w(s),e^{2\pi y e^{2s}}\rangle=0,\qquad y>0,
\tag{14}
$$

by testing with $f_y(r)=e^{-\pi y(r_L^2+r_R^2)}$. The change of variable $u=e^{2s}$ pushes $w$ to a compactly supported distribution on $(0,\infty)$. Equation (14) is the vanishing of its entire Laplace transform on a real interval; hence $w=0$.

With Fourier convention $\widehat\mu(\xi)=\int e^{-i\xi s}\,d\mu(s)$,

$$
\widehat\mu_a(\xi)
=2e^{-i\xi(s_a+s_b)/2}
\cos\!\left(\frac{\xi(s_a-s_b)}2\right).
$$

Its real zero set is discrete. Therefore

$$
(\widehat\kappa_{\rm e}-1)\widehat\mu_a=0
$$

and continuity of $\widehat\kappa_{\rm e}$ give $\widehat\kappa_{\rm e}=1$ everywhere. This proves (13). No positivity assumption on $\kappa$ was needed.

The same cyclicity argument extends to a common bounded rapidity Fourier multiplier $m\in L^\infty(\mathbb R)$ if its imaginary-null-ray action is separately known to be the compatible distributional multiplier. Then the separately even effective multiplier

$$
m_{\rm e}(\xi)=\frac{m(\xi)+m(-\xi)}2
$$

must equal one almost everywhere. Branch-resolved compatible traces instead force $m=1$ almost everywhere. The required continuation is an extra hypothesis in that bounded-multiplier statement; it does not follow from a multiplier's boundedness on real rapidity space. Compact support in (12) avoids that additional trace-domain assumption.

## Scope

The theorem also covers any conservative finite-order local differential Markov generator whose coefficients and domain meet the stated regularity conditions: the positive maximum principle reduces a local differential generator to order at most two with positive semidefinite second-order coefficient. To see the order restriction directly, prescribe an arbitrarily signed derivative of order greater than two at a point while retaining a small negative quadratic term and a local maximum there. The maximum principle forces the coefficient of that higher derivative to vanish. A cutoff preserves the maximum and the prescribed jet.

The theorem does not cover jump kernels, nonlocal generators, operators defined only on a discrete spectral support, or a single isolated smoothing operator without a local semigroup. Nor does modular commutation alone imply that a general operator is a function of $\mathcal B$: the positive distributional lattice example in the preceding note remains a counterexample to that unrestricted claim.

The resulting direction is specific. A successful vacuum-preserving positive preconditioner must leave the local diffusion class and the compact common-rapidity convolution class. Charge-dependent local coefficients, smooth Doob factors, finite-order local generators and signed compact boost kernels cannot supply it. A genuinely different nonlocal construction must still prove its analytic polar action and cannot obtain that action merely from positivity on real momenta. Possibilities left open include kernels that couple different hyperbolic spin rows, orbit-dependent nonlocal kernels, or a non-semigroup operator outside these classes.
