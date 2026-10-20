# Quantitative trace correction

The non-effective frame constant in [trace quotient](trace-quotient.md) can be replaced by a finite, rigorously checkable certificate. The certificate uses the differentiated canonical kernel on a finite energy band, together with an explicit bound on the unobserved tail. It controls the entire physical crossing space, rather than a truncation of its jets. An adaptive search over the energy cutoff and kernel resolution eventually produces a certificate whenever the exponential macro-cell hypotheses of the trace theorem hold.

This is a constructive criterion relative to the actual nodes and certified density bounds. It does not give a useful charge-uniform bound. A low physical jet forces the normalized frame constant to grow at least exponentially with the first usable energy. Consequently, large asymptotic density alone does not prove that the actual source enters the local correction neighborhood.

There are two additional useful deductions. First, the entire framework extends to polynomial weights of any fixed degree, with explicit bounds for arbitrarily many energy derivatives. Second, unit-mass centroid rounding gives an actual source estimate in terms of cell variance; its high-energy contribution is exponentially small under the proved density lower bound.

The [entry](../ENTRY.md) was read in full. The construction uses the canonical \(Q\) kernel and the physical trace reproducer already derived in [trace quotient](trace-quotient.md). No numerical computation or independent review is used here.

## Weighted norm and higher derivative

For a fixed \(s>6\), use the real Hilbert norm

$$
B_s(f)=\sum_{J\in\mathbb Z}\int_{|J|}^\infty
w_s(E)|\partial_Ef(E,J)|^2\,dE,
\qquad
w_s(E)=(1+E)^s.
\tag{1}
$$

As before, this is a norm on derivative traces after quotienting by the exact integer-spin trace null space. Put \(g_J=\partial_Ef(\,\cdot\,,J)\). The elementary recovery formula
\(f(E,J)=-\int_E^\infty g_J(t)\,dt\) gives

$$
\|f\|_\infty\le\frac{\sqrt{B_s(f)}}{\sqrt{s-1}}.
\tag{2}
$$

For an integer \(r\ge1\), define

$$
I_{r,s}
=\int_0^\infty
\frac{(2t+1)t^{2r}}{(1+t)^s}\,dt.
\tag{3}
$$

It is finite exactly when \(s>2r+2\), and

$$
I_{r,s}
=2\,\mathrm B(2r+2,s-2r-2)
+\mathrm B(2r+1,s-2r-1).
\tag{4}
$$

Here \(\mathrm B\) is the ordinary beta integral. Fubini, followed by Cauchy–Schwarz, gives

$$
\sum_J\int_{|J|}^\infty
E^r|f(E,J)|\,d\omega_J(E)
\le\sqrt{I_{r,s}B_s(f)}.
\tag{5}
$$

Indeed, the inner integral after recovering \(f\) is at most \(t^r\), since
\(E^r\le t^{r-1}E\) on \([|J|,t]\).

For completeness, all input-energy derivatives of the canonical kernel have an explicit bound. For \(C_A(x)=\cos(A\sqrt x)\) and \(r\ge1\),

$$
\left|C_A^{(r)}(x)\right|
\le \frac{r!}{(2r)!}A^{2r},
\qquad x\ge0.
\tag{6}
$$

To derive it, differentiate the entire power series. The result is its value at zero, \((-1)^rA^{2r}r!/(2r)!\), times the normalized average of
\(\cos(A\sqrt x\,t)\) against the positive weight
\((1-t^2)^{r-1}\,dt\) on \([-1,1]\). Thus its absolute value is at most its zero-argument magnitude.

Leibniz's rule for the two cosine factors gives

