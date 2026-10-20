# Arithmetic dilation of a scalar sample source

The complete arithmetic sum on the scalar-to-scalar part of the accepted kernel is an explicitly invertible dilation operator. After its scalar rank term is retained separately, its norm and inverse norm are bounded independently of the observation cutoff in a natural weighted square norm. Consequently this arithmetic sum cannot itself supply an additional exponential attenuation of a scalar sample source. Any further gain must use the actual positive energy form, additional source cancellation, or a relation between different spin rows.

This is a statement about the full arithmetic kernel on its scalar compression. It is not a replacement of that kernel by its denominator-one term, and it is not a lower bound for the complete inverse energy. The [entry](../ENTRY.md) was read in full. The sole kernel input is the accepted expression in [Section 3](../input/paper/sections/03-local-repair.tex); the sample source is supplied by [complete response interpolation](scalar-branch-interpolation.md). The new deduction awaits independent review.

## Exact cosine transform

Let

$$
\sigma=\sum_{n\ge1}d_n\delta_{(E_n,0)},\qquad
\sum_n|d_n|(1+E_n)<\infty ,
\tag{1}
$$

where \(E_n>0\). Define

$$
\begin{aligned}
C_\sigma(t)&=\sum_n d_n\cos(t\sqrt{E_n}),\\
D_0&=\sum_n d_n,\qquad
D_1=\sum_n d_n\sqrt{E_n},\\
U_\sigma(t)&=C_\sigma(t)-D_0.
\end{aligned}
\tag{2}
$$

The positive-zero sample coefficients of the current regularized interpolation satisfy (1) at every fixed band. Their fixed-band constants are not claimed to be uniform in the large-band limit.

For scalar input and scalar output, the continued arithmetic constant is absent, \(S(0,0;m)=\varphi(m)\), and the product of cosines in the accepted kernel gives

