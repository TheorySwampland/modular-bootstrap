# Spin-jump preconditioner

A positive modular preconditioner formed from finitely many smooth invertible jump maps cannot change the quadratic spin at all. The proof does not assume that its maps or coefficients are analytic. It uses analyticity of a finite Fresnel sum in the reciprocal modular time. A related result excludes spin-changing bistochastic kernels when both transition directions have suitable exponential moments.

These are operator obstructions, not a construction of an admissible spectrum or a new bound on $\gamma_{\mathbb Z}$. The [entry](../ENTRY.md) and [exact class](../input/59-integral-modular-extremal-gap.md) were read first. The operator interface is [global preconditioner](global-preconditioner.md); the complementary analysis after exact spin preservation is in [spin-preserving preconditioner](spin-preserving-preconditioner.md).

## Finite-map theorem

Write $r=(r_L,r_R)$ and set

$$
Q(r)=r_L^2-r_R^2,\qquad
(\mathcal F_Qf)(x)=\int_{\mathbb R^2}e^{-2\pi i(x_Lr_L-x_Rr_R)}f(r)\,dr,
\qquad
(\mathcal T_tf)(r)=e^{\pi itQ(r)}f(r).
\tag{1}
$$

Consider

$$
(Af)(x)=\sum_{j=1}^N p_j(x)f(\phi_j(x)),
\qquad
p_j(x)\ge0,\qquad
\sum_{j=1}^Np_j(x)=1.
\tag{2}
$$

Assume the following.

* Each $\phi_j:\mathbb R^2\to\mathbb R^2$ is a $C^\infty$ diffeomorphism.
* Each $p_j$ is $C^\infty$.
* The formula in (2) defines an operator $A:\mathcal S(\mathbb R^2)\to\mathcal S(\mathbb R^2)$.
* On this Schwartz domain,
    $$
    A\mathcal F_Q=\mathcal F_QA,
    \qquad
    A\mathcal T_1=\mathcal T_1A.
    \tag{3}
    $$

The domain assumption is explicit: smoothness of arbitrary diffeomorphisms alone would not imply preservation of the Schwartz space.

**Theorem.** Under these assumptions,

$$
A\mathcal T_t=\mathcal T_tA\qquad(t\in\mathbb R).
\tag{4}
$$

Consequently,

$$
p_j(x)>0\quad\Longrightarrow\quad Q(\phi_j(x))=Q(x).
\tag{5}
$$

Moreover, the incoming density is exactly one:

$$
\sum_{j=1}^N
\frac{p_j(\phi_j^{-1}(z))}
{|\det D\phi_j(\phi_j^{-1}(z))|}
=1.
\tag{6}
$$

Separate parity symmetry is not needed for this theorem. If only the physical compression $PAP$ is required to commute on separately even tests, where $P$ averages the four independent sign reflections, the same conclusion follows. Indeed, $P$ commutes with $\mathcal F_Q$ and $\mathcal T_t$. Thus $PAP$ commutes on the full Schwartz space whenever it commutes on the separately even subspace. If $H$ is the four-element sign-reflection group, its explicit formula is

$$
(PAPf)(x)=\frac1{16}
\sum_{\sigma,\tau\in H}\sum_{j=1}^N
p_j(\sigma x)f\bigl(\tau\phi_j(\sigma x)\bigr).
\tag{6a}
$$

This is another finite positive diffeomorphism sum satisfying the theorem's hypotheses. Since each reflection preserves $Q$, applying (5) to (6a), in particular to $\sigma=\tau=1$, proves the same spin-support conclusion for the original branches.

### Fresnel identity

Define

$$
U_s=\mathcal F_Q\mathcal T_s\mathcal F_Q^{-1},
\qquad s\in\mathbb R\setminus\{0\}.
$$

Its kernel is

$$
(U_sf)(x)=\frac1{|s|}
\int_{\mathbb R^2}
\exp\!\left(-\frac{\pi i}{s}Q(x-z)\right)f(z)\,dz.
\tag{7}
$$

To obtain (7), insert the Fourier kernels and complete the square in

