# Atomic high-frequency mass of the complete scalar feature

The complete scalar Eisenstein feature of the actual exterior sample measure retains its atomic high-frequency mass. The outgoing and reflected Mellin terms do not cancel that mass. More precisely, a Gaussian mean-square average of the complete feature has an explicit strictly positive limit whenever the sample source is nonzero.

This strengthens the earlier statement about the Mellin sum alone. It excludes a full-axis unweighted Cauchy–Schwarz bound based on the complete exterior spectral vector, and identifies the exact power needed to regularize that vector. It does not give a lower bound for the response in the shaped inverse metric: restricting the response to the physical band is an essential additional operation.

The [entry](../ENTRY.md) was read in full. The inputs are the actual absolutely convergent sample source in [signed scalar Mellin sampling](scalar-signed-mellin.md) and the exact complete scattering normalization in [finite Eisenstein sampling](low-eisenstein-sampling.md). The new argument uses the local smoothness of the full scalar kernel, including its arithmetic sum and scalar rank term. It applies directly to the current shifted raw source, whose scalar row is unchanged by the shift. This deduction awaits independent review.

## Complete spectral vector

Fix a sufficiently large \(a\). Keep every actual exterior sample and its signed coefficient:

$$
\tau_a=\sum_{k\ge1}d_k\delta_{E_k},\qquad
\sum_k|d_k|<\infty,\qquad E_k>B.
\tag{1}
$$

The coefficients include the actual integer gap multiplicity and the raw transport. Set

$$
\begin{aligned}
\ell_k&=\log E_k,\qquad
A(r)=\sum_kd_ke^{ir\ell_k},\\
V(r)&=A(-r)+K(r)A(r),\qquad
K(r)=2^{2ir}\frac{\zeta(2ir)}{\zeta(-2ir)}.
\end{aligned}
\tag{2}
$$

Thus \(V\) is exactly the scalar feature used in the full positive-form representation, rather than an isolated incoming Mellin term. Both \(A\) and \(V\) are bounded at fixed \(a\).

The established scattering identity says that the inverse Fourier transform of \(K\) is

$$
\begin{aligned}
k(s)&=\frac1{2\pi}\int_{\mathbb R}K(r)e^{irs}\,dr,\\
k(\log E+\log t)
&=\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\left(\frac{4\pi\sqrt{Et}}m\right)-1\right]
+12\sqrt{Et}.
\end{aligned}
\tag{3}
$$

The Fourier identity is distributional. Since \(|K|=1\), its inverse transform is a tempered distribution. On every finite interval in \(s\), the second line of (3) is a smooth function: the subtracted cosine series and all its fixed derivatives converge locally uniformly. These are precisely the two facts needed below; no global pointwise bound for \(k(s)\) is assumed.

## Gaussian mean-square identity

For every fixed real \(c\), define

$$
I_R(c)=\frac1R\int_{\mathbb R}
e^{-r^2/R^2}K(r)e^{irc}\,dr.
\tag{4}
$$

Fourier transformation of the Gaussian gives

$$
I_R(c)=\sqrt\pi\,
\left\langle k(s),e^{-R^2(s-c)^2/4}\right\rangle.
\tag{5}
$$

Choose a smooth compact cutoff equal to one near \(c\). Its contribution to (5) tends to zero because \(k\) is locally bounded and the Gaussian has width \(O(R^{-1})\). The complementary Gaussian tends to zero in the Schwartz topology, so its pairing with the tempered distribution also vanishes. Consequently

$$
\lim_{R\to\infty}I_R(c)=0,
\qquad |I_R(c)|\le\sqrt\pi.
\tag{6}
$$

The signed sample sum itself satisfies

$$
\begin{aligned}
\frac1R\int_{\mathbb R}e^{-r^2/R^2}|A(r)|^2\,dr
&=\sqrt\pi\sum_{k,l}d_k\overline{d_l}
e^{-R^2(\ell_k-\ell_l)^2/4}\\
&\longrightarrow\sqrt\pi\sum_k|d_k|^2.
\end{aligned}
\tag{7}
$$

Absolute convergence of the double series justifies dominated convergence; the sample energies are distinct. Expanding the complete feature gives two copies of (7) and a cross term. Every term in that cross term is a scalar multiple of \(I_R(\ell_k+\ell_l)\), or its complex conjugate. Equation (6) and the same absolute convergence therefore give

$$
\boxed{
\lim_{R\to\infty}\frac1R
\int_{\mathbb R}e^{-r^2/R^2}|V(r)|^2\,dr
=2\sqrt\pi\sum_{k\ge1}|d_k|^2.
}
\tag{8}
$$

This identity keeps all sample correlations and the full scattering phase. In particular, a nonzero actual sample source has \(V\notin L^2(\mathbb R,dr)\). If that norm were finite, the left side of (8) would tend to zero.

The conclusion is at fixed \(a\), with \(R\to\infty\). It does not interchange that limit with \(a\to\infty\), and does not claim a lower bound for a frequency window \(R=\rho a\).

## Exact power threshold for regularization

For a nonzero source, the complete feature has the sharp weighted integrability condition

$$
\boxed{
\int_{\mathbb R}(1+r^2)^{-s}|V(r)|^2\,dr<\infty
\quad\Longleftrightarrow\quad s>\frac12.
}
\tag{9}
$$

Sufficiency follows from boundedness of \(V\). For necessity at \(s=1/2\), suppose the weighted integral were finite. For \(R\ge1\), the multiplier

$$
\frac{\sqrt{1+r^2}}R e^{-r^2/R^2}
\tag{10}
$$

is uniformly bounded and tends to zero for every fixed \(r\). Dominated convergence against the assumed finite measure \((1+r^2)^{-1/2}|V(r)|^2dr\) would make the left side of (8) vanish. This contradicts (8). Every smaller \(s\) has a larger weight and also diverges.

Equation (9) preserves the atomic contribution and gives an honest regularized spectral norm. By itself it does not control the full inverse metric. Applying weighted Cauchy–Schwarz would require a bound of the form

$$
\int_{\mathbb R}(1+r^2)^s
|\mathcal E_Bf(r)|^2\,dr
\le C_{B,s}Q_B(f),
\tag{11}
$$

which fails for every \(s>0\), even at fixed \(B\).

To see the failure, take a nonzero smooth compactly supported function \(\chi(u)\) inside the scalar log-energy band \(u<\log B\), and set \(f_n(e^u)=\chi(u)e^{inu}\), with every nonscalar row zero. The ordinary band norm of \(f_n\) is independent of \(n\), and boundedness of \(P_B\) gives a uniform upper bound for \(Q_B(f_n)\). Its exact scalar Eisenstein transform is

$$
\mathcal E_Bf_n(r)
=\widehat\chi(r-n)+K(r)\widehat\chi(-r-n).
\tag{12}
$$

On a fixed-width interval about \(r=n\), the second term tends uniformly to zero by rapid decay of \(\widehat\chi\), while the first has a fixed positive \(L^2\) mass on a suitable such interval. The left side of (11) therefore grows at least as \(c n^{2s}\). Thus no constant in (11) exists.

The outstanding high-frequency question must use the physical separation between the exterior samples and the test band, or a representative of the same restricted response with smaller spectral norm. Polynomial regularization of the exterior spectral vector alone does not accomplish that step.
