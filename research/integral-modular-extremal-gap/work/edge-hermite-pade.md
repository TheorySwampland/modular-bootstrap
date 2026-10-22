# Edge Hermite Padé and the turning injection

There are two exact ways to impose interpolation at the spectral edge on the actual discrete Padé problem. At fixed numerator and denominator degree, \(h\) edge conditions cost \(h\) target conditions and remove the edge-value part of the first turning injection; its target Cauchy term remains nonzero. Taylor deflation instead enlarges the numerator degree by \(h\), retains all \(2m+1\) target conditions for a positive transformed Stieltjes function, and removes both parts of the first \(h\) additional turning injections.

Both constructions exist for the actual infinite discrete measure. Their projection identities are finite-degree identities, so they also hold when \(h\) grows linearly with the charge, subject to the explicit degree budgets below. No old limiting zero measure is used for the new measure with an edge weight.

The [entry](../ENTRY.md) was read in full. The inputs are the exact weighted Padé argument in [resolvent-orthogonality.md](resolvent-orthogonality.md), the genuine radial recurrence in [radial-paired-evolution.md](radial-paired-evolution.md), and the projected divided difference in [radial-transfer-cut.md](radial-transfer-cut.md). The source, entire physical window, and signed source functional are retained. A target-box or inverse-energy bound for these new constructions is not proved here.

## Actual spectral setting

At a fixed charge \(a\), let

$$
F_a(z)=\int\frac{d\mu_a(p)}{p-z},\qquad
\mu_a=\sum_{j\ge1}w_{j,a}\delta_{s_{j,a}},\qquad
s_{1,a}>p_0=\frac{21}{5},\qquad w_{j,a}>0.
\tag{1}
$$

The accepted node theorem supplies

$$
s_{1,a}-p_0\ge ca^{-2},\qquad
\int\frac{d\mu_a(p)}{1+p}<\infty.
\tag{2}
$$

In particular, all derivatives of \(F_a\) at \(p_0\) are finite at every fixed \(a\). Their size need not be uniform as \(a\to\infty\).

Use the original positive target weight

$$
d\varrho_a(u)=L_a(u)(q_a-u)\,du,\qquad -1\le u\le1.
\tag{3}
$$

The finite factors \(L_a\) and \(q_a-u\) are positive on this target. Throughout the note, numerator and denominator degrees refer to polynomials in \(z\).

## Fixed-type mixed interpolation

Fix integers \(m\ge0\) and \(0\le h\le2m+1\). There is a unique pair \(Q_{m,h},A_{m,h}\), with \(Q_{m,h}\) monic of degree \(m\) and \(\deg A_{m,h}\le m\), such that, for \(E_{m,h}=Q_{m,h}F_a-A_{m,h}\),

$$
\begin{aligned}
E_{m,h}^{(j)}(p_0)&=0,\qquad 0\le j<h,\\
\int_{-1}^1E_{m,h}(u)P(u)\,d\varrho_a(u)&=0,
\qquad \deg P\le2m-h.
\end{aligned}
\tag{4}
$$

For \(h=2m+1\), the target condition is empty. Write

$$
\ell=2m+1-h,\qquad
W_{m,h}(z)=\prod_{j=1}^{\ell}(z-x_{j,a}),\qquad
V_{m,h}(z)=(z-p_0)^hW_{m,h}(z).
\tag{5}
$$

There are exactly \(\ell\) simple target zeros \(x_{j,a}\in(-1,1)\), while \(p_0\) is a zero of exact order \(h\). Every zero of \(Q_{m,h}\) is simple and lies strictly above \(s_{1,a}\). The exact spectral orthogonality and positive square are

$$
\boxed{
\int Q_{m,h}(p)P(p)\frac{d\mu_a(p)}{V_{m,h}(p)}=0
\quad(\deg P\le m-1),
}
\tag{6}
$$

$$
\boxed{
F_a(z)-\frac{A_{m,h}(z)}{Q_{m,h}(z)}
=\frac{V_{m,h}(z)}{Q_{m,h}(z)^2}
\int\frac{Q_{m,h}(p)^2}{(p-z)V_{m,h}(p)}\,d\mu_a(p).
}
\tag{7}
$$

The measure in (6) is positive, since every spectral point exceeds \(p_0>1\). Its complete discrete support is retained. For every real source point \(z<-1\), the error in (7) is negative: the total degree of \(V_{m,h}\) is the odd number \(2m+1\), independently of \(h\).

