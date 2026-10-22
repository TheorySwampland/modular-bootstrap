# A strict window gap for the causal donor

The integer-row causal donor is exponentially smaller than its nonnegative scalar source when paired with any fixed smaller radial window at cutoff \(\gamma a\), where \(.276<\gamma<.36\). The estimate retains the actual source's weighted moment. It does not replace that source by its uniform density envelope.

The comparison is uniform in every donor spin, and applies to every fixed finite radial-jet construction. Its exact limiting gap is

$$
\begin{aligned}
\Delta_\gamma=4\pi\bigl[&\sqrt{\gamma(\gamma-.18)}
-\sqrt{\gamma(\gamma-.2571)}\\
&-\sqrt{.0648}+\sqrt{.037044}\bigr]
>\frac23(.36-\gamma)>0.
\end{aligned}
\tag{1}
$$

The full-spin causal kernel also has a sharper proper-time exponent, derived below. The coarser exponent \(4\pi T\) already proves (1).

The [entry](../ENTRY.md) was read in full. The source, donor and exact integer-row operator are those of [integer window repair](integer-window-repair.md), and the fixed-jet extension is from [finite radial window jet](finite-radial-window-jet.md). No inverse-energy conclusion or lower bound on the size of the actual deficit is added here.

## Exact row kernel

Use \(h=1/2\) and wave constant \(\lambda=4\pi\). The positive measures

$$
H_b(dT)=\delta_b(dT)
+\mathbf1_{T>b}
\frac{\lambda b I_1(\lambda\sqrt{T^2-b^2})}
{\sqrt{T^2-b^2}}\,dT
\tag{2}
$$

have Laplace transform \(e^{-b\sqrt{s^2-\lambda^2}}\), so

$$
H_b*H_c=H_{b+c}.
\tag{3}
$$

The causal inverse in the cited construction is
\(G_{1,J}=-\sum_{m\ge0}H_{h(|J|+2m+1)}\). For every fixed positive integer \(N\), its convolution power has the exact expansion

$$
\boxed{\displaystyle
G_{N,J}=(-1)^N\sum_{m\ge0}
\binom{N+m+|J|-1}{N-1}
\binom{N+m-1}{N-1}
H_{h(N+|J|+2m)}.
}
\tag{4}
$$

To verify the coefficient, put \(z=e^{-h\sqrt{s^2-\lambda^2}}\). The row Fourier transform of \(-G_1\) is

$$
\frac{z}{(1-ze^{i\theta})(1-ze^{-i\theta})}.
$$

Its \(N\)-th power is expanded by the ordinary binomial series. On row \(J\ge0\), the two indices are \(m+J\) and \(m\), giving (4); symmetry handles negative rows. Each bounded time interval contains only finitely many terms, so (3) or uniqueness of the Laplace transform justifies the measure identity directly. For \(N=98\), all terms are positive. For odd \(N\), the array has the single overall negative sign; its total variation is the positive sum in (4).

Let \(b_0=h(N+|J|)\). The atoms occur at \(b_0+2hm\), with the displayed polynomial coefficients. The continuous part obeys

$$
\boxed{\displaystyle
\left|\frac{dG_{N,J}^{\rm cont}}{dT}(T)\right|
\le C_N(1+T)^{2N}
\exp\!\left[4\pi\sqrt{T^2-h^2(N+|J|)^2}\right]
\quad(T\ge b_0).
}
\tag{5}
$$

Indeed, each binomial product is at most \(C_N(1+T)^{2N-2}\), there are \(O(1+T)\) terms, and

$$
\frac{I_1(u)}u\le\frac12 I_0(u)\le\frac12e^u
$$

bounds each density in (2) by a fixed constant times \((1+T)e^{4\pi\sqrt{T^2-b^2}}\). This expression decreases with \(b\) at the exponential scale, and \(b\ge b_0\). The estimate includes the finite endpoint limit of the density; the point masses remain separate.

In particular, for \(T=at\), \(J=aj\), the upper exponential rate is

$$
4\pi\sqrt{t^2-j^2/4},\qquad |j|/2\le t.
\tag{6}
$$

The exact finite \(N\) delay in (5) can only reduce this upper rate. The atomic coefficients have zero exponential rate and satisfy the same upper bound on their support. A useful consequence, also retaining the atoms, is

