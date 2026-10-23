# Local atomic separation

A finite family of physical temperature and angular samples can detect an isolated fractional primary multiplicity. The construction below gives an explicit separation radius from every positive integral thermal spectrum. One of the samples itself supplies the candidate's thermal cap. The proof uses a spectral filter and a second filter that rules out atoms in its transition region. The latter step is essential for this counting argument: closeness of a smoothed local count to a noninteger does not by itself contradict integral multiplicities.

For an atom at shifted energy $E_0=O(a)$ with a fixed isolation width and multiplicity a fixed distance from the integers, the displayed detector can use polynomially many samples in $a$. Its sufficient accuracy is exponentially small in a polynomial in $a$. This differs from an unfiltered replica constraint, which averages over an exponentially populated thermal spectrum. It supplies no new numerical gap bound: a bound requires quantitative control of the actual near-extremal real spectra at this resolution.

The [entry](../ENTRY.md) was read in full. The uniform thermal cap and qualitative integral compactness are already available in [integrality transfer](integrality-transfer.md); they are not new claims here. The new content is the explicit local detector, its spin alias control, and its charge-dependent cost. The derivation is complete as recorded and awaits independent review.

## Datum

For a positive primary measure on integer spin rows, write

$$
P_\mu(x,y)=\sum_{J\in\mathbb Z}\int_{E\ge |J|}
e^{-2\pi yE+2\pi ixJ}\,d\mu_J(E),
\qquad
H_\mu(t)=P_\mu(0,t/(2\pi)).
\tag{1}
$$

Let the real target $\mu_*$ have an atom at $(E_0,J_0)$ with multiplicity $d>0$, where

$$
\lambda=\operatorname{dist}(d,\mathbb Z)>0.
\tag{2}
$$

Assume that its row $J_0$ has no other atom in $|E-E_0|<\delta$, with $0<\delta\le E_0/2$. Local finiteness supplies such a $\delta$ for every isolated nonintegral primary. Other rows may have arbitrary atoms at the same energy. Suppose both the target and the candidate obey

$$
H_{\mu_*}(t)\le M,\qquad H_\mu(t)\le M
\tag{3}
$$

at a specified $t>0$. These are the only growth hypotheses used by the detector. The candidate cap will follow from sample closeness if $M=H_{\mu_*}(t)+1$ is chosen. In particular, the argument does not presume a continuous density, a global energy spacing, or any parity symmetry.

Set

$$
x_0=e^{-tE_0},\qquad
r=\frac{x_0(1-e^{-t\delta})}{8},\qquad
\rho=x_0-4r\ge\frac{x_0}{2}.
\tag{4}
$$

The interval $[x_0-4r,x_0+4r]$ lies strictly inside the image of $|E-E_0|<\delta$ under $x=e^{-tE}$. In particular its endpoints belong to $(0,1)$.

Choose an integer

$$
m>E_0+\delta+|J_0|.
\tag{5}
$$

The nonnegative residue projector

$$
W_m(J)=\frac1m\sum_{\ell=0}^{m-1}
e^{2\pi i\ell(J-J_0)/m}
=\mathbf 1_{J\equiv J_0\ ({\rm mod}\ m)}
\tag{6}
$$

selects only row $J_0$ below energy $E_0+\delta$. Indeed, a different selected row has $|J|\ge m-|J_0|>E_0+\delta$, whereas physical support requires $E\ge|J|$. High-energy aliases remain in the formulas and will be bounded by (3).

## Binomial filter

For $X\sim\operatorname{Bin}(n,x)$, define two polynomials on $0\le x\le1$:

$$
\begin{aligned}
q_n(x)&=\mathbb P\{X/n\in[x_0-2r,x_0+2r]\},\\
b_n(x)&=\mathbb P\{X/n\in
[x_0-\tfrac72r,x_0-\tfrac12r]
\cup[x_0+\tfrac12r,x_0+\tfrac72r]\}.
\end{aligned}
\tag{7}
$$

They take values in $[0,1]$. Their Bernstein coefficients are zero or one, and their constant monomial coefficients vanish because their defining intervals do not contain zero.

Let

$$
T=\{x:r\le|x-x_0|\le3r\},\qquad
C=\{x:|x-x_0|<r\}.
\tag{8}
$$

The set $T$ is the transition region. For sufficiently large $n$ as specified below,

$$
\begin{aligned}
b_n(x)&\ge\tfrac12 &&(x\in T),\\
|q_n(x)-\mathbf1_C(x)|&\le\varepsilon_n x &&(x\notin T),\\
b_n(x)&\le\varepsilon_n x
&&\left(x=x_0\text{ or }|x-x_0|\ge8r\right),
\end{aligned}
\tag{9}
$$

where it is sufficient to take

