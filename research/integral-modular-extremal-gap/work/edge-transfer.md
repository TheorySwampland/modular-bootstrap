# The edge requirement for boost transfer

If the exact smoothing operation in [asymptotic transfer](asymptotic-transfer.md) is followed by a demand for pointwise positivity of the continuous polar-restored spectrum, it requires a specific spectral comparison. That comparison concerns twist proportional to spin and exponentially accurate one-sided control. Consequently, taking a slowly shrinking boost width or a sparse central-charge sequence does not make the known fixed-twist density theorem sufficient for that demand. This is a limitation of the pointwise-positivity route. The subsequent [eventual moment-reserve theorem](boost-tail-reserve.md) bypasses this demand: the signed polar correction already has every required nonnegative polynomial moment on sufficiently high cells, including spin-edge cells.

The [entry](../ENTRY.md) was reread in full. Throughout, $a>2$ is fixed, $E=\Delta-a$, and $\mu$ is an actual positive real admissible spectrum. All statements below use its full modularity. No assumption about individual multiplicities being at least one is made.

## Exact edge coefficient

Let $w$ be an even nonnegative continuous boost density, of integral one and compact support. Set

$$
T_* =\operatorname*{ess\,sup}\{|t|:w(t)>0\}>0.
$$

Fix a nonzero spin, put $j=|J|$, and write the original and output energies as $E=j\cosh u$ and $E'=j\cosh r$. The canonical boost sends $u$ to $u\pm2t$, followed by the identification of opposite rapidities. Its output energy density is therefore

