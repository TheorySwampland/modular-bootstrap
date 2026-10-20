# Positive mass forced by the full angular bound

Date: 2026-10-20. Status: an analytic uniform mass lower bound for the enlarged positive-shape class. The modular estimate retains the complete \(j\)-series. The scalar inputs come from the new [equilibrium scalar record](angular-equilibrium-scalar.json) and, for a stronger special case, weaker inequalities already contained in the saved [global scalar record](upper-global-scalar.json). Neither producer was run for this note. No shape search, angular cover, or new spectral bound is claimed.

**Theorem.** Suppose a nonzero positive shape measure satisfies the stationary equation and the weak primary angular inequality of [upper-global.md](upper-global.md) at a vacuum parameter \(899/1000\le v<1\). Then

\[
\boxed{N>\frac1{32000}.}
\tag{1}
\]

The bound is uniform over all compact shape supports in \(\{J+iB:B>0\}\), with no common bound on \(J\), \(B\), or the distance to the real axis. In particular, no sequence of such feasible measures can retain \(v\ge0.899\) while its total mass tends to zero. In the smaller parameter range \(v\ge0.9\), the stronger bound \(N>1/25000\) holds.

This answers the concentration alternative left by the global angular duals. Their positive mass coefficients force \(N\to0\) if their zero-mass scalar floors are approached, whereas (1) forbids that limit. The final section applies the result to the stronger witness in [angular-equilibrium.md](angular-equilibrium.md).

## Notation and inherited identity

Use the notation of [upper-global.md](upper-global.md):

\[
\begin{gathered}
s=v(1-v),\qquad
A_v=\frac{2+s}{1-s},\qquad
u=\frac{256(1-s)^3}{s^2},\\
r=\exp\left[-\pi\frac{K(v)}{K(1-v)}\right],\qquad
t=r^2,\qquad
\mathcal A=\frac{r}{(1+r)^2},\\
\kappa=\frac{4(2v-1)K(1-v)^2}{\pi^2},\qquad
b_v=\frac1{24}-\frac{\pi^2}{48(2v-1)K(v)^2}.
\end{gathered}
\tag{2}
\]

The distinction between \(A_v\) and \(\mathcal A\) is useful: the first normalizes stationarity, while the second normalizes the angular dual cost. For \(a=J+iB\), put

\[
R_a=\operatorname{Re}\frac1{a-u},\qquad
f_v(a)=A_vuR_a-1,\qquad
W_a(q)=D(q)^2(j(q)-a)(j(q)-\bar a).
\]

The measure has mass \(N\) and satisfies

\[
\int f_v\,d\nu=b_v,\qquad
\int[G_a(r,\cos(\phi/2))-48]\,d\nu(a)\le2
\quad(-\pi\le\phi\le\pi).
\tag{3}
\]

Define

\[
V_a(\phi)=\log|W_a(te^{i\phi})|-\log W_a(t),
\qquad K_0(\phi)=\frac1{1-\cos\phi}.
\]

The angular kernel and the previously established renormalized integral are

\[
G_a(r,\cos(\phi/2))
=\frac{V_a(\phi)}{\mathcal A(1-\cos(\phi/2))},
\qquad
I_a=\int_{-\pi}^{\pi}K_0(\phi)V_a(\phi)\,\frac{d\phi}{2\pi}.
\tag{4}
\]

Whenever \(t\le1/20000\), the full modular calculation in the cited note gives

\[
I_a\ge\kappa f_v(a)+\kappa+2(h_t-E_2(t)),
\qquad
h_t\ge\frac{3341}{3401},\quad E_2(t)\le1.
\tag{5}
\]

The new [equilibrium scalar record](angular-equilibrium-scalar.json) gives \(t(899/1000)<1/20000\). Since \(t(v)\) decreases, the full parameter range of the theorem therefore satisfies the required nome bound and inherits meromorphic univalence of \(j\) on \(|q|\le t\). Writing

\[
j(q)=q^{-1}+744+\sum_{n\ge1}c_nq^n,\qquad c_n\ge0,
\]

the quantity needed below obeys

\[
\beta_t:=\sum_{n\ge1}n c_nt^{n+1}\le\frac3{361}<1.
\tag{6}
\]

These are analytic full-series estimates, not truncated approximations.

## Positive localized kernel

For \(0<h<1\), set

\[
\rho=1-h,\qquad \sigma=1-h^2,\qquad
\alpha_\rho=\frac{2\rho}{1-\rho^2},
\]

