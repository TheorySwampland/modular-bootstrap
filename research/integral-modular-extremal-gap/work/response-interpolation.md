# Interpolation of the complete energy response

The entire part of every actual kernel response has an exact expansion at the real zeros of the interior Bessel window. This holds at the same exponential type as the denominator. Its proof uses the much smaller polynomial growth of the kernel response, so there is no unknown entire remainder.

The resulting source formula includes the continued arithmetic term, every finite exceptional pole, the origin pole on a nonzero-spin row, and a separate scalar rank coordinate. After explicit finite moment conditions, it transfers the source to physical samples beyond the window turning point. A weighted absolute sum of those samples is an inverse-free sufficient energy bound. No estimate of that sum for the current compensator is supplied here, and the scalar coordinate is not assumed to vanish.

The [entry](../ENTRY.md) was read in full. This note uses the accepted full kernel, the [directional energy estimate](shaped-inverse.md), and the large-circle and real-zero estimates in [the exact radial ratio theorem](radial-ratio-residue.md). It does not repeat the zero calculation or the numerical contour certificate. The new deduction awaits independent review.

## Actual response and its entire part

Fix a sufficiently large \(B\), let

\[
P_B=I+R_{\Omega_B},\qquad
\mathcal E_B(f)=\langle f,P_Bf\rangle ,
\qquad f\in L^2(\Omega_B,d\omega).
\tag{1}
\]

The full accepted kernel is

\[
R=Q+12g\otimes g,\qquad
g_J(E)=\mathbf1_{J=0}\sqrt E .
\tag{2}
\]

Put

\[
M(f)=\int_0^B\sqrt E\,f_0(E)\,\frac{dE}{E},\qquad
\psi_{J,f}(E)=(Qf)_J(E).
\tag{3}
\]

The moment in (3) is finite by Cauchy–Schwarz. Each \(\psi_{J,f}\) is entire in \(E\), and

\[
(Rf)_J(E)=\psi_{J,f}(E)+12\mathbf1_{J=0}\sqrt E\,M(f).
\tag{4}
\]

In particular, \(\psi_{0,f}(0)=0\). For \(J\ne0\), no corresponding vanishing at the nonphysical point \(E=0\) is assumed.

Write \(v_B=\widetilde v_B\) for the entire interior window, not its globally cut off physical seed. Denote its simple positive zeros above \(B\) by \(E_n\), \(n\ge1\). Let \(\mathcal Z_B\) be the finite set of all its other zeros, including zero, with their multiplicities. The existing zero theorem supplies this finite exceptional set and simplicity of every \(E_n\).

## Critical-type growth

For fixed \(B,J\), the accepted cosine kernel gives

\[
|\psi_{J,f}(E)|
\le C_{B,J}\|f\|(1+|E|)
\exp\!\left[
4\pi\sqrt B\,|\operatorname{Im}\sqrt E|
+O_{B,J}(|E|^{-1/2})
\right]
\qquad (|E|\longrightarrow\infty).
\tag{5}
\]

The branches in (5) are chosen consistently on the upper and lower half-planes; the displayed absolute imaginary part is independent of their sign.

Here is a direct justification of the bound needed below. The shaped input satisfies

\[
\sqrt{E'+J'}+\sqrt{E'-J'}\le2\sqrt B.
\tag{6}
\]

For large complex \(E\), the difference between \(\sqrt{E\pm J}\) and \(\sqrt E\) is \(O_J(|E|^{-1/2})\). Thus the sum of the two imaginary cosine arguments in the \(m\)-th kernel term is at most

\[
\frac{4\pi\sqrt B}{m}|\operatorname{Im}\sqrt E|
+O_{B,J}(m^{-1}|E|^{-1/2}).
\tag{7}
\]

