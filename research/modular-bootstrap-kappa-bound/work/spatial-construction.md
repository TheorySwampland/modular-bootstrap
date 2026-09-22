# Spatial shell control

This route allows a nonzero correction inside a bounded exterior shell and controls the remote tail by the quadratic energy of the complete seed. It uses the inherited canonical completion, positive compression, ordinary-measure smoothing, and exterior energy estimate from [round 11](../input/source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md), together with the source rate proved in [the sharp theorem](../output/inverse-rate.md). It applies the previously read Markdown skill.

No improved κ is proved here. The new result is an exact spatial feasibility criterion, including its threshold and remote-tail obligations. A positive shell bump cheaply cancels one thermal obstruction, but adjacent windows exclude every nonnegative shell profile within the reserve at the stated benchmark. Signed profiles remain unresolved. The independent [review](spatial-review.md) checks the complete criterion and this obstruction.

## Seed freedom

Fix \(0<\kappa<\beta<\gamma<1\), and put \(b=\kappa a\), \(B=\beta a\), \(C=\gamma a\). Let \(L=\Omega_B\) and \(A=\Omega_C\setminus\Omega_B\). Work first with the vacuum-only deletion source

\[
\nu=n\,d\omega=-\mathbf1_{0<E\le b}q^{\rm vac}_a(E,J)\,d\omega.
\]

It is both an ordinary finite signed measure and a Hilbert numerator on L. The scalar zero is controlled by the vacuum numerator's \(O(E)\) factor. Atomic markers are treated separately, not inserted into a Hilbert energy.

Use the block decomposition

\[
P_C=\begin{pmatrix}P&K\\K^*&D\end{pmatrix},\qquad
P=P_B,\qquad K=\mathcal R_{LA},\qquad
S=D-K^*P^{-1}K.
\tag{1}
\]

All three compressed spaces are finite-band spaces. Inherited coercivity makes P and S positive and invertible. The shell reference mass is finite, including integrable spin openings.

Set

\[
w=P^{-1}n,\qquad g=K^*w,
\qquad T\eta=\binom{-P^{-1}K\eta}{\eta}.
\tag{2}
\]

The ordinary seed corresponding to w is exactly \(T_B\nu\), since \(P^{-1}n=n-P^{-1}\mathcal R_Bn\). Ordinary integrability of its scalar component follows from the inherited smoothing identity; one does not apply an unbounded scalar mass functional to an arbitrary Hilbert vector.

For any shell numerator \(\eta\in H_A\), the full seed

\[
\sigma=\binom w0+T\eta
\]

has complete ordinary output n on L and

\[
r=g+S\eta
\tag{3}
\]

on A. Its output beyond \(\Omega_C\) is just \(\mathcal R\sigma\), since the entire direct seed is supported in \(\Omega_C\).

Let \(t=\mathfrak a(w\,d\omega)\). The shaped threshold row on A represents the bounded functional

\[
\mathfrak a((T\eta)\,d\omega)=\langle\zeta,\eta\rangle_A.
\]

Therefore a prescribed threshold change s is exactly

\[
\langle\zeta,\eta\rangle=s-t.
\tag{4}
\]

For direct initialization from MWK, \(s=6\) cancels its threshold \(-6\). For a zero-threshold local repair, \(s=0\). This allows the high seed and threshold correction to be selected together rather than estimating their exterior outputs separately.

The family (2) exhausts compact Hilbert seed variations with high part supported in A and zero output on L. It is infinite dimensional, subject to one threshold equation. A general source-dependent normalized anchor realizes this freedom when its multiplying threshold coefficient is nonzero; the particular least-norm anchor \(\mathbf1_A\zeta/\|\zeta\|^2\) is a much smaller prescription. If that coefficient vanishes, arbitrary homogeneous additions remain available even though changing the normalized anchor alone does nothing.

## Energy identity

The low seed and compensated shell lift are orthogonal in the \(P_C\) form:

\[
\left\langle\binom w0,P_CT\eta\right\rangle=0.
\]

Consequently the exact total energy is

\[
\boxed{\langle\sigma,P_C\sigma\rangle
=Q_B^{\rm seed}+\langle\eta,S\eta\rangle,
\qquad Q_B^{\rm seed}=\langle n,P_B^{-1}n\rangle.}
\tag{5}
\]

This is different from merely bounding the norm of \(P_C^{-1}\).

The source energy in the sharp theorem is \(Q_B^{\rm response}=\langle h,P_B^{-1}h\rangle\), where \(h=\mathcal R_Bn=(P_B-I)n\). The distinction is material but does not change their leading exponents. Direct expansion gives