$$
\int_{\mathbb R^2}
e^{\pi isQ(y)-2\pi i(x-z)^TDy}\,dy,
\qquad D=\operatorname{diag}(1,-1).
$$

The integral is understood as its tempered-distribution limit after inserting $e^{-\pi\varepsilon|y|^2}$ and letting $\varepsilon\downarrow0$. The one-dimensional factors have phases $e^{i\pi\operatorname{sgn}(s)/4}$ and $e^{-i\pi\operatorname{sgn}(s)/4}$, which cancel. Their product is $|s|^{-1}$ for either sign of $s$. Formula (7) is therefore an ordinary absolutely convergent integral when $f$ is Schwartz; no unregulated integration of a nondecaying test function is used.

Equation (3) implies $AU_n=U_nA$ for every nonzero integer $n$. Put

$$
\psi_j=\phi_j^{-1},
\qquad
b_j(z)=\frac{p_j(\psi_j(z))}
{|\det D\phi_j(\psi_j(z))|}.
\tag{8}
$$

For a compactly supported smooth test $f$, compare the two sides using (7), and on the right substitute $z=\phi_j(y)$. Each substitution is an ordinary integral over a compact set. Equality of the resulting continuous integral kernels gives

$$
\sum_{j=1}^Np_j(x)
e^{-\pi iQ(\phi_j(x)-z)/n}
=
\sum_{j=1}^Nb_j(z)
e^{-\pi iQ(x-\psi_j(z))/n}
\qquad(x,z\in\mathbb R^2).
\tag{9}
$$

The common factor $|n|^{-1}$ has canceled.

### Reciprocal-time continuation

Fix real $x,z$. Both sides of

$$
\sum_{j=1}^Np_j(x)e^{-\pi i\lambda Q(\phi_j(x)-z)}
=
\sum_{j=1}^Nb_j(z)e^{-\pi i\lambda Q(x-\psi_j(z))}
\tag{10}
$$

are entire functions of the complex variable $\lambda$. Equation (9) gives equality at $\lambda=1/n$ for every positive integer $n$. These points accumulate at the interior point $\lambda=0$, so the identity theorem proves (10) for every complex $\lambda$.

At $\lambda=0$, equation (10) yields (6), since $\sum_jp_j(x)=1$. In particular, $A$ preserves Lebesgue integrals of nonnegative tests and contracts $L^1$.

For any real $s\ne0$, choose $\lambda=1/s$ in (10) and restore the factor $|s|^{-1}$. This proves

$$
AU_s=U_sA.
\tag{11}
$$

One can first use compactly supported smooth tests. The identity then holds for every Schwartz test: the left Fresnel integral is dominated by $|s|^{-1}\|f\|_1$, while the right is absolutely integrable by (6). Alternatively, (10) can be integrated directly against any Schwartz test using these bounds.

Conjugating (11) by $\mathcal F_Q$ and using (3) proves (4); $t=0$ is automatic. This is the exact step where discrete modular commutation becomes commutation with the continuous phase group.

### Spin support

For a fixed $x$, equation (4) says that the finite positive measure

$$
K_x=\sum_{j=1}^Np_j(x)\delta_{\phi_j(x)}
$$

satisfies

$$
\bigl(e^{\pi itQ(z)}-e^{\pi itQ(x)}\bigr)K_x(dz)=0
\qquad(t\in\mathbb R).
\tag{12}
$$

If several maps have the same output, combine their positive weights. Each point with positive weight then satisfies $e^{\pi it[Q(z)-Q(x)]}=1$ for every real $t$, which forces $Q(z)=Q(x)$. This proves (5).

Commutation with $\mathcal T_1$ alone would allow $Q(z)-Q(x)\in2\mathbb Z$. The Fresnel argument removes every nonzero integer jump in the finite-map class.

## Exponential-moment extension

The finite sum is used only to make the two sides of (10) analytic at $\lambda=0$. The following extension makes the replacement hypothesis explicit.

Let $K_x(du)$ and $L_u(dx)$ be measurable probability kernels with

$$
dx\,K_x(du)=du\,L_u(dx).
\tag{13}
$$

Thus $K$ is bistochastic and $L$ is its reverse kernel relative to Lebesgue measure. The resulting operator

