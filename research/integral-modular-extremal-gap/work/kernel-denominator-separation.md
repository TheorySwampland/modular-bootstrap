# An obstruction to denominator separation

The denominators \(m\ge2\), together with the continued arithmetic and scalar rank terms, cannot be bounded separately by a polynomial times the square root of the actual full-kernel energy. A fixed Fourier-odd Laguerre test proves this: its compressed energy tends to zero exponentially, while the complete denominator remainder has a nonzero scalar response at a fixed positive energy.

This is an obstruction for the actual kernel, not merely for a larger analytic function class. It does not prove a large pairing with the modified compensated source, and it does not contradict a source estimate obtained through cancellation between denominator terms. In particular, it does not settle the remaining source collar.

The [entry](../ENTRY.md) was read in full. The inputs are the accepted kernel, its global physical bound, and the convergent [Fourier null identity](angular-null-window.md). The current source is the one in [scalar multiplicity cancellation](scalar-multiplicity-cancellation.md). The deductions below are new and await independent review.

## Exact split

Write

\[
R=Z+\sum_{m\ge1}R_m+12g\otimes g,\qquad
g_J(E)=\mathbf1_{J=0}\sqrt E,
\tag{1}
\]

where

\[
\begin{aligned}
(R_m)_{J,J'}(E,E')
=\frac{2S(J,J';m)}m
\bigg[
&\cos\left(\frac{2\pi}{m}
\sqrt{(E+J)(E'+J')}\right)\\
{}\times&
\cos\left(\frac{2\pi}{m}
\sqrt{(E-J)(E'-J')}\right)-1
\bigg].
\end{aligned}
\tag{2}
\]

Here \(Z\) is the continued arithmetic matrix and has zero scalar output. The denominator-one term includes its subtraction \(-1\). Define the complete remainder

\[
\mathscr S=R-R_1
=Z+\sum_{m\ge2}R_m+12g\otimes g.
\tag{3}
\]

All pairings below use the actual reference measure \(d\omega_J=dE/\sqrt{E^2-J^2}\), including \(d\omega_0=dE/E\).

## A fixed near-null test

Set

\[
V_J(E)=V(E)
=e^{-2\pi E}\bigl[L_1(4\pi E)-L_3(4\pi E)\bigr].
\tag{4}
\]

In the momentum variable \(E=|p|^2/2\), the functions \(e^{-2\pi E}L_n(4\pi E)\) have Fourier eigenvalue \((-1)^n\), for the transform with kernel \(e^{-2\pi ip\cdot q}\). Thus \(V\) is separately even, Schwartz, Fourier odd, and \(V(0)=0\). The accepted full null identity applies:

\[
(I+R)V=0.
\tag{5}
\]

The two scalar integrals needed below are

\[
\int_0^\infty V(E)\,dE=0,\qquad
\int_0^\infty E^{-1/2}V(E)\,dE=0.
\tag{6}
\]

They follow directly by integrating the polynomial

\[
p(x):=L_1(x)-L_3(x)
=2x-\frac32x^2+\frac16x^3
=\frac{x(x^2-9x+12)}6
\tag{7}
\]

against \(e^{-x/2}\) and \(x^{-1/2}e^{-x/2}\), respectively. In particular, \(M(V)=\langle g,V\rangle=0\).

Let

\[
f_B=\mathbf1_{\Omega_B}V,\qquad
w_B=\mathbf1_{\Omega_B^c}V,\qquad
Q_B(f)=\langle f,(I+R_{\Omega_B})f\rangle.
\tag{8}
\]

The null identity and symmetry give

\[
Q_B(f_B)=Q(w_B).
\tag{9}
\]

The exterior has \(E\ge B\). Gaussian decay and the accepted bound

\[
|R_{J,J'}(E,E')|
\le C\log(2+E')\sqrt{EE'}
\]

make all exterior integrals absolutely convergent. Summing the polynomially weighted Gaussian tails over the integer spin rows gives

\[
\boxed{
0<Q_B(f_B)\le \operatorname{poly}(B)e^{-4\pi B}.
}
\tag{10}
\]

Also \(\|f_B\|\to\|V\|>0\). Thus these are nontrivial vectors of exponentially small actual energy.

## The remainder has a nonzero scalar response

For integers \(j\ge0\), put

\[
A_j=\int_j^\infty
\frac{E\,V(E)}{\sqrt{E^2-j^2}}\,dE
=\int_0^\infty V\!\left(\sqrt{j^2+s^2}\right)\,ds.
\tag{11}
\]

Equation (6) gives \(A_0=0\). For \(j\ge1\), one has \(A_j>0\), and the sequence is strictly decreasing. Indeed, \(p(x)>0\) for \(x\ge4\pi>12\), and

\[
\frac{d}{dx}\bigl(e^{-x/2}p(x)\bigr)
=-\frac{e^{-x/2}}{12}
(x^3-15x^2+48x-24)<0
\qquad(x\ge12).
\tag{12}
\]

The cubic is positive at \(12\) and increasing thereafter.

Differentiating (2) at scalar output \(E=0\) gives the exact formula

\[
\partial_E(R_mV)_0(0)
=-\frac{8\pi^2}{m^3}
\sum_{j\in\mathbb Z}c_m(j)A_{|j|},
\qquad
c_m(j)=S(0,j;m).
\tag{13}
\]

For \(m=2\), \(c_2(j)=(-1)^j\), so already

\[
\partial_E(R_2V)_0(0)
=2\pi^2(A_1-A_2+A_3-\cdots)>0.
\tag{14}
\]

The nonzero response persists after summing every \(m\ge2\). Ramanujan's divisor identity gives, for \(j\ge1\),

\[
c_m(j)=\sum_{d\mid\gcd(m,j)}d\,\mu(m/d),
\qquad
\sum_{m\ge1}\frac{c_m(j)}{m^3}
=\frac{\sigma_{-2}(j)}{\zeta(3)}.
\tag{15}
\]

The second identity follows by writing \(m=dk\) in the first. All exchanges in (13)--(15) are absolute, using \(|c_m(j)|\le m\) and Gaussian decay of \(A_j\).

For an explicit domination estimate, the two positive roots of \(x^2-9x+12\) are less than \(2\) and \(8\). Hence, for \(x\ge4\pi>12\),

\[
\frac{p(jx)}{p(x)}\le\frac{18}{5}j^3.
\]

Scaling the integral in (11) therefore yields

\[
A_j\le\frac{18}{5}j^4e^{-2\pi(j-1)}A_1
\qquad(j\ge2).
\tag{16}
\]

Since \(e^{-2\pi}<1/400\) and \(j^4\le16\cdot6^{j-2}\) for \(j\ge2\),

\[
\sum_{j\ge2}A_j
\le\frac{18}{5}\frac{16}{394}A_1
=\frac{144}{985}A_1<\frac{A_1}{6}.
\tag{17}
\]

Use \(\zeta(3)\ge9/8\) and \(\zeta(2)<5/3\). The coefficient at \(j=1\) is at most \(-1/9\), and every other coefficient has the upper bound

\[
\frac{\sigma_{-2}(j)}{\zeta(3)}-1
<\frac{13}{27}.
\]

Consequently,

\[
\sum_{j\ge1}A_j
\left(\frac{\sigma_{-2}(j)}{\zeta(3)}-1\right)
\le-\frac{5}{162}A_1<0.
\tag{18}
\]

The continued arithmetic term has zero scalar output, and the rank term vanishes on \(V\) by (6). Equations (13), (15), and (18) thus prove

\[
\boxed{
\partial_E(\mathscr SV)_0(0)
=-16\pi^2\sum_{j\ge1}A_j
\left(\frac{\sigma_{-2}(j)}{\zeta(3)}-1\right)
\ge\frac{40\pi^2}{81}A_1>0.
}
\tag{19}
\]

This is the full remainder (3), not just a selected denominator.

Choose a sufficiently small fixed \(E_*>0\). Then \((\mathscr SV)_0(E_*)>0\). The physical kernel bound and Gaussian tails imply

\[
(\mathscr Sf_B)_0(E_*)
=(\mathscr SV)_0(E_*)
+O\!\left(\operatorname{poly}(B)e^{-2\pi B}\right).
\tag{20}
\]

The scalar rank term of \(f_B\), which need not vanish exactly, is included in this error. Therefore some fixed \(c>0\) satisfies

\[
\boxed{
\frac{|(\mathscr Sf_B)_0(E_*)|}
{\sqrt{Q_B(f_B)}}
\ge
\frac{c\,e^{2\pi B}}{\operatorname{poly}(B)}
}
\tag{21}
\]

for all sufficiently large \(B\). The same conclusion holds with \(R_2\) in place of \(\mathscr S\), by (14).

Thus reduced exponential type of the \(m\ge2\) terms does not imply a polynomial comparison with the actual full energy. Any such isolated-response comparison must absorb at least the exponential loss in (21). This statement leaves open source-specific cancellation and a decomposition that preserves the relevant cross terms.

## Why dilation does not supply the missing comparison

There is an exact scalar dilation formula, but its norm is not the actual energy norm. Let

\[
(D_df)(e,k)=f(de,dk),
\]

an \(L^2(d\omega)\) contraction from \(\Omega_B\) to \(\Omega_{B/d}\). The measure is invariant under simultaneous energy and spin scaling. Write \(T_1^{B/d}\) for the denominator-one cosine-minus-one operator acting on that smaller input domain. Ramanujan's identity gives

\[
\boxed{
(R_mf)(E,0)
=\sum_{d\mid m}\frac{d\,\mu(m/d)}m
\bigl(T_1^{B/d}D_df\bigr)(dE/m^2,0).
}
\tag{22}
\]

In particular,

\[
(R_2f)(E,0)
=-\frac12(T_1^Bf)(E/4,0)
+(T_1^{B/2}D_2f)(E/2,0).
\tag{23}
\]

For general rows, simultaneous division of energy and spin by \(m\) instead produces the fractional spin lattice \(m^{-1}\mathbb Z\), with residue-block coefficient \(S(r,s;m)/m\). The accepted integer-spin energy at cutoff \(B/m\) is not this isolated fractional-lattice form. Full positivity retains the other transformed denominators as well as the identity and rank terms.

For the modified source, (23) pushes the gap atom to \(g/4\) and \(g/2\), retaining its full Cardy multiplicity \(M(a)\). Even the raw reproduced coordinates push to

\[
\Pi_B(m^2e/d)(m^2e/d-E_*)^j,
\]

rather than the canonical coordinates at cutoff \(B/d\). The denominator augmentation and scalar-cut cancellation therefore do not transfer automatically through (22).

The obstruction (21) identifies the missing quantitative ingredient: ordinary \(L^2\) contraction and smaller analytic type do not control these decimated responses in the actual full-energy norm. A useful arithmetic decomposition must retain additional cancellation with the denominator-one sector, or prove an estimate directly for the complete modified source.
