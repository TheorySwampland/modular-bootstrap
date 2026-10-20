# Complete real-resolvent obstruction

The finite exceptional-pole correction (61) of [rational-energy.md](rational-energy.md) also fails the complete small-energy criterion. The entire window has a genus-zero product. After the exact rational projection, its logarithmic derivative is an absolutely convergent sum over the remaining real zeros, with no entire remainder. Every sufficiently distant summand has the same positive sign; its rate strictly exceeds that of the bounded signed part of the spectrum.

For the precise corrected, full-source compensator \(\widehat w\) defined there,

$$
\boxed{
\liminf_{a\to\infty}\frac1a
\log\sqrt{\mathcal J_{\beta a}(\widehat w)}
\ge R_\infty
=8.15605023122\ldots
>4\pi\sqrt\beta
=7.53982236861\ldots .
}
\tag{1}
$$

The normalized derivative-window pairing has the exact rate \(R_\infty\). Equation (1) is a lower bound for the complete actual objective, including its nonnegative threshold-anchor term; it is not an upper estimate for that objective. It excludes this particular small-energy construction and does not improve the established bound on \(\gamma_{\mathbb Z}\).

The [entry](../ENTRY.md) was read in full. The new companion [real-zero.md](real-zero.md) proves the global real-zero theorem, canonical product, and complete resolvent estimate. This note supplies the full-source and actual-energy conclusion, and then constructs an admissible nonprefix successor. A bounded root-density LP is recorded separately as a diagnostic, without promoting it to a continuum certificate.

## Fixed construction

Retain

$$
\kappa=\frac3{20},\quad \beta=\frac9{25},\quad
s=\frac{23}{100},\quad z=\frac7{25},\quad
c=\frac{51}{200},\quad d=\frac1{40},\quad
\mu=\frac{23}{100},
\tag{2}
$$

and define

$$
\xi(x)=\frac{x-c}{d},\qquad
p_0=\frac{\beta-c}{d}=\frac{21}{5},\qquad
C_0=\frac1{16\beta d}=\frac{125}{18},\qquad
M=\lfloor\mu a\rfloor .
\tag{3}
$$

Let \(E_n(B)>B\) denote the ordered real zeros of the entire continuation \(\widetilde v_B\), and let \(p_{n,a}=\xi(E_n(\beta a)/a)\). The original prefix denominator is

$$
D_a(\xi)=\prod_{n=1}^M(p_{n,a}-\xi).
\tag{4}
$$

The monic, even-degree polynomial \(L_a\), of degree \(k_a\le68\), contains the two fixed-energy origin zeros and every nonreal zero, with multiplicity. Put

$$
\widehat D_a=D_aL_a,\qquad N=M+k_a .
\tag{5}
$$

The full physical source and its fixed cutoff are

$$
\sigma=\mu^{\mathrm{MWK}}_{0<E\le\kappa a}
-\delta_{(\kappa a,0)},\qquad
\sigma_>=\mathbf1_{E>2}\sigma,\qquad
\sigma_\le=\mathbf1_{E\le2}\sigma .
\tag{6}
$$

With \(q_{\beta,J}=-(R\mathbf1_{\Omega_{\beta a}}V_{\beta a})_J\), the already constructed correction is

$$
\widehat w_J(E)=
\frac{\sqrt{E^2-J^2}}{ad}
\frac{\widehat D_a(\xi(E/a))}{q_{\beta,J}(E)}
\int_{y>2}
K_N(\xi(E/a),\xi(y/a))
\frac{q_{\beta,J}(y)}{\widehat D_a(\xi(y/a))}
\,d\sigma_J(y).
\tag{7}
$$

It is supported on \(sa<E<za\) and on the source rows. The full signed initialization is \(\widehat\nu=-\sigma+\widehat w\,d\omega\), including the uncompensated small source. The established amplitude bound is

$$
|\widehat w|\le\operatorname{poly}(a)e^{-.0403a}H_a,
\tag{8}
$$