\[
Q_B^{\rm response}
=Q_B^{\rm seed}+\langle n,P_Bn\rangle-2\|n\|^2.
\tag{6}
\]

The direct-source Hilbert norm and polynomial operator norm give \(|\langle n,P_Bn\rangle-2\|n\|^2|\le\operatorname{poly}(a)e^{8\pi\sqrt\kappa a}\). The proof of the sharp response rate applies to the vacuum-only source; theta terms were exponentially smaller in its source pairing. Since \(M(\kappa,\beta)>\sqrt\kappa\), (6) proves

\[
\lim_{a\to\infty}a^{-1}\log\sqrt{Q_B^{\rm seed}}
=4\pi M(\kappa,\beta).
\tag{7}
\]

Thus a high seed cannot lower the total compact-seed energy below its source-fixed value. It can nevertheless change where the complete output appears.

## Remote tail

The exterior energy estimate in round 11 §5.2 applies to any Hilbert seed supported in \(\Omega_C\), not only to a source inverse. It gives

\[
|(\mathcal R\sigma)_J(E)|
\le10^8C(E+2)^2\sqrt{\langle\sigma,P_C\sigma\rangle},
\qquad (E,J)\notin\Omega_C,
\tag{8}
\]

for sufficiently large C. It uses a local observation interval, finite-band positivity, and polynomial approximation; the coarse coercivity appears only in a suppressed analytic remainder.

Let the critical comparison be

\[
H_{a,J}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
e^{2\pi\sqrt a\mathcal S(E,J)},
\qquad \epsilon_0=(2^{20}66^6)^{-1}.
\]

This H is the inherited reserve for integrated polynomial-moment positivity. It is not a pointwise lower bound on the vacuum numerator: the latter vanishes at nonzero-spin openings while H does not. Passing a small complete error against H to positive integer spectra still uses the inherited signed-cell completion theorem.

The same exterior monotonicity used in round 13 then gives

\[
\sup_{\Omega_C^c}\frac{|\mathcal R\sigma|}{H_a}
\le\operatorname{poly}(a,C)e^{-4\pi\sqrt{aC}}
\sqrt{Q_B^{\rm seed}+\langle\eta,S\eta\rangle}.
\tag{9}
\]

In particular, if the shell lift has energy at most the base exponent,

\[
\limsup a^{-1}\log\sqrt{\langle\eta,S\eta\rangle}
\le4\pi M(\kappa,\beta),
\tag{10}
\]

then the remote relative tail tends to zero exponentially whenever

\[
M(\kappa,\beta)<\sqrt\gamma.
\tag{11}
\]

This leaves a bounded shell problem: choose a nonzero r with \(|r|\le\varepsilon H_a\), for a small constant \(\varepsilon\), while satisfying (4) and (10). The shell and tail together control the complete correction. Exact threshold cancellation, low deletion, and modularity are built into this criterion, rather than deferred.

For bounded r, the reconstructed \(\eta=S^{-1}(r-g)\) is also bounded on A: write \(S=I+K_{\rm smooth}\), so \(\eta=r-g-K_{\rm smooth}\eta\). Finite-band kernel smoothing makes the last term bounded. Thus this particular reconstruction does not introduce an uncontrolled unbounded direct density. Pointwise shell control is stronger than a sampled or averaged weighted least-squares fit.

## Exact spatial criterion

Define \(u=S^{-1}\zeta\) and

\[
d_s=\langle u,g\rangle+s-t.
\]

In output coordinates, (4) is the single equation

\[
\langle u,r\rangle=d_s.
\tag{12}
\]

The unconstrained minimum pointwise relative shell norm is therefore exactly

\[
\boxed{\inf\|r/H_a\|_\infty
=\frac{|d_s|}{\int_AH_a|u|\,d\omega},}
\tag{13}
\]

provided u is nonzero. The extremizer is \(r=d_sH_a\operatorname{sgn}(u)/\int_AH_a|u|\). This follows directly from weighted Hölder duality. If u vanishes, feasibility instead requires \(d_s=0\). Formula (13) does not control the energy cost \(\langle r-g,S^{-1}(r-g)\rangle\), so it is not a complete construction estimate.

There is an exact simultaneous criterion. Given \(R>0\) and \(\varepsilon>0\), a shell seed with

\[
|g+S\eta|\le\varepsilon H_a,\qquad
\langle\zeta,\eta\rangle=s-t,\qquad
\langle\eta,S\eta\rangle\le R^2
\tag{14}
\]

exists if and only if, for every \(y\in H_A\) and \(\xi\in\mathbb R\),

