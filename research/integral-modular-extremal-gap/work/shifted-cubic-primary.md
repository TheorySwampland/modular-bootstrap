# A fatal primary for the shifted cubic

Date: 2026-10-20. Status: an actual negative primary action rules out the specified shifted cubic as a whole-halfline upper functional. The offending slope is finite, extremely large, and independent of the charge. The same argument gives a necessary multiplier-sign condition on a continuous family of high-energy slopes. The later [positive-average obstruction](gamma-average-obstruction.md) excludes every fixed odd polynomial for this law at thresholds \(\Delta_*(c)\le(1/12+10^{-5})c\); the candidate window derived here remains relevant for higher thresholds.

The [entry](../ENTRY.md) was read in full. Use exactly the fixed signed law with \(\epsilon=1/100\) in [Actual sign of the signed eta family](signed-eta-sign.md), together with its absolutely convergent full-spectrum identity. The present note changes neither that law nor the established physical upper bound.

## Explicit offending energy

Retain
\[
B=10^6,\qquad Q=e^{-3750},\qquad A=\log100,\qquad
U=\frac{201}{200}=1.005,
\]
\[
m(z)=\int_0^\infty w(x)(\cosh(zx)-1)\,dx,
\qquad
\mathcal A(\beta)=1+4\beta\sum_{n\ge1}\frac n{e^{n\beta}-1}.
\tag{1}
\]
The candidate multiplier and a new tilt are
\[
p_r(z)=2z(r^2-z^2),\qquad r=\frac{2009}{2000}=1.0045,
\qquad
u_*=\frac{251}{250}=1.004<r.
\tag{2}
\]
Define the exact positive numbers
\[
\beta_*=2\pi e^{-2m'(u_*)},
\qquad
\boxed{\gamma_*=\frac{\mathcal A(\beta_*)+u_*}{2\beta_*}>1.}
\tag{3}
\]
All integrals defining (1) are finite. Thus \(\gamma_*\) is finite, despite its enormous size, and is fixed independently of \(c\).

For every sufficiently large real \(c\),
\[
\boxed{F_{c,p_r}(\gamma_*c)<0.}
\tag{4}
\]
The complete vacuum remains positive by the preceding note. Hence this candidate fails the primary-sign condition on every halfline whose threshold obeys
\[
\limsup_{c\to\infty}\frac{\Delta_c^*}{c}<\gamma_*,
\tag{5}
\]
in particular every target slope at or below \(1/6\).

The obstruction is at an allowed, fixed asymptotic energy. It does not rely on a formal real saddle, a finite sampled window, or an inference from the two previously positive endpoint actions.

## Global damping at the new tilt

On the remote interval \([B,B+1]\),
\[
w_B(x)\cosh(u_*x)
\ge\frac12Qe^{(u_*-1)x}
\ge\frac12e^{250}.
\tag{6}
\]
For \(u_*\le U\), the negative shell retains the bounds from the preceding note:
\[
\int|w_s(x)|\cosh(u_*x)\,dx<5000,
\qquad
\int x^2|w_s(x)|\cosh(u_*x)\,dx<\frac13.
\tag{7}
\]
The elementary interval inequality
\[
\int_B^{B+1}(1-\cos(tx))\,dx
\ge\frac1{30}\min(t^2,1)
\]
therefore gives
\[
\boxed{
m(-u_*)-\operatorname{Re}m(-u_*+it)
\ge d_*\min(t^2,1),\qquad
d_*=\frac{e^{250}}{60}-10000>0.
}
\tag{8}
\]
This controls all frequencies, including all remote-shell resonances. Also \(m'(u_*)>1\) and \(m''(u_*)>0\): the positive first and second moments from (6) dominate the finite negative-shell bounds. Consequently \(\beta_*<1\), which proves the inequality \(\gamma_*>1\) in (3).

## Actual normalized asymptotic

Let \(z_*=-u_*\), \(\sigma_*=m'(z_*)\), and define the exact positive primary carrier
\[
H_{c,\gamma_*}(\zeta)=
\int_{\mathbb R}e^{-\zeta s}e^s
\mathcal D(2\pi e^{2s/c})^{2(c-1)}
e^{-\gamma_*c\,2\pi e^{2s/c}}\,ds,
\]
\[
\mathcal D(\beta)=\prod_{n\ge1}(1-e^{-n\beta}),
\qquad
L(\beta)=\log\mathcal D(\beta).
\tag{9}
\]
Its phase and amplitude are
\[
\Phi_{\gamma_*}(\sigma)=
\sigma+2L(2\pi e^{2\sigma})-\gamma_*\,2\pi e^{2\sigma},
\qquad
a_0(\beta)=e^{-2L(\beta)}>0.
\tag{10}
\]
The phase is strictly concave, and (3) is precisely the saddle equation
\[
\Phi_{\gamma_*}'(\sigma_*)=z_*.
\]
Put
\[
\kappa_*=-\Phi_{\gamma_*}''(\sigma_*)>0,\qquad
v_*=m''(z_*)>0,\qquad
k_*=\Phi_{\gamma_*}(\sigma_*)-z_*\sigma_*.
\tag{11}
\]

The signed inverse integral is globally controlled by (8). More explicitly, positivity of the carrier and the normalized derivative estimate
\[
\frac{\|h_c^{(N)}\|_{L^1}}{\|h_c\|_{L^1}}\le C_N
\]
give
\[
\left|\frac{H_{c,\gamma_*}(z_*+it)}{H_{c,\gamma_*}(z_*)}\right|
\le\min(1,C_N|t|^{-N}).
\tag{12}
\]
Here \(h_c\) is the positive tilted density in (9). The estimate follows from logarithmic differentiation and fixed-saddle Laplace bounds for every polynomial moment of \(\beta+\beta^{-1}\), exactly as in the preceding note. The slope and tilt are fixed before taking \(c\to\infty\). Combining (8) and (12) bounds the complete unbounded frequency tail.

The local analytic carrier expansion and the stationary joint exponent \(m+k\) thus yield the actual asymptotic
\[
\boxed{
\frac{F_{c,p_r}(\gamma_*c)}
{2\pi^{c/2}e^{c[m(-u_*)+k_*]}}
\longrightarrow
\frac{a_0(\beta_*)p_r(-u_*)}{\sqrt{1+v_*\kappa_*}}
<0.
}
\tag{13}
\]
The multiplier value is explicitly
\[
p_r(-u_*)=-\frac{1008267}{500000000}<0.
\tag{14}
\]
Every other factor on the right of (13) is positive. This proves (4).

## Continuous remote interval

The argument is not confined to \(u_*\). Define
\[
u_s=\frac{803}{800}=1.00375,\qquad
\boxed{
u_{\mathrm d}=u_s+\frac{\log(600000)}{10^6}.
}
\tag{15}
\]
For every fixed \(u>u_{\mathrm d}\), the signed transform at \(-u\) has strict global damping. Indeed, put
\[
E(u)=e^{B(u-u_s)},\qquad
R(u)=e^{A(u-U)_+}.
\]
The remote density is at least \(E(u)/2\). The negative-shell mass and second moment are bounded by their values in (7), multiplied by \(R(u)\). The latter assertion is immediate for \(u\le U\); for \(u\ge U\), use
\[
\cosh(ux)\le e^{(u-U)x}\cosh(Ux)
\le e^{(u-U)A}\cosh(Ux).
\]
Thus
\[
m(-u)-\operatorname{Re}m(-u+it)
\ge d(u)\min(t^2,1),
\]
\[
d(u)=\frac{E(u)}{60}-10000R(u)>0.
\tag{16}
\]
For \(u\le U\), positivity is the definition of \(u_{\mathrm d}\). For \(u\ge U\), the ratio \(E(u)/R(u)\) increases because \(B>A\), so positivity persists.

The same bounds imply \(m'(u)>1\) and \(m''(u)>0\) on this interval. For example, the negative first moment is at most \(5000A R(u)\), while the positive first moment is at least \(BE(u)/4\). Define
\[
\beta(u)=2\pi e^{-2m'(u)},\qquad
\gamma(u)=\frac{\mathcal A(\beta(u))+u}{2\beta(u)}>1.
\tag{17}
\]
Since \(\beta'(u)<0\) and \(\mathcal A'(\beta)<0\),
\[
\gamma'(u)=\frac1{2\beta}
+\frac{\beta'}{2\beta^2}
\{\beta\mathcal A'(\beta)-\mathcal A(\beta)-u\}>0.
\tag{18}
\]
Also \(\gamma(u)\to\infty\) as \(u\to\infty\). For every fixed \(u>u_{\mathrm d}\) and fixed odd polynomial \(p\) with \(p(-u)\ne0\), the actual asymptotic (13), with the corresponding saddle data, gives
\[
\boxed{
\operatorname{sgn}F_{c,p}(\gamma(u)c)
=\operatorname{sgn}p(-u)=-\operatorname{sgn}p(u)
}
\tag{19}
\]
for sufficiently large \(c\).

The quantifiers in (19) are pointwise in the fixed tilt \(u\). No uniform charge threshold over the unbounded tilt interval is claimed or needed for the following necessary condition. If the functional is nonnegative on the whole primary halfline with target slope at most \(1/6\), then
\[
\boxed{p(u)\le0\qquad\text{for every }u>u_{\mathrm d}.}
\tag{20}
\]
Otherwise choose one fixed violating \(u\); its fixed slope \(\gamma(u)>1\) gives a negative allowed primary for every sufficiently large charge.

## Remaining multiplier window

The vacuum saddle lies strictly below the remote interval. A tighter analytic bracket than was needed previously is
\[
\boxed{1.00373<z_v<1.00374.}
\tag{21}
\]
At the lower endpoint, \(m_B'(z)\le(B+1)e^{-20+0.00373}<0.003\), so \(\beta(z)<7\) and \(\mathcal A(\beta(z))-z>0\). At the upper endpoint,
\(m_B'(z)\ge Be^{-10}/4>2\), so \(\beta(z)>40\) and the crossing function is negative. The established uniqueness of the vacuum root gives (21).

Furthermore
\[
1.003763<u_{\mathrm d}<1.003764
\tag{22}
\]
because \(13<\log(600000)<14\). For a generic fixed odd polynomial with positive leading vacuum action, equation (6) of the preceding note requires \(p(z_v)>0\). Continuity and (20) then force a real zero in
\[
(z_v,u_{\mathrm d}].
\tag{23}
\]
For shifted cubics \(p_r(z)=2z(r^2-z^2)\) with \(r>0\) and a nonzero leading vacuum coefficient, the two necessary sign conditions reduce to
\[
\boxed{z_v<r\le u_{\mathrm d}.}
\tag{24}
\]
The value \(r=1.0045\) fails this requirement and is explicitly excluded by (13). The later [positive-average theorem](gamma-average-obstruction.md) excludes the entire narrow interval in (24), including the saddle-zero case, when the required primary halfline begins at or below \((1/12+10^{-5})c\). It also excludes threshold sequences with limiting upper slope strictly below \(1/12+10^{-5}\). The interval remains a possible window for higher thresholds. Taken by itself, the vacuum leading formula at \(p(z_v)=0\) does not decide the sign, so the necessary root condition derived in this note uses the closed lower endpoint in that case.

The remote-interval argument alone does not exclude all fixed odd multipliers: a polynomial can change sign between the vacuum saddle and the remote interval. The positive-average theorem supplies that exclusion for the stated lower thresholds. Determining whether the remaining candidates work at a higher threshold, or determining the reflected point-primary sign itself, remains open.
