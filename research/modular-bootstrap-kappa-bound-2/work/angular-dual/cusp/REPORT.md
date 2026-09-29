# Third-cusp extension and signed-mixture obstruction

Date: 2026-09-29. Scope: the spectrum in [the problem](../../../input/problem.md), with no parity assumption. This report extends the [parity calculation](../../angular-obstruction/parity/REPORT.md) to the cusp at one third and proves a tail obstruction for finite **signed** polynomial-filter mixtures of the second and third cusps. It neither excludes every angular functional nor changes the bound on κ.

## Exact crossing

Write \(A=a/2\), \(x=h-A\ge0\), \(y=\bar h-A\ge0\), and \(J=x-y\in\mathbb Z\). Define

\[
F_\theta(u,v)=V_\theta(u,v)+P_\theta(u,v),\qquad
P_\theta(u,v)=\sum_\alpha d_\alpha e^{i\theta J_\alpha}e^{-ux_\alpha-vy_\alpha},
\]

\[
V_\theta(u,v)=e^{A(u+v)}(1-e^{-u+i\theta})(1-e^{-v-i\theta}).
\]

The expansion converges locally uniformly for independent \(u,v>0\), including every fixed finite derivative order, by the convergence assumption and purity. To continue modularity, regard the modular difference as a holomorphic function of the independent variables \((\tau,\widetilde\tau)\in\mathbb H^2\). It vanishes on the full physical locus \(\widetilde\tau=-\bar\tau\), which is a maximal totally real uniqueness set; its local holomorphic Taylor series therefore vanishes. The identity extends throughout the connected domain, after which one evaluates it at the independent temperatures. Continuing only from a fixed-angle diagonal would not justify this step. No exchange symmetry between \(u\) and \(v\) is used.

At the third cusp choose

\[
\gamma_+=\begin{pmatrix}-1&0\\3&-1\end{pmatrix},\qquad
\gamma_-=\begin{pmatrix}1&0\\3&1\end{pmatrix}.
\]

They act respectively on the holomorphic argument and its reflected antiholomorphic argument:

\[
\gamma_+\left(\frac13+\frac{iu}{2\pi}\right)
=-\frac13+\frac{2\pi i}{9u},\qquad
\gamma_-\left(-\frac13+\frac{iv}{2\pi}\right)
=\frac13+\frac{2\pi i}{9v}.
\]

For both matrices the eta multiplier is \(e^{-i\pi/4}\). Indeed the usual exponent \((a+d)/(12c)-s(d,c)-1/4\), with \(s(1,3)=1/18\) and \(s(-1,3)=-1/18\), equals \(-1/4\). The square-root factors have phase \(e^{i\pi/4}\), leaving the positive real multipliers \(\sqrt{3u/(2\pi)}\) and \(\sqrt{3v/(2\pi)}\). Thus no residual eta phase or central-charge phase occurs. Put

\[
\rho_0=4\pi^2,\quad \rho_q=\frac{4\pi^2}{q^2},\quad
r_0=\frac{2\pi}{\sqrt{uv}},\quad r_q=\frac{r_0}{q}.
\]

The exact identities are

\[
F_0(u,v)=r_0F_0(\rho_0/u,\rho_0/v),\qquad
F_{\pm2\pi/3}(u,v)=r_3F_{\mp2\pi/3}(\rho_3/u,\rho_3/v).
\tag{1}
\]

For a real weight \(f\) on \(\mathbb Z/3\mathbb Z\), let \(\mu=(f(0)+f(1)+f(2))/3\), \(f^R(J)=f(-J)\), and \(P_f=\sum d_\alpha f(J_\alpha)e^{-ux_\alpha-vy_\alpha}\). Fourier projection of (1) gives

\[
P_f(u,v)=\mu r_0P_0(\rho_0/u,\rho_0/v)
+r_3P_{f^R-\mu}(\rho_3/u,\rho_3/v)+K_f(u,v),
\tag{2}
\]

where

\[
V_f=e^{A(u+v)}\left[f(0)(1+e^{-u-v})-f(1)e^{-u}-f(-1)e^{-v}\right],
\]

