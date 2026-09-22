# Conjecture D, round 7: a nearer wide anchor and first-degree initialization

Date: 17 September 2026.

## 0. Main results and logical scope

As in the earlier rounds,

\[
 a=(c-1)/12=100K/31,\qquad b=\kappa a,\qquad c_L=c_R=c.
\]

This note proves two **sufficient parameter families**, conditional on the
canonical continued kernel, its all-spin arithmetic bound, full positive
compression/Gram identity, the measure-space inverse transfer, and the
signed-integer-quadrature and complete modular-limit framework of the project.
The new quantitative inverse and anchor estimates are proved below rather
than assumed from round 6. We do not independently establish the primitive
Gram identity or the canonical continuation. These remain substantive premises.

| Initialization | Explicit finite kappa | Open endpoint of the fixed sufficient estimate |
|---|---:|---:|
| Retain degree `floor(sqrt(aU))` | 0.000535 | 0.00053539437630787443921697... |
| Match only mass and the first square-root moment | **0.00065** | **0.00065358704383695435407030...** |

For both explicit values, `a0=10^10` and `K0=3100000000`. Every larger K,
with the same corresponding kappa and auxiliary constants, is covered.
For each fixed positive kappa strictly below the corresponding endpoint,
sufficiently large K is covered; no single K0 uniform in kappa is asserted.

The complete initial relative error is less than `exp(-1000000)` for the
retained-degree example and `exp(-10000000)` for the first-degree example.
The standard-library rational-interval verifier passes **189 comparisons** at
128-bit and 256-bit square-root precision. It also replays the previous round's
197 comparisons and its embedded preceding certificates. This is not a formal
proof-assistant verification, not independent verification of the primitive
analytic premises, and not a computed spectrum.

### Changes to the construction

Both cases replace the threshold anchor by the same exactly normalized
construction on **[B, 10^8 B]**, rather than [2B,20000B]. The lower endpoint
coincides with the protecting cutoff, but the seed is an ordinary continuous
measure with no atom at that endpoint. Its restriction to the closed low band
therefore has zero mass. Its value at the single endpoint may be assigned zero.

Both use a delayed common initial cutoff `B_init=u^2 a+4`. The first case
retains the initial moment-degree and quadrature requirements of round 6.
The second case changes the initial degree to 1 and specifies a **single
repeated node in each initial spin row**. The tail moment degree, mass endpoint
rule, and least-front mechanism are retained. The second case is not a statement
about the former high-degree selector or the previously adopted individual
spectrum. No earlier energy, multiplicity or effective algorithm is transferred.

A larger sufficient endpoint is a lower bound on the supremum attainable by
this enlarged mechanism, not an upper impossibility bound. Neither endpoint
is claimed to be the sharp spectral bound or a global optimization over all
initial scales and all anchors.

## 1. Sources and inherited primitive facts

The attached `inputs/round6/` directory is a byte-for-byte copy of the preceding
research package, including its round-5 and round-4 inputs. See
`dependency-preservation.json` for all 28 file comparisons. The full round-6
analysis was retrieved through Files and read before these changes.

The current repository threshold definitions were reread through GitHub:

- `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-anchor-constants.md`,
  blob `545c5c5ba49aa144f0eb9aaffffaace2f7556026`, especially GA3--GA4.

Other exact primitive versions are those bound in the retained preceding source
ledger: `global-inverse-constants.md` (GI3--GI8, GI17--GI20),
`completion-global-constants.md`, `vacuum-global-constants.md`, and the
counterexample TeX source. Source hashes identify the versions, not formal
verification of their contents.

Write `Rcal=Q+12 g tensor g`, `P_D=I+Rcal_D`, and retain

\[
 P_D\succeq0,\quad \|P_D\|\le L_0D^3,\quad L_0=2\cdot10^9,
 \qquad D\ge2,
\tag{1.1}
\]

\[
 D_0=345895983,\quad C_Z=172947960,
\]

\[
 |\mathcal R_{jJ}(e,E)|\le D_0(1+\log C)\sqrt{eE}\quad(E\le C),
 \qquad |\mathcal R_{j0}(e,E)|\le63\sqrt{eE},
\tag{1.2}
\]

\[
 \sum_j\int e\,d\omega_j\le3B^2,\quad
 \sum_j\int e^2\,d\omega_j\le3B^3,\quad
 \sum_j\int\sqrt e\,d\omega_j\le3B^2,
 \qquad |c_j|\le4\sqrt B\ (|j|\le B).
\tag{1.3}
\]

The weights remain `d omega_0=de/e` and
`d omega_j=de/sqrt(e^2-j^2)`. The scalar zero-energy atom is separate.
Measures retain their upper-endpoint and nonzero spin-edge atoms. We never
apply the threshold functional to an unrestricted scalar Hilbert vector.

### 1.1 Elementary approximation inputs

The Chebyshev identity

\[
 T_n((w+w^{-1})/2)=(w^n+w^{-n})/2
\]

was checked against NIST DLMF 18.5.1:
<https://dlmf.nist.gov/18.5#E1>. Together with Cauchy's estimate it gives, for an
analytic function bounded by M on a Bernstein ellipse of parameter rho,

