# Correlated prefix advancement

An actual tail can be integerized while preserving a fixed complete physical jet block exactly. The construction couples unit-cell choices with nearby actual node movements, covers every spin row including its boundary strip, and preserves the entire previous history. Each control label is used at most once in a sweep.

The result is quantitative. For a block of degree \(K\), a sufficiently late front \(L\), of order at least a constant times \((K+1)^2\) at fixed charge, gives exponentially small total squared repair movement. The increment of every weighted CDF norm from [transport source](transport-source.md) is bounded by a polynomial times \(e^{C_aK-\epsilon\sqrt L}\). A finite part of the same sweep advances an integerized prefix.

This removes the old-row bias of independent centroid or thermal-mean choices in the covered regime. It does not increase the solved physical order. Its degree range is \(K=O(\sqrt{aL})\), with the additional stated onset constants; it does not close the intended fixed-charge regime \(K\asymp L\).

The [entry](../ENTRY.md) was reread in full. The local quantitative input is the achieved [adjacent total-source control](adjacent-total-source-control.md), including its actual source cost and nonlinear estimate. The unit-cell geometry and uniform occupied windows use [boundary capacity](boundary-capacity.md). The helper polar_lift supplied the all-spin tiling and counting argument. No old certificate is replayed.

## The current hybrid state

Fix \(a\ge4\), a common shifted-gap lower bound \(g>1/(4\pi)\), and an actual positive canonical input \(\nu\). Partition every spin row into ordered original unit-mass cells \(\mu_i\). Their hulls are bounded because the row mass is infinite, as follows from the occupied-window theorem.

Fix once and for all a representative \(q_i\) in each original hull, with the same spin. These representatives define a virtual baseline unit quantization; its row CDF discrepancy from \(\nu\) is at most one.

The current state \(Q\) consists of:

* Original measures \(\mu_i\) for unprocessed cells.
* One actual unit label for each processed cell, at an energy within \(1/2\) of its fixed representative \(q_i\).

The vacuum, integer spins, and unit multiplicities are fixed. All existing positions are assumed physical and above the desired gap lower bound. The current physical defect may be arbitrary. The sweep will preserve its chosen finite block exactly; in particular, a block already equal to zero stays zero.

Choose one complete physical germ through degree \(K\ge1\):
\[
\lambda=2\pi\quad\text{for the self-dual S germ},
\qquad
\lambda=\pi\sqrt3\quad\text{for the elliptic ST germ}.
\]
Simultaneous conditions at distinct thermal rates are not included without an additional combined local frame.

## A uniform cell-hull bound

Increase the occupied-window threshold so every allowed width-twelve window has original row mass greater than two. Take the constant \(D_0=D_0(a)\) from boundary-capacity, rounded upward if necessary, and put

$$
D=D_0+24,\qquad D_*=D_0+32.
\tag{1}
$$

For sufficiently large \(L=L_0(a,g)\), every original unit cell whose upper hull endpoint \(u\) is at least \(L\) has hull length at most \(D\).

Indeed, if its lower endpoint is \(\ell\) and \(u-\ell>D\), the interval
\[
[u-13,u-1]
\]
lies strictly inside its hull. Its center \(u-7\) is above the occupied-window threshold, and
\[
u-7-|J|\ge u-7-\ell>D_0.
\]
Its original row mass is greater than two. This contradicts the cell's unit mass, since all original mass strictly between a cell's hull endpoints belongs to that cell.

This proves a uniform bound through the near-edge strip, rather than assuming density there. In particular, an unprocessed cell crossing \(L\) from below has upper endpoint at most \(L+D\).

## A tiling with no control reuse

Set

$$
m=K+1,\qquad
W=16K+14,\qquad
P=32m+2D_*+2D.
\tag{2}
$$

Partition the nonnegative rows and the negative rows separately into consecutive blocks of \(m\) rows. In each block the absolute spin range is
\[
j_{\min},j_{\min}+1,\ldots,j_{\max},
\qquad j_{\max}=j_{\min}+K.
\]
The nonnegative partition starts with \(0,\ldots,K\); the negative partition starts with \(-1,\ldots,-(K+1)\).

For a row block, define patch bases

$$
r_n=\max(L,j_{\min})+nP,\qquad n=0,1,\ldots.
\tag{3}
$$

Assign an original cell to patch \(n\) according to its lower hull endpoint:

$$
\ell_i\in[r_n,r_n+P).
\tag{4}
$$

Every original cell with \(\ell_i\ge L\) belongs to exactly one patch. Its full hull lies in
\[
[r_n,r_n+P+D].
\]
Rows with \(|J|>r_n\) simply have no cells below their physical boundary.

For a patch with base \(r\), choose the donor base

