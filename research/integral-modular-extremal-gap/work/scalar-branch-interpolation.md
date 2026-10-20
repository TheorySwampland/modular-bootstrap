# Scalar branch in complete response interpolation

Removing the finite exceptional zeros from the window denominator gives a simpler complete interpolation formula. Every entire response is represented by its values at the positive window zeros and finitely many polynomial coordinates. The scalar square-root term has, in addition, one explicit positive Stieltjes profile. Thus the scalar deficit in [complete response interpolation](response-interpolation.md) can be expressed without an unknown entire remainder or an implicit subtraction of an infinite sample sum.

The Stieltjes measure is positive and has uniformly bounded nonzero mass. As the band grows, it converges to an explicit Gamma density. Its kernel has the same leading interior exponential action as the window product. This identifies the scalar coordinate precisely; it does not bound the current source's pairing with that coordinate, or prove the full inverse-energy target.

The successor [integer multiplicity construction](scalar-multiplicity-cancellation.md) bounds this scalar coordinate after a finite transport augmentation and an allowed change of the positive integer multiplicity at the gap. It leaves the complete signed physical-sample term unresolved.

The [entry](../ENTRY.md) was read in full. The accepted inputs are the genus-zero product and uniform real-zero count in [the zero theorem](real-zero.md), the large-circle and derivative estimates in [the radial ratio theorem](radial-ratio-residue.md), and the full-response sampling argument in [response interpolation](response-interpolation.md). No earlier numerical certificate is repeated.

## Positive-zero denominator

Let \(B\) be sufficiently large, and write the established entire window factorization as

\[
v_B(E)=C_B E H_B(E)\Pi_B(E),
\qquad
\Pi_B(E)=\prod_{n\ge1}\left(1-\frac{E}{E_n(B)}\right).
\tag{1}
\]

Here \(E_n(B)>B\) are all the simple positive zeros above the turning point. The polynomial \(H_B\) contains the two nonzero origin zeros and all nonreal zeros, with multiplicity; its degree \(k_B\) is at most \(68\). In particular,

\[
\Pi_B(0)=1,\qquad
\Pi_B(E)>0\quad(E<B,\ E\in\mathbb R).
\tag{2}
\]

The uniform zero count gives

\[
E_n(B)=B+\frac{n^2}{16B}
+O\left(\frac{n+1}{B}\right),
\tag{3}
\]

where the implied constant is independent of \(n\) and large \(B\). All the zeros themselves remain strictly above \(B\); the error in (3) is not used as a lower bound for the first few zeros.

On the selected large circles of the earlier interpolation proof,

\[
E=B+\frac{R_\ell^2}{16\pi^2B}e^{i\theta},
\qquad
R_\ell-\frac{67\pi}{4}\in\pi\mathbb Z,
\]

equation (1) and the established window lower bound imply

\[
|\Pi_B(E)|
\ge c_B R_\ell^{61/2-2k_B}
\exp\left[R_\ell|\sin(\theta/2)|\right].
\tag{4}
\]

Constants in this contour statement may depend on the fixed band. The uniform large-band estimates below follow instead from (3).

## Entire interpolation

Fix a regular point \(E_*\in(0,B)\) and an integer

\[
L\ge k_B+2.
\tag{5}
\]

One may use the single choice \(L=70\) for every sufficiently large band. Define the entire cardinal functions

