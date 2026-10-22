# Gaussian spin averaging with the actual Padé deformation

On any fixed spectral annulus away from the turning point, averaging the moving-window Bessel phase over the natural spins \(J\asymp\sqrt a\) gives a Gaussian theta transform with a nonzero coefficient of order \(\sqrt a\). Its attenuation and phase shift have zero exponential rate in \(a\). Thus this Gaussian phase mechanism by itself does not provide an exponential gain toward the inverse-energy cap.

The actual row-dependent Padé polynomial can be retained in this averaging. Its Gaussian average equals the zero-shift polynomial times the same theta coefficient plus an explicitly bounded lower-degree polynomial. In the original discrete orthogonality norm the two terms are orthogonal, so Padé deformation alone cannot erase the theta coefficient. The other scalar factors of the actual packet remain in a separate explicit remainder; no bound on that remainder is inferred from the Gaussian formula.

The [entry](../ENTRY.md) was read in full. The exact packet is [joint spectral packet](joint-spectral-packet.md), its nodal Bessel phase is [discrete packet phase](discrete-packet-phase.md), and the finite-degree target-root motion is [finite Padé root motion](finite-pade-root-motion.md). Only this new note is written. All conclusions below concern the actual denominators and integer spins.

## Theta coefficient

Let \(x\) be normalized spectral energy in a fixed compact interval \(I\Subset(\beta,\infty)\), let \(y\in[\epsilon_0,\kappa]\) be normalized source energy, and put

$$
\begin{gathered}
\delta_J=\frac{J^2}{4\beta a},\qquad
q_y=\frac{2\pi\beta}{y^{3/2}}\ge38.935,\qquad
\ell(x)=2\pi\sqrt{\frac{\beta}{x-\beta}},\\
s=q_y-i\ell(x),\qquad
\Theta_a(s)=\sum_{J\in\mathbb Z\setminus\{0\}}e^{-s\delta_J}.
\end{gathered}
\tag{1}
$$

The Gaussian Fourier transform and Poisson summation give the exact identity

$$
\boxed{
\Theta_a(s)
=\sqrt{\frac{4\pi\beta a}{s}}
\sum_{k\in\mathbb Z}e^{-4\pi^2\beta a k^2/s}-1,
\qquad \Re s>0.
}
\tag{2}
$$

The square root has positive real part. On the compact parameter set in (1), \(\Re(1/s)\) has a positive lower bound. Hence, uniformly there,

$$
\Theta_a(s)=\sqrt{\frac{4\pi\beta a}{s}}-1
+O_I(\sqrt a\,e^{-c_Ia}).
\tag{3}
$$

The subtraction of the scalar row is retained exactly. In particular,

$$
\boxed{
\frac{|\Theta_a(q_y-i\ell(x))|}{\Theta_a(q_y)}
\longrightarrow
\left(\frac{q_y^2}{q_y^2+\ell(x)^2}\right)^{1/4}>0.
}
\tag{4}
$$

The phase shift of the leading term is \(\tfrac12\arctan(\ell(x)/q_y)\). For a frozen real coefficient, the averaged sine is exactly

$$
\sum_{J\ne0}e^{-q_y\delta_J}\sin(\phi+\ell(x)\delta_J)
=\Im\!\left[e^{i\phi}\Theta_a(q_y-i\ell(x))\right].
\tag{5}
$$

This sine can vanish at particular phases. Formula (4) describes the amplitude of the oscillation, not a pointwise nonvanishing statement.

For any physical or central spin cutoff \(M\), write

$$
\Theta_{a,M}(s)=\sum_{0<|J|\le M}e^{-s\delta_J}.
\tag{6}
$$

Its difference from (2) is the explicit tail \(\sum_{|J|>M}e^{-s\delta_J}\), of modulus at most the corresponding real Gaussian tail. For \(M=\lfloor ay\rfloor\) this tail is exponentially small uniformly for \(y\ge\epsilon_0\). For \(M=\lfloor\sqrt{4\beta aD\log a}\rfloor\), with fixed \(D>0\), it is \(o(\sqrt a)\). Both truncations therefore preserve (4).

