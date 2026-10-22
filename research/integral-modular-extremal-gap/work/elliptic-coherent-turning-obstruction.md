# Elliptic coherent turning obstruction

This note strengthens the closed-cone obstruction in [elliptic-angular-phase-obstruction.md](elliptic-angular-phase-obstruction.md). A binomially weighted mixed-jet direction is exponentially small throughout the outer turning band, uniformly over **all** uncensored spins, including both light-cone edges. Actual occupied nodes arbitrarily close to those edges therefore do not by themselves give a uniform affordable lower frame for the complete protected new block.

The result is a statement about the physical response matrix. It does not prove that the actual accumulated source is too large in the obstructed direction. A correction scheme could still exploit source alignment, or use reserves farther inward in energy. The full-energy response bound below is supplied for that comparison.

## Physical direction

Write

\[
b=\pi\sqrt3,\qquad x=b(E+J),\qquad y=b(E-J),
\qquad L_m=L_m^{-1/2}.
\]

For \(0\le m\le N\), define

\[
a_{m,N}=
\frac{m!(N-m)!}{\sqrt{(2N)!}}
\binom{2N}{2m}.
\tag{1}
\]

Let

\[
F_N^\phi(x,y)=
\sum_{m=0}^N a_{m,N}e^{im\phi}L_m(x)L_{N-m}(y),
\tag{2}
\]

and retain only the forbidden elliptic sector:

\[
A_N(x,y)=
\sum_{m=0}^N a_{m,N}e^{i\pi m/3}
\mathbf1_{\{2m-N\not\equiv0\ (3)\}}
L_m(x)L_{N-m}(y).
\tag{3}
\]

The projection is exactly

\[
A_N=
\frac23F_N^{\pi/3}
-\frac13e^{-2\pi iN/3}F_N^{-\pi/3}
-\frac13e^{-4\pi iN/3}F_N^\pi.
\tag{4}
\]

The physical kernel is

\[
G_N(E,J)=e^{-bE}A_N\bigl(b(E+J),b(E-J)\bigr).
\tag{5}
\]

The usual factor \((-1)^J\), and the charge-normalization factor \(e^{-ba}\) if desired, can be restored afterwards. Neither changes the spin-uniform estimates below.

## Coherent Hermite identity

Define the generalized Hermite polynomial by

\[
e^{2zu-su^2}=\sum_{n\ge0}H_n^s(z)\frac{u^n}{n!}.
\]

For \(v\in\mathbb C^2\) with \(v^\dagger v=1\), put

\[
\Psi_{n,v}(X,Y)=
e^{-(X^2+Y^2)/2}
\frac{H_n^{v\cdot v}(v_1X+v_2Y)}{\sqrt{2^n n!}},
\qquad X,Y\in\mathbb R.
\tag{6}
\]

Here \(v\cdot v\) has no complex conjugation. Take

\[
v_\phi=\frac1{\sqrt2}(e^{i\phi/2},1),\qquad
q_\phi=|v_\phi\cdot v_\phi|=|\cos(\phi/2)|.
\]

The even part in \(X\) satisfies the exact identity

\[
\boxed{
e^{-(x+y)/2}F_N^\phi(x,y)
=(-1)^N\frac{
\Psi_{2N,v_\phi}(\sqrt x,\sqrt y)
+\Psi_{2N,v_\phi}(-\sqrt x,\sqrt y)}2.
}
\tag{7}
\]

Indeed, expand the Hermite generating function in the two coordinates and use

\[
H_{2m}(\sqrt x)=(-1)^m4^m m!L_m^{-1/2}(x).
\]

The even projection selects the binomial coefficient \(\binom{2N}{2m}\), giving exactly (1).

## Mehler bound at every energy

For \(0<t<1\), complex Mehler summation gives

\[
\sum_{n\ge0}|\Psi_{n,v}(X,Y)|^2t^n
\le
(1-q^2t^2)^{-1/2}
\exp\left[-\frac{1-t}{1+qt}(X^2+Y^2)\right],
\qquad q=|v\cdot v|.
\tag{8}
\]

A short derivation fixes the normalization. Integrate the product of
\(\exp(2z\sqrt{t/2}\,Z-s(t/2)Z^2)\) and its complex conjugate against the standard complex Gaussian. The identity \(\mathbb E[Z^n\bar Z^m]=n!\delta_{nm}\) gives the squared Hermite series. After rotating \(s\) to \(q\ge0\), the real Gaussian integral equals

