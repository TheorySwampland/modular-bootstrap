# Infinite scalar synthesis

This note gives an exact global operator for varying the Eisenstein component together with an infinite scalar spectrum. The operator acts on a **signed residual**, after its Cardy atom and continuum contributions have been combined. It includes an explicit convergent square-divisor regularization, a modular theta realization, and a scalar interpolation theorem valid on every finite energy interval.

These results do not construct a positive integral spectrum or improve either bound on $\gamma_{\mathbb Z}$. They replace the unspecified continuous-spectrum correction in the infinite-cusp route by a determined operator. The remaining positivity and integrality conditions are stated on the actual resulting measures.

## Residual and transform

Keep the canonical full-vacuum completion

$$
\mathcal P_a=V_a+R,\qquad a=(c-1)/12,
\tag{1}
$$

and a proposed positive, locally finite integral atomic spectrum $\mu$. Its discrepancy is $D=\mu-R$; its threshold atom is kept separately. On positive scalar energy, write $u=\log E$ and let $D_0^u$ be the pushforward of $D_0|_{E>0}$.

A bounded cumulative discrepancy gives a tempered distribution even when the two positive measures being subtracted have Cardy growth:

$$
B(u)=D_0((0,e^u]),\qquad
D_0^u=B',\qquad
\langle D_0^u,\phi\rangle=-\int_{\mathbb R}B(u)\phi'(u)\,du.
\tag{2}
$$

Polynomial growth of $B$ in $u$ is also sufficient. This is a hypothesis about the combined discrepancy. Neither raw positive Cardy measure is being declared tempered.

Use $\widehat f(r)=\int e^{-iru}f(u)\,du$. The scalar scattering multiplier derived in [cusp globalization, equation (30)](cusp-globalization.md) is

$$
K(r)=2^{2ir}\frac{\zeta(2ir)}{\zeta(-2ir)},\qquad K(0)=1.
\tag{3}
$$

Define

$$
M(r)=2^{ir}\zeta(2ir),\qquad
\widehat{\mathsf Zf}(r)=M(r)\widehat f(r),\qquad
(\mathsf Rf)(u)=f(-u).
\tag{4}
$$

