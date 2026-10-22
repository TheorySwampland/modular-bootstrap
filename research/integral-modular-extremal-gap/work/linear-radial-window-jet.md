# Linear radial-jet order: causal cost and a surviving energy test

Radial-jet order proportional to the charge is feasible for a small explicit interval. The exact integer-row construction retains its actual scalar source and canonical reserve for
\[
0<\rho\le10^{-4},\qquad \ell=\lfloor\rho a\rfloor.
\]
The causal coefficients, the growing operator norm, the radial powers, and the macroscopic donor width are all included in this estimate.

This does not establish a useful full inverse-energy bound. For the same interval of \(\rho\), the smaller radial window at \(\gamma=.35\) still detects the actual positive deficit more strongly than its signed donor. A canonical-order deficit near the inner boundary would force a root-energy rate at least \(8.19168356399\ldots\), above the target \(7.53982236861\ldots\).

The [entry](../ENTRY.md) was reread in full. The operator and actual-source construction are [integer window repair](integer-window-repair.md); the exact jet algebra is [finite radial window jet](finite-radial-window-jet.md). The fixed-order equivalence in [causal deficit energy](causal-deficit-energy.md) is not extended uniformly by assumption. All estimates needed for growing order are derived below.

## Parameters and the fixed lattice step

Keep
\[
n=32,\quad \lambda=4\pi,\quad h=\tfrac12,\quad
\kappa=.15,\quad\beta=.36,\quad C=\beta a,
\]
and write
\[
R=\sqrt{C^2-CE+J^2/4},\qquad z=J/2.
\]
For \(\ell=\lfloor\rho a\rfloor\), set

$$
N=98+3\ell,\qquad m=65+2\ell,\qquad
M f=R^m f,\qquad
K=S+S^{-1}-2\cos\!\left(h\sqrt{\lambda^2-\partial_R^2}\right).
\tag{1}
$$

The exact jet identity is algebraic and holds at each finite \(a,\ell\): \(K^N M\) kills both window components and all cutoff derivatives through order \(\ell\). What changes here is the cost of its realization.

The step \(h=1/2\) is fixed by integer spin. A row shift multiplies the plane wave \(e^{i\xi J/2}\) by \(e^{\pm i\xi/2}\); matching it to the radial cosine requires \(h=1/2\). A shift by a nonzero integer \(k\) would require \(h=|k|/2\), which cannot shrink this range. Taking \(h\to0\) while keeping the present row shift does not preserve the annihilator.

Define the scaled depths

$$
r_+=\sqrt{\beta(\beta-\kappa)},\qquad
r_-=\sqrt{\beta(\beta-.18)},\qquad
r_d=.7r_+.
\tag{2}
$$

The actual scalar deficit \(\mu_a=d_a(E)dE/E\) lies in \(g<E<.18a\), so its radial support is contained in \([r_-a,r_+a]\). Its bounded ordinary radial density has rate at most
\[
R_0+\eta,\qquad
R_0=4\pi\sqrt{\kappa(1+\kappa)}
=5.219205700775\ldots,
\]
for the specified fixed initializer anchor.

## Exact growing-order Green measure

Let \(H_b\) be the positive measure
\[
dH_b(T)=\delta_b(dT)
+\mathbf1_{T>b}
\frac{\lambda b I_1(\lambda\sqrt{T^2-b^2})}
{\sqrt{T^2-b^2}}\,dT.
\]
Its Laplace transform is \(e^{-b\sqrt{s^2-\lambda^2}}\). The causal inverse \(G_1\) of \(K\) has one global negative sign; hence \(|G_N|=|G_1|^{*N}\) for \(G_N=G_1^{*N}\).

Expanding the exact row Fourier/Laplace transform gives

$$
|G_{N,J}|
=\sum_{k\ge0}
\binom{N+|J|+k-1}{|J|+k}
\binom{N+k-1}{k}
H_{h(N+|J|+2k)}.
\tag{3}
$$

For total row mass, the sum simplifies to

