# Row polynomial review

Date: 2026-09-23. Scope: independent analytic derivation and complete audit of [the companion proof](../output/row-polynomial-cost.md), equations (1)–(33), for the separate-row ordinary energy-polynomial moment construction, its scalar square-root variant, and the added conditional far-region consequence. The research entry and inherited vacuum bound (V5) were read in full. The complete analytic audit passed.

## Source and geometry

For \(a\ge100\), put \(b=a/10\), \(m=\lfloor b\rfloor\), \(\alpha=9/40\), \(v=6/25\), and \(I_a=(\alpha a,va)\). The correction shell is physical on every source-bearing integer row \(|J|\le m\); it lies strictly above \(B=a/5\) and below \(C=a/4\).

The shaped inner boundary requires the stronger check \(B+J^2/(4B)\le17a/80<18a/80=\alpha a\), supplied by equation (8) of the companion proof. The upper shell endpoint is below C and hence below the shaped outer boundary \(C+J^2/(4C)\). Thus the whole closed shell lies strictly between the two shaped cutoffs.

The actual vacuum-only deletion source has row total variation

\[
M_J=\int_{|J|}^{b}|n_{a,J}(E)|\,d\omega_J(E)
\le1100a\sqrt{b^2-J^2}\,e^{4\pi a/\sqrt{10}}
\le110a^2e^{4\pi a/\sqrt{10}}.
\]

The first square root equals \(b\) for \(J=0\). This follows by retaining the factor \(E\) in (V5): \(\int_{|J|}^b E\,d\omega_J=\sqrt{b^2-J^2}\). The scalar ordinary source is finite because \(n_{a,0}(E)=O(E)\) at zero. No argument treats \(dE/E\) itself as a finite measure. The source also belongs to the compact Hilbert space at each fixed a; spinning edge singularities are integrable.

The function \(\sqrt{E+J}+\sqrt{E-J}\) increases with E and decreases with \(|J|\). Thus throughout the shell and source spin range,

\[
H_{a,J}(E)\ge
\frac{\epsilon_0}{(5a/4)^{10}}
\exp\!\left[2\pi a\left(\sqrt{\frac{13}{40}}+\sqrt{\frac18}\right)\right].
\]

Here \(a+E+1\le5a/4\) uses \(a\ge100\). The resulting exponent gap is

\[
\Delta=
2\pi\left(\sqrt{\frac{13}{40}}+\sqrt{\frac18}-\frac2{\sqrt{10}}\right)
>\frac95.
\]

An exact certificate is \(\sqrt{13/40}>57/100\), \(\sqrt{1/8}>353/1000\), \(\sqrt{1/10}<317/1000\), and \(\pi>157/50\). These give \(\Delta>45373/25000>9/5\). A decimal evaluation, used only for orientation, is \(1.8295729020558147\).

## Ordinary energy normalization

Let \(x(E)=(400E/a-93)/3\), so the shell maps to \((-1,1)\), and the entire source interval maps inside \([-31,-53/3]\). For normalized Legendre polynomials \(P_k(1)=1\), set

\[
b_{J,k}=\int P_k(x(E))n_{a,J}(E)\,d\omega_J(E).
\]

The independently derived exact correction is

\[
r_J(E)=-\frac{\sqrt{E^2-J^2}}{(3/200)a}
\sum_{k=0}^{L}(2k+1)b_{J,k}P_k(x(E)),
\qquad E\in I_a.
\]

It is zero off the open shell and at both endpoints. The identity \(\int_{-1}^1P_kP_\ell\,dx=2\delta_{k\ell}/(2k+1)\) verifies every target with its sign and Jacobian retained. At \(J=0\), the numerator factor is E.