Both $M$ and $M^{-1}$ are smooth multipliers of the Schwartz space: every derivative has at most polynomial growth. The zeta functional equation reduces the large-$r$ inverse estimate to the reciprocal of $\zeta(1+2ir)$, and the apparent issue at $r=0$ is removed by $\zeta(0)=-1/2$. The functional equation is [DLMF 25.4.2](https://dlmf.nist.gov/25.4.E2); a quantitative reciprocal bound on the line $\Re s=1$ is [Leong, Corollary 4](https://arxiv.org/abs/2405.04869). Consequently $\mathsf Z$ is an automorphism of $\mathcal S'(\mathbb R)$.

The exact scattering operator is

$$
\boxed{
\mathsf Q=\mathsf Z\mathsf R\mathsf Z^{-1},\qquad
\widehat{\mathsf Qf}(r)=K(r)\widehat f(-r).
}
\tag{5}
$$

It is continuous on $\mathcal S'$ and a selfadjoint unitary involution on $L^2(du)$. Thus

$$
\mathsf QD_0^u=D_0^u
\quad\Longleftrightarrow\quad
\eta:=\mathsf Z^{-1}D_0^u\text{ is even}.
\tag{6}
$$

Equation (6) is a positive-energy scattering equation. Threshold and automorphic constant terms have not been discarded. An automorphic constant $b$ has scalar measure $\sqrt2\,bE^{-1/2}\,dE$, whose log-energy density grows like $e^{u/2}$; it must be extracted before applying a tempered-residual formulation. The theta realization below specifies the threshold directly.

## Convergent square-divisor transform

The distribution kernel of $\mathsf Z$ is

$$
\boxed{
z(u)=
\sum_{n\ge1}\delta_{\log(n^2/2)}
-\frac{e^{u/2}}{\sqrt2}\,du
=\frac{d}{du}
\left[\left\lfloor\sqrt{2e^u}\right\rfloor-\sqrt{2e^u}\right].
}
\tag{7}
$$

The last expression is the definition on $\mathcal S$. Its primitive lies between $-1$ and $0$. In particular, the atom sum and the continuous term in (7) are paired before taking a limit. They do not separately act on an arbitrary Schwartz function in log energy.

For example, on $0<\Re q<1/2$, distributional integration by parts gives

$$
\int_{\mathbb R}e^{-qu}z(u)\,du=2^q\zeta(2q).
\tag{8}
$$

The boundary value on $\Re q=0$ gives (4). There is also an explicit approximation valid on **every** tempered input, so (7) need not be used as an undefined convolution of two tempered distributions.

Let $\mathsf T_bf(u)=f(u-b)$, $b_n=\log(n^2/2)$, and let $\mathsf A$ have multiplier $(1-2ir)^{-1}$. Its integrable convolution kernel is

$$
A(u)=\tfrac12e^{u/2}\mathbf1_{u\le0}.
\tag{9}
$$

Then

$$
\boxed{
\mathsf Z\eta
=\lim_{N\to\infty}
\left[
\sum_{n=1}^{N}\mathsf T_{b_n}\eta
-\frac12\mathsf T_{b_N}\eta
-N\mathsf T_{b_N}\mathsf A\eta
\right]
\quad\text{in }\mathcal S'.
}
\tag{10}
$$

To prove this, use one Euler–Maclaurin remainder, as in [DLMF 25.2.9](https://dlmf.nist.gov/25.2.E9), in

$$
\zeta(s)=
\sum_{n=1}^{N}n^{-s}
+\frac{N^{1-s}}{s-1}
-\frac12N^{-s}
+O\!\left(N^{-1}(1+|s|)^2\right),
\qquad \Re s=0.
\tag{11}
$$

After $k$ derivatives in $r$, the error is bounded by
$C_kN^{-1}(1+\log N)^k(1+|r|)^{k+2}$; enlarging the polynomial power is harmless. Multiplication by this error tends to zero on every Schwartz test function, and hence after pairing with any fixed $\eta\in\mathcal S'$. Substituting $s=2ir$ gives precisely (10). The continuous pole counterterm and the endpoint term are both required: at $r=0$, they leave $N-N-1/2=\zeta(0)$.

For compactly supported $\eta$, the atom sum is locally finite in the output variable and (7) reduces to the familiar dilation formula

$$
\mathsf Z\eta
=\sum_{n\ge1}\mathsf T_{b_n}\eta
-\frac{e^{u/2}}{\sqrt2}
\left\langle\eta(v),e^{-v/2}\right\rangle du.
\tag{12}
$$

For general tempered $\eta$, only (10), or the multiplier definition, is asserted. In particular, the finite-part limit can change the local atomic character of the separately truncated terms. A formal Möbius comb is not an inverse with established support properties; $\mathsf Z^{-1}$ here means its nonsingular multiplier in (4).

## Exact theta realization

Define the reduced radius-$e^{v/2}$ Narain theta function

$$
\Theta_v(x+iy)
=\sqrt y\sum_{m,n\in\mathbb Z}
\exp\!\left[
-\pi y(m^2e^{-v}+n^2e^v)+2\pi imnx
\right]
\tag{13}
$$

and the subtracted kernel

$$
\mathcal N_v(\tau)=\tfrac12\Theta_v(\tau)-\cosh(v/2).
\tag{14}
$$

It is even in $v$. Poisson summation in $m$ shows, as $v\to+\infty$,

$$
\mathcal N_v(\tau)
=-\tfrac12e^{-v/2}
+O_{\mathcal K}\!\left(e^{C v-c_{\mathcal K}e^v}\right)
\tag{15}
$$

on every compact $\mathcal K\subset\mathbb H$, with the same property after any $v$ or $\tau$ derivative. Therefore $\mathcal N_\bullet(\tau)\in\mathcal S(\mathbb R)$.

For every even tempered $\eta$, the pairing

$$
\boxed{
\mathcal E[\eta](\tau)
=\tfrac12\langle\eta(v),\mathcal N_v(\tau)\rangle
}
\tag{16}
$$

is a well-defined smooth modular function. It changes no polar vacuum. It has zero automorphic mean and no cusp-form component. The ordinary radius-theta identity underlying these statements is the exact spectral expansion in [Benjamin–Collier–Fitzpatrick–Maloney–Perlmutter, equation (3.14) and appendix C](https://arxiv.org/html/2107.10744v2). Extension to tempered $\eta$ uses the Schwartz kernel (15), not a termwise pairing with $\Theta_v$ and $\cosh(v/2)$. Its cusp seminorms grow at most as $\sqrt y$ times a polynomial in $\log y$, which also permits the mean pairing.

The positive-energy scalar log distribution of (16) is exactly

$$
\boxed{D_{\mathcal E,0}^u=\mathsf Z\eta.}
\tag{17}
$$

For compact $\eta$, this follows by separating the two scalar theta towers and their continuous subtraction. Evenness makes the towers equal after pairing, giving (12). Compact cutoffs of a general tempered $\eta$, together with (10), give the distributional extension.

There is a particularly simple formula for every nonzero spin. Put $j=|J|$, $E=j\cosh u$, and use the probability-normalized even rapidity measure, so a physical atom at $u>0$ is split equally between $u$ and $-u$. Then

$$
\boxed{
D_{\mathcal E,J}^{\mathrm e}(u)
=\frac12\sum_{d\mid j}
\eta\!\left(u+\log\frac{j}{d^2}\right).
}
\tag{18}
$$

Each sum is finite. This follows directly from $mn=J$ in (13); it also matches the divisor coefficients of the Eisenstein series. In particular the spin-one distribution is $\eta/2$. Pure Eisenstein nonzero rows are locally atomic exactly when $\eta$ is locally atomic, with the necessary local finiteness understood. This does **not** decide scalar atomicity, because (17) is the finite-part operation (10).

The threshold is specified without a hidden limiting prescription. Write $\vartheta(s)=\sum_{n\ge1}e^{-\pi n^2s}$ and

$$
\mathcal K_y(v)=
\vartheta(ye^v)+\vartheta(ye^{-v})
-\frac{\cosh(v/2)}{\sqrt y}+\frac12.
\tag{19}
$$

This is an even Schwartz function for each $y>0$, and

$$
\boxed{
\frac{\mathcal E[\eta]_0(y)}{\sqrt y}
=\frac12\langle\eta,\mathcal K_y\rangle.
}
\tag{20}
$$

When the result admits a locally finite physical scalar measure, its threshold is the large-$y$ limit of (20). For compact $\eta$ this gives

$$
\tau_{\mathcal E}=\frac14\langle\eta,1\rangle
=-\frac12\widehat{D_{\mathcal E,0}^u}(0).
\tag{21}
$$

For general tempered $\eta$, (20) is the condition to retain. Local regularity of a Fourier transform at zero alone does not exclude persistent contributions oscillating in $\log y$ from other frequencies.

Equations (10), (16), (18), and (20) give a global continuous-spectrum correction from an actual infinite scalar discrepancy. They keep precisely the arithmetic contribution whose removal caused the dense negative spikes of finite pure-cusp insertion in [cusp globalization](cusp-globalization.md).

## Scalar interpolation below any finite energy

There is a constructive consequence of the scattering operator that does not require a small interval. The canonical scalar kernel is

$$
Q_{00}(E,t)=
\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\!\left(\frac{4\pi\sqrt{Et}}m\right)-1\right].
\tag{22}
$$

Its scattering version is

$$
\boxed{k(\log E+\log t)=Q_{00}(E,t)+12\sqrt{Et}.}
\tag{23}
$$

Indeed, the Mellin multiplier is
$2^{2q}\zeta(2q)/\zeta(-2q)$. Shifting from $1/2<\Re q<1$ to $\Re q=0$ crosses its residue $-12$ at $q=1/2$. Thus (23) is the kernel of $\mathsf Q$. The $12\sqrt{Et}$ term is the automorphic constant subtraction; omitting it destroys the unitary operator.

Let $g>0$, $L=\log g$, and let $P_g$ restrict to $u<L$. On
$\mathcal H_g=L^2((-\infty,L),du)$, define

$$
H_g=P_g\mathsf QP_g.
\tag{24}
$$

This is a selfadjoint Hilbert–Schmidt operator. In fact,

$$
\|H_g\|_{\mathrm{HS}}^2
=\int_{-\infty}^{2L}(2L-s)|k(s)|^2\,ds<\infty,
\tag{25}
$$

because $k(s)=12e^{s/2}+O(e^s)$ as $s\to-\infty$.

Moreover,

$$
\boxed{\|H_g\|<1\qquad\text{for every finite }g.}
\tag{26}
$$

For a proof, unitarity first gives $\|H_g\|\le1$. Equality, together with compactness and selfadjointness, would give a nonzero eigenvector $f$ with eigenvalue $+1$ or $-1$. Equality in the compression norm would force $\mathsf Qf=\pm f$ on the full line, supported below $g$.

But for an input supported in $0<t<g$, the function $(\mathsf Qf)(w^2)$ is entire in $w$:

$$
(\mathsf Qf)(w^2)
=12w\int_0^g\sqrt t\,f(t)\frac{dt}{t}
+\sum_{n\ge1}c_nw^{2n}
\int_0^g t^nf(t)\frac{dt}{t}.
\tag{27}
$$

Cauchy–Schwarz bounds all moments, and the cosine series in (22) converges locally normally. Vanishing for $w>\sqrt g$ would make this entire function zero, contradicting unitarity and $f\ne0$.

Consequently every $h\in\mathcal H_g$ has the explicit scattering-fixed extension

$$
\boxed{
f_h=(I+\mathsf Q)\,\iota_g(I+H_g)^{-1}h,
\qquad
\mathsf Qf_h=f_h,\qquad
P_gf_h=h,
}
\tag{28}
$$

where $\iota_g$ extends by zero. The inverse exists by (26), with norm at most $(1-\|H_g\|)^{-1}$. The tail above $g$ is smooth. No uniform bound as $g\to\infty$ is claimed.

Finite signed measure data on $(0,g)$ can also be included. If $H_gh\in\mathcal H_g$, set

$$
x=h-\iota_g(I+H_g)^{-1}H_gh,\qquad
f_h=(I+\mathsf Q)x.
\tag{29}
$$

Then $(I+H_g)x=h$ on the lower interval in the distributional sense. Finite atoms away from zero and a bounded ordinary density near zero satisfy this condition. The tail remains smooth, while prescribed low-energy atoms are retained.

This solves the linear low-energy **scattering trace** problem. It does not solve the threshold constraint (20), and its smooth tail is not an integral spectrum. All other solutions, within a specified distribution class, differ by

$$
\mathcal G_g=
\{f:\mathsf Qf=f,\ P_gf=0\}.
\tag{30}
$$

No assertion that this homogeneous space contains a suitable atomic correction is needed for (28), or proved here. This is the precise remaining scalar search space after the low-energy forcing has been removed.

## Condition on an actual infinite integral candidate

The preceding operators give the following sufficient interface. It is intended for a proposed spectrum with specified atom locations and multiplicities, rather than for a formal sum of independently completed atoms.

* Choose the actual measures

    $$
    \mu_J=\sum_nN_{J,n}\delta_{E_{J,n}},
    \quad N_{J,n}\in\mathbb Z_{>0},
    \quad E_{J,n}\ge\max\{|J|,g\},
    \tag{31}
    $$

    with local finiteness and $\sum_{J,n}N_{J,n}e^{-2\pi yE_{J,n}}<\infty$ for every $y>0$. Form the combined discrepancies $\mu_J-R_J$ before any transform. Assume the scalar log discrepancy belongs to $\mathcal S'$.

* Compute the unique primitive-radius distribution

    $$
    \eta=\mathsf Z^{-1}D_0^u
    \tag{32}
    $$

    and require it to be even. Enforce the **full** scalar thermal identity

    $$
    D_0(\{0\})+
    \int_{E>0}e^{-2\pi yE}\,dD_0(E)
    =\frac12\langle\eta,\mathcal K_y\rangle
    \qquad(y>0).
    \tag{33}
    $$

    If an automorphic constant was extracted before (32), put its known scalar term back on the right of (33). Equation (33) includes the threshold demanded by the canonical reference.

* On every nonzero row, subtract the now determined Eisenstein distribution:

    $$
    C_J^{\mathrm e}
    =D_J^{\mathrm e}
    -\frac12\sum_{d\mid |J|}
    \eta\!\left(u+\log\frac{|J|}{d^2}\right).
    \tag{34}
    $$

    Require that these distributions are the rows of one common **infinite** cusp expansion. With
    $u_n(\tau)=\sqrt y\sum_{J\ne0}\rho_n(J)K_{ir_n}(2\pi|J|y)e^{2\pi iJx}$, the row equation is

    $$
    C_J^{\mathrm e}
    =\frac12\sum_n b_n\rho_n(J)\cos(r_nu)\,du
    \quad\text{in }\mathcal S'.
    \tag{35}
    $$

    Keep all joint cusp columns if Laplace eigenvalues coincide, and both parities when the target is not parity invariant. Require local normal convergence after each multiplier $e^{-\epsilon r_n^2}$, and convergence of the corresponding row heat evolution back to the actual thermal discrepancy. Polynomially controlled cumulative row bounds supply the latter limit by the heat lemma in [hyperbola interpolation](hyperbola-interpolation.md).

Under these checks, the heat-regularized remainder in (34) is modular, and its physical thermal limit is modular. Adding (16) and the canonical completion (1) proves modularity of $V_a+\mu$. The full vacuum, positivity, integrality, support, and gap have already been imposed in (31), and are not inferred from signs of the regularization terms.

There is an equivalent way to organize a search: choose an even $\eta$ and cusp coefficients, then demand that

$$
R_J^{\mathrm e}
+\frac12\sum_{d\mid |J|}
\eta\!\left(u+\log\frac{|J|}{d^2}\right)
+C_J^{\mathrm e}
\tag{36}
$$

is, on **each** row, a locally finite positive atomic measure with integer physical multiplicities, no continuous or derivative-of-delta part, and no mass below $\max\{|J|,g\}$. The scalar version is $R_0^u+\mathsf Z\eta$, interpreted by (10), together with (33). Absolute thermal convergence must hold jointly in all rows. These are the practical sign, arithmetic, and support obligations; none is automatic for a tempered input.

The new feature is that the infinite Eisenstein correction is explicit and fixed by the scalar atoms. Equation (10) controls its genuinely noncompact square-divisor limit, (18) gives every induced spin row without another infinite sum, and (28) separates finite-energy scalar forcing from the unresolved global atomic correction. No positive high-gap example satisfying (31)–(35) is presently supplied.
