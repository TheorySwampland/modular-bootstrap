# Integrality transfer

The equality $\gamma_{\mathbb Z}=\gamma_{\mathbb R}$ is not established here. The main positive result is a compact-charge-window criterion for the limsup problem: the charge may vary while a finite integer approximation improves, provided it stays in one bounded window during that approximation. The main obstruction is exact: a nonzero finite-band modular repair of a discrete positive spectrum cannot have a positive final spectrum. Its continuous exterior necessarily has negative mass, in fact infinite negative total mass.

The root [entry](../ENTRY.md), [input assessment](../input/README.md), and full [problem statement](../input/59-integral-modular-extremal-gap.md) were read. This note uses the adopted paper's [exact local repair](../input/paper/sections/03-local-repair.tex) and its [integer moment construction](../input/paper/sections/04-construction.tex). The existing [finite-variation rigidity theorem](../../modular-bootstrap-kappa-bound-2/work/convex-formulation/duality.md) and [integer compactness theorem](../../modular-bootstrap-kappa-bound-2/output/integer-compactness.md) are relevant precedents. The compactness argument below is given with its charge quantifier because the current limsup target differs from the older all-large-real-charge target.

## Normalization

Write $a=(c-1)/12$ and $E=\Delta-a$; thus $E$ in this note is the paper's $\widehat E$, not the cylinder Hamiltonian. A primary measure lives on

$$
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\}.
$$

Set

$$
P_\mu(x+iy)=\int e^{-2\pi yE+2\pi ixJ}\,d\mu(E,J),
\qquad
V_a(x+iy)=e^{2\pi ay}|1-e^{2\pi i(x+iy)}|^2.
$$

The reduced partition function is

$$
F_{a,\mu}(\tau)=\sqrt y\,[V_a(\tau)+P_\mu(\tau)].
$$

Its modular invariance is equivalent to that of the original character partition function. The factor $\sqrt y|\eta(\tau)|^2$ relating them is modular invariant. Integer spins give $T$ invariance automatically. A positive integer counting measure has unit atoms, with coincident atoms merged into integer multiplicities.

## Finite repair obstruction

**Lemma.** Let $\nu$ be a real signed measure on $\Omega_g$, where $g>0$, whose total variation is thermally summable at every positive temperature. Suppose

$$
H_\nu(\tau)=\sqrt y\,P_\nu(\tau)
$$

is modular invariant. If one Jordan part of $\nu$ has finite total mass, then $\nu=0$.

**Proof.** On the imaginary axis, $S$ invariance gives $P_\nu(iy)=y^{-1}P_\nu(i/y)$. Fix $t_0>0$. For $y^{-1}\ge t_0$,

$$
|P_\nu(iy)|
\le y^{-1}e^{-2\pi g(y^{-1}-t_0)}P_{|\nu|}(it_0)
\longrightarrow0\qquad(y\downarrow0).
$$

If, say, $\nu^-$ has finite mass, monotone convergence yields $P_{\nu^-}(iy)\to\nu^-(\Omega_g)$. The displayed limit then forces $P_{\nu^+}(iy)$ to have the same finite limit. Hence both parts have finite total mass.

For a finite-total-variation measure on $E\ge0$, $|H_\nu(x+iy)|\le\sqrt y\,\|\nu\|_{\mathrm{TV}}$. The matrices

$$
\gamma_N=\begin{pmatrix}1&0\\N&1\end{pmatrix}
$$

send each fixed $\tau\in\mathbb H$ to height $y/|N\tau+1|^2\to0$. Modularity therefore gives $H_\nu(\tau)=0$. Fourier coefficients in $x$ and uniqueness of the Laplace transform in each spin row give $\nu=0$. This is the finite-variation rigidity argument of the cited prior note. $\square$

**Corollary: exterior sign.** Let $0<g\le B$, and let $\xi\ne0$ be a finite signed measure supported on $\Omega_g\cap\{E\le B\}$. For the paper's exact repair $\mathcal R_B[\xi]$, the positive and negative parts of its exterior measure above $B$ both have infinite total mass.

The repair is homogeneous and modular, has exactly $\xi$ through $B$, has zero threshold coefficient, and has an absolutely continuous exterior. It has positive gap at least $g$ and all-temperature absolute convergence. It is nonzero because its band measure is nonzero. If either exterior Jordan part had finite mass, the corresponding full Jordan part would have finite mass because $\xi$ is finite. The lemma would force the repair to vanish, a contradiction. Infinite total mass here is compatible with every positive-temperature thermal bound.

