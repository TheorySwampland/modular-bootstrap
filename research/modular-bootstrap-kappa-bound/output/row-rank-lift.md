# Scalar rank lift preserving every ordinary row degree

Date: 2026-09-23. The ordinary polynomial construction can retain degree \(L=\lfloor a/2\rfloor\) on every spin row and also match the scalar square-root rank moment. A separate scalar correction supplies this extra equation, with relative-cost exponent strictly below \(-511/2500\). Its addition preserves the existing full relative-cost exponent strictly below \(-47/1000\). The proof uses the actual vacuum source and finite coefficient bounds, including absolute Legendre-tail convergence at the scalar source origin.

This is input rank matching. It does not impose the different inverse response row \(P_C^{-1}g_C\), control inverse energy, preserve the earlier thermal-angular family, or produce a complete spectrum.

## Parameter and result

Use the narrow shell and actual ordinary source from [row-polynomial-cost.md](row-polynomial-cost.md), and the improved ordinary coefficient bound in [row-cost-refinement.md](row-cost-refinement.md):
\[
a\ge100,\quad \kappa=\frac1{10},\quad \alpha=\frac9{40},\quad v=\frac6{25},
\quad b=\kappa a,\quad C=a/4,\quad I_a=(\alpha a,va).
\tag{1}
\]
The reference measure is \(d\omega_0=dE/E\), and \(d\omega_J=dE/\sqrt{E^2-J^2}\) for nonzero J. The source is the continuous vacuum deletion
\[
n_a=-\mathbf1_{0<E\le b}q_a^{\rm vac}.
\]
It has no threshold atoms or added marker. Its actual scalar numerator obeys the inherited (V5) estimate
\[
|n_{a,0}(F)|\le1100aF e^{4\pi\sqrt{aF}}
\qquad(0<F\le b).
\tag{2}
\]
Use the same positive reserve \(H_{a,J}\) and \(\epsilon_0=(2^{20}66^6)^{-1}\). Define
\[
R=\frac{53+20\sqrt7}{3},\qquad
\Delta_E=2\pi\left(\sqrt{\alpha+\kappa}+\sqrt{\alpha-\kappa}-2\sqrt\kappa\right),
\quad \Delta_s=4\pi(\sqrt\alpha-\sqrt\kappa),
\]
\[
C_{\rm row}=\frac{1760(5/4)^{10}}{\epsilon_0},
\qquad C_{\rm lift}=\frac{64880640(5/4)^{10}}{\epsilon_0}.
\tag{3}
\]

For every integer \(0\le L\le a/2\), let r be the original ordinary-energy Legendre output, matching every polynomial through degree L on every source spin row. There is an explicit scalar correction q, supported on \(I_a\times\{0\}\), such that
\[
\int E^k[n_{a,J}+r_J+q_J]\,d\omega_J=0
\quad(0\le k\le L,\ J\in\mathbb Z),
\qquad
\langle g_C,n_a+r+q\rangle=0,
\tag{4}
\]
where \(g_C(E,J)=\mathbf1_{J=0}\sqrt E\). Put \(N=L+1\). The separate lift satisfies the finite bound
\[
\boxed{\|q/H_a\|_\infty
\le C_{\rm lift}a^{12}N^{3/2}R^N e^{-\Delta_s a}.}
\tag{5}
\]
Consequently
\[
\boxed{\|(r+q)/H_a\|_\infty
\le C_{\rm row}a^{12}(L+1)^2R^Le^{-\Delta_Ea}
+C_{\rm lift}a^{12}(L+1)^{3/2}R^{L+1}e^{-\Delta_sa}.}
\tag{6}
\]
For \(L=\lfloor a/2\rfloor\), these imply
\[
\boxed{\limsup_{a\to\infty}\frac1a\log\|q/H_a\|_\infty
<-\frac{511}{2500},\qquad
\limsup_{a\to\infty}\frac1a\log\|(r+q)/H_a\|_\infty
<-\frac{47}{1000}.}
\tag{7}
\]
The zero norm has logarithm \(-\infty\). The finite constants are coarse, and (6) is not asserted to be small already at \(a=100\).

## Exact projection correction

