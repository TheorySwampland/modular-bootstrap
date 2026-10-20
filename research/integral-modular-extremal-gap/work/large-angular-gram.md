# Actual source control beyond the angular bandwidth

The angular window family can be extended beyond the raw MWK bandwidth \(\sqrt a\). A concrete choice is \(M=\lfloor B^{2/3}\rfloor\) angular modes, with one common Bessel order of size \(M\). Every eigenvalue of their actual energy Gram matrix still has rate \(-8\pi B\), and the unchanged rational compensator controls every linear combination with the same strict source margin.

The main changes are a discrete polynomial interpolation estimate on actual integer-spin rows and a positive integral estimate for growing-order modified Bessel functions. They avoid the earlier requirements \(E\gtrsim M^2\) and \(M=o(B^{1/4})\).

The [entry](../ENTRY.md) was read in full. The exact harmonic construction, full-kernel null identity, adjacent-order module, and exterior form identity are those in [growing-angular-gram.md](growing-angular-gram.md). The source contraction uses the coefficient-and-Gram interface in [growing-angular-source.md](growing-angular-source.md). All arithmetic and scalar rank terms remain in the energy. This does not identify the resulting span with the complete small spectral block.

## Window and statement

For sufficiently large \(B\), choose an integer \(M\) satisfying

$$
\sqrt B\le M,\qquad M\log B=o(B),
\tag{1}
$$

and put

$$
\nu=8M+32,\qquad R_*=M\log B,\qquad \Lambda=4\pi B.
\tag{2}
$$

The choice \(M=\lfloor B^{2/3}\rfloor\) satisfies (1). Define

$$
\begin{aligned}
f_{n,B}(E)&=\mathbf1_{E\le B}(1-E/B)^{n/2}
 I_n(\Lambda\sqrt{1-E/B}),\\
T_{n,B}(E)&=\mathcal Hf_{n,B}(E),\\
d_\nu&=I_\nu(\Lambda)-I_{\nu+1}(\Lambda),\\
v_{\nu,B}&=(f_{\nu,B}-T_{\nu,B})/d_\nu.
\end{aligned}
\tag{3}
$$

With momentum coordinates \(E=|p|^2/2\), let

$$
H_{4m}(p)=\operatorname{Re}(p_L+ip_R)^{4m},
\qquad a^\dagger=p-\frac1{2\pi}\nabla_p.
\tag{4}
$$

For \(1\le m\le M\), set

$$
V_{B,m}
=\frac{H_{4m}(a^\dagger)v_{\nu,B}}
 {2^{4m}(2R_*)^{2m}},
\qquad
F_{B,m}=\mathbf1_{\Omega_B}V_{B,m}.
\tag{5}
$$

These are the same exact harmonic construction with a different growing order and normalization. Each \(V_{B,m}\) is separately even, Fourier odd, and zero at the origin. The regularity margin \(\nu-4m\ge4M+32\) admits the established smooth approximation and full corrected completion identity. Consequently

$$
(I+R)V_{B,m}=0.
\tag{6}
$$

Uniformly over all complex coefficient vectors \(c\in\mathbb C^M\),

$$
\boxed{
e^{-8\pi B-o(B)}\|c\|_2^2
\le Q_B\left(\sum_{m=1}^Mc_mF_{B,m}\right)
\le e^{-8\pi B+o(B)}\|c\|_2^2.
}
\tag{7}
$$

The two errors are uniform over the coefficient sphere. For \(B=\beta a\), \(\beta=9/25\), and the unchanged complete source \(h_a=(R\nu_a)_{\Omega_B}\), the source consequence is

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\substack{F\in\operatorname{span}\{F_{B,m}\}\\F\ne0}}
\frac{|\langle F,h_a\rangle|}{\sqrt{Q_B(F)}}
\le R_{\rm P}=7.53921761558\ldots
<4\pi\sqrt\beta.
}
\tag{8}
$$

## Positive growing-order estimate

The positive integral representation of \(I_n\), followed by the substitution \(s=x(1-t)\), gives

$$
I_n(x)=\frac{e^x}{\sqrt{2\pi x}}
\frac1{\Gamma(n+\tfrac12)}
\int_0^{2x}e^{-s}s^{n-1/2}
\left(1-\frac{s}{2x}\right)^{n-1/2}\,ds.
\tag{9}
$$

