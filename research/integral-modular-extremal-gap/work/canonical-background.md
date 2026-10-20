# Canonical background after infinite edge redistribution

A structured infinite change of the primary background removes the source-space obstruction in [polar trace](polar-trace.md). Start with the exactly modular, signed spectrum obtained by adding the canonical polar-restoration completion to a positive Lorentz boost. At every sufficiently large spin, replace its exponentially thin edge band by a positive ordinary density with the same finitely many energy moments. The replacement can retain an explicit positive density throughout the band. Its complete physical crossing error belongs to a suitable polynomial trace dual, uniformly over all physical derivative orders, and the norm of the sufficiently high-spin part tends to zero.

After an arbitrary finite positive initialization, the resulting background is positive, has any prescribed positive gap below the initialization cutoff, has all-temperature convergence, and has an exponentially large ordinary density uniformly on all sufficiently high rows. Its desired vacuum is the canonical vacuum at the restored charge. Exact modularity is not yet established: the finite-prefix defect and the size of the full defect relative to the nonlinear correction radius remain uncontrolled. This is a construction of a positive approximate background in the correct source space, not an admissible spectrum.

The [entry](../ENTRY.md) was reread in full. The input is the accepted canonical vacuum completion, the exact boost in [asymptotic transfer](asymptotic-transfer.md), the edge formula and positive-temperature cap in [edge transfer](edge-transfer.md), and the polynomial endpoint inequality used in [boost tail reserve](boost-tail-reserve.md). The all-order derivative estimate below extends the differentiated reproducer of [trace quotient](trace-quotient.md). These are new deductions, not independently reviewed. The `physical_cell` helper supplied the positive-gap antichain lemma at the end. No new bound on $\gamma_{\mathbb Z}$ follows.

## Restored signed input

Fix an admissible positive real primary measure $\nu$ at charge parameter $a\ge100$, with positive shifted gap. This is the charge range of the accepted global vacuum remainder estimate used here and causes no restriction on the asymptotic application. Let $w$ be an even bounded continuous probability density supported on $[-T,T]$, and write $\nu_w=L_w\nu$. Choose a fixed charge

$$
A>ae^{2T}.
\tag{1}
$$

Let $M_a,M_A$ be the accepted full canonical modular vacuum completions. The exactly modular signed spectrum

$$
L_w(v_a+\nu)+M_A-L_wM_a
=v_A+\zeta
\tag{2}
$$

has exactly the desired canonical polar data. Its primary part $\zeta$ includes any finite scalar threshold term. Away from that threshold, write

$$
\zeta=\nu_w+\mathcal R,\qquad
\mathcal R=(M_A-L_wM_a)_{\rm primary}.
\tag{3}
$$

It is locally finite in variation and absolutely thermally convergent. Its leading reference density in a row $j=|J|$ is

$$
R_J^{(1)}(E)=
2W_A(\sqrt{E+j})W_A(\sqrt{E-j})
-2K_w(\sqrt{E+j},\sqrt{E-j}),
\tag{4}
$$

where

$$
W_b(z)=\cosh(2\pi\sqrt b\,z)-\cosh(2\pi\sqrt{b-2}\,z).
$$

The density in (4) is relative to $d\omega_J=dE/\sqrt{E^2-j^2}$. Define the exact new-vacuum rate and the old boosted rate by

$$
\gamma=2\pi\sqrt A,\qquad
b_0=2\pi e^T\sqrt a.
$$

Choose once and for all

$$
\max\left\{b_0,\frac{\gamma}{\sqrt2}\right\}
<\beta<\gamma,\qquad
\Delta=\gamma-\beta>0.
\tag{5}
$$

This interval is nonempty by (1). Constants and starting thresholds below may depend on all these fixed parameters and the original input.

The strict inequalities in (5) absorb polynomial factors from the vacuum remainder and the actual row counting estimate. They allow the exact leading exponent $\gamma$ to be retained. A slack lower exponent $\alpha<\gamma$ cannot also be used as an upper bound on the leading vacuum mass.