$$
\frac{d(L_w\mu)_J}{dE'}
=\frac1{2\sqrt{E'^2-j^2}}
\int\left[w\left(\frac{u-r}{2}\right)+w\left(\frac{u+r}{2}\right)\right]d\mu_J(E).
\tag{1}
$$

Local finiteness and compact boost support justify taking $r\downarrow0$. Relative to the reference measure $dE'/\sqrt{E'^2-j^2}$, the edge coefficient is exactly

$$
C_J^\mu=\int w\left(\tfrac12\operatorname{arcosh}(E/j)\right)d\mu_J(E)
=\int w\left(\operatorname{arsinh}\sqrt{x/j}\right)d\nu_J(x),
\qquad x=(E-j)/2.
\tag{2}
$$

Here $\nu_J$ is the original spin-row measure in shifted half-twist $x$. This is a finite integral at each fixed spin.

Let

$$
W_a(p)=\cosh(2\pi\sqrt a\,p)-\cosh(2\pi\sqrt{a-2}\,p),
\qquad B_a=2\pi\sqrt{2a}.
$$

The original leading S-vacuum measure has density

$$
d\mu^{(1)}_{a,J}(E)
=\frac{2W_a(\sqrt{E+J})W_a(\sqrt{E-J})}{\sqrt{E^2-J^2}}\,dE.
$$

Applying (2) to this measure gives

$$
C_J^{(1)}
=4\int_0^{T_*}w(t)
W_a(\sqrt{2j}\cosh t)W_a(\sqrt{2j}\sinh t)\,dt.
\tag{3}
$$

The leading S-image of a desired single vacuum at any new charge $A$ vanishes at the edge. Thus subtracting the boosted old polar data contributes precisely $-C_J^{(1)}$ there. The first-image edge comparison is $C_J^\mu-C_J^{(1)}$, with no positive first-image margin from the new vacuum.

## Where compensation must come from

**Theorem.** For every fixed $a>2$ and every boost density above,

$$
\lim_{j\to\infty}\frac{\log C_J^{(1)}}{\sqrt j}=B_a e^{T_*}.
\tag{4}
$$

For every fixed $0\le t_0<T_*$, the part of $C_J^\mu$ coming from $x\le j\sinh^2t_0$ is an exponentially negligible fraction of $C_J^{(1)}$.

**Proof of (4).** For fixed $t>0$,

$$
\log\left[W_a(\sqrt{2j}\cosh t)W_a(\sqrt{2j}\sinh t)\right]
=B_a e^t\sqrt j+o(\sqrt j).
$$

An exponential upper bound is uniform on the compact boost interval. For any $t_0<T_*$ sufficiently close to $T_*$, $w(t)dt$ has positive mass above $t_0$, and the corresponding lower bound is uniform on a compact subinterval away from zero. Upper and lower Laplace-principle bounds prove (4). No nonzero endpoint value of $w$ is required.

To control the actual spectrum, use independent positive temperatures $p,q$ in its shifted chiral weights. Positivity and modularity give, for $0<p,q\le1$,

$$
P_\mu(p,q)
\le C_a(pq)^{-1/2}\exp\{\pi a(p^{-1}+q^{-1})\},
\tag{5}
$$

with a finite constant $C_a$ depending on the spectrum. Indeed, the crossed primary transform is at most $P_\mu(1,1)$, the crossed vacuum is at most the displayed exponential, and the original vacuum is nonnegative. Double-temperature convergence and crossing follow from the same thermal comparison and holomorphic extension used in the preceding note.

For $N_J(X)=\nu_J([0,X])$, positivity also gives

$$
N_J(X)\le e^{2\pi[pX+q(j+X)]}P_\mu(p,q).
$$

Choose $p=\min(1,\sqrt{a/(2X)})$, with $p=1$ at $X=0$, and $q=\min(1,\sqrt{a/[2(j+X)]})$. Equation (5) yields

$$
\log N_J(X)
\le B_a(\sqrt X+\sqrt{j+X})+O_a(\log(2+j+X)+1).
\tag{6}
$$

For the clipped small-$X$ case the extra exponent is bounded by a constant depending only on $a$; the temperature prefactors are polynomial. Since $w$ is bounded, the contribution from $x\le j\sinh^2t_0$ is at most $\|w\|_\infty N_J(j\sinh^2t_0)$, whose exponent in (6) is

$$
B_a(\sinh t_0+\cosh t_0)\sqrt j=B_a e^{t_0}\sqrt j.
$$

Comparison with (4) proves the theorem. $\square$

In particular, all bounded-twist regions, and even any region $x=o(j)$, contribute only $\exp\{B_a\sqrt j+o(\sqrt j)\}$, which is too small. Compensation must involve original rapidities approaching the boost endpoint, with $x/j$ approaching $\sinh^2T_*$. This conclusion follows from the target assumptions directly, without needing a uniformity extension of a literature theorem.

## Required accuracy after restoration

Suppose a canonical completion restores the polar data to one vacuum at $A\ge ae^{2T_*}$. At the spin edge, all its denominator-$m\ge2$ terms have numerator bounded by

$$
O_{a,A,w}\left((1+j)^K e^{B_A\sqrt j/2}\right)
\tag{7}
$$

for some fixed finite $K$. This is the same compact-polar-seed estimate underlying the adopted paper's [vacuum remainder bound](../input/paper/appendices/D-global-estimates.tex): the largest imaginary chiral momentum is at most $\sqrt A$, each denominator $m\ge2$ divides its hyperbolic argument by at least two, and the regularized large-denominator remainder has polynomial growth. Integration over the compact boosted polar measure preserves the bound. Any fixed finite collection of bounded-band repairs adds only polynomial edge numerators, by the paper's [general exterior estimate](../input/paper/sections/03-local-repair.tex), and can be included in (7).

Consequently, positivity of this particular restored continuous spectrum necessarily requires

$$
C_J^\mu-C_J^{(1)}
\ge-O_{a,A,w}\left((1+j)^K e^{B_A\sqrt j/2}\right).
\tag{8}
$$

If $A<4ae^{2T_*}$, the exponent on the right is strictly smaller than that in (4). For a small relative charge lift, (8) asks for one-sided relative accuracy of order

$$
\exp\left\{-\left(B_ae^{T_*}-\tfrac12B_A\right)\sqrt j+o(\sqrt j)\right\}.
$$

This is a necessary inequality, not an assertion that the actual discrepancy has the wrong sign. A positive discrepancy would help. An unsigned asymptotic with only superpolynomial relative accuracy cannot establish this inequality.

## Consequence for a charge diagonal

The [Pal–Qiao–van Rees theorem](https://arxiv.org/html/2505.02897#S4) controls bounded twist centers at each fixed charge. Equation (6) shows that this entire region is exponentially negligible for the present edge compensation. A moving-center extension would still need the one-sided exponential control in (8), beyond its stated superpolynomial error.

Choosing $T_*=T_*(a)\downarrow0$ does not reverse the order of limits: each fixed charge has $T_*(a)>0$ and the pointwise route requires positivity at arbitrarily large $j$. For that fixed charge, (4) and (6) retain their strict exponent difference. Selecting sparse charges also leaves this all-spin requirement intact. Thus a slow-width or sparse-charge argument cannot derive pointwise edge positivity from the known fixed-twist theorem alone. The alternative [moment route](boost-tail-reserve.md) supplies a different reserve and proves eventual tail feasibility without this comparison; its remaining problem is finite initialization at the desired gap.