and use the Poisson kernel

\[
P_\rho(\phi)=\frac{1-\rho^2}{1-2\rho\cos\phi+\rho^2}.
\]

The new renormalized angular weight is

\[
\boxed{
K_h(\phi)=K_0(\phi)-\alpha_\rho P_\rho(\phi)
+\alpha_\rho P_\sigma(\phi).
}
\tag{7}
\]

It is nonnegative because

\[
K_0-\alpha_\rho P_\rho
=\frac{h^2}
{(1-\cos\phi)(1-2\rho\cos\phi+\rho^2)}
\ge0.
\tag{8}
\]

The regular perturbation of \(K_0\) has integral zero. This matters near shapes approaching \(a=u\): the two Poisson averages cancel the otherwise unbounded normalization logarithm.

Define a finite positive dual measure by

\[
d\lambda_h(\phi)=\mathcal A(1-\cos(\phi/2))
K_h(\phi)\frac{d\phi}{2\pi},
\qquad L_h=\lambda_h([-\pi,\pi]).
\tag{9}
\]

For each fixed \(h\), its density extends continuously at zero. Logarithmic angular zeros remain integrable, just as for \(I_a\).

The cost tends to zero with \(h\). Indeed

\[
1-\cos(\phi/2)\le\frac12(1-\cos\phi)
\qquad(-\pi\le\phi\le\pi).
\]

Using (8), the normalization of the Poisson kernel, and
\(\int P_\sigma\cos\phi\,d\phi/(2\pi)=\sigma\), one obtains

\[
\begin{aligned}
\frac{L_h}{\mathcal A}
&\le\frac{h^2}{2(1-\rho^2)}
+\frac{\alpha_\rho}{2}(1-\sigma)\\
&=\frac{h(1+2\rho)}{2(1+\rho)}
<\frac34h.
\end{aligned}
\tag{10}
\]

The extra narrow Poisson kernel in (7) has width \(h^2\). Its cost therefore stays of order \(h\), despite its coefficient being of order \(1/h\).

## Uniform Poisson difference

For a shape \(a\), let

\[
\mathcal P_\rho(a)=
\int P_\rho(\phi)\log|W_a(te^{i\phi})|\frac{d\phi}{2\pi}.
\]

The key global bound is

\[
\boxed{
\mathcal P_\rho(a)-\mathcal P_\sigma(a)
\le2\log\frac1h+\frac1{25}
\quad(J\in\mathbb R,\ B>0).
}
\tag{11}
\]

First consider \(a\) outside the Jordan curve
\(\Gamma_t=j(\{|q|=t\})\). Univalence gives \(a=j(tz)\), \(|z|<1\). For \(|\zeta|\le1\),

\[
j(t\zeta)-j(tz)
=\frac{z-\zeta}{t\zeta z}F_z(\zeta),
\]

\[
F_z(\zeta)
=1-\sum_{n\ge1}c_nt^{n+1}\zeta z
\sum_{k=0}^{n-1}\zeta^kz^{n-1-k},
\qquad |F_z(\zeta)-1|\le\beta_t.
\tag{12}
\]

The factor \(F_z\) is analytic and zero-free on the closed disk. On \(|\zeta|=1\), constants independent of \(\zeta\) disappear from a difference of Poisson averages. The paired factors \(\zeta-z\), \(\zeta-\bar z\) contribute

\[
2\log\left|\frac{1-\rho z}{1-\sigma z}\right|
\le2\log\frac{1-\rho}{1-\sigma}
=2\log\frac1h.
\tag{13}
\]

For the inequality, the maximum of
\(|(1-\rho z)/(1-\sigma z)|\) on \(|z|\le1\) occurs at \(z=1\). This follows either from the maximum modulus principle and a direct boundary calculation, or by differentiating the squared ratio as a function of \(1-\cos(\arg z)\) on the unit circle.

The two zero-free factors in (12) contribute at most

\[
2\log\frac{1+\beta_t}{1-\beta_t}
\le\frac{4\beta_t}{1-\beta_t}.
\tag{14}
\]

This uses the Poisson identity for their analytic logarithms at the real points \(\rho,\sigma\).

To extend this root-factor bound to the bounded interior of \(\Gamma_t\), consider

\[
a\longmapsto
\int (P_\rho-P_\sigma)(\phi)
\left[\log|j(te^{i\phi})-a|
+\log|j(te^{i\phi})-\bar a|\right]\frac{d\phi}{2\pi}.
\tag{15}
\]