and hence \(|\widehat w|\le H_a/4\) for all sufficiently large \(a\). All denominators in (7) are nonzero on the integration domain.

## Exact infinite resolvent

The companion theorem gives, uniformly over the entire real spectrum,

$$
\begin{aligned}
p_{n,a}
&=p_0+C_0(n/a)^2+O((n+1)/a^2),\\
E_n'(B)
&=1-\frac{E_n(B)-B}{B}+O(B^{-1}),\\
|r_{n,a}|&\le C(1+p_{n,a}),\qquad
r_{n,a}:=-E_n'(\beta a)/d,\\
r_{n,a}&>1/d\quad\text{if }p_{n,a}>33,\\
\sum_{n\ge1}(1+p_{n,a})^{-1}&\le Ca .
\end{aligned}
\tag{9}
$$

The threshold \(p=33\) is exactly \(E=3B\). All real zeros above \(B\) are simple. The only real zeros below \(B\) are \(0\) and the two origin zeros already included in \(L_a\).

For fixed \(B\), the entire window has order at most \(1/2\). Its complete factorization is

$$
\widetilde v_B(E)
=C(B)E H_B(E)
\prod_{n\ge1}\left(1-\frac E{E_n(B)}\right),
\tag{10}
$$

where \(H_B\) is the physical-coordinate version of \(L_a\). The product and its parameter derivative converge normally on compact sets away from the zeros. Consequently, if

$$
\ell_a(\xi)=
\left.\partial_\gamma
\log\widetilde v_{\gamma a}(a(c+d\xi))
\right|_{\gamma=\beta},
\qquad
\widehat{\mathscr L}_aF
=F-\frac{\Pi_N(\widehat D_aF)}{\widehat D_a},
\tag{11}
$$

the exact projection residual is

$$
\boxed{
\widehat{\mathscr L}_a\ell_a(\xi)
=\sum_{n>M}r_{n,a}
\frac{\widehat D_a(p_{n,a})}{\widehat D_a(\xi)}
\left[F_{p_{n,a}}(\xi)-\Pi_NF_{p_{n,a}}(\xi)\right],
\qquad F_p(\xi)=\frac1{\xi-p}.
}
\tag{12}
$$

The constants that regularize the differentiated infinite product, the complete rational derivative of \(H_B\), and the first \(M\) real poles are all annihilated by the projection. Thus (12) contains no unestimated entire function or finite exceptional-pole term.

For \(\xi=-\cosh g\) on the retained source, the exact Christoffel-Darboux formula is

$$
F_p(\xi)-\Pi_NF_p(\xi)
=(-1)^N\frac{N+1}{p+\cosh g}
\left[P_{N+1}(\cosh g)Q_N(p)
+P_N(\cosh g)Q_{N+1}(p)\right].
\tag{13}
$$

Every factor in brackets is positive. Since \(k_a\) is even, the sign \((-1)^N\) cancels the sign \((-1)^M\) of \(D_a(p)\) at every unremoved pole. The remaining rational response has positive sign independently of \(n\); its coefficient can only change sign through \(r_{n,a}\).

Write \(\varphi(p)=p+\sqrt{p^2-1}\). The companion proof establishes

$$
\left|F_p(-\cosh g)-\Pi_NF_p(-\cosh g)\right|
\le C\sqrt{N+1}\,
\frac{e^{Ng}}{(1+p)^2\varphi(p)^N}
\tag{14}
$$

uniformly over unbounded \(p\ge p_0\), together with

$$
\frac{|D_a(p)|}{\varphi(p)^M}\le2^{-M}
\qquad(p>p_{M,a}).
\tag{15}
$$

All zeros of \(L_a\) have bounded target modulus and are separated from the source except for the two origin factors, whose inverse costs are polynomial after the cutoff. Equations (9), (14), and (15) therefore prove the absolute uniform bound