\[
 \|A-p_N\|_I\le {2M\over\rho-1}\rho^{-N},\qquad
 \|A-p_N\|_{\rm target}\le {2A_*\over\rho-A_*}M(A_*/\rho)^N.
\tag{1.4}
\]

Here `|T_n|<=A_*^n` on the real target interval. The polynomial norm bounds are

\[
 \|p\|_\infty\le {d+1\over\sqrt\ell}\|p\|_2,\qquad
 \|p'\|_\infty\le {2(d+1)^3\over\ell}\|p\|_\infty.
\tag{1.5}
\]

They follow from orthonormal Legendre expansion and a Chebyshev derivative
expansion; their elementary derivations are included in round 4. The real
extrapolation inequality follows from the alternating-extrema zero count.
No numerical interpolation residual is used as a substitute for (1.4).

For the scalar exception `F(z)=A(z)+c sqrt(z)`, approximate only the entire A.
Then `q_N(s)=p_N(s^2)+cs` is a polynomial of degree at most 2N, and

\[
 (s\partial_s-1)q_N(s)=r_N(s^2),\quad
 r_N(z)=(2z\partial_z-1)p_N(z).
\tag{1.6}
\]

The square-root term cancels exactly, leaving degree N in energy. The identity

\[
 p_N(z)=-r_N(0)+{\sqrt z\over2}
 \int_0^z {r_N(v)-r_N(0)\over v^{3/2}}\,dv
\tag{1.7}
\]

is a polynomial identity term by term. It implies
`||p_N||<=3(N+1)^3||r_N||` and
`||p_N'||<=6(N+1)^6||r_N||` on [0,1]. The coefficient c is recovered from
`q_N(1)-p_N(1)`. No branch analyticity of sqrt(z) at zero is assumed.

## 2. Full-space inverse with exponent 25.3 on B >= 10^6

All new operator constants have domain

\[
 \boxed{B\ge B_*=10^6.}
\tag{2.1}
\]

This is a change of the quantified domain, not a claim about small bands.
Every band in the finite examples and their larger-a continuation satisfies it.

Use the fixed observation geometry

\[
 M_*=10^8,\quad H_*=10^4,\quad \rho_*=21/20,\quad
 A_*={10001\over9999}.
\tag{2.2}
\]

The energy interval is [1,M_*], and the square-root observation interval is
[1,H_*]. The ellipse has center `(M_*+1)/2` and real semiaxis
`(M_*-1)(rho_*+rho_*^-1)/4`. Its semiaxis exceeds the center by more than
`sqrt(M_*)`; hence the maximum imaginary square root is attained at its
leftmost point. Direct exact inequalities give

\[
 4\pi\max_{\mathcal E}|\Im\sqrt z|<3066,
 \qquad \max_{\mathcal E}|z|<100060000.
\tag{2.3}
\]

For unit f in H_B and m=|j|, write the analytic output part as

\[
 A_j(z)=\sum_J\int Q_{jJ}(m+Bz,E)f_J(E)\,d\omega_J(E).
\]

The full output is `F_j(z)=A_j(z)+1_{j=0}c_f sqrt(z)`, where
`c_f=12 sqrt(B) m_g(f)`. The scalar analytic part satisfies **A_0(0)=0**.

The elementary inequality `|Im sqrt(z+s)|<=|Im sqrt(z)|` for real s>=0
controls both output chiral factors Bz and Bz+2m. The intact cosine bracket
therefore gives

\[
 |Q^{(\ge1)}_{jJ}(m+Bz,E)|
 \le400000\sqrt{BE}\,e^{3066B}.
\tag{2.4}
\]

For example, sum `min(4,X/d^2)` by its integral with
`X=8 pi^2 BE(|z|+2)`; its prefactor is
`8 sqrt(2) pi sqrt(|z|+2)<400000`. The continued central term is bounded
**separately** by `4 C_Z BE`. Combining with (1.3),

\[
 \sup_{\mathcal E}|A_j|\le2\cdot10^9 B^3 e^{3066B}
 \le e^{3067B}=:\mathcal M_B.
\tag{2.5}
\]

The last absorption is checked at B_* and is monotone thereafter.

### 2.1 Observation and reconstruction

Set `q=<f,P_B f>` and extend f by zero to `(M_*+1)B`. Observe at
`e=|j|+Bs^2`, `1<s<H_*`. Since `d omega_j>=ds/H_*`, positivity gives

\[
 \left(\sum_j\|F_j(s^2)\|_{L^2(ds)}^2\right)^{1/2}
 \le5\cdot10^{18} B^{3/2}\sqrt q.
\tag{2.6}
\]

This observation interval does not change any cutoff in the actual recursion.

Let n=N+1 and `delta_j=||F_j(s^2)||_2`. The polynomial in (1.6) obeys

\[
 \|q_N\|_2\le\delta_j+4000\mathcal M_B\rho_*^{-N},\quad
 \|q_N\|_\infty\le n\|q_N\|_2,\quad
 \|q_N'\|_\infty\le n^3\|q_N\|_\infty.
\tag{2.7}
\]

