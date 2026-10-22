# Scalar control with three distinct delayed forms

Three distinct delayed eta/Faber forms can synthesize an odd effective scalar window from individually even boost windows. This exactly breaks the complete scalar moment identity in [the single-form analysis](causal-eta-window.md). The conversion has only a polynomial normalization cost: at most \(O(A^2)\) in the natural scaled derivative norm.

The construction preserves the actual gap, the flat positive scalar prefix, and zero threshold. A narrow mean correction gives exact zero mean without restoring the old scalar identity. An explicit perturbation below provides a counterexample to extending that identity to finite combinations of distinct forms.

This is not yet an affordable repair at the source-envelope rate \(5.219205700775\ldots\). The complete scalar and spinning reserve costs, including the mean correction, remain to be bounded. A leading-input-only obstruction stated at the end is not promoted to an obstruction on the complete response.

The [entry](../ENTRY.md) was reread in full. The construction uses the exact modular boost and Faber forms from [delayed eta response](delayed-eta-response.md). The `charge_difference` helper derived the three-form algebra, the coefficient asymptotics, and the complete-row violation. No other helper, old producer, result file, or log is used or modified.

## Form and scalar operator

Keep the target parameters
\[
\kappa=.15,\qquad b=.175,\qquad T=1/4,
\qquad N=2m+1,\qquad e_0=N/12,
\qquad g=e^{-2T}e_0,
\quad g/A\to\kappa.
\tag{1}
\]
Choose the base delay
\[
K=L+1
=\left\lceil2e^{2T}A
\bigl(b-\sqrt{b g/A}\bigr)\right\rceil,
\qquad d=m+12L.
\tag{2}
\]
The limiting constants are
\[
u=e_0/A\to .247308190605019\ldots,
\quad \ell=L/A\to .042805692777193\ldots,
\quad d/A\to D=1.997517456956428\ldots.
\tag{3}
\]

Use the three holomorphic forms
\[
f_i=f_{N,L+i}
=q^{N/24}\sum_{n\ge0}a_{i,n}q^n,
\qquad i=0,1,2.
\tag{4}
\]
They have the same leading scalar input \(e_0\), but distinct weights
\(d+12i+1/2\). Their Fourier coefficients satisfy
\[
a_{i,0}=1,\qquad a_{i,n}=0
\quad(1\le n\le L+i).
\tag{5}
\]
Thus every nonleading response of every form remains at shaped radius \(R\ge bA\) under a window supported in \([-T,T]\).

Let \(\rho_i[W]\) denote the exact modular signed response of
\(y^{d+12i+1/2}|f_i|^2\) to an even window \(W\). Its leading ordinary scalar density is
\[
\frac{P_{d+12i}(\partial_t)W(t_E)}
{2E(4\pi e_0)^{d+12i}},
\qquad
P_n(X)=\prod_{r=0}^{n-1}(X+2r),
\qquad t_E=\frac12\log(E/e_0).
\tag{6}
\]
Every window used below is even; modularity is preserved term by term. The resulting effective scalar profile need not be even.

## A Bézout identity for the odd operator part

Define
\[
R_1(X)=\frac{P_{d+12}(X)}{P_d(X)}
=\prod_{r=d}^{d+11}(X+2r),
\qquad
R_2(X)=\frac{P_{d+24}(X)}{P_d(X)}.
\]
Separate their even and odd parts:
\[
R_i(X)=\mathcal E_i(X^2)+X\mathcal O_i(X^2).
\tag{7}
\]
Here \(\deg\mathcal E_1=6\), \(\deg\mathcal O_1=5\),
\(\deg\mathcal E_2=12\), and \(\deg\mathcal O_2=11\).

For \(d\ge18\),
\[
\gcd(\mathcal O_1,\mathcal O_2)=1.
\tag{8}
\]
To see this, put
\[
\theta_1(\tau)=
\sum_{r=0}^{11}\arctan\frac{\tau}{2(d+r)},
\qquad
\theta_+(\tau)=
\sum_{r=12}^{23}\arctan\frac{\tau}{2(d+r)}.
\]
The five roots of \(\mathcal O_1\) are \(-\tau_k^2\), where
\(\theta_1(\tau_k)=k\pi\), \(k=1,\ldots,5\). These are all its roots, are simple, and are negative. Moreover,
\[
0<\theta_1(\tau)-\theta_+(\tau)
\le6\log(1+12/d)<\pi.
\tag{9}
\]
The bound follows by integrating
\(|\partial_a\arctan(\tau/a)|\le1/(2a)\).
At a root of \(\mathcal O_1\), the adjacent block therefore has nonzero odd part. The even and odd parts of \(R_1\) are coprime as well: a common root would give simultaneous roots of \(R_1(X)\) and \(R_1(-X)\), impossible because all roots of \(R_1\) are strictly negative real numbers. Expanding the odd part of the product of the two blocks proves (8).