\[
\boxed{
|\langle y,g\rangle+\xi(s-t)|
\le\varepsilon\int_AH_a|y|\,d\omega
+R\|S^{1/2}y-\xi S^{-1/2}\zeta\|.
}
\tag{15}
\]

To derive this, write \(r-S\eta=g\), pair with y, and add the threshold equation multiplied by ξ. The shell box has support function \(\varepsilon\int H_a|y|\), and the S-energy ball has support function \(R\|S^{1/2}y-\xi S^{-1/2}\zeta\|\). Necessity follows by addition. For sufficiency, the product of these two balls is weakly compact at each fixed a, because A has finite measure and H is bounded there. Its bounded linear image in \(H_A\times\mathbb R\) is weakly compact and convex. Separation gives precisely (15). No finite-dimensional truncation is hidden in the equivalence.

Unlike the old rate envelope, (15) retains both the spatial vacuum weight and the relative position of g and the small Schur directions. The missing estimate is now explicit: prove (15), for instance at the numerical geometry below, with R at the base exponent and a fixed small ε. Unweighted inverse norms do not decide this inequality.

For analytic exploration a quadratic surrogate also has a closed solution. Let \(W=H_a^{-2}\), \(A_W=S^{1/2}WS^{1/2}\), \(b_S=S^{-1/2}g\), \(v_S=S^{-1/2}\zeta\). Minimizing the weighted shell square plus \(\lambda\langle\eta,S\eta\rangle\), subject to (4), is a resolvent problem for \(A_W+\lambda I\). This suggests using its weighted spectral measure rather than the already-sharp unweighted inverse eigenvalue. Such an L² surrogate still needs a pointwise upgrade or direct verification of (14).

## Zero-shell countercheck

Setting r identically zero forces \(\eta=-S^{-1}g\), and block inversion gives

\[
Q_B^{\rm seed}+\langle g,S^{-1}g\rangle
=\langle n,P_C^{-1}n\rangle.
\tag{16}
\]

The remaining threshold defect is \(d_s=s-\mathfrak a(T_C\nu)\). Correcting it outside C gives precisely enlarged protection with the same original low source. Its energy rate is \(4\pi M(\kappa,\gamma)\), so merely canceling a larger shell cannot improve the historical optimization. The only new freedom in (14) is the nonzero shell profile permitted by the positivity budget.

## Concrete geometry

Take the exact rational values

\[
\kappa=\frac1{10},\qquad\beta=\frac15,\qquad\gamma=\frac14.
\]

Then

\[
M_\beta=\frac1{\sqrt{10}}+\frac1{\sqrt{50}}
=0.457649122254147\ldots,
\qquad M_\beta^2=0.209442719099991\ldots<\gamma,
\]

whereas

\[
M_\gamma=\frac1{\sqrt{10}}+\sqrt{\frac3{80}}
=0.509876933327208\ldots>\sqrt\gamma.
\]

An energy-affordable nonzero shell profile would give the strictly negative remote relative rate

\[
4\pi(M_\beta-\sqrt\gamma)
=-0.532196825597799\ldots.
\tag{17}
\]

Exact shell clearing instead has positive rate \(4\pi(M_\gamma-\sqrt\gamma)=0.124117204723022\ldots\). Thus this geometry distinguishes the new criterion from relabeling the old protection parameter.

## Positive bump test

The normalized thermal witness \(v_C\) in the sharp theorem is eventually positive at every fixed macroscopic energy fraction below C. Choose the scalar numerator \(\rho_{a,0}(E)=E\mathbf1_{[B+1,B+2]}(E)\), with every other spin component zero. Then \(\rho_a\,d\omega\) has unit ordinary mass, and its numerator has polynomial height. Define

\[
A_a=-\frac{\langle v_C,\nu\rangle}{\langle v_C,\rho_a\rangle}>0.
\tag{18}
\]

The numerator is eventually negative, and the denominator is eventually positive. Thus adding the positive shell output \(A_a\rho_a\) cancels this one thermal overlap exactly. Its amplitude has rate

\[
\lim a^{-1}\log A_a
=4\pi\left[M(\kappa,\gamma)-\sqrt{\gamma(\gamma-\beta)}\right].
\tag{19}
\]

The unit-mass normalization of \(\rho_a\) costs only a polynomial in a. At the geometry above, the bracket is

\[
0.398073534452219\ldots<\sqrt\beta=0.447213595499958\ldots.
\]

Consequently the bump's relative size compared with the critical shell vacuum weight decays at rate

\[
-0.617512219138117\ldots.
\tag{20}
\]

