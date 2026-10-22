# Integer transfer from an annulus floor

The hybrid annulus floor and exterior error envelope suffice for an actual positive integral modular spectrum, conditional on the actual deficit-moment cap used to obtain that envelope. The schedule below protects the entire initially empty shaped band, replaces every remaining signed short cell by positive unit-weight atoms, and sums the complete inverse-and-anchor tails. Exterior pointwise positivity is not assumed.

Thus the global integerization interface left open in [hybrid edge completion](hybrid-edge-completion.md) is closed. The actual positive-moment cap itself remains unproved. No unconditional new value of the asymptotic gap is claimed.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the weighted edge-cell inequalities in [quantitative lower bound](quantitative-lower.md), equations (8)--(10), the [unit-weight interval design lemma](../input/paper/appendices/C-integer-moments.tex), and the complete short-cell estimate \(\mathrm{inverse\text{-}tail\text{-}moment\text{-}bound}\) in [inversion and repair](../input/paper/appendices/B-inversion-repair.tex). The protecting cutoff is also the shaped-to-short-cell rule in [boost initialization](boost-initialization.md), equation (14). Only their application to a floor with a different upper envelope is developed here.

## Input and conditional conclusion

Fix \(\kappa=.15\), \(\beta=.36\), \(D=\kappa a\), \(C=\beta a\), and a fixed floor fraction \(0<\vartheta<1\). Let \(F_0\) be the exactly modular hybrid completion with its original vacuum, zero scalar threshold, and prescribed positive integral scalar multiplicity \(M_a\) at \(g=D\). Its positive-energy measure on \(\Omega_D\) is exactly that atom. Its remaining measure is ordinary.

Write its continuous numerator as \(r_0\), and put
\[
A_{a,J}(E)=2\pi\sqrt a\bigl(\sqrt{E+J}+\sqrt{E-J}\bigr),
\qquad
H_{a,J}^{\xi}(E)=\xi(a+E+1)^{-10}e^{A_{a,J}(E)}.
\]
The hybrid result supplies

$$
r_0\ge\vartheta\rho_a^{(1)}
\quad\text{on }\Omega_C\setminus\Omega_D,
\qquad
|r_0-\rho_a^{(1)}|\le\tfrac14H^\xi
\quad\text{on }\Omega_C^c
\tag{1}
$$

for every fixed sufficiently small \(\xi>0\), once \(a\) is large. The second statement uses the strict actual full-deficit cap. The first has no pointwise edge exception.

For fixed constants \(K_0,p\), independent of the later cell degree, the same input has an upper envelope

$$
|r_0(E,J)|
\le (a+E+1)^p
\left[e^{K_0a}\mathbf1_{E\le2C}
       +c\,e^{A_{a,J}(E)}\right]
\quad\text{outside }\Omega_D.
\tag{2}
$$

Indeed, the annulus has bounded energy \(E\le2C\); its initializer, positive fill and donor have fixed finite exponential rates. Outside \(\Omega_C\), (1) gives the canonical upper bound. In particular the extra \(e^{K_0a}\) term is confined to a bounded energy region.

**Conditional conclusion.** For every sufficiently large \(a\) satisfying the hybrid hypotheses and its strict deficit cap, there is a positive discrete integral modular spectrum with the same vacuum, zero threshold and exact first shifted energy \(g=D\), carrying the unchanged protected multiplicity \(M_a\). No scalar or spinning state below \(g\) is introduced.

## Initial front and protection

Start each row at the boundary of the empty shaped band:

$$
L_J^{(0)}=
\begin{cases}
D+J^2/(4D),& |J|\le2D,\\
|J|,& |J|>2D.
\end{cases}
\tag{3}
$$

Every front is at least \(D\) and at least \(|J|\). Above these fronts, (1) implies the common lower bound
\[
r_0\ge\vartheta\rho_a^{(1)}-\tfrac14H^\xi.
\]
Below them, the empty shaped band and its protected atom will be preserved exactly.

At a step with least current front \(L=L_J\), use

$$
k=\lceil A(a+L)\rceil,\qquad
V\in[L+\tfrac12,L+1],\qquad
B=\max\{2D,L+2\}\le2L+2.
\tag{4}
$$

Here \(A\) is one fixed degree coefficient, chosen below. The rectangular band \(E\le B\) contains all of \(\Omega_D\), because every point of that shaped band has \(E\le2D\). Thus a complete cell repair has no tail in an unprocessed portion of the initially empty band.