**Corollary: discrete source.** Let $\mu$ be any positive purely discrete member of the real spectral class with a positive shifted gap. Adding one nonzero repair as above cannot produce a positive primary measure.

Indeed, $\mu$ is supported on a countable set. The repair's negative absolutely continuous exterior assigns positive mass to the complement of that set and cannot be covered by $\mu$. The argument is independent of how small the repair is in any norm. It also applies to a finite collection of such repairs if their sum is nonzero and the resulting correction has compactly supported singular part: positivity of the final measure would force the correction's entire absolutely continuous part to be nonnegative, leaving its negative Jordan part finite and contradicting the lemma.

This does not contradict the adopted construction. Its starting point has a signed continuum, and its intermediate spectra need not be positive. Its long initial cells and subsequent positive density reserve control the completed infinite construction. An arbitrary positive discrete target has no absolutely continuous reserve at all.

The result also does not exclude an infinite signed repair, an operation changing infinitely many original atoms in both directions, or a different integral spectrum at nearby charge. Those are precisely the possibilities relevant to asymptotic equality.

## Mixture obstruction

At one charge, for positive discrete spectra $\mu_1,\mu_2$ and $0<t<1$,

$$
\Delta_1((1-t)\mu_1+t\mu_2)
=\min\{\Delta_1(\mu_1),\Delta_1(\mu_2)\}.
$$

Thus an arbitrarily small convex admixture of a known lower-gap integral spectrum destroys the higher exact gap of a real target. There is no asymptotic exception if the two slopes differ by a fixed positive amount. Letting $t$ tend to zero does not change the support of any individual spectrum.

Nor can one add a positive homogeneous modular reserve with positive shifted gap: the lemma applied with zero negative part makes every such reserve zero. A reserve must be part of a vacuum-normalized spectrum or must have compensating negative spectral mass. Existing high-energy thermal mass does not by itself supply the pointwise density reserve used in the source's recursion.

The local unit-weight design proposition in the paper is strong but does not bypass this issue. Its hypothesis is a quantitative moment interior condition, not merely positivity or a large total mass. If a cell is supported on $N$ distinct energies, a nonnegative polynomial vanishing at those energies has degree $2N$ and defeats that condition whenever the matched degree is at least $2N$. Arbitrarily large real weights at those energies do not fix the failure. This observation only concerns that sufficient design hypothesis; it does not preclude other integer designs.

## Compact charge window

The current problem requires only a sequence of exact spectra at unbounded charge. It does not require existence at every sufficiently large real charge. The following criterion permits the charge to be optimized jointly with each finite approximation.

Fix a compact interval $K=[a_-,a_+]\subset(0,\infty)$ and a continuous function $g:K\to(0,\infty)$, with $g_0=\min_K g>0$. Choose a countable dense subset $D\subset\mathbb H$ and adjoin all points $iy$ for integers $y\ge2$. Enumerate the resulting set as $(\tau_j)_{j\ge1}$.

**Proposition.** The following statements are equivalent.

1. For some $a\in K$, there is an admissible integral spectrum at $c=12a+1$ with shifted gap at least $g(a)$.
2. For every positive integer $N$, there are $a_N\in K$ and a finite positive integer counting measure $\mu_N$ supported on $\Omega_{g(a_N)}$ such that

    $$
    \big|F_{a_N,\mu_N}(\tau_j)-F_{a_N,\mu_N}(-1/\tau_j)\big|
    \le\frac1N,
    \qquad 1\le j\le N.
    $$

No thermal cap is an extra hypothesis in this proposition. The imaginary-axis samples supply the necessary caps. The finite spectra need not share a support cutoff, atom count, or central charge.

**Proof of the uniform cap.** Write $P_N(y)=P_{\mu_N}(iy)$ and

$$
R_a(y)=yV_a(iy)-V_a(i/y).
$$

If the crossing residual at $iy$ has magnitude at most $\varepsilon$, then

$$
P_N(1/y)-yP_N(y)\le R_{a_N}(y)+\sqrt y\,\varepsilon.
$$

The support condition gives

$$
P_N(y)\le e^{-2\pi g_0(y-1/y)}P_N(1/y).
$$

