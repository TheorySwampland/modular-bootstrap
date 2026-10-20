# Shifted response sampling and the scalar source

Translating the positive-zero denominator by \(J^2/(4B)\) places every sample on the physical exterior of the shaped band. The complete response still has an exact interpolation formula with no unknown entire remainder. Its only non-entire coordinate is the existing scalar cut, because the scalar translation is zero.

There is also a quantitative restriction on this proposal. For the actual scalar source and its cut-cancelling integer multiplicity, every nonvanishing sample coefficient retains the same leading exponential magnitude as the coefficient of the scalar clearing measure before adding that multiplicity, uniformly over the entire positive sample sequence. A pointwise positive comparison proves this statement. The scalar-cut cancellation therefore does not also give an exponential cancellation of the individual sample coefficients.

The companion [shifted transport box estimate](shifted-transport-box.md) proves a uniform all-spin box margin for the directly defined proposal. The successor [diagonal sample obstruction](diagonal-sampling-obstruction.md) combines the scalar coefficient formula below with the actual discrete polynomial norm and proves that its natural diagonal sample cost still exceeds the required initialization cap. Both statements leave the signed physical sample contraction open.

The [entry](../ENTRY.md) was read in full. The accepted inputs are [complete response interpolation](scalar-branch-interpolation.md), the [integer multiplicity construction](scalar-multiplicity-cancellation.md), and the full-kernel growth and physical observation estimates in [the shaped inverse](shaped-inverse.md). The new deduction awaits independent review. No improved primary gap or complete signed-sum estimate is claimed.

## Row translation

For \(|J|\le\kappa a\), \(B=\beta a\), with \(0<\kappa<\beta\), put

$$
\delta_J=\frac{J^2}{4B},\qquad
\tau_J=B+\delta_J,\qquad
\Pi_J(E)=\Pi_B(E-\delta_J).
\tag{1}
$$

The entire function \(\Pi_B\) is the positive-zero product of the accepted Bessel window. Thus the zeros of \(\Pi_J\) are exactly

$$
\lambda_{J,k}=E_k(B)+\delta_J>\tau_J.
\tag{2}
$$

Every point \((\lambda_{J,k},J)\) is physical and lies strictly outside \(\Omega_B\). In particular, the extra interior propagation factor associated with the first nonscalar unshifted samples is absent.

For a fixed regular point \(E_*\) on the target interval, define