To prove existence, the \(h\) Hermite conditions and \(2m-h+1\) target conditions form \(2m+1\) homogeneous linear equations in \(2m+2\) coefficients. A nonzero solution exists. Its error has at least \(\ell\) target sign changes. Choose that many zeros, and interpolate \(Q(z)/(p-z)\) at those points and with multiplicity \(h\) at \(p_0\). The Hermite interpolation remainder gives

$$
\frac{Q(z)F_a(z)-A(z)}{V_{m,h}(z)}
=\int\frac{Q(p)}{(p-z)V_{m,h}(p)}\,d\mu_a(p).
\tag{8}
$$

All interpolation data are integrable. At infinity they are \(O((1+p)^{-1})\), while the repeated node \(p_0\) has a strictly positive distance from the actual support for fixed \(a\). Thus no divergent polynomial moments are separated in deriving (8).

Since \(\deg V_{m,h}=2m+1\), expansion at negative infinity gives the same \(m\) spectral orthogonality conditions as in the original Padé proof. Positivity forces \(\deg Q=m\), real simple spectral zeros, and uniqueness after monic normalization. Replacing one factor \(Q(z)\) by \(Q(p)\) in (8) proves (7). Its positive integral shows that the selected target zeros are all the target zeros and that the edge order is exactly \(h\).

These are the maximal \(2m+1-h\) target conditions compatible with type \((m,m)\) and the \(h\) edge conditions. In the original transport, the weighted error

$$
e(z)=\frac{q_a-z}{4\pi a}
\left(F_a(z)-\frac{A_{m,h}(z)}{Q_{m,h}(z)}\right),
\qquad D_0=L_aQ_{m,h},
\tag{9}
$$

satisfies ordinary target orthogonality only through degree \(2m-h\). Consequently the unchanged full polynomial module with

$$
T=\mathcal P_\Lambda(t)t^K,\qquad D=TD_0,\qquad
n=m+\deg L_a+2K+68
\tag{10}
$$

requires the finite-degree budget

$$
m\ge4K+h+\deg L_a+135.
\tag{11}
$$

For \(m/a\to\lambda\), \(K/a\to\rho\), \(h/a\to\eta\), strict \(\lambda>4\rho+\eta\) is sufficient for (11).

## What fixed-type interpolation removes

For a function \(f\) analytic at \(p_0\), define its repeated divided difference

$$
H_j[f](z)=
\frac{f(z)-\sum_{r=0}^{j-1}f^{(r)}(p_0)(z-p_0)^r/r!}
{(z-p_0)^j},\qquad j\ge1.
\tag{12}
$$

Let \(r_1^{\mathrm P}=r_1-e\) be the corresponding rational model of the genuine logarithmic parameter derivative. Assume that \(D_0r_1^{\mathrm P}\) has degree at most \(n\), and that \(D_0e\) is orthogonal through degree \(n\). Put

$$
\begin{aligned}
\mathscr L_{D_0}f&=f-\frac{\Pi_n(D_0f)}{D_0},\\
\mathcal K_n(p,z)&=\frac1{z-p}
-\Pi_n\!\left(\frac1{\,\cdot-p}\right)(z),\\
\mathcal I_j&=\int_{-1}^1\frac{D_0(u)e(u)}{(u-p_0)^j}\,du.
\end{aligned}
\tag{13}
$$

Differentiating the exact simple divided-difference identity \(j-1\) times in its exterior point gives

$$
\begin{aligned}
\mathscr L_{D_0}H_j[r_1](z)
={}&\frac{e(z)}{(z-p_0)^j}\\
&-\frac1{D_0(z)}
\sum_{r=0}^{j-1}
\frac{(D_0e)^{(r)}(p_0)}{r!}
\frac{\partial_p^{j-1-r}\mathcal K_n(p,z)|_{p=p_0}}
{(j-1-r)!}\\
&-\frac1{D_0(z)}
\sum_{r=0}^{j-1}
\frac{\partial_p^rK_n(z,p)|_{p=p_0}}{r!}
\mathcal I_{j-r}.
\end{aligned}
\tag{14}
$$

For the fixed-type construction, \(e\) vanishes to order \(h\), so the middle line is zero whenever \(j\le h\). Its first nonzero edge term occurs at \(j=h+1\) and is

$$
-\frac{D_0(p_0)e^{(h)}(p_0)}{h!D_0(z)}
\mathcal K_n(p_0,z).
\tag{15}
$$