The [NIST Legendre integral representation](https://dlmf.nist.gov/18.10.E5), inspected 2026-09-23 in DLMF version 1.2.8, gives \(|P_k|\le1\) on \([-1,1]\), and continuation gives \(|P_k(x)|\le(|x|+\sqrt{x^2-1})^k\) outside that interval. Thus \(|b_{J,k}|\le M_J62^k\), because \(31+\sqrt{960}=31+8\sqrt{15}<62\). The numerator Jacobian obeys

\[
\frac{\sqrt{E^2-J^2}}{(3/200)a}\le16.
\]

Consequently the common relative bound is

\[
\left\|\frac r{H_a}\right\|_\infty
\le
\frac{1760(5/4)^{10}}{\epsilon_0}
a^{12}(L+1)^2\,62^L e^{-\Delta a}.
\]

The global norm is a maximum over disjoint rows, so no spin-count factor is needed. A second independent reviewer checked this normalization and the scalar edge treatment.

For \(L=\lfloor a/4\rfloor\), the number of independent ordinary constraints is \((2m+1)(L+1)\sim a^2/20\). Since \(e^{7/10}>1+7/10+(7/10)^2/2+(7/10)^3/6=12013/6000>2\), one has \(\log62<6\log2<21/5\). Therefore the upper cost rate is strictly below \(-3/4\).

## Scalar square-root normalization

Keep degree L on each nonzero row, and replace the scalar test family by all powers of \(s=\sqrt E\) through degree \(D=2L+1\). Put

\[
A=\sqrt{\alpha a},\quad B_s=\sqrt{va},\quad
d_s=B_s-A,\quad
\tau(s)=\frac{2s-A-B_s}{d_s},
\quad
d\widetilde\nu_0(s)=2n_{a,0}(s^2)\frac{ds}{s}.
\]

For \(b_k=\int P_k(\tau(s))\,d\widetilde\nu_0(s)\), the exact construction is

\[
f_s(s)=-\frac1{d_s}\sum_{k=0}^{D}(2k+1)b_kP_k(\tau(s)),
\qquad
r_0(E)=\frac{\sqrt E}{2}f_s(\sqrt E).
\]

Indeed \(r_0(E)dE/E=f_s(s)ds\), so there is no missing factor of two. The source total variation is unchanged by this pushforward.

For \(r_*=\sqrt{15/16}\), the source extrapolation endpoint has modulus

\[
q=\frac{1+r_*}{1-r_*}=31+8\sqrt{15}<62.
\]

The exact rational comparison \(16\cdot61^2-15\cdot63^2=1\) proves \(r_*<61/63\), and therefore \(q<62\) and \(B_s/(2d_s)<63/4<16\). The exterior growth base is less than \(2q<124\). The simultaneous bound is consequently

\[
\left\|\frac r{H_a}\right\|_\infty
\le
\frac{1760(5/4)^{10}}{\epsilon_0}
a^{12}(2L+2)^2\,124^{2L+1}e^{-\Delta a}.
\]

This imposes every original degree-L energy moment and the exact scalar square-root moment. It actually imposes all scalar half-powers \(E^{k/2}\) for \(0\le k\le2L+1\). Its ordinary dimension is \(2(m+1)(L+1)\); for \(L=\lfloor a/8\rfloor\) this is asymptotic to \(a^2/40\). Using \(\log124<\log128<49/10\), its upper cost rate is strictly below \(-23/40<-1/2\).

## Operator scope

For \(f=n_a+r\), every row mass vanishes. The canonical central term in [the concentration comparison, equation (5)](../output/concentration-transfer.md) is independent of both energies:

\[
2\mathbf1_{jJ\ne0}Z_{j,J}(1/2).
\]

It therefore annihilates f directly. The scalar square-root variant also has \(\langle g_C,f\rangle=0\), so the direct operator \(12g_C\otimes g_C\) annihilates f. These conclusions do not automatically hold for \(P_C^{-1}f\).

Only the scalar constant among the displayed row tests is outside \(L^2(dE/E)\). It is a legitimate ordinary-measure constraint, but must be omitted from a Hilbert Gram matrix. Every positive scalar power in either construction is a Hilbert test. Hence each Hilbert dimension is its ordinary dimension minus one.

These dimensions refer to the unrestricted direct sum of signed spin rows. If the ambient domain is restricted to spin-even functions, the positive- and negative-spin constraints duplicate and must be counted only once. The actual symmetric source produces a symmetric correction without changing the full-space independence statement.

Neither construction proves the full inverse energy, the true inverse threshold equation, preservation of the previous thermal/angular moment union, or a completed spectrum. The central and rank cancellations concern their direct action on f, and supply no invariant-subspace claim.

## Check status

The source estimate, worst-spin geometry, both Riesz normalizations, both exponent certificates, the dimension count, and the direct-operator caveat passed independent derivation. A subsidiary reviewer checked the Legendre and scalar pushforward calculations independently. Eight auxiliary rational comparisons were also reproduced with exact Python fractions through uv; they corroborate the displayed elementary proofs and introduce no numerical integration.

The subsequent complete read of the companion proof checked all equations (1)–(28), their quantifiers, the sign of each target, exact source rather than denominator-one data, the shaped shell location, and the distinction between direct kernel cancellation and the inverse seed. No mathematical correction was required. Three prose qualifications were identified: the dimension refers to independent signed spin rows; the Riesz functional is initially defined on the finite polynomial subspace; and the continuous-spin extremal reserve exponent is a uniform lower bound, not necessarily the attained integer-spin minimum when b is noninteger.

The theorem is approved at its stated scope: exact actual-source moment matching with the displayed finite bounds and negative asymptotic reserve rates. No canonical file was changed and no commit was made in this review.

## Absolute norm and far region

The following added corollary was independently derived after the original equation (1)–(28) audit. Put \(S=4\pi/\sqrt{10}\), and use the raw numerator bounds

\[
R_{\rm poly}=1760a^2(L+1)^2\,62^Le^{Sa},
\qquad
R_{\sqrt{\ }}=1760a^2(2L+2)^2\,124^{2L+1}e^{Sa}.
\]

Both follow before division by the reserve. For either construction let R be the corresponding bound, and let \(f=n_a+r_a\). Its shell support has

\[
\omega(\operatorname{supp}r_a)
\le\frac1{\beta a}\int_{E\le va}E\,d\omega
\le W_a:=\frac{3v^2a}{\beta}.
\]

The lower support bound is essential at the scalar origin. The use of the cumulative estimate is valid throughout \(a\ge100\). Consequently

\[
\|r_a\|_{\mathcal H_C}\le R\sqrt{W_a},\qquad
\|r_a\,d\omega\|_{\rm TV}\le RW_a,\qquad
\|r_a\|_\infty\le R.
\]

Applying (V5), \(E^2\le bE\), and \(\int_{E\le b}E\,d\omega\le3b^2\), gives

\[
\|n_a\|_{\mathcal H_C}
\le1100\sqrt3\,ab^{3/2}e^{Sa},
\qquad
\|n_a\,d\omega\|_{\rm TV}\le3300ab^2e^{Sa},
\qquad
\|n_a\|_\infty\le1100ab\,e^{Sa}.
\]

The source and shell supports are disjoint, and R dominates the source numerator bound. Hence \(\|f\|_\infty\le R\); triangle inequalities give the sum of the displayed bounds for its Hilbert norm and ordinary total variation. The scalar factors remain integrable: \(|n_0|dE/E=O(dE)\) and \(|n_0|^2dE/E=O(E\,dE)\).

For \(L=\lfloor\eta a\rfloor\), each of these three norms has upper exponential rate at most

\[
z_{\rm poly}=S+\eta\log62
\quad\text{or}\quad
z_{\sqrt{\ }}=S+2\eta\log124.
\]

These are upper rates, not equalities with matching lower bounds. For the respective choices \(\eta=1/4\) and \(\eta=1/8\), the elementary comparisons already used above imply

\[
z_{\rm poly}<2\pi-\frac{19}{20},
\qquad
z_{\sqrt{\ }}<2\pi-\frac{31}{40}.
\]

Indeed \(S<4\pi/3\), \(\log62<21/5\), \(\log124<49/10\), and \(\pi>3\).

For the spatial implication retain the full shaped inverse \(P_C^{-1}\) at \(C=a/4\). The proof of [the spatial estimate, equation (7)](../output/spatial-shell-transfer.md) permits substituting any proved Hilbert bound for its \(Z_a\). At observation energy \(D_o=2a\), the compact-input kernel column and observation prefactors have only polynomial growth, the inherited sharp inverse upper rate is \(2\pi\), and the reserve contributes rate \(-4\pi\). Thus

\[
\limsup_{a\to\infty}a^{-1}\log
\sup_{\substack{z\in\Omega_C^c\\E\ge2a}}
\frac{|(\mathcal RP_C^{-1}f)(z)|}{H_a(z)}
\le z-2\pi<0.
\]

This consequence retains the assumptions of the inherited [sharp inverse upper bound](../output/inverse-rate.md), including the shaped energy-evaluation family for every fixed \(q>4\pi\). The polynomial construction does not establish those assumptions. No inverse cutoff is reduced, and an \(o(a)\) inverse remainder is sufficient; an \(O(\log a)\) remainder is not claimed. The crude finite coercivity estimate alone would not yield the stated negative rate.

The subsidiary reviewer independently checked the finite numerator, Hilbert, total-variation, and scalar-origin bounds, as well as both strict rational rate margins. This corollary does not control the remaining finite observation region, the direct higher-kernel remainder, the true inverse threshold, or full Schur energy.

The completed companion equations (29)–(33) were then read in full and passed without correction. In particular, \(\mathfrak m_a=108a/125\), the alternative certificates \(z_{\rm poly}<101/20<6<2\pi\) and \(z_{\sqrt{\ }}<209/40<6<2\pi\), the ordinary-measure total-variation notation, and the upper-rate quantifiers are correct. The final proof explicitly retains the all-\(q>4\pi\) inverse premise, the unchanged cutoff \(C=a/4\), and the \(o(a)\) inverse remainder. Approval covers equations (1)–(33) at precisely this stated scope.