$$
\left|\partial_{E'}^r
\left[C_A(E'+J')C_D(E'-J')\right]\right|
\le
\frac{r!}{(2r)!}(A+D)^{2r}.
\tag{7}
$$

Since \(A^2+D^2=8\pi^2E/m^2\), the canonical denominator series gives the sufficient bound

$$
|\partial_{E'}^r Q_{J,J'}(E,E')|
\le C_rE^r,
\qquad
C_r=
2\zeta(2r)\frac{r!}{(2r)!}(16\pi^2)^r.
\tag{8}
$$

For \(r=1,2\), retain the sharper constants from the trace theorem:

$$
C_1=\frac{4\pi^4}{3},
\qquad
C_2=\frac{32\pi^8}{135}.
\tag{9}
$$

The arithmetic constant and the scalar threshold coefficient disappear after one input-energy derivative. Equations (5) and (8) therefore justify the differentiated modular reproducer and prove

$$
\boxed{
\|\partial_E^rf\|_\infty
\le C_r\sqrt{I_{r,s}}\sqrt{B_s(f)}
\qquad(s>2r+2).
}
\tag{10}
$$

All suprema are over the closed physical cone on integer-spin rows. Thus \(s>2N+4\) controls the Taylor remainder after matching energy moments \(0,\ldots,N\), through the derivative \(f^{(N+1)}\). This is the extension needed when a signed edge layer is replaced by a positive measure with those moments.

For every fixed \(s>6\), all frame and local nonlinear arguments in [trace quotient](trace-quotient.md) remain valid. Their mesh exponent is unchanged:

$$
c>\sqrt2\,\pi.
\tag{11}
$$

The source estimate for cumulative-floor rounding becomes

$$
|\sigma(f)|^2\le C_{H,s}(g)B_s(f),
\qquad
C_{H,s}(g)=
\frac{2(1+g)^{2-s}}{s-2}
-\frac{(1+g)^{1-s}}{s-1}.
\tag{12}
$$

This follows from the same rowwise cumulative discrepancy \(|H_J|\le1\). Physical-cone finite-total-variation sources satisfy
\(|\eta(f)|\le\|\eta\|_{\mathrm{TV}}\sqrt{B_s(f)/(s-1)}\).
Neither statement automatically covers a negative-energy polar source.

## Integral operator on derivative traces

Let

$$
\mathcal G_s=
\bigoplus_{J\in\mathbb Z}
L^2([|J|,\infty),w_s(E)\,dE).
\tag{13}
$$

This ambient derivative-trace space is only an auxiliary space for the certificate. The estimated source and final frame remain restricted to physical traces and their quotient.

Eliminating \(f\) from its reproducer gives, for every physical \(g\),

$$
g=Ag,
\tag{14}
$$

where

$$
\begin{aligned}
(Au)_{J'}(E')
&=\sum_J\int_{|J|}^\infty
\mathcal K_{J',J}(E',t)u_J(t)\,dt,\\
\mathcal K_{J',J}(E',t)
&=\int_{|J|}^t
\partial_{E'}Q_{J,J'}(E,E')\,d\omega_J(E).
\end{aligned}
\tag{15}
$$

For arbitrary \(u\in\mathcal G_s\), these integrals define continuous row functions and satisfy

$$
\begin{aligned}
|\mathcal K_{J',J}(E',t)|&\le C_1t,\\
|\partial_{E'}\mathcal K_{J',J}(E',t)|&\le C_2t^2,\\
\|Au\|_\infty&\le C_1\sqrt{I_{1,s}}\|u\|_{\mathcal G_s},\\
\|\partial_EAu\|_\infty&\le L_s\|u\|_{\mathcal G_s},
\qquad L_s=C_2\sqrt{I_{2,s}}.
\end{aligned}
\tag{16}
$$

In general \(Au\) need not belong to \(\mathcal G_s\). Only its restrictions to finite bands and its finite collections of samples are used below.

## Finite-band certificate

Normalize the high-energy macro-cell weights exactly as in the trace theorem. Thus each cell \(I\), of width \(h_I\le1\), has

$$
\sum_{i\in I}a_i=W_I,
\qquad
W_I=\int_Iw_s(E)\,dE,
\qquad
a_i\le m_i s_i^2\le\frac{m_i}{4}.
\tag{17}
$$

Every row is partitioned above \(\max(E_*,|J|)\), and
\(h_I\le C e^{-c\sqrt{\inf I}}\), with \(c\) as in (11).
Write

$$
S(g)=\sum_i a_i|g_{J_i}(x_i)|^2.
\tag{18}
$$

Let \(P_R\) be restriction to energy at most \(R\), and let
\(\mathcal X_R=P_R\mathcal G_s\). Select every macro-cell whose lower endpoint is at most \(R\). All its nodes lie below \(R+1\). Define the finite sampling map

$$
(V_Rv)_i=\sqrt{a_i}\,v_{J_i}(x_i)
\tag{19}
$$

on these selected nodes. It is applied to continuous functions such as \(Au\), rather than to arbitrary \(L^2\) representatives.

The relevant finite-band operator is

$$
\boxed{
\mathcal C_Ru=
\left(
u-P_RAu,\;
V_RAu
\right),
\qquad u\in\mathcal X_R.
}
\tag{20}
$$

In the second component, \(Au\) is evaluated before restricting the output energy. This includes the final boundary cell, whose nodes may lie in \((R,R+1]\).

Let

$$
\delta_R=
\inf_{\|u\|_{\mathcal X_R}=1}\|\mathcal C_Ru\|.
\tag{21}
$$

Each first-block perturbation \(P_RAP_R\) is Hilbert–Schmidt, by (16), and the second block has finite rank. Thus \(\mathcal C_R\) is the identity embedding plus compact operators.

**Theorem 1.** Under the stated macro-cell hypothesis, there are \(R_0<\infty\) and \(\delta_0>0\) such that

$$
\delta_R\ge\delta_0
\qquad(R\ge R_0).
\tag{22}
$$

This statement has no uniformity over charges, initial energy thresholds, or node families.

### Proof of eventual coercivity

Suppose instead that \(R_n\to\infty\) and \(u_n\in\mathcal X_{R_n}\) have norm one while \(\|\mathcal C_{R_n}u_n\|\to0\). Put

$$
v_n=Au_n,\qquad
r_n=u_n-P_{R_n}v_n,\qquad
z_n=V_{R_n}v_n.
\tag{23}
$$

The last two norms tend to zero. Equation (16) bounds \(v_n\) and \(v_n'\) uniformly over all rows and energies. The weighted cell estimate therefore gives, for fixed large \(L<R_n-1\),

$$
\|u_n\|_{\{E\ge L\}}^2
\le
2\|r_n\|^2+4\|z_n\|^2
+4L_s^2 M(L-1),
\tag{24}
$$

where

$$
M(L)=\sum_{\inf I\ge L}h_I^2W_I
\le P_s(L)e^{-2c\sqrt L}.
\tag{25}
$$

The final boundary cell is sampled in (24), so no unsampled interval near \(R_n\) is omitted. Equation (24) gives uniform tail tightness. On every fixed compact set there are finitely many rows, and the uniform bounds on \(v_n,v_n'\) give local compactness. Since \(r_n\to0\), a subsequence of \(u_n\) converges strongly in \(\mathcal G_s\) to \(u\) with norm one.

Continuity of \(A:\mathcal G_s\to C^1\) in the uniform bounds (16) gives \(u=Au\) on every row. Every fixed sample eventually occurs in \(V_{R_n}\), so \(u\) vanishes at every node. Equation (24) also gives an exponentially small weighted tail.

The analytic uniqueness proof of the trace theorem applies to this fixed point: recover \(f=-\int u\), use \(u=Au\) for the half-strip extension, and use the exponential mesh for its excessive zero density. It forces \(u=0\), a contradiction. This proves (22). No characterization of all fixed points of \(A\) as physical spectra is needed.

### Rigorous finite matrix bound

Let \(P_N\) be a finite-dimensional, weighted piecewise-constant orthogonal projection on \(\mathcal X_R\), with maximum interval width tending to zero. In an orthonormal basis of its range, form

$$
M_N=P_NP_RAP_RP_N,
\qquad
F_N=V_RAP_RP_N.
\tag{26}
$$

Suppose certified operator errors satisfy

$$
\begin{aligned}
\|P_RAP_R-P_NP_RAP_RP_N\|&\le\epsilon_A,\\
\|V_RAP_R-V_RAP_RP_N\|&\le\epsilon_V.
\end{aligned}
\tag{27}
$$

Then

$$
\boxed{
\delta_R\ge\widehat\delta_R:=
\min\left\{
1,\,
\sigma_{\min}
\begin{bmatrix}I_N-M_N\\F_N\end{bmatrix}
\right\}
-\sqrt{\epsilon_A^2+\epsilon_V^2}.
}
\tag{28}
$$

Certified rounding error in the matrix entries or singular value is also subtracted. On the orthogonal complement of \(P_N\), the approximating first block is the identity and its second block is zero. The finite and complementary outputs are orthogonal, which proves the displayed minimum. The remaining difference is bounded by (27).

Every error in (27) has an explicit finite bound. In addition to (16), for \(t,u\) on the same source row and \(t,u\le R\),

$$
|\mathcal K(E',t)-\mathcal K(E',u)|
\le C_1\sqrt{2R|t-u|}.
\tag{29}
$$

This follows by integrating the bound \(C_1E\) against \(d\omega_J\). Output-energy dependence is Lipschitz by (16). On the finite band, multiplying or dividing by \(w_s^{1/2}\) only adds explicit bounded weight factors. These estimates bound the Hilbert–Schmidt error of piecewise-constant approximation.

The denominator series may also be truncated explicitly. For denominators \(m>M\),

$$
\left|\partial_{E'}Q^{(m>M)}_{J,J'}(E,E')\right|
\le\frac{8\pi^2E}{M},
\qquad
|\mathcal K^{(m>M)}(E',t)|
\le\frac{8\pi^2t}{M}.
\tag{30}
$$

The continued arithmetic term does not enter this calculation. The remaining finite integrals can be regularized at a nonzero-spin edge by \(E=|J|\cosh u\); the scalar-origin factor is removable after the energy derivative.

Consequently the matrix bound converges to \(\delta_R\) as its resolution increases. It is a certificate for a compact integral operator with a controlled infinite-dimensional complement, not a finite crossing-jet Gram assumption.

## Explicit full-order frame bound

All terms in the following criterion are finite-band data or explicit scalar tail bounds. Put

$$
\begin{aligned}
V_s(R)&=\sum_{|J|\le R}\int_{|J|}^R w_s(E)\,dE,\\
W_{\mathrm{obs}}(R)&=\sum_{i\text{ selected by }V_R}a_i
\le V_s(R+1),\\
I^{\mathrm{tail}}_{1,s}(R)
&=\int_R^\infty
\frac{(2t+1)t^2}{(1+t)^s}\,dt,\\
d_R&=C_1\sqrt{
[V_s(R)+W_{\mathrm{obs}}(R)]
I^{\mathrm{tail}}_{1,s}(R)},\\
\varepsilon_R&=\sqrt2\,L_s\sqrt{M(R-1)}.
\end{aligned}
\tag{31}
$$

The scalar tail is explicitly

$$
\begin{aligned}
I^{\mathrm{tail}}_{1,s}(R)
={}&\frac{2U^{4-s}}{s-4}
-\frac{5U^{3-s}}{s-3}
+\frac{4U^{2-s}}{s-2}
-\frac{U^{1-s}}{s-1},
\qquad U=1+R.
\end{aligned}
\tag{32}
$$

Also,

$$
V_s(R)\le
\frac{2[(1+R)^{s+2}-1]}{s+2}
-\frac{(1+R)^{s+1}-1}{s+1}.
\tag{33}
$$

In particular \(d_R=O_s(R^3)\), whereas
\(\varepsilon_R\) decays as a polynomial times \(e^{-c\sqrt R}\).
The infinite sum defining \(M\) can be replaced by the explicit upper bound

$$
M(L)\le
C^2e^{2c}
\int_L^\infty
(2E+1)(1+E)^s e^{-2c\sqrt E}\,dE.
\tag{34}
$$

Here \(h_I\le1\) controls the variation of \(\sqrt E\) across a cell. No unobserved individual node is needed in this tail estimate.

**Theorem 2.** Suppose (28) gives \(\widehat\delta_R>0\) and

$$
\eta_R=
\left(1+\frac{d_R}{\widehat\delta_R}\right)
\varepsilon_R<1.
\tag{35}
$$

Then the entire physical trace space satisfies

$$
\boxed{
B_s(f)\le K_R S(\partial_Ef),
\quad
K_R=
\left[
\frac{
\widehat\delta_R^{-1}
+\sqrt2(1+d_R/\widehat\delta_R)}
{1-\eta_R}
\right]^2.
}
\tag{36}
$$

To prove it, split the physical fixed point \(g=Ag\) as
\(u=P_Rg\) and \(t=(I-P_R)g\). The kernel bound gives

$$
\|(P_RA t,V_RA t)\|
\le d_R\|t\|_{\mathcal G_s}.
\tag{37}
$$

Since \(\mathcal C_Ru=(P_RA t,V_Rg-V_RA t)\), its certified lower bound implies

$$
\widehat\delta_R\|u\|
\le\sqrt{S(g)}+d_R\|t\|.
\tag{38}
$$

The cell estimate on the energy tail gives

$$
\|t\|
\le\sqrt2\,\sqrt{S(g)}
+\varepsilon_R\|g\|.
\tag{39}
$$

Combining \(\|g\|\le\|u\|+\|t\|\) with (38) and (39), and absorbing the term in (35), proves (36).

Equations (22), (28), and (31) prove termination of a search that dovetails increasing cutoffs \(R\) and increasingly fine finite matrices, checking (35) for every positive certified lower bound. For all sufficiently large \(R\), the true lower bound is uniformly positive, the finite approximation can retain a fixed positive fraction of it, and the tail factor tends to zero. Dovetailing avoids waiting indefinitely at a smaller cutoff whose operator may not be coercive.

This termination is relative to certified finite node data and certified macro-mesh constants. It is not a uniform numerical complexity estimate for arbitrary real spectra.

## Actual source and Newton criterion

Once \(K_R\) is certified, the local all-order theorem becomes quantitative. With

$$
r_R=\min\left\{\frac12,\frac1{L_s\sqrt{K_R}}\right\},
\tag{40}
$$

it is sufficient to verify the actual source bound

$$
\boxed{
\|b\|_{B_s^*}\le\frac{r_R}{2\sqrt{K_R}}.
}
\tag{41}
$$

The notation means the dual of the completed physical trace quotient, not the dual of an unrelated ambient polynomial space. For ordinary cumulative rounding of a same-polar modular positive reference, equation (12) is a directly available sufficient bound on this norm.

A sharper actual source can be obtained by centering the quantization cells.

### Unit-mass centroid

Partition each row of a positive measure \(\nu\) of infinite row mass into ordered pieces \(\nu_{J,n}\), each of mass one. Quantile splitting handles atoms. Put

$$
x_{J,n}=\int E\,d\nu_{J,n}(E),
\qquad
Q_{\mathrm{cen}}=\sum_{J,n}\delta_{(x_{J,n},J)}.
\tag{42}
$$

The cells can be taken between consecutive unit quantiles, and their centroids remain in their convex hulls. Thus the integer measure preserves the physical cone and the original gap. Repeated centroids are simply integer multiplicities.

At any row energy, at most one mass-one cell straddles that energy. It follows that the centroid count differs from the original cumulative count by at most one:

$$
|Q_{\mathrm{cen},J}([0,E])-\nu_J([0,E])|\le1.
\tag{43}
$$

Consequently, the density-to-macro-cell reserve argument still applies, with an interval discrepancy at most two instead of less than one. In an absolutely continuous positive tail, the centroids are distinct.

Define the total cell variance

$$
\mathcal V=
\sum_{J,n}\int(E-x_{J,n})^2\,d\nu_{J,n}(E).
\tag{44}
$$

The mass and first moment cancel in each cell. Taylor's formula and (10) with \(r=2\) give the actual source estimate

$$
\boxed{
|(Q_{\mathrm{cen}}-\nu)(f)|
\le\frac{L_s}{2}\mathcal V\sqrt{B_s(f)}.
}
\tag{45}
$$

The infinite sum converges absolutely whenever \(\mathcal V<\infty\). This estimate bounds the actual complete physical source, including every angular order.

Suppose the reference has the uniform density lower bound

$$
\rho_J(E)\ge e^{S\sqrt E}
\qquad(E\ge L,\ E>|J|).
\tag{46}
$$

Every unit cell whose lower endpoint \(\ell\) is at least \(L\) has width \(h\le e^{-S\sqrt\ell}\le1\). Its variance is at most \(h^2/4\). Summing \(h^2=\int_I h\,dE\) over the disjoint cells gives the explicit tail estimate

$$
\mathcal V_{\mathrm{tail}}(L)
\le\frac{e^S}{4}
\int_L^\infty(2E+1)e^{-S\sqrt E}\,dE.
\tag{47}
$$

The factor \(e^S\) is a convenient uniform bound for the variation of \(\sqrt E\) across a cell of width at most one; it can be sharpened once \(L\) is fixed. The integral equals

$$
\begin{aligned}
e^{-S\sqrt L}\bigg[
&\frac{4L^{3/2}+2\sqrt L}{S}
+\frac{12L+2}{S^2}\\
&+\frac{24\sqrt L}{S^3}
+\frac{24}{S^4}
\bigg].
\end{aligned}
\tag{48}
$$

Only finitely many cells have lower endpoint below \(L\), including the at-most-one crossing cell per low row. Their variance is an actual finite contribution
\(\mathcal V_{\mathrm{low}}(L)\), which is retained rather than estimated away. Thus
\(\mathcal V\le\mathcal V_{\mathrm{low}}(L)+\mathcal V_{\mathrm{tail}}(L)\)
is a finite-data-plus-tail source certificate.

Combining (41) and (45) gives the concrete sufficient condition

$$
\boxed{
\mathcal V\le
\min\left\{
\frac1{2L_s\sqrt{K_R}},
\frac1{L_s^2K_R}
\right\}.
}
\tag{49}
$$

Under this condition the local theorem constructs an exact modular integer-node spectrum with the same polar datum and gap. This is a conditional construction for the actual background; neither (49) nor its charge-uniform validity is inferred from tail density alone.

## Low-energy obstruction to a uniform estimate

The first physical thermal jet can be taken as

$$
f_0(E,J)=(1-4\pi E)e^{-2\pi E},
\qquad
g_0(E,J)=(8\pi^2E-6\pi)e^{-2\pi E}.
\tag{50}
$$

It is independent of \(J\), belongs to the physical crossing space, and has fixed positive \(B_s(f_0)\).

Suppose all normalized usable cells start at energy at least \(L_0\ge1\). Since their total weight per cell is \(W_I\), their widths are at most one, and there are at most \(2E+1\) rows at energy \(E\),

$$
S(g_0)\le
C_s(1+L_0)^{s+3}e^{-4\pi L_0}.
\tag{51}
$$

Therefore every such frame constant satisfies

$$
\boxed{
K\ge
c_s\frac{e^{4\pi L_0}}{(1+L_0)^{s+3}}.
}
\tag{52}
$$

For \(s=8\), the denominator power is \(11\). Increasing the number of remote nodes does not remove this bound after the weights have been normalized to the polynomial trace norm.

The corresponding source-aware linear obstruction is

$$
\|\text{scaled linear motion}\|_2
\ge
\frac{|b(f_0)|}{\sqrt{S(g_0)}}
\ge
c_s|b(f_0)|
\frac{e^{2\pi L_0}}{(1+L_0)^{(s+3)/2}}.
\tag{53}
$$

This is an inequality for the actual physical defect. A nonzero low-jet source cannot be sent to an arbitrarily remote reservoir at small cost. The constructive certificate detects this conditioning; its eventual termination does not conceal it.

In particular, the polynomial bound \(\sqrt{C_{H,s}(g)}\) cannot by itself establish (41) uniformly when the first usable energy is large. Useful progress must control the actual low-energy source, keep suitable earlier nodes available, or obtain sharper estimates that retain more of the density.

## Retaining the density in the norm

One possible refinement is the weight

$$
w_{s,\rho}(E)=(1+E)^s e^{\rho\sqrt E},
\qquad \rho\ge0.
\tag{54}
$$

The reproducer bounds still hold with
\(I_{r,s,\rho}=\int_0^\infty(2t+1)t^{2r}/w_{s,\rho}(t)\,dt\).
The CDF source is bounded by
\(\int_g^\infty(2E+1)/w_{s,\rho}(E)\,dE\), which gains exponential decay in \(\sqrt g\).

The same proof applies if a macro-mesh exponent \(c>\sqrt2\,\pi\) is chosen with

$$
\rho<2c,
\qquad
2c+\rho<S,
\tag{55}
$$

where \(S\) is a uniform density exponent as in (46). The first inequality makes the weighted cell error summable and gives weighted tail compactness. The second allows the aggregate movement weights to dominate \(w_{s,\rho}\) even at the spin edge. Removing the factor \(e^{\rho\sqrt E}\) from the tail bound recovers the same unweighted analytic exponent \(c\), so the half-strip uniqueness threshold does not change.

This first version preserves some exponential density and fits the finite-band certificate directly. The restriction \(\rho<2c\) can be removed for the qualitative frame by using the higher derivative reproducer.

### Local interpolation

Fix \(\rho>0\). Every \(I_{r,s,\rho}\) is finite, so every energy derivative is bounded by a constant times \(\sqrt{B_{s,\rho}(f)}\), without increasing \(s\) with the derivative order. For an integer \(k\ge2\), one-sided interpolation on the unit interval \([E,E+1]\) gives

$$
|g_J'(E)|
\le C_k\left[
\|g_J\|_{L^2(E,E+1)}^{\alpha_k}
\|g_J^{(k)}\|_\infty^{1-\alpha_k}
+\|g_J\|_{L^2(E,E+1)}
\right],
\qquad
\alpha_k=\frac{2(k-1)}{2k+1}.
\tag{56}
$$

The endpoint estimate follows, for example, by writing Taylor's formula on a shorter interval, bounding its first derivative coefficient by the \(L^2\) norm of that polynomial, and optimizing the interval length. If the optimizing length exceeds one, the last term in (56) supplies the bound. The same one-sided interval works arbitrarily close to a spin edge.

The weighted norm bounds the local \(L^2\) factor by
\((1+E)^{-s/2}e^{-\rho\sqrt E/2}\sqrt{B_{s,\rho}(f)}\).
The higher derivative factor is bounded by (10) with \(r=k+1\) and \(I_{k+1,s,\rho}\). Therefore

$$
\boxed{
|g_J'(E)|^2
\le \Lambda_{k,s,\rho}
(1+E)^{-s\alpha_k}
e^{-\rho\alpha_k\sqrt E}
B_{s,\rho}(f),
}
\tag{57}
$$

where \(\Lambda_{k,s,\rho}<\infty\) is independent of the row, energy, and physical test order.

Substituting (57) into the macro-cell error gives a weighted tail remainder bounded by a polynomial times

$$
\exp\!\left[
-\bigl(2c-\rho(1-\alpha_k)\bigr)\sqrt L
\right]B_{s,\rho}(f).
\tag{58}
$$

Since \(1-\alpha_k=3/(2k+1)\), one can choose a finite \(k\) so that this exponent is negative for every fixed finite \(\rho\).

The compactness argument now works in \(B_{s,\rho}\) without \(\rho<2c\). For its zero-sampled limit, removing the exponential weight from (58) gives an unweighted tail with exponent
\(2c+\rho\alpha_k\). The half-strip uniqueness proof therefore has effective decay parameter

$$
c_{\mathrm{tail}}=c+\frac{\rho\alpha_k}{2}.
\tag{59}
$$

Its required product \(c\,c_{\mathrm{tail}}>2\pi^2\) follows already from \(c>\sqrt2\,\pi\). The normalized upper sampling bound follows by summing the same finite remainder over all high cells. Thus both frame bounds and the local nonlinear correction theorem remain valid.

**Proposition 3.** Given a uniform density exponent \(S\), every fixed choice

$$
c>\sqrt2\,\pi,\qquad
\rho>0,\qquad
2c+\rho<S
\tag{60}
$$

admits an all-order frame and a positive local nonlinear correction radius in \(B_{s,\rho}\). The additional restriction \(\rho<2c\) is unnecessary for this qualitative conclusion.

This larger range preserves an exponential weight arbitrarily close to \(S-2\sqrt2\,\pi\). It strengthens the source estimate, but it does not yet give a useful source-to-radius comparison.

The finite-band certificate above is proved directly for polynomial weights and for the simpler exponential range (55). Its termination proof for the enlarged range (60) needs an output residual buffer beyond the cutoff: \(Au_n\) is known to be close to the truncated \(u_n\) only inside that cutoff, while (56) uses a unit interval to its right. Such a buffer would control the final cells and spin-edge rows. That modified certificate is not asserted here.

No version of this weighted extension makes arbitrary negative-energy polar evaluation continuous. It concerns physical-cone sources and backgrounds whose canonical change has already been represented by a controlled primary modification.

## Constructive status

The polynomially weighted all-order frame constant now has a finite certificate with a proved terminating search. The same certificate supplies an explicit sufficient Newton radius, and centroid rounding supplies a source estimate from actual finite cell data plus a controlled tail. The exponential-weight extension retains more density and has a qualitative all-order frame throughout (60).

The unresolved comparison is numerical or analytic in the actual background: its finite source must lie inside that radius. The lower bound (52) explains why an eventual Cardy density statement alone does not settle this comparison. A canonical positive background obtained by a noncompact primary modification must additionally include the source of that modification; no polar change is silently absorbed into the finite physical-cone estimates.