## Exact edge scale

For $j\ge1$, put

$$
x=E-j,\qquad \xi=\sqrt{x},\qquad r_j=\sqrt{2j}.
$$

Let $z_J(\xi)$ be the density of $\zeta_J$ with respect to ordinary $d\xi$ on $0\le\xi\le1$. There are constants $c,C>0$ and a finite $j_*$ such that, for both signs of $J$ and every $j\ge j_*$,

$$
\boxed{
\begin{aligned}
z_J(\xi)&\ge j^{-1/2}
\left[c e^{\gamma r_j}\xi^2-Ce^{\beta r_j}\right],\\
|z_J(\xi)|&\le Cj^{-1/2}
\left[e^{\gamma r_j}\xi^2+e^{\beta r_j}\right].
\end{aligned}}
\tag{6}
$$

Here are the inputs for both sides of (6). At fixed $A$, the exact cosh difference satisfies

$$
W_A(\sqrt{2j+x})\asymp_A e^{\gamma\sqrt{2j}},
\qquad
W_A(\sqrt x)\asymp_A x,
\qquad 0\le x\le1,
\tag{7}
$$

for sufficiently large $j$. The first comparison follows because the ratio of the lower exponential in $W_A$ to the upper one tends to zero; changing $x$ by at most one changes the upper exponent by a bounded amount. The second follows by continuity after division by $x$, with positive limit $4\pi^2$ at zero. Also

$$
d\omega_J=\frac{2\,d\xi}{\sqrt{2j+\xi^2}}.
\tag{8}
$$

Thus the first term of (4) has precisely the $\xi^2j^{-1/2}e^{\gamma r_j}$ size in (6).

The boosted old leading numerator is at most
$C e^{b_0(\sqrt{E+j}+\sqrt{E-j})}$.
The accepted remainder estimates, before absorption of polynomial factors, are bounded on this edge strip by

$$
\operatorname{poly}(j)
\left[e^{\gamma\sqrt j}
+e^{b_0\sqrt j}
+e^{b_0\sqrt{2j}}\right]
$$

relative to $d\omega_J$. Since $\beta>\max(b_0,\gamma/\sqrt2)$, these terms are bounded by $Ce^{\beta r_j}$. Equation (8) gives the corresponding bounds in ordinary $\xi$ density.

The actual positive boost has the same kind of upper bound; positivity alone is insufficient for the upper line of (6). Write an original energy as $j\cosh u$ and an output energy as $j\cosh r$. Its reference density is

$$
\rho_{w,J}(E)
=\frac12\int
\left[
w\left(\frac{u-r}{2}\right)
+w\left(\frac{u+r}{2}\right)
\right]d\nu_J.
\tag{9}
$$

Only $u\le2T+r$ contributes. For $j\le E\le j+1$, one has $r=O(j^{-1/2})$. The actual two-temperature counting cap in [edge transfer](edge-transfer.md), equation (6), consequently bounds (9) by

$$
\rho_{w,J}(E)
\le\operatorname{poly}(j)e^{b_0\sqrt{2j}}.
\tag{10}
$$

Indeed the largest relevant half-twist is
$j\sinh^2(T+r/2)$, and the cap exponent is
$2\pi\sqrt{2a}\,e^{T+r/2}\sqrt j
=b_0\sqrt{2j}+O(1)$.
The strict gap $\beta-b_0$ absorbs the polynomial in (10). Together with (8), this proves the actual-input contribution to (6). No relative asymptotic comparison of $\nu$ with the vacuum density is required.

## Positive replacement with a retained density

Fix an integer $N\ge1$ and set $m=2N$. Choose a sufficiently large constant $H_N$, and let

$$
h_j=H_Ne^{-\Delta r_j},\qquad
I_J=[j,j+h_j],\qquad
\ell_j=\sqrt{h_j}.
\tag{11}
$$