\[
(1-q^2t^2)^{-1/2}
\exp\left[
\frac{2t(\operatorname{Re}z)^2}{1+qt}
+\frac{2t(\operatorname{Im}z)^2}{1-qt}
\right].
\]

Under the same phase rotation, \(\operatorname{Re}v\) and \(\operatorname{Im}v\) are orthogonal, with squared norms \((1+q)/2\) and \((1-q)/2\). In corresponding real orthogonal coordinates \(U,V\), multiplication by the Gaussian in (6) makes the exponent

\[
-(1-t)\left[\frac{U^2}{1+qt}+\frac{V^2}{1-qt}\right]
\le-\frac{1-t}{1+qt}(U^2+V^2).
\]

This proves (8), including \(q=0\) by the same Gaussian calculation.

For the three phases in (4), \(q\le q_*:=\sqrt3/2\). Since the total absolute projection coefficient is \(4/3\), equations (7)–(8) imply the full-energy estimate

\[
\boxed{
|G_N(E,J)|
\le\frac43(1-q_*^2t^2)^{-1/4}t^{-N}
\exp\left[-bE\frac{1-t}{1+q_*t}\right],
\quad E\ge|J|.
}
\tag{9}
\]

This bound holds on the edges \(E=|J|\), as well as in the interior, and does not use integrality of spin.

## Energy velocity at the edge

There is no singularity in the fixed-spin energy derivative at \(x=0\) or \(y=0\). To see this without differentiating a square root at zero, let \(R_n(X,Y)\) be the even-in-\(X\) part of the normalized Hermite polynomial in (6), before multiplying by its Gaussian. For even \(n\), the exact polynomial identity is

\[
\frac{\partial_XR_n(X,Y)}{2X}
=\sqrt{n(n-1)}\,v_1^2
\int_0^1R_{n-2}(uX,Y)\,du.
\tag{10}
\]

The identity holds at \(X=0\) by polynomial continuation. It follows by integrating the second derivative of the even polynomial and using the Hermite lowering relation.

Let \(A=(1-t)/(1+q_*t)<1\). In applying (8) to the integrand in (10), the extra Gaussian
\(e^{-(1-u^2)X^2/2}\) is stronger than the loss from replacing \(X^2+Y^2\) by \(u^2X^2+Y^2\). Lowering the Hermite degree by two contributes the factor \(t\). Because \(|v_1|^2+|v_2|^2=1\), this gives

\[
\boxed{
|\partial_EG_N(E,J)|
\le
b\left[1+t\sqrt{2N(2N-1)}\right]
\frac43(1-q_*^2t^2)^{-1/4}t^{-N}
e^{-bEA},
\quad E\ge|J|.
}
\tag{11}
\]

Here \(\partial_E=b(\partial_x+\partial_y)\) keeps \(J\) fixed. Thus the actual energy-Jacobian kernel has only a polynomial loss relative to (9), uniformly through both edges.

## Outer turning-band rate

Choose \(t=2/3\). Then

\[
\frac{1-t}{1+q_*t}=\frac1{3+\sqrt3},\qquad
(1-q_*^2t^2)^{-1/2}=\sqrt{\frac32}.
\]

For

\[
\left|E-\frac{2N}{b}\right|\le W,
\]

equation (9) gives

\[
\boxed{
|G_N(E,J)|^2
\le\frac{16}{9}\sqrt{\frac32}
\exp\left[-c_*N+\frac{2bW}{3+\sqrt3}\right],
}
\tag{12}
\]

\[
c_*:=\frac4{3+\sqrt3}-2\log(3/2)>0.
\tag{13}
\]

For the squared energy velocity, multiply the right side of (12) by

\[
b^2\left[1+\frac23\sqrt{2N(2N-1)}\right]^2.
\tag{14}
\]

The decay rate in (13) is approximately \(0.03437\). Its positivity can also be checked directly from the explicit expression. The bound is uniform over the entire uncensored angular range; no fixed-cone restriction remains.

## Physical coefficient size and global protection

The coefficients (1) obey the exact ratio

\[
\frac{a_{m+1,N}}{a_{m,N}}
=\frac{2N-2m-1}{2m+1}.
\tag{15}
\]

Their maximum is central, and Stirling's formula gives

\[
\max_m a_{m,N}\sim\left(\frac{\pi N}{4}\right)^{1/4}.
\tag{16}
\]

An allowed central index has the same asymptotic: use difference \(m-n=\pm1\) when \(N\) is odd and difference \(\pm2\) when \(N\) is even. Moreover \(|\cos(\pi m/3)|\ge1/2\), so the real part of (3) has an allowed central coefficient of size at least a fixed multiple of \(N^{1/4}\).