The least front is nondecreasing. Every previously chosen endpoint is at most \(L+1<B\), so the same cutoff protects every earlier atom and processed cell. Continuous anchor densities above this cutoff are part of the current unprocessed measure; they are not treated as frozen integer history.

## Positive moments in a signed edge cell

Maintain, on every unprocessed point above its initial front,

$$
r_n\ge\vartheta\rho_a^{(1)}-H^\xi.
\tag{5}
$$

For a candidate cell \((L,V]\) on row \(J\), put \(j=|J|\), \(u=\sqrt{E-j}\), \(Q=a+L+2\), and
\[
X=[\sqrt{L-j},\sqrt{V-j}],\qquad
d=|X|,\qquad
\frac1{4\sqrt{L+1}}\le d\le1.
\]
The canonical lower bound, with its exact edge zero retained, gives
\[
\frac{d\mu_n^u}{du}
\ge c\vartheta\sqrt L\,Q^{-4}u^2w(u)
-C\xi L^{-1/2}Q^{-10}w(u),
\qquad
w(u)=e^{A_{a,J}(j+u^2)}.
\]
The weight is increasing. For every nonnegative polynomial \(p\) on \(X\) of degree at most \(k\), the accepted weighted polynomial inequality gives
\[
\int_Xu^2wp\,du
\ge\frac{cd^2}{(k+1)^6}\int_Xwp\,du.
\]
After fixing \(A\), choose

$$
0<\xi\le c_0\vartheta(A+3)^{-6}.
\tag{6}
$$

The negative error is then absorbed by a fixed fraction of the positive term. Combining the accepted variation inequality with \(w\ge e^{2\pi\sqrt{2aL}}\) yields

$$
\Lambda_{J,V}(p)\ge
\frac{c\vartheta(A+3)^{-10}e^{2\pi\sqrt{2aL}}}
{(L+1)(a+L+2)^{14}}\operatorname{Var}_X p.
\tag{7}
$$

The preceding positive-coefficient estimate also gives \(\Lambda_{J,V}(1)>0\), which does not follow from variation alone. The coefficient in (7) tends uniformly to infinity for \(L\ge D=\kappa a\), for every fixed \(A\), however large.

On the movable endpoint interval \(E\in[L+\tfrac12,L+1]\), the edge distance is at least \(1/2\). The same lower bound is pointwise positive there, with mass tending uniformly to infinity. The cumulative cell mass is absolutely continuous, strictly increasing on that interval, and changes by more than one. It therefore takes a positive integer value \(N\) at some admissible endpoint \(V\).

The accepted unit-weight theorem applies to this signed cell functional, using (7) and its inward version. It supplies exactly \(N\) positive unit atoms in an inset of \((L,V]\), matching every polynomial moment through degree \(k\) in \(u\). Denote this atomic measure by \(Q_n\). No pointwise sign of the original density near a spin-opening endpoint was required.

## Full residual and tail budget

Let \(\mu_n^{\rm cell}\) be the entire current continuous measure on \((L,V]\), and set

$$
\nu_n=Q_n-\mu_n^{\rm cell}.
\tag{8}
$$

Its first \(k\) coordinate moments, including mass, vanish. Since the matched mass \(N\) is positive,
\[
\|\nu_n\|_{\rm TV}\le2\|\mu_n^{\rm cell}\|_{\rm TV}.
\]
The initial upper envelope (2), together with a bounded cumulative \(H^\xi\) error, gives

$$
\|\nu_n\|_{\rm TV}
\le\operatorname{poly}(a+L)L^{-1/2}
\left[
e^{K_0a}\mathbf1_{L\le2C}
+e^{4\pi\sqrt{a(L+1)}}
\right].
\tag{9}
$$

The short cell has reference mass at most \(cL^{-1/2}\), including a spin-opening cell. Constants in (9) are independent of \(A\). At fixed \(a\), the bound is polynomial times \(e^{O_a(\sqrt L)}\) for large \(L\); a crude \(e^{cL}\) replacement is unnecessary.

Apply the actual rectangular finite-measure inverse at cutoff \(B\), followed by its complete zero-band threshold anchor. Its band response is exactly \(\nu_n\), its threshold is zero, and its complete exterior numerator satisfies

