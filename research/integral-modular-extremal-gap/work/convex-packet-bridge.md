# Quantitative balance for a convex packet bridge

A convex mixture with a constructed integer reference supplies actual control atoms for every positive mixing weight. Selecting only those literal unit atoms makes the actual third-derivative Peano quantity \(T_3\) exactly zero. This works for an arbitrary discrete real canonical input; it does not assume a frame for that input.

The endpoint gap can also recover the input's higher gap. A sufficiently diluted lower-gap reference contributes less than a prescribed first moment below the target, so every actual unit-cell centroid remains above the target minus that first moment. The low reference atoms need not survive as low integer atoms.

The large-charge balance nevertheless does not close near the best known gap. The dilution needed for a gap \(\kappa a-o(a)\) has rate at least \(4\pi\sqrt\kappa\). Paying for a realized packet frame, and using local curvature interpolation and the spreading of controls over repeated atoms, gives the strict sufficient rate inequality

$$
\boxed{\qquad
\sqrt b\left(2-\sqrt{4b+\theta^2}\right)
>
\sqrt\kappa\left(2-\frac{\theta}{\sqrt2}\right).
\qquad}
\tag{1}
$$

Here \(ba\) is the shaped reserve cutoff and \(0<\theta<1\) is the trace-weight parameter. The largest \(\kappa\) permitted by (1), even before imposing any extra reference cutoff, is

$$
\kappa_{\rm bridge}
=0.072234674613026\ldots.
\tag{2}
$$

This is below the established construction value \(0.142351\). Thus the proved arbitrary-input source envelope and realized packet estimate do not yield the desired integral slope transfer. Equation (2) is a limit of this certification, not an upper bound on admissible integral spectra.

There is also an actual fixed-charge obstruction to removing the reference using only its atoms: for a nonintegral input, the centroid source tends to a nonzero limit, whereas uniformly bounded movements of atoms extracted from the added reference have effect \(O(t)\). The correction cost diverges at least as \(t^{-1/2}\). This obstruction has the same canonical vacuum on both sides.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the uniform cell reserve and tail construction in [quantitative lower bound](quantitative-lower.md), the packet lemma in [canonical source family](canonical-source-family.md), the [source-frame estimate](source-frame.md), and the actual Peano and observed-dual framework in [source-range collapse](source-range-collapse.md). The `polar_lift` helper developed the literal-atom extraction, gap estimate, fixed-charge obstruction, and optimization. No old proof is rechecked here.

## An actual reference reserve

Write \(a=(c-1)/12\), and let the desired shifted gap be \(g=\kappa a\). Choose a known successful canonical initialization at some fixed \(\delta a<g\), followed by its integer tail construction. Its reference will be denoted \(Q_0\).

The raw polynomial reserve in each design cell has the uniform form

$$
\mathfrak b_I\ge
\operatorname{poly}(a+L)^{-1}
\exp\!\left[
2\pi\sqrt a\,\inf_{E\in I}S_J(E)
\right],
\qquad
S_J(E)=\sqrt{E+J}+\sqrt{E-J},
\tag{3}
$$

up to a factor \(e^{-O(\sqrt a)}\) accounting for bounded-cell action oscillation. The accepted estimates supply this throughout the tail starting at \(\delta a\). This is stronger than merely knowing a finite onset at each fixed charge.

If a prescribed integer packet has mass less than \(\mathfrak b_I-1/2\), it can be planted in the cell: subtract the packet from the moment functional, apply the same unit-weight design theorem to the residual, and restore the packet. The original moments and cell mass are unchanged. Consequently the accepted canonical tail argument remains applicable.

For a fixed \(u>0\), use microcells of length comparable to

$$
h_I=e^{-u\sqrt{aE_I}}
\tag{4}
$$

and the finitely many separated sample points required by the discrete observation theorem. In each cluster one can plant a packet with reference multiplicity

$$
N_{I,k}^{\,0}
\ge
\operatorname{poly}(a+E_I)^{-1}h_I
\exp\!\left[
2\pi\sqrt a\,S_J(E_I)-O(\sqrt a)
\right].
\tag{5}
$$

To see that the packet is affordable, use the minimum action in the parent design cell on the right, choose a sufficiently large polynomial denominator, and sum \(h_I\) over its microcells. The total prescribed mass is then less than a fixed fraction of (3). For the macroscopic tail used below, the right side tends exponentially to infinity, so taking integer floors is harmless.

