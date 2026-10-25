# An exact null seed and growing scalar inverse capacity

The scalar square-root inverse capacity is not bounded by any polynomial in the band cutoff. There is an explicit noncompact scalar seed with zero ordinary mass, a nonzero square-root moment, a stretched-exponential tail, and exactly zero completed modular measure. Truncating this seed gives

$$
\langle g,P_C^{-1}g\rangle\ge \exp(c C^{1/3})
\quad\text{for all sufficiently large }C
\tag{NPL-1}
$$

for a fixed $c>0$. This strengthens the polynomial lower bound in [the constant-mode transition](neutral-cone-asymptotic.md) and excludes a polynomial upper estimate for that particular inverse direction. It is compatible with a subexponential upper bound, which remains unproved.

The seed also shows that the square-root moment can be changed without changing the completed modular spectrum if one permits its fixed decaying scalar tail. Compact support is essential to the corresponding inverse-price obstruction. No sign of the actual price on a fixed macroscopic annulus, and no sign of its full-vacuum affine budget, is inferred here.

The [entry](../ENTRY.md) was reread in full. The only scattering input is the accepted scalar unitary operator in [infinite scalar synthesis](infinite-spectrum.md), with its precise rank term. Full-spin positivity, ordinary completion and the physical kernel estimate are those of [shaped inversion](shaped-inverse.md) and [neutral seed propagation](neutral-seed-propagation.md). The derivation below is new, uses no numerical certificate, and awaits independent review.

## Explicit source

Use the physical scalar measure $d\omega_0=dE/E$. Define

$$
\begin{aligned}
b(x)&=(x^2-x)e^{-x}-(x^{-2}-x^{-1})e^{-1/x},\\
b_*&=\frac{3\sqrt\pi}{4\sqrt2},\\
f(E)&=\sum_{n\ge1}b(2E/n^2)+b_*\sqrt E,
\qquad E>0.
\end{aligned}
\tag{NPL-2}
$$

The summands are $O_K(n^{-2})$ on every compact positive energy interval $K$, with the same local convergence after any fixed number of derivatives. Thus (NPL-2) defines an actual smooth density, not a formal arithmetic series. At the scalar origin,

$$
f(E)=b_*\sqrt E-2\zeta(2)E+O(E^2)
=b_*\sqrt E-\frac{\pi^2}{3}E+O(E^2).
\tag{NPL-3}
$$

The terms containing $e^{-n^2/(2E)}$ are flat there. The $\sqrt E$ counterterm will cancel exactly at large energy; bounding it separately from the series would lose the tail estimate.

## Poisson cancellation and tail

Define the even function

$$
\begin{aligned}
a(s)&=b(s^{-2})\\
&=(s^{-4}-s^{-2})e^{-1/s^2}-(s^4-s^2)e^{-s^2},
\qquad a(0)=0,\\
\widehat a(\xi)&=\int_{\mathbb R}a(s)e^{-2\pi i\xi s}\,ds.
\end{aligned}
\tag{NPL-4}
$$

The apparent singularity at zero is removable: its first term is flat, and its second is an ordinary even analytic function. At infinity $a(s)=O(s^{-2})$, and every derivative is integrable. Direct gamma integration gives

$$
\int_{\mathbb R}a(s)\,ds
=\int_0^\infty x^{-1/2}b(x)\,\frac{dx}{x}
=-\frac{3\sqrt\pi}{4}.
\tag{NPL-5}
$$

For $L=\sqrt{2E}$, ordinary Poisson summation and $a(0)=0$ therefore yield

$$
\sum_{n\ge1}b(2E/n^2)
=-\frac{3\sqrt\pi}{8}L
+L\sum_{m\ge1}\widehat a(mL),
\qquad
\boxed{f(E)=L\sum_{m\ge1}\widehat a(mL).}
\tag{NPL-6}
$$

All sums here converge absolutely. The next estimate also supplies the required integrability of the Fourier transform, so Poisson summation follows either by smoothing and dominated convergence or directly from its integrable function-and-transform form.

There are fixed $A,B>0$ such that

$$
\|a^{(N)}\|_{L^1(\mathbb R)}
\le A B^N(N!)^{3/2}\qquad(N\ge0).
\tag{NPL-7}
$$

For completeness, apply Cauchy's estimate to the first term of (NPL-4) on circles $|z-s|=\eta s$, with fixed $0<\eta<1/8$ and $s>0$. On these circles $\operatorname{Re}z^{-2}\ge c/s^2$. Hence its $N$th derivative is bounded by

$$
C N!\eta^{-N}(s^{-N-4}+s^{-N-2})e^{-c/s^2}.
\tag{NPL-8}
$$