$$
\sum_{J\in\mathbb Z}|G_{N,J}|
=\sum_{k\ge0}\binom{2N+k-1}{k}H_{h(N+k)}.
\tag{4}
$$

For example, (4) follows from
\[
[2\cosh\zeta-2]^{-N}
=e^{-N\zeta}(1-e^{-\zeta})^{-2N}.
\]
Thus all combinatorial coefficients are retained. In particular,

$$
\operatorname{supp}G_{N,J}
\subset\{T\ge h(N+|J|)\}.
\tag{5}
$$

For any \(s>\lambda\), set
\[
D(s)=4\sinh^2\!\left(\frac14\sqrt{s^2-\lambda^2}\right).
\]
Positivity and the exact transform yield the nonasymptotic bound

$$
\boxed{
\sum_J|G_{N,J}|([0,T])
\le e^{sT}D(s)^{-N}.
}
\tag{6}
$$

There is no \(a\log a\) loss hidden in this bound.

For completeness, the sharp interior scaled rate can also be obtained from (3). Let \(N/a\to\nu>0\), \(J/a\to j\), and \(T/a\to t>(\nu+|j|)/2\). Put
\[
b_\nu(x)=(\nu+x)\log(\nu+x)-\nu\log\nu-x\log x,
\qquad b_\nu(0)=0.
\]
Then

$$
\begin{aligned}
\lim_{a\to\infty}\frac1a
\log|G_{N,J}|([0,ta])
=\max_{0\le v\le t-(\nu+|j|)/2}
\bigg\{&
b_\nu(|j|+v)+b_\nu(v)\\
&+\lambda\sqrt{t^2-\bigl((\nu+|j|)/2+v\bigr)^2}
\bigg\}.
\end{aligned}
\tag{7}
$$

Uniform Stirling estimates give the two entropy terms; the powers of \(a\) cancel. The positive measure \(H_{ba}\) has rate \(\lambda\sqrt{t^2-b^2}\). There are only \(O(a)\) summands, and one positive summand supplies the matching lower rate. At the exact delay front, retain (3) rather than using an interior asymptotic.

Concavity of \(b_\nu\) shows that the total-row rate equals the \(j=0\) rate. Equivalently, for \(t>\nu/2\),

$$
g_\nu(t)=
\min_{q>0}
\left\{
t\sqrt{\lambda^2+q^2}
-\nu\log[4\sinh^2(q/4)]
\right\}.
\tag{8}
$$

The unique saddle satisfies
\[
\frac{tq}{\sqrt{\lambda^2+q^2}}
=\frac{\nu}{2}\coth(q/4).
\]
The first side increases and the second decreases. The explicit feasibility estimate below uses the simpler bound (6), so no uniform saddle approximation is needed.

## Operator and radial-weight cost

The radial cosine kernel is a finite signed measure. Replacing \(|J_1|\) by \(I_1\) bounds its total variation by \(\cosh(\lambda h)\). Therefore

$$
\|K\|_{\mathrm{TV}}
\le B:=2+2\cosh(\lambda h)
=537.49352296749\ldots,
\qquad
\|K^N\|_{\mathrm{TV}}\le B^N.
\tag{9}
$$

This exponential factor in \(N\) must be kept when \(N\) grows.

Use the same fixed-width cutoff \(\chi\), changing from zero to one within distance \(1\) of \(r_da\). For the actual source define

$$
W=G_N*(M^{-1}\mu_a),\qquad
y=M K^N(\chi W)=\mu_a-\nu_a,\qquad
\nu_a=-M[K^N,\chi]W.
\tag{10}
$$

All operations act on ordinary bounded row densities. The commutator has support

$$
|R-r_da|\le 1+\frac N2.
\tag{11}
$$

If \(\nu=N/a\to3\rho\), its limiting half-width is \(d=\nu/2=1.5\rho\). The delay (5) and the diamond range of \(K^N\) still give the exact physical cone
\[
R+\frac{|J|}{2}\le r_+a.
\]
Consequently the output remains physical, regardless of the order, as long as the cutoff region stays at positive depth.