Consequently `||r_N||_[1,M_*] <=10001 n^4 ||q_N||_2`.
Extrapolation to [0,1] costs A_*^N. Equations (1.6)--(1.7) give a common
signal coefficient `10^5 n^10 A_*^N` and error coefficient
`10^9 n^10 M_B (A_*/rho_*)^N`.

The scalar row is integrated using its exact zero, not a constant error:

\[
 \|A_0(z)+c_f\sqrt z\|_{L^2((0,1),dz/z)}
 \le\|A_0'\|_{[0,1]}/\sqrt2+|c_f|.
\tag{2.8}
\]

The derivative tail is at most
`10^6 n^2 M_B (A_*/rho_*)^N`, as follows by summing the differentiated
Chebyshev series. Nonzero rows have low weight at most log(2B)<=B.
Using (2.6), at most 3B rows, and `f=P_Bf-Rcal_Bf`, choose

\[
 N=\lceil63200B\rceil.
\]

Since `n<=64000B`, the resulting deliberately loose bound is

\[
 \begin{split}
 1\le{}&10^{75}B^{12}e^{63200(\log A_*)B}\sqrt q\\
 &+10^{60}B^{11}
 e^{-[63200\log(\rho_*/A_*)-3067]B}.
 \end{split}
\tag{2.9}
\]

For clarity, before rounding the signal coefficient is at most
`5*10^23 n^10 B^2 A_*^N+50000B^(3/2)` and the error coefficient is at most
`2*10^9 B n^10 M_B (A_*/rho_*)^N`. These imply the displayed powers and
constants by integer comparisons in the verifier.

The error rate is greater than 3.89. Its full term is below 1/4 at B_*
and decreases thereafter. The signal coefficient satisfies

\[
 {4\over3}10^{75}B^{12}e^{63200(\log A_*)B}<e^{12.65B}
 \quad(B\ge B_*).
\]

Here `63200 log(A_*)=12.640000042...`; the polynomial losses are explicitly
retained. Thus

\[
 \boxed{P_B\succeq e^{-25.3B}I,\quad\|P_B^{-1}\|\le e^{25.3B}.}
\tag{2.10}
\]

The unchanged full-measure inverse transfer bounds its weighted norm by
`64 D_0^2 B^(15/2) e^(25.3B)`. The prefactor is at most `e^(0.1B)` on this
domain. Therefore

\[
 \boxed{\|T_B\|_{c\to c},\ \|T_B\|_{\mathrm{TV}\to\mathrm{TV}}
 \le e^{25.4B}.}
\tag{2.11}
\]

Atoms and the singular part are preserved by this inverse. No finite-matrix
spectral calculation enters the argument.

## 3. Move the wide anchor's lower endpoint to the protecting band

The threshold row, independent of the eventual anchor interval, is still

\[
 \zeta_B(E,0)=-1-\mathfrak a\big(T_B[
 (\mathcal R_{\le B,(E,0)})d\omega]\big).
\tag{3.1}
\]

Define the new normalization and seed by

\[
 I_B=\int_B^{M_*B}\zeta_B(E,0)^2{dE\over E},\qquad
 d\psi_B=\mathbf1_{j=0,[B,M_*B]}
 {\zeta_B(E,0)\over I_B}{dE\over E},
\tag{3.2}
\]

\[
 v_B=T_B[(\mathcal R\psi_B)_{\le B}d\omega],\quad
 \theta_B=\psi_B-v_B.
\tag{3.3}
\]

There is no atom at E=B. Thus the direct seed has zero low-band measure.
Once I_B>0 is proved, the exact column identity and bounded integration imply

\[
 [\theta_B+(\mathcal R\theta_B)d\omega]_{\le B}=0,\qquad
 \mathfrak a(\theta_B)=I_B^{-1}\int_B^{M_*B}\zeta_B^2{dE\over E}=1.
\tag{3.4}
\]

The local repair remains
`sigma=T_B nu-a(T_B nu)theta_B`. Its full low output is nu; its threshold is
zero; it preserves the vacuum and all input atoms. The wider/nearer anchor
changes the repair operator, so its full tail estimates are redone below.

### 3.1 Normalization, with the scalar rank term kept exact

Set E=Bz and write

\[
 \zeta_B(Bz,0)=A_B(z)+c_B\sqrt z,\qquad A_B(0)=-1.
\]

Only A_B is entire in energy. On the ellipse in Section 2, the scalar-input
higher kernel has the endpoint-preserving bound

\[
 |Q_{j0}(e,Bz)|\le2\cdot10^{10}Be\,e^{3066B}.
\]

Its c-norm on the low band is at most `3*10^11 B^4 exp(3066B)`. Applying
(2.11), including the constant -1, gives

\[
 \sup_{\mathcal E}|A_B|\le e^{3093B}.
\tag{3.5}
\]

Repeat (1.6) with `delta=||zeta_B(Bs^2,0)||_L2([1,H_*])`. Because
`r_N(0)=-p_N(0)`, the precise reconstruction needed here is just