Integration over $s>0$ gives gamma factors proportional to $\Gamma((N+3)/2)$ and $\Gamma((N+1)/2)$. These are bounded by a fixed exponential in $N$ times $(N!)^{1/2}$. Reflection gives the negative half-line. The polynomial times Gaussian in (NPL-4) has an even smaller bound, by Cauchy estimates on fixed-radius circles and the integrability of the resulting Gaussian majorant. This proves (NPL-7).

Integrating the Fourier transform by parts $N$ times and choosing $N$ of order $|\xi|^{2/3}$ now gives fixed $A_1,c_1>0$ with

$$
|\widehat a(\xi)|\le A_1e^{-c_1|\xi|^{2/3}}.
\tag{NPL-9}
$$

Substitute this in (NPL-6). For $L\ge1$, the sum over $m$ is bounded by a fixed multiple of $e^{-c_1L^{2/3}/2}$, and the factor $L$ can be absorbed by reducing the exponent coefficient. Consequently

$$
\boxed{|f(E)|\le A_2e^{-c_2E^{1/3}}\qquad(E\ge1)}
\tag{NPL-10}
$$

for fixed positive constants. In particular, $f\,dE/E$ has finite ordinary variation, finite square-root-weighted variation, every positive energy moment, and an $L^2(dE/E)$ density. These are actual tail statements for the complete signed series in (NPL-2).

## Mellin identity and exact moment

Use the convention $\mathcal M f(q)=\int_0^\infty E^qf(E)\,dE/E$. Direct integration of the two terms of $b$ gives

$$
\int_0^\infty x^qb(x)\,\frac{dx}{x}
=q^2[\Gamma(q)-\Gamma(-q)]
\qquad(-1<\operatorname{Re}q<1),
\tag{NPL-11}
$$

with the removable value at $q=0$. For example, the first term integrates to $\Gamma(q+2)-\Gamma(q+1)=q^2\Gamma(q)$, initially valid for $\operatorname{Re}q>-1$; the second follows by $x\mapsto1/x$ and is valid for $\operatorname{Re}q<1$.

The raw series in (NPL-2), before its counterterm, therefore has the absolutely convergent Mellin transform

$$
F(q)=2^{-q}\zeta(-2q)q^2[\Gamma(q)-\Gamma(-q)]
\qquad(-1<\operatorname{Re}q<-1/2).
\tag{NPL-12}
$$

Its pole at $q=-1/2$ has residue $b_*$. The corrected density has

$$
\boxed{\mathcal M f(q)=F(q)\qquad(\operatorname{Re}q>-1/2).}
\tag{NPL-13}
$$

One can justify the continuation without assigning a convergent integral to the counterterm alone. Write the raw series as $f(E)-b_*\sqrt E$, split its Mellin integral at $E=1$, and retain $b_* /(q+1/2)$ explicitly. On the initial strip the result is

$$
\int_0^1 [f(E)-b_*\sqrt E]E^q\,\frac{dE}{E}
+\int_1^\infty f(E)E^q\,\frac{dE}{E}
+\frac{b_*}{q+1/2}.
\tag{NPL-14}
$$

By (NPL-3) and (NPL-10), this is meromorphic for $\operatorname{Re}q>-1$, with just the displayed pole. On the right of that pole it is exactly the ordinary Mellin transform of $f$. This proves (NPL-13). The apparent gamma poles at positive integers cancel the zeta trivial zeros, consistently with the analytic ordinary integral there.

At the two needed moments,

$$
\boxed{
\int_0^\infty f(E)\,\frac{dE}{E}=F(0)=0,
\qquad
m_g(f)=F(1/2)=-\frac{\sqrt\pi}{16\sqrt2}\ne0.}
\tag{NPL-15}
$$

In particular $b_*=-12m_g(f)$, in agreement with the origin relation found for the finite-band inverse price.

## Vanishing of the complete modular measure

Let $\mathsf S$ denote the scalar unitary scattering operator from [infinite scalar synthesis](infinite-spectrum.md). Its kernel is exactly

