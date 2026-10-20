# Exact regeneration of a row mass

This note uses only the accepted kernel in [`input/paper/sections/03-local-repair.tex`](../input/paper/sections/03-local-repair.tex). It gives an actual-kernel obstruction to discarding the arithmetic and scalar finite-rank sector in a shaped inverse. All claims below are proved by absolutely convergent series; no numerical premise is needed.

## Main statement

Let

\[
\Omega_B=\{(E,J):|J|<2B,\ |J|<E<\tau_J\},
\qquad \tau_J=B+\frac{J^2}{4B},
\qquad d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}.
\]

Write the accepted operator on \(L^2(\Omega_B,d\omega)\) as

\[
P_\Omega=I+C_\Omega+D_\Omega+12g\otimes g,
\qquad g_J(E)=\delta_{J0}\sqrt E,
\]

where \(C_\Omega\) is the cosine-sum part and \(D_\Omega\) is the continued arithmetic term, constant in both energy variables and zero unless both spins are nonzero.

For every active nonzero spin \(j\), every integer \(N\ge1\), and \(I=[B/4,B/2]\), there is a nonzero real \(f\) supported in scalar row \(I\), giving a finite signed measure \(f\,d\omega\), such that

\[
\int E^{k/2}f_0(E)\,d\omega_0(E)=0
\qquad(0\le k\le N),
\tag{1}
\]

and nevertheless

\[
\boxed{\int_{|j|}^{\tau_j}(P_\Omega f)_j(E)\,d\omega_j(E)
=\|f\|^2>0.}
\tag{2}
\]

Thus all input row masses vanish, as does the scalar square-root moment and any prescribed finite list of scalar half-energy moments. The arithmetic and scalar finite-rank corrections annihilate this input, yet the output regenerates the selected nonzero-spin row mass. This holds for every \(0<|j|<2B\).

## Exact coefficient

Let \(e_j\) be the constant function one in row \(j\), zero elsewhere, and define

\[
h_j(E)=(C_\Omega e_j)_0(E)
=\int_{|j|}^{\tau_j}C_{0,j}(E,x)\,d\omega_j(x).
\]

This is an entire function of scalar output energy \(E\), by the locally uniform convergence of the accepted cosine series. Since inversion permutes the units modulo \(m\), the sum \(S(0,j;m)\) is the Ramanujan sum \(c_m(j)\). The elementary identity

\[
c_m(j)=\sum_{d\mid(m,j)}d\mu(m/d)
\]

gives, for each integer \(n\ge1\),

\[
\sum_{m\ge1}\frac{S(0,j;m)}{m^{2n+1}}
=\frac{\sigma_{-2n}(|j|)}{\zeta(2n+1)}>0.
\tag{3}
\]

Here every series is absolutely convergent. Expanding the two cosines in the accepted kernel yields

\[
\begin{aligned}
[E^n]h_j(E)
={}&2(-1)^n(2\pi)^{2n}
\frac{\sigma_{-2n}(|j|)}{\zeta(2n+1)}\\
&\times\int_{|j|}^{\tau_j}
\sum_{r=0}^{n}
\frac{(x+j)^r(x-j)^{n-r}}{(2r)!(2n-2r)!}
\,d\omega_j(x).
\end{aligned}
\tag{4}
\]

The integral is strictly positive, so every coefficient (4) is nonzero. In particular, \(h_j\) is not a polynomial. Its first coefficient is especially simple:

\[
\boxed{h_j(E)=
-\frac{8\pi^2\sigma_{-2}(|j|)}{\zeta(3)}
\left(B-\frac{j^2}{4B}\right)E+O(E^2),}
\tag{5}
\]

because

\[
\int_{|j|}^{\tau_j}x\,d\omega_j(x)
=\sqrt{\tau_j^2-j^2}=B-\frac{j^2}{4B}>0.
\]

## Finite-moment construction

In \(L^2(I,dE/E)\), let \(\Pi_N\) be the orthogonal projection onto

\[
V_N=\operatorname{span}\{E^{k/2}:0\le k\le N\}.
\]

Define the input by

\[
f_0=\mathbf1_I(h_j-\Pi_Nh_j),\qquad f_J=0\quad(J\ne0).
\tag{6}
\]

This gives all moment cancellations (1). It is nonzero: if \(h_j(E)\) agreed with a polynomial in \(\sqrt E\) on \(I\), real-analytic continuation along \((0,\infty)\) would extend this equality to the origin. Analyticity of \(h_j\) at zero would remove every odd power of \(\sqrt E\), leaving a polynomial in \(E\), contrary to (4).

The projection is completely explicit. With \(a=B/4\), \(b=B/2\), its Gram matrix is

\[
G_{k\ell}=\begin{cases}
\log2,&k+\ell=0,\\
\dfrac{2}{k+\ell}
\left(b^{(k+\ell)/2}-a^{(k+\ell)/2}\right),&k+\ell>0,
\end{cases}
\qquad 0\le k,\ell\le N.
\tag{7}
\]

It is positive definite, since the monomials in \(\sqrt E\) are linearly independent on \(I\). For \(N=1\), this reduces to

\[
G=\begin{pmatrix}
\log2&2(\sqrt{B/2}-\sqrt{B/4})\\
2(\sqrt{B/2}-\sqrt{B/4})&B/4
\end{pmatrix}.
\]

All row masses vanish because the only input row is scalar and the \(k=0\) moment is zero. The \(k=1\) cancellation gives \(\langle g,f\rangle=0\). Hence \((D_\Omega+12g\otimes g)f=0\), and the direct input has no component in row \(j\). Symmetry of the accepted kernel now proves

\[
\begin{aligned}
\langle e_j,P_\Omega f\rangle
&=\langle e_j,C_\Omega f\rangle
=\langle C_\Omega e_j,f\rangle\\
&=\langle h_j,h_j-\Pi_Nh_j\rangle_{L^2(I,dE/E)}
=\|f\|^2>0.
\end{aligned}
\]

This is (2). The same input also annihilates the scalar threshold functional, since every row mass is zero.

## Scalar coupling and flat-band specialization

There is also a scalar finite-rank coupling for every \(B>0\), including when no nonzero-spin row is present. Since \(S(0,0;m)=\varphi(m)\),

\[
C_{0,0}(E,x)=\sum_{m\ge1}\frac{\varphi(m)}m
\left[\cos\!\left(\frac{4\pi\sqrt{Ex}}m\right)-1\right].
\]

For \(h_0=(C_\Omega g)_0\), every coefficient of positive degree is nonzero, using \(\sum_m\varphi(m)m^{-(2n+1)}=\zeta(2n)/\zeta(2n+1)>0\). In particular,

\[
h_0(E)=-\frac{16\pi^2}{3}\frac{\zeta(2)}{\zeta(3)}B^{3/2}E+O(E^2).
\tag{8}
\]

Applying (6) with this \(h_0\) and any \(N\ge1\) gives all the same input moment cancellations, but

\[
\langle g,P_\Omega f\rangle=\|f\|^2>0.
\tag{9}
\]

Thus the scalar square-root condition itself is not preserved either.

For the flat band \(|J|<B\), \(|J|<E<B\), the same proof applies after replacing every upper endpoint \(\tau_j\) by \(B\). The factor \(B-j^2/(4B)\) in (5) then becomes \(\sqrt{B^2-j^2}\). The shaped-domain result is stronger than merely observing that a generic finite-rank perturbation might couple these sectors: the coupling follows from exact coefficients of the accepted modular kernel, and survives arbitrarily many finite input moment constraints. Its size is not estimated here, so this obstruction alone gives no quantitative lower bound on an inverse cost.