\[
 1\le10001n^4 A_*^N\delta+
 10^8n^4e^{3093B}(A_*/\rho_*)^N.
\tag{3.6}
\]

Take N=ceil(63700B). The last term is below 1/4 for B>=B_*; its exponential
margin exceeds 2.19. Also

\[
 I_B=2\int_1^{H_*}\zeta_B(Bs^2,0)^2{ds\over s}
 \ge\delta^2/5000
 \ge {9\over80000\cdot10001^2 n^8 A_*^{2N}}.
\]

The right side is at least `exp(-25.5B)`. Its main exponent is
`127400 log(A_*)=25.480000084...`, and every logarithmic prefactor is included
in the finite comparison at B_* and its derivative continuation. Hence

\[
 \boxed{I_B\ge e^{-25.5B},\quad A_\psi:=I_B^{-1/2}\le e^{12.75B}.}
\tag{3.7}
\]

On the same real interval use degree ceil(64000B). The remainder relative
to sqrt(I_B) is exponentially small since
`64000 log(rho_*)-3093-12.75>0`. With `delta<=sqrt(5000) sqrt(I_B)`, the
polynomial norm bound gives

\[
 \sup_{[B,M_*B]}|\zeta_B|\le10^7B\sqrt{I_B},\qquad
 \sup|\zeta_B/I_B|\le10^7B A_\psi.
\tag{3.8}
\]

Also `||psi_B||_H=A_psi` exactly and
`||psi_B||TV<=sqrt(log M_*) A_psi<5 A_psi`.

## 4. Schur control and the complete output of the new anchor

The quadratic-form argument of round 6 applies with C_band=M_* B.
In Hilbert numerator notation, write theta=(-v,psi) and
`h_B=Rcal_low,high psi`. The exact identity is

\[
 0\le\langle\theta,P_{C_{\rm band}}\theta\rangle
 =\langle\psi,P_{\rm high}\psi\rangle
 -\langle h_B,P_B^{-1}h_B\rangle
 \le L_0 C_{\rm band}^3 A_\psi^2.
\tag{4.1}
\]

For D>=C_band, zero extension and positivity imply

\[
 \|P_D\theta\|\le L_0(C_{\rm band}D)^{3/2}A_\psi.
\tag{4.2}
\]

This is a bound on the completed cancelling seed, not separate large bounds
on its two parts. It is still an L2 bound, requiring a pointwise conversion.

### 4.1 Uniform pointwise conversion for the enlarged support

For e>B observe [e,e+1] in spin j and take D=max(C_band,e+1). Since theta's
direct measure there is psi, (4.2) and d omega_j>=dE/(e+1) give

\[
 \|\mathcal R\theta\|_{L^2([e,e+1],dE)}
 \le(1+L_0C_{\rm band}^3)(e+2)^2A_\psi.
\tag{4.3}
\]

This inequality includes spin openings. To recover pointwise values, use a
parameter-2 ellipse on that same unit interval. Its chiral square-root
imaginary parts have squared magnitude at most 5/16, including an output edge.
The complex kernel obeys

\[
 |\mathcal R_{jJ}(z,E)|
 \le D_0(1+\log C_{\rm band})\sqrt{(e+2)E}
 e^{4\pi\sqrt{C_{\rm band}}}.
\tag{4.4}
\]

Use a rough seed norm **only for this approximation remainder**. The scalar
column and (2.11) give

\[
 \|h_Bd\omega\|_c\le4\cdot10^7B^3A_\psi\le e^{B/100}A_\psi,
\]

\[
 \|v_B\|_c\le e^{25.41B}A_\psi,\quad
 \|\theta_B\|_c\le e^{25.42B}A_\psi,\quad
 \int\sqrt E\,d|\theta_B|\le e^{25.43B}A_\psi.
\tag{4.5}
\]

On B>=B_*, the remaining real prefactor costs at most exp(B/100), and
`4pi sqrt(M_*B)<=40pi B`. Thus the local complex bound is

\[
 \sup_{\mathcal E_2([e,e+1])}|\mathcal R\theta|
 \le\sqrt{e+2}\,e^{152B}A_\psi.
\]

Choose degree ceil(300B). Its remainder is bounded by
`2 sqrt(e+2) exp(-(300 log2-152)B) A_psi`, with a rate greater than 55.
Apply the unit-interval polynomial L2-to-sup estimate to the approximant.
Combining with (4.3) proves

\[
 \boxed{|(\mathcal R\theta_B)_j(e)|
 \le10^{37}B^4(e+2)^2A_\psi,\quad e>B,\quad |j|\le e.}
\tag{4.6}
\]

The surviving coefficient is bounded by
`301 L_0 M_*^3+302<10^37`; the extra approximation error is less than one
additional `(e+2)^2 A_psi`. The rough inverse norm in (4.5) appears only in
that negligible approximation remainder, not the main exponent.

### 4.2 Arbitrary low-band changes need no vanishing moments