Let \(\Pi_L\) be orthogonal projection onto ordinary polynomials of degree at most L in \(L^2(I_a,dE)\). Its polynomial output is evaluated by the same polynomial outside \(I_a\). Define
\[
\phi_L(E)=\sqrt E-(\Pi_L\sqrt{\cdot})(E),\qquad
\mathcal N_L=\int_{I_a}\phi_L(E)^2\,dE,
\]
\[
e_L=\int_0^b\phi_L(F)n_{a,0}(F)\,\frac{dF}{F}.
\tag{8}
\]
The source integral is finite; a uniform bound that retains (2) is proved below. In the scalar row the original interpolant has \(r_0(E)=Ef_L(E)\mathbf1_{I_a}\), where \(f_L\) is a degree-L polynomial. Therefore orthogonality and the original moment equalities give
\[
\begin{aligned}
\langle g_C,n_a+r\rangle
&=\int_0^b\sqrt F\,n_{a,0}(F)\,\frac{dF}{F}
+\int_{I_a}\sqrt E\,f_L(E)\,dE\\
&=\int_0^b[\sqrt F-(\Pi_L\sqrt{\cdot})(F)]
 n_{a,0}(F)\,\frac{dF}{F}=e_L.
\end{aligned}
\tag{9}
\]
The fact that this original scalar density \(f_L\) is polynomial is essential to the source-only expression (9).

The desired correction is
\[
\boxed{q_0(E)=-\frac{e_L}{\mathcal N_L}E\phi_L(E)\mathbf1_{I_a}(E),
\qquad q_J=0\quad(J\ne0).}
\tag{10}
\]
Below \(\mathcal N_L>0\) is proved quantitatively. Orthogonality gives, for every polynomial p of degree at most L,
\[
\int p(E)q_0(E)\,\frac{dE}{E}
=-\frac{e_L}{\mathcal N_L}\int_{I_a}p\phi_L\,dE=0,
\]
while
\[
\int\sqrt E\,q_0(E)\,\frac{dE}{E}
=-\frac{e_L}{\mathcal N_L}\int_{I_a}\sqrt E\,\phi_L(E)\,dE=-e_L.
\tag{11}
\]
This proves (4). The scalar ordinary-mass condition is included by p = 1, as a local integral rather than a global scalar Hilbert test.

## Uniform square-root coefficient bound

Put
\[
h=\frac3{400},\qquad z=31,\qquad E=ah(z+x),\qquad
r_*=z-\sqrt{z^2-1}=\frac1{z+\sqrt{z^2-1}},
\quad \frac1{62}<r_*<\frac1{60}.
\tag{12}
\]
The shell corresponds to \(-1<x<1\). Write the Legendre expansion
\[
\sqrt{z+x}=\sum_{k\ge0}c_kP_k(x).
\]
For every integer \(k\ge1\), Rodrigues' formula and k integrations by parts give
\[
\operatorname{sgn}c_k=(-1)^{k-1},\qquad
A_k:=|c_k|=\frac{2k+1}{4k}b_{k-1}
\int_{-1}^1\sqrt{z+x}\,\mathfrak h(x)^k\,dx,
\tag{13}
\]
\[
b_m=4^{-m}\binom{2m}{m},\qquad
\mathfrak h(x)=\frac{1-x^2}{2(z+x)},\qquad
r_*-\mathfrak h(x)=\frac{(x+r_*)^2}{2(z+x)}.
\tag{14}
\]
All boundary terms vanish because of the order-k zero in \((1-x^2)^k\). The elementary recurrence \(b_{m+1}/b_m=(2m+1)/(2m+2)\) proves
\[
\frac1{\sqrt{4m+1}}\le b_m\le\frac1{\sqrt{m+1}},
\qquad
\frac1{4\sqrt k}\le\frac{2k+1}{4k}b_{k-1}\le\frac3{4\sqrt k}.
\tag{15}
\]
For example, after squaring, the lower induction reduces to
\((2m+1)^2(4m+5)-(2m+2)^2(4m+1)=1\); the upper induction also follows directly from the same recurrence.

For the upper integral bound in (13), use \(0\le\mathfrak h\le r_*\), \(1-u\le e^{-u}\), and \(z+x\le32\):
\[
\int_{-1}^1\sqrt{z+x}\,\mathfrak h(x)^k\,dx
\le32\sqrt{\frac{2\pi r_*}{k}}\,r_*^k
<\frac{64}{5\sqrt k}r_*^k.
\tag{16}
\]
The last inequality uses \(\pi<4\), \(r_*<1/60\), and \(2/15<4/25\).

