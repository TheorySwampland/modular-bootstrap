# Causal sign test for dense cutoff control

**The signs of the actual all-spin boundary vector are unproved.** This note gives a conditional finite-charge obstruction: strict mixed signs of that vector prevent a positive dense cutoff mixture from starting, and persistent mixed signs exclude every normalized signed cutoff measure, regardless of its coefficient size or variation budget. It does not assert that the hypothesis holds for the canonical initializer.

The exact control problem is explicit. Its unknown is one cumulative scalar function, its positivity constraints are causal intervals involving every boundary spin, and its outer source density depends on one scalar moment. Cancelling that moment removes the entire outer direct source exactly. No control satisfying the actual positivity constraints and the strict variation budget has been constructed.

The [entry](../ENTRY.md) was reread in full. The fixed compact minimum family is [nested cutoff mixture](nested-cutoff-mixture.md), its differential identities follow from [constrained cutoff flow](constrained-cutoff-flow.md), and its ordinary-measure derivative is [cutoff derivative cost](cutoff-derivative-cost.md). The earlier dense-mixture cost obstruction remains in force. All kernels, prices, boundary values and vacuum terms here are the actual completed quantities. These deductions await independent review; no omitted-arithmetic model or old numerical certificate was rerun.

## Actual compact path

Fix a charge, a protected atom $\nu=\delta_{(D,0)}$, and one outer support $I_C=\Omega_C$. Keep the same atom and threshold six as the clearing cutoff $B$ varies. Use

$$
\begin{aligned}
f&=\rho_a^{\rm MWK}+R\nu,\qquad
u_B=P_B^{-1}f|_{I_B},\qquad
h_B=f-R(u_Bd\omega),\\
\tau_B&=6-t(\nu)+t(u_Bd\omega),\qquad
\Gamma_B=\mathfrak c_B-\mathfrak c_C,\qquad
\lambda_B=\tau_B/\Gamma_B,\\
p_B&=-u_B+\tau_B\theta_{B,C},\qquad
r_B=\rho_a^{\rm MWK}+Pp_B+R\nu.
\end{aligned}
\tag{CCS-1}
$$

The density $u_B$ is extended by zero. The physical continuum is zero on $I_B$ and, on $I_C\setminus I_B$, equals

$$
r_B(x)=h_B(x)+\lambda_B\zeta_B(x).
\tag{CCS-2}
$$

At the shaped boundary, always use the exterior trace of (CCS-2), rather than the zero interior value. Put

$$
z_j(B)=\left(B+\frac{j^2}{4B},j\right),
\qquad
v_j(B)=r_B(z_j(B)),\qquad |j|<2B.
\tag{CCS-3}
$$

The continuous expression $r_B^{\rm an}=h_B+\lambda_B\zeta_B$ also exists inside $I_B$, but there it is an analytic extension, not the physical continuum.

## One outer source moment

Let $\mu$ be a finite signed cutoff measure of total mass one, supported on $[B_0,B_1]$ with $D\le B_0\le B_1<C$. Define

$$
p_\mu=\int p_B\,d\mu(B),\qquad
r_\mu=\int r_B\,d\mu(B),\qquad
F(B)=\mu([B_0,B]).
\tag{CCS-4}
$$

Extend $F=0$ below $B_0$ and $F=1$ above $B_1$. Values at individual cutoff atoms may be assigned by one-sided convention; all continuum statements below are almost everywhere and independent of that convention. The mixture retains the original vacuum, protected atom, inner clearing and threshold.

For a physical point $x=(E,j)$, write its shaped radius as

$$
b(x)=\frac{E+\sqrt{E^2-j^2}}2.
\tag{CCS-5}
$$

The compact anchor density gives the exact source identity on $I_C$,

$$
p_B(x)=\lambda_B\zeta_C(x)
-\mathbf1_{\{b(x)\le B\}}r_B^{\rm an}(x).
\tag{CCS-6}
$$

Indeed, the exterior direct density is $\lambda_B\zeta_C$, whereas the interior density is $-u_B+\lambda_B(\zeta_C-\zeta_B)$ and $h_B=u_B$ there. Thus

$$
\boxed{
p_\mu(x)=\Lambda_\mu\zeta_C(x)
-\int_{[b(x),B_1]}r_B^{\rm an}(x)\,d\mu(B),
\qquad
\Lambda_\mu=\int\lambda_B\,d\mu(B).}
\tag{CCS-7}
$$