This constructs actual repeated unit atoms with the needed multiplicities. The reserve is not added to a previously selected arbitrary input.

## Extraction from a canonical mixture

Let \(\nu\) be any positive discrete real canonical spectrum at the same charge, supported above \(g\), with integer spins and all-temperature convergence. Form

$$
\nu_t=(1-t)\nu+tQ_0,\qquad 0<t\le1.
\tag{6}
$$

The vacuum is unchanged. At a planted point \(x\) of multiplicity \(N^0\) in \(Q_0\), the mixture has mass at least \(tN^0\). Its actual ordered unit partition therefore contains at least

$$
\lfloor tN^0\rfloor-1
\tag{7}
$$

singleton unit cells at \(x\). If \(tN^0\ge4\), this is at least \(tN^0/2\).

Use only these singleton cells as controls, and assign scale zero to every non-Dirac cell. The selected controls are literal atoms of the actual mixture. Every controlled cell has zero Peano density, and hence

$$
\boxed{\qquad T_3(r)=0.\qquad}
\tag{8}
$$

During collapse of the remaining cells, the control derivative depends only on the movements of these point atoms. It does not depend on the cell-contraction parameter. The prescribed collapse force is independent of the controls as well.

For every fixed \(t>0\), a sufficiently late planted tail satisfies (7) at every selected cluster. It supplies an actual full physical frame. A common later cutoff gives a uniform frame for \(t\) in any fixed interval \([t_0,1]\). The quantitative onset when \(t\) depends on charge is treated below.

## Endpoint gap and actual source

Define the reference's low first moment in row \(J\) by

$$
L_J(g)=\int_{E<g}(g-E)\,dQ_{0,J}(E),
\qquad
L_*(g)=\max_J L_J(g).
\tag{9}
$$

Only finitely many rows contribute. For every actual unit cell \(\mu_i\) of \(\nu_t\), its mean satisfies

$$
m_i
=g+\int(E-g)\,d\mu_i(E)
\ge g-tL_{J_i}(g).
\tag{10}
$$

Thus the centroid spectrum has

$$
\boxed{\qquad
\operatorname{gap}(Q_c)\ge g-tL_*(g).
\qquad}
\tag{11}
$$

No assumption that the low mass in a row is less than one is needed for (10). All control packets can be selected above \(g\); their permitted small movements then preserve the lower bound in (11).

Let \(P_{t,i}\) be the actual unit-cell Peano densities and let \(\ell_2\) be the positive second-derivative envelope, including the allowed control movements. Below the input gap,

$$
\sum_{i:J_i=J}P_{t,i}(E)
\le
t\int_{x<E}(E-x)\,dQ_{0,J}(x),
\qquad E<g.
\tag{12}
$$

Indeed, the positive-part identity gives
\(P_{t,i}(E)\le\int(E-x)_+\,d\mu_i(x)\), and \(\nu\) has no mass there. Above \(g\), the universal actual-cell bound applies:

$$
\sum_iP_{t,i}(E)\le E(2\lfloor E\rfloor+1).
\tag{13}
$$

Consequently,

$$
\begin{aligned}
B_2(t)&\le B_{\rm hi}(g)+tC_{\rm low}(g),\\
B_{\rm hi}(g)
&=\int_g^\infty E(2\lfloor E\rfloor+1)\ell_2(E)\,dE,\\
C_{\rm low}(g)
&=\int_0^g\ell_2(E)
\int_{x<E}(E-x)\,dQ_{0,\rm tot}(x)\,dE.
\end{aligned}
\tag{14}
$$

These are a universal high-energy integral and a finite integral of the known reference. There is no density, ordinary-variance, or unknown counting constant for \(\nu\) in (14).

If the extracted singleton frame has constant \(K_t\), then

$$
\|b_q\|_{\rm obs,*}\le\sqrt{K_t}\,B_2(t)
=:\Xi_t
\tag{15}
$$

for the entire prescribed collapse, not just its endpoint. Here \(b_q\) is the source of the partially collapsed uncontrolled cells. The actual force has integrable observed-dual norm with total at most \(\Xi_t\).

The auxiliary mixture itself contains the lower reference gap. The integer endpoint need not. If this construction produces an endpoint with gap at least \(g-\Delta\), the direct convex segment from \(\nu\) to that endpoint is an exact canonical path with gap at least \(g-\Delta\) at every time. The auxiliary low states are not a claim about that final path.