For the lower integral bound, restrict to \(|x+r_*|\le1/(4\sqrt k)\), which lies inside \([-1,1]\). On that interval, \(z+x\ge30\) and
\[
\frac{(x+r_*)^2}{2r_*(z+x)}
\le\frac1{960r_*k}<\frac{62}{960k}<\frac1{2k}.
\]
Bernoulli's inequality gives \((\mathfrak h/r_*)^k\ge1/2\). Since \(\sqrt{z+x}>5\) and the interval has length \(1/(2\sqrt k)\), the integral in (13) is at least \(5r_*^k/(4\sqrt k)\). Together with (15)–(16), this proves the explicit two-sided bound
\[
\boxed{\frac5{16}\frac{r_*^k}{k}\le A_k\le10\frac{r_*^k}{k}
\qquad(k\ge1).}
\tag{17}
\]

## Source tail including zero

For a source point \(0\le F\le b\), put
\[
T(F)=z-\frac F{ah}\in[53/3,31],\qquad
\rho(F)=T(F)+\sqrt{T(F)^2-1}.
\]
Thus \(\rho(0)=r_*^{-1}\), and \(\rho(F)=\rho_E(F/a)\) for the extrapolation factor in the ordinary cost refinement. For \(k\ge1\), the Legendre integral representation gives the order-uniform bound
\[
0<P_k(T)\le\frac{2}{\sqrt k}\,[T+\sqrt{T^2-1}]^k
\qquad(T\ge53/3).
\tag{18}
\]
Indeed, with \(\rho=T+\sqrt{T^2-1}\), write the integrand as
\(\rho^k[1-c(1-\cos\vartheta)]^k\), where
\(c=\sqrt{T^2-1}/\rho=(1-\rho^{-2})/2>1/3\).
Using \(1-\cos\vartheta\ge2\vartheta^2/\pi^2\) and the Gaussian integral bounds the normalized integral by \(\sqrt{3\pi/(8k)}<2/\sqrt k\).

Equations (17)–(18) make the continued Legendre series absolutely and uniformly convergent throughout \(-31\le x\le-53/3\), because its k-th absolute term is at most \(20k^{-3/2}\). For \(-31<x<-1\), the geometric inequality \(r_*\rho<1\), and the same Legendre integral on a small complex neighborhood, give locally normal convergence. Local normal convergence also holds across x = -1: the modulus of the base in the Legendre integral tends to one there, while its coefficient decay ratio is \(r_*<1\). The sum is therefore the analytic continuation of the shell expansion; it equals \(\sqrt{z+x}\). At x = -31, uniform convergence and continuity extend the identity to the zero value. This argument justifies evaluating the Legendre remainder at F = 0; it does not merely assume convergence at the branch point.

Since \(P_k(-T)=(-1)^kP_k(T)\), all terms of the source remainder with \(k\ge N=L+1\) have the same negative sign. Only their absolute estimate is needed. The elementary tail bound
\(\sum_{k\ge N}k^{-3/2}\le3N^{-1/2}\)
yields
\[
\boxed{|\phi_L(F)|\le60\sqrt{ah}\,N^{-1/2}
[r_*\rho(F)]^N\qquad(0\le F\le b).}
\tag{19}
\]
In particular this estimate is finite at F = 0.

The source exponential and extrapolation factor must be kept together. For \(x=F/a\in(0,\kappa]\),
\[
\frac{d}{dx}\left[4\pi\sqrt x+\frac Na\log\rho_E(x)\right]
=\frac{2\pi}{\sqrt x}
-\frac{N/a}{\sqrt{(\alpha-x)(v-x)}}>10.
\tag{20}
\]
Here \(N=L+1\le a\) because \(L\le a/2\) and \(a\ge100\). The coarse estimates \(\sqrt\kappa<1/3\), \(\pi>3\), and
\(\sqrt{(\alpha-\kappa)(v-\kappa)}=\sqrt7/20>1/8\)
give (20). In particular the extra index N instead of L does not exceed the valid phase range. Continuity at x = 0 gives
\[
e^{4\pi\sqrt{aF}}\rho(F)^N
\le e^{4\pi\sqrt\kappa\,a}R^N.
\tag{21}
\]
Combining (2), (19), and (21), with \(\int_0^b dF=b=a/10\), proves
\[
\boxed{|e_L|\le6600a^2\sqrt{ah}\,N^{-1/2}
(r_*R)^N e^{4\pi\sqrt\kappa\,a}.}
\tag{22}
\]
The factor F from the actual source numerator in (2) cancels the scalar reference singularity before integration. No scalar reference mass alone is integrated near zero, and no positivity of the signed vacuum source is assumed.