\[
\mathcal D_{n,L}(E)
=\frac{\Pi_B(E)}{\Pi_B'(E_n)}
\frac{(E-E_*)^L}{(E_n-E_*)^L(E-E_n)}.
\tag{6}
\]

The removable value is used at \(E=E_n\).

For \(f\in L^2(\Omega_B,d\omega)\), put

\[
\psi_J(E)=(Qf)_J(E),\qquad
F_J(E)=(Rf)_J(E)
=\psi_J(E)+12\mathbf1_{J=0}\sqrt E\,M(f),
\]
\[
M(f)=\int_0^B \sqrt E\,f_0(E)\,\frac{dE}{E}.
\tag{7}
\]

The entire part has the exact representation

\[
\boxed{
\psi_J(E)=
\Pi_B(E)\,T_{L-1}\!\left(\frac{\psi_J}{\Pi_B}\right)(E)
+\sum_{n\ge1}\psi_J(E_n)\mathcal D_{n,L}(E).
}
\tag{8}
\]

The Taylor polynomial is centered at \(E_*\). There are no finite exceptional poles in (8): their removal from the denominator has converted their coordinates to ordinary polynomial coordinates.

To prove (8), apply the residue theorem to

\[
\frac{\psi_J(z)}
{\Pi_B(z)(z-E_*)^L(z-E)}.
\]

The response has the same exponential type as \(\Pi_B\) and a prefactor \(O_B(1+|z|)\). By (4), the outer integral is bounded by a constant times
\(R_\ell^{2k_B-57/2-2L}\), which tends to zero under (5). The pole at \(E_*\) supplies the Taylor polynomial, and the other poles are precisely the \(E_n\).

The series is absolutely and locally uniformly convergent. Indeed, for fixed \(B\), the accepted derivative bound and (1) give

\[
|\Pi_B'(E_n)|
\ge c_B(1+E_n)^{59/4-k_B}
\]

for all sufficiently large \(n\). On compact \(E\)-sets,

\[
|\mathcal D_{n,L}(E)|
\le C_{B,E}(1+E_n)^{k_B-L-63/4}.
\tag{9}
\]

The physical sample bound is \(O_{B,J,f}(\sqrt{E_n})\) for large \(n\), and \(E_n\asymp_B n^2\). These estimates justify compact integration and the corresponding series with samples \(\sqrt{E_n}\).

## The scalar cut

Define a positive measure on the negative-axis parameter \(t>0\) by

\[
d\mu_B(t)=\frac1\pi\frac{\sqrt t}{\Pi_B(-t)}\,dt,
\qquad
G_B(E)=\int_0^\infty\frac{d\mu_B(t)}{E+t},
\qquad
S_B(E)=\Pi_B(E)G_B(E).
\tag{10}
\]

The Stieltjes transform is defined off the negative real axis. It has a finite positive limit at \(E=0\). On \(0\le E<B\), \(S_B(E)>0\).

Use the principal branch of \(\sqrt E\). Across the negative axis,

\[
\left(\frac{\sqrt z}{\Pi_B(z)}\right)_{z=-t+i0}
-
\left(\frac{\sqrt z}{\Pi_B(z)}\right)_{z=-t-i0}
=\frac{2i\sqrt t}{\Pi_B(-t)}.
\tag{11}
\]

A slit-contour version of the preceding residue calculation therefore gives

\[
\begin{aligned}
\sqrt E={}&
\Pi_B(E)\,T_{L-1}\!\left(\frac{\sqrt E}{\Pi_B(E)}\right)
+\sum_{n\ge1}\sqrt{E_n}\,\mathcal D_{n,L}(E)\\
&+(-1)^{L+1}\Pi_B(E)(E-E_*)^L
\int_0^\infty
\frac{d\mu_B(t)}{(t+E_*)^L(t+E)}.
\end{aligned}
\tag{12}
\]

The sign can also be checked at \(L=1\) with denominator one: the branch contribution is the positive divided difference of \(\sqrt E\). The small circle around the cut endpoint contributes zero because its numerator is \(O(\sqrt{|z|})\); the outer integral vanishes by (4)–(5). The exponential growth of \(\Pi_B(-t)\) makes the cut integral convergent at infinity.

Combining (8) and (12) represents the full \(F_J\). In the scalar row, its polynomial term is the Taylor polynomial of \(F_0/\Pi_B\), and its remaining cut term is \(12M(f)\) times the last line of (12).

## An explicit complete source formula

Let \(\nu\) be a finite signed source on finitely many physical rows, with compact energy support in \([0,B)\). Assume the finite conditions

\[
\int \Pi_B(E)(E-E_*)^j\,d\nu_J(E)=0,
\qquad 0\le j<L
\tag{13}
\]

on each source row. Define

\[
d_{J,n}=\int\mathcal D_{n,L}(E)\,d\nu_J(E),
\qquad
s_B(\nu)=\int S_B(E)\,d\nu_0(E).
\tag{14}
\]

Then

\[
\boxed{
\int Rf\,d\nu
=\sum_{J,n}d_{J,n}(Rf)_J(E_n)
-12M(f)\,s_B(\nu).
}
\tag{15}
\]

Thus every complete response is accounted for by physical samples, finite polynomial coordinates, and one explicit positive scalar profile. If (13) is not imposed, the corresponding polynomial pairing must be added to (15).

To verify the particularly simple cut term in (15), divide the polynomial \((E-E_*)^L\) by \(E+t\). Its remainder is \((-t-E_*)^L\). Equation (13) therefore gives

\[
\int\frac{\Pi_B(E)(E-E_*)^L}{E+t}\,d\nu_0(E)
=(-t-E_*)^L
\int\frac{\Pi_B(E)}{E+t}\,d\nu_0(E).
\tag{16}
\]

Substitution in (12) leaves the sign \((-1)^{L+1}(-1)^L=-1\), proving (15). The cut contribution is consequently independent of the regularization order once its polynomial coordinates vanish.

Fubini is valid even if the finite source has a scalar atom at zero: near \(t=0\), the worst integrand is \(O(t^{-1/2})\), and the uniform tail estimate below handles infinity. The polynomial factor is bounded on the source support.

The ordinary scalar moment \(\int\sqrt E\,d\nu_0\) is not the coordinate \(s_B(\nu)\). Equation (15) does not set the latter to zero. Samples on nonzero rows between \(B\) and their shaped boundary also retain the propagation factor identified in [response interpolation](response-interpolation.md).

## Uniform size of the cut measure

The zero count implies

\[
\sum_{n\ge1}\frac1{E_n(B)}=2\pi+O(B^{-1}),
\qquad
\sum_{n\ge1}\frac1{E_n(B)^2}=O(B^{-1}).
\tag{17}
\]

For the first identity, compare the sum with the model \(B+n^2/(16B)\). The error in (3), weighted by the derivative of the reciprocal, has total \(O(B^{-1})\). The model Riemann sum equals

\[
4\int_0^\infty\frac{du}{1+u^2}+O(B^{-1})
=2\pi+O(B^{-1}).
\]

The same comparison proves the second estimate.

There are uniform constants \(c,C>0\) such that

\[
\Pi_B(-t)\le e^{Ct},
\qquad
\Pi_B(-t)\ge
\begin{cases}
e^{ct},&0\le t\le B,\\
e^{c\sqrt{Bt}},&t\ge B.
\end{cases}
\tag{18}
\]

The upper bound follows from \(\log(1+x)\le x\) and (17). For \(t\le B\), use a fixed positive multiple of \(B\) zeros with \(E_n\le CB\). For \(t\ge B\), use a fixed positive multiple of \(\sqrt{Bt}\) zeros with \(E_n\le Ct\). In the latter case each selected product factor is bounded below by the same number greater than one. Enlarging the fixed lower cutoff on \(B\) absorbs the integer parts.

Consequently,

\[
0<c\le\mu_B((0,\infty))\le C,
\qquad
\int_0^\infty t^{-1}\,d\mu_B(t)\le C,
\tag{19}
\]

and every fixed nonnegative moment of \(\mu_B\) is uniformly bounded. A lower bound in (19) comes from \(1\le t\le2\) and the first inequality in (18). These estimates imply the useful two-sided comparison

\[
\boxed{
\frac{c}{1+E}\le G_B(E)\le\frac{C}{1+E},
\qquad E\ge0.
}
\tag{20}
\]

For \(E\ge1\), use the total mass for the upper bound and the mass on \([1,2]\) for the lower bound. For \(0\le E\le1\), the inverse moment controls the upper bound. In particular, on the window interior,

\[
S_B(E)\asymp\frac{\Pi_B(E)}{1+E}
\tag{21}
\]

with constants independent of large \(B\).

## Limiting scalar profile

For fixed \(t\) in a compact nonnegative interval, (17) gives

\[
\log\Pi_B(-t)=2\pi t+O_t(B^{-1}).
\]

The tail estimate (18) supplies an integrable majorant for every fixed moment. Therefore

\[
\boxed{
d\mu_B(t)\longrightarrow
\frac1\pi\sqrt t\,e^{-2\pi t}\,dt
}
\tag{22}
\]

in weighted \(L^1\) for any fixed nonnegative moment, and also for the inverse moment used above. In particular,

\[
\mu_B((0,\infty))
\longrightarrow m_\infty
=\frac{1}{2^{5/2}\pi^2}.
\tag{23}
\]

For fixed \(E\ge0\), \(\Pi_B(E)\to e^{-2\pi E}\), and

\[
\boxed{
S_B(E)\longrightarrow
\frac{e^{-2\pi E}}{\pi\sqrt2}
-\sqrt E\,\operatorname{erfc}\!\left(\sqrt{2\pi E}\right).
}
\tag{24}
\]

One way to evaluate the integral is to write
\(\sqrt t/(t+E)=t^{-1/2}-E t^{-1/2}/(t+E)\), then use a Laplace integral for the second denominator. The resulting Gaussian tail gives (24); its positivity also follows directly from (10).

There is a separate macroscopic estimate. For \(B=\beta a\) and \(x\) in any compact subset of \(0<x<\beta\), equation (3) and a Riemann sum give

\[
\begin{aligned}
\log\Pi_{\beta a}(ax)
&=a\int_0^\infty
\log\frac{t^2+16\beta(\beta-x)}
{t^2+16\beta^2}\,dt+O(1)\\
&=4\pi a\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr)+O(1).
\end{aligned}
\tag{25}
\]

