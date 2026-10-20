# Exact cancellation with a shared anchor

The finite history of integerizing the original canonical spectrum can be removed from a later band-clearing calculation **exactly**, rather than bounded by its total variation. To obtain this cancellation, use the final band's threshold anchor for the earlier local repairs. This modification remains admissible in the original positive construction after increasing the short-cell moment degree.

The resulting candidate is independent of every earlier atomic design and its evolving continuum feedback. Its positivity still depends on the coherently cleared initial continuum. Thus the identity removes one artificial source of an exponential loss, but does not establish the missing original-charge positivity or improve the gap.

The [entry](../ENTRY.md) was reread in full. The inputs are the accepted ordinary-measure inverse, complete repair, [shaped anchor](shaped-inverse.md), and [short-cell estimates](quantitative-lower.md). The [macroscopic evacuation calculation](macroscopic-evacuation.md) addresses a separate proposed way to obtain that positivity.

## Compatible repair

Fix a final positive-energy band \(D\), for example \(D=\Omega_B\). Let \(\mathcal I_D\) be the ordinary-measure inverse of the low-band completion operator. Choose an exact modular anchor \(\mathcal A_D\) satisfying

$$
[\mu_{\mathcal A_D}]_D=0,
\qquad
[\mu_{\mathcal A_D}]_{\{(0,0)\}}=1.
\tag{1}
$$

The anchor includes its complete induced continuum and its direct seed density. It is not replaced by its induced term alone.

For a finite signed band measure \(\nu\), put

$$
\mathcal T_D\nu
=\mathscr C[\mathcal I_D\nu]
-t(\mathcal I_D\nu)\mathcal A_D.
\tag{2}
$$

This is an exactly homogeneous modular correction, with positive-energy band measure \(\nu\) and zero scalar threshold.

Let \(C\subset D\) be any earlier repair band for which the ordinary inverse exists. Define its repair using the **same** final anchor:

$$
\mathcal T_C^{\,D}\nu
=\mathscr C[\mathcal I_C\nu]
-t(\mathcal I_C\nu)\mathcal A_D.
\tag{3}
$$

Because (1) vanishes on \(C\), (3) has precisely the prescribed measure \(\nu\) on \(C\), zero threshold, and only densities elsewhere. Every prescribed atom retains its exact position and coefficient.

Write \(r_DF=[\mu_F]_D\) and define

$$
\mathcal Q_DF=F-\mathcal T_D(r_DF).
\tag{4}
$$

This operation clears the positive-energy band, preserves the vacuum and any existing threshold, and is idempotent.

## Nested identity

For every finite seed \(w\) supported in \(D\), uniqueness of the ordinary-measure inverse gives

$$
\mathcal I_D\!\left(r_D\mathscr C[w]\right)=w.
\tag{5}
$$

Indeed, the argument on the left is
\(w+[(Rw)d\omega]_D\). Equation (5) uses the actual inverse on measures, including atoms and its integrable scalar density.

Applying (2), (5), and (1) yields

$$
\mathcal T_D\!\left(r_D\mathscr C[w]\right)
=\mathscr C[w]-t(w)\mathcal A_D,
\qquad
\mathcal Q_D\mathscr C[w]=t(w)\mathcal A_D.
\tag{6}
$$

Since \(\mathcal Q_D\mathcal A_D=\mathcal A_D\), the complete earlier repair in (3) satisfies

$$
\boxed{
\mathcal T_D\!\left(r_D\mathcal T_C^{\,D}\nu\right)
=\mathcal T_C^{\,D}\nu,
\qquad
\mathcal Q_D\mathcal T_C^{\,D}\nu=0.
}
\tag{7}
$$

This includes the direct anchor contribution. No cancellation is asserted separately for an inverse term or a raw kernel.

Now take any finite sequence of earlier cell repairs with \(C_i\subset D\):

$$
F_N=F_0+\sum_{i=1}^N\mathcal T_{C_i}^{\,D}\nu_i.
\tag{8}
$$