The starting representation is [DLMF 10.32.2](https://dlmf.nist.gov/10.32.E2). Equation (9) is useful because all its terms are positive.

Integration by parts in that representation gives \(I_{n+1}/I_n\) as the average of \(t\). Therefore

$$
I_n(x)-I_{n+1}(x)
=\frac{e^x}{\sqrt{2\pi}\,x^{3/2}}
\frac1{\Gamma(n+\tfrac12)}
\int_0^{2x}e^{-s}s^{n+1/2}
\left(1-\frac{s}{2x}\right)^{n-1/2}\,ds.
\tag{10}
$$

For integers \(n\ge1\) and \(x\ge8(n+1)\), these formulas imply absolute bounds

$$
\begin{aligned}
c\,\frac{e^x}{\sqrt x}e^{-C(n+1)^2/x}
&\le I_n(x)\le C\,\frac{e^x}{\sqrt x},\\
c\,\frac{n+1}{x^{3/2}}e^x e^{-C(n+1)^2/x}
&\le I_n(x)-I_{n+1}(x)
\le C\,\frac{n+1}{x^{3/2}}e^x.
\end{aligned}
\tag{11}
$$

To see the lower bounds directly, regard the integrals as gamma expectations and restrict \(s\) to a fixed-probability interval \([c_1(n+1),c_2(n+1)]\). On that interval,
\(\log(1-s/(2x))\ge-Cs/x\), so the additional factor is at least \(e^{-C(n+1)^2/x}\). The same interval supplies the factor \(n+1\) in (10). The upper bounds follow by removing the factor at most one and integrating the gamma density. Constants for the finitely many small \(n\) are absorbed into \(c,C\).

In particular,

$$
\log d_\nu=\Lambda+O(\nu^2/\Lambda+\log B)
=4\pi B+o(B).
\tag{12}
$$

No expansion with a small relative error in \(\nu^2/B\) is being used.

## Uniform interior amplitude

Write \(A=1-(2\pi)^{-1}\partial_E\), and

$$
a_L(E)=2^{-L}A^Lv_{\nu,B}(E).
\tag{13}
$$

The exact derivative identities give

$$
a_L(E)=\frac1{d_\nu}2^{-L}
\sum_{k=0}^L\binom Lk
\bigl[f_{\nu-k,B}(E)-T_{\nu+k,B}(E)\bigr].
\tag{14}
$$

On the unit shell \(R_*\le E\le R_*+1\), put \(s=1-E/B\) and \(x=\Lambda\sqrt s\). Then \(s\to1\), \(x\asymp B\), and

$$
\begin{aligned}
f_{\nu-k,B}(E)&=s^{(\nu-k)/2}I_{\nu-k}(x),\\
T_{\nu+k,B}(E)&=s^{-(\nu+k+1)/2}I_{\nu+k+1}(x).
\end{aligned}
\tag{15}
$$

For \(0\le k\le4M\), the ratio is bounded by (11):

$$
\begin{aligned}
\frac{f_{\nu-k,B}(E)}{T_{\nu+k,B}(E)}
&=s^{\nu+1/2}
\frac{I_{\nu-k}(x)}{I_{\nu+k+1}(x)}\\
&\le C\exp\left[
-\frac{\nu E}{B}
+\frac{C(\nu+k+2)^2}{B}
\right]\\
&\le C\exp\left[
-c\,\frac{M^2\log B}{B}
\right]\longrightarrow0.
\end{aligned}
\tag{16}
$$

The final limit is uniform because \(M\ge\sqrt B\). Thus every summand in (14) has the same negative sign, and its \(T\) term dominates by at least a factor two for sufficiently large \(B\).

Using the lower bound for \(I_{\nu+k+1}(x)\), the upper bound for \(d_\nu\), and
\(\Lambda-x=O(R_*)\), one obtains

$$
\frac{T_{\nu+k,B}(E)}{d_\nu}
\ge\exp[-C(R_*+\nu^2/B+\log B)].
\tag{17}
$$

The binomial coefficients in (14), divided by \(2^L\), sum to one. Hence

$$
\boxed{
|a_{4m}(E)|
\ge\exp[-C(M\log B+M^2/B+\log B)]
=e^{-o(B)}
}
\tag{18}
$$

uniformly on the shell and over \(1\le m\le M\). This is the needed amplitude lower bound; a Gaussian asymptotic with uniform relative error is unnecessary.

## Interpolation on actual integer rows

For \(E\ge8M\), consider

$$
P(t)=\sum_{m=1}^M b_mT_{2m}(t),
\qquad \deg P\le d=2M,
\tag{19}
$$

where \(T_k\) is the Chebyshev polynomial. Choose integers

$$
J_\ell=\operatorname{round}\left[E\left(-\frac12+\frac{\ell}{d}\right)\right],
\qquad
t_\ell=J_\ell/E,
\qquad 0\le\ell\le d.
\tag{20}
$$

They are distinct physical rows and lie inside \([-3/4,3/4]\). Their separations satisfy

$$
|t_\ell-t_k|\ge\frac{|\ell-k|}{2d}.
\tag{21}
$$

For \(|t|\le1\), each Lagrange numerator factor is at most two. Thus the interpolation formula gives

$$
\begin{aligned}
|P(t)|
&\le
\max_\ell|P(t_\ell)|
\sum_{\ell=0}^d
\frac{(4d)^d}{\ell!(d-\ell)!}\\
&\le (8e)^d\max_\ell|P(t_\ell)|.
\end{aligned}
\tag{22}
$$

Chebyshev orthogonality on \([-1,1]\) implies
\(\|b\|_2\le C\|P\|_\infty\). Since each selected row has
\(1/\sqrt{E^2-J_\ell^2}\ge1/E\),

$$
\boxed{
\sum_{|J|<E}
\frac{|P(J/E)|^2}{\sqrt{E^2-J^2}}
\ge \frac{e^{-CM}}E\sum_{m=1}^M|b_m|^2.
}
\tag{23}
$$

This weaker conditioning estimate permits many more angular modes than a quadrature argument requiring a uniformly bounded frame constant. Its cost is harmless at the present exponential scale. Only actual integer rows were used; no continuous-spin measure was substituted.

The harmonic identity is exact:

$$
\sum_{m=1}^Mc_mV_{B,m}(E,J)
=\sum_{m=1}^M
c_m(E/R_*)^{2m}a_{4m}(E)
T_{2m}(J/E).
\tag{24}
$$

On \(E\in[R_*,R_*+1]\), one has \((E/R_*)^{2m}\ge1\), and the shell is contained in \(\Omega_B\). Apply (23) pointwise, then (18), and integrate. This proves the full actual Hilbert Gram bound

$$
\boxed{
\left\|\sum_{m=1}^Mc_mF_{B,m}\right\|^2
\ge e^{-o(B)}\|c\|_2^2.
}
\tag{25}
$$

All cancellations between angular modes are covered.

## Exterior energy

Outside \(\Omega_B\), \(E\ge B\), so the compact term vanishes. The exact exterior formula is

$$
W_{B,m}
=-\mathbf1_{\Omega_B^c}
\frac{H_{4m}(p)}{(2R_*)^{2m}d_\nu}
2^{-4m}\sum_{k=0}^{4m}\binom{4m}{k}
T_{\nu+k,B}(E).
\tag{26}
$$

For \(B\le E\le2B\), the entire Bessel quotient estimate
\(|J_n(t)/t^n|\le(2^nn!)^{-1}\), together with (11), bounds the right side by

$$
\exp[-4\pi B+C(M\log B+M^2/B+\log B)].
\tag{27}
$$

For \(E\ge2B\), use \(|J_n(t)|\le1\) and

$$
|T_{\nu+k,B}(E)|
\le(E/B-1)^{-(\nu+k+1)/2}.
\tag{28}
$$

The harmonic factor grows at most as \(E^{2m}\), while
\(\nu-4m\ge4M+32\). Thus the same actual all-spin annular measure bound and dyadic summation as in the earlier angular construction give

$$
\begin{aligned}
\int(1+E)^2|W_{B,m}|\,d\omega
&\le e^{-4\pi B+o(B)},\\
\|W_{B,m}\|^2&\le e^{-8\pi B+o(B)},
\end{aligned}
\tag{29}
$$

uniformly in \(m\). The \(o(B)\) can be bounded by a constant times
\(M\log B+M^2/B+\log B\).

The full physical kernel bound makes the exterior form absolutely convergent. Summing over coefficients, with the polynomial factor \(M\) absorbed in \(e^{o(B)}\), gives

$$
Q\left(\sum_mc_mW_{B,m}\right)
\le e^{-8\pi B+o(B)}\|c\|_2^2.
\tag{30}
$$

The exact null identity equates this to the interior energy. The accepted shaped coercivity,
\(\|P_{\Omega_B}^{-1}\|\le e^{8\pi B+o(B)}\), combined with (25), gives the opposite inequality in (7).

The same tail estimate also gives, uniformly on every fixed physical band \(E\le C_1B\),

$$
q_{B,m}:=-RF_{B,m}=V_{B,m}+RW_{B,m},
\qquad
|(RW_{B,m})_J(E)|
\le\sqrt E\,e^{-4\pi B+o(B)}.
\tag{31}
$$

This includes the scalar origin behavior needed in ordinary source pairings.

## Unchanged transport budget

The adjacent-order reduction remains exact for every finite order. With \(t=E/B-1\), the coefficient row of \(V_{B,m}\) in the same two-Bessel basis has

$$
r=12M,\qquad \deg\mathsf T_{m,J}\le22M+32.
\tag{32}
$$

The old fixed-order normalization estimate is replaced using (11):

$$
\frac{d_{33}}{d_\nu}
\le\exp[C(\nu^2/B+\log B)].
\tag{33}
$$

The recurrence, harmonic coefficients, and normalization consequently obey

$$
\|\mathsf T_{m,J}\|_{\rm coeff,1}
\le\exp[C(M\log B+M^2/B+\log B)]
=e^{o(B)}
\tag{34}
$$

uniformly for every used source spin \(|J|\le\kappa a\). No constant-order bound for \(d_{33}/d_\nu\) has been assumed.

Since \(M=o(a/\log a)\), the unchanged budget \(K=\lfloor10^{-4}a\rfloor\) eventually satisfies

$$
12M\le K,\qquad
\deg\mathsf T_{m,J}-12M\le10M+32\le K+33.
\tag{35}
$$

Thus the exact module transport applies to every vector in this family. Its coefficient losses, the full tail replacement (31), and the number of modes are all subexponential. The retained low source block is treated as in the existing complete-source proof; the present coefficients there are likewise bounded by \(e^{o(a)}\).

The full signed source estimate therefore gives, uniformly over the basis,

$$
|\langle F_{B,m},h_a\rangle|
\le\exp[(R_{\rm P}-4\pi\beta+o(1))a].
\tag{36}
$$

Cauchy–Schwarz in the \(M\)-dimensional coefficient index and the Gram lower bound (7) prove (8). This uses the complete MWK source, all source spin rows, the unit atom, and the same compensator; it is not a leading-density-only estimate.

## Projection into the actual small spectral block

The same family yields a controlled subspace inside the actual low spectral block, not just vectors of small Rayleigh quotient. At \(B=\beta a\), put

$$
\Pi_a=\mathbf1_{(0,e^{-a}]}(P_{\Omega_B}),
\qquad \widehat F_{B,m}=\Pi_aF_{B,m}.
\tag{37}
$$

For \(F_c=\sum_mc_mF_{B,m}\), the spectral theorem and (7) give

$$
\|(I-\Pi_a)F_c\|^2
\le e^aQ_B(F_c)
\le e^{-(8\pi\beta-1)a+o(a)}\|c\|_2^2.
\tag{38}
$$

This error is exponentially smaller than the Hilbert Gram lower bound (25). Thus the projected vectors remain independent and have a Hilbert Gram lower bound \(e^{-o(a)}I\). Coercivity and energy monotonicity under a spectral projection show that their energy Gram also satisfies (7).

By [full-boundary-frame.md](full-boundary-frame.md), the actual complementary source has inverse root-energy rate at most

$$
R_{\rm comp}=4\pi\sqrt{.28}+\frac12<7.15.
\tag{39}
$$

Energy Cauchy–Schwarz therefore gives

$$
\begin{aligned}
|\langle(I-\Pi_a)F_c,h_a\rangle|
&\le
\sqrt{Q_B((I-\Pi_a)F_c)}
\|P^{-1/2}(I-\Pi_a)h_a\|\\
&\le
\exp[(R_{\rm comp}-4\pi\beta+o(1))a]\|c\|_2 .
\end{aligned}
\tag{40}
$$

Subtract this from the source pairing of \(F_c\), and use the projected energy Gram. Because \(R_{\rm comp}<R_{\rm P}\), one obtains

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\substack{\widehat F\in
\operatorname{span}\{\widehat F_{B,m}\}\\\widehat F\ne0}}
\frac{|\langle\widehat F,h_a\rangle|}
 {\sqrt{Q_B(\widehat F)}}
\le R_{\rm P}.
}
\tag{41}
$$

Thus an actual \(M\)-dimensional subspace of the \(O(a^2)\)-dimensional low spectral block is controlled, for instance with \(M\asymp a^{2/3}\).

The allowed angular range contains \(m=O(\sqrt a)\) and extends beyond it. Hence the [raw angular bandwidth calculation](angular-source-bandwidth.md) is no longer a scale gap in the controlled angular module. There remains a substantial distinction between this span and the full small spectral block: arbitrary radial profiles, angular degrees proportional to \(a\), and arithmetic correlations are not exhausted by (5). The [complete polynomial response model](polynomial-response-model.md) addresses the entire operator by a different finite-dimensional reduction; its source matrix estimate is still required.