$$
\sum_{n>M}\left|
r_{n,a}\frac{\widehat D_a(p_{n,a})}{\widehat D_a(\xi)}
\left[F_{p_{n,a}}-\Pi_NF_{p_{n,a}}\right](\xi)
\right|
\le\operatorname{poly}(a)
\frac{2^{-M}e^{Mg}}{D_a(\xi)} .
\tag{16}
$$

The summable tail left after these estimates is \((1+p_{n,a})^{-1}\). This is a bound on the complete spectrum, not a fixed-pole asymptotic.

## Sign of the whole sum

Define

$$
\begin{aligned}
V(\xi)&=\int_0^\mu\log(p_0+C_0u^2-\xi)\,du,\\
W(p)&=\int_0^\mu\log(p-p_0-C_0u^2)\,du,\\
\mathcal A(p)&=W(p)-\mu\operatorname{arcosh}p .
\end{aligned}
\tag{17}
$$

For \(p>p_0+C_0\mu^2\),

$$
\mathcal A'(p)>0,\qquad
\lim_{p\to\infty}\mathcal A(p)=-\mu\log2 .
\tag{18}
$$

The entire bounded signed portion \(p_{M,a}<p\le33\) in (12) has upper rate

$$
-V(\xi)+\mu g+\mathcal A(33).
\tag{19}
$$

For any fixed \(p_*>33\), there is a real zero \(p_{n(a),a}=p_*+O(a^{-1})\). Its residue is positive, and its term in (12) has a uniform lower rate

$$
-V(\xi)+\mu g+\mathcal A(p_*).
\tag{20}
$$

All other terms with \(p>33\) are positive. Since \(\mathcal A(p_*)>\mathcal A(33)\), this one far term dominates the entire bounded signed contribution, uniformly throughout \(2<E\le\kappa a\). Therefore

$$
\widehat{\mathscr L}_a\ell_a(\xi(E/a))>0
\qquad(2<E\le\kappa a)
\tag{21}
$$

for all sufficiently large \(a\). Taking first \(a\to\infty\), and then allowing the fixed test location \(p_*\) to increase, gives

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log\widehat{\mathscr L}_a\ell_a(\xi(x))
=-V(\xi(x))+\mu g(x)-\mu\log2,
\quad
g(x)=\operatorname{arcosh}\frac{c-x}{d}.
}
\tag{22}
$$

The convergence needed for a source lower bound is uniform on a compact neighborhood of \(x=\kappa\); (16) supplies a uniform upper envelope down to \(E=2\).

## Full physical source

Put

$$
\begin{aligned}
f_\beta(x)&=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),\\
\Phi(x)&=4\pi\sqrt x+f_\beta(x),\\
\mathcal F(x)&=\Phi(x)-V(\xi(x))+\mu g(x),\\
\widehat{\mathcal T}_a
&=\sum_J\int_{E>2}
v_{\beta a}(E)
\widehat{\mathscr L}_a\ell_a(\xi(E/a))
\,d\sigma_J(E).
\end{aligned}
\tag{23}
$$

The window is positive throughout \(2<E<B\), by the real-zero classification. Equation (21) therefore gives a positive weight on every retained source row.

The denominator-one MWK density is positive. Its all-spin entropy obeys
\(A_j(x)\le A_0(x)=4\pi\sqrt x\), with equality for the scalar row. Moreover,

$$
\mathcal F'(x)>0\qquad(0<x\le\kappa):
\quad
\Phi'(x)>\frac{7\pi}{3},\quad
-\frac{d}{dx}V(\xi(x))>0,\quad
\mu|g'(x)|<2.3 .
\tag{24}
$$

The upper source rate from (16) is therefore maximized at \(x=\kappa\). A scalar-row physical interval immediately below \(E=\kappa a\), using (20), gives the matching lower rate. Thus the positive denominator-one source contribution has exact rate

$$
S_\infty=\mathcal F(\kappa)-\mu\log2 .
\tag{25}
$$

