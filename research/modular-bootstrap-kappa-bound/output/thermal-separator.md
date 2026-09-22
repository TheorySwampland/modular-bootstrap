# A computable finite thermal separator

Date: 2026-09-23. At a fixed scale and finite reserve cap, the completeness obstruction can be made constructive. The procedure below gives a finite adjacent-window combination whose actual source pairing exceeds the largest possible shell pairing at that reserve cap. It supplies a computable, potentially enormous upper bound on the required window order. The proof uses uniform approximation with explicit errors, not weak-star compactness.

For the benchmark actual vacuum deletion at every \(a\ge100\), all input bounds can be supplied explicitly, including a positive source test. No source quadrature is required to establish the separator's existence or the order bound. The resulting coefficients and order have not been numerically enumerated, and the bounds are not intended to be practical.

## Input and conclusion

Fix

\[
0<b<B<C\le T<\infty.
\]

Let \(m_{\rm src}\) be a finite signed radial measure on \([0,b]\), and let the allowed physical shell S have energies in \([B,T]\). Write \(H_a\) for its nonnegative reserve and \(d\omega\) for the sum of its physical row measures. Supply finite bounds

\[
\|m_{\rm src}\|_{\rm TV}\le S_*,\qquad
\int_S H_a\,d\omega\le R_*,\qquad K\ge0.
\]

The reserve cap \(\|r/H_a\|_\infty\le K\) means \(|r|\le KH_a\) almost everywhere, including \(r=0\) wherever \(H_a=0\). The benchmark reserve is strictly positive. Also supply a real Lipschitz function \(\phi\) on \([0,T]\) and positive constants satisfying

\[
\phi(0)=0,\quad \phi|_{[B,T]}=0,\quad
\int\phi\,dm_{\rm src}\ge\eta>0,
\quad \|\phi\|_\infty\le M_\phi,\quad
\operatorname{Lip}(\phi)\le L_\phi.
\tag{1}
\]

The benchmark section gives all these quantities without an unevaluated source integral. For a general source, a certified positive test integral and a total-variation bound are genuine input requirements; an abstract Borel measure alone is not an algorithmic representation. The algorithmic conclusion assumes computable scalar input data with certified bounds and an evaluable \(\phi\), whose values can be approximated to any prescribed certified accuracy. For abstract noncomputable data, the same formulas prove mathematical existence of a finite separator but do not constitute an algorithm for producing its coefficients.

Use the compact seeds, value-one windows and adjacent windows of [thermal completeness](thermal-completeness.md):

\[
\lambda=4\pi C,\quad
f_\nu(E)=\mathbf1_{[0,C]}(E)(1-E/C)^{\nu/2}
I_\nu(\lambda\sqrt{1-E/C}),
\]
\[
d_\nu=I_\nu(\lambda)-I_{\nu+1}(\lambda)>0,\quad
w_\nu=(f_\nu-Hf_\nu)/d_\nu,\quad v_\nu=w_\nu-w_{\nu+1}.
\tag{2}
\]

The Hankel transform here is \((Hg)(E)=2\pi\int_0^\infty J_0(4\pi\sqrt{eE})g(e)\,de\). It acts on ordinary Lebesgue densities and is distinct from the reserve \(H_a\).

The construction produces an integer D and real computable coefficients such that

\[
\mathcal W(E)=\sum_{\nu=32}^{32+D}c_\nu w_\nu(E)
=\sum_{\nu=32}^{31+D}a_\nu v_\nu(E),\qquad
\sum_\nu c_\nu=0,
\]
\[
\boxed{
\int\mathcal W\,dm_{\rm src}
-K\int_S H_a|\mathcal W|\,d\omega\ge\eta/2>0.
}
\tag{3}
\]

Thus no output with cost at most K can make all these adjacent pairings zero. Nor can it give a common value \(-s\) to the value-one windows through order \(32+D\), for any real s: the common-value term is annihilated exactly by \(\sum c_\nu=0\). This handles the origin term without assuming s is known or bounded.

Put

\[
M=S_*+KR_*>0,\qquad \epsilon=\frac{\eta}{8M}.
\tag{4}
\]