## Shell norm and finite cost

On the shell, \(|P_k(x)|\le1\). Equations (17) and (12) therefore give
\[
\boxed{\|\phi_L\|_{L^\infty(I_a)}
\le20\sqrt{ah}\,\frac{r_*^N}{N}.}
\tag{23}
\]
Orthogonality on \(I_a\), where \(dE=ah\,dx\), gives the exact residual norm
\[
\mathcal N_L=2a^2h^2\sum_{k\ge N}\frac{A_k^2}{2k+1}.
\]
Keeping its first term and using \(2N+1\le3N\) yields
\[
\boxed{\mathcal N_L\ge\frac{25}{384}
 a^2h^2\frac{r_*^{2N}}{N^3}>0.}
\tag{24}
\]
Thus the exponentially small shell residual is not replaced by an unsupported positive constant.

From (10), \(E\le va\), and (22)–(24), the geometric factors cancel exactly:
\[
\begin{aligned}
\|q_0\|_\infty
&\le64880640\,a^2N^{3/2}R^N
 e^{4\pi\sqrt\kappa\,a},\\
64880640
&=6600\cdot20\cdot\frac{384}{25}\cdot\frac vh,
\qquad \frac vh=32.
\end{aligned}
\tag{25}
\]
The scalar reserve obeys
\[
H_{a,0}(E)\ge\frac{\epsilon_0}{(5a/4)^{10}}
 e^{4\pi\sqrt\alpha\,a}\qquad(E\in I_a).
\]
Dividing (25) by this bound proves (5). The original ordinary output has the first cost in (6); the triangle inequality proves the combined finite bound.

The exact rational comparisons already certified in the [ordinary cost refinement](row-cost-refinement.md), equations (22)–(23), give
\[
\Delta_s>\frac{19869}{10000},\qquad
\log R<\frac{713}{200},\qquad
\Delta_s-\frac12\log R>\frac{511}{2500}.
\tag{26}
\]
They also give \(\Delta_E-\tfrac12\log R>47/1000\). For \(L=\lfloor a/2\rfloor\), the polynomial prefactors and the extra factor R in (5) have zero logarithmic rate after division by a. Equations (5)–(6) prove (7).

## Scope

The correction is a real bounded scalar Hilbert numerator on the same physical shell, with an ordinary finite measure density. Endpoint values can be assigned zero, and no atoms occur. All ordinary moments through \(\lfloor a/2\rfloor\) survive on every row, including the scalar row; the additional square-root equation no longer requires reducing its ordinary degree to \(\lfloor a/4\rfloor\).

For independent signed spin rows and \(m_a=\lfloor a/10\rfloor\), there are \((2m_a+1)(L+1)+1\) independent ordinary equations, counting the extra square-root row. Removing only the scalar constant gives \((2m_a+1)(L+1)\) Hilbert rows. Both counts are asymptotic to \(a^2/10\) at the stated degree. Independence of the extra row follows also from (24).

Every ordinary row mass and the input g overlap now vanish, so their direct central and rank terms vanish. The actual inverse response \(\langle P_C^{-1}g_C,n_a+r+q\rangle\) is a separate condition. Its [positive finite capacity](row-response-capacity.md) does not supply an affordable additional cost. Nothing here changes that distinction or proves a full inverse-energy, threshold, thermal-angular-union, or spectral-feasibility estimate. No source coefficients were evaluated numerically; the new finite bounds follow from the displayed analytic inequalities and elementary arithmetic.

## Review

Two full read-only reviews independently checked the projection residual identity, Rodrigues coefficient and sign, all finite coefficient constants, normal continuation and absolute convergence at the source origin, the index \(N=L+1\) in the joint source phase, scalar reference measure, residual norm, finite lift cost, asymptotic margin, family count, and inverse-response distinction. Both passed; two TeX spacing errors were corrected before the final review. No new source integration or numerical inverse was performed. The arithmetic margins in (26) use the existing exact certificate in the cited cost refinement; the new coefficient constants are established by the inequalities displayed here.