$$
|r_{B,J'}[\nu_n](E)|
\le C_0\|\nu_n\|_{\rm TV}\sqrt B\,2^{-k}
e^{C_1B}\sqrt E\,e^{C_2\sqrt E},
\qquad E>B,\quad E>|J'|.
\tag{10}
$$

This is the accepted complete estimate, including all inverse feedback and the direct anchor density. It holds for any \(V<B\) and \(d\le1\), so the larger protecting cutoff in (4) is allowed.

Since \(B\le2L+2\) and \(A_{a,J'}(E)\ge2\pi\sqrt{2aE}\), equations (9)--(10) imply a normalized upper bound of the form
\[
\log\frac{|r_{B,J'}[\nu_n](E)|}{H_{a,J'}^\xi(E)}
\le C_*(a+L)-A\log2\,(a+L)+\log(1/\xi),
\]
after enlarging a fixed constant \(C_*\). Polynomial factors and the supremum over \(E>B\) are absorbed here. In particular \(C_*\) includes the complete inverse constant and \(K_0\), but is independent of \(A,\xi\).

Choose \(A\) sufficiently large first, then \(\xi\) as in (6), and finally increase the charge threshold. The resulting uniform complete budget is

$$
|r_{B,J'}[\nu_n](E)|
\le \frac{(2+L)^{-4}}{64}\,H_{a,J'}^\xi(E)
\qquad(E>B).
\tag{11}
$$

The strict degree margin absorbs \(\log(1/\xi)\) only after \(\xi\) is fixed. There is no circular parameter choice.

## Schedule, history and invariant

Select a row of least front, with any fixed tie order, perform the exact cell update, and replace its front by \(V\). The signed continuum on that cell is now exactly \(Q_n\). Every other point below \(B\), every previous atom, the whole empty shaped band, and the protected gap atom are unchanged. Only the complete tail (11) affects unprocessed points.

Each row advances by at least \(1/2\). In an interval \([q,q+1)\), at most two cells can begin on a given row, and a contributing row has \(|J|\le q\). Thus there are at most \(2(2q+1)\) such cells. It follows that

$$
\sum_n\frac{(2+L_n)^{-4}}{64}<\frac1{32}.
\tag{12}
$$

At every unprocessed point the current numerator is its original numerator plus applicable complete tails. Initial error at most \(H^\xi/4\) and the sum (12) preserve (5), with room to spare. They also preserve the upper envelope used in (9). Points inside \(\Omega_D\) are preserved exactly, rather than estimated by this invariant. This closes the induction for the entire infinite schedule.

Every update is a legal modular completion of a finite signed source with its full threshold correction. It introduces only the selected positive unit atoms; its remaining response is ordinary. The vacuum and threshold are therefore preserved at every finite stage.

## Stabilization and thermal convergence

Only finitely many rows meet a bounded energy interval. Their fronts start at finite values and advance by at least \(1/2\). The least-front rule consequently exhausts every bounded energy region after finitely many steps. Later source cells lie above it, while their protecting cutoffs leave all of its already fixed data unchanged. Only finitely many atoms enter it, and their positive integral multiplicities stabilize.

For each fixed \(a\), (9) and the cell-count bound imply
\[
\sum_n e^{-\tau L_n}\|\nu_n\|_{\rm TV}<\infty
\qquad(\tau>0).
\]
The complete exterior terms are summable as well: (11)--(12) dominate them by a summable multiple of \(H^\xi d\omega\), whose thermal mass is finite for every positive temperature. This uses the exact reference measure at the spin edge; its singularity is integrable.

Thus the full spectral updates converge absolutely in every thermal norm and uniformly on upper-half-plane compact sets. Modularity passes to the limit. Local stabilization removes the continuum everywhere and leaves a locally finite positive integral atomic spectrum. No Hilbert norm is assigned to this infinite atomic limit.

All new atoms lie strictly above their initial row fronts, hence above \(g\). The protected scalar multiplicity at \(g\) remains unchanged. The threshold stays zero and the original vacuum is retained. This proves the conditional conclusion.

## Remaining research premise

Let \(\mathcal M_a^*\) denote the minimum-energy-anchor hybrid's actual full annulus deficit moment with the same fixed positive floor fraction \(\varepsilon=\vartheta>0\) used above. Applying this theorem gives

$$
\boxed{
\limsup_{a\to\infty}a^{-1}\log\mathcal M_a^*
<4\pi\sqrt{.36}
\quad\Longrightarrow\quad
\text{the exact gap }g=.15a
\text{ is attained by integral modular spectra for all large }a.
}
\tag{13}
$$

Consequently that premise would imply
\[
\gamma_{\mathbb Z}\ge\frac{1+.15}{12}=\frac{23}{240}.
\]
The implication includes the annulus, every physical spin edge, all complete anchors, the entire repair history, and the thermal tail limit. The actual deficit cap has not been established, so this is a conditional reduction rather than a new unconditional gap bound.