The full MWK remainder has the same upper phase with \(4\pi\sqrt x\) replaced by \(2\pi\sqrt x\). This phase is strictly below \(\mathcal F(\kappa)\): for \(x>0\) it loses \(2\pi\sqrt x\), while at \(x=0\) strict monotonicity in (24) supplies the gap. Compactness gives a uniform strict deficit. The unit atom has no source entropy factor and also has a strict deficit. The ordinary spin-edge singularities add only polynomial factors.

Consequently the full signed source, including every spin, the MWK remainder, and the unit atom, satisfies

$$
\boxed{
\widehat{\mathcal T}_a>0\quad\text{eventually},\qquad
\lim_{a\to\infty}\frac1a\log|\widehat{\mathcal T}_a|
=S_\infty .
}
\tag{26}
$$

No positivity assumption about the full signed MWK measure is used: only its denominator-one leading term is positive, and every remaining contribution has a strict exponential deficit.

## Actual inverse and anchor

Hold the compression \(\Omega_{\beta a}\) fixed and let

$$
\dot G=
\left.\partial_\gamma
\bigl[\mathbf1_{\Omega_{\beta a}}V_{\gamma a}\bigr]
\right|_{\gamma=\beta},
\qquad
h=\mathbf1_{\Omega_{\beta a}}R\widehat\nu .
\tag{27}
$$

The genuine-window identity gives
\(Q(\dot G)\le\operatorname{poly}(a)e^{-8\pi\beta a}\). The established actual-to-raw replacement argument for (7) gives

$$
e^{4\pi\beta a}\langle\dot G,h\rangle
=e^{4\pi\beta a}\widehat{\mathcal T}_a
+O\!\left(\operatorname{poly}(a)e^{L_{\rm rat}a}\right)
+O\!\left(\operatorname{poly}(a)e^{q\beta a+o(a)}\right),
\tag{28}
$$

where

$$
L_{\rm rat}=6.56738689648\ldots<6.568,\qquad
q=4\pi+10^{-6},\qquad q\beta<4.524 .
\tag{29}
$$

The first error includes the replacement of both actual window ratios on the large source and target. The finite factor ratios in \(L_a\) cost only polynomials. The last error is the actual inverse norm of the fixed small source \(\sigma_\le\), paired with \(\dot G\) by energy Cauchy–Schwarz. The same fixed shaped anchor and column constant \(q\) are chosen before taking \(a\to\infty\).

The main normalized rate is

$$
\boxed{
R_\infty=4\pi\beta+\Phi(\kappa)
-V(-p_0)+\mu\operatorname{arcosh}p_0-\mu\log2
=8.15605023122\ldots .
}
\tag{30}
$$

A coarse strict comparison does not depend on the displayed decimals: the old column rate exceeds \(8.32\), \(\operatorname{arcosh}p_0>2.11\), \(\log2<.7\), and
\(V(-p_0)\le\mu\log(2p_0+C_0\mu^2)<.23(2.18)\). Therefore

$$
R_\infty>8.32+.23(2.11-.7-2.18)=8.1429
>7.54>4\pi\sqrt\beta .
\tag{31}
$$

Equations (26)–(29) prove the exact actual-pairing rate \(R_\infty\). Finally,

$$
\begin{aligned}
\|P_{\beta a}^{-1/2}h\|
&\ge\operatorname{poly}(a)^{-1}
e^{4\pi\beta a}|\langle\dot G,h\rangle|,\\
\mathcal J_{\beta a}(\widehat w)
&=\|P_{\beta a}^{-1/2}h\|^2
+Q(\theta)|6-z_{\widehat\nu}|^2
\ge\|P_{\beta a}^{-1/2}h\|^2 .
\end{aligned}
\tag{32}
$$

This proves (1) for the complete objective.

## Admissible nonprefix successor

The preceding proof explains why capturing a consecutive initial block cannot remove the far real response. It also gives an exact design variable: choose a different subset of real zeros in the rational denominator.