The identity \(\cos z-1=-z^2\int_0^1(1-t)\cos(tz)\,dt\) bounds the subtracted product of cosines by its exponential factor times \(C_{B,J}E'(1+|E|)/m^2\). The Kloosterman coefficient has modulus \(|S(J,J';m)|/m\le1\), and \(\sum_m m^{-2}<\infty\). The moment \(\int E'|f|\,d\omega\) is finite on the shaped input, including at scalar zero. The continued arithmetic term is independent of \(E\) and pairs with only nonzero input rows, where the finite-band measure is finite. These facts prove (5). No arithmetic-free replacement of \(Q\) is made.

Use the same circles as the radial ratio theorem:

\[
E=B+\frac{R_\ell^2}{16\pi^2B}e^{i\theta},
\qquad
R_\ell-\frac{67\pi}{4}\in\pi\mathbb Z,
\qquad -\pi\le\theta\le\pi .
\tag{8}
\]

On them the denominator satisfies

\[
|v_B(E)|\ge c_B R_\ell^{65/2}
\exp\!\left[R_\ell|\sin(\theta/2)|\right].
\tag{9}
\]

The bound follows from the fixed-order Bessel expansion and the separation of its leading cosine from zero on these circles. Moreover,

\[
4\pi\sqrt B\,|\operatorname{Im}\sqrt E|
=R_\ell|\sin(\theta/2)|+O_B(R_\ell^{-1})
\tag{10}
\]

uniformly in \(\theta\). Therefore

\[
\boxed{
\sup_{E\text{ on }(8)}
\left|\frac{\psi_{J,f}(E)}{v_B(E)}\right|
\le C_{B,J}\|f\|R_\ell^{-61/2}.
}
\tag{11}
\]

This is stronger than a statement of equal exponential types. It is the polynomial decay in (11) that removes the entire remainder.

## Exact expansion

Let \(A_{J,f}\) be the sum of the complete principal parts of \(\psi_{J,f}/v_B\) at \(\mathcal Z_B\). Then

\[
\boxed{
\frac{\psi_{J,f}(E)}{v_B(E)}
=A_{J,f}(E)
+\sum_{n\ge1}
\frac{\psi_{J,f}(E_n)}
{v_B'(E_n)(E-E_n)} .
}
\tag{12}
\]

The series is absolutely and locally uniformly convergent away from its poles. After multiplying by \(v_B\), (12) extends across every removable point.

Indeed, the outer Cauchy integral on (8) tends to zero by (11), proving (12) with no entire term. Absolute convergence can also be checked directly. For fixed \(B,J\), all sufficiently large \(E_n\) lie on the physical exterior and the accepted physical kernel bound gives

\[
|\psi_{J,f}(E_n)|\le C_{B,J}\sqrt{E_n}\,\|f\|.
\tag{13}
\]

The real-zero derivative estimate and zero count give

\[
|v_B'(E_n)|\ge c_B(1+E_n)^{63/4},
\qquad E_n\asymp_B n^2 .
\tag{14}
\]

The summand in (12), on a fixed compact set, is consequently \(O_{B,J,f}(E_n^{-65/4})\). This also justifies termwise compact integration against finite measures.

On the scalar row the forced zero at the origin cancels, by \(\psi_{0,f}(0)=0\). On a nonzero row, its principal part is

\[
\frac{\psi_{J,f}(0)}{v_B'(0)E},
\tag{15}
\]

when this coefficient is nonzero. It belongs to \(A_{J,f}\). Omitting it would make (12) incorrect for a general response.

## Regularized sample kernel

Choose a real regular point \(E_*\in(0,B)\), and an integer \(L\ge0\). Let \(T_{J,f,L-1}\) be the Taylor polynomial of degree \(L-1\) of \(\psi_{J,f}/v_B-A_{J,f}\) at \(E_*\), with \(T=0\) when \(L=0\). Define

\[
\mathcal C_{n,L}(E)=
\frac{v_B(E)}{v_B'(E_n)}
\frac{(E-E_*)^L}{(E_n-E_*)^L(E-E_n)}.
\tag{16}
\]

Subtracting the first \(L\) Taylor terms of each pole in (12) gives the exact formula

\[
\boxed{
\psi_{J,f}(E)
=v_B(E)\bigl[A_{J,f}(E)+T_{J,f,L-1}(E)\bigr]
+\sum_{n\ge1}\psi_{J,f}(E_n)\mathcal C_{n,L}(E).
}
\tag{17}
\]

For fixed compact \(E\)-sets, \(\mathcal C_{n,L}(E)=O_B(E_n^{-L-67/4})\). Increasing \(L\) therefore supplies any required fixed polynomial decay in the sample coefficient. It changes only a finite-dimensional reproduced part.

Let \(\nu\) be a finite real signed measure supported on finitely many physical rows and on a compact energy interval below \(B\). This includes the full current source, whose support is below \(za<B\). Set

\[
c_{J,n,L}(\nu)
=\int\mathcal C_{n,L}(E)\,d\nu_J(E).
\tag{18}
\]

Equation (17) gives

\[
\int\psi_{J,f}\,d\nu_J
=\int v_B(A_{J,f}+T_{J,f,L-1})\,d\nu_J
+\sum_{n\ge1}c_{J,n,L}(\nu)\psi_{J,f}(E_n).
\tag{19}
\]

All quantities in (18) are explicit source integrals against the fixed Bessel window and its real zeros. They require no band inverse.

## Finite coordinate and scalar coordinate

The first term on the right of (19) vanishes for every \(f\) if the source satisfies the finite conditions

\[
\begin{aligned}
\int v_B(E)(E-E_*)^k\,d\nu_J(E)&=0,
&&0\le k<L,\\
\int \frac{v_B(E)}{(E-\zeta)^k}\,d\nu_J(E)&=0,
&&\zeta\in\mathcal Z_B,\quad
1\le k\le\operatorname{mult}(\zeta).
\end{aligned}
\tag{20}
\]

The quotients in the second line have their removable values at the corresponding zero. Complex conjugate conditions may be written as real and imaginary conditions. These are sufficient conditions; some are redundant for a particular response class, including the scalar origin condition.

Assume (20), and abbreviate \(c_{J,n,L}(\nu)\) by \(c_{J,n}\). Substituting the full response (4) into (19) yields

\[
\boxed{
\int Rf\,d\nu
=\sum_{J,n}c_{J,n}(Rf)_J(E_n)
+12M(f)\,\mathfrak d_L(\nu),
}
\tag{21}
\]

where

\[
\boxed{
\mathfrak d_L(\nu)
=\int\sqrt E\,d\nu_0(E)
-\sum_{n\ge1}c_{0,n}\sqrt{E_n}.
}
\tag{22}
\]

The sum in (22) converges absolutely. In particular, the rank deficit is not merely the ordinary square-root moment of \(\nu_0\). The second term in (22) is forced by transferring the entire part to samples of the full response.

Equivalently, \(\mathfrak d_L\) is pairing with the explicit function

\[
H_{B,L}(E)=\sqrt E-\sum_{n\ge1}\sqrt{E_n}\,\mathcal C_{n,L}(E).
\tag{23}
\]

The second term is entire on compact sets; the first retains its scalar square root. No assertion that this function belongs to the existing two-Bessel transport module is made.

Without (20), the finite term in (19) remains in (21) and must be estimated as well. The original compensator is not asserted to satisfy (20) or \(\mathfrak d_L=0\).

## Physical sample estimate

The directional energy estimate gives a useful bound for the full samples. For any fixed \(q>4\pi\), there are a polynomial \(P_q\) and a constant \(C_q\) such that, for \(|J|<B\) and every \(E_n>B\),

\[
\boxed{
|(Rf)_J(E_n)|
\le C_q P_q(B+E_n)
\exp\!\left[
q\sqrt{B\bigl(\tau_J(B)-E_n\bigr)_+}
\right]\sqrt{\mathcal E_B(f)},
\qquad
\tau_J(B)=B+\frac{J^2}{4B}.
}
\tag{24}
\]

For \(B<E_n<\tau_J(B)\), this is the existing propagation estimate inside the shaped boundary. For \(E_n\ge\tau_J(B)\), put

\[
b_n=\frac{E_n+\sqrt{E_n^2-J^2}}2\ge B.
\tag{25}
\]

Extend \(f\) by zero into \(\Omega_{b_n}\). Its quadratic energy is still \(\mathcal E_B(f)\), since the kernel agrees on the original support. The point \((E_n,J)\) is exactly on the new shaped boundary. Applying the same directional estimate there has zero exponential action and a polynomial cost in \(b_n\le E_n\). This proves the exterior part of (24) without a new inverse-norm loss.

For \(J=0\), every \(E_n>B\) is exterior. For \(J\ne0\), the first real zeros may lie inside the shaped boundary even though they are above the radial turning point. Their extra exponential factor in (24) cannot be discarded; it is at most \(e^{q|J|/2}\).

Choose the fixed integer \(L\) larger than the degree of the polynomial in (24). Then

\[
\mathcal S_{B,q,L}(\nu)=
C_q\sum_{J,n}|c_{J,n,L}(\nu)|P_q(B+E_n)
\exp\!\left[
q\sqrt{B\bigl(\tau_J(B)-E_n\bigr)_+}
\right]
\tag{26}
\]

is finite at every fixed \(B\). If (20) and \(\mathfrak d_L(\nu)=0\) hold, (21)–(24) prove

\[
\left|\int Rf\,d\nu\right|
\le\mathcal S_{B,q,L}(\nu)\sqrt{\mathcal E_B(f)}.
\tag{27}
\]

Taking the actual energy dual gives the inverse-free sufficient bound

\[
\boxed{
\sqrt{\left\langle(R\nu)_{\Omega_B},
P_B^{-1}(R\nu)_{\Omega_B}\right\rangle}
\le\mathcal S_{B,q,L}(\nu).
}
\tag{28}
\]

This bound covers every inverse mode. It is not a projection onto a selected window family.

## Relation to the current transport

The raw rational transport reproduces \(v_B\) times every polynomial permitted by its degree slack, and reproduces a finite principal part whenever its denominator cancels that pole. The existing factor \(L_a\) cancels the exceptional zeros used in the window-ratio theorem. A general nonzero-row response additionally has the possible origin pole (15); that coordinate requires its own treatment. A fixed extra energy factor and a fixed degree increase suffice algebraically to reproduce it. This observation alone does not modify the accepted compensator or prove a new admissibility estimate.

The regularization degree \(L\) in (16) can be fixed before \(a\to\infty\); its purpose is to make the polynomially weighted exterior sample sum convergent. It is distinct from the linearly growing reproduction degree of the existing transport.

For the current actual source, the finite coordinates, the scalar deficit, and the signed coefficients (18) must still be evaluated or controlled together. Passing from actual to raw transport must retain the already established actual-energy error bound. Neither the signed residue expansion nor the physical sample estimate establishes the desired rate below \(4\pi\sqrt\beta\).

The new result identifies a complete alternative to the direct zero-free ellipse majorant: use the actual signed source coefficients at the entire real zero set, with the finite pole and scalar contributions retained. Any improvement from a square-summable or oscillatory sample estimate would additionally need the correlations imposed by the physical response space. Arbitrary independent choices of sample values are not justified by (12).