For a source point \(R_s=r_sa\) and observation \(R=ra\), the radial multiplier ratio contributes

$$
\frac1a\log\frac{R^m}{R_s^m}
\longrightarrow2\rho\log\frac r{r_s}.
\tag{12}
$$

The factors \(a^{65+2\ell}\) cancel exactly. Ignoring this cancellation would introduce a false \(a\log a\) cost.

In a nonzero commutator term, the input and output lie on opposite sides of the cutoff transition, or one lies in the transition itself. Since their distance is at most \(N/2\), the smallest radial input to \(W\) is \(r_da-N/2-O(1)\). Using this support fact, (6), (9), \(|\chi(R')-\chi(R)|\le1\), and the source bound gives, for any fixed \(s>\lambda\),

$$
\begin{aligned}
\limsup\frac1a\log\|\nu_a\|_\infty
\le R_0+\eta
&+s(r_+-r_d+d)
+\nu\log\frac{B}{D(s)}\\
&+2\rho\log\frac{r_d+d}{r_-},
\end{aligned}
\tag{13}
$$

provided \(r_d+d<r_-\). The last term is favorable. Polynomial coordinate conversions and the fixed source prefactor are the only omitted factors. All dependence on growing \(N,m\) has been displayed explicitly.

## A certified feasible interval

Take

$$
\rho_0=10^{-4},\qquad
\nu_0=3\rho_0=.0003,\qquad
d_0=\nu_0/2=.00015,\qquad
s_*=\lambda+.004.
\tag{14}
$$

The exact expressions give
\[
D(s_*)=.0251894400140\ldots,\qquad
\log B=6.28691670963\ldots.
\]
For every \(0<\rho\le\rho_0\), discard the negative radial-weight term in (13) and use the largest width and order. This yields

$$
\limsup\frac1a\log\|\nu_a\|_\infty
\le 6.260965877877\ldots+\eta.
\tag{15}
$$

The estimate includes the growing causal coefficients, \(B^N\), and the enlarged donor slab. It does not use a fixed-\(N\) polynomial bound.

On the cone \(z/a=r_+-r\), the canonical action at radial depth \(r\) is

$$
\mathcal S(r)=\frac{2\pi}{\sqrt\beta}
\left[
\sqrt{(\beta+r_+)(\beta+r_+-2r)}
+\sqrt{(\beta-r_+)(\beta-r_++2r)}
\right].
\tag{16}
$$

At each depth the action decreases with \(|z|\), so the cone endpoint is the minimum over spin. Equation (16) strictly decreases with \(r>0\). Thus the least action on the enlarged slab occurs at \(r=r_d+d_0\), and is

$$
\mathcal S(r_d+d_0)
=6.264166937611\ldots.
\tag{17}
$$

The strict reserve margin before the initializer loss is therefore

$$
\boxed{
6.264166937611\ldots-6.260965877877\ldots
=.003201059734\ldots>0.
}
\tag{18}
$$

Choose, for example, \(0<\eta<10^{-3}\). The actual initializer has canonical reserve on this compact physical-interior region, so the removed part \((\nu_a)_+\) remains exponentially below the available density after the prescribed floor is retained.

The support conditions have ample room:
\[
r_--r_d-d_0=.0619402620390\ldots>0,\qquad
\beta-r_+=.0850454583026\ldots>0.
\]
The donor stays separated from the actual scalar deficit and above \(g\). The source is used without smoothing or padding, and the protected atom is unchanged. These bounds prove the claimed feasible interval for exact linear-order jet cancellation and pointwise reserve.

For the original order-\(32\) compact window, radial derivatives above order \(32\) retain the weak-in-tilt interpretation established in the finite-jet note. The algebraic identities remain exact; no norm bound on the resulting high-order distributions is asserted.

## A smaller window still detects the source

The feasible interval does not remove every radial energy obstruction. Fix

$$
\gamma=.35,\qquad
F_\gamma(r)=
\sqrt{\frac{\gamma}{\beta}r^2+\gamma(\gamma-\beta)}.
\tag{19}
$$

The entire source and donor support lies strictly in the cold region of \(U_{\gamma a}\). Its positive weight \(w_\gamma=-U_{\gamma a}\) has uniform exponential factor
\[
e^{4\pi a(F_\gamma(r)-\gamma)}
\]
at scalar depth \(ra\). At fixed depth, the largest donor weight occurs at \(J=0\).

The sourcewise version of (6)–(13), with the favorable multiplier ratio discarded, bounds the ratio of donor weighted total variation to source weight by the exponential of

$$
\begin{aligned}
H_{\gamma,\rho}(r_s)
={}&s_*(r_s-r_d+d)
+\nu\log[B/D(s_*)]\\
&+\lambda F_\gamma(r_d+d)-\lambda F_\gamma(r_s),
\qquad r_-\le r_s\le r_+.
\end{aligned}
\tag{20}
$$

This keeps the actual source measure inside the estimate; its mass is not replaced by a worst-case envelope.

Since \(F_\gamma'\) decreases in \(r\) and
\[
\lambda F_\gamma'(r_+)
=12.69659554963\ldots>s_*=12.57037061435\ldots,
\]
the maximum of (20) occurs at \(r_s=r_-\). The remaining upper bound increases with \(d,\nu\), so it is enough to use \(\rho=\rho_0\). Direct substitution in the explicit expression gives

$$
H_{\gamma,\rho_0}(r_-)
=-.0119802301237\ldots<0.
\tag{21}
$$

Polynomial Bessel prefactors do not affect this strict gap. Uniformly over the stated order interval, for all sufficiently large \(a\),

$$
\left|\int U_{\gamma a}\,d\nu_a\right|
\le e^{-.011a}\int(-U_{\gamma a})\,d\mu_a.
\tag{22}
$$

Thus the signed donor cannot cancel this smaller-window pairing, even though the prescribed linear family of jets at \(C\) is killed exactly.

Let \(\lambda_a=P_C^{-1}y_a\) and \(\mathcal E_a=\sqrt{Q(\lambda_a)}\). The exact zeroth constraint at \(C\) gives the retained threshold estimate
\[
|t(\lambda_a)|\le\operatorname{poly}(a)e^{-4\pi C}\mathcal E_a.
\]
The exterior pairing of \(U_{\gamma a}\), outside \(\Omega_C\), costs at most \(\operatorname{poly}(a)e^{-4\pi\gamma a}\mathcal E_a\). Combining these actual completion identities with (22) yields

$$
\boxed{
\mathcal E_a\ge
\operatorname{poly}(a)^{-1}
e^{4\pi\gamma a}
\int(-U_{\gamma a})\,d\mu_a,
\qquad \gamma=.35.
}
\tag{23}
$$

The complete remote threshold anchor cannot cancel this energy: its quadratic-form cross term with the band inverse is zero. The smaller-energy initial Hilbert seed and protected raw atom remain accounted for as in the causal energy note.

For example, if the actual deficit has mass rate \(4\pi\sqrt\kappa-\delta\) in a scalar cell near \(E=\kappa a\), (23) gives

$$
\liminf a^{-1}\log\mathcal E_a
\ge8.191683563994\ldots-\delta.
\tag{24}
$$

A strict cap at \(7.539822368615\ldots\) therefore requires \(\delta>.651861195379\ldots\) in that situation. This is conditional on an actual local mass lower bound; the present work does not prove that the initializer has such a deficit.

## Remaining range

Linear radial order can be realized within the actual reserve for the explicit interval (14). The exact growing-order Green measure explains why this conclusion cannot be obtained by raising a fixed-order polynomial estimate to a charge-dependent power.

The same interval still obeys the actual-source lower bound (23). The fixed-order criterion involving the endpoint moment at \(\beta\) has not been extended uniformly to all linear orders, and no strict full inverse-energy cap has been established. Larger orders, sharper signed commutator bounds, or a smaller actual scalar deficit remain possible directions; none is certified by the interval proved here.