Here is a concrete nonprefix construction that retains a certified box margin. In addition to the first \(\lfloor .23a\rfloor\) real zeros, capture every zero with index

$$
\lceil a\rceil\le n\le\lfloor1.01a\rfloor .
\tag{33}
$$

Include the same complete exceptional polynomial \(L_a\), use the total denominator degree as the Legendre degree, and use the same physical cutoff and exact transport formula (7). Write

$$
\chi_*(u)=\mathbf1_{[0,.23]}(u)+\mathbf1_{[1,1.01]}(u),
\quad n_*=\int\chi_*=.24,
\quad
V_*(\xi)=\int\chi_*(u)\log(p_0+C_0u^2-\xi)\,du .
\tag{34}
$$

The root asymptotic (9) proves the corresponding logarithmic product limit, with only polynomial errors on the source and target.

The source phase remains strictly increasing: its derivative is bounded below by \(7\pi/3-2.4>0\). On the target the new weighted phase is strictly concave, since

$$
\Phi''(x)<-43,\qquad
\frac{d^2}{dx^2}\bigl[-V_*(\xi(x))\bigr]
\le\frac{.24}{d^2(p_0-1)^2}=37.5 .
\tag{35}
$$

Its smaller endpoint is still \(s\): \(\Phi(z)>\Phi(s)\), and \(V_*(-1)>V_*(1)\). The exact exponential box margin is consequently

$$
\eta_*=\Phi(s)-\Phi(\kappa)-.24g(\kappa)
+V_*(-p_0)-V_*(-1).
\tag{36}
$$

Each extra root contributes a positive amount to
\(V_*(-p_0)-V_*(-1)\). Using the already proved prefix margin \(>.0403\) and \(g(\kappa)<2.114\),

$$
\boxed{
\eta_*>.0403-.01(2.114)=.01916>0 .
}
\tag{37}
$$

Thus this exact nonprefix compensator is nonsingular, includes the full physical source, and satisfies
\(|w_*|\le\operatorname{poly}(a)e^{-.01916a}H_a\). It is an admissible successor independently of the numerical LP below.

Its complete raw real-resolvent absolute envelope also strictly improves that of the prefix. For a root parameter \(q=p_0+C_0u^2\) in the new block, define its incremental response at an unremoved real pole \(p\) by

$$
k(p,q)=g(\kappa)-\operatorname{arcosh}p
+\log\frac{|p-q|}{q+p_0}.
\tag{38}
$$

For \(p<q\), this function strictly decreases with \(p\); for \(p>q\), it strictly increases, with limit \(g(\kappa)-\log(2(q+p_0))\). All unremoved poles obey
\(p\ge p_0+C_0(.23)^2+o(1)>4.56+o(1)\), while \(11<q<11.3\). At the left endpoint,

$$
\frac{q-p}{q+p_0}<\frac{11.3-4.56}{11.3+4.2}
<.435<e^{-.8},
\tag{39}
$$

and \(g(\kappa)-\operatorname{arcosh}p<0\). At infinity,
\(g(\kappa)-\log(2(q+p_0))<2.114-3<-.8\). Hence \(k(p,q)<-.8+o(1)\) uniformly over all unremoved poles, including unbounded \(p\). The total raw derivative-pairing absolute envelope is therefore at most

$$
\boxed{
R_{\mathrm{abs},*}\le R_\infty-.008
<8.149 .
}
\tag{40}
$$

This is a strict improvement of the complete derivative-test envelope. It is still above the required cap, and it is not an upper bound for the full inverse energy. The new denominator changes the sign of its response between selected blocks, so the prefix proof of eventual positivity does not automatically apply.

## General root-density variable

For a bounded, compactly supported density \(0\le\chi(u)\le1\), write

$$
n_\chi=\int_0^\infty\chi(u)\,du,\qquad
V_\chi(\xi)=\int_0^\infty
\chi(u)\log(p_0+C_0u^2-\xi)\,du .
\tag{41}
$$