The function is harmonic in each component of the complement of \(\Gamma_t\). It is continuous across the curve because it is a logarithmic layer with a smooth density on a smooth Jordan curve. The paired expression may equivalently be written as twice the first logarithmic layer, by the conjugation symmetry and the even Poisson densities. Thus the harmonic maximum principle transfers the exterior boundary bound (13)–(14) to the entire bounded interior. This step handles shapes with no \(j\)-preimage inside the nome disk.

Finally, the \(D(q)^2\) factor contributes

\[
48\sum_{n\ge1}
\log\frac{1-(t\rho)^n}{1-(t\sigma)^n}
\le-48\sum_{n\ge1}\log(1-t^n)
\le\frac{48t}{(1-t)^2}.
\tag{16}
\]

The complete modular error therefore satisfies

\[
\frac{4\beta_t}{1-\beta_t}+\frac{48t}{(1-t)^2}
\le\frac6{179}
+\frac{48/20000}{(1-1/20000)^2}
<\frac1{25}.
\tag{17}
\]

Every comparison in (17) is rational. Equations (13)–(17) prove (11), uniformly over the whole upper shape half-plane.

## Mass inequality

Because the perturbation in (7) has zero integral, its action on the subtracted angular potential is exactly

\[
I_{a,h}:=\int K_hV_a\frac{d\phi}{2\pi}
=I_a-\alpha_\rho
[\mathcal P_\rho(a)-\mathcal P_\sigma(a)].
\]

Combining (5) and (11) gives

\[
I_{a,h}\ge
\kappa f_v(a)+\kappa+2(h_t-E_2(t))
-\alpha_\rho\left[2\log(1/h)+\frac1{25}\right].
\tag{18}
\]

Integration of the full angular bound (3) against the positive measure (9) gives
\(\int I_{a,h}\,d\nu\le(2+48N)L_h\). Stationarity therefore implies the exact necessary inequality

\[
\begin{aligned}
\kappa b_v
\le{}&2L_h\\
&+\left\{
\alpha_\rho[2\log(1/h)+1/25]
+48L_h-\kappa+2(E_2(t)-h_t)
\right\}N.
\end{aligned}
\tag{19}
\]

Discarding the favorable term \(-\kappa N\), and using (5) and (10), produces the simpler explicit bound

\[
\boxed{
\kappa b_v
<
\frac32\mathcal A h+
\left\{
\frac{2(1-h)}{h(2-h)}
\left[2\log(1/h)+\frac1{25}\right]
+36\mathcal A h+\frac{120}{3401}
\right\}N.
}
\tag{20}
\]

In particular, when \(\kappa b_v>(3/2)\mathcal A h\),

\[
N>
\frac{\kappa b_v-(3/2)\mathcal A h}
{
\dfrac{2(1-h)}{h(2-h)}
[2\log(1/h)+1/25]
+36\mathcal A h+120/3401
}.
\tag{21}
\]

This is a quantitative form of the concentration obstruction. On any parameter range where \(\kappa b_v\) is bounded away from zero and the modular estimates remain uniform, one may choose a fixed small \(h\) to make the numerator positive. As \(h\downarrow0\), the two terms on the right of (20) have sizes \(O(h)\) and \(O(N\log(1/h)/h)\). Thus a fixed positive stationary reward is incompatible with \(N\to0\).

## Uniform rational constant

The new [equilibrium scalar record](angular-equilibrium-scalar.json) certifies

\[
\kappa(899/1000)b_{899/1000}>\frac{23}{10000},
\qquad
\mathcal A(899/1000)<\frac{33}{5000},
\qquad
t(899/1000)<\frac1{20000}.
\]

The monotonicity established in [upper-global.md](upper-global.md) gives

\[
\kappa b_v>\frac{23}{10000},
\qquad
\mathcal A<\frac{33}{5000}
\qquad(v\ge899/1000).
\tag{22}
\]

Choose \(h=1/8\). Then \(\rho=7/8\), \(\sigma=63/64\), and \(\alpha_\rho=112/15\). The numerator in (21) obeys

\[
\kappa b_v-\frac3{16}\mathcal A
>\frac{23}{10000}-\frac3{16}\frac{33}{5000}
=\frac{17}{16000}.
\tag{23}
\]

Using \(\log8<21/10\), the denominator is less than