The integral is zero when $b(x)>B_1$ and includes the full support of $\mu$ when $b(x)<B_0$. This is one integrable density identity: at the scalar origin its two terms cancel, and they must not be integrated separately against $dE/E$ there.

In the outer collar the formula has no cancellation ambiguity:

$$
\boxed{
\|p_\mu d\omega\|_{{\rm TV},\,I_C\setminus I_{B_1}}
=|\Lambda_\mu|
\int_{I_C\setminus I_{B_1}}|\zeta_C|\,d\omega.}
\tag{CCS-8}
$$

The price is not identically zero on this scalar collar, by its analytic continuation to $\zeta_C(0,0)=-1$. Consequently $\Lambda_\mu=0$ removes the entire outer direct source and confines the mixture seed to $I_{B_1}$. This is an exact source correlation; it does not remove its induced exterior continuum.

The ordinary cutoff identities give

$$
\lambda'_B
=\frac1{B\Gamma_B}\sum_{|j|<2B}\zeta_B(z_j(B))v_j(B),
\qquad
\Lambda_\mu=\lambda_{B_1}
-\int_{B_0}^{B_1}F(B)\lambda'_B\,dB.
\tag{CCS-9}
$$

Hence cancellation of the outer source is one terminal linear condition on the same cumulative control used for positivity below. Neither its feasibility nor a sign of $\lambda'_B$ is assumed.

## Causal continuum equation

For exterior arguments in $I_C\setminus I_s$, use the compact threshold-constrained kernel

$$
\widehat K_{s,C}(x,z)
=R(x,z)-R_{xI_s}P_s^{-1}R_{I_s z}
-\frac{\zeta_s(x)\zeta_s(z)}{\Gamma_s}.
\tag{CCS-10}
$$

The exact cutoff flow is

$$
\partial_s r_s(x)=-k_s(x),
\qquad
k_s(x)=\frac1s\sum_{|k|<2s}
\widehat K_{s,C}(x,z_k(s))v_k(s),
\qquad s<b(x).
\tag{CCS-11}
$$

Integrating the mixture by parts in its cutoff parameter yields

$$
\boxed{
r_\mu(x)=F(b(x))r_{b(x)}^{\rm an}(x)
+\int_{B_0}^{b(x)}F(s)k_s(x)\,ds,
\qquad B_0<b(x)<C.}
\tag{CCS-12}
$$

The extension $F=1$ above $B_1$ makes this formula valid beyond the largest mixture cutoff as well. One may verify it first for a finite mixture, where higher-cutoff continua vanish at $x$, and then pass to an ordinary finite cutoff measure. All kernels are bounded on a fixed compact cutoff interval strictly below $C$; the identities integrate across the finitely many row births.

On the moving boundary, define the actual memory kernel

$$
L_j(B,s)=\frac1s\sum_{|k|<2s}
\widehat K_{s,C}(z_j(B),z_k(s))v_k(s),
\qquad B_0<s<B<C.
\tag{CCS-13}
$$

Then the boundary values of the mixture continuum are

$$
\boxed{
y_j(B):=r_\mu(z_j(B))
=F(B)v_j(B)+g_j(B),
\qquad
g_j(B)=\int_{B_0}^{B}L_j(B,s)F(s)\,ds.}
\tag{CCS-14}
$$

This represents all physical points in the annulus, up to null sets: on each row, $E=\tau_j(B)$ is monotone for $B>|j|/2$, and $d\omega_j=dB/B$. It is therefore a continuum positivity condition, not just a finite set of boundary samples.

For comparison with the ordinary derivative note, the integrated direct boundary measure is explicitly

$$
\int_{B_0}^{B_1}H(s)\alpha_s\,ds
=-\mathbf1_{I_{B_1}\setminus I_{B_0}}
H(b(x))r_{b(x)}^{\rm an}(x)\,d\omega(x),
\qquad H=1-F.
\tag{CCS-15}
$$

Its variation is exactly the transported boundary cost $\int|H(s)|A_sds$. Correlations with the regular inverse term can still reduce the variation of the final source; (CCS-15) alone is not a final variation lower bound.

## Exact instantaneous feasibility

Once the past control is fixed, $g_j(B)$ is known. The complete all-spin positivity constraint at this cutoff is the scalar interval