$$
U=r+K+D_*.
\tag{5}
$$

On each row of the block, use the \(K+1\) original occupied windows of radius six centered at

$$
U+7+16k,\qquad 0\le k\le K.
\tag{6}
$$

Every window lies at least \(D_*\) inside the physical cone, because
\[
j_{\max}\le r+K.
\]
Select the baseline unit labels \(q_i\) in these windows.

Every selected donor cell belongs to this same patch. The hull bound gives

$$
\ell_i\ge U+1-D>r,
\qquad
u_i\le U+16K+13+D
=r+17K+D_*+13+D<r+P.
\tag{7}
$$

Thus quantizing all unprocessed owner cells automatically makes all donor labels integral. Earlier patches cannot own these donor labels, and later patches cannot reuse them. Original donor windows are disjoint within a row.

If a selected cell was processed before the present sweep, its current unit label is used at its current position. The allowed previous displacement enlarges the original window by less than one. The same actual occupied-window lower and upper bounds therefore apply.

## The actual local correction

In a patch, first replace every unprocessed owner cell by its fixed unit representative. Already processed cells are not rounded again.

Let \(\sigma\) be this complete fresh increment. It is an arbitrary subcollection of complete original unit-cell replacements, so separately on every selected row:

$$
|\operatorname{CDF}\sigma_J|\le1,
\qquad
\sigma_J(\mathbb R)=0.
\tag{8}
$$

Its support lies in \([r,r+P+D]\), and its total CDF integral is at most
\[
\mathcal B\le(K+1)(P+D).
\]
There is no omitted endpoint source.

Apply adjacent-total-source-control with donor base \(U\), degree \(K\), and reserve width \(W\). A symmetric source enlargement is obtained by taking

$$
d=\max\{U-r,\ r+P+D-U-W,\ 0\}
=O_a(K+1).
\tag{9}
$$

Its achieved adjacent-source factor is consequently

$$
\mathcal B\,e^{\lambda d}(1+d/W)^K
\le\operatorname{poly}_a(K+1)e^{C_a(K+1)}.
\tag{10}
$$

All rows in the present patch, including bulk rows, admit the same actual matrix estimate. The proof uses the monotonicity of
\[
\mathcal A(E,J)=\pi\sqrt a\,[\sqrt{E+J}+\sqrt{E-J}]
\]
under increasing \(E\) and decreasing \(|J|\), together with the occupied windows. Its minimum on the selected current nodes is at least
\[
\mathcal A(U,j_{\max})\ge\pi\sqrt{2aU}.
\]
A restriction such as \(j_{\max}\ge U/2\) is unnecessary for this argument.

The local result therefore gives constants \(A,C,p>0\), depending on \(a,g\) but with \(p\) independent of \(K\), such that the exact correction satisfies

$$
\boxed{
\begin{aligned}
\delta_{\max}(r)
&\le A(1+r)^p
\exp[-2\pi\sqrt{2ar}+C(K+1)],\\
T(r):=\sum_{i\ {\rm in\ patch}}|\delta_i|
&\le A(1+r)^p e^{C(K+1)}.
\end{aligned}}
\tag{11}
$$

The hypotheses include \(K\le\sqrt{aU}/200\) and the actual nonlinear contraction bound. Both hold uniformly for all \(r\ge L\) once

$$
L\ge L_0(a,g)+C_{a,g}(K+1)^2
\tag{12}
$$

with sufficiently large fixed constants. Increase \(L_0,C_{a,g}\) so that every movement in (11) is at most \(1/2\).

These onset constants are at fixed \(a,g\); no charge-uniform onset is claimed. We also take \(L_0>g+2\).

The correction changes the local thermal-polynomial vector by exactly \(-\sigma\)'s vector. Hence the full patch increment annihilates every thermal polynomial of bidegree at most \((K,K)\) in the local normalized energy and spin coordinates.

This preserves every physical coordinate through degree \(K\) in the chosen germ. For the elliptic germ, \((-1)^J\) and its spin-polynomial factors are interpolated exactly on the \(K+1\) selected rows; the stronger local thermal-polynomial equality is exact.

No old defect has been discarded. If \(b_{\rm before}\) is the actual global physical block, then

$$
b_{\rm after}=b_{\rm before}.
\tag{13}
$$

The local target is the entire newly introduced increment, including the new donor-cell rounding. Earlier history is retained in \(b_{\rm before}\).

## Prefix and tail completion

Process patches in increasing order of their bases, with any fixed order for ties. Only finitely many patches meet a bounded energy interval.

After processing all patch bases below a finite \(V\), every previously unprocessed original cell with lower endpoint in \([L,V)\) is integral. The changes are confined to

$$
[L,V+P+D+1].
\tag{14}
$$