The last line of (14) is not zero. To see this without an asymptotic assumption, let

$$
\begin{aligned}
I(z)&=\int\frac{Q_{m,h}(p)^2}
{(p-z)V_{m,h}(p)}\,d\mu_a(p),\\
\omega_h(u)&=
\frac{L_a(u)(q_a-u)(p_0-u)^hI(u)}{|Q_{m,h}(u)|}>0.
\end{aligned}
\tag{16}
$$

The polynomial \(W_{m,h}\) is the monic degree-\(\ell\) orthogonal polynomial for \(\omega_h(u)\,du\), and

$$
D_0(u)e(u)=\frac{(-1)^{m+h}}{4\pi a}
W_{m,h}(u)\omega_h(u).
\tag{17}
$$

Its first Cauchy moment has the strictly nonzero square formula

$$
\boxed{
\mathcal I_1=
\frac{(-1)^{m+h+1}}{4\pi a\,W_{m,h}(p_0)}
\int_{-1}^1\frac{W_{m,h}(u)^2\omega_h(u)}{p_0-u}\,du\ne0.
}
\tag{18}
$$

More generally \(\operatorname{sgn}\mathcal I_j=(-1)^{m+h+j}\). Indeed, for \(p>1\), the positive function

$$
\frac1{W_{m,h}(p)}
\int_{-1}^1\frac{W_{m,h}(u)^2\omega_h(u)}{p-u}\,du
\tag{19}
$$

is strictly completely monotone; differentiate its Cauchy identity \(j-1\) times and use \(\partial_p^{j-1}(u-p)^{-1}/(j-1)!=(u-p)^{-j}\).

Thus \(h\ge1\) removes the old \(e(p_0)\mathcal K_n\) term, but the first projected divided difference remains

$$
\mathscr L_{D_0}H_1[r_1](z)
=\frac{e(z)}{z-p_0}
-\frac{K_n(z,p_0)}{D_0(z)}\mathcal I_1.
\tag{20}
$$

The target Cauchy square has not been eliminated by merely prescribing edge derivatives.

## Taylor deflation with full target orthogonality

There is a different positive construction that kills both finite-rank terms in (14). For any integer \(h\ge0\), write the exact Taylor identity

$$
\begin{aligned}
F_a(z)&=T_{h-1}(z)+(z-p_0)^hF_{a,h}(z),\\
T_{h-1}(z)&=\sum_{j=0}^{h-1}
(z-p_0)^j\int\frac{d\mu_a(p)}{(p-p_0)^{j+1}},\\
F_{a,h}(z)&=\int\frac{d\mu_{a,h}(p)}{p-z},\qquad
d\mu_{a,h}(p)=\frac{d\mu_a(p)}{(p-p_0)^h}.
\end{aligned}
\tag{21}
$$

For \(h=0\), the Taylor polynomial is empty and \(\mu_{a,0}=\mu_a\). For every finite \(a,h\), \(\mu_{a,h}\) is a positive measure on exactly the original spectral nodes, obeying \(\int(1+p)^{-1}d\mu_{a,h}<\infty\). The first-node distance in (2) is retained explicitly; no continuous edge density replaces the discrete measure.

Apply the original weighted type-\((m,m)\) theorem to \(F_{a,h}\), using the unchanged target weight (3). Denote its pair by \(\widehat Q,\widehat A\), its degree-\((2m+1)\) target polynomial by \(\widehat W\), and set

$$
\begin{aligned}
\widehat R_{m,h}(z)
&=T_{h-1}(z)+(z-p_0)^h\frac{\widehat A(z)}{\widehat Q(z)},\\
\widehat N_{m,h}(z)
&=T_{h-1}(z)\widehat Q(z)+(z-p_0)^h\widehat A(z).
\end{aligned}
\tag{22}
$$

Here \(\deg\widehat N_{m,h}\le m+h\). In general this is \(m+h\), not \(m+h-1\): the original weighted approximant can have a numerator of degree \(m\). It is the maximal-condition type-\((m+h,m)\) construction with \(h\) edge conditions and \(2m+1\) target conditions for the deflated error. Equivalently, its target conditions use the positive weight \((p_0-u)^{-h}d\varrho_a(u)\) for the original error.

Its exact error is

$$
\boxed{
F_a(z)-\widehat R_{m,h}(z)
=\frac{(z-p_0)^h\widehat W(z)}{\widehat Q(z)^2}
\int\frac{\widehat Q(p)^2}
{(p-z)\widehat W(p)(p-p_0)^h}\,d\mu_a(p).
}
\tag{23}
$$

