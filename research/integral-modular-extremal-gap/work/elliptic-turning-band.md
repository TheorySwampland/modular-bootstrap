# Elliptic turning band

This note proves a quantitative separation between lower-order elliptic jets and a higher-energy band. The estimate controls the actual thermally weighted Laguerre kernel and its energy derivatives, uniformly over every allowed integer spin. It does not prove a lower singular-value bound for a correction matrix, and therefore does not by itself supply an integralization step.

The polynomials and their exact modular source equations are defined in [elliptic-laguerre-constraint.md](elliptic-laguerre-constraint.md). Here write

\[
b=\pi\sqrt3,\qquad
Q_{mn}(E,J)=e^{-bE}P_{mn}(E,J).
\]

The common factor \(e^{-ba}\) and the spin sign \((-1)^J\) convert \(Q_{mn}\) into the normalized primary jet used there. They do not affect the relative degree separation at fixed charge. All energy derivatives below keep \(J\) fixed.

## Weighted kernel

The generating function is

\[
\begin{aligned}
\sum_{m,n\ge0}Q_{mn}(E,J)w^mz^n
&=\left[\frac{1-wz}{(1-w)(1-z)}\right]^{1/2}e^{-bE}\\
&\quad\times
\exp\left[-b(E+J)\frac{w}{1-w}
-b(E-J)\frac{z}{1-z}\right].
\end{aligned}
\tag{1}
\]

For \(|w|=|z|=r<1\), uncensored support \(E\pm J\ge0\) gives

\[
|Q_{mn}(E,J)|\le
C(r)r^{-(m+n)}e^{-\beta_rE},
\quad
C(r)=\frac{\sqrt{1+r^2}}{1-r},
\quad
\beta_r=b\frac{1-r}{1+r}.
\tag{2}
\]

Differentiating (1) with respect to \(E\) multiplies it by

\[
-b\left[1+\frac{w}{1-w}+\frac{z}{1-z}\right]
=-b\frac{1-wz}{(1-w)(1-z)}.
\]

Consequently, for every integer \(p\ge0\),

\[
\boxed{
|\partial_E^p Q_{mn}(E,J)|
\le C(r)r^{-(m+n)}e^{-\beta_rE}
\left[\frac{b(1+r^2)}{(1-r)^2}\right]^p.
}
\tag{3}
\]

This is a bound on thermally weighted energy velocities when \(p=1\), not on unweighted monomials.

## Lower-order suppression

Fix \(N\ge1\) and a degree separation \(0<D<N\). Put

\[
E_N=\frac{2N}{b},\qquad
r=\frac{\sqrt N-\sqrt D}{\sqrt N+\sqrt D},
\qquad
\mathcal A_N(D)
=2\sqrt{ND}-(N-D)
\log\frac{\sqrt N+\sqrt D}{\sqrt N-\sqrt D}.
\tag{4}
\]

For every \(m+n\le N-D\), every \(E=E_N+\xi\), and every allowed spin \(|J|\le E\), equation (3) yields

\[
\boxed{
|\partial_E^pQ_{mn}(E_N+\xi,J)|
\le
\sqrt{\frac{2N}{D}}
\left[\frac{b(N+D)}{2D}\right]^p
\exp\left[-\mathcal A_N(D)
-b\xi\sqrt{\frac DN}\right].
}
\tag{5}
\]

Indeed, at the value of \(r\) in (4),

\[
\beta_r=b\sqrt{\frac DN},\qquad
\frac{b(1+r^2)}{(1-r)^2}=\frac{b(N+D)}{2D},
\qquad
C(r)\le\sqrt{\frac{2N}{D}}.
\]

The exponential part of (3), with degree \(N-D\) and energy \(E_N\), is exactly \(e^{-\mathcal A_N(D)}\).

There is an elementary useful lower bound

\[
\boxed{
\mathcal A_N(D)\ge\frac{4D^{3/2}}{3\sqrt N}.
}
\tag{6}
\]