$$
\mathcal D_{J,k,L}(E)
=\frac{\Pi_J(E)}{\Pi_J'(\lambda_{J,k})}
\frac{(E-E_*)^L}
{(\lambda_{J,k}-E_*)^L(E-\lambda_{J,k})}.
\tag{3}
$$

Take \(L=70\), or any larger fixed degree. If \(\psi_J=(Qf)_J\) is the entire part of an actual full-kernel response, then

$$
\boxed{
\psi_J(E)
=\Pi_J(E)T_{L-1}\!\left(\frac{\psi_J}{\Pi_J}\right)(E)
+\sum_{k\ge1}\psi_J(\lambda_{J,k})
\mathcal D_{J,k,L}(E).
}
\tag{4}
$$

Here \(T_{L-1}\) is Taylor projection at \(E_*\). To prove (4), use the large circles from the unshifted interpolation argument translated by \(\delta_J\). For each fixed \(B,J\), the shift changes the large-radius exponential comparison by \(O_{B,J}(R^{-1})\), while the denominator's polynomial lower bound is unchanged. The same residue integral therefore tends to zero. Its only poles are \(E_*\) and the simple zeros (2); \(\Pi_J\) has no exceptional zero or pole at the origin. In particular, a nonscalar response's possibly nonzero value at \(E=0\) needs no separate origin residue in this positive-zero formulation.

The real-zero derivative estimates give absolute local convergence exactly as before. The full arithmetic kernel is present in \(\psi_J\); no restriction to its denominator-one part is used.

For the complete response

$$
F_J(E)=(Rf)_J(E)
=\psi_J(E)+12\mathbf1_{J=0}\sqrt E\,M(f),
\tag{5}
$$

the scalar row has \(\delta_0=0\). Its branch calculation is consequently unchanged. If a compact source \(\nu\) satisfies

$$
\int\Pi_J(E)(E-E_*)^\ell\,d\nu_J(E)=0,
\qquad 0\le\ell<L,
\tag{6}
$$

then, with the actual coefficients

$$
d_{J,k}=\int\mathcal D_{J,k,L}(E)\,d\nu_J(E),
\tag{7}
$$

the complete identity is

$$
\boxed{
\int Rf\,d\nu
=\sum_{J,k}d_{J,k}(Rf)_J(\lambda_{J,k})
-12M(f)\int S_B(E)\,d\nu_0(E).
}
\tag{8}
$$

The same interpolation algebra applies to the entire-plus-square-root augmented threshold response when its separate observation estimates are available. Equation (8) by itself does not prove such an estimate for the infinite augmented sample sum.

The exterior bound for every sample in (8) has polynomial cost in its energy and the band. A rowwise version of [the physical sample Bessel estimate](physical-sample-bessel.md) also applies: translating the zero cells by \(\delta_J\) preserves their spacing estimates, and all of their cells are exterior. Neither observation supplies a new exponential gain for the coefficients.

## Rational transport and exact coefficient

Let \(P_J\) be a polynomial without a zero on the source or target, and let \(\mathsf P_N\) be ordinary Legendre projection on the fixed target coordinate

$$
\xi(E)=\frac{E/a-c}{d},\qquad
[s,z]=[c-d,c+d].
\tag{9}
$$

Define a proposed raw transport by

$$
(\mathcal T_J F)(E)
=\frac{\Pi_J(E)}{P_J(E)}
\mathsf P_N\!\left(\frac{P_JF}{\Pi_J}\right)(\xi(E)).
\tag{10}
$$

If \(N\ge\deg P_J+L-1\), this transport exactly reproduces all the coordinates in (6). It can be used to define a target density by duality with the actual source. It is a new raw weight; (10) does not identify it with the original actual-kernel window.

The signed coefficient conclusions below concern this exactly defined raw transport. They are not transferred to the older actual-window compensator by its actual-to-raw energy estimate.

For a sample pole \(\lambda=\lambda_{J,k}\), polynomial division gives

$$
\begin{aligned}
(I-\mathcal T_J)\mathcal D_{J,k,L}(E)
={}&\frac{P_J(\lambda)}{\Pi_J'(\lambda)}
\frac{\Pi_J(E)}{P_J(E)}
\ell_N^+(E,\lambda),\\
\ell_N^+(E,\lambda)
={}&\frac1{E-\lambda}
-\mathsf P_N\!\left(\frac1{E-\lambda}\right)(\xi(E)).
\end{aligned}
\tag{11}
$$

Indeed, the regularized cardinal function differs from
\(\Pi_J(E)/[\Pi_J'(\lambda)(E-\lambda)]\) by \(\Pi_J\) times a polynomial of degree at most \(L-1\). Those terms are reproduced. Dividing \(P_J(E)\) by \(E-\lambda\) then leaves only the remainder \(P_J(\lambda)\).

Formula (11) displays exactly one value \(P_J(\lambda)\) in an individual sample coefficient. It does not acquire a second Padé denominator factor merely from moving the pole outside the shaped band.

## Scalar positive profile

Return now to the actual scalar transport and constants of [the multiplicity construction](scalar-multiplicity-cancellation.md):

$$
\beta=.36,\quad\kappa=.15,\quad c=.255,\quad d=.025,
\quad g=\kappa a,\quad \epsilon_0=.001.
\tag{12}
$$

Write \(P=P_a>0\) on the source and target, with \(P(-u)\ge0\) for \(u\ge0\), and use its actual projection degree \(N\). Let \(\mu_a\) denote the positive retained scalar MWK measure on
\((\epsilon_0a,g]\). The clearing source is

$$
\sigma(M)=\mu_a-M\delta_g,
\tag{13}
$$

and the signed source after raw transport is
\(\nu(M)=(\mathcal T^*-I)\sigma(M)\).

For \(E\le g\) and a right-hand pole \(\lambda>B\), put

$$
v(E)=\frac{c-E/a}{d},\qquad
p=\frac{\lambda/a-c}{d}>1,\qquad
\mathcal R_N(v)=\frac{P_{N+1}(v)}{P_N(v)},\qquad
b_N(p)=\frac{Q_{N+1}(p)}{Q_N(p)}\in(0,1).
\tag{14}
$$

Here \(P_N,Q_N\) are the Legendre functions of the first and second kind. The finite Christoffel–Darboux identity gives

$$
\ell_N^+(E,\lambda)
=(-1)^N\frac{N+1}{\lambda-E}
P_N(v(E))Q_N(p)
\left[\mathcal R_N(v(E))+b_N(p)\right].
\tag{15}
$$

Define its positive weighted profile by

$$
t_\lambda(E)
=\frac{\Pi_B(E)}{P(E)}
\frac{N+1}{\lambda-E}
P_N(v(E))Q_N(p)
\left[\mathcal R_N(v(E))+b_N(p)\right]>0.
\tag{16}
$$

Equations (11), (13), and (15) give the exact scalar sample coefficient

$$
\boxed{
d_k(M)
=(-1)^N\frac{P(E_k)}{\Pi_B'(E_k)}
t_{E_k}(g)\,[M-M_{E_k}],
\qquad
M_\lambda=
\int\frac{t_\lambda(E)}{t_\lambda(g)}\,d\mu_a(E).
}
\tag{17}
$$

All source signs and the multiplicity are retained. If \(P(E_k)=0\), the sample coefficient is exactly zero.

For comparison, the scalar-cut residual is

$$
\begin{aligned}
r_a(E)
&=\frac{\Pi_B(E)}{P(E)}
\int_0^\infty P(-u)\ell_N^-(E,u)\,d\mu_B(u),\\
\ell_N^-(E,u)
&=\frac{N+1}{E+u}
P_N(v(E))Q_N(q)
\left[\mathcal R_N(v(E))-b_N(q)\right],\\
q&=\frac{c+u/a}{d}>v(E),
\end{aligned}
\tag{18}
$$

where \(d\mu_B(u)=\sqrt u\,du/[\pi\Pi_B(-u)]\). The cut-cancelling real multiplicity and the actual integer choice are

$$
M_*=\int\frac{r_a(E)}{r_a(g)}\,d\mu_a(E),
\qquad
|M-M_*|\le\frac12.
\tag{19}
$$

## Strict comparison with the cut

The function \(\mathcal R_N(v)\) is increasing for \(v>1\). This follows directly from the recurrence

$$
\mathcal R_0(v)=v,\qquad
\mathcal R_N(v)
=\frac{2N+1}{N+1}v
-\frac{N}{N+1}\mathcal R_{N-1}(v)^{-1};
\tag{20}
$$

differentiation and induction give \(\mathcal R_N'(v)>0\).

Put

$$
A(E)=\frac{\Pi_B(E)}{P(E)}P_N(v(E)),
\qquad R_E=\mathcal R_N(v(E)),\qquad R_g=\mathcal R_N(v(g)).
\tag{21}
$$

For \(E\le g\), one has \(R_E\ge R_g>1\). For any \(b,b'\in(0,1)\),

$$
\frac{R_E-b}{R_g-b}
\ge\frac{R_E}{R_g}
\ge\frac{R_E+b'}{R_g+b'}.
\tag{22}
$$

Normalize the positive integrand of (18) at \(g\). Its profile ratio is

$$
\frac{A(E)}{A(g)}
\frac{g+u}{E+u}
\frac{R_E-b_N(q)}{R_g-b_N(q)},
\tag{23}
$$

whereas the right-pole ratio is

$$
\frac{t_\lambda(E)}{t_\lambda(g)}
=\frac{A(E)}{A(g)}
\frac{\lambda-g}{\lambda-E}
\frac{R_E+b_N(p)}{R_g+b_N(p)}.
\tag{24}
$$

Since \(P(-u)\,d\mu_B(u)\) is nonnegative, \(r_a(E)/r_a(g)\) is an average of (23) with positive weights of total one. Equations (22)–(24) therefore imply

$$
\boxed{
\frac{r_a(E)}{r_a(g)}
-\frac{t_\lambda(E)}{t_\lambda(g)}
\ge
\frac{A(E)}{A(g)}\frac{R_E}{R_g}
\frac{g-E}{\lambda-E}.
}
\tag{25}
$$

For the denominator comparison, use
\((g+u)/(E+u)\ge1\) and
\(1-(\lambda-g)/(\lambda-E)=(g-E)/(\lambda-E)\).
The right-hand side is strictly positive for \(E<g\).

Thus the exact cut-cancelling multiplicity obeys

$$
M_*>M_\lambda
\qquad(\lambda>B).
\tag{26}
$$

In particular, the sign of the right-pole residual after this choice is determined rather than cancelled.

## A uniformly occupied part of the cut

The normalized positive averaging measure used in (23) is

$$
d\vartheta_a(u)=
\frac{P(-u)Q_N(q(u))[R_g-b_N(q(u))]}
{(g+u)Z_a}\,d\mu_B(u),
\tag{27}
$$

where \(Z_a\) is the integral of the numerator divided by \(g+u\). There is a constant \(c>0\), independent of large \(a\), such that

$$
\vartheta_a([1,2])\ge c.
\tag{28}
$$

Here is a proof retaining the growing degree. Write \(P=F_aW_a\), where \(F_a\) is the nonnegative fixed-degree factor and \(W_a\) has \(m+K\) roots at or above \(B\). Put \(q_0=c/d\). The same positive integral for \(Q_N\) used in the scalar-cut estimate gives

$$
Q_N(q(u))
\le Q_N(q_0)
e^{-(N+1)(\operatorname{arcosh}q(u)-\operatorname{arcosh}q_0)}
\le Q_N(q_0)(1+u/B)^{-N-1}.
\tag{29}
$$

Also \(W_a(-u)\le W_a(0)(1+u/B)^{m+K}\). Since \(N+1\ge m+K\), these two growing-degree factors cancel in the upper bound.

Let \(D\) be a fixed upper bound for \(\deg F_a\). Finite-dimensional polynomial norm equivalence on \([1,2]\) implies

$$
F_a(-u)\le
C_D(1+u)^D\int_1^2F_a(-v)\,dv,
\qquad u\ge0.
\tag{30}
$$

This statement is uniform over the coefficients of \(F_a\); it does not require a nonzero limiting value at \(u=0\). Its proof is to bound all coefficients of the polynomial \(F_a(-u)\) by its \(L^1([1,2])\) norm, which equals its ordinary integral because \(F_a(-u)\ge0\).

Using the uniform fixed moments of \(\mu_B\), equations (29)–(30) show

$$
Z_a\le
C\frac{W_a(0)Q_N(q_0)R_g}{g}
\int_1^2F_a(-v)\,dv.
\tag{31}
$$

Conversely, on \(1\le u\le2\), \(W_a(-u)\ge W_a(0)\), \(g+u\le2g\), and \(R_g-b_N(q(u))\ge cR_g\). The integral representation of \(Q_N\) gives
\(Q_N(q(u))\ge cQ_N(q_0)\) there: the logarithmic derivative of its positive integrand is bounded by \(C(N+1)\), while \(q(u)-q_0=O(a^{-1})\) and \(N/a\) stays bounded. Finally, the density of \(\mu_B\) on \([1,2]\) has a uniform positive lower bound. The same expression as the right side of (31), with a positive smaller constant, is therefore a lower bound for the portion of \(Z_a\) on \([1,2]\). This proves (28).

Return to the difference between (23) and (24). In addition to the bound in (25), their denominator factors satisfy

$$
\frac{g+u}{E+u}-\frac{\lambda-g}{\lambda-E}
\ge\frac{g-E}{E+u}.
\tag{32}
$$

Averaging only over \(u\in[1,2]\) and using (28) yields the stronger, pole-independent estimate

$$
\boxed{
\frac{r_a(E)}{r_a(g)}
-\frac{t_\lambda(E)}{t_\lambda(g)}
\ge
c\frac{A(E)}{A(g)}\frac{R_E}{R_g}
\frac{g-E}{E+2},
\qquad \lambda>B.
}
\tag{33}
$$

## The residual keeps its endpoint exponent

On the fixed-width source interval

$$
I_a=[g-2,g-1],
\tag{34}
$$

the ratio \(A(E)/A(g)\) is bounded below by a positive constant independent of large \(a\). Indeed, \(\Pi_B(E)/\Pi_B(g)\ge1\), \(P_N(v(E))/P_N(v(g))\ge1\), and the growing roots of \(P\) all lie at or above \(B\). Their contribution satisfies

$$
\frac{W_a(g)}{W_a(E)}
\ge\exp\!\left[-\frac{2(m+K)}{B-g}\right]\ge c>0.
\tag{35}
$$

The fixed factor \(F_a\) has a uniformly positive ratio there, by its already established separation from the retained source. Hence (33) gives

$$
M_*-M_\lambda
\ge\frac ca\mu_a(I_a),
\qquad\lambda>B.
\tag{36}
$$

The accepted scalar MWK asymptotic supplies

$$
\mu_a(I_a)=
\exp[(4\pi\sqrt\kappa+o(1))a],
\qquad
M_*=\exp[(4\pi\sqrt\kappa+o(1))a].
\tag{37}
$$

All estimates here are uniform over the entire pole range. Since \(0<M_\lambda<M_*\), equations (36)–(37) prove

$$
\boxed{
M-M_\lambda
=\exp[(4\pi\sqrt\kappa+o(1))a]>0
\quad(\lambda>B).
}
\tag{38}
$$

The rounding error of at most \(1/2\) is negligible in this estimate.

The same endpoint interval proves

$$
M_\lambda=\exp[(4\pi\sqrt\kappa+o(1))a]
\quad(\lambda>B),
\tag{39}
$$

uniformly: on \(I_a\), the ratio in (24) is bounded below by a positive constant, while its integral is at most \(M_*\) by (25).

Let \(d_k^{\mathrm{clear}}\) be the coefficient of the same scalar clearing measure with \(M=0\), under the same raw transport. Whenever \(P(E_k)\ne0\), (17) gives

$$
\frac{|d_k(M)|}{|d_k^{\mathrm{clear}}|}
=\frac{M-M_{E_k}}{M_{E_k}}.
\tag{40}
$$

Consequently,

$$
\boxed{
\sup_{\substack{k\ge1\\P(E_k)\ne0}}
\left|
\frac1a\log
\frac{|d_k(M)|}{|d_k^{\mathrm{clear}}|}
\right|
\longrightarrow0.
}
\tag{41}
$$

This comparison also applies to any positively weighted coefficient norm for which the sums are finite: the multiplicative bounds are uniform on the entire sequence, and exact zeros of \(P(E_k)\) occur in both coefficient families. In particular, adding the scalar cut-cancelling multiplicity does not improve the natural diagonal sample cost by an exponential factor.

The remaining signs are explicit:

$$
\operatorname{sgn}d_k(M)
=(-1)^N
\operatorname{sgn}\!\left(\frac{P(E_k)}{\Pi_B'(E_k)}\right)
\quad\text{when }P(E_k)\ne0.
\tag{42}
$$

They can still participate in cancellation against actual response values in the full signed sum. Equations (38)–(42) do not exclude that mechanism, and they do not give a lower bound for the inverse energy. They show that it cannot be replaced by an assertion that the scalar cut constraint already makes the individual physical sample coefficients exponentially smaller.