All denominator zeros again lie strictly above the first actual spectral node. The edge order is exactly \(h\). On the real retained source the sign of (23) is \((-1)^{h+1}\), so the parity of \(h\) changes its overall sign but introduces no rowwise cancellation.

Define the rational logarithmic-derivative model by replacing \(F_a\) with \(\widehat R_{m,h}\) in the original formula for \(r_1\). Its error factors exactly as

$$
\begin{aligned}
e(z)&=(z-p_0)^h e_h(z),\\
e_h(z)&=\frac{q_a-z}{4\pi a}
\left(F_{a,h}(z)-\frac{\widehat A(z)}{\widehat Q(z)}\right),\qquad
D_0=L_a\widehat Q,\\
\int_{-1}^1P(u)D_0(u)e_h(u)\,du&=0
\qquad(\deg P\le2m).
\end{aligned}
\tag{24}
$$

In particular, for \(1\le j\le h\),

$$
\mathcal I_j
=\int_{-1}^1(u-p_0)^{h-j}D_0(u)e_h(u)\,du=0
\quad\text{provided }h-j\le2m.
\tag{25}
$$

The budgets below imply this proviso. Both sums in (14) now vanish through order \(h\), and therefore

$$
\boxed{
\mathscr L_{D_0}H_j[r_1](z)
=\frac{e(z)}{(z-p_0)^j},\qquad 1\le j\le h.
}
\tag{26}
$$

The first surviving target moment is
\(\mathcal I_{h+1}=\int D_0e_h/(u-p_0)\,du\), which has the original nonzero positive-square formula for the new measure \(\mu_{a,h}\). Similarly \(e^{(h)}(p_0)/h!=e_h(p_0)>0\). Thus both mechanisms first return at the next divided-difference order.

## Exact module and full jet budget

Keep \(T=\mathcal P_\Lambda t^K\) and \(D=TD_0\). For the original polynomial module

$$
\frac{A+Br_1}{T},\qquad \deg A,\deg B\le2K+67,
\tag{27}
$$

take projection degree

$$
n_h=m+\deg L_a+2K+h+68.
\tag{28}
$$

The rational model multiplied by \(D_0\) is a polynomial of degree at most \(n_h\). Its remaining term is
\(B(z)(z-p_0)^hD_0(z)e_h(z)\). Hence the exact module identity is preserved if

$$
\boxed{
m\ge4K+2h+\deg L_a+135.
}
\tag{29}
$$

Under this finite-degree condition,

$$
\mathscr L_D\!\left(\frac{A+Br_1}{T}\right)
=\frac BT e.
\tag{30}
$$

The two \(h\)-costs in (29) have different origins: one enlarges the rational-model numerator, and one is the polynomial factor multiplying the orthogonal error.

For the genuine scale jets \(r_k=a_k+b_kr_1\), the accepted balanced recurrence gives turning pole order at most \(k-1\) and the bounds

$$
a_k=O(t^{\lfloor k/2\rfloor}),\qquad
b_k=O(t^{\lceil k/2\rceil-1})
\quad(t\to\infty).
\tag{31}
$$

Because \(e\) has an edge zero of order \(h\), the product

$$
C_k(z)=(z-p_0)^hT(z)b_k(z)
\tag{32}
$$

is a polynomial for every \(k\le K+h+1\). The rational Padé model
\(D_0(Ta_k+Tb_kr_1^{\mathrm P})\) also has no turning pole: subtracting it from the analytic \(Dr_k\) leaves precisely \(D_0C_ke_h\). Its degree bounds are

$$
\begin{aligned}
\deg C_k&\le K+h+67+\lceil k/2\rceil,\\
\deg\left[D_0(Ta_k+Tb_kr_1^{\mathrm P})\right]
&\le m+\deg L_a+K+h+68+\lceil k/2\rceil.
\end{aligned}
\tag{33}
$$

Thus (28)–(29) give

$$
\boxed{
\mathscr L_Dr_k=b_ke,\qquad
0\le k\le\min(K+h+1,2K).
}
\tag{34}
$$

These coefficients do not vanish. The statement is that their only residual is the actual new Padé error times \(b_k\); the additional edge and target projection injections have disappeared.

There is no need to restrict \(h\le K\). To reproduce the entire enlarged jet block while also preserving (27), put