For **any** ordinary signed low-band input nu, including atoms, set
`w=T_B nu`, `sigma=w-a(w)theta_B`. At e>B its complete numerator is
`Rcal w-a(w)Rcal theta-a(w)psi_num`. Use (2.11), (3.8), and (4.6).
The real low-seed term is at most
`(e+2)^2 exp(25.41B)||nu||c`; the other two are bounded by
`(e+2)^2(10^37B^4+10^7B) exp((25.4+12.75)B)||nu||c`.
The remaining polynomial sum is at most exp(0.35B). Therefore

\[
 \boxed{|r_B[\nu]_j(e)|
 \le (e+2)^2e^{(77/2)B}\|\nu\|_c.}
\tag{4.7}
\]

This is the **whole** exterior repair, including the direct anchor beginning
at B, not at 2B. There is no hidden thermal bonus from a discarded interval.
No moment cancellation is needed for (4.7).

The entire low-gap source, including cancelled theta atoms, satisfies
`||nu_gap||c<=13400 a b^(5/2) exp(4pi sqrt(ab))`. Its prefactor costs at most
exp(b/10) on the new domain. Consequently

\[
 \boxed{|q^{\rm ref}_j(e)-q^{\rm vac}_j(e)|
 \le a(e+2)^2 e^{4\pi\sqrt{ab}+(193/5)b}.}
\tag{4.8}
\]

Below we write `C=77/2=38.5` and `C_ref=193/5=38.6`.

### 4.3 Moment-cancelled repairs and the new tail operator

When nu has vanishing xi moments through degree k, take
`epsilon=||nu||TV sqrt(a) rho^-k` for initial cells. Their raw bound has
factor `128 epsilon sqrt(e) exp(gamma_a sqrt(ae))`. Integrating it costs at
most exp(B/100), and the one measure inverse costs exp(25.4B).
After dividing by H and taking exterior maxima, the four terms are bounded by

\[
 \epsilon\sqrt B\,e^{(\gamma_a-h)\sqrt{aB}}
 \left[128+e^{26B}+e^{CB}+e^{CB}\right].
\tag{4.9}
\]

The last term is the direct seed; its lower support is B, so it gets the same
h as the induced term. The output polynomial `(e+2)^2` is absorbed only after
maximizing at e=B, using
`10^37 B^4(B+2)^2<=sqrt(B) exp((C-25.4-12.75-.01)B)`.
All these absorptions are checked explicitly.

For a short tail cell take instead
`epsilon=||nu||TV sqrt(B) 2^-k` and replace gamma_a sqrt(a) by 5. Summing all
four terms in (4.9), while `h sqrt(a)>5`, gives

\[
 \mathrm{relative\ tail\ error}
 \le\|\nu\|_{\rm TV}B\,2^{-k}e^{39B}.
\tag{4.10}
\]

With S=a+L, the unchanged source bound is exp(14S), B<=2S, and B<=exp(S).
Hence the new full tail error is bounded by

\[
 e^{93S}2^{-k}.
\tag{4.11}
\]

The retained tail degree constant 1500000 is more than sufficient for the
same `(1/64)(2+L)^-4` budget. The shell sum is at most 9/128.
This is a new bound for the new anchor, not an old completion theorem applied
outside its assumptions.

## 5. Reference control, signed cells, and the two initialization choices

Retain the round-5 uniform positive background and comparison function,

\[
 q^{(1)}_{a,j}(e)\ge c_0(e^2-j^2)e^{8.85\sqrt{ae}},
 \quad c_0={81\over31250},\quad H_a(e)=e^{8.8\sqrt{ae}}.
\tag{5.1}
\]

The derivation from the exact vacuum factorization is present in the preserved
inputs. Its constants and the tail polynomial inequalities are rechecked.
The spin-edge factor is never dropped. Set R0=12/5 and consider the two
preselected envelopes:

| Case | R | t (lower fraction omitted in the positive subinterval estimate) | Envelope | Error exponent e0 |
|---|---:|---:|---:|---:|
| Retained degree | 63/20 | 79/100 | kappa<=0.000536 | 7.66 |
| First degree | 49/20 | 4/5 | kappa<=0.000655 | 8.7 |

Set T=R0 b, U=Rb, W=U+1, x=sqrt(aU). Throughout both envelopes,

\[
 h\sqrt{R_0}-4\pi-C_{\rm ref}\sqrt{\bar\kappa}>1/20,
 \qquad h-2\pi>5/2.
\tag{5.2}
\]

Thus the finite tests

\[
 {5\over2}\sqrt{aT}>\log(2048aT),\qquad
 {1\over20}\sqrt{ab}>\log(4a(T+2)^2)
\tag{5.3}
\]

imply `|qref-q1|<=H/2` at all e>=T. Both ratios decrease in e. The direct
anchor is included even where T lies within its support.

Through W, correct weight integration gives the **total** signed error bound

\[
 \|q^{\rm ref}-q^{(1)}\|_{\rm TV,\le W}
 \le aW^3[1536e^{2\pi\sqrt{aW}}+12e^{4\pi\sqrt{ab}+C_{\rm ref}b}]
 \le1548aW^3e^{e_0x}.
\tag{5.4}
\]

It also gives the total residual bound, for any integer replacement whose
mass equals its source cell mass,