There will be four uniform approximation errors of at most \(\epsilon\) on the source and shell. Their sum loses at most \(4\epsilon M=\eta/2\) in (3).

## Polynomial target

Choose an integer

\[
d\ge1,\qquad \frac{L_\phi T}{2\sqrt d}\le\epsilon,
\]

and form the degree-d Bernstein polynomial on \([0,T]\),

\[
P(E)=\sum_{j=0}^d\phi(jT/d)\binom dj(E/T)^j(1-E/T)^{d-j}
=\sum_{k=1}^d p_kE^k.
\tag{5}
\]

The constant term is exactly zero because \(\phi(0)=0\). The binomial variance and the Lipschitz bound give

\[
\|P-\phi\|_{\infty,[0,T]}
\le L_\phi T\sup_{0\le x\le1}\sqrt{x(1-x)/d}
\le\epsilon.
\]

Forward differences of the Bernstein data also give the explicit coefficient bound

\[
|p_k|\le\bar p_k:=M_\phi\binom dk(2/T)^k
\quad(1\le k\le d).
\tag{6}
\]

Since its source pairing is at least \(\eta-\epsilon S_*>0\), P is not zero.

## Kernel interpolation inside the gap

Choose the fixed subinterval

\[
g_0=b+(B-b)/3,\quad g_1=b+2(B-b)/3,
\quad \ell=g_1-g_0=(B-b)/3,
\quad X=4\pi^2Tg_1.
\]

For an integer \(N\ge d\), use equally spaced nodes \(e_i=g_0+i\ell/N\), \(0\le i\le N\), and their degree-N Lagrange polynomials \(\ell_i(z)\). Define

\[
A_i=\sum_{k=1}^d\frac{p_k k!}{(-4\pi^2)^k}\ell_i^{(k)}(0).
\tag{7}
\]

Although zero is outside the interpolation interval, these are finite polynomial derivatives and are well defined. For

\[
\mathsf K(z,E)=J_0(4\pi\sqrt{zE})
=\sum_{k\ge0}\frac{(-4\pi^2zE)^k}{(k!)^2},
\]

one has \(\partial_z^k\mathsf K(0,E)=(-4\pi^2E)^k/k!\). The interpolation formula reproduces its degree-N Taylor polynomial exactly, and differentiation removes its constant. Hence

\[
\sum_i A_i=0,\qquad
\sum_i A_i\sum_{k=0}^N\frac{(-4\pi^2 e_iE)^k}{(k!)^2}=P(E).
\tag{8}
\]

The uniform-node denominators obey

\[
\left|\prod_{j\ne i}(e_i-e_j)\right|
=(\ell/N)^N i!(N-i)!.
\]

Bounding the degree-k numerator coefficient by \(\binom Nk g_1^{N-k}\) gives

\[
\sum_i|A_i|\le\bar A_N:=
\frac{(N/\ell)^N2^N}{N!}
\sum_{k=1}^d
\frac{\bar p_k(k!)^2}{(4\pi^2)^k}\binom Nk g_1^{N-k}.
\tag{9}
\]

Select any \(N\ge d\) for which the two explicit tests hold:

\[
\boxed{
\frac{X}{(N+2)^2}\le\frac12,\qquad
\frac{2\bar A_N X^{N+1}}{((N+1)!)^2}\le\epsilon.
}
\tag{10}
\]

These tests always terminate under increasing N. Indeed \(N!\ge(N/e)^N\) and \(\binom Nk\le N^k/k!\) imply, for fixed d,

\[
\bar A_N\le D_P(6g_1/\ell)^N N^d,
\qquad D_P=\sum_{k=1}^d\frac{\bar p_k k!}{(4\pi^2g_1)^k},
\tag{11}
\]

where \(e<3\) was used. This grows at most exponentially times a fixed polynomial, whereas the factorial denominator in (10) dominates it. No compactness argument is needed for termination.

The first test bounds the Bessel tail by twice its first term. Therefore (8)–(10) imply

\[
\left\|\sum_iA_i\mathsf K(e_i,\cdot)-P\right\|_{\infty,[0,T]}
\le\bar A_N\sum_{k>N}\frac{X^k}{(k!)^2}
\le\epsilon.
\tag{12}
\]