$$
q_{K,h}=\left\lceil\frac{K+h+1}{2}\right\rceil,\qquad
B_{K,h}=K+h+\max(K,q_{K,h}),\qquad
N_h=m+\deg L_a+B_{K,h}+68.
\tag{35}
$$

Every polynomial error multiplier in either the original module or the full jet block has degree at most \(B_{K,h}+67\), and every polynomial model has degree at most \(N_h\). Consequently

$$
\boxed{
m\ge2B_{K,h}+\deg L_a+135
\quad\Longrightarrow\quad
\mathscr L_Dr_k=b_ke
\quad(0\le k\le K+h+1),
}
\tag{36}
$$

where the projection in (36) uses degree \(N_h\). In linear scaling a sufficient budget is

$$
\boxed{
\lambda>\max(4\rho+2\eta,\,3\rho+3\eta),\qquad
\frac{N_h}{a}\longrightarrow
\lambda+\max(2\rho+\eta,\,\tfrac32(\rho+\eta)).
}
\tag{37}
$$

If only the jet block is required, the maximum with \(K\) in (35) can be omitted. A simple conservative alternative is projection degree \(m+\deg L_a+2K+2h+68\) and budget \(m\ge4K+4h+\deg L_a+135\). Both versions make \(h\sim\eta a\) legitimate without tying it to the old small value of \(K/a\).

The fixed augmentation \(A_a\) of degree at most \(69\), together with its \(140\) additional projection degrees, changes \(135\) to \(344\) in the displayed finite budgets. It changes none of their linear coefficients.

## First postponed injection and complete source

The next jet is \(k_*=K+h+2\). Its leading turning coefficient is fixed by the genuine Bessel recurrence:

$$
b_{k_*}(t)
=(35)_{K+h+1}(\Lambda t)^{-K-h-1}
+O(t^{-K-h}).
\tag{38}
$$

Consequently

$$
\begin{aligned}
(z-p_0)^hT(z)b_{k_*}(z)
&=C_{*,a}(z)+\frac{\chi_{K,h,a}}{z-p_0},\\
\chi_{K,h,a}
&=\mathcal P_\Lambda(0)
\frac{(35)_{K+h+1}}{\Lambda^{K+h+1}}
\left(\frac\beta d\right)^{h+1}\ne0.
\end{aligned}
\tag{39}
$$

Use the degree choice (35) with \(q_{K,h}\) replaced by \(\lceil(K+h+2)/2\rceil\), and its corresponding budget. This adds at most one projection degree and two orthogonality degrees. The exact first postponed residual is then

$$
\begin{aligned}
\mathscr L_Dr_{k_*}
=\frac1T\Bigg[ C_{*,a}e_h
+\chi_{K,h,a}\Bigg(&\frac{e_h(z)}{z-p_0}
-e_h(p_0)\frac{D_0(p_0)}{D_0(z)}\mathcal K_{N_h}(p_0,z)\\
&-\frac{K_{N_h}(z,p_0)}{D_0(z)}
\int_{-1}^1\frac{D_0(u)e_h(u)}{u-p_0}\,du\Bigg)\Bigg].
\end{aligned}
\tag{40}
$$

To derive (40), the rational model has one simple pole with residue
\(-\chi_{K,h,a}D_0(p_0)e_h(p_0)\). Subtract that pole, reproduce its polynomial part, and use ordinary orthogonality of \(D_0e_h\). The same positive-square mechanism has therefore returned for the transformed actual measure, after \(h\) additional jets.

Every identity above can be inserted directly into the full retained-source functional

$$
\mathcal B_a(\gamma)
=\sum_J\int v_{\beta a}(E)
\mathscr L_D\mathcal R_{\gamma,a}(\xi(E/a))
\,d\sigma_{>,J}(E).
\tag{41}
$$

Here \(\mathcal R_{\gamma,a}\) is the genuine physical-window ratio, and \(\sigma_>\) retains the prescribed atom and the full MWK source on every spin row. The calculation changes its Padé construction and projection degree; it does not discard the entire wave or replace the signed source by a positive envelope.

For \(h\sim\eta a\), the weight \((p-p_0)^{-h}\) acts at actual nodes whose first distance is only of order \(a^{-2}\). Thus the old coupled measure \(\tau\), the old edge-error exponent, and the old continuous norm comparison cannot be imported without a new argument. The exact square (23), the cancellation block (36), and the remaining actual discrete kernel (40) identify the quantities that such an argument must control.