$$
\varepsilon_n=\frac4\rho
\exp\left(-\frac{(n-1)r^2}{8}\right).
\tag{10}
$$

Here and below interval endpoint choices are harmless because the guard includes both boundaries of $T$.

To prove (9), the elementary binomial estimate

$$
\mathbb P\{|X/n-x|\ge u\}\le2e^{-2nu^2}
\tag{11}
$$

follows by exponential Markov bounds and the Bernoulli relative entropy inequality $D(p\Vert x)\ge2(p-x)^2$. The latter follows by integrating $\partial_p^2D=1/[p(1-p)]\ge4$ from its minimum at $p=x$. The distances from the binomial windows in (7) are at least $r$ off $T$ for $q_n$, and at least $r/2$ on the required sets for $b_n$.

For $x\ge\rho$, the ordinary error from (11) is at most the right side of (9). The factor $x$ in (9) also holds at the hot tail $x\downarrow0$: this cannot be inferred merely from an unweighted uniform approximation. Every selected binomial index is at least $nL$, where $L=x_0-7r/2=\rho+r/2$. For $x<\rho$, size bias gives

$$
\begin{aligned}
\mathbb P\{X\ge k_0\}
&\le\frac{nx}{k_0}
\mathbb P\{\operatorname{Bin}(n-1,x)\ge k_0-1\}\\
&\le\frac{x}{\rho}
\exp\left(-\frac{(n-1)r^2}{8}\right),
\end{aligned}
\tag{12}
$$

where $k_0=\lceil nL\rceil$ and $n-1\ge4/r$ suffices for the last distance estimate. This bounds both polynomials because their events are contained in $X\ge k_0$. Equation (11) also gives the lower bound for the guard on $T$. Thus all of (9) follows with the stated conservative constant.

Choose

$$
n\ge\left\lceil1+\frac8{r^2}
\log\frac{64M}{\lambda\rho}\right\rceil.
\tag{13}
$$

Since $M\ge d x_0\ge\lambda x_0$, this choice supplies the ancillary lower bounds on $n$ used above and ensures

$$
\varepsilon_n M\le\frac\lambda{16}.
\tag{14}
$$

## Integral exclusion

Define the two finite observables

$$
Q(\mu)=\sum_J\int W_m(J)q_n(e^{-tE})\,d\mu_J(E),
\qquad
B(\mu)=\sum_J\int W_m(J)b_n(e^{-tE})\,d\mu_J(E).
\tag{15}
$$

The target's only selected atom in the relevant neighborhood is $(E_0,J_0)$. Its other selected atoms have $|e^{-tE}-x_0|\ge8r$. Equations (9), (14), and (3) therefore imply

$$
|Q(\mu_*)-d|\le\frac\lambda{16},\qquad
0\le B(\mu_*)\le\frac\lambda{16}.
\tag{16}
$$

**Proposition.** No positive integer counting measure obeying (3) can satisfy both

$$
|Q(\mu)-Q(\mu_*)|\le\frac\lambda8,
\qquad
|B(\mu)-B(\mu_*)|\le\frac\lambda8.
\tag{17}
$$

**Proof.** The second inequality gives $B(\mu)\le3\lambda/16<1/2$. A selected atom with $e^{-tE}\in T$ would contribute at least $1/2$, since its multiplicity is a positive integer and $b_n\ge1/2$ there. No such atom exists. Consequently

$$
N=\mu\{J=J_0,\ |e^{-tE}-x_0|<r\}
\tag{18}
$$

is a nonnegative integer, and the absence of transition atoms allows the second estimate of (9) to be integrated over the whole selected measure. The projection has no low-energy aliases, so

$$
|Q(\mu)-N|\le\varepsilon_n M\le\lambda/16.
\tag{19}
$$

Combining (16), (17), and (19) gives $|N-d|\le\lambda/4$, contradicting the definition of $\lambda$. $\square$

Every term in (15) is nonnegative, although its representation by physical samples uses complex angular coefficients. The proof retains every alias; it never truncates the primary spectrum.

## Physical sample cost

Expand $q_n(x)=\sum_{k=1}^nq_kx^k$ and $b_n(x)=\sum_{k=1}^nb_kx^k$. Since each Bernstein coefficient lies in $[0,1]$,

$$
\sum_k|q_k|\le3^n,\qquad
\sum_k|b_k|\le3^n.
\tag{20}
$$

For example, expand $x^j(1-x)^{n-j}$ and sum the absolute coefficient bounds to obtain $\sum_{j=0}^n\binom nj2^{n-j}=3^n$. Equations (1), (6), and (15) give

$$
Q(\mu)=\frac1m\sum_{\ell=0}^{m-1}
e^{-2\pi i\ell J_0/m}
\sum_{k=1}^n q_k
P_\mu\left(\frac\ell m,\frac{kt}{2\pi}\right),
\tag{21}
$$