$$
(Af)(x)=\int f(u)K_x(du)
$$

contracts $L^1$, $L^2$ and $L^\infty$. Suppose it commutes with $\mathcal F_Q$ and $\mathcal T_1$ as bounded operators on $L^2$.

Assume that for almost every pair $(x,z)$ there is an $\varepsilon=\varepsilon(x,z)>0$ such that

$$
\int e^{\varepsilon|Q(u-z)|}K_x(du)<\infty,
\qquad
\int e^{\varepsilon|Q(x-v)|}L_z(dv)<\infty.
\tag{14}
$$

No uniform lower bound on $\varepsilon(x,z)$ is required.

**Proposition.** Under these assumptions,

$$
K_x\{u:Q(u)=Q(x)\}=1
\quad\text{for Lebesgue-almost every }x.
\tag{15}
$$

Indeed, comparing the bounded Fresnel kernels of $AU_n$ and $U_nA$ gives

$$
\int e^{-\pi iQ(u-z)/n}K_x(du)
=
\int e^{-\pi iQ(x-v)/n}L_z(dv)
\tag{16}
$$

for almost every $(x,z)$. This comparison is justified on $L^1\cap L^2$: both row integrals have modulus at most one, and (13) ensures $Af\in L^1$ when $f\in L^1$. Taking the intersection of the full-measure sets for the countably many positive integers $n$ gives one full-measure set on which all identities (16) hold.

For each pair in this set satisfying (14), replace $1/n$ by $\lambda$. Both integrals are holomorphic on the connected strip $|\operatorname{Im}\lambda|<\varepsilon/\pi$. The identity theorem again gives equality on the whole strip, hence for every real $\lambda$. Consequently $AU_s=U_sA$ for every real $s\ne0$, initially on $L^1\cap L^2$ and then on $L^2$ by boundedness. Fourier conjugation proves commutation with every $\mathcal T_t$.

The standard kernel identity for multiplication commutators now gives

$$
\bigl(e^{\pi itQ(u)}-e^{\pi itQ(x)}\bigr)K_x(du)=0
$$

for almost every $x$. It is enough to take the countable sequence $t=1/m$, $m\ge1$, to obtain (15).

A simple sufficient condition for (14) is that, for almost every input, each forward and reverse kernel has a positive Gaussian moment:

$$
\int e^{\delta_x|u|^2}K_x(du)<\infty,
\qquad
\int e^{\widetilde\delta_z|v|^2}L_z(dv)<\infty
$$

for some positive input-dependent constants. The inequality

$$
|Q(u-z)|\le |u-z|^2\le2|u|^2+2|z|^2
$$

then supplies (14) with a sufficiently small $\varepsilon$. Compactly supported forward and reverse kernels are another sufficient case.

The reverse Markov kernel and the two moment conditions are hypotheses of this proposition. They have not been deduced for every positive modular kernel. In the finite-map theorem, the reverse normalization follows from the proof itself by evaluating the entire identity at zero.

## Remaining scope

This result excludes every spin-changing positive preconditioner of the finite diffeomorphism form (2) satisfying its Schwartz-domain condition. It also excludes spin changes in the bistochastic class of (13)–(14). Combining exact spin preservation with a separate classification of spin-preserving operators requires that classification's additional assumptions.

The result does not cover kernels defined only on the discrete physical spin set, maps with singular or infinitely many inverse branches, or kernels failing the two-sided exponential-moment condition. In particular, arithmetic or discontinuous Hecke-type spin selectors acting only on $Q\in2\mathbb Z$ are outside the finite smooth full-plane theorem. It does not prove that every possible spin-changing kernel must lack a polar continuation: analyticity of the operator in its input variable and exponential integrability of both Fresnel kernels are different requirements. Nor does it exclude a kernel whose reverse conditional measure fails to exist in the stated probability form.

For a genuinely spin-changing kernel inside the bistochastic class, at least one of the two Fresnel transforms in the proof must fail the stated holomorphic-strip hypothesis on a set of pairs of positive measure. Arithmetic correspondences on physical spin rows remain a separate possibility, but an all-real positive kernel implementing one would still have to meet the analytic polar and canonical-vacuum conditions in the global interface.