\[
K_f=\mu r_0V_0(\rho_0/u,\rho_0/v)
+r_3V_{f^R-\mu}(\rho_3/u,\rho_3/v)-V_f(u,v).
\tag{3}
\]

The reflection in (2) is essential: the third cusp exchanges the two nonzero residues. In particular, projecting only residue 1 or only residue 2 does not give a self-crossing equation for that same residue.

## Positive projection and negative vacuum

For \(q=2,3\), set

\[
c_2=\frac12,\quad c_3=\frac23,\qquad
w_q(J)=c_q\bigl[1-\cos(2\pi J/q)\bigr].
\]

These are precisely the indicators of odd spin and of spin not divisible by three, respectively. Let \(C_q=(P_{2\pi/q}+P_{-2\pi/q})/2\), and let

\[
W_q(u,v)=e^{A(u+v)}\left[1-\cos(2\pi/q)(e^{-u}+e^{-v})+e^{-u-v}\right].
\]

Then \(O_q=c_q(P_0-C_q)=\sum d_\alpha w_q(J_\alpha)e^{-ux_\alpha-vy_\alpha}\ge0\) obeys

\[
O_q=K_q+R_q,
\]

\[
K_q=c_qr_0V_0(\rho_0/u,\rho_0/v)
-c_qr_qW_q(\rho_q/u,\rho_q/v)+B,
\quad B=e^{A(u+v)}(e^{-u}+e^{-v}),
\tag{4}
\]

\[
R_q=c_qr_0P_0(\rho_0/u,\rho_0/v)
-c_qr_qC_q(\rho_q/u,\rho_q/v).
\]

The original vacuum correction \(B\) is exactly the same for both projections. The filter \(D^2-1\), where \(D=\partial_u-\partial_v\), annihilates it. Moreover \((J^2-1)w_q(J)\ge0\) on integer spin for either \(q\): the only dangerous value \(J=0\) has \(w_q(0)=0\).

For fixed \(A>0\), first apply the filter at independent \(u,v\), then set \(v=e^{\lambda/u}\). The third-cusp filtered vacuum satisfies

\[
(D^2-1)K_3(u,e^{\lambda/u})
\sim-\frac{2\pi}{3}(A\rho_3)^2u^{-9/2}
\exp\!\left(\frac{A\rho_3-\lambda/2}{u}\right)<0
\tag{5}
\]

whenever \(\lambda>32A\pi^2/9\). To check the constant, write the first two positive magnitudes in (4) as \(S_3-C_3^{\rm vac}\). Then

\[
C_3^{\rm vac}\sim\frac{2\pi}{3}u^{-1/2}v^{-1/2}e^{A\rho_3/u},\qquad
S_3\sim\frac{16\pi^3}{3}u^{-1/2}v^{-3/2}e^{4A\pi^2/u}.
\]

The dominant two \(u\)-derivatives multiply these by \((A\rho_3)^2/u^4\) and \((4A\pi^2)^2/u^4\), respectively. Their differentiated ratio is

\[
\frac{(D^2-1)S_3}{(D^2-1)C_3^{\rm vac}}
\sim648\pi^2\exp\!\left(\frac{32A\pi^2/9-\lambda}{u}\right)\longrightarrow0.
\]

As with the parity test, vacuum negativity alone does not give a bound: the complete primary kernel has a negative high-spin tail.

## Complete primary kernel

For a real polynomial \(p\), define

\[
H_{p,\rho}(x,y;u,v)=
\frac{p(D)[(uv)^{-1/2}e^{-\rho(x/u+y/v)}]}
{(uv)^{-1/2}e^{-\rho(x/u+y/v)}}.
\]

The complete kernel obtained by applying \(p(D)\) and moving the transformed primary terms to the left is

\[
\begin{aligned}
\mathcal A_{q,p}(x,y;u,v)={}&p(-J)w_q(J)e^{-ux-vy}\\
&-c_qr_0H_{p,\rho_0}(x,y;u,v)e^{-\rho_0(x/u+y/v)}\\
&+c_qr_q\cos(2\pi J/q)H_{p,\rho_q}(x,y;u,v)e^{-\rho_q(x/u+y/v)}.
\end{aligned}
\tag{6}
\]