The residuals \(\nu_i\) may depend on every preceding repair through the current continuum. Linearity does not require independent choices. Equation (7) gives

$$
\boxed{\mathcal Q_DF_N=\mathcal Q_DF_0.}
\tag{9}
$$

Thus the total error contributed by this entire integerization history to the cleared function is zero, even if its separate positive and negative variations have canonical exponential size.

## Use in the original positive construction

The shared-anchor policy is available when constructing the original base, rather than assumed for an arbitrary already completed spectrum.

Take \(D=\Omega_B\), \(B=\kappa a+O(1)\), and process a finite prefix whose local cutoffs lie in \(D\). Its cells have fronts \(L\ge\delta a\), with fixed \(0<\delta<\kappa\). The original short-cell residuals have vanishing row mass and moments through the freely chosen degree \(k_L\).

The accepted estimates bound the induced low-band residual, its inverse, and its threshold response by

$$
|t(\mathcal I_C\nu)|
\le
\operatorname{poly}(a+L)\,
\|\nu\|_{\rm TV}\,2^{-k_L}
e^{c(a+L)}.
\tag{10}
$$

Only the existence of a finite constant \(c\) is needed. This follows by applying the short-cell analytic approximation to \(R\nu\), then the ordinary finite-band inverse and threshold map. The zero row mass removes \(t(\nu)\).

The shared shaped anchor obeys, including its direct density,

$$
|\mathcal A_D^{\rm num}(e,j)|
\le
\operatorname{poly}(B,e)
e^{qB+o(B)}
\qquad(q>4\pi\text{ fixed}).
\tag{11}
$$

Since \(B\le C_{\delta,\kappa}(a+L)\), the extra factor in (11) is another fixed exponential cost in the short-cell estimate. It is absorbed by increasing the constant multiplier in
\(k_L=\lceil A(a+L)\rceil\).
The unit-design reserve loses only a fixed polynomial in that multiplier. Thus its large-\(a\) feasibility and the positive tail invariant survive.

This changes neither the prescribed atoms nor the sign requirement of an individual design step. It changes the finite policy used to generate the original base; it does not retrofit a different continuum beneath arbitrarily preselected final tail nodes.

The global anchor also vanishes on every earlier band, so all previously protected cells remain protected. Subsequent repairs beyond the finite prefix can return to the usual moving anchors.

## Prescribed final band

Let \(\sigma\ge0\) be a chosen finite integral measure on \(D\), for example a single scalar unit atom at the proposed gap. Applying one final complete repair to the current function gives

$$
\begin{aligned}
G_D
&=F_N+\mathcal T_D(\sigma-r_DF_N)\\
&=\mathcal Q_DF_0+\mathcal T_D\sigma.
\end{aligned}
\tag{12}
$$

Its band measure is exactly \(\sigma\), its vacuum is unchanged, and its threshold is unchanged. Every old atomic contribution removed by the first line is at an actual node of the original finite spectrum. Any pending continuous band part is canceled as a continuous measure.

The second line proves that the actual final function does not depend on how the old cells were integerized. Consequently a bound obtained by summing the absolute complete columns of all old atoms can be exponentially larger than the quantity that needs to be estimated in (12).

This does not solve the original capacity problem. In particular, (12) does not show that its exterior density is positive, that it lies within the required positive moment reserve, or that a given fixed completed old tail can absorb every negative companion. If both initialized functions meet the accepted positive tail hypotheses, they can subsequently be coupled while retaining their original finite nodes. The missing hypothesis is the positivity of the coherent right-hand side of (12), not a bound on the already canceled integerization history.

At \(\delta=0.142351,\ \kappa=0.15\), this identity alone does not establish the exponential saving \(\Delta\approx0.331564\) from [the absolute-envelope calculation](original-capacity.md). That calculation concerns a prescribed entire prefix, whereas (9) cancels its complete construction history against the corresponding exterior feedback before taking an absolute value. A useful next estimate must act on the remaining coherent initializer in (12).