Choose the unique bounded-degree Bézout pair
\[
A(z)\mathcal O_1(z)+B(z)\mathcal O_2(z)=1,
\qquad \deg A\le10,\quad \deg B\le4.
\tag{10}
\]
Its coefficients are rational functions of \(d\). More precisely, writing
\(A(z)=\sum A_jz^j\), \(B(z)=\sum B_jz^j\), one can choose
\[
\boxed{\displaystyle
A_j=O(d^{-10-2j}),\qquad
B_j=O(d^{-22-2j}).}
\tag{11}
\]
For completeness, the roots \(\alpha_k\) of \(\mathcal O_1\) obey
\[
\frac{\alpha_k}{d^2}\longrightarrow
-4\tan^2(k\pi/12).
\]
At these five separated scaled roots, the adjacent-block phase difference is \(\Theta(d^{-1})\), so
\(\mathcal O_2(\alpha_k)=\Theta(d^{22})\).
Interpolate \(B(\alpha_k)=1/\mathcal O_2(\alpha_k)\); the scaled Vandermonde matrix is uniformly invertible, giving the second estimate in (11). Polynomial division in
\(A=(1-B\mathcal O_2)/\mathcal O_1\) gives the first. Thus no exponentially small resultant is hidden in the conversion.

## Exact synthesis and normalization

Let \(Q=Q_{\rm even}+Q_{\rm odd}\) be a compact effective profile on the boost axis, with \(Q_{\rm even}\in C^{d-1,1}\) and, for example, \(Q_{\rm odd}\in C^{d+31,1}\). Put
\[
V(t)=\int_{-\infty}^{t}Q_{\rm odd}(s)\,ds.
\tag{12}
\]
Because \(Q_{\rm odd}\) is odd and compact, \(V\) is even and compact, with the same support interval. Define the three even physical windows
\[
\begin{aligned}
W_1&=(4\pi e_0)^{12}A(\partial_t^2)V,\\
W_2&=(4\pi e_0)^{24}B(\partial_t^2)V,\\
W_0&=Q_{\rm even}
-[\mathcal E_1A+\mathcal E_2B](\partial_t^2)V.
\end{aligned}
\tag{13}
\]
Then the combined leading scalar density of
\[
\rho_0[W_0]+\rho_1[W_1]+\rho_2[W_2]
\tag{14}
\]
is exactly
\[
\boxed{\displaystyle
h_Q(E)=\frac{P_d(\partial_t)Q(t_E)}
{2E(4\pi e_0)^d}.}
\tag{15}
\]
Indeed the even operator parts in (13) cancel, while the remaining odd part is
\(\partial_t[A\mathcal O_1+B\mathcal O_2]V=Q_{\rm odd}\).

The factors \((4\pi e_0)^{12}\) and \((4\pi e_0)^{24}\) are included explicitly. They are essential for physical normalization, but cause no exponential loss. With \(e_0\asymp d\asymp A\), (11) shows that every term in (13), evaluated in the derivative scale \(\partial_t=O(A)\), costs at most \(O(A^2)\). The derivative orders of \(V\) are at most
\[
32\text{ in }W_0,\qquad20\text{ in }W_1,
\qquad8\text{ in }W_2.
\tag{16}
\]
After including each form's input derivative order, all three density formulas require derivatives of \(Q_{\rm odd}\) only through order \(d+31\). For example, with
\[
\|f\|_{A,k}=\max_{0\le j\le k}A^{-j}\|f^{(j)}\|_\infty,
\]
the bounds have the form
\[
\|W_i\|_{A,k}\le
C A^2\|V\|_{A,k+32}
+\mathbf1_{i=0}\|Q_{\rm even}\|_{A,k},
\tag{17}
\]
with an analogous sharper derivative cutoff for \(i=1,2\).