If \(p(z)=b_mz^m+\cdots\), then for fixed \(\epsilon\ge0\), as \(N\to\infty\),

\[
H_{p,\rho}(\epsilon,N+\epsilon;u,v)
=b_m(-\rho/v^2)^mN^m+O(N^{m-1}).
\tag{7}
\]

For \(m=0\), the leading formula is exact. The unique degree-\(m\) term comes from differentiating the exponential in each of the \(m\) derivatives; all higher logarithmic derivatives contribute lower degree in \(N\).

For \(p(z)=z^2-1\) and \(v>2\pi/3\), (6) at \(q=3\) has leading term

\[
\mathcal A_{3,p}(\epsilon,N+\epsilon)
\sim\frac23r_3\cos(2\pi N/3)\frac{\rho_3^2}{v^4}N^2
e^{-\rho_3[\epsilon/u+(N+\epsilon)/v]}.
\tag{8}
\]

It is negative on both nonzero residue classes modulo three. The opposite orientation has the same obstruction when \(u>2\pi/3\). Every such sequence satisfies any fixed dimension gap once \(N\) is large; \(\epsilon>0\) keeps both chiral weights strictly inside the pure cone.

An individual residue projection is even more restrictive. For \(f=\mathbf1_{J\equiv r\pmod3}\), with \(r=1\) or \(2\), choose the opposite residue \(J\equiv-r\). The original primary coefficient then vanishes exactly, while \(f(-J)-\mu=2/3\). Its moved-left third-cusp contribution is negative and decays more slowly than the thermal crossed contribution. Every nonzero polynomial filter nonnegative on the original residue class has even degree and positive leading coefficient, so the same sign holds after filtering. Thus an individual nonzero-residue projection has a negative high-spin tail at **every** positive temperature pair, with no condition on \(uv\). Pairing the two residues avoids this immediate reflection defect but does not avoid the following theorem.

## Finite signed-mixture theorem

**Theorem.** Consider a finite nonzero combination of kernels (6), with \(q_i\in\{2,3\}\), real polynomial filters, and temperature pairs satisfying

\[
u_i v_i>\rho_{q_i}=\frac{4\pi^2}{q_i^2}.
\tag{9}
\]

Arbitrary real coefficients are allowed: absorb them into the polynomials. Merge duplicate triples \((q_i,u_i,v_i)\) by adding their entire polynomials, and remove zero polynomials. If any term remains, the combined kernel is negative along an infinite sequence of integer-spin points in the strict pure cone, above every fixed dimension gap. It therefore cannot be a globally nonnegative primary functional, regardless of its vacuum sign.

**Proof.** Define

\[
\lambda_* = \min_i\frac{\rho_{q_i}}{\max(u_i,v_i)}.
\]

Choose one of the two high-spin orientations so that this minimum occurs as \(\rho_{q_i}/v_i\) for at least one term. This is only the selection of a test sequence in the pure cone; it invokes no spectral parity assumption. The proof below uses \((x,y)=(\epsilon,N+\epsilon)\); exchanging the coordinates changes a derivative leading sign but none of the argument.

All original right-temperature exponents satisfy

\[
v_j>\frac{\rho_{q_j}}{u_j}\ge\lambda_*.
\]

All thermal crossed exponents satisfy \(\rho_0/v_j>\rho_{q_j}/v_j\ge\lambda_*\). Thus only rational-cusp crossed terms can contribute at the globally slowest rate \(e^{-\lambda_*N}\). Among terms attaining this rate, let \(m\) be the largest polynomial degree. The coefficient of \(N^me^{-\lambda_*N}\) is

\[
F_\epsilon(N)=f_2(\epsilon)(-1)^N+f_3(\epsilon)\cos(2\pi N/3),
\tag{10}
\]

where for \(q=2,3\),