\[
 \sum_i\|\nu_i\|_{\rm TV}\le6626aW^3e^{4\pi\sqrt{aW}}.
\tag{5.5}
\]

The positive vacuum contribution dominates the gap-repair exponential in this
source estimate on both envelopes. No additional spin-count factor is needed.

### 5.1 A common signed-moment estimate

Each original initial cell is `[max(b,|j|),V]`, V in [U,U+1]. Use its upper
fraction 1-t only to estimate the positive integral; it is not a restriction
on node support. Its minimum full xi-length is

\[
 d_\xi\ge\sqrt b\,d_*,\qquad
 d_* =\min\{\sqrt R-1,\sqrt{R-R_0}\}.
\]

The exact vacuum factorization gives density

\[
 {d\mu_1^\xi\over d\xi}\ge {16\pi^2\over9a}\xi
 e^{A[\sqrt{E+|j|}+\sqrt{E-|j|}]},\quad
 A=\pi(\sqrt a+\sqrt{a-2}),
\tag{5.6}
\]

when its smallest sinh argument exceeds one, as checked at the finite tuples.
Using `A>=2pi*(999/1000)sqrt(a)`, a uniform action lower coefficient is

\[
 s_0={999\over1000}\,2\pi
 \min_{m\in\{1/R,R_0/R\}}
 \left[t\sqrt{1-m}+\sqrt{2m+t^2(1-m)}\right].
\tag{5.7}
\]

The minimum is at R0/R in both cases. For spins below b the action decreases
up to b by the weighted Cauchy inequality; between b and T it is concave.
These facts reduce **all spins** to the two endpoint checks, not a grid.

For any nonnegative degree-k polynomial, n=k+1,

\[
 \int p\,d\mu_1\ge {\kappa\over d_p n^3}e^{s_0x}S_+,
 \qquad \sup_I p\le e^{\chi k}S_+,
\tag{5.8}
\]

where

\[
 \chi=\log{1+\sqrt t\over1-\sqrt t},\quad
 d_p=25\ \text{(retained degree)},\quad d_p=100\ \text{(first degree)}.
\]

The prefactor follows from the explicitly checked comparison
`(2pi^2/9)t(1-t)sqrt(R-R0)d_*>1/d_p`. Combining (5.4) and (5.8),

\[
 \mathcal L(p)\ge S_+
 \left[{\kappa\over d_p n^3}e^{s_0x}
       -1548aW^3e^{e_0x+\chi k}\right].
\tag{5.9}
\]

For the retained-degree case, k=floor(x), the constants and positive margin
are the same as round 6: `s0-chi-7.66>0.04445`. The corresponding full-degree
positivity and prescribed-count reserve tests are retained and checked.

## 6. First-degree initialization: one repeated node in each initial row

Here R=49/20, t=4/5 and **k=1**, rather than floor(x). The minimum cell length
is now sqrt(R-R0), not sqrt(R)-1. The resulting action coefficient is
`s0=9.5324304830255...`, so `s0-8.7>0.83`.

Because k is fixed, the extrapolation loss `chi*k` is a constant, not a term
proportional to x. A sufficient finite positivity condition is

\[
 (s_0-8.7)x>
 \log(309600/\kappa)+\log a+3\log W+3\log2+\chi.
\tag{6.1}
\]

It makes (5.9) strictly positive for **every nonzero nonnegative affine
polynomial** on the full cell, uniformly in V in [U,U+1]. In particular its
mass is positive. Endpoint density positivity and a mass increase greater
than one on [U,U+1] follow from the reference invariant at U>T and (5.1).

Choose the same integer-mass endpoint rule as before:

\[
 M_j=\left\lceil\mu_j([\max(b,|j|),U])\right\rceil,
 \qquad \mu_j([\max(b,|j|),V_j])=M_j.
\tag{6.2}
\]

The strictly increasing endpoint mass ensures existence and uniqueness in
[U,U+1]. At this chosen endpoint let

\[
 \bar\xi_j={1\over M_j}\int_{\max(b,|j|)}^{V_j}
 \sqrt{E-|j|}\,d\mu_j(E).
\tag{6.3}
\]

Let alpha and beta be the two xi endpoints. Strict positivity of
`L(xi-alpha)` and `L(beta-xi)` gives

\[
 \alpha<\bar\xi_j<\beta.
\]

This implication is valid for the **signed** original measure; it is not an
assumption that its barycenter lies in its support. It was proved by (6.1).

Define explicitly

\[
 \boxed{\mathcal Q_j=M_j\,
 \delta_{(|j|+\bar\xi_j^2,\,j)}.}
\tag{6.4}
\]

This one distinct node with positive integer multiplicity matches the cell
mass and first xi moment exactly. It is equivalently M_j unit nodes at the
same location. Higher moment matching is not asserted or needed in this
initial stage. The tail still uses its full high-degree quadrature.

This eliminates the initial high-dimensional node-selection problem. It does
**not** compute the exact cell mass, its ceiling, its endpoint, or either of
the actual moments. In particular, no new all-m computability or practical
runtime guarantee follows from the simplification alone.

### 6.1 Why no high moments are needed for the initial error budget

