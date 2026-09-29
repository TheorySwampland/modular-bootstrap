# Exponentially narrow twist window and spectral capacity

Date: 2026-09-29. This note studies a possible route to the unresolved rational-cusp estimate, using the conventions and exact target class in [the problem](../../../input/problem.md). It proves a limitation of the spectral cap and related necessary conditions, not a statement about existence or nonexistence of modular spectra.

The self-dual cap, integer local finiteness, every-temperature convergence, and the fixed-spin Cardy exponential rate do **not** control the BOSW moving window. This remains true after imposing the exact first diagonal self-dual derivative identity and an exact dimension gap. A pair of explicit positive integer spectra has an exponentially large moving-window discrepancy but exponentially small fixed-spin Laplace-transform discrepancy at every fixed inverse twist temperature. Neither member is asserted to be modular invariant.

The [moving-temperature extension](moving-temperature.md) gives a stronger separation on the exact path \(v=e^{\lambda/u}\) used by the odd-spin filtered test: one completed spectrum has a growing positive filtered sum, while the other has a vanishing one, throughout \(\lambda>3A\pi^2\).

## Normalization

Write

\[
A=\frac a2>0,\qquad y=\bar h-A,\qquad J=h-\bar h>0,
\qquad E=\widehat E=J+2y.
\]

The relevant odd-spin width is

\[
w_J=\frac{e^{-2\pi\sqrt{AJ}}}{8\pi^2}.
\tag{1}
\]

