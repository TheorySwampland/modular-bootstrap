# Negative edge from a remote scalar anchor

Date: 12 September 2026. Scope: the [complete torus class](../input/statement.md) and the [continuous reference construction](gapped-continuous-reference.md). This note proves a failure of the exact low-band repair with one sufficiently remote scalar anchor at the fixed cutoff \(b=1/2\). Its normalized spin-two edge response is rigorously enclosed by

\[
\boxed{-1.352<H_{1/2,2}<-1.351.}
\tag{1}
\]

The calculation uses the entire low-band operator: because \(b<1\), there is no nonzero input spin below the cutoff. Every scalar-kernel denominator is included through an exact Taylor coefficient, and the omitted Taylor remainder is bounded analytically. This is not a finite-spin or denominator-truncation model.

**Theorem.** Fix \(b=1/2\) and the baseline \(C_a\) of the reference note, with \(a=100K/31\). There is \(M_0>b\) such that, for every fixed scalar anchor energy \(M\ge M_0\), the exact repair (33) of that note has a strictly positive anchor coefficient and an exactly empty nonvacuum band \(e<b\), but negative spin-two and spin-minus-two continuum on a nonempty interval just above \(e=2\), for every sufficiently large allowed \(a\). The threshold in \(a\) may depend on \(M\), and the negative interval may depend on both parameters.

This theorem concerns the unreserved baseline and this remote-anchor family. It does not exclude other anchor energies, additional positive exterior seeds, different reserves, or a positive construction at cutoffs proportional to \(a\). It neither disproves Conjecture C nor changes the positive fixed-cutoff construction at \(b=1/100\).

## Exact response

Use the ordinary primary inverse and weighted density \(q_j(e)=w_j(e)\rho_j(e)\) of the reference note, with \(w_0(e)=e\). In the scalar low band, let

\[
R_b=(I+K_b)^{-1},\qquad dg_b(E)=E^{-1/2}dE,
\qquad m(\nu)=\nu([0,b]).
\]

The scalar point zero remains separate. The mass convention includes the endpoint \(b\) only to evaluate the weak limiting source \(\delta_b\); actual low corrections are carried by \(0<e<b\) and have no atom at \(b\). Their support closure may meet the endpoint. Invertibility and the nonvanishing denominator below follow directly from the certificate.

Define the normalized endpoint-source repair and its exterior edge response by

\[
u_b=-R_b\delta_b+
\frac{m(R_b\delta_b)}{m(R_bg_b)}R_bg_b,
\qquad
H_{b,j}=\int_0^b Q_{j0}(j,E)\,du_b(E).
\tag{2}
\]

Thus \(m(u_b)=0\). The scalar continuum supplied by the remote anchor has no nonzero spin, so (2) is its complete normalized nonzero-spin edge response. In particular, no scalar-input continued constant has been omitted: \(Z_{j,0}(1/2)=0\) for \(j\ne0\).

## Reproduction

The retained [certificate code](remote_anchor_edge_certificate.py) and [JSON output](remote-anchor-edge-certificate.json) contain only the \(b=1/2\), \(j=2\) witness. From the research-unit directory, run

```sh
uv run --no-project --with python-flint==0.9.0 python work/remote_anchor_edge_certificate.py --output /private/tmp/remote-anchor-edge-certificate.json
```

The retained run used Python 3.14.6, python-flint 0.9.0, FLINT 3.6.0, 26 low-kernel terms, 40 edge terms and 100 decimal working digits. All numerical operations affecting the certificate use Arb balls. The output records these versions, the source-file SHA-256 digest, the analytic errors and the verified inequalities. The output path is configurable; without `--output`, the code prints JSON without writing a file.

The calculation gives

\[
\begin{aligned}
m(R_b\delta_b)&\simeq-0.291998298576748406238436,\\
\frac{m(R_bg_b)}{\sqrt b}&\simeq-0.002990749383022553605781,\\
H_{b,2}&\simeq-1.351762049415157347728729.
\end{aligned}
\tag{3}
\]