Use the complete arbitrary-input repair bound (4.7), not the old high-degree
moment-cancellation lemma. The threshold-weighted source satisfies

\[
 \sum_j\|\nu_j\|_c
 \le4\sqrt W\sum_j\|\nu_j\|_{\rm TV}
 \le26504aW^{7/2}e^{4\pi\sqrt{aW}}.
\tag{6.5}
\]

Thus for any common B>W,

\[
 \boxed{\mathfrak E_{\rm init}\le
 26504aW^{7/2}(B+2)^2
 e^{4\pi\sqrt{aW}+CB-h\sqrt{aB}}.}
\tag{6.6}
\]

The exterior maximum occurs at e=B because
`(e+2)^2 exp(-h sqrt(ae))` decreases once `h sqrt(aB)>4`.
All anchor components and all initial rows are included. No approximation
of an unmatched moment is hidden in (6.6).

Let B=u^2 a+4. Its leading rate is the simple quadratic

\[
 \Phi_1(\kappa,u)=4\pi\sqrt{R\kappa}+Cu^2-hu.
\tag{6.7}
\]

At fixed kappa the unconstrained minimum is exactly at

\[
 \boxed{u={h\over2C}={4\over35}.}
\tag{6.8}
\]

This choice satisfies B>W throughout the chosen envelope. Since
`hu-Cu^2=88/175`, the open endpoint is

\[
 \boxed{\kappa_{7,1}
  =\left({22\over175\pi\sqrt{49/20}}\right)^2
  =0.00065358704383695435407030\ldots.}
\tag{6.9}
\]

This is an exact optimization of the **fixed arbitrary-repair cost in u**,
not of all anchors, operator estimates or initial scales. It includes a
strict improvement even though the initial moment degree has been reduced.

## 7. Retain the old degree as a separate comparison family

Here use R=63/20, t=79/100, `k=floor(sqrt(aU))`,

\[
 u=11/100,\qquad \rho=16/5,\qquad B=u^2a+4.
\]

The actual cell length satisfies `d_xi<=sqrt(W-b)`. The corresponding complex
growth is

\[
 \gamma_a=\pi(\rho-\rho^{-1})\sqrt{(W-b)/a}.
\]

The complex input modulus, rho>=2, and gamma_a<h-1 are explicitly checked.
The source bound is (5.5). From (4.9), the leading worst rate is

\[
 \Phi_k=\sqrt{R\kappa}(4\pi-\log\rho)+Cu^2+
 [\pi(\rho-\rho^{-1})\sqrt{(R-1)\kappa}-h]u.
\tag{7.1}
\]

Write `Phi_k=D sqrt(kappa)-M`, with

\[
 D=\sqrt R(4\pi-\log\rho)
   +\pi(\rho-\rho^{-1})u\sqrt{R-1},\qquad M=hu-Cu^2.
\]

Then

\[
 \boxed{\kappa_{7,k}=(M/D)^2
  =0.00053539437630787443921697\ldots.}
\tag{7.2}
\]

The direct term is bounded with lower support B, **without** the old sqrt(2)
thermal benefit. Its upper rate equals the induced term's conservative upper
rate. The other two rates are strictly smaller.

## 8. Finite certificates and every larger K

For both families take `a0=10^10`, `K0=3100000000`.

| Quantity | Retained-degree family | First-degree family |
|---|---:|---:|
| kappa | 107/200000 = 0.000535 | 13/20000 = 0.00065 |
| b | 5350000 | 6500000 |
| T | 12840000 | 15600000 |
| U | 16852500 | 15925000 |
| B_init | 121000004 | 6400000196/49 |
| Initial degree | 410517965 | **1** |
| Number of initial rows | 25680001 | 31200001 |
| Anchor upper support in initial repair | 12100000400000000 | 640000019600000000/49 |

The low-degree variant has one distinct inserted node **per initial row**, not
one node in the entire spectrum. Its multiplicity can be enormous. The wider
anchor extends farther in energy; this is not a claim of overall numerical
speedup or a fully evaluated spectrum.

### 8.1 Full first-degree error with no hidden moment residual

At fixed kappa and u define delta=sqrt(R kappa). Concavity in W=U+1 and
B=u^2a+4 bounds (6.6) by

\[
 \log\mathfrak E_{\rm init}
 \le a\Phi_1+4C+{2\pi\over\delta}
   +\log[26504aW^{7/2}(B+2)^2].
\tag{8.1}
\]

At the first-degree example its upper endpoint is approximately
`-13817553.4809492`, giving

\[
 \boxed{\mathfrak E_{\rm init}<e^{-10000000}.}
\]

The verifier also evaluates the tighter direct finite logarithm of (6.6),
as an independent algebraic comparison. The leading rate is already strictly
negative; increasing a is not used to repair a positive rate.

Under a->r a, r>=1, the negative linear term scales by r and the logarithmic
prefactor grows by at most `(13/2) log r`. The verifier checks
`-a0 Phi_1>13/2`, so the finite bound persists for every larger a.

### 8.2 Retained-degree errors