All old physical coordinates through \(K\) retain their exact previous values. This is a finite correlated prefix advancement, with true unit weights and nearby actual controls.

If all patches are processed, every original cell with lower endpoint at least \(L\) is integral. Cells crossing \(L\) from below remain in the finite real prefix, and their upper endpoints are at most \(L+D\). Thus the completed hybrid is integral above \(L+D\).

Each control label moves at most once during this sweep. Its previous displacement was at most \(1/2\), and the new displacement is at most \(1/2\), so it remains within one of its original representative. All corrected nodes have a fixed positive margin from the spin boundary and lie far above the gap. Positivity, integer multiplicities, integer spins, and the gap lower bound are preserved.

The baseline unit-cell CDF bound and the displacement bound imply, uniformly during the sweep,

$$
N_{Q_{\rm current}}(X)
\le N_\nu(X+1)+2(X+1)+1.
\tag{15}
$$

This supplies all-temperature convergence and uniform thermal tails. Every bounded band eventually stabilizes. Consequently the exact finite-block preservation (13) passes to the completed tail.

The construction preserves the existing block; it does not make a previously nonzero block vanish.

## Global quantitative cost

The number of patch bases in an energy interval \([E,E+P)\) is at most
\[
C\frac{E+P+1}{K+1}.
\]
One may use the simpler bound \(C(1+E)\) per unit energy shell. It already suffices for all estimates below, with a harmless increase of polynomial exponents.

First, the squared repair movement in a patch is bounded by
\[
\sum_i|\delta_i|^2\le\delta_{\max}(r)T(r).
\]
Summing (11) over all patches yields

$$
\boxed{\quad
\sum_{\text{all repair labels}}|\delta_i|^2
\le
P_{a,g}(K+1,1+L)\,
e^{2C(K+1)-2\pi\sqrt{2aL}}.
\quad}
\tag{16}
$$

Here and below \(P_{a,g}\) is a polynomial of fixed degree. Equation (16) concerns the small correlated repair movements after choosing unit representatives; it is not an assertion about the unweighted transport distance from the full real measure to its integerization.

For the total weighted CDF increment, first compare the fresh baseline replacements with the previous hybrid. Their combined row CDF is bounded by one and supported above \(L\), even when previously processed cells are omitted. Thus their contribution is at most
\[
\int_L^\infty(2E+1)e^{-\epsilon\sqrt E}\,dE.
\]
All repair controls stay above their patch base \(r\), so the exact interval-CDF transport estimate adds at most
\[
\sum_{\rm patches}e^{-\epsilon\sqrt r}T(r).
\]
Using (11) and the patch count proves

$$
\boxed{\quad
D_\epsilon(Q_{\rm after},Q_{\rm before})
\le
P_{a,g}(K+1,1+L,\epsilon^{-1})
e^{C(K+1)-\epsilon\sqrt L}.
\quad}
\tag{17}
$$

The notation on the left means the weighted \(L^1\) norm of the difference of the two actual row CDFs. By the triangle inequality, the same expression bounds the increase of \(D_\epsilon(Q,\nu)\) relative to the original modular input.

For fixed \(K\), (16) and (17) tend to zero as \(L\to\infty\). Total unweighted first-order transport over an infinite sweep need not be finite; the proved quantities are the weighted transport in (17) and the squared repair movement in (16).

## A moving-front preservation criterion

Suppose an independent part of a construction has supplied states with desired physical blocks through orders \(K_n\). Apply finite prefix sweeps, or completed tail sweeps, at fronts \(L_n\). The sweeps themselves preserve all those supplied constraints.

A useful sufficient regime for uniformly controlling the entire added source is

$$
\frac{K_n+1}{\sqrt{L_n}}\longrightarrow0,
\qquad
\sqrt{L_n}\ge n,
\tag{18}
$$

together with the finite initial threshold checks in (12). Polynomial factors in (17) are negligible compared with \(\sqrt{L_n}\), so for every fixed \(\epsilon>0\) the added \(D_\epsilon\) increments are summable. The maximum repair movements and the square roots of the squared costs in (16) are also summable. Taking the initial fronts sufficiently late keeps cumulative displacement within the allowed bound.

This is preservation of the whole actual history by quantitatively controlled correlated integerization. It provides the old-block-preserving preprocessing that independent centroids or a single thermal mean lack.

It does not supply the independent order-raising step. In particular, the earlier hybrid schedule with an old degree comparable to its current prefix front does not satisfy (18), and the local reserve proof requires \(K\lesssim\sqrt{aL}\). No conclusion for the intended fixed-charge \(K\asymp L\) regime is inferred from this sweep. The complete higher-order inherited source and its protected response remain to be estimated there.