## Continuous gap seed

Define

\[
L_K=2\pi\sqrt{2T/g_0},\qquad
0<h\le\min\left\{\frac\ell2,\frac{g_0}2,
\frac{\epsilon}{\bar A_N L_K}\right\}.
\]

For each node let \(\beta_i(e)=h^{-1}(1-|e-e_i|/h)_+\), a unit-mass triangular bump. Its support lies strictly inside \((b,B)\). Set

\[
F(e)=-\frac1{2\pi}\sum_i A_i\beta_i(e).
\tag{13}
\]

Then F is a continuous Lipschitz seed supported in the gap, with \(\int F=0\) exactly. In particular \((I-H)F(0)=0\). On the bump supports and \(0\le E\le T\),

\[
|\partial_e\mathsf K(e,E)|
=2\pi\sqrt{E/e}\,|J_1(4\pi\sqrt{eE})|
\le L_K.
\]

The bound uses \(|J_1|\le1\), and also covers E = 0 by continuity. On the source and shell F itself is zero. Thus the sign and factor in (13) give

\[
(I-H)F(E)=\sum_iA_i\int\beta_i(e)\mathsf K(e,E)\,de
\quad(E\in[0,b]\cup[B,T]),
\]
\[
\left|(I-H)F(E)-\sum_iA_i\mathsf K(e_i,E)\right|
\le\bar A_N L_Kh\le\epsilon.
\tag{14}
\]

The absence of the seed term on both relevant regions is essential. A uniform approximation to \(HF\) alone would not justify dropping F on an overlapping support. We will use the explicit bounds

\[
M_F=\frac{\bar A_N}{2\pi h}\ge\|F\|_\infty,
\qquad L_F=\frac{\bar A_N}{2\pi h^2}\ge\operatorname{Lip}(F).
\tag{15}
\]

## Finite seed expansion and order bound

Put

\[
t=\lambda^2/4=(2\pi C)^2,\qquad x_*=1-B/C>0,
\quad G(x)=F(C(1-x)),\quad \mathsf Jg(x)=\int_0^xg(y)\,dy.
\]

Let \(g=e^{-t\mathsf J}G\). Since G vanishes on \([0,x_*]\), so does g. The Volterra exponential and its termwise derivative give

\[
\|g\|_\infty\le e^tM_F,
\qquad \operatorname{Lip}(g)\le CL_F+(e^t-1)M_F.
\]

Consequently the continuous function \(z(x)=g(x)/x^{32}\), extended by zero on \([0,x_*]\), has the explicit Lipschitz bound

\[
L_z=x_*^{-32}\bigl[CL_F+(e^t-1)M_F\bigr]
+32x_*^{-33}e^tM_F.
\tag{16}
\]