$$
R_{00}(E,E')=
\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\!\left(\frac{4\pi\sqrt{EE'}}m\right)-1\right]
+12\sqrt{EE'},
\tag{NPL-16}
$$

and its real Mellin multiplier is $K(r)=2^{2ir}\zeta(2ir)/\zeta(-2ir)$. With $q=ir$, the oddness of $q^2[\Gamma(q)-\Gamma(-q)]$ gives

$$
F(-q)+2^{2q}\frac{\zeta(2q)}{\zeta(-2q)}F(q)=0.
\tag{NPL-17}
$$

The Fourier transform in $\log E$ is $F(-ir)$. Thus (NPL-17) says precisely $\mathsf Sf=-f$, and

$$
\langle f,(1+\mathsf S)f\rangle=0.
\tag{NPL-18}
$$

This scalar quadratic form is also the full completed quadratic form of the seed supported on row zero. All scalar arithmetic denominators and the rank term are already included in (NPL-16).

The zero extends to every output spin. To justify that assertion on the actual domain, truncate $f$ at energy $L$ and pair with any compact full-spin Hilbert test $u$. The accepted full positive form gives

$$
|Q(f\mathbf1_{E\le L},u)|^2
\le Q(f\mathbf1_{E\le L})Q(u).
\tag{NPL-19}
$$

The scalar kernel bound $|R_{00}(E,E')|\le(36\pi+12)\sqrt{EE'}$, together with (NPL-3) and (NPL-10), shows that the right side tends to zero. For a scalar input, the same physical bound is uniform in every output spin: the continued constant is absent, and the regular kernel estimate retains all arithmetic denominators. It therefore permits the limit in the left side. Consequently $Q(f,u)=0$ for every such $u$, and

$$
\boxed{f\,d\omega_0+(Rf)\,d\Omega=0
\quad\text{on the entire positive-energy cone}.}
\tag{NPL-20}
$$

The threshold coefficient is also zero: the seed is scalar and has ordinary mass zero by (NPL-15), so $t(f)=-\int f\,d\omega_0=0$.

This is a legal noncompact completion identity. Its compact truncations converge in ordinary weighted variation. Their induced measures converge in every thermal norm by the uniform scalar-input kernel bound; summing the resulting polynomial output envelope over physical spins is thermally finite. Hence their modular functions converge uniformly on compact subsets of the upper half-plane. The limit has the zero measure (NPL-20) and zero threshold. It is the zero completed modular function, with no polar term or hidden threshold residue.

Before adding the scalar rank completion, the same seed represents a nonzero automorphic constant: its canonical positive-energy density is $-12m_g(f)g$, whose reduced transform is $-12m_g(f)/\sqrt2=3\sqrt\pi/8$. The rank completion cancels exactly that constant. Thus this null seed is not orthogonal to the square-root functional; the nonzero moment in (NPL-15) is essential.

## Consequence for the actual inverse

Set $f_C=\mathbf1_{[0,C]}f$ and $r_C=f-f_C$. Since $(1+\mathsf S)f=0$ and $\mathsf S$ is a selfadjoint unitary operator,

$$
Q(f_C)=Q(r_C)\le2\|r_C\|_{L^2(dE/E)}^2.
\tag{NPL-21}
$$

The trial is supported in the scalar row of $\Omega_C$, so the left side is exactly the full all-spin band's quadratic form on that trial. By (NPL-10), for suitable fixed $A_3,c_3>0$ and a fixed power $M$,

$$
Q(f_C)\le A_3(1+C)^M e^{-c_3 C^{1/3}},
\qquad
\langle g,f_C\rangle\longrightarrow m_g(f)\ne0.
\tag{NPL-22}
$$

The full variational capacity therefore satisfies

$$
t_C=\langle g,P_C^{-1}g\rangle
\ge\frac{|\langle g,f_C\rangle|^2}{Q(f_C)}
\ge A_4^{-1}(1+C)^{-M}e^{c_3 C^{1/3}}.
\tag{NPL-23}
$$

Absorbing the fixed power proves (NPL-1). The result concerns the actual inverse with every spin row present; scalar restriction is used only to supply an allowed trial, never to replace that inverse. It does not yield an exponential-in-$C$ lower bound or an upper bound of any kind.

## Scope of the scalar constraint

Normalize $\psi=f/m_g(f)$. Then $m_g(\psi)=1$, every row mass of $\psi$ is zero, and its completed modular measure vanishes. For any compact signed seed $\chi$ with a finite square-root moment, the replacement

$$
\chi\longmapsto\chi-m_g(\chi)\psi\,d\omega_0
\tag{NPL-24}
$$

sets that moment to zero while preserving all row masses, every atom, the threshold coefficient, and the entire completed modular spectrum. It introduces one fixed stretched-exponential scalar tail. For support in $\Omega_C$, $|m_g(\chi)|\le\sqrt C\,\|\chi\|_{\mathrm{TV}}$, so the extra ordinary variation costs only a polynomial factor in $C$ times the original variation. Compact support itself is not preserved.

This does not imply that a compact neutral seed can be replaced at negligible compact inverse cost. Equation (NPL-23) gives the opposite warning: truncating a globally invisible scalar direction produces an increasingly expensive inverse constraint. Nor does the null seed determine whether the price $h_C=P_C^{-1}g$ is positive, negative, or sign-changing on $E/C\in[5/12,1]$. The negative near-origin interval in the preceding result may remain inside the excluded band. The macroscopic annulus sign and its full-vacuum affine budget are still open.