The bound \(\chi\le1\) is the available real-zero density from (9). An actual subset of zeros must be constructed by rounding this density; repeated capture of one simple zero is not an independent pole cancellation.

Subject to a proved source maximum and target minimum, the box condition takes the form

$$
\min_{x\in[s,z]}\bigl[\Phi(x)-V_\chi(\xi(x))\bigr]
>
\max_{0\le x\le\kappa}
\bigl[\Phi(x)-V_\chi(\xi(x))+n_\chi g(x)\bigr].
\tag{42}
$$

For an unremoved real pole \(p\), the endpoint absolute-response rate is

$$
\begin{aligned}
R_\chi(p)
={}&4\pi\beta+\Phi(\kappa)
-V_\chi(-p_0)+n_\chi g(\kappa)\\
&+\int\chi(u)\log|p-p_0-C_0u^2|\,du
-n_\chi\operatorname{arcosh}p .
\end{aligned}
\tag{43}
$$

Its far-tail limit is

$$
R_{\chi,\infty}
=4\pi\beta+\Phi(\kappa)-V_\chi(-p_0)
+n_\chi\bigl[g(\kappa)-\log2\bigr].
\tag{44}
$$

For actual finite root selections, the exact signed resolvent remains (12), with the selected denominator and its total degree. The signs of the unremoved real-pole terms must be retained. Beyond the largest selected zero they are all positive, because the denominator sign is fixed there and the far velocities are negative. A strict upper rate for every bounded signed portion below \(R_{\chi,\infty}\) would again prove a noncancelling far-tail obstruction. A larger compact absolute envelope leaves a different cancellation problem.

Equations (42)–(44) specify a useful variational design problem. They do not by themselves prove that every bounded density can be rounded with the uniform product estimates needed for the actual transport, or that an absolute-envelope upper bound controls all inverse-energy directions and the anchor.

## Bounded LP diagnostic

The reproducible script [real-allocation-pilot.py](real-allocation-pilot.py) and saved [output](real-allocation-pilot.json) perform four floating-point linear programs. Each uses a fixed prefix, 150 logarithmic root-index cells from that prefix to \(u=50\), the availability constraint \(0\le\chi\le1\), and a nominal left-endpoint box reserve of \(.005\). The response constraints use 339 finite probe locations and infinity. An independent, denser challenge grid is then evaluated. No finite-charge inverse, source quadrature, or large-charge transport is discretized.

| Prefix length | Total root density | Far-tail rate \(R_{\chi,\infty}\) | Sampled maximum |
| --- | ---: | ---: | ---: |
| .12 | .232733447254 | 7.954444362957 | 7.954498879867 |
| .18 | .240522726461 | 8.002768861871 | 8.002797693332 |
| .23 | .249252135765 | 8.073116439793 | 8.073142207889 |
| .25 | .253287946020 | 8.121035147304 | 8.121052460334 |

The output file is authoritative for the total-density values and all cell allocations. Every observed envelope remains above the cap \(7.53982236861\ldots\). The sampled compact maximum is slightly above the far-tail rate in every case; the prefix sign argument therefore cannot simply be transferred to these numerical allocations.

The nominal LP reserve only enforces the left-endpoint expression, and the continuum supremum is only sampled. These allocations have not been certified for the whole source and target, rounded to actual zero subsets, or evaluated in the exact signed resolvent. Their failure to reach the cap does not prove a lower bound on the unrestricted variational problem.

Reproduce the bounded diagnostic with

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
uv run --with numpy --with scipy python \
research/integral-modular-extremal-gap/work/real-allocation-pilot.py
```

The rigorous outcome is the full actual obstruction (1), the exact infinite-resolvent representation, and the independently proved admissible nonprefix successor (33)–(40). The remaining constructive problem is to choose and control a real-zero allocation that reduces every relevant inverse-energy direction, including the normalized threshold coordinate, below the required cap.