Increase $j_*$ so that $h_j\le1$. The accepted endpoint polynomial inequality, rescaled to $[0,\ell_j]$, gives

$$
\int_0^{\ell_j}\xi^2P(\xi)\,d\xi
\ge\frac{c_{\rm p}h_j}{(m+1)^6}
\int_0^{\ell_j}P(\xi)\,d\xi
\tag{12}
$$

for every nonnegative polynomial $P$ of degree at most $m$. Therefore (6) implies

$$
\int_{I_J}P(\sqrt{E-j})\,d\zeta_J(E)
\ge
j^{-1/2}e^{\beta r_j}
\left[\frac{cc_{\rm p}H_N}{(m+1)^6}-C\right]
\int_0^{\ell_j}P(\xi)\,d\xi.
\tag{13}
$$

Take $H_N$ large enough that the bracket retains a fixed positive fraction of its first term and also $H_N\ge2C/c$. Then there is

$$
q_j=c_Nj^{-1/2}h_je^{\gamma r_j}>0
\tag{14}
$$

such that the left side of (13) is at least
$q_j\int P\,d\xi$.
The constant $c_N$ may include $(2N+1)^{-6}$.

There exists a positive measure $\widetilde\zeta_J$ on $I_J$ whose density with respect to $d\xi$ is at least $q_j/2$ and is smooth in the interior, and which satisfies

$$
\int_{I_J}(E-j)^k\,d\widetilde\zeta_J
=\int_{I_J}(E-j)^k\,d\zeta_J,
\qquad 0\le k\le N.
\tag{15}
$$

In fact it can match every $\xi$ moment through degree $2N$. To justify the density realization, subtract $(q_j/2)d\xi$ from the truncated moment functional. Equation (13) makes the remainder strictly positive on every nonzero polynomial of degree at most $2N$ that is nonnegative on the interval. Its moment vector lies in the interior of the finite-dimensional positive moment cone.

An interior moment vector has a nonnegative smooth-density representation. One explicit argument first reserves small positive weights at $2N+1$ distinct interior points. The remaining moment vector stays in the moment cone and has a finite positive atomic representation. Replace its atoms and the reserved atoms by narrow interior smooth bumps. The moment error tends to zero. The reserved bump moment vectors form an invertible Vandermonde perturbation, so changing their weights by a sufficiently small amount restores every moment exactly while all reserved weights remain positive. Adding back $(q_j/2)d\xi$ proves the asserted lower density. This argument only uses finite-dimensional moment-cone separation and polynomial interpolation; it makes no infinite-jet claim inside a fixed block.

The ordinary energy density of the replacement obeys, for $j<E\le j+h_j$,

$$
\boxed{\quad
\frac{d\widetilde\zeta_J}{dE}
\ge\frac{q_j}{4\sqrt{h_j}}
\ge c_Nj^{-1/2}
\exp\!\left(\frac{\gamma+\beta}{\sqrt2}\sqrt j\right).
\quad}
\tag{16}
$$

Its $x^{-1/2}$ baseline is integrable at the spin edge; there is no edge atom. Smoothness in ordinary energy at the endpoint is neither asserted nor needed.

The zeroth moment in (15) is positive. Consequently the signed discrepancy

$$
\delta_J=\widetilde\zeta_J-\zeta_J|_{I_J}
$$

has

$$
\begin{aligned}
\|\delta_J\|_{\rm TV}
&\le2\|\zeta_J|_{I_J}\|_{\rm TV}\\
&\le C_Nj^{-1/2}
\left[e^{\gamma r_j}h_j^{3/2}
+e^{\beta r_j}h_j^{1/2}\right]\\
&\le\boxed{\,C_Nj^{-1/2}
e^{(\beta-\Delta/2)r_j}\,}.
\end{aligned}
\tag{17}
$$

The $h_j^{3/2}$ factor in the leading term is essential. The exact exponent $\gamma$ in its upper bound agrees with the exponent used in (11), since $\gamma=\beta+\Delta$.

## Positivity away from the replaced band