[BOSW, Appendix C](https://arxiv.org/html/1906.04184v2#A3), equations (C.7)–(C.9), identifies this width and leaves the requisite double-limit estimate unproved. Its negative integrated vacuum signal has exponential scale \(e^{\pi\sqrt{AJ}}\). The [existing literature audit](../../universal-obstruction/literature-audit.md) records the qualifications and other applicable results.

Let

\[
P(\beta,\theta)=\sum_\alpha d_\alpha e^{-\beta E_\alpha+i\theta J_\alpha},
\qquad \beta_0=2\pi,
\qquad P(\beta_0,0)\le M.
\tag{2}
\]

At a fixed positive spin, denote the twist measure by \(\mu_J\), its cumulative count by \(F_J(Y)=\mu_J((0,Y])\), and its Laplace transform by

\[
L_J(s)=\int_0^\infty e^{-sy}\,d\mu_J(y).
\tag{3}
\]

The corresponding primary contribution at left/right inverse temperatures \(u,v>0\) is \(e^{-uJ}L_J(u+v)\).

## Capacity estimate

Positivity alone gives

\[
N_J(w):=\mu_J((0,w))
\le M e^{\beta_0(J+2w)}.
\tag{4}
\]

There is no factor tending to zero with \(w\). At one chosen large spin, placing
\(\lfloor (M/2)e^{\beta_0J}\rfloor\) states at \(y=w/2\) already has mass at most \(M/2\), for every \(w>0\). Such a finite example obeys all-temperature convergence and integer local finiteness. Thus those conditions cannot add a general width factor to (4).

The exact derivative identity supplies a weighted budget. Define

\[
q(E)=(\beta_0E-\tfrac12)e^{-\beta_0E},
\qquad \sum_\alpha d_\alpha q(E_\alpha)=B.
\tag{5}
\]

If every \(E_\alpha\ge b>1/(2\beta_0)\), this implies

\[
P(\beta_0,0)\le\frac{B}{\beta_0b-1/2}.
\tag{6}
\]

Retaining the positive lower gap \(E_\alpha\ge b>1/(2\beta_0)\), every term of (5) is positive. For \(J>3/(2\beta_0)\), \(q\) decreases on \([J,J+2w]\), so (5) gives the stronger bound

\[
N_J(w)\le\frac{B e^{\beta_0(J+2w)}}{\beta_0(J+2w)-1/2}.
\tag{7}
\]

It still has no useful width factor. At the width (1), either capacity bound is vastly larger than \(e^{\pi\sqrt{AJ}}\) as \(J\to\infty\) at fixed \(A\).

## Integer countermodel

Fix \(1<\gamma<2\), with \(\gamma=3/2\) one concrete choice. Choose an integer onset \(J_0\), eventually as large as necessary. In both spectra, for every integer \(J\ge J_0\), include a common background at

\[
y_J^{\mathrm{bg}}=J^{-1/2},\qquad
m_J=\left\lfloor e^{4\pi\sqrt{AJ}}\right\rfloor.
\tag{8}
\]

At every odd \(J\ge J_0\), add a packet with

\[
n_J=\left\lfloor e^{\gamma\pi\sqrt{AJ}}\right\rfloor,
\qquad y_J^-=\frac{w_J}{2},\qquad y_J^+=2w_J,
\tag{9}
\]

using \(y_J^-\) in the first spectrum and \(y_J^+\) in the second. Each listed positive-spin point means

\[
(h,\bar h)=(A+J+y,A+y).
\]

Include its reflected point \((\bar h,h)\), with the same multiplicity, in each spectrum. Reflection is a choice for this example, not a premise of the target problem. It makes every odd angular derivative at \(\theta=0\) vanish identically.

All multiplicities are positive integers and all spins are integers. Purity holds strictly. Below any fixed total dimension, only finitely many spins occur; their multiplicities are finite. Every positive-temperature sum converges because, for any \(t>0\),

\[
4\pi\sqrt{AJ}-tJ\longrightarrow-\infty
\]

linearly in \(J\). More explicitly, once \(J\ge64\pi^2A/t^2\), the exponent is at most \(-tJ/2\), so a geometric series bounds the tail. The same argument controls every fixed polynomial moment and makes the self-dual mass and the moment (5) of both towers arbitrarily small as \(J_0\to\infty\).

Choose \(J_0\) so large that \(J^{-1/2}>2w_J\) for all \(J\ge J_0\). For all such odd spins,

\[
F_J^-(w_J)-F_J^+(w_J)=n_J,
\qquad
\frac{n_J}{e^{\pi\sqrt{AJ}}}\longrightarrow\infty.
\tag{10}
\]

Indeed \(F_J^-(w_J)=n_J\) and \(F_J^+(w_J)=0\). In contrast, for every fixed \(Y>0\), the cumulative counts agree exactly once \(2w_J<Y\): both include the entire packet or neither does, and the common background cancels. For each fixed \(J\), the discrepancy also vanishes in a neighborhood of \(Y=0\). These two facts do not control the moving evaluation \(Y=w_J\).

Any window \(0<y\le C J^{-1/2}\log J\), with fixed \(C>0\), eventually includes both the background and packet. Its count is the same in both spectra, and

\[
\log(m_J+n_J)=4\pi\sqrt{AJ}+o(1).
\tag{11}
\]

At even spins the count is \(m_J\), with the same logarithmic rate. Thus the examples preserve the stated broad-window Cardy exponential rate in both spin orientations. They do not claim the full coefficient or every conclusion of any modular fixed-spin theorem.

## Fixed-temperature invisibility

The fixed-spin transform difference is exactly

\[
L_J^-(s)-L_J^+(s)
=n_J\bigl(e^{-sw_J/2}-e^{-2sw_J}\bigr)
\quad(J\text{ odd}).
\tag{12}
\]

For \(s\ge0\), the mean-value theorem gives

\[
0\le L_J^-(s)-L_J^+(s)
\le\frac{3s}{16\pi^2}
e^{-(2-\gamma)\pi\sqrt{AJ}}.
\tag{13}
\]

This tends to zero absolutely, uniformly for \(s\) in any bounded positive interval. The cumulative discrepancy (10) simultaneously grows faster than the rational-cusp negative-signal scale. For every fixed integer \(k\ge1\),

\[
\left|\partial_s^k(L_J^--L_J^+)\right|
\le n_J\bigl[(w_J/2)^k+(2w_J)^k\bigr]
\le\frac{2^{-k}+2^k}{(8\pi^2)^k}
e^{-(2k-\gamma)\pi\sqrt{AJ}},
\tag{14}
\]

uniformly for \(s\ge0\). Hence every fixed-order twist-temperature derivative also tends to zero. Exact inverse Laplace uniqueness is untouched: the transforms are different for each \(J\); their asymptotic closeness does not provide stable inversion on a shrinking window.

There is also a useful statement at the hot left-temperature boundary. For the positive-spin difference

\[
D(u,s,\theta)=\sum_{\substack{J\ge J_0\\J\ \mathrm{odd}}}
e^{-uJ+i\theta J}\bigl(L_J^-(s)-L_J^+(s)\bigr),
\]

every fixed finite mixed derivative in \(u,s,\theta\) has a uniformly convergent series for \(u\ge0\), real \(\theta\), and \(s\) in any bounded positive interval. Indeed, the derivative bounds reduce to sums of a polynomial in \(J\) times \(e^{-(2-\gamma)\pi\sqrt{AJ}}\), which converge. These differences tend uniformly to zero as \(J_0\to\infty\), including at \(u=0\) and every rational angular value. This is a regularity statement for the **difference**; the individual positive-spin transforms can diverge at \(u=0\). It still supplies no control when \(s\) grows exponentially with \(\sqrt J\).

Smoothness here does not imply analyticity at the cusp. Fix \(s>0\), put \(d=(2-\gamma)\pi\sqrt A\), and write \(a_J(s)=L_J^-(s)-L_J^+(s)\). Along odd spins, \(a_J(s)\sim[3s/(16\pi^2)]e^{-d\sqrt J}\). At \(\theta=0\) or \(\theta=\pi\), all phases agree, so

\[
|\partial_u^rD(0,s,\theta)|=\sum_{J\ \mathrm{odd}}J^ra_J(s).
\]

Choose an odd integer \(J_r=(2r/d)^2+O(1)\). Keeping that term and using \(r!\le r^r\) gives

\[
\left(\frac{|\partial_u^rD(0,s,\theta)|}{r!}\right)^{1/r}
\ge\left(\frac{4e^{-2}}{d^2}+o(1)\right)r\longrightarrow\infty.
\]

The boundary function therefore has zero Taylor radius in \(u\) at these rational angular values. A proposed proof based on all-order cusp estimates must control derivative growth, beyond merely showing that every fixed derivative exists and is small.

The packet's normalized response satisfies

\[
\frac{|L_J^-(s)-L_J^+(s)|}{n_J}
\le\frac32 sw_J.
\tag{15}
\]

At \(s=c/w_J\), with fixed \(c>0\), that response is exactly \(e^{-c/2}-e^{-2c}>0\). Thus detecting an order-one fraction of the packet by this positive Laplace probe requires inverse twist temperature of order \(1/w_J\), exponentially large in \(\sqrt J\). Bounds confined to fixed \(s\) lose this resolution even when their error tends to zero absolutely.

## Angular derivative

An angular derivative acts on either packet by the same multiplier \((iJ)^r\). It cannot resolve the two nearby twist positions. Including the reflected point, for real \(\theta\), \(\beta>0\), and any nonnegative integer \(r\), the tail-pair difference obeys

\[
\left|\partial_\theta^r(P^-(\beta,\theta)-P^+(\beta,\theta))\right|
\le\frac{3\beta}{4\pi^2}
\sum_{\substack{J\ge J_0\\J\ \mathrm{odd}}}
J^r e^{-\beta J-(2-\gamma)\pi\sqrt{AJ}}.
\tag{16}
\]

The factor follows from the energy displacement \(E_J^+-E_J^-=3w_J\) and the two spin orientations. Every fixed number of thermal derivatives adds only a polynomial factor in \(J\) on a compact interval \(0<\beta_{\min}\le\beta\le\beta_{\max}<\infty\). Consequently all these differences tend uniformly to zero as \(J_0\to\infty\), while the moving-window discrepancy is unbounded along odd spins.

The cap itself supplies, for \(\beta>\beta_0\) and \(r\ge1\),

\[
|\partial_\theta^rP(\beta,\theta)|
\le M\sup_{E\ge0}E^r e^{-(\beta-\beta_0)E}
=M\left(\frac{r}{e(\beta-\beta_0)}\right)^r.
\tag{17}
\]

Purity gives \(|J|\le E\), which is the only spectral input beyond (2). At \(\beta=\beta_0\), a cap alone provides no uniform positive-order angular moment bound: a finite packet at increasing spin with multiplicity of order \(M e^{\beta_0J}\) has bounded cap and angular moment of order \(MJ^r\). All-temperature convergence for each individual spectrum does not change that family statement. A bound such as (17) controls smoothness of the angular transform, not anti-concentration in \(y\) inside one Fourier sector.

## Exact gap and self-dual identity

The countermodel can retain more than a cap. Fix an exact shifted gap \(b>1/(2\beta_0)\), a budget \(B>q(b)\), and a cap \(M>e^{-\beta_0b}\). Add a common scalar primary of multiplicity one and energy \(b\), giving \(h=\bar h=A+b/2\). Let

\[
B'=B-q(b)>0,\qquad M'=M-e^{-\beta_0b}>0.
\]

Choose \(L\) satisfying

\[
L>\max\left\{b,\frac{3}{2\beta_0},
\frac{2B'/M'+1/2}{\beta_0}\right\}.
\tag{18}
\]

Take \(J_0>L\) so large that each reflected tower has self-dual mass less than \(M'/2\) and moment \(Q^\pm:=\sum_{\rm tower}d q(E)<B'\). Choose one positive integer \(N\) with \(Nq(L)>B'\). Since \(q\) is strictly decreasing from \(q(L)>0\) to zero on \([L,\infty)\), there are unique \(x^\pm>L\) satisfying

\[
Nq(x^\pm)=B'-Q^\pm.
\tag{19}
\]

Add a scalar of multiplicity \(N\) and energy \(x^\pm\) to the respective spectrum. Its self-dual mass is

\[
Ne^{-\beta_0x^\pm}
=\frac{B'-Q^\pm}{\beta_0x^\pm-1/2}
<\frac{M'}2.
\tag{20}
\]

Both completed spectra have exact gap \(b\), cap \(M\), and the exact moment (5). Their high-spin differences (10)–(15) are unchanged. The scalar completion also preserves local finiteness, thermal convergence, purity and integer multiplicity. A unique vacuum character may be added independently.

For the unit's vacuum and first modular diagonal derivative, take

\[
B=C_aV_a(2\pi,2\pi),\quad
C_a=2\pi a+\frac12+\frac{4\pi}{e^{2\pi}-1},\quad
V_a(2\pi,2\pi)=e^{2\pi a}(1-e^{-2\pi})^2.
\tag{21}
\]

Whenever \(B>q(b)\), choosing \(M=B/(\beta_0b-1/2)\) meets the strict cap-slack hypothesis automatically. In particular this holds for the fixed-\(\kappa>0\), sufficiently large-\(a\) regime with \(b=\kappa a\). Thus the entire first-order self-dual relation that generated the cap can be retained. Reflection also retains the first angular relation. The construction does not impose the higher modular equations or full \(S\) invariance.

For completeness, the compensating scalar energies approach the same limit as \(J_0\to\infty\): keep \(L,N\) fixed and use \(Q^\pm\to0\) in (19). Since \(q'(x)\ne0\) on \([L,\infty)\), their difference tends to zero. Their contribution to every fixed-order transform derivative on a compact thermal interval therefore tends to zero as well. The closeness statement after (16) survives completion.

## Consequence for the next step

These countermodels rule out upgrading the current cap and broad fixed-spin count alone to the exponentially fine BOSW estimate. They also rule out an inference based only on separate finiteness at each fixed twist and vanishing fixed-temperature transform errors: (10), (13) and (14) exhibit the incompatible scales explicitly.

A successful rational-cusp proof must use additional information from full modularity. Let \(S_J\) be the magnitude of the actual negative vacuum window integral, retaining its polynomial prefactor as well as its exponential scale. A concrete sufficient target is a bound on the signed cumulative discrepancy from the vacuum completion at a specified negative window endpoint \(Y=cw_J\), uniform in large odd \(J\), with error \(o(S_J)\). An alternative is a transform estimate with controlled error on inverse twist temperatures growing as \(1/w_J\), together with a valid inversion or positive approximation argument at that scale. Neither statement follows from the present cap or any fixed finite collection of angular derivatives. The packet construction supplies an explicit test any proposed uniform estimate must exclude through its modular hypotheses.