Both masses are certified strictly negative. In the retained run, the full inverse norm is bounded by \(415.052\), the low-kernel operator remainder is below \(1.014\times10^{-30}\), and the complete analytic error in the edge response is below \(4.211\times10^{-23}\). Arb rounding enclosures are retained separately and included when certifying (1).

## Finite-rank kernel

Scale \(E=bx\). A measure with density in \(x\) has weighted coordinate \(f(x)=x\,d\nu/dx\), and the Hilbert norm is that of \(L^2((0,1),dx/x)\). The exact scalar kernel is

\[
Q_{00}(bx,by)=\sum_{n\ge1}C_nx^ny^n,
\qquad
C_n=\frac{(-1)^n(4\pi b)^{2n}\zeta(2n)}{(2n)!\zeta(2n+1)}.
\tag{4}
\]

This follows from the scalar cosine formula and \(\sum_{s\ge1}\phi(s)s^{-2n-1}=\zeta(2n)/\zeta(2n+1)\). In particular (4) includes the full denominator sum.

For the first \(N\) terms let \(V\) have columns \(x^n\), let \(D=\operatorname{diag}(C_n)\), and let

\[
G_{nm}=\frac1{n+m},\qquad T_N=I+DG.
\]

Then \(K_N=VDV^*\), and the verified finite inverse is

\[
R_N=I-VT_N^{-1}DV^*,
\qquad
\|R_N\|\le M_N:=1+\sum_{n,m=1}^N
\frac{|(T_N^{-1}D)_{nm}|}{2\sqrt{nm}}.
\tag{5}
\]

The bound uses \(\|x^n\|=1/\sqrt{2n}\) and the triangle inequality, so it needs no numerical eigenvalue estimate.

Put \(k_b=K_b\delta_b\), and use \(v(x)=\sqrt x\) for the weighted coordinate of \(x^{-1/2}dx\). The finite approximations have weighted coordinates

\[
a_N=R_NK_N\delta_1=\sum_{n=1}^N A_nx^n,
\qquad
p_N=R_Nv=\sqrt x+\sum_{n=1}^N B_nx^n,
\]

where

\[
T_N A=(C_n)_n,
\qquad
T_N B=\left(-\frac{C_n}{n+1/2}\right)_n.
\tag{6}
\]

Their masses are \(m(a_N)=\sum A_n/n\) and \(m(p_N)=2+\sum B_n/n\). Set

\[
c_N=\frac{1-m(a_N)}{m(p_N)}.
\]

The approximating measure for (2), expressed in \(x\), is

\[
-\delta_1+c_Nx^{-1/2}dx+
\sum_{n=1}^N(A_n+c_NB_n)x^{n-1}dx.
\tag{7}
\]

The factor \(\sqrt b\) in the original \(g_b\) cancels from this quotient and measure.

## Infinite-kernel error

The error uses the Taylor remainder of the cosine, not an assumption that the next omitted term dominates an infinite alternating series. Put \(r=N+1\) and

\[
t_N=\frac{(4\pi b)^{2r}\zeta(2r)}{(2r)!\zeta(2r+1)}.
\]

For real \(0\le x,y\le1\), the global cosine remainder and \(\phi(s)/s\ge0\) give

\[
|Q_{00}(bx,by)-Q_N(x,y)|\le t_Nx^ry^r,
\qquad
\eta_N:=\|K_b-K_N\|\le\frac{t_N}{2r}.
\tag{8}
\]

If \(M_N\eta_N<1\), the full inverse exists and

\[
\|R_b\|\le L_N:=\frac{M_N}{1-M_N\eta_N}.
\tag{9}
\]

