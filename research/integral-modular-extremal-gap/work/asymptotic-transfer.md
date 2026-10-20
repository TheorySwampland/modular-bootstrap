# Asymptotic transfer by spectral smoothing

The equality $\gamma_{\mathbb Z}=\gamma_{\mathbb R}$ remains open. This note establishes a usable step toward transfer: bounded Lorentz averaging of any admissible real spectrum preserves exact modularity and produces a positive continuous nonvacuum measure, while losing an arbitrarily small fraction of its shifted gap. The vacuum becomes a compact signed polar measure. A single vacuum at charge $a+o(a)$ dominates its leading S-image away from a thin spin-edge region, but not at the edge itself. The subsequent [eventual moment-reserve theorem](boost-tail-reserve.md) shows that pointwise edge positivity is unnecessary for high-energy integerization: every required nonnegative polynomial moment is positive at sufficiently large energy, uniformly in spin. A finite initialization connecting the desired gap to that tail remains unproved.

The [entry](../ENTRY.md) was reread in full. The source normalization is $a=(c-1)/12$ and $E=\Delta-a$. The earlier [compact-window criterion](integrality-transfer.md) gives a valid exact limiting step if all-accuracy integer approximants can be constructed in a bounded charge window; the present results do not yet supply those approximants. The separate [vacuum lift](vacuum-lift.md) gives an actual integral bridge in the adopted construction's small-gap interval, but does not transfer arbitrary real extremal spectra.

## Exact modular action

Let $\lambda_a$ be the full signed primary numerator measure: its nonvacuum part is a positive admissible real measure $\mu$, and its vacuum part is

$$
v_a=\delta_{(-a,0)}-\delta_{(1-a,1)}-\delta_{(1-a,-1)}+\delta_{(2-a,0)}.
$$

Assume $a>2$. For every atom or integration variable in the support of $\lambda_a$, one has $E^2\ge J^2$. Define

$$
E_t^\pm=E\cosh(2t)\pm\sqrt{E^2-J^2}\sinh(2t),
\qquad
L_t\delta_{(E,J)}=\tfrac12\delta_{(E_t^+,J)}+\tfrac12\delta_{(E_t^-,J)}.
\tag{1}
$$

This is the canonical separately even momentum lift, followed by a Lorentz boost and projection back to $(E,J)$. It acts linearly on the entire numerator measure. Set

$$
F_t(x+iy)=\sqrt y\int e^{2\pi ixJ}\,
\tfrac12\sum_\pm e^{-2\pi yE_t^\pm}\,d\lambda_a(E,J).
\tag{2}
$$

**Theorem 1.** For every real $t$, $F_t$ is exactly invariant under $S$ and $T$. Its nonvacuum measure $L_t\mu$ is positive, has integer spins and uncensored support, and is thermally summable at every positive temperature. If $\mu$ has shifted gap $g>0$, then $L_t\mu$ has shifted gap at least $e^{-2|t|}g$.

**Proof.** For pure real support, $E_t^\pm\ge e^{-2|t|}E\ge0$ and $E_t^\pm\ge|J|$. On a bounded range of $\operatorname{Re}t$ and a closed substrip of $|\operatorname{Im}t|<\pi/4$,

$$
\operatorname{Re}E_t^\pm
\ge\cos(2\operatorname{Im}t)e^{-2|\operatorname{Re}t|}E.
$$

The all-temperature convergence of $\mu$ therefore makes (2) holomorphic in that strip and permits termwise derivatives in $t,x,y$. Polynomial energy factors from differentiation are absorbed by a slightly weaker thermal weight. The four polar terms are finite and cause no convergence issue.

Let $\Delta_{\mathbb H}=y^2(\partial_x^2+\partial_y^2)$, with this sign convention. For the elementary reduced primary kernel,

$$
\Delta_{\mathbb H}\bigl(\sqrt y e^{-2\pi yE+2\pi ixJ}\bigr)
=\left[-\tfrac14-2\pi yE+4\pi^2y^2(E^2-J^2)\right]
\sqrt y e^{-2\pi yE+2\pi ixJ}.
$$