$$
\sum_J\int_{[0,T]}e^{-4\pi t}\,|G_{N,J}|(dt)
\le C_N(1+T)^{2N+2}.
\tag{7}
$$

## The physical source and donor cone

Keep

$$
\beta=.36,\quad\kappa=.15,\quad
r_\kappa=\sqrt{\beta(\beta-\kappa)},\quad
r_-=\sqrt{\beta(\beta-.18)},\quad r_d=.7r_\kappa.
\tag{8}
$$

The actual scalar measure \(\mu\ge0\) is supported on
\([r_-a,r_\kappa a]\), with bounded ordinary density \(f\). It can vanish and need not be smooth. Write the fixed causal construction as

$$
W=G_N*(R^{-m}\mu),\qquad
\nu=-R^m[K^N,\chi]W,\qquad y=\mu-\nu.
\tag{9}
$$

For the original repair, \((N,m)=(98,65)\). For a fixed radial jet, use the corresponding fixed \(N,m\) from the cited note. The donor lies on
\(|R-r_da|\le Nh+1\).

Let \(L_N(d\zeta,k)\) be the finite convolution measure of \(K^N\), so

$$
|\zeta|+h|k|\le Nh.
\tag{10}
$$

A contribution from source point \((R_0,0)\) first travels under \(G_N\) to \((R_0-T,j')\), and then under \(L_N\) to

$$
R=R_0-T+\zeta,\qquad J=j'+k.
$$

Its causal delay is \(T\ge h(|j'|+N)\). Consequently the final point satisfies the exact cone inequality

$$
\boxed{h|J|\le R_0-R.}
\tag{11}
$$

The finite propagation width has not enlarged the final cone: its displacement is paid by the causal delay. The cutoff commutator only multiplies this contribution by
\(\chi(R_0-T)-\chi(R)\), whose magnitude is at most one and which confines the output to the donor slab. The factor \(R^m/R_0^m\) is bounded there for sufficiently large \(a\).

In scaled coordinates \(r=R/a\), \(j=J/a\), the physical energy is

$$
e=E/a=\beta+(j^2/4-r^2)/\beta.
\tag{12}
$$

The largest limiting donor energy allowed by (11) is \(.276\). Thus every fixed \(\gamma\in(.276,\beta)\) lies above all source and donor energies once \(a\) is large.

## A sharp uniform phase comparison

The radial window normalized by \(e^{4\pi\gamma a}\) has positive interior phase

$$
S_\gamma(r,j)
=4\pi\sqrt{\gamma(\gamma-\beta)
+(\gamma/\beta)(r^2-j^2/4)}
=4\pi\sqrt{\gamma(\gamma-e)}.
\tag{13}
$$

For fixed \(r_0,r\), both \(S_\gamma(r,j)\) and
\(4\pi\sqrt{(r_0-r)^2-j^2/4}\) decrease with \(|j|\) throughout the physical donor cone. Therefore the largest sum occurs at \(j=0\), and

$$
S_\gamma(r,j)
+4\pi\sqrt{(r_0-r)^2-j^2/4}
\le S_\gamma(r,0)+4\pi(r_0-r).
\tag{14}
$$

The same right side also bounds the expression using the coarser growth \(4\pi(r_0-r)\) in place of the square root.

For scalar points in the relevant radial interval,

$$
\frac{d}{dr}S_\gamma(r,0)
=4\pi\sqrt{\frac\gamma\beta}
\frac r{\sqrt{r^2-\beta(\beta-\gamma)}}>4\pi.
\tag{15}
$$

The inequality follows from \(r<\beta\). This derivative decreases with \(r\), so its excess over \(4\pi\) is at least

$$
d_\gamma=4\pi\left[
\sqrt{\frac{\gamma(\beta-\kappa)}{\beta(\gamma-\kappa)}}-1
\right]>0.
\tag{16}
$$

It follows that the smallest nominal scalar gap over all source points occurs at \(r_0=r_-\), and is exactly

$$
\Delta_\gamma
=S_\gamma(r_-,0)-S_\gamma(r_d,0)-4\pi(r_--r_d),
\tag{17}
$$

which is (1). Equality in this limiting comparison occurs at the smallest source radius, the nominal donor radius and zero spin. In particular the full-spin proper-time refinement does not change the worst gap.

Here is a purely elementary lower bound for the gap. For \(\gamma>.276\), the square-root ratio in (16) is less than \(8/7\), because its square is at most \(23/18<64/49\). Rationalizing (16), using \(\pi>3\), and enlarging \(\gamma-\kappa\) to \(\beta-\kappa\), gives

$$
d_\gamma>
\frac{12\kappa(\beta-\gamma)}
{\beta(\beta-\kappa)(1+8/7)}
=\frac{100}{9}(\beta-\gamma).
$$

Also \(r_->.254\), \(r_d<.193\), and hence \(r_--r_d>.06\), by direct rational square comparisons. Thus

$$
\Delta_\gamma\ge d_\gamma(r_--r_d)
>\frac23(\beta-\gamma).
\tag{18}
$$

On the actual fixed-width donor slab, (14)–(17) consequently give

$$
S_\gamma(R/a,J/a)+4\pi(R_0-R)/a
\le S_\gamma(R_0/a,0)-\Delta_\gamma+O_{\gamma,N}(a^{-1}).
\tag{19}
$$

All radicals remain a fixed distance from zero for the specified fixed \(\gamma\). Therefore the slab error in the exponential is a fixed multiplicative constant, not a lost rate.

## The actual weighted source moment

For the signed donor measure in (9), the comparison is

$$
\boxed{\displaystyle
\sum_J\int e^{aS_\gamma(R/a,J/a)}\,d|\nu_J|(R)
\le\operatorname{poly}_{\gamma,N,m}(a)e^{-a\Delta_\gamma}
\int e^{aS_\gamma(R_0/a,0)}\,d\mu(R_0).
}
\tag{20}
$$

To prove it, expand the commutator in (9), take the absolute value of the finite kernel \(L_N\), and use the positive measure \(|G_N|\). For each source point, the output weight in (19) is at most its source weight times
\(e^{-a\Delta_\gamma+O(1)}e^{-4\pi(R_0-R)}\). Since
\(R_0-R=T-\zeta\), this last factor is
\(e^{-4\pi T}e^{4\pi\zeta}\). The second factor is bounded on (10), and (7) gives a polynomial bound for the first factor integrated against the complete causal measure. Only times \(T=O(a)\) can reach the donor slab. The ratio \(R^m/R_0^m\), the cutoff difference and the total variation of \(L_N\) introduce no charge exponent. Tonelli's theorem then proves (20), with the original \(\mu\) weighted point by point. This argument includes all translation atoms in (4).

There is a corresponding pointwise statement for the actual bounded source density:

$$
\boxed{\displaystyle
\mathop{\rm ess\,sup}_{R,J}
 e^{aS_\gamma(R/a,J/a)}|\nu_J(R)|
\le\operatorname{poly}_{\gamma,N,m}(a)e^{-a\Delta_\gamma}
\mathop{\rm ess\,sup}_{R_0}
 e^{aS_\gamma(R_0/a,0)}f(R_0).
}
\tag{21}
$$

The proof uses the same pointwise source-output comparison inside the convolution and (7). For a general bounded \(f\), the right side of (21) cannot be replaced automatically by its weighted \(L^1\) moment: the causal kernel contains atoms which evaluate translated values of \(f\), and arbitrarily narrow bounded spikes have arbitrarily small mass. Formula (20) is the moment-preserving statement needed for integrated window pairings; it requires no unproved regularity of the actual deficit.

## Exponential total variation

The same sourcewise commutator argument also gives the endpoint estimate

$$
\boxed{\displaystyle
\sum_J\int e^{4\pi R}\,d|\nu_J|(R)
\le\operatorname{poly}_{N,m}(a)
\int e^{4\pi R_0}\,d\mu(R_0).
}
\tag{21a}
$$

Indeed, the output-to-source weight ratio is exactly
\(e^{-4\pi T}e^{4\pi\zeta}\). Apply (7) and the finite weighted total variation of \(L_N\). The additional multiplier \((R/R_0)^m\) is at most one on every contribution, by (11).

For every fixed \(q>4\pi\), an even stronger bound has a constant independent of the charge:

$$
\boxed{\displaystyle
\sum_J\int e^{qR}\,d|\nu_J|(R)
\le C_{q,N}\int e^{qR_0}\,d\mu(R_0).
}
\tag{21b}
$$

For example, a valid constant is

$$
\begin{aligned}
C_{q,N}
&=\left(\sum_k\int e^{q\zeta}|L_N|(d\zeta,k)\right)
\left[2\cosh\!\left(h\sqrt{q^2-(4\pi)^2}\right)-2\right]^{-N}.
\end{aligned}
\tag{21c}
$$

The second factor is the exact value of
\(\sum_J\int_0^\infty e^{-qT}|G_{N,J}|(dT)\), obtained by setting the row Fourier variable to zero in (4). The first factor is finite because \(L_N\) has fixed compact support. Thus (21b) requires no endpoint propagation estimate and no replacement of the actual source by its supremum.

In these constructions \(N>m\), so the endpoint signed moment is actually preserved:

$$
\int e^{4\pi R}\,d\nu=\int e^{4\pi R}\,d\mu.
\tag{21d}
$$

The operator \(K\) kills the spin-independent plane wave \(e^{4\pi R}\) and lowers the polynomial degree multiplying it. Hence \(K^N(R^m e^{4\pi R})=0\); pair this identity with the compact function \(\chi W\) in (9). In particular, a negative charge exponent in the endpoint total-variation comparison is not available for a nonzero source. All identities and bounds in this section apply to every fixed radial jet as well.

## The complete dual column

Let \(V_\gamma(E,J)=v_{\gamma a}(E)\) be the original adjacent-order, zero-origin radial window, and compress it at the outer band \(\Omega_{\beta a}\):

$$
F_\gamma=\mathbf1_{\Omega_{\beta a}}V_\gamma,\qquad
q_\gamma=-RF_\gamma
=V_\gamma+R(\mathbf1_{\Omega_{\beta a}^c}V_\gamma).
\tag{22}
$$

The fixed-order positive Bessel asymptotic gives, on the entire source and donor support,

$$
\operatorname{poly}(a)^{-1}e^{-4\pi\gamma a+aS_\gamma(r,j)}
\le V_\gamma(E,J)
\le\operatorname{poly}(a)e^{-4\pi\gamma a+aS_\gamma(r,j)}.
\tag{23}
$$

The actual scalar-origin correction is already part of this window. The supports here lie a fixed scaled distance from zero and from its turning energy \(\gamma a\), so its leading coefficient is strictly positive and uniformly bounded away from zero after the displayed polynomial normalization.

Outside \(\Omega_{\beta a}\), one has \(E\ge\beta a>\gamma a\). The accepted complete weighted tail estimate and physical kernel-column bound therefore give

$$
|q_\gamma-V_\gamma|
\le\operatorname{poly}(a)e^{-4\pi\gamma a}
\tag{24}
$$

on all source and donor rows. The minimum of (13) there is strictly positive. Equations (23) and (24) prove \(q_\gamma/V_\gamma\to1\) uniformly. Thus both actual columns are positive there for sufficiently large \(a\), and (20) implies

$$
\boxed{\displaystyle
\int q_\gamma\,d|\nu|
\le\operatorname{poly}(a)e^{-a\Delta_\gamma}
\int q_\gamma\,d\mu,
\qquad
\int V_\gamma\,d|\nu|
\le\operatorname{poly}(a)e^{-a\Delta_\gamma}
\int V_\gamma\,d\mu.
}
\tag{25}
$$

In particular, for the actual response \(y=\mu-\nu\),

$$
\int q_\gamma\,dy
=\left[1+O\!\left(\operatorname{poly}(a)e^{-a\Delta_\gamma}\right)\right]
\int q_\gamma\,d\mu,
\tag{26}
$$

and the same identity holds with \(V_\gamma\). If \(\mu\ne0\), these pairings are strictly positive for sufficiently large \(a\). If \(\mu=0\), the construction and both sides vanish.

Every fixed radial-jet order changes only the fixed values \(N,m\), the propagation width and polynomial factors. The phase, gap (1), and actual weighted-moment conclusion (25) are unchanged. The exact cancellation at cutoff \(\beta a\) is consistent with this result: \(\Delta_\gamma\) tends to zero as \(\gamma\uparrow\beta\). A physical energy consequence additionally needs the source moment's size and the corresponding complete energy comparison.