The zero perturbation changes the sum by \(O(1)\): below \(n\asymp a\) its summand is \(O((n+1)/a^2)\), and above that scale it is \(O(a^2/n^3)\). The smooth model Riemann sum has bounded error. The integral follows by differentiating with respect to either positive square-root parameter and fixing the equal-parameter value.

Since the first moment in (19) is uniformly bounded, for the same macroscopic interval,

\[
G_{\beta a}(ax)=\frac{m_\infty+o(1)}{ax}.
\tag{26}
\]

Equations (25)–(26) identify the branch profile's leading exponential action. It is a window-scale scalar coordinate, not an additional large positive-energy sample.

## Relation to rational transport

The polynomial coordinates in (13) are explicit rational-window features. If a denominator contains \(E H_B(E)\), then

\[
\Pi_B(E)p(E)
=\frac{v_B(E)}{D(E)}
\left[\frac{D(E)}{C_B E H_B(E)}p(E)\right].
\tag{27}
\]

Whenever the bracket is a polynomial within the reproduction degree, raw rational transport cancels that coordinate exactly. Thus all exceptional and origin coordinates can be handled by one finite polynomial block. The extra factor \(E\) is separated from zero on a retained source cutoff and the target band. This is an algebraic observation, not a claim that the unchanged actual-kernel compensator already satisfies (13).

The remaining scalar profile is now a positive Stieltjes transform with poles on the negative axis. It may be treated by a separate approximation or by one additional correlated scalar constraint. The current positive-zero Padé denominator was designed for a different Stieltjes measure, and no simultaneous approximation theorem is inferred.

To obtain a strict full-energy bound from (15), one must still control the actual signed sample coefficients and either cancel or estimate \(s_B(\nu)M(f)\) in the energy norm. The positivity and explicit limiting shape of \(S_B\) clarify that scalar obligation; they do not establish its smallness for the present source.