Since $(E_t^\pm)''=4E_t^\pm$ and $((E_t^\pm)')^2=4((E_t^\pm)^2-J^2)$, differentiation of (2) gives

$$
\partial_t^2F_t=4(\Delta_{\mathbb H}+\tfrac14)F_t,
\qquad F_0=F_{a,\mu},\qquad \partial_tF_t|_{t=0}=0.
\tag{3}
$$

The hyperbolic Laplacian commutes with modular pullback. For either generator $\gamma$, the difference $F_t(\gamma\tau)-F_t(\tau)$ satisfies (3) with both initial data zero. All its Taylor coefficients in $t$ vanish, by the differential equation. Holomorphic uniqueness near zero and continuation across the connected strip show that the difference vanishes for every real $t$. The support, positivity and gap statements follow from (1). $\square$

This proof avoids an additional assumption about Fourier-transforming the imaginary vacuum. The prior [boost rigidity theorem](../../modular-bootstrap-kappa-bound-2/work/exact-vacuum-route/boost.md) remains valid: if the boosted polar measure itself is required to equal one canonical vacuum, the common boost operation is the identity. The construction here retains its altered polar measure and asks for a further modular correction.

## Positive smoothing

Let $\sigma$ be a nonnegative probability measure supported on $[-T,T]$, and let $L_\sigma=\int L_t\,d\sigma(t)$. Integrating Theorem 1 preserves modularity and thermal convergence. The nonvacuum part remains positive with shifted gap at least $e^{-2T}g$, while its signed polar part is $L_\sigma v_a$, supported in the fixed spins $0,\pm1$ and in a compact negative-energy interval.

If $\sigma$ has a bounded energy-independent density with respect to $dt$ and $\mu$ has positive shifted gap, then $L_\sigma\mu$ is absolutely continuous in energy in every spin row. Each original nonzero atom is pushed forward by the nonconstant analytic functions in (1); their critical points produce only integrable square-root singularities. Bounded boost support ensures that only finitely many original distinct atoms can contribute in a fixed compact energy interval. More generally, any atom at $(E,J)=(0,0)$ is unchanged, while the remainder becomes absolutely continuous. Thus the positive-gap case supplies a genuine positive continuous reserve where the resulting row density is nonzero, unlike the purely discrete starting measure.

It need not be a positive density on every interval. For $j=|J|>0$, write an original energy as $E=j\cosh u$, $u\ge0$. Its image has energy $j\cosh(u\pm2t)$. It can reach the edge $E'=j$ only if

$$
E\le j\cosh(2T).
\tag{4}
$$

If the original row has no atom in this interval, its smoothed density vanishes in a neighborhood of that edge. For $T=o(1)$, the relevant original excess energy is $E-j\lesssim2jT^2$.

The applicable published result is [Pal–Qiao–van Rees, §2, Theorem 4.4 and Corollaries 4.6–4.7](https://arxiv.org/html/2505.02897). Their assumptions are positive spectral measures, integer spins, one vacuum, a strictly positive twist gap, convergence in both positive-temperature variables, and modular invariance; neither integrality, discreteness nor parity is required. Here their parameter $A$ equals $a/2$, and their strict lower chiral bound may be chosen as $T_{\rm gap}=a/4$. Our thermal condition gives double-temperature convergence by comparison with the smaller temperature; modularity extends from the physical slice by holomorphic uniqueness. At each fixed charge their theorem controls smooth twist windows of width at least $\delta J^{-1/4+\epsilon}$, uniformly for their centers in a fixed bounded interval. This gives individual-spin density, but not the simultaneous charge-dependent and thinner-window estimate required for polar restoration here.

For a scalar atom of energy $E>0$, the image energies are exactly $Ee^{\pm2t}$; a boost density supported throughout $[-T,T]$ spreads it over $[Ee^{-2T},Ee^{2T}]$. Unbounded positive boost support would send any scalar atom down to energies arbitrarily near zero. In a nonzero-spin row it sends some image energies toward $|J|$. Thus removing the bounded-support restriction cannot be assumed to preserve a positive proportional dimension gap.

## Leading polar correction

For $a>2$, define the even function

$$
W_a(p)=\cosh(2\pi\sqrt a\,p)-\cosh(2\pi\sqrt{a-2}\,p).
$$

Up to the same positive normalization factor, the leading S-image numerator of the canonical vacuum is $W_a(p)W_a(q)$, where $p=\sqrt{E+J}$ and $q=\sqrt{E-J}$. The leading numerator of its canonical boost is

$$
K_t(p,q)=\frac12\left[
W_a(cp+sq)W_a(sp+cq)
+W_a(cp-sq)W_a(sp-cq)\right],
\quad c=\cosh t,\quad s=\sinh t.
\tag{5}
$$

This follows from the elementary Gaussian S-transform of the four vacuum terms and the determinant-one change of momentum variables. Equivalently, equation (3) shows that the boost action commutes with the S-transform of these convergent Gaussian formulas. Let $K_\sigma=\int K_t\,d\sigma(t)$.

**Proposition 2: bulk domination.** Fix $\kappa>0$, and let $\sigma$ be a positive probability measure supported on $[-T,T]$. Put

$$
A=ae^{2T}+d,\qquad d\ge2,\qquad
k_A=\pi(\sqrt A+\sqrt{A-2}),\qquad
h=k_A-2\pi e^T\sqrt a.
$$

Then $h\ge\pi d/(2\sqrt A)$. On $E\ge\kappa A$ and $E^2-J^2\ge\eta E^2$, $0<\eta\le1$,

$$
\frac{K_\sigma(p,q)}{W_A(p)W_A(q)}
\le\frac{4e^{4T}}\eta
(1+k_A\sqrt{2E})^2e^{-h\sqrt{2E}}.
\tag{6}
$$

For bounded $T$, choosing $d=O_\kappa(\log a+\log(1/\eta))$ with a sufficiently large fixed coefficient makes this ratio at most $1/2$ uniformly on the stated region, provided $\log(1/\eta)=o(a)$. In particular, if $T=o(1)$, the charge change is $A-a=o(a)$ even when $\eta=a^{-K}$ for any fixed $K>0$.

**Proof.** The product formula for the difference of coshes gives, for $x\ge0$,

$$
W_A(x)\ge\frac{2\pi^2x^2}{1+k_Ax}e^{k_Ax},
\qquad
W_a(x)\le4\pi^2x^2e^{2\pi\sqrt a x}.
$$

The lower bound uses $\sinh z\ge ze^z/[2(1+z)]$ and $\sinh z\ge z$; the upper uses $\sinh z\le ze^z$. For either pair of boosted arguments $u,v$ in (5),

$$
|u|+|v|\le e^T(p+q),\qquad
u^2v^2\le e^{4T}E^2,
\qquad p^2q^2=E^2-J^2.
$$

Dividing the bounds proves (6), using $p+q\ge\sqrt{2E}$ and $p,q\le\sqrt{2E}$. Also

$$
h=\pi\left[(\sqrt A-\sqrt{ae^{2T}})+(\sqrt{A-2}-\sqrt{ae^{2T}})\right]
\ge\frac{\pi(d-1)}{\sqrt A}\ge\frac{\pi d}{2\sqrt A}.
$$

For $E=Az^2$, $z\ge\sqrt\kappa$, the remaining majorant is a fixed constant times $\eta^{-1}A^2(1+z)^2e^{-\pi dz/\sqrt2}$. Once $d$ is large it decreases over that interval. A sufficiently large multiple of $\log a+\log(1/\eta)$ therefore makes its value at the left endpoint at most $1/2$. $\square$

The conclusion is a leading-image reserve, not positivity of the full canonical modular completion.

## Edge and all-accuracy requirement

The leading-image comparison cannot hold on the entire uncensored region for a nontrivial positive boost distribution. At $q=0$ and $p>0$,

$$
K_t(p,0)=W_a(p\cosh t)W_a(p\sinh t)>0\quad(t\ne0),
\qquad W_A(p)W_A(0)=0.
\tag{7}
$$

Thus the leading S-density of the polar change $v_A-L_\sigma v_a$ is negative immediately next to every nonzero spin edge, for every $A$, whenever $\sigma$ gives positive mass away from zero. This sign occurs already in the first S-image. It is not removed by increasing the charge slightly. The smoothed positive primary measure may compensate it; equation (7) does not prove that the complete corrected spectrum is negative. The [edge comparison](edge-transfer.md) identifies the growing-twist, exponentially accurate one-sided estimate required if one insists on a positive continuous intermediate spectrum.

There is an alternative that does not require that intermediate pointwise positivity. For every fixed $A>ae^{2T}$, the exactly modular polar correction $M_A-L_\sigma M_a$ already has a positive moment reserve against all nonnegative polynomials of degree $k=O(a+E)$ on sufficiently high cells, uniformly in spin and including cells starting at $E=|J|$. The [tail theorem](boost-tail-reserve.md) includes the full vacuum remainder, any fixed finite set of complete repairs, and the movable integer-mass endpoint. The strict charge-dependent exponential advantage dominates the polynomial cost of resolving the spin edge. Adding $L_\sigma\mu\ge0$ improves every such moment.

An asymptotic transfer theorem still needs a finite initialization that retains gap $g-o(a)$ at charge $A=a+o(a)$ and starts this convergent tail construction. The [initialization refinement](boost-initialization.md) places the raw moment reserve on every cell above $\kappa a$ using only $A-ae^{2T}=O_\kappa(\log a)$, and states its complete finite-response budget. It also supplies actual-input moment interiors on a band ending near $4a/3$, stable under exponentially narrow smoothing. What remains is an integral finite replacement whose complete response meets that budget; merely repairing a larger finite band does not establish it. The gap-preserving finite initialization and resulting all-accuracy integer spectrum remain unproved.