This also proves invertibility on the finite-variation space by the [Hilbert and measure correspondence](gapped-continuous-reference.md#compact-low-band-operator). The certificate checks the strict inequality before using (9).

Let \(a=R_bk_b\) and \(p=R_bv\) in the scaled coordinates of this section. These auxiliary letters are unrelated to the large central-charge parameter. The source remainder has norm at most \(t_N/\sqrt{2r}\), so

\[
\begin{aligned}
\|a-a_N\|&\le E_a:=L_N\left(\frac{t_N}{\sqrt{2r}}+\eta_N\|a_N\|\right),\\
\|p-p_N\|&\le E_p:=L_N\eta_N\|p_N\|.
\end{aligned}
\tag{10}
\]

The finite norms in (10) are exact beta moments evaluated with Arb balls.

Scalar mass is unbounded on the Hilbert space. Instead use the bounded functional \(mK_b\). Its finite part and remainder satisfy

\[
\|mK_b\|\le B_N:=
\sum_{n=1}^N\frac{|C_n|}{n\sqrt{2n}}+\frac{t_N}{r\sqrt{2r}},
\qquad
\|m(K_b-K_N)\|\le\frac{t_N}{r\sqrt{2r}}.
\]

The identities \(R_bk_b=k_b-K_bR_bk_b\) and \(R_bv=v-K_bR_bv\) therefore give

\[
\begin{aligned}
|m(a)-m(a_N)|&\le F_a:=\frac{t_N}{r}+B_NE_a+
\frac{t_N}{r\sqrt{2r}}\|a_N\|,\\
|m(p)-m(p_N)|&\le F_p:=B_NE_p+
\frac{t_N}{r\sqrt{2r}}\|p_N\|.
\end{aligned}
\tag{11}
\]

After certifying \(|m(p_N)|>F_p\), the quotient error is bounded by

\[
|c-c_N|\le E_c:=
\frac{F_a+|c_N|F_p}{|m(p_N)|-F_p},
\qquad c=\frac{1-m(a)}{m(p)}.
\tag{12}
\]

These steps retain the scalar endpoint contribution and do not assign a false Hilbert norm to total mass.

### Edge functional

At a nonzero integer spin \(j\), the exact scalar-input edge kernel is

\[
Q_{j0}(j,bx)=\sum_{m\ge1}D_mx^m,
\qquad
D_m=\frac{2(-1)^m(2\pi)^{2m}(2jb)^m\sigma_{-2m}(j)}{(2m)!\zeta(2m+1)}.
\tag{13}
\]

This is the Ramanujan Dirichlet identity, and again sums every denominator. Retain the first \(J\) terms and call the resulting function \(q_J\). If \(r_e=J+1\), its Taylor remainder is bounded by

\[
|Q_{j0}(j,bx)-q_J(x)|\le t_e x^{r_e},
\qquad
t_e=\frac{2(2\pi)^{2r_e}(2jb)^{r_e}\sigma_1(j)\zeta(2r_e+1)}{(2r_e)!}.
\tag{14}
\]

The bound uses \(|c_s(j)|\le\sigma_1(j)\). Consequently the edge-functional remainder is at most \(d_e=t_e/\sqrt{2r_e}\), and the full functional norm is at most

\[
L_e=\sum_{m=1}^J\frac{|D_m|}{\sqrt{2m}}+d_e.
\]

Let \(\ell_J(f)=\int_0^1q_J(x)f(x)dx/x\). Every pairing with (7) is an exact beta moment. The computed response is

\[
H_N=-q_J(1)+\ell_J(a_N)+c_N\ell_J(p_N).
\]

The complete infinite-kernel error is bounded by

\[
|H_{b,j}-H_N|
\le t_e+L_eE_a+d_e\|a_N\|
+(|c_N|+E_c)(L_eE_p+d_e\|p_N\|)
+E_c|\ell_J(p_N)|.
\tag{15}
\]

All terms in this bound appear in the code. Arb rounding is propagated through the finite matrix, beta moments and error bounds. The program refuses to issue a certificate unless the full inverse, the nonzero mass denominator, both negative mass signs and the strict enclosure (1) are verified.

## Actual low source

Now return to the central-charge parameter \(a=100K/31\), and fix \(b=1/2\). The baseline theta atom at \(e=1/2\) is at the allowed gap endpoint and is not removed. There is no nonvacuum atom in \(0<e<b\); for large \(a\), the censored pair lies above \(b\). Thus the exact low source is

\[
D_a\delta_0+\rho_a(e)de,
\qquad D_a=4d(K),\qquad
\mu_a=\int_0^b\rho_a(e)de.
\]

Its exact scalar denominator-one vacuum density is

\[
\frac2e\left[
\cosh(2\pi\sqrt{ae})-
\cosh(2\pi\sqrt{(a-2)e})
\right]^2.
\tag{16}
\]

Uniformly on a fixed neighborhood of \(e=b\), this is \((2\pi^2/a)e^{4\pi\sqrt{ae}}(1+o(1))\). Indeed the difference of the hyperbolic arguments is \(2\pi\sqrt{e/a}(1+O(a^{-1}))\), so the difference of cosines is \(\pi\sqrt{e/a}e^{2\pi\sqrt{ae}}(1+o(1))\). The full vacuum denominator tail has at most half the leading exponential rate, and the mixed-cosine pair has a strictly smaller rate. The [full-denominator estimates](gapped-continuous-reference.md#scalar-margin) justify this comparison; the theta measure has no continuum.

Endpoint Laplace asymptotics therefore give

\[
\mu_a\sim\pi\sqrt b\,a^{-3/2}e^{4\pi\sqrt{ab}},
\qquad
\frac{\rho_a(e)de}{\mu_a}\rightharpoonup\delta_b,
\qquad
\frac{D_a}{\mu_a}\longrightarrow0.
\tag{17}
\]

For the last statement, \(d(K)\le2\sqrt K\) suffices. For localization, the region \(e\le b/2\) has a strict exponential loss, and setting \(e=b-t\sqrt b/(2\pi\sqrt a)\) in the remaining integral gives the limiting exponential profile in \(t\).

The convergence in (17) is weak on the closed interval, not in total variation. However, \(E\mapsto k_E\) is continuous with values in the low total-variation space. Its action on the normalized source converges in total variation to \(k_b\). The identity \(R_b=I-R_bK_b\) then proves weak convergence of the inverse images, convergence of their masses, and convergence against every continuous exterior kernel \(Q_{j0}(e,E)\). This justifies using the point source in the certificate.

## Negative completed edge

In the remote scalar-anchor limit, exact threshold cancellation sets

\[
\lambda_a=\frac{D_a+m(R_b\rho_a)}{m(R_bg_b)},
\qquad
u_{a,\infty}=-R_b\rho_a+\lambda_aR_bg_b.
\tag{18}
\]

The anchor's limiting continuum has scalar density \(-\lambda_ae^{-1/2}\), hence contributes nothing at nonzero spin. Equations (2), (17) and (18) imply

\[
\frac{q_{{\rm repair},2}(2)}{\mu_a}\longrightarrow H_{1/2,2}<0.
\tag{19}
\]

The exact vacuum denominator-one numerator at output spin \(j\) is \(2D_a(e+j)D_a(e-j)\). It vanishes at \(e=|j|\), since \(D_a(0)=0\). Thus its larger interior exponential rate does not enter the edge comparison. At \(j=2\), the complete vacuum denominator tail is bounded by a polynomial times \(e^{2\pi\sqrt a}\), while the censored pair has rate \(e^{2\pi\sqrt{1.2a}}\). The complete continued zeroth term is polynomial in \(a\) by the proved [joint arithmetic bound](gapped-continuous-reference.md#joint-arithmetic-estimate). Therefore

\[
|q_{C_a,2}(2)|\le C\,\operatorname{poly}(a)e^{2\pi\sqrt{1.2a}}
=o(\mu_a),
\tag{20}
\]

because \(4\pi\sqrt{a/2}=2\pi\sqrt{2a}\) is a strictly larger exponential rate. Combining (19) and (20) makes the complete edge numerator negative for every sufficiently large allowed \(a\). It is continuous through \(e=2\), so it remains negative on a nonempty interval \(2<e<2+\delta_a\). There is no assertion that \(\delta_a\) stays bounded away from zero. On that interval \(w_2(e)>0\), so the ordinary primary density itself is negative. Positive atoms cannot repair a negative absolutely continuous measure. Parity of this chosen construction gives the same result at spin minus two.

### Finite positive anchor

The failure occurs for actual compact repairs. For \(M>b\), define

\[
h_b(M)=-1+m(R_bk_M),\qquad d_b=m(R_b\delta_b).
\]

For each fixed \(M\) with \(h_b(M)\ne0\), the exact anchor coefficient satisfies

\[
\frac{\alpha_{a,M}}{\mu_a}\longrightarrow-\frac{d_b}{h_b(M)}.
\tag{21}
\]

By (3), \(d_b<0\) and \(m(R_bg_b)<0\). The [large scalar-input limit](gapped-continuous-reference.md#large-scalar-input) gives

\[
\frac{k_M}{\sqrt M}\longrightarrow-12g_b\quad\hbox{in total variation},
\qquad
\frac{h_b(M)}{\sqrt M}\longrightarrow-12m(R_bg_b)>0.
\]

Consequently (21) is positive for every sufficiently large fixed \(M\) and every sufficiently large \(a\).

The corresponding normalized edge response at fixed \(M\) is

\[
\begin{aligned}
H_{b,j}(M)={}&
\int Q_{j0}(j,E)\,d\left[-R_b\delta_b+
\frac{d_b}{h_b(M)}R_bk_M\right]\!(E)\\
&-\frac{d_b}{h_b(M)}Q_{j0}(j,M).
\end{aligned}
\tag{22}
\]

For fixed nonzero \(j\), the complete scalar-input kernel is \(Q_{j0}(j,M)=O_j(\log(2+M))\), with no zeroth constant. Hence \(H_{b,j}(M)\to H_{b,j}\) as \(M\to\infty\). Choose \(M_0\) so that \(h_b(M)>0\) and \(H_{b,2}(M)<0\) for every \(M\ge M_0\). For each such fixed \(M\), equations (17), (20) and (22) give a negative complete edge for all sufficiently large \(a\), while (21) gives a positive direct anchor. The low band and scalar threshold cancel exactly at each finite \(a,M\). Continuity again supplies an open negative interval, whose width may depend on both parameters. This proves the theorem.

## Verification and remaining scope

The finite-rank calculation and full-kernel error bounds were independently audited, including the scalar mass functional, quotient normalization and all Ramanujan denominators. Independent runs at 24 terms and 90 digits, 26 terms and 100 digits, and higher precision gave compatible negative enclosures. The lead independently reconstructed the numerical certificate and its remainder estimates, then ran the retained code and reproduced its JSON output exactly, including the source digest. The retained code adds explicit failure checks, a configurable output path, version metadata and a source digest.

A complete independent review accepted the retained proof, code and JSON, including every analytic error bound, the source-to-response limit and the stated finite-anchor quantifier. A further interval-arithmetic audit checked the rounding and comparison operations used for the final enclosures. The original numerical author separately verified the integrated coordinate convention and reproduction. The source digest matches the retained output; display spacing, local links, sequential equation labels and whitespace were checked.

The source localization, exact vacuum edge zero, strict exponential-rate comparison and return to finite positive anchors are the analytical steps needed to interpret the certificate. This fixed-cutoff response shows why scalar boundary positivity and a positive direct anchor alone do not control the other spins. It supplies no inversion estimate for the full-spin boundary packet when \(b=\kappa a\), and gives no sign conclusion for that proportional-cutoff problem.
