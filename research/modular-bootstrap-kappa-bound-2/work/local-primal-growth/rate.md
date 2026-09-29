# Finite spectrum cost of local crossing accuracy

## Scope

The [local criterion](../uniform-crossing-control/local-criterion.md) removes the need to impose crossing at increasingly hot thermal samples. It does not remove the need for an increasing energy cutoff and total multiplicity. At fixed \(a,b>0\) and a fixed thermal interval around \(i\), the necessary asymptotic costs are

\[
L=\Omega(\log(1/\varepsilon)),
\qquad
\log N=\Omega(\sqrt{\log(1/\varepsilon)}),
\tag{1}
\]

where \(L\) is maximum shifted energy, \(N\) is total multiplicity, and the **absolute** local crossing error tends to zero. Neither rate requires a thermal cap; a cap enters the separate bulk-floor estimate below. These are necessary conditions, not a construction or an improved bound on κ. Their orders are sharp conditional on existence of an exact target spectrum.

The proof uses only the imaginary-axis portion of the local patch. It applies to the current rectangle \(0\le x\le1/8\), \(7/8\le y\le9/8\). Crossing only on that interval would not suffice for full modularity; full two-dimensional local crossing is still required for the existence criterion. [Independent derivation and review](review.md) supplies complete proofs and explicit continuation maps.

## Energy cutoff

For a finite positive counting measure supported on \(b\le E\le L\), with \(N\ge1\) total multiplicity, define

\[
\begin{aligned}
P(u)&=\int e^{-2\pi uE}\,d\mu(E,J),\\
v_a(u)&=e^{2\pi au}(1-e^{-2\pi u})^2,\\
f(u)&=P(u)+v_a(u)-u^{-1}[P(1/u)+v_a(1/u)].
\end{aligned}
\tag{2}
\]

This \(f\) is single-valued and holomorphic on \(\mathbb C\setminus\{0\}\); for real \(u>0\), \(f(u)=R(iu)/\sqrt u\). There is no square-root branch in its analytic formula. Suppose

\[
|f(u)|\le\varepsilon
\quad(e^{-\delta}\le u\le e^\delta),
\qquad 0<\delta<A.
\tag{3}
\]

Set

\[
\begin{aligned}
R_A&=e^A,
&W_A&=e^{2\pi aR_A}(1+e^{2\pi R_A})^2,\\
C_A&=(1+R_A)(1+W_A),\\
\theta&={2\over\pi}\arctan\!\left(
{\sin(\pi\delta/(2A))\over\sinh(\pi^2/(2A))}
\right)>0.
\end{aligned}
\tag{4}
\]

Then

\[
\boxed{
L\ge
{\theta\log(N/\varepsilon)+\log2+2\pi b
-(1-\theta)\log C_A\over(1-\theta)2\pi R_A}.
}
\tag{5}
\]

A negative right side is uninformative. Since \(N\ge1\), fixed \(L\) has a strictly positive minimum possible local error, independently of how the energies and multiplicities are optimized inside that window. No thermal cap is assumed.

The short proof is an analytic continuation argument with a sign-definite witness. On the annulus \(R_A^{-1}\le|u|\le R_A\), positivity and \(E\le L\) give \(|f(u)|\le C_ANe^{2\pi R_AL}\). At the negative real point,

\[
f(-1)=2[P(-1)+v_a(-1)]\ge2Ne^{2\pi b}>0.
\tag{6}
\]

This evaluates a finite exponential sum analytically; no negative-temperature physical requirement is imposed. Apply the two-constants inequality to \(f(e^w)\) in the half-strip \(|\operatorname{Re}w|<A\), \(\operatorname{Im}w>0\). The map \(\sin(\pi w/(2A))\) sends it to the upper half-plane. The harmonic measure of the bottom interval \([-\delta,\delta]\) at \(w=i\pi\) is exactly \(\theta\) in (4). Therefore

\[
2Ne^{2\pi b}
\le\varepsilon^\theta(C_ANe^{2\pi R_AL})^{1-\theta},
\]

which is (5). The [review](review.md) proves the harmonic-measure formula and also gives a version without a unit-mass assumption.

## Total multiplicity

For \(0<h\le1/4\), suppose \(|f(u)|\le\varepsilon\) on \(1-h\le u\le1+h\). Define

\[
\begin{aligned}
B_N&=4+8e^{4\pi a}+3N,\\
T_N&=\max\left\{2,{\log[8(N+e^{\pi a})]\over2\pi a}\right\},\\
d&={h\over2\sqrt2},\qquad
\alpha=\sqrt{1/4-d^2},\qquad
k={1/2+\alpha\over d}.
\end{aligned}
\tag{7}
\]

Then

\[
\boxed{
\log(1/\varepsilon)
\le{(T_N-1/2)\log k\over\alpha}\log(2B_N).
}
\tag{8}
\]

As \(T_N=O_a(1+\log(N+1))\) and \(\log B_N=O_a(1+\log(N+1))\), this proves the second rate in (1). The count includes multiplicity; a short list of enormous integer coefficients can satisfy a large \(N\). It is not a lower bound on the number of distinct locations. This estimate needs only finite total positive mass, neither an energy cutoff nor a thermal cap.

For clarity, the key explicit estimates are recorded here. The normalized function \(H(u)=e^{-2\pi au}f(u)\) satisfies \(|H|\le B_N\) on \(\operatorname{Re}u\ge1/2\). Composing with \(u=1+h(w+w^{-1})/2\) and applying the three-circle inequality between \(|w|=1\) and \(2\) gives \(|H|\le\sqrt{\varepsilon B_N}\) on the disk \(|u-1|\le d\). The disk's harmonic measure in that half-plane, at real \(T\ge2\), is