The estimate concerns conversion of a prescribed profile. It is not a bound on the cost of choosing a profile that dominates the actual deficit.

## Endpoint, support, and mean

A causal flat profile at \(g\) has only \(C^{d-1,1}\) endpoint regularity. Substitution of an arbitrary such profile into the high derivatives in (13) would be invalid: individual higher-order forms could acquire atoms or worse distributions.

An exact flat onset is retained by splitting the task. Use a base even window \(W_{\rm flat}\in C^{d-1,1}\) whose leading density is one on \([g,bA)\), as constructed in the preceding note. Keep this profile entirely in \(Q_{\rm even}\). Apply (13) only to an odd perturbation with enough regularity and support in
\[
|t|\le T_b:=\frac12\log\frac{e_0}{bA}.
\tag{18}
\]
Then the three-form addition has no response below shaped radius \(bA\). It leaves the entire flat scalar prefix unchanged and preserves gap at least \(g\). Each higher-order window has the required ordinary-density regularity; only the base form carries the allowed \(C^{d-1,1}\) causal onset.

The same-form even adjustments needed for a chosen \(Q_{\rm even}\) may also be supported in (18). Thus odd control changes the donor region without using a smaller starting gap.

Let \(I_i>0\) be the fundamental-domain integral of the unsmoothed modular function associated with \(f_i\). The exact mean of (14) is
\[
M=\sum_{i=0}^2 I_i\int W_i(t)\cosh t\,dt.
\tag{19}
\]
Choose any nonzero even nonnegative ordinary-density window \(w_{\rm in}\) for the base form, supported in (18), and subtract
\[
\lambda\rho_0[w_{\rm in}],
\qquad
\lambda=
\frac{M}{I_0\int w_{\rm in}(t)\cosh t\,dt}.
\tag{20}
\]
This imposes exact zero mean. It changes no response below \(bA\), and preserves exact zero threshold. The coefficient in (20) is finite and explicit in the modular integrals; a sharp reserve bound for it is not yet proved.

The complete responses have joint all-temperature absolute convergence. For polynomial profiles with the derivative bounds of the preceding construction, finite-jet estimates and the delayed Faber coefficient majorant give
\[
|d\rho_J/d\omega_J|(E)
\le\exp(CA+C\sqrt{AE}).
\tag{21}
\]
The fixed changes \(L\mapsto L+1,L+2\) permit the same limiting Fourier coefficient majorant on compact scaled energy intervals, up to \(e^{o(A)}\); this is a statement about a majorant, not about the action of each individual coefficient. Formula (17) adds only a polynomial conversion factor there. These statements prove existence of ordinary complete responses, not that (21) is paid by the actual reserve.

## Explicit violation of the complete one-form identity

This section isolates an exact finite-form counterexample to the preceding scalar obstruction, including all its Fourier tails.