$$
\boxed{
\max_{v_i(B)>0}\frac{-g_i(B)}{v_i(B)}
\le F(B)\le
\min_{v_j(B)<0}\frac{-g_j(B)}{v_j(B)},}
\tag{CCS-16}
$$

together with $g_j(B)\ge0$ whenever $v_j(B)=0$. An absent lower or upper set gives an infinite endpoint. For opposite-sign rows, the interval is nonempty only if

$$
v_i(B)g_j(B)-v_j(B)g_i(B)\ge0
\qquad(v_i(B)>0>v_j(B)).
\tag{CCS-17}
$$

A specified positive floor is incorporated by replacing $g_j$ with $g_j$ minus that floor. These conditions retain the actual memory field; replacing the kernel by an entrywise positive bound would change the problem.

An admissible mixture control must additionally have bounded variation at its fixed charge, start from $F=0$, reach $F=1$ beyond its last cutoff, and satisfy the ordinary source cost from (CCS-7). If outer direct-source cancellation is desired, it must satisfy (CCS-9) as well. These are concrete constraints on the actual initializer family, rather than a claim of controllability.

## Conditional mixed-sign obstruction

Fix $B_0<B_1<B_2<C$ at one charge. Suppose the **actual** boundary vector on $[B_0,B_2]$ obeys

$$
\max_jv_j(B)\ge m,\qquad
\min_jv_j(B)\le-m,
\qquad m>0,
\tag{CCS-18}
$$

and $|L_j(B,s)|\le K$ there. The second condition holds with some finite $K$ for a fixed compact interval strictly below $C$; the substantive sign hypothesis is (CCS-18). It includes every active spin and the one-sided limits at births.

If a mixture satisfies $y_j(B)\ge-\varepsilon$ almost everywhere, (CCS-14) implies

$$
|F(B)|\le\frac\varepsilon m
+\frac K m\int_{B_0}^{B}|F(s)|\,ds.
\tag{CCS-19}
$$

For $F(B)\ge0$, use a negative component $v_j\le-m$; for $F(B)<0$, use a positive component $v_i\ge m$. In both cases the memory term is at most $K\int|F|$ in absolute value. Gronwall's inequality gives

$$
|F(B)|\le\frac\varepsilon m
\exp\!\left[\frac K m(B-B_0)\right].
\tag{CCS-20}
$$

Exact positivity would force $F=0$ throughout this interval. But a normalized signed cutoff measure supported on $[B_0,B_1]$ has $F=1$ on $(B_1,B_2)$. Hence every such mixture must satisfy

$$
\boxed{
\operatorname*{ess\,sup}_{B\in[B_0,B_2],\,j}
(-y_j(B))_+
\ge m\exp\!\left[-\frac K m(B_2-B_0)\right]>0.}
\tag{CCS-21}
$$

This excludes a nonnegative continuum, including dense or arbitrarily oscillatory cutoff measures with arbitrarily large signed coefficients. It uses no source-variation upper bound and no quadratic-energy restriction. The bound is a finite-charge sign obstruction, not an asserted useful asymptotic exponent.

There is also a local starting obstruction. Let $B_*$ be the first point in the support of a normalized positive-response cutoff mixture. If its actual one-sided boundary vector at $B_*$ is strictly mixed, continuity supplies a short interval with margins as in (CCS-18). The history before $B_*$ is zero. Applying (CCS-19) with $\varepsilon=0$ forces $F=0$ on that interval, contradicting the definition of the first support point. Thus a positive mixture can start only where the complete boundary vector is not strictly mixed. Incoming history matters: mixed signs at a later cutoff alone do not exclude a control already activated earlier.

## Unresolved actual input

No sign for the actual vector $v_j(B)=r_B(z_j(B))$ has been established here. The known two-sign theorem for an anchored kernel row does not imply mixed signs of this particular canonical-source combination. Existing affine-neutral all-spin numerical pilots cancel the continued nonzero-spin arithmetic constants by their extra moment constraints; those omissions are invalid for the present threshold-only minimum family. They were therefore not reused as boundary-sign diagnostics.

The conditional theorem identifies a decisive finite-charge input: either establish mixed boundary signs on the prospective starting region, or identify a one-sign starting region and solve the actual causal intervals (CCS-16) while controlling (CCS-7). The terminal moment (CCS-9) offers an exact source cancellation, but no feasible positive control or below-cap variation estimate follows from that cancellation alone. The sharp gap problem and the dense cutoff construction remain unresolved.
