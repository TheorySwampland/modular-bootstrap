# A rich reservoir can degenerate at the boundary

This example uses the actual prescribed vacuum and a protected unit scalar gap atom. It shows that an overcomplete reservoir and one cap do not give a residual-gradient estimate for global transport. All reservoir atoms move; no low-energy integer prefix other than the exact gap pin is frozen.

Fix \(a,b,\gamma>0\), set \(s=1/3\), \(\sigma=2\pi s\), and, for \(H\ge0\), take the primary measure

\[
\mu_H=\delta_{(b,0)}+
\sum_{J\in\mathbb Z}\sum_{n\ge1}\delta_{(E_{J,n}(H),J)},
\qquad
E_{J,n}(H)=H+\max(b,|J|)+1+
\frac{\log^2(n+1)}{\gamma^2}.
\tag{1}
\]

Every reservoir atom is strictly inside the gap and purity constraints. The spectrum is integer and locally finite. For every \(t>0\),

\[
C_t=\sum_{J,n}e^{-2\pi t[\max(b,|J|)+1+\log^2(n+1)/\gamma^2]}<\infty,
\qquad
P_{\mu_H}(t)=e^{-2\pi tb}+e^{-2\pi tH}C_t.
\tag{2}
\]

The spin sum is geometric. For the other sum, compare \(\sum_ne^{-c\log^2(n+1)}\) with \(\int e^{-cu^2+u}du\). This proves all-temperature convergence and one common cap. At each fixed spin and cutoff parameter \(H\), the number of distinct levels below \(L\) grows as
\(\exp(\gamma\sqrt{L-H-\max(b,|J|)-1})\).
It satisfies the stationary-rigidity condition in [stationary.md](stationary.md).

Let \(q_H\) denote the reservoir's thermal coordinates, with the pin held fixed. Then

\[
\|q_H\|_1=e^{-\sigma H}C_s\longrightarrow0.
\tag{3}
\]

Thus the spectra converge in thermal transport to the protected pin alone. Richness is lost at the boundary; this is not a failure of sequential compactness in the transport metric.

## Loss and gradient

Use a compact open-area patch \(K\) as in the full stationary theorem, with \(\tau=\inf_K\min(y,y')>s\), and any finite positive measure with full support there. Write \(R_H\) for its actual vacuum-plus-primary residual, and \(R_0\) for vacuum plus the pin alone. The notation \(R_0\) here denotes the limiting residual, not the source at \(H=0\).

Uniformly on the patch,

\[
\|R_H-R_0\|_\infty\le C_K C_\tau e^{-2\pi\tau H}.
\tag{4}
\]

For \(\mathcal E_H=\tfrac12\|R_H\|_{L^2(\omega)}^2\), differentiation in a reservoir coordinate gives

\[
\partial_{q_{J,n}}\mathcal E_H
=\operatorname{Re}\int_K\overline{R_H}\,
\partial_{q_{J,n}}k(E_{J,n},J;z)\,d\omega.
\]

The residuals are uniformly bounded by (2), and the derivative estimate (6) of the stationary note gives

\[
\boxed{\|D\mathcal E(q_H)\|_{(\ell^1)^*}
\le C e^{-2\pi(\tau-s)H}\longrightarrow0.}
\tag{5}
\]

The coordinate gradient also has an \(\ell^2\) norm with the same rate, using (2) at exponent \(2(\tau-s)\). The cap is naturally an \(\ell^1\) functional; no bounded cap functional on ambient \(\ell^2\) is being asserted.

The limiting loss is positive. If vacuum plus one primary had zero residual on an open patch, analyticity would imply exact thermal crossing. At large temperature the polar vacuum grows exponentially, while its inverted finite primary sum grows at most polynomially. This is impossible for \(a>0\).

Consequently no positive uniform constant can bound this loss by the square of the thermal-coordinate gradient on the rich class. The following insertion argument proves the stronger failure for loss minus the class infimum as well.

## A strictly better admissible state

Choose the patch around \(2i\), sufficiently small that \(y>y'>s\) and the vacuum-plus-pin residual is strictly positive there. Such a patch exists for every \(a,b>0\), and may be chosen from a neighborhood independent of these parameters.

Here is a direct check at its center. Put

\[
V_a(t)=\sqrt t\,e^{2\pi at}(1-e^{-2\pi t})^2,
\qquad u=e^{-\pi}<1/2.
\]

The difference \(V_a(2)-V_a(1/2)\) increases with \(a\ge0\). At \(a=0\),

\[
\sqrt2\,[V_0(2)-V_0(1/2)]-1
=2u-u^2-4u^4+2u^8>0.
\]

The pin contributes at least \(-1/\sqrt2\), so \(R_0(2i)>0\). For a parameter-independent neighborhood, first preserve the strict inequality between the \(a=0\) vacuum residual and \(\sqrt{y'}\). The original-channel temperature exceeds the transformed one there, so the vacuum residual increases with \(a\). The scalar pin always contributes at least \(-\sqrt{y'}\).

On this patch a scalar unit at sufficiently large energy \(E\) has column

\[
k_E(z)=\sqrt y e^{-2\pi yE}-\sqrt{y'}e^{-2\pi y'E}<0,
\qquad \|k_E\|_\infty\longrightarrow0.
\]

Both \(R_0\) and this scalar column are real. If \(R_0\ge c>0\), choose \(E\) so large that \(|k_E|<c\). Pointwise,

\[
R_0k_E+\tfrac12k_E^2\le\tfrac c2k_E<0.
\]

Therefore adding this single integer atom strictly reduces the full local-crossing loss. Its thermal cost \(e^{-\sigma E}\) can be made arbitrarily small. Choose a cap \(M>e^{-\sigma b}+C_s\); both the family (1) and this competitor have slack. Appending a reservoir from (1) at still larger \(H\) gives rich admissible competitors whose losses tend to the strictly smaller one.

If \(\mathcal E_*\) is the infimum over this same cap-bounded rich class, it follows that

\[
\lim_{H\to\infty}(\mathcal E_H-\mathcal E_*)>0,
\qquad \|D\mathcal E(q_H)\|_{(\ell^1)^*}\to0.
\tag{6}
\]

Hence even a standard gradient inequality of the form
\(\|D\mathcal E\|^2\ge c(\mathcal E-\mathcal E_*)\)
fails uniformly. An exact modular spectrum was not assumed to exist when proving this strict loss gap.

At the limiting empty slots, the first derivative is zero because all patch temperatures exceed \(s\). The admissible insertion is a nonlinear descent direction at a boundary point with nonzero loss. The stationary-rigidity theorem is consistent with this: its distinct free levels have disappeared in the limit.

These spectra are actual vacuum-source test states, not approximations obtained by rounding a proved exact positive modular real seed. A special seed-dependent convergence argument is not ruled out. What fails is deriving convergence from positivity, one cap, a populated all-spin reservoir, and a small coordinate gradient alone.