\[
\frac{112}{15}\left(\frac{21}{5}+\frac1{25}\right)
+\frac92\frac{33}{5000}+\frac{120}{3401}
=\frac{11872}{375}+\frac{297}{10000}
+\frac{120}{3401}
<32.
\tag{24}
\]

For an elementary justification of the logarithm bound, the first five terms of the positive exponential series already give \(e^{7/10}>2\), hence \(\log8=3\log2<21/10\). Equations (21), (23), and (24) prove

\[
N>\frac{17}{512000}>\frac1{32000}.
\]

The saved scalar enclosure at \(v=0.9\) implies the deliberately weaker inequalities

\[
b_{0.9}>\frac{299}{100000},\qquad
\kappa(0.9)>\frac{21}{25},\qquad
r(0.9)<\frac{1317}{200000}.
\]

The first two give \(\kappa(0.9)b_{0.9}>1/400\). The last gives
\(\mathcal A(0.9)<13/2000\), since \(r/(1+r)^2\) increases for \(0<r<1\) and the rational comparison at \(1317/200000\) is strict. The monotonicity proved in [upper-global.md](upper-global.md) then gives, throughout \(v\ge0.9\),

\[
\kappa b_v>\frac1{400},
\qquad \mathcal A<\frac{13}{2000}.
\tag{25}
\]

For this smaller parameter range, the same \(h=1/8\) gives the stronger numerator bound

\[
\kappa b_v-\frac3{16}\mathcal A
>\frac1{400}-\frac3{16}\frac{13}{2000}
=\frac{41}{32000}.
\tag{26}
\]

The denominator remains below \(32\), so

\[
N>\frac{41}{1024000}>\frac1{25000}.
\]

The rational comparisons supporting the full modular error and the first version of the mass bound were checked with exact fractions; the extension to \(v\ge899/1000\) uses the displayed exact rational arithmetic and the new scalar record. No new interval integration or elliptic evaluation was required for this note.

## Consequence for angular dual endpoints

Suppose an independent positive angular dual gives a necessary inequality

\[
\kappa(v)b_v+c(v)N\le C(v),
\qquad c(v)\ge c_*>0
\tag{27}
\]

on a neighborhood in \(v\ge899/1000\). Then (1) strengthens it to

\[
\boxed{\kappa(v)b_v+\frac{c_*}{32000}<C(v).}
\tag{28}
\]

In particular, the endpoint equation \(\kappa b_v=C(v)\) of that witness cannot be approached by feasible candidates. Continuity supplies a strictly separated parameter interval, and (28) supplies an explicit scalar condition for calculating it.

For the cosine witness in [angular-equilibrium.md](angular-equilibrium.md), put \(L=\mathcal A/\pi\). Its coefficients \(11/16\) and \(3/16\) give \(C(v)=(17/15)L(v)\) and \(c_*=1/500\) throughout \(v\ge899/1000\). Therefore

\[
\boxed{
\kappa(v)b_v+\frac1{16000000}
<\frac{17}{15}L(v).
}
\tag{29}
\]

This strictly improves its zero-mass endpoint near \(v=0.8992081206\). The new scalar record has status `PASS` and encloses the strengthened root and its reflected coefficient as

\[
v_{\rm sep}=0.899207848326431846020153158594744880802\ldots,
\]

\[
\mu_{\rm sep}
=0.11603952442390553587357316379850371447857\ldots
>0.11603952.
\]

The exact definition of \(v_{\rm sep}\) is equality in (29); the record contains rational endpoint enclosures for both quantities. In the stated parameter range, feasibility requires \(v<v_{\rm sep}\), hence \(\mu(v)>\mu_{\rm sep}\). The companion note extends the resulting method-floor statement to the whole original parameter range. Only the newly produced record was read here; no scalar producer was replayed.

For the first global witness on \(v\ge0.9\), \(C(v)=2\mathcal A/\pi\) and \(c_*=13/20\). Using the stronger mass bound \(N>1/25000\) there gives

\[
\kappa(v)b_v+\frac{13}{500000}
<\frac{2\mathcal A(v)}{\pi}.
\tag{30}
\]

Equation (30) records the direct consequence for the earlier witness and shows that its stated floor was not the actual infimum of the feasible class.

The theorem constrains the total positive multiplier mass. It does not by itself give compactness of the shape supports, identify an equilibrium measure, or turn any method floor into a lower bound on the physical spectral constant. It does exclude the proposed escape mechanism in which a fixed stationary reward is supplied by positive mass tending to zero while roots concentrate near \(a=u\).