Consequently, whenever

$$
d_y:=1-y e^{-2\pi g_0(y-1/y)}>0,
$$

one has

$$
P_N(1/y)
\le\frac{\max_{a\in K}|R_a(y)|+\sqrt y\,\varepsilon}{d_y}.
\tag{1}
$$

For every $t>0$, choose a sufficiently large integer $y$ with $1/y\le t$ and $d_y>0$. Its sample eventually occurs among the first $N$ observations, and $P_N(t)\le P_N(1/y)$. Equation (1) bounds $P_N(t)$ uniformly for all sufficiently large $N$. Compactness of $K$ makes its numerator finite. Only tail subsequences are needed, so the finitely many early approximants are irrelevant.

**Proof of compactness and crossing.** Extract a subsequence with $a_N\to a_*\in K$. The cap at any one positive temperature bounds the number of unit atoms in each compact energy band. Diagonal compactness for locally bounded integer counting measures gives a vague subsequential limit $\mu_*$. It is again an integer counting measure, locally finite and supported on $\Omega_{g(a_*)}$ because $g$ is continuous. Coincident limiting atoms acquire their summed integer multiplicity.

For each $t>0$, the cap at $t/2$ implies the uniform tail estimate

$$
\int_{E>L}e^{-2\pi tE}\,d\mu_N
\le e^{-\pi tL}P_N(t/2).
$$

Thus every positive-temperature transform converges, including the Fourier factor in $x$, and the same argument is uniform on compact subsets of $\mathbb H$. The limiting measure is thermally summable for every positive temperature. Vacuum terms converge because $a_N\to a_*$. Taking the limit at each fixed sample gives $S$ crossing on $D$, and continuity gives it on all of $\mathbb H$. Integer spin supplies $T$ invariance. The limit is nonempty because the vacuum term alone is not $S$ invariant for $a_*>0$: $V_{a_*}(iy)$ grows exponentially at large $y$, whereas its modular image has the incompatible small-height vacuum behavior. Therefore $\mu_*$ gives the spectrum in statement 1.

Conversely, truncate the exact integer spectrum in statement 1 at a sufficiently high energy for each finite observation set. All-temperature convergence makes every corresponding crossing residual arbitrarily small. This supplies statement 2 with $a_N=a$. $\square$

The proof needs no prescribed first atom. The present objective imposes a lower bound on the gap; it does not require an exact chosen gap. Local finiteness and nonemptiness ensure that the resulting gap is attained.

## Limsup application

Let $r_n\to r>1/12$. For each $n$, suppose there is a compact charge interval $K_n=[a_n^-,a_n^+]$, with $a_n^-\to\infty$, on which

$$
g_n(a)=r_n(12a+1)-a>0.
$$

If statement 2 of the proposition is feasible at every accuracy $N$ for every fixed window $K_n$ and function $g_n$, then

$$
\gamma_{\mathbb Z}\ge r.
$$

The proposition gives an exact integral spectrum at some $a_n^*\in K_n$, with $\Delta_1/(12a_n^*+1)\ge r_n$. The lower endpoints force the charges to infinity. Conversely, any sequence of exact integral spectra realizing such slopes gives these finite hierarchies, so this is a genuine characterization of sequence construction, not an additional regularity assumption on $c$.

For $\gamma_{\mathbb Z}=\gamma_{\mathbb R}$, it would suffice to produce these integral hierarchies for a sequence of slopes approaching $\gamma_{\mathbb R}$. The inclusion of the integral class in the real class supplies the opposite inequality. No such hierarchies are constructed here.

The order of quantifiers remains essential. At each fixed outer index $n$, the charge window must stay bounded while $N\to\infty$. Finite approximate solutions at charges escaping to infinity with accuracy yield no fixed-charge exact spectrum by this compactness argument. Small residuals relative to an exponentially large vacuum are also insufficient unless they imply the absolute residuals required in the proposition.

## Remaining route

The finite repair obstruction rules out using the adopted local repair as a positivity-preserving finite rounding operation on an arbitrary real discrete optimizer. It does not support strict inequality between the asymptotic slopes. A successful transfer theorem needs a genuinely infinite two-sided operation, or a vacuum-specific finite-approximation construction with enough control to meet the compact-window criterion. The latter can exploit favorable sparse charges and need not prove the stronger all-real-charge statement from the older κ task.