Take \(\varepsilon=.1\), and let
\[
Q_{\rm odd}(t)
=t\bigl(1-t^2/\varepsilon^2\bigr)_+^{M_A},
\qquad M_A=d+40.
\tag{22}
\]
Then \(Q_{\rm odd}'(0)=1\), and an explicit compact even primitive is
\[
V(t)=-\frac{\varepsilon^2}{2(M_A+1)}
\bigl(1-t^2/\varepsilon^2\bigr)_+^{M_A+1}.
\tag{23}
\]
The available regularity exceeds that required by (16). Use (13) with \(Q_{\rm even}=0\), and call the complete response \(\sigma_A\).

Recall the old test
\[
F_A(E)=E(e_0-E)^{d-2}\mathbf1_{[g,e_0]}(E),
\qquad
\widetilde F_A=F_A-B_0^*F_A,
\tag{24}
\]
where \(B_0\) is the complete scalar dilation operator of the base form. Its adjoint correction is supported below
\[
c_K e_0,
\qquad c_K=\frac{e_0}{e_0+2K},
\qquad
c_Ke_0/A\to .183712059969234\ldots.
\tag{25}
\]
For all sufficiently large \(A\),
\[
\varepsilon<T_b,
\qquad
\varepsilon<\frac12\log\frac{e_0+2K}{e_0}.
\tag{26}
\]
The limiting right-hand sides are respectively
\(.172924660086\ldots\) and \(.148632826840\ldots\).

Every leading response of \(\sigma_A\) starts at
\[
e_0e^{-2\varepsilon}/A
\to .202478821136400\ldots,
\tag{27}
\]
above the entire support (25). Every nonleading scalar input has energy at least \(e_0+2K\), so its response starts at
\[
(e_0+2K)e^{-2\varepsilon}/A
\to .272571495303392\ldots>u.
\tag{28}
\]
Consequently on the support of the old test, all nonleading scalar terms vanish, and the old adjoint correction vanishes on the leading response. Hence the exact complete scalar moment is
\[
\int\widetilde F_A(E)\,d\sigma_{A,0}(E)
=\int F_A(E)h_Q(E)\,dE.
\tag{29}
\]

The general causal scalar identity, without an evenness assumption on \(Q\), is
\[
Q'(0)=
\frac{4(2\pi e_0)^d e_0^{1-d}}{(d-2)!}
\int_g^{e_0}E(e_0-E)^{d-2}h_Q(E)\,dE.
\tag{30}
\]
Using \(Q'(0)=1\) therefore gives
\[
\boxed{\displaystyle
\int\widetilde F_A(E)\,d\sigma_{A,0}(E)
=\frac{(d-2)!}{4(2\pi)^d e_0}>0.}
\tag{31}
\]
This is an identity for the complete response, not an asymptotic estimate.

Apply the mean correction (20), also with support at most \(\varepsilon\). Every even window of the base form has zero complete \(\widetilde F_A\) moment by the preceding theorem, so (31) is unchanged. The resulting perturbation is homogeneous modular, has zero mean and threshold, and is supported at shaped radius at least \(.2024788211A+o(A)>bA\). It can therefore be added to the previous flat-prefix family without changing its gap or prefix.

The old complete scalar identity is thus genuinely specific to the one-form response space. It cannot be imposed on all finite combinations of delayed forms.

## What compact leading control still costs

The effective profile \(Q\) remains compact. Put
\[
U=e_0^2/g,
\qquad v(E)=E^{d-1}Q(t_E).
\]
Then
\[
h_Q(E)=\frac{v^{(d)}(E)}{2(2\pi e_0)^d},
\qquad
\int_g^U E^k h_Q(E)\,dE=0
\quad(0\le k<d).
\tag{32}
\]
These are the common leading-scalar constraints left after arbitrary compact profile synthesis. Conversely, distributional integration by parts shows that a weight annihilating every compact smooth \(Q\) on this full interval must be a polynomial in \(E\) of degree below \(d\). In particular no nonzero common leading annihilator can be supported only below the center \(e_0\).

The constraints (32) still have a nontrivial reserve price. Suppose, only for this paragraph, that the **leading response itself** has density at least one on \([g,bA]\), and that its negative part must be paid directly by a canonical-order donor on \([bA,U]\), without assistance from the nonleading response. Let
\[
p_A(E)=(E-z_0A)^{2\lfloor(d-1)/2\rfloor}\ge0,
\qquad z_0\in(b,U/A).
\tag{33}
\]
The corresponding moment inequality bounds an admissible amplification by
\[
\limsup A^{-1}\log t_A
\le
\max_{b\le z\le C}
\left[4\pi\sqrt z+
D\log\frac{|z-z_0|}{z_0-\kappa}\right],
\quad
C=\frac{u^2}{\kappa}=.407742274268857\ldots.
\tag{34}
\]
Choosing
\[
z_0=.359604831353745\ldots
\]
equalizes the left interior maximum at
\(z=.212911524232038\ldots\) and the upper endpoint \(z=C\). The resulting bound is
\[
\limsup A^{-1}\log t_A
\le5.085543135450\ldots
<5.219205700775\ldots.
\tag{35}
\]
The maximization is elementary: left of \(z_0\), the critical point solves
\(2\pi/\sqrt z=D/(z_0-z)\); right of \(z_0\), the expression is increasing.

Equation (35) is useful as a design constraint, but **does not obstruct the actual complete three-form correction**. Its nonleading scalar terms can contribute in the donor region, and the same profile synthesis may create cancellations between forms there. The old positive adjoint argument does not extend automatically, as (31) proves. A successful construction must estimate those complete cancellations and every spinning row, rather than charge the leading response independently.

The completed result of this batch is the exact three-form control theorem, its polynomial normalization bound, and the gap-preserving zero-mean violation (31). It supplies a genuinely distinct homogeneous mechanism. Whether its complete reserve can meet the actual deficit remains open; no new extremal-gap coefficient is claimed.