The replacement is not hiding a second negative region. On $h_j\le x\le1$, the choice $H_N\ge2C/c$ and (6) give

$$
z_J(\sqrt x)
\ge\frac c2j^{-1/2}e^{\gamma r_j}x.
\tag{18}
$$

After division by $2\sqrt x$, this gives the same exponential lower rate as (16). For $x\ge1$ and sufficiently large $E$, the exact leading cosh product is bounded below by
$c_Ae^{\gamma S_j(E)}$, where
$S_j(E)=\sqrt{E+j}+\sqrt{E-j}$.
The boosted old leading term and both remainder terms are smaller by a strict exponential factor, uniformly in spin. Hence

$$
\frac{d\zeta_J}{dE}
\ge c_A(1+E)^{-1}e^{\sqrt2\gamma\sqrt E}
\qquad(E-j\ge1,\ E\ \text{sufficiently large}).
\tag{19}
$$

The positive term $\nu_w$ only helps this lower bound. Combining (16), (18), and (19), the spectrum obtained by replacing every $I_J$ with $|J|$ sufficiently large has

$$
\boxed{\quad
\frac{d\zeta_J^+}{dE}
\ge c_N(1+E)^{-1}
e^{S_*\sqrt E},
\qquad
S_*=\frac{\gamma+\beta}{\sqrt2},
\quad}
\tag{20}
$$

for all sufficiently large $E>|J|$, with one threshold for all rows. The slightly weaker polynomial factor in (20) accommodates both regions and finitely many small-spin rows.

For the charges in this construction, $S_*>2\sqrt2\pi$; already $A>2$ and $\beta>\gamma/\sqrt2$ imply this stronger inequality. One may therefore choose a mesh exponent

$$
\sqrt2\pi<c<\frac{S_*}{2},
$$

so that the density lower bound supplies both the distinct-node mesh and the usable movement weights required by the trace frame. The density may jump at a replacement endpoint; absolute continuity and the displayed lower bound are sufficient.

## Physical derivative bound in a stronger trace norm

For a real exponent $s>2$ define

$$
B_s(f)=\sum_{J\in\mathbb Z}\int_{|J|}^\infty
(1+E)^s|\partial_Ef(E,J)|^2\,dE.
\tag{21}
$$

Let $\mathcal H_s$ be the Hilbert completion of the physical trace quotient in this norm. For every fixed integer $k\ge1$ and

$$
s>2k+2,
\tag{22}
$$

there is a finite constant $C_{k,s}$, independent of the physical derivative order, angular degree, and evaluation point, such that

$$
\boxed{\qquad
|\partial_E^k f(E,J)|
\le C_{k,s}\sqrt{B_s(f)}
\qquad(E\ge|J|,\ f\in\mathcal F_{\rm phys}).
\qquad}
\tag{23}
$$

This follows from the canonical differentiated reproducer. For the actual canonical kernel $Q$, each $k$th derivative in the physical input energy satisfies