\[
\omega(T)={1\over\log k}
\log{T-1/2+\alpha\over T-1/2-\alpha}
\ge{2\alpha\over(T-1/2)\log k}.
\tag{9}
\]

Consequently \(|H(T)|\le\varepsilon^{\omega(T)/2}B_N^{1-\omega(T)/2}\). Positivity and \(v_a(1/T)\le e^{\pi a}\) for \(T\ge2\) give

\[
H(T)\ge(1-e^{-2\pi T})^2
-{e^{-2\pi aT}\over T}(N+e^{\pi a}).
\]

At \(T=T_N\), the subtraction is at most \(1/16\), so \(H(T_N)>1/2\). Taking logarithms and using (9) proves (8). The independent review supplies the disk map and boundary verification, with slightly different safe constants.

## Bulk floor

Remove just one mandatory gap atom by writing \(\mu=\delta_{(b,J_0)}+\nu\). Other atoms at the gap, if present, remain in \(\nu\). Suppose the remaining bulk is supported on \(E\ge B\) and \(P_\mu(s)\le M\). For a local thermal point \(1<t<1/s\), put

\[
\begin{aligned}
D_a(t)&=V_a(it)-V_a(i/t),\\
k_t(b)&=\sqrt t\,e^{-2\pi tb}-t^{-1/2}e^{-2\pi b/t},\\
r_{\rm pin}(t)&=D_a(t)+k_t(b),\\
M_\nu&=M-e^{-2\pi sb}.
\end{aligned}
\tag{10}
\]

If \(|R(it)|\le\eta<r_{\rm pin}(t)\), then \(\nu\ne0\) and

\[
\boxed{
B\le{\log\!\left[M_\nu/(\sqrt t\,[r_{\rm pin}(t)-\eta])\right]
\over2\pi(1/t-s)}.
}
\tag{11}
\]

The crossing equation gives \(P_\nu(1/t)\ge\sqrt t\,[r_{\rm pin}(t)-\eta]\) after discarding the nonnegative cold term. The cap gives \(P_\nu(1/t)\le M_\nu e^{-2\pi(1/t-s)B}\). Thus local accuracy requires some bounded-energy bulk even while (5) forces the maximum energy to grow. Sending the entire bulk to infinity cannot implement the local limit criterion with a fixed cap.

For \(a=30,b=6,s=4/5\), use the exact-spectrum cap from the anchor \(t_0=5/4\). At the patch endpoint \(t=9/8\), (11) with \(\eta=1\) gives \(B<42.378\). The gap atom's thermal contribution there has absolute size approximately \(2.63639\times10^{-15}\), or approximately \(1.99880\times10^{-107}\) relative to the larger reduced vacuum term. These values are verified by [certificate.py](certificate.py) and recorded in [certificate.json](certificate.json).

That small relative size is not a lower bound on achievable residual: bulk terms can compensate the pin. It explains why a relative fit at ordinary precision gives little evidence that the pin's contribution has been resolved. The exact first level must continue to be imposed algebraically, and the every-accuracy quantifier remains essential.

## Conditional sharpness

If an exact target spectrum exists at this fixed \(a,b\), its truncations give matching upper orders in (1). Let \(K\subset\mathbb H\) be a fixed compact patch, and choose \(s_0>0\) below both \(\inf_K\operatorname{Im}z\) and \(\inf_K\operatorname{Im}Sz\). With \(m_K\) their minimum and \(C_K=\sup_K(\sqrt{\operatorname{Im}z}+\sqrt{\operatorname{Im}Sz})\),

\[
\sup_K|R_{a,\mu_{\le L}}|
\le C_KP_\mu(s_0)e^{-2\pi(m_K-s_0)L}.
\tag{12}
\]

This bounds the two omitted positive absolute tails. Hence \(L=O(\log(1/\varepsilon))\) suffices. Truncation retains the exact gap for \(L\ge b\) and decreases every thermal cap.

The needed counting upper bound can be proved directly. Exact thermal crossing, \(v_a(u)\ge0\), and monotonicity of \(P_\mu\) give, for \(0<u\le1\),

\[
P_\mu(u)
\le u^{-1}[e^{2\pi a/u}+P_\mu(1)].
\]

Since \(N_\mu(L)\le e^{2\pi uL}P_\mu(u)\), choosing \(u=\sqrt{a/L}\) for \(L\ge a\) yields

\[
\log N_\mu(L)\le4\pi\sqrt{aL}+O_{a,\mu}(\log L).
\tag{13}
\]

Thus the truncated candidate has \(\log N=O(\sqrt{\log(1/\varepsilon)})\). This elementary upper bound is sufficient here; the [exact primary Cardy count](../central-charge-rigidity/REPORT.md) gives the stronger asymptotic. Both rate orders in (1) are therefore sharp conditional on exact existence. The argument cannot establish that existence and supplies no explicit candidate when it is unknown.

## Interpretation

The [thermal escape estimate](../direct-primal-route/thermal-escape.md) obtains \(L\gtrsim aT^2\) and \(\log N\gtrsim4\pi aT\) from explicitly imposed hot samples. Equations (5) and (8) show that increasing \(L,N\) is already forced by arbitrarily accurate crossing on one fixed local thermal interval. They do not assume uniform hot crossing of finite candidates or extract such a bound from the limiting positive-Laplace theorem.

For a fixed compact patch and fixed \(a\), absolute and vacuum-relative residual bounds differ by fixed positive factors. Thus (1) also holds as relative error tends to zero at that same \(a\). No uniform large-\(a\) complexity claim follows. A cutoff such as \(E\le400\) can be useful for finite experiments but cannot be retained through every accuracy of an existence proof.

The constants are conservative; no optimal coefficient is claimed. The unresolved step remains constructing feasible integer spectra at every local accuracy with one cap and at each fixed real \(a\).