This proves that the strongest single cutoff-C thermal witness does not obstruct a small positive shell replacement. It is a concrete admissible output profile for that one moment, not an existence proof for (14). Three obligations remain: its full threshold equation (12); its S-inverse energy cost; and simultaneous control of the continuum of other near-null directions. In particular, a single exact scalar moment cancellation cannot be silently upgraded to cancellation of all exponentially ill-conditioned directions. A second bump can impose the threshold only when the resulting two moment vectors are independent and the required coefficients obey the positivity budget; no such sign or conditioning estimate is currently supplied for the actual threshold row.

The exact radical signs and numerical margins are checked by [verify-shell.py](verify-shell.py), with [shell-certificate.json](shell-certificate.json). The floating decimals above are displays only. No numerical Schur matrix or spectral node list was computed.

## Adjacent-window obstruction

The one-bump construction in (18) fails the required energy cap. This can be proved with the adjacent window order, rather than inferred from an uncomputed Schur matrix.

For each fixed integer \(\nu\ge32\), let \(v_C^{(\nu)}\) be the sharp theorem's window built from orders \(\nu,\nu+1\). Its macroscopic leading coefficient is \(G_\nu(x)\), where \(x=1-E/C\). Put \(z=-\tfrac12\log x\). The exact coefficient identity is

\[
G_\nu(x)=4e^{z/2}\int_0^z
\sinh((\nu+1)t)\sinh(t/2)\,dt.
\tag{21}
\]

It follows that \(G_{\nu+1}(x)/G_\nu(x)\) strictly increases as x decreases. Indeed, it is a weighted average on \([0,z]\) of

\[
\frac{\sinh((\nu+2)t)}{\sinh((\nu+1)t)},
\]

which strictly increases in t. To verify the latter, differentiate its logarithm and use strict increase of \(s\coth(st)\) in s, since \(\sinh(2st)>2st\). Increasing the upper endpoint of an average of a strictly increasing function strictly increases that average.

At the stated geometry, the weighted deleted source concentrates at \(E/a=\kappa\): the scalar source phase is strictly increasing through κ because \(\kappa<\gamma/(1+\gamma)=\beta\). The all-spin vacuum bounds make every macroscopic energy interval bounded away from κ exponentially smaller. The signed vacuum remainder is also exponentially smaller. Uniform fixed-order window asymptotics therefore imply

\[
\frac{\langle v_C^{(33)},\nu\rangle}
{\langle v_C^{(32)},\nu\rangle}
\longrightarrow
\frac{G_{33}(1-\kappa/\gamma)}{G_{32}(1-\kappa/\gamma)}.
\tag{22}
\]

The bump ratio instead tends to \(G_{33}(1-\beta/\gamma)/G_{32}(1-\beta/\gamma)\), which is strictly larger. Hence, after (18) cancels the order-32 overlap, the order-33 overlap of \(\nu+A_a\rho_a\) retains the full exponent \(4\pi(M_\gamma-\gamma)\).

For any Hilbert seed σ supported in \(\Omega_C\) with low output \(n+r\), energy Cauchy–Schwarz with the truncated order-33 window gives

\[
|\langle v_C^{(33)},\nu+r\,d\omega\rangle|
\le\langle U_C^{(33)},P_CU_C^{(33)}\rangle^{1/2}
\langle\sigma,P_C\sigma\rangle^{1/2}.
\]

The window energy has rate at most \(-8\pi\gamma\). Therefore the single bump forces

\[
\liminf a^{-1}\log\sqrt{\langle\sigma,P_C\sigma\rangle}
\ge4\pi M_\gamma>4\pi M_\beta.
\tag{23}
\]

This is independent of the threshold prescription. The positive bump is inexpensive as a density but expensive through the remaining inverse directions.

The same proof first excludes any nonnegative shell profile supported in a fixed macroscopic energy interval \([\beta a,(\gamma-\delta)a]\), where \(0<\delta<\gamma-\beta\), from satisfying the base-energy cap. On that interval both witnesses are uniformly positive and their ratio is uniformly separated above the source ratio in (22). A low total energy would force both overlaps to cancel to exponentially small relative error, contradicting that positive weighted-average constraint. This allows arbitrarily many bumps and a-dependent nonnegative densities in that interval.

The upper-cutoff strip can also be included under the actual pointwise reserve. The shell A reaches energy \(2C\), so positivity of the window cannot be asserted everywhere. Choose δ with

\[
\sqrt\gamma+\sqrt{\gamma\delta}<M_\gamma.
\tag{24}
\]

Such a fixed δ exists precisely because \(M_\gamma>\sqrt\gamma\). On the part \((\gamma-\delta)a\le E<C\), monotonicity of the positive Bessel series bounds each fixed-order window by