$$
|\partial_{E'}^kQ_{J,J'}(E,E')|\le C_kE^k,
\qquad E\ge|J|,\ E'\ge|J'|.
\tag{24}
$$

For completeness, the $k$th derivative of $\cos(A\sqrt x)$ on $x\ge0$ has absolute value at most
$k!A^{2k}/(2k)!$.
For $k\ge1$, divide by its value at zero and use its representation as the average of $\cos(tA\sqrt x)$ against the normalized positive weight $(1-t^2)^{k-1}dt$ on $[0,1]$. Applying this to the two cosine factors gives a denominator factor $m^{-2k}$. The arithmetic constant disappears after differentiation, and $\sum_m m^{-2k}<\infty$ proves (24).

Differentiating the canonical crossing identity $k$ times removes its input-independent threshold coefficient and gives

$$
|\partial_{E'}^k f(E',J')|
\le C_k M_k(f),\qquad
M_k(f)=\sum_J\int_{|J|}^\infty
\frac{E^k|f(E,J)|}{\sqrt{E^2-J^2}}\,dE.
\tag{25}
$$

Write $g_J=\partial_Ef(\cdot,J)$ and use
$f(E,J)=-\int_E^\infty g_J(t)\,dt$.
Fubini gives

$$
M_k(f)\le\sum_J\int_{|J|}^\infty t^k|g_J(t)|\,dt
\le\sqrt{B_s(f)}
\left[
\int_0^\infty
\frac{(2t+1)t^{2k}}{(1+t)^s}\,dt
\right]^{1/2}.
\tag{26}
$$

The inner antiderivative needed for the first inequality is bounded by
$t^{k-1}\sqrt{t^2-j^2}\le t^k$.
The final integral is finite precisely under (22). This proves (23), including the scalar row. All interchanges first take place on finite physical tests, whose Gaussian decay gives absolute convergence.

## Infinite replacement in the full physical dual

Choose $N$ so that

$$
\kappa_N=(N+\tfrac32)\Delta-\beta>0,
\tag{27}
$$

and choose a fixed $s>\max(6,2N+4)$, for example $s=2N+6$. For any integer cutoff $J_0$ beyond the preceding thresholds, make the replacements in both rows $J=\pm j$ for all $j\ge J_0$. Their sum

$$
\delta_{\ge J_0}=\sum_{|J|\ge J_0}\delta_J
\tag{28}
$$

is a locally finite signed measure with finite thermal variation at every positive temperature.

Taylor expansion of any finite physical test around $E=j$ through degree $N$, followed by (15), (17), and (23), gives

$$
\begin{aligned}
|\delta_J(f)|
&\le
\frac{\|\delta_J\|_{\rm TV}h_j^{N+1}}{(N+1)!}
\sup_{I_J}|\partial_E^{N+1}f|\\
&\le C_{N,s}j^{-1/2}
e^{-\kappa_N\sqrt{2j}}\sqrt{B_s(f)}.
\end{aligned}
\tag{29}
$$

This holds for every physical test, not merely for tests of order at most $N$. The fixed Taylor order is paid for by the stronger trace norm and the physical reproducer.

Summing the two spin signs proves

$$
\boxed{\quad
\|\delta_{\ge J_0}\|_{\mathcal H_s^*}
\le C_{N,s}\sum_{j\ge J_0}j^{-1/2}
e^{-\kappa_N\sqrt{2j}}
\longrightarrow0
\qquad(J_0\to\infty).
\quad}
\tag{30}
$$

The mass of a positive replacement equals the signed mass of its old cell and is at most the old total variation. Since $h_j\le1$, for every $\lambda>0$ its thermal mass is at most $e^\lambda$ times the old cell's thermal variation. This proves the all-temperature assertion in (28) and thermal convergence of the positive tail.

The change in (28) has infinitely many nontrivial high-spin components and need not have bounded cumulative discrepancy or finite total variation. It therefore lies outside the perturbations excluded by [polar trace](polar-trace.md). More precisely, the unbounded polar-restoration source is already carried by the signed background $\zeta$ in (2); the infinite redistribution makes its tail positive while leaving only the continuous physical defect (30).

## Finite initialization and exact remaining requirement

Increase the integer $J_0$ so that all non-edge points above energy $J_0$ satisfy (19). After (28), the tail above $J_0$ is positive and satisfies (20). Replace the finite spectral measure at energies at most $J_0$ by any positive finite ordinary-density measure supported in $[g,J_0]$, where $0<g<J_0$ is the desired shifted gap. In particular, all scalar threshold mass is included in this finite replacement. Denote its discrepancy by $\eta$ and the resulting positive background by $\bar\nu$.

This operation is permitted as a finite measure construction and gives gap at least $g$, ordinary densities, and all-temperature convergence. It is not asserted to preserve modularity. Since

$$
|f(E,J)|\le
\frac{\sqrt{B_s(f)}}{\sqrt{s-1}(1+E)^{(s-1)/2}}
\qquad(E\ge|J|),
\tag{31}
$$

its physical source is continuous:

$$
\|\eta\|_{\mathcal H_s^*}
\le\frac{\|\eta\|_{\rm TV}}{\sqrt{s-1}}.
\tag{32}
$$

Exact modularity of (2) now identifies the full canonical-vacuum defect of $\bar\nu$ as

$$
D_A(f)=v_A(f)+\bar\nu(f)
=\eta(f)+\delta_{\ge J_0}(f).
\tag{33}
$$

Thus $D_A\in\mathcal H_s^*$. This establishes source-space membership with the canonical vacuum after a structured infinite change of the positive-spectrum background.

The cumulative-floor integer measure $Q$ of $\bar\nu$ has the same positive gap and all-temperature convergence. Its additional rounding source obeys

$$
\|(Q-\bar\nu)\|_{\mathcal H_s^*}^2
\le
\int_g^\infty\frac{2E+1}{(1+E)^s}\,dE
=
\frac{2(1+g)^{2-s}}{s-2}
-\frac{(1+g)^{1-s}}{s-1}.
\tag{34}
$$

The lower density (20) supplies an exponential distinct-node mesh and the corresponding usable cell weights. The trace sampling argument extends to any fixed $s\ge8$ by changing its polynomial weights: its differentiated reproducer still uses the finite bounds $M_1,M_2$, while exponential mesh decay dominates the altered polynomial tail weights. This gives the relevant finite frame constant, without making that constant effective.

Equation (30) makes the *high-spin redistribution part* arbitrarily small. It does not make (32) small, and increasing $J_0$ changes both the finite initialization and the frame. The source norm of (33) plus (34) has not been shown to lie within the nonlinear correction radius. Consequently no exactly modular positive background, and no exact integral spectrum, has been produced.

For asymptotic parameters $T=o(1)$ and $A=a+o(a)$, the choice $g=e^{-2T}g_{\rm input}$ nearly preserves the original shifted gap. It is an available gap for the approximate background, not a proved admissible gap at charge $A$. As the strict charge margin shrinks, the necessary moment order in (27) and the trace exponent $s$ may grow. No uniform control of the starting threshold, finite-prefix cost, frame constant, or nonlinear radius is supplied.

The next target is a source-dependent continuation estimate comparing the actual initialized defect with its own frame and nonlinear radius as $T\downarrow0$ and $A\downarrow a$. Small transport changes on a fixed finite prefix can have small physical source norm even when an atomic measure and its smoothing are not close in total variation. Such finite-prefix smallness alone gives no comparison with the possibly rapidly diverging frame constant, the changing trace exponent, or the shrinking correction radius. Taking a narrow boost therefore does not by itself close the construction.

## Why an additive positive reserve cannot replace redistribution

There is a simple obstruction to obtaining a same-vacuum background by adding a nonnegative modular reserve. Let two exactly modular primary measures have identical polar data, and suppose their difference $\lambda\ge0$ is supported at $E\ge g>0$. Its reduced transform has no polar part. Put

$$
P(y)=\int e^{-2\pi yE}\,d\lambda(E,J).
$$

If $\lambda\ne0$, then $0<P(1)<\infty$. Radial modularity and positivity give, for every $y>1$,

$$
\frac{P(1)}y
\le P(y)=y^{-1}P(1/y)
\le e^{-2\pi g(y-1)}P(1).
\tag{35}
$$

This would require $2\pi g\le\log y/(y-1)$ for every $y>1$, which is impossible as $y\to\infty$. Therefore $\lambda=0$.

Positive exactly modular spectra with the same vacuum and positive gap thus cannot strictly dominate one another as measures. A nonzero positive homogeneous modular reserve necessarily has support arbitrarily near zero, in the scalar row. The background construction above instead makes a signed redistribution of existing spectral mass. The decisive new interface is that this infinite redistribution achieves both a positive all-row density and a canonical-vacuum defect in the full physical trace dual; exact nonlinear correction remains the missing step.