To prove it, set \(\delta=D/N\). The derivative with respect to \(\delta\) of

\[
2\sqrt\delta-(1-\delta)
\log\frac{1+\sqrt\delta}{1-\sqrt\delta}
\]

is \(2\operatorname{artanh}\sqrt\delta\ge2\sqrt\delta\), and the expression vanishes at zero. Integration proves (6).

In particular, at the central energy,

\[
|\partial_E^pQ_{mn}(E_N,J)|
\le
\sqrt{\frac{2N}{D}}
\left[\frac{b(N+D)}{2D}\right]^p
\exp\left[-\frac{4D^{3/2}}{3\sqrt N}\right].
\tag{7}
\]

The estimate also controls a genuine band. If \(|\xi|\le W\) and

\[
W\le\frac{2D}{3b},
\tag{8}
\]

then

\[
\boxed{
|\partial_E^pQ_{mn}(E_N+\xi,J)|
\le
\sqrt{\frac{2N}{D}}
\left[\frac{b(N+D)}{2D}\right]^p
\exp\left[-\frac{2D^{3/2}}{3\sqrt N}\right].
}
\tag{9}
\]

Thus \(D\) larger than \(N^{1/3}\) produces exponential suppression on the scale \(D^{3/2}/\sqrt N\). For example, when \(D=\sqrt N\), fixed-order derivatives of every jet of degree at most \(N-\sqrt N\) are bounded, throughout the band (8), by

\[
O_{b,p}\!\left(N^{(2p+1)/4}
e^{-\frac23N^{1/4}}\right).
\tag{10}
\]

No asymptotic Laguerre formula is needed for these uniform bounds.

## New-degree upper bound

For comparison, all jets through degree \(N\) have only a polynomial upper cost in the same energy region. Let \(|\xi|\le W\) and take

\[
t=\frac1{N^{1/3}+bW},\qquad r=e^{-t}.
\]

Since \(N\ge1\), one has \(0<t\le1\). For \(m+n\le N\), the exponential factor in (3) is at most

\[
\exp\left[N\left(t-2\tanh\frac t2\right)
+bW\tanh\frac t2\right]
\le e^{7/12}.
\]

Here \(t-2\tanh(t/2)\le t^3/12\), \(Nt^3\le1\), and \(bWt\le1\). Also

\[
C(e^{-t})\le\frac{2\sqrt2}{t},\qquad
\frac{b(1+e^{-2t})}{(1-e^{-t})^2}\le\frac{8b}{t^2}.
\]

It follows that

\[
\boxed{
|\partial_E^pQ_{mn}(E_N+\xi,J)|
\le
2\sqrt2e^{7/12}(8b)^p
(N^{1/3}+bW)^{2p+1}.
}
\tag{11}
\]

At \(W=0\), this is \(O_{b,p}(N^{(2p+1)/3})\). At \(W=O(\sqrt N)\), it is \(O_{b,p}(N^{(2p+1)/2})\). The bound is uniform in spin and requires no parity symmetry.

## Construction consequence and missing input

Equations (9) and (11) identify a concrete scale for a correction using high-energy atoms: a band centered at \(E=2N/b\), of width proportional to \(\sqrt N\), affects all degrees below \(N-\sqrt N\) by a superpolynomially small amount, while the upper bounds for its response through degree \(N\) remain polynomial. The statement applies directly to energy derivatives and therefore to the Jacobian used when moving actual spectral nodes.

This does not establish that the newest block can be corrected. Upper bounds permit an identically zero or singular response. A usable construction still needs a lower singular-value estimate for the chosen new-jet matrix on actual occupied spin rows, enough movable positive spectral weight in the band, and a quantitative solution that preserves previously fixed equations exactly. Those requirements are not implied by the present lemma.

The scale \(E=2N/b\) also explains the limiting degree/energy ratio \(N/E=b/2\) in the earlier Cauchy tail analysis. The estimate here provides a quantitative margin below that ratio, including the physical energy derivative, rather than an independent exclusion of any proposed gap.