\[
f_q(\epsilon)=
\sum_{\substack{i:q_i=q,\ \rho_q/v_i=\lambda_*\\ \deg p_i=m}}
c_q\frac{2\pi}{q\sqrt{u_iv_i}}\,b_{i,m}
\left(-\frac{\rho_q}{v_i^2}\right)^m
e^{-\rho_q\epsilon(1/u_i+1/v_i)}.
\tag{11}
\]

For a fixed \(q\), all summands in (11) have the same \(v_i=\rho_q/\lambda_*\). After duplicate merging their \(u_i\) are distinct. Consequently their distinct real exponential functions of \(\epsilon\) are linearly independent. At least one of \(f_2,f_3\) is therefore not identically zero. Choose a fixed \(\epsilon>0\) for which the pair is nonzero.

The two functions \((-1)^N\) and \(\cos(2\pi N/3)\) are linearly independent on \(N\bmod6\). Each has mean zero on those six residues. Hence the nonzero function \(F_\epsilon\) has a strictly negative residue value. Taking \(N\to\infty\) in that residue class makes the leading coefficient negative. The finitely many faster exponentials and the lower powers of \(N\) are asymptotically negligible. Finally \(x+y=N+2\epsilon\) exceeds every prescribed gap. This proves the theorem.

For illustration, at the same slow rate the residue table in (10) is

| \(N\bmod6\) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| \((-1)^N\) | 1 | −1 | 1 | −1 | 1 | −1 |
| \(\cos(2\pi N/3)\) | 1 | −1/2 | −1/2 | 1 | −1/2 | −1/2 |

No choice of two nonzero signed coefficients makes every entry of their linear combination nonnegative. The proof additionally covers different temperatures, unequal polynomial degrees, and strict-purity offsets, without a finite grid assumption.

## Scope and continuation

The theorem strictly extends the earlier finite-positive-mixture result: signed weights cannot repair the angular tail within the temperature region (9), even before imposing positivity of the original filtered projection. The negative-vacuum paths in (5) and in the parity report lie within this region for all sufficiently small \(u\).

The result does **not** exclude mixtures that include a pair with \(u_iv_i\le\rho_{q_i}\), independent thermal functionals, nonpolynomial filters, infinite mixtures, or estimates that use further properties of an actual modular spectrum. Arbitrary residue vectors can contain a constant residue component; that component is a thermal functional and must be tracked, so it is not silently included in the theorem. At one common temperature pair with \(\max(u,v)>\pi\), any surviving nonconstant combination of second- and third-cusp residue polynomials still has the same zero-mean slow-tail obstruction, even with thermal terms at that pair. Extending that last statement to different temperatures requires controlling the thermal exponents separately.

At a slowest exponential rate that survives after exact cancellation, a nonzero periodic coefficient can be nonnegative on every spin residue only if its constant Fourier component is positive. Merely adding more signed second- or third-cusp projections inside (9) cannot provide this component or cancel the entire slow tail. A finite repair must therefore use an ingredient outside that family.

## Verification

The [independent review](review.md) passes the exact matrices, eta phases, residue reflection, filtered vacuum asymptotic, individual-residue obstruction, and finite signed-mixture proof, including arbitrary real polynomial filters and cancellation between unequal temperatures. The eta transformation, projection identities, and asymptotic proof are direct calculations; no proposed universal twist bound from the literature is used.

Run `uv run research/modular-bootstrap-kappa-bound-2/work/angular-dual/cusp/verify.py` from the repository root. The [script](verify.py) passed on 2026-09-29, with [saved output](verification.json). Exact symbolic checks verify both cusp maps and every general residue-projection coefficient, as well as the rank and zero-mean condition of the modulo-six tail table. At \(A=1,\lambda=4\pi^2\), the negative-vacuum ratios to (5) are \(1.0549607738\), \(1.0274189524\), and \(1.0136939429\) at \(u=0.08,0.04,0.02\), using 315, 529, and 958 decimal digits. Strict-purity tail ratios to (8) approach one from below at spins \(101,1001,10001\). These numerical checks diagnose the constants; the analytic proof and independent review establish the global theorem.