with the analogous formula for $B$. Thus uniform sample agreement

$$
\max_{\substack{0\le\ell<m\\1\le k\le n}}
\left|P_\mu\left(\frac\ell m,\frac{kt}{2\pi}\right)
-P_{\mu_*}\left(\frac\ell m,\frac{kt}{2\pi}\right)\right|
\le\frac\lambda{8\,3^n}
\tag{22}
$$

would imply the impossible pair (17). Moreover, choose $M=H_{\mu_*}(t)+1$ when setting (13). The sample $(\ell,k)=(0,1)$ in (22) then gives $H_\mu(t)\le H_{\mu_*}(t)+\lambda/(8\,3^n)<M$. Thus (22) is impossible for every positive integral thermal measure, without imposing an independent candidate cap or modularity hypothesis.

This is an explicit finite separator using only points in the physical upper half-plane. For spectra at the same charge, the common vacuum can be subtracted exactly. The corresponding statement for the modular invariant reduced function includes its known factor $\sqrt y$.

For clarity, the number of samples and the required absolute precision are separate costs. Polynomially many samples do not imply that fixed numerical precision suffices.

## Large-charge interpretation

Consider a fixed positive proportional shifted gap $g=\kappa a$ and all sufficiently large $a$. The elementary thermal cap in [integrality transfer](integrality-transfer.md), using the imaginary point $2i$, gives

$$
P_\mu(0,1/2)\le4e^{4\pi a}
\tag{23}
$$

once $1-2e^{-3\pi\kappa a}\ge1/2$. This holds for real as well as integral positive spectra. With $t=1/a$, modularity at $y=t/(2\pi)$ then gives the common bound

$$
H_\mu(1/a)\le
2\pi a\left(e^{4\pi^2a^2}+4e^{4\pi a}\right)
=:M_a.
\tag{24}
$$

Indeed $P(0,y)=y^{-1}[V_a(i/y)+P(0,1/y)]-V_a(iy)$, the vacuum satisfies $V_a(i/y)\le e^{2\pi a/y}$, and $P(0,1/y)\le P(0,1/2)$ at these charges.

Suppose $E_0\le Ka$, $\lambda\ge\lambda_0>0$, and the isolated row interval has width at least a fixed $\delta_0>0$. Reduce the chosen $\delta$ to a fixed width if necessary. Then $x_0\ge e^{-K}$ and $r\asymp a^{-1}$, while $\log M_a=O(a^2)$. The explicit sufficient costs are therefore

$$
n=O(a^4),\qquad
m=O(a),\qquad
mn=O(a^5),\qquad
\text{sample accuracy }\exp[-O(a^4)].
\tag{25}
$$

For an isolation width $\delta_a$ shrinking polynomially and a fractional distance $\lambda_a$, the same construction gives, under $E_0=O(a)$ and $t\delta_a\le1$,

$$
n=O\left(\frac{a^2}{\delta_a^2}
\left[a^2+\log\frac1{\lambda_a}\right]\right).
\tag{26}
$$

These are sufficient costs of this detector, not lower bounds on the complexity of detecting integrality. They are not offered as practical floating-point parameters, and no numerical sample comparison was run.

## Gap consequence and missing premise

At fixed charge, a nonintegral admissible real spectrum is separated from the integral class by (22). Qualitative separation already follows from the earlier compactness theorem. Here the atom location, isolation width, fractional distance, and thermal cap determine an explicit finite separating neighborhood.

The [localized quadratic hierarchy](localized-counting-hierarchy.md) gives a complementary algebraic formulation of the count constraint and an exclusion interface using only three modular moment bounds. The explicit filters and tail control here supply physical sample resolution for local arithmetic information; neither result supplies the missing uniform modular estimates by itself.

This gives a precise way a real extremal-spectrum analysis could yield a new integral upper bound. Fix a candidate gap $g$ and a nonintegral real reference with datum (2)--(4). If every real modular spectrum of gap at least $g$ is proved to satisfy the finite sample bounds (22), the integral class at that gap is empty. A finite collection of such neighborhoods can replace one reference. The statement is an implication with an explicit, finite target; the required near-extremal stability estimate is not proved here.

For the asymptotic problem, stability must hold uniformly at all sufficiently large charges at the desired gap slope. Isolated fractional multiplicities at some finite charges, or convergence of normalized free energies, do not supply that assertion. In particular, the tiny absolute resolution in (22) cannot be replaced by an unproved claim that leading thermal exponents determine the local multiplicity. Neither $\gamma_{\mathbb Z}<\gamma_{\mathbb R}$ nor a changed bound on $\gamma_{\mathbb Z}$ follows from this note alone.