## Exact polynomial deformation

Use the fixed base support \(p_n=p_{n,a}\), the unchanged positive masses \(h_n=h_{n,a}\), and the actual interpolation polynomial \(W_r\) of degree \(2m+1\). Define

$$
\begin{gathered}
r=\delta/(ad),\qquad
R_\delta(p)=Q_{r,a}(p+r),\\
d\nu_\delta(p)
=\sum_{n\ge1}\frac{h_n}{W_r(p_n+r)}\,\delta_{p_n}(dp).
\end{gathered}
\tag{7}
$$

Then \(R_\delta\) is monic of degree \(m\) and orthogonal to degree \(<m\) in the entire actual discrete measure \(\nu_\delta\). Its monic norm is \(h_\delta=\|R_\delta\|_{\nu_\delta}^2\).

Let \(x_j(r)\) be the actual target roots of \(W_r\). The proved bounds \(-.1<x_j'(r)\le0\) imply, for all sufficiently large \(a\) and every physical shift,

$$
\begin{aligned}
b_\delta(p)
&:=\partial_\delta\log\frac1{W_r(p+r)}
=-\frac1{ad}\sum_{j=1}^{2m+1}
\frac{1-x_j'(r)}{p+r-x_j(r)},\\
-C&\le b_\delta(p)\le0,\qquad C=6.25.
\end{aligned}
\tag{8}
$$

Indeed \(p\ge p_0=4.2\), and
\(1.1(2m+1)/(ad(p_0-1))\to6.2425<6.25\).
Consequently

$$
e^{-C\delta}\nu_0\le\nu_\delta\le\nu_0,
\qquad h_\delta\le h_0.
\tag{9}
$$

The norm comparison follows pointwise on the same infinite support. The second inequality follows from the monic minimization principle.

Differentiating exact orthogonality gives the finite-degree identity

$$
\boxed{
\partial_\delta R_\delta
=-\operatorname{Proj}_{<m,\nu_\delta}(b_\delta R_\delta).
}
\tag{10}
$$

Because the projection of \(R_\delta\) itself vanishes, \(b_\delta\) in (10) can be replaced by \(b_\delta+C/2\). Its modulus is at most \(C/2\), so

$$
\|\partial_\delta R_\delta\|_{\nu_\delta}
\le\frac C2\sqrt{h_\delta}.
\tag{11}
$$

Using (9), then integrating this bound in the fixed norm \(\nu_0\), proves

$$
\boxed{
\|R_\delta-R_0\|_{\nu_0}
\le(e^{C\delta/2}-1)\sqrt{h_0}.
}
\tag{12}
$$

This additive estimate is valid through every root-node collision. It requires no division by a real nodal value of \(Q\).

For any cutoff using only physical translations, define

$$
\begin{aligned}
\mathcal G_{a,M}(s;p)
&=\sum_{0<|J|\le M}e^{-s\delta_J}R_{\delta_J}(p),\\
D_{a,M}(s;p)
&=\sum_{0<|J|\le M}e^{-s\delta_J}
[R_{\delta_J}(p)-R_0(p)].
\end{aligned}
\tag{13}
$$

Then the exact decomposition and its bound are

$$
\boxed{
\begin{gathered}
\mathcal G_{a,M}(s)
=\Theta_{a,M}(s)R_0+D_{a,M}(s),\qquad
\deg D_{a,M}\le m-1,\\
\|D_{a,M}(s)\|_{\nu_0}
\le\left[
\Theta_{a,M}(\Re s-C/2)-\Theta_{a,M}(\Re s)
\right]\sqrt{h_0}.
\end{gathered}
}
\tag{14}
$$

The bracket is positive. Since \(R_0\) is orthogonal to \(D_{a,M}\), one also has

$$
\boxed{
\|\mathcal G_{a,M}(s)\|_{\nu_0}^2
=|\Theta_{a,M}(s)|^2h_0+\|D_{a,M}(s)\|_{\nu_0}^2.
}
\tag{15}
$$

Thus the actual polynomial deformation cannot cancel the theta coefficient in this discrete norm. This is not a lower bound for the physical packet, whose scalar weights are different.

If \(K_{m-1,0}\) is the actual polynomial reproducing kernel for \(\nu_0\), (14) also gives the pointwise bound

$$
|D_{a,M}(s;p_n)|
\le\sqrt{K_{m-1,0}(p_n,p_n)}
\left[
\Theta_{a,M}(\Re s-C/2)-\Theta_{a,M}(\Re s)
\right]\sqrt{h_0}.
\tag{16}
$$

It holds uniformly as an explicit additive estimate at every actual node, including those in a fixed compact annulus. There is no uniform relative version obtained by dividing by \(R_0(p_n)\), which can vanish.

## Actual packet remainder

The Bessel phase theorem, uniformly on \(I\), gives for \(\delta\le D\log a\)

$$
\Delta_a(x;\tau,\delta)
=\phi_a(x;\tau)+\ell(x)\delta+\varepsilon_a,\qquad
|\varepsilon_a|\le C_{I,T,D}a^{-1/2}(1+\delta)^2,
\tag{17}
$$

where
\(\phi_a(x;\tau)=\omega(x)\tau\sqrt a-\varkappa(x)\tau^2\)
and the functions \(\omega,\varkappa\) are those of the cited phase note.

At fixed source energy \(y\) and actual node \(p_n\), let \(G_\delta\) denote all the remaining exact real scalar factors of the leading-source packet after the positive Bessel amplitude, the actual ratio of the leading MWK density to its zero-shift value, and the factor \(e^{q_y\delta}\) have been included in \(G_\delta\). The nodal Padé factor \(R_\delta(p_n)\) is excluded from \(G_\delta\). This definition preserves all source-denominator, turning, positive-zero-product, and Legendre factors. \(G_0\) means the zero-shift continuation of the nonscalar formula; it does not replace the separately prescribed scalar row.

After any common spin-independent normalization is removed, the central leading-source sum therefore has the form

$$
\Im\!\left[
e^{i\phi_a}\sum_{0<|J|\le M}
e^{-s\delta_J}G_{\delta_J}R_{\delta_J}(p_n)
\right]+\mathcal E_{\rm ph},
\tag{18}
$$

with the explicit additive error

$$
|\mathcal E_{\rm ph}|
\le C_{I,T,D}a^{-1/2}
\sum_{0<|J|\le M}
e^{-q_y\delta_J}(1+\delta_J)^2
|G_{\delta_J}R_{\delta_J}(p_n)|.
\tag{19}
$$

The complex sum in (18) decomposes exactly as

$$
\boxed{
\begin{aligned}
\sum_{0<|J|\le M}e^{-s\delta_J}G_{\delta_J}R_{\delta_J}(p_n)
={}&G_0\Theta_{a,M}(s)R_0(p_n)
+G_0D_{a,M}(s;p_n)\\
&+\sum_{0<|J|\le M}e^{-s\delta_J}
(G_{\delta_J}-G_0)R_{\delta_J}(p_n).
\end{aligned}
}
\tag{20}
$$

Equation (14) bounds the actual Padé deformation term. The last line of (20) is a distinct scalar-weight deformation term and is retained without a claim that it is small. The spins outside the central cutoff and the signed MWK remainder likewise retain their exact terms or a separately proved bound.

Equations (4), (15), and (20) isolate the limitation of simple Gaussian averaging: the frozen Gaussian phase has no exponential attenuation on a fixed annulus, and actual Padé deformation has a controlled additive representation rather than a uniform nodal relative approximation. Further exponential improvement must use the remaining scalar-weight deformation together with cancellation across actual spectral nodes, or another mechanism not supplied by the theta coefficient alone.