\[
|v_C^{(\nu)}(E)|\le\operatorname{poly}(a)
e^{-4\pi(\gamma-\sqrt{\gamma\delta})a}.
\]

For \(E\ge C\), the exterior Bessel bound gives the stronger rate \(-4\pi\gamma\). Throughout \(\Omega_C\), \(H_a\le\operatorname{poly}(a)e^{4\pi\sqrt\gamma a}\). The shell has polynomial reference mass. Therefore every profile obeying \(|r|\le\varepsilon H_a\) contributes at most rate

\[
4\pi(\sqrt\gamma-\gamma+\sqrt{\gamma\delta})
<4\pi(M_\gamma-\gamma)
\]

to either window overlap from this entire strip, including all spins with \(E\ge C\). It is exponentially negligible compared with the deleted source. For the benchmark, the exact choice \(\delta=1/10000\) suffices because \(\sqrt\gamma+\sqrt{\gamma\delta}=0.505<M_\gamma\).

**Positive-shell obstruction.** At the benchmark geometry, every nonnegative shell output \(0\le r\le\varepsilon H_a\) on the full shaped shell A forces the complete compact seed energy to have lower rate at least \(4\pi M_\gamma\), irrespective of its threshold. Thus no such profile meets the base-energy cap in (10). The proof splits at \((\gamma-\delta)a\), applies the positive adjacent-window ratio argument below that energy, and uses the exponentially negligible strip bound above it. Signed shell profiles remain allowed and are not covered by this obstruction.

## Signed moment problem

The adjacent-window calculation makes the remaining constructive requirement more explicit. Consider a shell profile supported away from the upper cutoff as above, and let

\[
J_a=-\langle v_C^{(32)},\nu\rangle>0,\qquad
d\mu_a(E,J)=J_a^{-1}v_C^{(32)}(E)r_J(E)\,d\omega_J(E).
\]

For each fixed window order ν define \(R_{\nu,a}=v_C^{(\nu)}/v_C^{(32)}\). If the complete seed energy obeys the base exponent, its exact target moments must satisfy

\[
\int_A R_{\nu,a}\,d\mu_a
=-J_a^{-1}\langle v_C^{(\nu)},\nu\rangle
+O\left(e^{-4\pi(M_\gamma-M_\beta)a+o(a)}\right).
\tag{25}
\]

At ν = 32 the target is one. For higher fixed ν the target limits are evaluations of \(G_\nu/G_{32}\) at the source energy κ, outside the shell energy interval. Thus successful control requires signed extrapolation with exponential accuracy, not just a few low moments matched to ordinary precision.

The permitted pointwise shell reserve gives the exact variation bound

\[
|d\mu_a|\le\varepsilon J_a^{-1}v_C^{(32)}H_a\,d\omega.
\tag{26}
\]

At the rational benchmark, the maximal exponent of this available variation is

\[
4\pi\left[\sqrt{\gamma(1+\gamma)}-M_\gamma\right]
=0.617512219138117\ldots,
\]

whereas the required relative moment accuracy in (25) has exponent

\[
4\pi(M_\gamma-M_\beta)
=0.656314030320821\ldots.
\tag{27}
\]

These are distinct quantities and do not themselves imply impossibility: signed extrapolation can use exponentially large variation, and the sharp requirement concerns a growing family of modes. Conversely, a fixed finite mode match does not prove (14). The exact functions \(R_{\nu,a}\), rather than their fixed-order limits, must be used when the order grows with a. This is a concrete approximation problem which can potentially be attacked by polynomial or hyperbolic-function extrapolation estimates while retaining the physical reserve.

## Remaining estimate

The most concrete next calculation is the weighted shell control problem (15) at \((\kappa,\beta,\gamma)=(1/10,1/5,1/4)\), with the threshold included and an S-energy cap of rate \(8\pi M_\beta\). Success would feed into (9) and yield a new sufficient κ after the inherited short-cell discretization and exact marker step are checked. The marker can remain separate: its zero-threshold repair at B has leading relative rate \(q\sqrt{\beta(\beta-\kappa)}-4\pi\sqrt\beta<0\) for fixed q sufficiently close to \(4\pi\) at this geometry. This does not require regarding an atom as a Hilbert numerator. Failure of the signed shell criterion requires a dual pair \((y,\xi)\) violating (15), not merely the known unweighted inverse eigenvalue.

A source-dependent anchor is therefore a real additional control variable, but this note has not yet proved that its cost fits the full spatial positivity budget. The exact shell criterion and adjacent-window obstruction show that a successful profile must exploit signed distributed output or a different architecture; a cheap positive bump or exact wider clearing does not suffice.