## Spreading a control over repeated atoms

A small Hilbert coefficient norm is unnecessarily restrictive here. Suppose a cluster consists of \(N\) selected singleton copies at the same point, each assigned the same scale \(s\), and write

$$
w=Ns^2
\tag{16}
$$

for its total observation weight. In the observed Riesz subspace \(\mathcal S\), all \(N\) coefficients are equal. Thus every \(u\in\mathcal S\) satisfies the exact bound

$$
|s u_i|\le\frac{\sqrt w}{N}\|u\|_2.
\tag{17}
$$

An exponentially large \(\ell^2\) radius can therefore still move each physical atom by a very small amount.

There is a corresponding local curvature estimate. Use the separated packet points in a microcell of length \(h\). Polynomial differentiation of \(f'\) at any point in the permitted motion intervals gives

$$
|f''(x)|
\le
\frac{C_n}{h}
\left(\sum_{k=1}^n|f'(x_k)|^2\right)^{1/2}
+C_nh^{n-1}\sup_{I}|f^{(n+1)}|.
\tag{18}
$$

The packet weights in one microcell are comparable. The first term is bounded by \(C_n(h\sqrt w)^{-1}\|f\|_{\rm obs}\). For the remainder, use the accepted higher-derivative envelope and the realized global frame. Taking a sufficiently large fixed interpolation order makes

$$
h^n\sqrt{K_t w}\,
\|e_{n+1}\|_{\mathcal H}
\le1
\tag{19}
$$

uniformly throughout the selected exterior, for sufficiently large charge. The factor \(h^n\) supplies an arbitrarily large fixed multiple of \(-u\sqrt{aE}\); the other exponents are fixed. A sufficiently high fixed reproducer order makes its derivative loss as small as needed. Thus (18) proves the actual leverage bound

$$
\sqrt{\chi_2(x)}
\le\frac{C_n}{h\sqrt w}.
\tag{20}
$$

This is a local estimate in the actual observed norm. It avoids multiplying the curvature term by another full global inverse cost.

Define

$$
p_t=\sup_{\rm cluster}\frac{\sqrt w}{Nh}.
\tag{21}
$$

Equations (17) and (20) show that a radius-\(r\) ball in \(\mathcal S\) moves each selected point by at most \(p_t r h\), and that its nonlinear curvature constant is at most \(C_np_t\), as long as those movements stay inside the selected intervals.

It follows that

$$
\boxed{\qquad \Xi_t p_t\longrightarrow0 \qquad}
\tag{22}
$$

is sufficient for the full collapse, even if \(\Xi_t\) itself grows. To prove this, use the ball of radius \(2\Xi_t\). Its point movements stay in the permitted microcell intervals by (17), and the source-range fixed-point map has nonlinear Lipschitz constant at most \(2C_n\Xi_t p_t\). The same contraction applies at every collapse time because of (8). The integrable force estimate gives the canonical path and integer endpoint.

All physical point movements are bounded by the microcell size. Positivity, local finiteness, integer spin, and thermal convergence are therefore preserved. Only the explicit first-moment loss in (11) affects the endpoint gap.

## Dilution required at large charge

Assume \(\delta<\kappa\) are fixed and

$$
t_a=\exp[-\lambda a+o(a)].
\tag{23}
$$

For the constructed reference, the complete low prefix and its low first moment have rate

$$
\log L_*(\kappa a)
=4\pi\sqrt\kappa\,a+o(a).
\tag{24}
$$

The upper bound follows from the accepted full-prefix Cardy bound. For the lower bound, use a scalar design cell a fixed distance below \(\kappa a\). Its matched integer mass has the scalar Cardy rate, and its distance below the target is bounded below. These arguments use the actual canonical reference, including its integer replacement.

Thus the sufficient gap estimate (11) permits \(o(a)\) loss when

$$
\lambda\ge\lambda_0:=4\pi\sqrt\kappa,
\tag{25}
$$

with polynomial slack at equality. The reference upper bound is polynomial times \(e^{\lambda_0a}\), so \(t_a=a^{-P}e^{-\lambda_0a}\), for sufficiently large fixed \(P\), makes \(t_aL_*(\kappa a)=o(1)\).

The leading inequality in (25) is also necessary for this reference-only centroid bridge. If \(\lambda<4\pi\sqrt\kappa\), choose a fixed \(\eta>0\) with
\(\delta<\kappa-\eta\) and \(\lambda<4\pi\sqrt{\kappa-\eta}\). The mixture then has exponentially many units of scalar reference mass below \((\kappa-\eta)a\). Some whole ordered unit cells lie there. Their centroids remain there, and controls selected only above \(g\) do not move them. Such an endpoint cannot have gap \(\kappa a-o(a)\).

For a fixed curvature exponent \(0<\alpha_2<1\), the accepted envelope in (14) yields

$$
\begin{aligned}
B_{\rm hi}(\kappa a)
&\le \exp[-d a+o(a)],\\
C_{\rm low}(\kappa a)
&\le \exp[(\lambda_0-d)a+o(a)],\\
d&=\alpha_2\pi\theta\sqrt{2\kappa}.
\end{aligned}
\tag{26}
$$

Therefore every admissible \(\lambda\ge\lambda_0\) gives

$$
B_2(t_a)\le e^{-da+o(a)}.
\tag{27}
$$

Increasing \(\lambda\) beyond \(\lambda_0\) does not improve the universal high-energy term.

## Realized frame onset and cost

Select a shaped exterior

$$
S_J(E)>2\sqrt{ba}
\tag{28}
$$

above the target gap. Give each cluster total observation weight proportional to

$$
w_I=e^{\sigma a}W_I,\qquad
W_I=\int_I(1+E)^s
e^{2\pi\theta\sqrt a\,S_J(E)}\,dE.
\tag{29}
$$

The available selected count is at least a fixed fraction of \(t_aN_{I,k}^0\). Equations (4)–(5) imply that literal surviving unit copies and safe scales are available if, with strict margins,

$$
\begin{aligned}
4\pi\sqrt b-\lambda-u\sqrt{2b}&>0,\\
\sigma
&<
4\pi(1-\theta)\sqrt b
-\lambda-2u\sqrt{2b}.
\end{aligned}
\tag{30}
$$

The first inequality ensures that the packet still contains many whole units. The second ensures \(w_I/N\le c_n h_I^2\), so the normalized scales fit inside the actual singleton-cell motion margins. The bounds are uniform over the exterior because \(E\le S_J(E)^2/2\). Take \(u<\pi\sqrt2(1-\theta)\).

The accepted discrete observation theorem now gives a realized frame with

$$
K_t\le
\exp[(k(b,\theta)-\sigma+o(1))a],
\qquad
k(b,\theta)=
4\pi\sqrt b\left(\sqrt{4b+\theta^2}-\theta\right).
\tag{31}
$$

No frame property of \(\nu\) enters (30) or (31).

The same literal packet counts give

$$
p_t
\le
\exp\!\left[
\left(
\lambda+\frac{\sigma}{2}
-2\pi(2-\theta)\sqrt b
+O(u\sqrt b)+o(1)
\right)a
\right].
\tag{32}
$$

The factor \(h^{-3/2}\) in \(\sqrt w/(Nh)\) accounts for the \(u\) term. Combining (15), (27), (31), and (32) gives

$$
\limsup_{a\to\infty}\frac1a\log(\Xi_t p_t)
\le
\frac{k(b,\theta)}2+\lambda
-2\pi(2-\theta)\sqrt b-d
+O(u\sqrt b).
\tag{33}
$$

The normalization parameter \(\sigma\) cancels. Making the observation weight smaller cannot repair this balance.

Use the best allowed dilution \(\lambda=\lambda_0\). For a strict margin, the interpolation and reproducer orders can be fixed sufficiently large and \(u>0\) sufficiently small. Taking their limiting exponents, negativity of (33) is exactly (1). Conversely, if (1) fails for every \(b,\theta\), these displayed bounds cannot make (22) decay. This is a statement about the proved estimates, not a lower bound on the true optimal source cost.

## Exact optimization of the rate criterion

The largest gap parameter certified by (1) is

$$
\sup_{b>0,\ 0<\theta<1}
\frac{
b\left(2-\sqrt{4b+\theta^2}\right)^2
}{
\left(2-\theta/\sqrt2\right)^2
},
\tag{34}
$$

restricted to a positive numerator before squaring. The literal-packet constraint \(b>\kappa\) is automatic when (1) holds, since
\(\sqrt{4b+\theta^2}>\theta/\sqrt2\).

Put \(x=\sqrt b/2\) and \(q=\theta/2\). The square root of the quotient in (34) is twice

$$
\frac{x\left(1-\sqrt{4x^2+q^2}\right)}
{1-q/\sqrt2}.
\tag{35}
$$

For fixed \(q\), write \(z=\sqrt{4x^2+q^2}\). The unique interior maximum satisfies

$$
q^2=2z^2-z,\qquad
x^2=\frac{z(1-z)}4.
\tag{36}
$$

Optimization in \(q\) then gives

$$
q=\frac{z^2}{\sqrt2},
\qquad
z^3-4z+2=0.
\tag{37}
$$

There is a unique root of the cubic in \((1/2,1)\). The fixed-\(q\) maximum and the sign of the remaining derivative show that it is the global maximum; the boundary values are smaller. The optimizer lies within \(0<q<1/2\), as required.

Consequently,

$$
\begin{aligned}
z&=0.539188872810889\ldots,\\
b_*&=z(1-z)=0.248464232247812\ldots,\\
\theta_*&=\sqrt2\,z^2=0.411146729600347\ldots,\\
\kappa_{\rm bridge}
&=\frac{z(1-z)^3}{(1-z^2/2)^2}
=0.072234674613026\ldots.
\end{aligned}
\tag{38}
$$

The calculation allowed the best possible onset within this shaped packet estimate and omitted any further initialization restriction. Such restrictions can only reduce the range. Even this optimized value is below the already established \(\kappa=0.142351\).

This comparison includes the endpoint gap loss, the obligatory exponentially small mixture weight, the survival of actual unit packet atoms, the full angular frame, local curvature leverage, and the physical movement of the repeated copies. Merely observing that every fixed \(t>0\) has a finite frame would miss the failure in (33).

## A fixed-charge obstruction for reference-only continuation

There is a genuine obstruction in addition to the rate comparison. Fix the charge and a nonintegral canonical input \(\nu\) whose gap exceeds \(5/(4\pi)\). Its actual centroid source obeys

$$
b_\nu(f_0)>0,
\qquad
f_0(E)=(1-4\pi E)e^{-2\pi E},
\tag{39}
$$

because \(f_0''<0\) throughout the support and at least one ordered unit cell is non-Dirac.

As \(t\downarrow0\), the actual unit-cell centroids of (6) converge locally to those of \(\nu\). Uniform thermal tails follow from the rowwise CDF bound and the fixed convex family. Therefore

$$
b_t(f_0)\longrightarrow b_\nu(f_0)>0.
\tag{40}
$$

Any chart using only singleton copies extracted from \(tQ_0\), with scales at most \(s_*\), has

$$
G_t(f_0,f_0)
\le
t s_*^2\int|f_0'(E)|^2\,dQ_0(E,J).
\tag{41}
$$

The integral is finite. The actual dual-cost formula implies

$$
\beta_t^2
\ge
\frac{b_t(f_0)^2}{G_t(f_0,f_0)}
\ge\frac{c}{t}
\tag{42}
$$

for sufficiently small \(t\), with the usual infinite-cost convention if the denominator vanishes.

More directly, if every selected reference atom moves by at most a fixed \(D\), the total change of this test is at most

$$
tD\int
\sup_{|v|\le D}|f_0'(E+v)|\,dQ_0(E,J)
=O(t).
\tag{43}
$$

It cannot cancel the positive limit in (40). Thus a reference-only continuation cannot remove the reference at fixed charge while keeping all its physical movements uniformly bounded.

This is a same-vacuum, positive-gap canonical obstruction. It does not use a nonmodular node set or a changed polar source. It does not rule out borrowing control capacity from \(\nu\), allowing a different global deformation, or taking a charge-dependent limit; the constants in (42)–(43) are fixed-charge constants.

## Remaining gap in the transfer

The convex bridge resolves several concrete issues: actual singleton control atoms exist, their covariance term vanishes, the arbitrary input has a universal Peano budget, and the final centroid gap can recover the higher input gap. It also allows controls with a large Hilbert norm while each physical atom barely moves.

The strongest balance proved here still fails before the already known integral gap regime. To reach an arbitrary near-optimal real input, one needs a better estimate for its actual full-angular source than (14), additional control capacity from that input, or a different canonical deformation. Fixed-charge frame existence and the vanishing of \(T_3\) alone do not establish \(\gamma_{\mathbb Z}=\gamma_{\mathbb R}\).