$$
R_{0,0}(E,E')
=\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\!\left(\frac{4\pi\sqrt{EE'}}m\right)-1\right]
+12\sqrt{EE'}.
\tag{3}
$$

Here \(\varphi\) is Euler's totient. Every positive denominator remains in (3). The subtraction by one is essential. Since
\(\lvert\cos x-1\rvert\le x^2/2\) for real \(x\), assumption (1) justifies changing the order of the source sum and the denominator sum. Thus

$$
\boxed{
(R\sigma)_0(E)
=\sum_{m\ge1}\frac{\varphi(m)}m
U_\sigma\!\left(\frac{4\pi\sqrt E}m\right)
+12\sqrt E\,D_1 .
}
\tag{4}
$$

In the variable \(t=4\pi\sqrt E\), put

$$
H_\sigma(t)
=(R\sigma)_0\!\left(\frac{t^2}{16\pi^2}\right)
-\frac3\pi tD_1.
\tag{5}
$$

The scalar rank contribution has been subtracted explicitly, with its actual coefficient; it has not been set to zero. Equations (4)–(5) say

$$
H_\sigma=\mathsf T U_\sigma,\qquad
(\mathsf T u)(t)=\sum_{m\ge1}a_m u(t/m),
\qquad a_m=\frac{\varphi(m)}m.
\tag{6}
$$

Both \(U_\sigma(t)\) and \(H_\sigma(t)\) are \(O(t^2)\) as \(t\downarrow0\).

## Exact arithmetic inverse

The Dirichlet inverse of \(a_m\) is

$$
b_m=\frac1m\sum_{d\mid m}\mu(d)d
=\frac1m\prod_{p\mid m}(1-p),
\qquad |b_m|\le1,
\tag{7}
$$

where \(\mu\) is the Möbius function. To verify this, use

$$
a_m=\sum_{d\mid m}\frac{\mu(d)}d.
\tag{8}
$$

In Dirichlet-convolution notation, \(a=\mathbf1*(\mu/\mathrm{id})\), so
\(a^{-1}=\mu*(\mathbf1/\mathrm{id})=b\). Equivalently, in the absolutely convergent half-plane \(s>1\),

$$
\sum_m a_m m^{-s}=\frac{\zeta(s)}{\zeta(s+1)},
\qquad
\sum_m b_m m^{-s}=\frac{\zeta(s+1)}{\zeta(s)}.
\tag{9}
$$

For every continuous \(u\) on \([0,T]\) with \(u(t)=O(t^2)\), define

$$
(\mathsf S h)(t)=\sum_{m\ge1}b_m h(t/m).
\tag{10}
$$

The two compositions converge absolutely and satisfy

$$
\mathsf S\mathsf T u=\mathsf T\mathsf S u=u
\qquad(0\le t\le T).
\tag{11}
$$

Indeed, the double sum is bounded by a constant times
\(t^2\sum_{m,k}(mk)^{-2}<\infty\). Grouping terms by \(mk\) is therefore legitimate, and (11) follows from \(a*b=\delta_1\). In particular,

$$
\boxed{
U_\sigma(t)=
\sum_{m\ge1}b_m
\left[
(R\sigma)_0\!\left(\frac{t^2}{16\pi^2m^2}\right)
-\frac{3t}{\pi m}D_1
\right].
}
\tag{12}
$$

The bracket in (12) must remain intact for absolute convergence; its two terms are not separately summed under this argument. Formula (12) recovers the scalar cosine transform from the complete scalar kernel response using only energies below the observation energy.

## Uniform square-norm comparison

Fix \(1<r<2\). For \(T>0\), write

$$
\|u\|_{r,T}^2
=\int_0^T|u(t)|^2t^{-2r}\,\frac{dt}{t}.
\tag{13}
$$

The condition \(r<2\) makes this finite for the functions in (2) and (5). Dilation obeys

$$
\|u(\,\cdot\,/m)\|_{r,T}
=m^{-r}\|u\|_{r,T/m}
\le m^{-r}\|u\|_{r,T}.
\tag{14}
$$

Minkowski's inequality, (6), and (9) therefore give

$$
\|\mathsf T u\|_{r,T}
\le A_r\|u\|_{r,T},
\qquad
A_r=\frac{\zeta(r)}{\zeta(r+1)}.
\tag{15}
$$

Similarly,

$$
\|\mathsf S h\|_{r,T}
\le B_r\|h\|_{r,T},
\qquad
B_r=\sum_{m\ge1}|b_m|m^{-r}\le\zeta(r).
\tag{16}
$$

Together with the exact inverse, this proves

$$
\boxed{
B_r^{-1}\|U_\sigma\|_{r,T}
\le\|H_\sigma\|_{r,T}
\le A_r\|U_\sigma\|_{r,T}.
}
\tag{17}
$$

The constants depend only on \(r\), not on \(T\), the band, the nodes, or the signed coefficients. Hence (17) remains uniform if the observation endpoint grows like \(T=4\pi\sqrt B\), or at any other rate.

For an arbitrary family of such sample sources and cutoffs \(T_a\), whenever the norms are nonzero,

$$
\frac1a\log\|H_{\sigma_a}\|_{r,T_a}
-\frac1a\log\|U_{\sigma_a}\|_{r,T_a}
\longrightarrow0.
\tag{18}
$$

Zero norms agree as well by invertibility. This is an exact comparison of leading exponential rates, retaining every arithmetic denominator.

## Location of the remaining gain

The sampled complete functional is

$$
\sum_{J,n}d_{J,n}(Rf)_J(E_n).
\tag{19}
$$

The [physical sample Bessel estimate](physical-sample-bessel.md) bounds the exterior sample map in the actual positive energy \(Q_B(f)\), with a polynomial loss. On a fixed macroscopic exterior block its natural weighted \(\ell^2\) coefficient norm and the corresponding polynomially weighted \(\ell^1\) norm have the same exponential rate. That change of norm alone therefore supplies no second Padé factor.

Equation (17) gives a separate restriction on a proposed arithmetic explanation for such a factor: even for a genuinely signed sample sequence, the full scalar arithmetic sum and the scalar cosine transform have equivalent square norms after the known rank term is removed. Arithmetic denominators do not act as an exponentially strong smoothing operator in this norm.

The norm (13) is a norm of an output response. It is not \(Q_B(f)\), and it is not the inverse-energy norm of the source. In particular, (17) does not compare \(P_B^{-1}\) to an ordinary cosine-transform norm, does not control a nonzero-spin source, and does not rule out cancellation between scalar and nonzero-spin source contributions. A second gain can still occur through those actual-energy or cross-row mechanisms. Such a gain needs a further estimate relating them to the signed source, rather than a substitution of an unweighted Fourier Parseval identity for the positive repair form.