Convert the product basis to the actual elliptic jets using

\[
L_m(x)L_n(y)=
\sum_{\ell=0}^{\min(m,n)}
\frac{\binom{2\ell}{\ell}}{4^\ell}
P_{m-\ell,n-\ell}(E,J).
\tag{17}
\]

The difference \(m-n\) is unchanged, so every term remains forbidden. Each lower-degree coordinate receives exactly one contribution from each top-degree pair that can produce it; since the total top degree is fixed, that pair is unique. Consequently all coefficients in the resulting \(P\)-expansion are \(O(N^{1/4})\). There are only polynomially many coordinates. This is a polynomially normalized physical jet direction, not an exponentially rescaled functional.

Let old coordinates contain all forbidden jets through degree \(L<N\), and let the new coordinates contain all forbidden jets of degrees \(L+1,\ldots,N\). Split the real part of (3), after (17), into its new vector and old counterterm. The new vector has squared Euclidean norm at least \(cN^{1/2}\), independently of \(L\).

For actual donor atoms in the turning band, with nonnegative column weights \(\omega_i\), let \(\mathcal S_N\) be the conditional Gram matrix obtained by projecting the new physical response against all old physical responses **globally across all rows**. Equivalently, its quadratic form is

\[
\mathcal S_N[c]=\inf_d\sum_i\omega_i
\left|\sum_{\rm new}c_{mn}v_{mn}(E_i,J_i)
+\sum_{\rm old}d_{mn}v_{mn}(E_i,J_i)\right|^2,
\]

where \(v_{mn}=(-1)^Je^{-bE}P_{mn}\), or its energy derivative. Taking the old counterterm from (17), equations (12)–(16) prove

\[
\boxed{
\lambda_{\min}(\mathcal S_N)
\le C\mathcal M\,N^{-1/2}
\exp\left[-c_*N+\frac{2bW}{3+\sqrt3}\right]
}
\tag{18}
\]

for the value matrix, and

\[
\boxed{
\lambda_{\min}(\mathcal S_N)
\le C_b\mathcal M\,N^{3/2}
\exp\left[-c_*N+\frac{2bW}{3+\sqrt3}\right]
}
\tag{19}
\]

for the energy-Jacobian matrix, where \(\mathcal M=\sum_i\omega_i\). The variational definition also covers a singular old Gram matrix. Arbitrarily close-to-edge atoms and both signs of spin are already included in these inequalities.

For actual unit-state column weights, the thermal cap gives

\[
\mathcal M\le\operatorname{poly}_a(N)
e^{4\pi\sqrt{a(2N/b+W)}}.
\tag{20}
\]

Squared multiplicity weights are at most the square of this mass and have the same \(O_a(\sqrt N)\) logarithmic scale. Thus, at fixed charge and \(W=O_a(\sqrt N)\),

\[
\boxed{
\lambda_{\min}(\mathcal S_N)
\le e^{-c_*N+O_a(\sqrt N)}.
}
\tag{21}
\]

This rules out a uniform lower frame of cost \(e^{O_a(\sqrt N)}\) for the complete protected block on that outer turning band, even with actual occupied windows down to the light-cone edge. The estimate retains the actual column-weight mass; a different column normalization must be accounted for explicitly.

## Radial coverage and source alignment

The full-energy bound (9) identifies a radial limitation, not an angular occupancy failure. If \(E\ge\rho N/b\), its squared exponent is bounded by

\[
N\left[-2\log t
-2\rho\frac{1-t}{1+q_*t}\right].
\tag{22}
\]

For every \(\rho>1+q_*\), the bracket is negative for a suitable fixed \(t<1\) sufficiently close to one. Therefore adding further outward bands does not remove this witness. A uniform affordable frame must reach radially inward toward

\[
E\le\frac{1+\sqrt3/2+o(1)}{b}\,N,
\tag{23}
\]

or change the protected block or response norm in a way whose source cost is included. Equation (23) is a necessary coverage scale supplied by this witness, not a sufficient lower-frame theorem.

Finally, a small singular value is not by itself an obstruction to solving the actual correction problem. The total inherited source may have an equally small component in the real direction (3), and fresh rounding in the same outer band also sees the small kernel (9). The unresolved comparison is the accumulated source from all earlier bands against the response bounds (9) and (11). A successful construction could prove that alignment, or provide a quantitatively conditioned joint matrix using the inward radial region. Neither follows from the local low-degree occupied-window frame.