Let `q_rho=pi(rho-rho^-1)` and
`P=log(6626aW^3 sqrt(aB))`. For each of the four terms set
`c_i=0,26,C,C` and `ell_i=log128,0,0,0`. They all use the same h, because
our direct anchor begins at B. With

\[
 \Phi_i=\delta(4\pi-\log\rho)+c_i u^2+(\gamma-h)u,
 \quad\gamma=q_\rho\sqrt{(R-1)\kappa},
\]

square-root concavity and the degree floor give

\[
 \log\mathcal E_i\le
 a\Phi_i+4c_i+{2\pi\over\delta}+\log\rho
 +{q_\rho u\over2\sqrt{(R-1)\kappa}}+P+\ell_i.
\tag{8.2}
\]

The induced and direct upper endpoints are both approximately
`-1849356.21991019`. The other two are more negative. Each is below
`-1000002`, so their sum is less than exp(-1000000). The logarithmic prefactor
grows by at most 5 log r; all rate conditions persist at every larger a.

### 8.3 Reference, endpoints, and every tail energy

Both families check (5.3), their full finite signed-moment conditions, strict
endpoint mass increase, and the two tail conditions

\[
 {1\over40}\sqrt{aT}>\log60000000+6\log(3000002(a+T)),
\]

\[
 8.85\sqrt{aT}>\log640000000+\log(T+1)
                  +11\log(3000002(a+T)).
\tag{8.3}
\]

The first tail difference increases in L for a>240. The second has derivative
at least `[(8.85/2)sqrt(aL)-12]/L>0`. Thus these endpoint tests cover **every**
L>=T and every physical spin, not a finite sampling of energies.

For scaling in a, the reference logarithmic growth coefficients are 2 and 3.
The initial positivity coefficient is 7 for the high-degree family, but only
4 for the fixed first-degree family. The two tail coefficients are 6 and 12.
Every respective positive linear coefficient is checked at a0 against these
growth coefficients. The extra first-degree variation reserve grows with a
against an a-independent right side. All band and endpoint domains improve
with a.

The reference half-budget, initial budget below 1/8, and tail sum 9/128 close
an invariant with total strictly below one. A common initial cutoff preserves
all other initial cells. Later cutoffs need protect only existing cell
endpoints, not the upper support of an earlier continuous anchor. Anchor
endpoints carry no atoms. This is why the wide initial anchor does not require
all later tail cutoffs to be equally large.

## 9. Discrete limit and what has not been computed

Under the named construction premises, every initial update and tail update
has the exact prescribed low-band output, zero threshold change, and unchanged
vacuum. The one-node initial replacement has integer multiplicity by (6.2),
and tail quadrature gives positive integer weights. Local stabilization and
least-front exhaustion are unchanged in form.

All complete exterior corrections have the stated summable relative budget.
The polynomial `(e+2)^2` is harmless under every positive thermal weight, and
H still grows only exponentially in sqrt(e). Complete modular corrections,
including direct anchor outputs, converge in thermal total variation and on
compact subsets of the upper half-plane. The retained theta atoms still give

\[
 a+b\le\Delta_1\le a+b+\sqrt{2b}+\tfrac12,
 \qquad {\Delta_1\over c}\longrightarrow{1+\kappa\over12}.
\]

For the explicit larger value the slope is `(1+0.00065)/12=0.0833875`.
This concerns genus-one spectral data, not OPE or higher-genus consistency.

The new first-stage node formula is exact but its actual masses, ceilings,
endpoints, and first moments have not been evaluated. Tail nodes and exact
level collisions have not been computed. No all-m algorithm for these new
parameters is asserted. No adopted instance or repository file is changed.

## 10. Reproduction and assessment boundaries

Run from this directory, using Python's standard library only:

```sh
PYTHONDONTWRITEBYTECODE=1 python verify_round7.py --verify --replay-prior
PYTHONDONTWRITEBYTECODE=1 python verify_round7.py --precision 256 --output verification_256.json --verify
```

Without --verify a certificate is regenerated. Exact Fractions, dyadic
integer-square-root intervals, reduced atanh logarithm series with a positive
remainder, and Machin pi intervals determine every comparison. Decimal fields
are displays only. The two root enclosures use exact signs of monotone
functions; no floating root finder supplies a certificate.

The round has 189 passed numerical comparisons, repeated at higher precision.
All 28 inherited package files are unchanged after replay. A hash manifest
binds this proof, both certificates, scripts, and dependency copies.

The narrow tested claim is that all numerical inequalities used in these
new analytic arguments and their finite examples hold. The argument from
polynomial reconstruction to inverse coercivity, the nearer anchor, and the
fixed-degree signed-barycenter construction remain mathematical claims open
to independent scrutiny. Passing a certificate is not such independent
scrutiny and is not a proof of the primitive modular/Gram inputs.

Finally, this round does not obtain a threshold-functional half-inverse bound
merely from Schur positivity. One full low inverse is still paid in (4.7).
The actual gains are better quantified propagation, a nearer wide anchor, and
a delayed-cutoff estimate that makes high-degree matching unnecessary for the
finite initial stage. Nothing here proves that larger kappa is impossible.