The derivative series is absolutely norm-convergent: \((\mathsf J^kG)'=\mathsf J^{k-1}G\) for \(k\ge1\), while G is Lipschitz. This justifies the bound without differentiating an uncontrolled approximation.

A uniform bound for the fixed window on the entire nonnegative line is

\[
\overline W_{32}:=\frac{I_{32}(\lambda)+I_{33}(\lambda)}{d_{32}}
\ge\|w_{32}\|_\infty.
\]

Indeed \(0\le f_{32}\le I_{32}(\lambda)\), and \(|Hf_{32}|\le2\pi\int f_{32}=I_{33}(\lambda)\). Define

\[
\delta_F=\frac{\epsilon}{(1+2\pi C)(1+\overline W_{32})}.
\]

Choose any integer

\[
\boxed{D\ge1,\qquad D\ge\left(\frac{e^tL_z}{\delta_F}\right)^2.}
\tag{17}
\]

At each of the finitely many points \(j/D\), approximate z to absolute accuracy \(\delta_F/(2e^t)\), taking its value at zero to be exactly zero. Let \(\widetilde B_Dz\) be the Bernstein polynomial formed from these approximations. The usual Bernstein error and positivity of its basis give

\[
\|\widetilde B_Dz-z\|_\infty
\le\frac{L_z}{2\sqrt D}+\frac{\delta_F}{2e^t}
\le\frac{\delta_F}{e^t}.
\]

Write

\[
x^{32}\widetilde B_Dz(x)=\sum_{\nu=32}^{32+D}r_\nu x^\nu,
\qquad
F_D(E)=\sum_{\nu=32}^{32+D}
r_\nu\nu!(2/\lambda)^\nu f_\nu(E).
\tag{18}
\]

The exact Volterra seed identity \(f_\nu(C(1-x))=(\lambda/2)^\nu e^{t\mathsf J}(x^\nu/\nu!)\) then proves \(\|F_D-F\|_{\infty,[0,C]}\le\delta_F\). Both seeds are zero outside \([0,C]\), so

\[
\|(I-H)(F_D-F)\|_{\infty,[0,T]}
\le(1+2\pi C)\delta_F.
\tag{19}
\]

All required samples are computable. For example the defining series for \(e^{-t\mathsf J}G\) has tail at most \(M_F\sum_{k>q}t^k/k!\); a geometric majorant applies once \(q+2>2t\). Each finite Volterra integral of the piecewise linear G is an elementary finite integral. On \(x>x_*\), division by \(x^{32}\) is uniformly bounded; on \(x\le x_*\), the sample is exactly zero. This supplies certified finite approximations used in (18), even though the resulting calculation can be extremely large.

## Exact removal of the common value

Let

\[
W_D=(I-H)F_D,
\qquad \mathcal W=W_D-W_D(0)w_{32}.
\tag{20}
\]

Because \((I-H)F(0)=0\), (19) implies

\[
\|\mathcal W-(I-H)F\|_{\infty,[0,T]}
\le(1+2\pi C)(1+\overline W_{32})\delta_F=\epsilon.
\tag{21}
\]

This subtraction is exact. In the value-one basis, put \(b_\nu=r_\nu\nu!(2/\lambda)^\nu d_\nu\), so \(W_D=\sum b_\nu w_\nu\) and \(W_D(0)=\sum b_\nu\). Therefore

\[
c_\nu=b_\nu-\mathbf1_{\nu=32}\sum_\mu b_\mu,
\qquad a_\nu=\sum_{\mu=32}^{\nu}c_\mu
\quad(32\le\nu\le31+D)
\tag{22}
\]

give exactly the two expansions in (3). There is no unbounded or unspecified threshold correction left over.

Combining (5), (12), (14) and (21) gives

\[
\|\mathcal W-\phi\|_{\infty,[0,b]\cup[B,T]}\le4\epsilon.
\]

Using (1) and (4) proves (3). The maximum value-one order is explicitly at most \(32+D\), and the maximum adjacent order is at most \(31+D\), where d, N, h and D are selected by the finite formulas (5), (10), (13) and (17). Increasing N until certified strict versions of (10) hold terminates by (11); choosing integer upper bounds in (5) and (17) is direct. Thus the order bound is computable rather than an appeal to an unspecified finite subcover.

## Explicit actual-source input

For the benchmark set

\[
a\ge100,\quad b=a/10,\quad B=a/5,\quad C=a/4,\quad T=2C=a/2.
\]

Take S to be any measurable part of the physical protected shell \(\Omega_C\setminus\Omega_B\). The full-shell choice gives a separator against every allowed shell density at the cap, including ones satisfying additional ordinary or rank equations.

Let \(\chi_b\) be the height-one triangular tent on \([b-1,b]\), zero elsewhere, with its peak at \(b-1/2\). Set \(\phi=-\chi_b\). Then \(M_\phi=1\), \(L_\phi=2\), \(\phi(0)=0\), \(\phi|_{[B,T]}=0\), and \(\int\chi_b\,dE=1/2\).

The actual radial deletion is

\[
dm_{\rm src}(E)=-\sum_J\mathbf1_{|J|\le E\le b}
q^{\rm vac}_{a,J}(E)\,d\omega_J(E).
\]

The denominator-one source is nonnegative in every row. Its scalar factor obeys

\[
q^{(1)}_{a,0}(E)>\tfrac14e^{3a}\qquad(b-1\le E\le b)
\]

by the finite proof in [weighted optimizer](weighted-optimizer.md), equation (10). The full signed remainder is bounded by \(512aE e^{2\pi\sqrt{aE}}\), with the scalar continuation at zero handled as in [Riesz residual](riesz-residual.md). The cumulative physical measure bound is \(\int_0^b E\,d\mu\le3b^2\). Consequently

\[
\int\phi\,dm_{\rm src}
\ge\frac{e^{3a}}{8b}-1536ab^2e^{21a/10}
\ge\boxed{\eta:=\frac{e^{3a}}{16b}>0.}
\tag{23}
\]

The first scalar term uses \(1/E\ge1/b\) on the tent; all other leading rows only improve the lower bound. The exponent bound \(2\pi/\sqrt{10}<21/10\) follows from \(\pi<22/7\) and \(1/\sqrt{10}<1/3\). For the last inequality, it suffices that

\[
e^{9a/10}\ge24576ab^3=\frac{3072}{125}a^4.
\]

The ratio \(e^{9a/10}/a^4\) increases for \(a\ge100\), and at 100 the inequality follows from \(e^{90}>2^{90}>2457600000\). Thus (23) is a finite input certificate for every displayed a, not a large-a source-sign assumption or a pointwise sign assertion for the full vacuum.

The actual-source bound \(|q^{\rm vac}_{a,J}(E)|\le1100aE e^{4\pi\sqrt{aE}}\) gives

\[
\boxed{S_*=3300ab^2e^{4\pi\sqrt{ab}}.}
\]

On the protected shell, \(H_a\le\epsilon_0a^{-10}e^{2\pi a}\) and its reference mass is at most \(15a/4\), as proved in [weighted angular energy](weighted-angular-energy.md), equation (22). Hence one may take

\[
\boxed{R_*=\frac{15\epsilon_0}{4}a^{-9}e^{2\pi a},
\qquad \epsilon_0=(2^{20}66^6)^{-1}.}
\tag{24}
\]

Equations (23)–(24) and the tent function specify all source and reserve inputs in (1)–(4). The resulting order and coefficients depend only on a, the requested finite cap K, and the displayed elementary/Bessel constants. They do not require approximating the actual arithmetic source itself.

## Computational meaning and scope

All formulas use finitely many computable real quantities, a terminating integer search, and explicitly controlled convergent series. For computable input parameters, they therefore specify a finite certificate. A displayed rational coefficient list could be obtained by interval evaluation and rounding: after rounding, enforce the sum-zero condition by adjusting the first value-one coefficient, and bound the resulting error using the finite sum of window suprema. The strict margin \(\eta/2\) guarantees sufficient finite precision exists without changing the order bound. No such large list has been generated here.

The construction is very conservative. In particular the Volterra factor \(e^{(2\pi C)^2}\), division by \(x^{32}\), and multiple polynomial approximations can make D enormous. The result gives an explicit finite exclusion of a prescribed reserve cap at each fixed scale, not a sharp growth law for the affordable number of moments. It yields no useful claim about the existing sublinear families or about a necessary linear matching slope.

As in thermal completeness, these are equations for a compact ordinary input measure. A full modular completion may have a noncompact exterior contribution. The finite separator does not exclude that completion, establish spectral infeasibility, or provide an exponential inverse-energy lower bound without additional control of the resulting window combination's energy.

## Review

Two independent reviewers read equations (1)–(24) and all input and scope statements in full. Both passed the complete written construction without mathematical corrections. The root reviewer performed a separate full read and also passed it. The reviews checked the gap-node interpolation coefficients and derivative factorials, coefficient growth and terminating tail test, smoothing sign and normalization, Volterra inverse and division by \(x^{32}\), finite seed approximation including \(E>C\), exact origin subtraction, adjacent indexing, four-error budget, and actual all-spin source and reserve bounds.

The algorithmic premise was clarified to require computable input data and an evaluable test function; the general nonnegative reserve cap was explicitly interpreted as \(|r|\le KH_a\). Exact Fraction arithmetic verified the benchmark tent constant, its comparison with \(2^{90}\), the source exponent bound, and the shell mass factor. Equation numbering, local links, control characters and trailing whitespace were checked.

Canonical promotion changed only local links and this review record. No large coefficient list, source quadrature, parameter scan or inverse-energy computation was performed. The explicit order bound remains a conservative fixed-scale certificate, with no inferred useful growth threshold.
