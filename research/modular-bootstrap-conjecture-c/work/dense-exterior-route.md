# Dense exterior saddle

Date: 12 September 2026. A fugacity saddle extends the automatic positivity of the graded integer hierarchy beyond the dilute comparison in [graded-spin-saddle-route.md](graded-spin-saddle-route.md). Individual total-spin coefficients have a positive two-variable saddle asymptotic whenever the exact saddle stays in the controlled tilted domain and its maximum thermal entry times fugacity is bounded strictly below one. The corresponding folded coefficients are positive through every fixed fraction less than one half of the normalized atom-cap mass, at the same growing spin-modulus scale as before.

The proof applies to the positive real-weight modular relaxation. It therefore describes a region where these integer tests add no exclusion. The fugacity restriction is a sufficient analytic condition, not a proved location of the first negative coefficient. No spectrum is constructed and Conjecture C remains unresolved.

## Setup

Assume the positive-measure, integer-spin, strict chiral support, all-temperature convergence and full crossing hypotheses in the [individual-spin note](spin-sector-integer-route.md), along a family with

\[
a=\frac{c-1}{12},\qquad
\Delta\geq g\geq(1/12+\varepsilon)c,
\qquad \varepsilon>0,\qquad a\longrightarrow\infty.
\tag{1}
\]

Integer multiplicities are not assumed. Fix

\[
0<U<\tfrac12\log(1+24\varepsilon).
\]

Use a compact subset of the open domain

\[
\mathcal D_U=
\left\{(y,b):y>0,\ |b|<y,\ y^2-b^2<\tfrac34,
\ \left|\tfrac12\log\frac{y+b}{y-b}\right|<U\right\}.
\tag{2}
\]

For real \((y,b)\), put

\[
w_b=e^{-2\pi(y\Delta+bJ)},\qquad
M_b=\int w_b\,d\mu,\qquad
L_b=e^{-2\pi(y-|b|)g},\qquad
\delta_b=L_b/M_b.
\tag{3}
\]

The entry cap \(w_b\leq L_b\) follows from \(|J|<\Delta\). It caps an individual thermal entry, not the entry multiplied by its real multiplicity.

Let \(\mathfrak e_{k,Q}\) be the raw exterior coefficient of total spin \(Q\) and degree \(k\), with the normalization in [graded-spin-saddle-route.md](graded-spin-saddle-route.md). Equivalently it is the coefficient of \(t^ke^{2\pi iQx}\) in

\[
\exp\!\left(\int\log(1+t e^{-2\pi y\Delta}e^{2\pi iJx})\,d\mu\right)
\tag{4}
\]

near \(t=0\). All fixed-degree angular series converge absolutely. The cap-scaled hierarchy has the same coefficient signs.

## Exact fugacity function

For \(r>0\), define the positive-real fugacity integrals

\[
v=r w_b,\qquad
\mathcal F(r,b)=\int\log(1+v)\,d\mu,
\qquad
\kappa=\int\frac{v}{1+v}\,d\mu,
\qquad
\mathcal Q=\int\frac{Jv}{1+v}\,d\mu.
\tag{5}
\]

These integrals converge for every positive \(r\). Their derivatives with respect to \(\log r\) and \(b\) are ordinary absolutely convergent derivatives. The coefficient estimates below fix \(0<\eta<1\) and impose \(rL_b\leq\eta\). Define

\[
S_j=\int\frac{J^jv}{(1+v)^2}\,d\mu\quad(j=0,1,2),
\qquad
H=\begin{pmatrix}S_0&S_1\\S_1&S_2\end{pmatrix}.
\tag{6}
\]

The exact two-variable saddle equations are

\[
\boxed{\kappa(r,b)=k,\qquad \mathcal Q(r,b)=Q.}
\tag{7}
\]

For real multiplicities, the normalized generating function is not assumed to be a characteristic function of an integer-valued random pair. The positive occupation measure in (5) and the positive Hessian measure in (6) are sufficient for the estimates below.

The cap keeps the Cauchy circle strictly inside the logarithmic singularity radius. Ordinary count-coefficient extraction, followed by the convergent angular contour shift, gives

\[
\begin{aligned}
\mathfrak e_{k,Q}
={}&e^{\mathcal F(r,b)+2\pi bQ}r^{-k}
\frac1{2\pi}\int_{-\pi}^{\pi}\int_{-1/2}^{1/2}
\exp\bigl(\Psi(\theta,x)-ik\theta-2\pi iQx\bigr)\,dx\,d\theta,\\
\Psi(\theta,x)
={}&\int\log\frac{1+v e^{i\theta+2\pi iJx}}{1+v}\,d\mu.
\end{aligned}
\tag{8}
\]

The logarithm is its analytic branch at the origin of the fugacity disc. Since \(v\leq\eta<1\) and \(\int v\,d\mu=rM_b<\infty\), its series converges normally on the entire integration torus. Thus (8) is valid even for infinite total spectral mass and fractional multiplicities.

## Canonical input and Hessian

The exact canonical spin distribution at tilt \(b\) has probabilities proportional to \(w_b\,d\mu\). Write its mean and variance as \(m_b\) and \(\sigma_b^2\). The reviewed holomorphic and global estimates in [graded-spin-saddle-route.md](graded-spin-saddle-route.md) imply

\[
\sigma_b^2\asymp_K a,\qquad
\mathbb E_b|J-m_b|^n\leq C_{K,n}a^{n/2}\quad(n\geq2),
\qquad
|\phi_b(x)|\leq e^{-\lambda_Ka x^2}
\quad(|x|\leq1/2).
\tag{9}
\]

The moment bound follows from the canonical cumulants of every fixed order being \(O_K(a)\), or from the same holomorphic estimate and the moment-cumulant polynomial. Odd absolute moments are bounded by a neighboring even moment. All estimates are uniform on a fixed compact subset of (2).

At a count saddle \(\kappa=k\), one has

\[
k\leq rM_b\leq(1+\eta)k,
\qquad
\frac{rw_b}{(1+\eta)^2}
\leq\frac{v}{(1+v)^2}\leq rw_b.
\tag{10}
\]

Choose an integer \(J_0\) nearest to the canonical mean \(m_b\), and write \(X=J-J_0\). Its canonical mean has absolute value at most one half. In these sheared coordinates the Hessian is

\[
H_X=\int\frac{v}{(1+v)^2}
\begin{pmatrix}1&X\\X&X^2\end{pmatrix}d\mu.
\]

Equations (9)–(10) give the quadratic-form comparison

\[
c_{K,\eta}k I_2
\preceq
\begin{pmatrix}1&0\\0&a^{-1/2}\end{pmatrix}
H_X
\begin{pmatrix}1&0\\0&a^{-1/2}\end{pmatrix}
\preceq C_{K,\eta}k I_2.
\tag{11}
\]

The canonical second-moment matrix of \((1,X/\sqrt a)\) has bounded positive eigenvalues by (9) and the bounded mean of \(X\); (10) transfers the comparison. The integer shear has determinant one, so \(\det H_X=\det H\). In particular

\[
\det H\asymp_{K,\eta} a k^2.
\tag{12}
\]

## Localization on the count and spin torus

For each real phase \(t\),

\[
\begin{aligned}
\log\left|\frac{1+v e^{it}}{1+v}\right|
&=\frac12\log\left[1-\frac{2v}{(1+v)^2}(1-\cos t)\right]\\
&\leq-\frac{v}{(1+v)^2}(1-\cos t).
\end{aligned}
\tag{13}
\]

After the integer shear \(\theta\mapsto\theta-2\pi J_0x\), (10) and (13) imply

\[
|e^{\Psi(\theta,x)}|
\leq\exp\left[-c_\eta k
\left(1-\Re\bigl(e^{i\theta}\phi_X(x)\bigr)\right)\right],
\qquad
\phi_X(x)=e^{-2\pi iJ_0x}\phi_b(x).
\tag{14}
\]

The shear is an automorphism of the two-dimensional torus because \(J_0\) is an integer. It does not require the canonical mean or \(Q/k\) to be an integer and introduces no boundary term.

There is a uniform lower bound

\[
\boxed{
1-\Re\bigl(e^{i\theta}\phi_X(x)\bigr)
\geq c_K\min(\theta^2+a x^2,1),
\quad |\theta|\leq\pi,\ |x|\leq1/2.
}
\tag{15}
\]

To prove it near zero, use the global elementary inequality
\(1-\cos t\geq t^2/2-t^4/24\) with \(t=\theta+2\pi Xx\). The canonical second moment is bounded below by a positive constant times \(\theta^2+a x^2\), and its fourth moment is bounded above by a constant times \((\theta^2+a x^2)^2\). Choosing a sufficiently small fixed radius proves (15) there.

Outside this neighborhood, split into two cases. If \(|x|\geq d/\sqrt a\), (9) gives a fixed positive lower bound \(1-|\phi_X(x)|\geq1-e^{-\lambda_Kd^2}\). Otherwise, \(|\theta|\) is bounded away from zero, while

\[
|\phi_X(x)-1|\leq2\pi|x|\mathbb E_b|X|\leq C_Kd.
\]

A sufficiently small fixed \(d>0\) makes this error smaller than half the corresponding lower bound on \(1-\cos\theta\). This proves (15) globally, including rational spin phases and count-angle phases far from zero.

## Individual coefficient at finite fugacity

**Theorem.** Suppose \((r,b)\) solves (7), its tilted temperature pair lies in a fixed compact subset \(K\subset\mathcal D_U\), and \(rL_b\leq\eta<1\). For integers \(k\geq a\),

\[
\boxed{
\mathfrak e_{k,Q}
=\frac{e^{\mathcal F(r,b)+2\pi bQ}r^{-k}}
{2\pi\sqrt{\det H}}
\left[1+O_{K,\eta}(k^{-1})\right].
}
\tag{16}
\]

All quantities in the main term are exact and positive. The error is uniform over the admissible real-weight modular spectra and exact saddles in this domain.

For the proof, shear to \(X=J-J_0\). The spin target becomes \(Q-kJ_0\), and the exact saddle equations cancel both linear phases in (8). Put \(s=2\pi\sqrt a\,x\). The local angular exponent has the expansion

\[
-\frac12(\theta,s)\widetilde H_X(\theta,s)^T
+\text{an imaginary cubic term}
+O_{K,\eta}\bigl(k(|\theta|+|s|)^4\bigr),
\tag{17}
\]

where \(\widetilde H_X\) is the scaled matrix in (11). Every derivative of fixed order of the logarithm in a real phase is bounded by \(C_{\eta,n}v\) times the corresponding power of \(1+|X|/\sqrt a\). One may verify this by differentiating the absolutely convergent series of \(\log(1+v e^{it})\): \(\sum_{j\geq1}j^{n-1}v^j\leq C_{\eta,n}v\). Equations (9)–(10) therefore justify (17), uniformly despite unbounded spin.

Inside the symmetric disc \(\theta^2+s^2\leq k^{-4/5}\), the cubic term is small. Its first contribution integrates to zero against the centered Gaussian. The quartic remainder and squared cubic term have Gaussian integrals of relative order \(k^{-1}\). On the remainder of a fixed neighborhood, (14)–(15) give a negligible Gaussian tail. The part outside that neighborhood has absolute size \(O(e^{-c_{K,\eta}k})\); relative to the saddle scale \(1/(k\sqrt a)\), this is negligible when \(k\geq a\). The Gaussian integral with the normalization in (8) is

\[
\frac1{(2\pi)^2}\int_{\mathbb R^2}
e^{-\frac12 z^TH z}\,dz
=\frac1{2\pi\sqrt{\det H}},
\]

proving (16). This argument keeps \(\mathcal F\) and \(H\) exact; it never raises a leading vacuum approximation to the exterior degree.

## Availability of the saddle

The fugacity restriction can be expressed in terms of the normalized cap. At fixed \(b\), if \(k\delta_b<1\), the equation \(\kappa(r,b)=k\) has a unique solution between

\[
\frac{k}{M_b}\leq r_k(b)\leq
\frac{k}{M_b-kL_b},
\qquad
r_k(b)L_b\leq\frac{k\delta_b}{1-k\delta_b}.
\tag{18}
\]

Indeed, \(rM_b/(1+rL_b)\leq\kappa(r,b)\leq rM_b\), and \(\kappa\) increases strictly with \(r\). Thus a uniform bound

\[
k\delta_b\leq\vartheta<1/2
\tag{19}
\]

puts the count saddle inside a fixed cap \(\eta=\vartheta/(1-\vartheta)<1\).

For the spin equation, define \(q_k(b)=\mathcal Q(r_k(b),b)/k\). At fixed count, differentiation gives

\[
q_k'(b)
=-\frac{2\pi}{k}\left(S_2-\frac{S_1^2}{S_0}\right),
\qquad -q_k'(b)\asymp_{K,\eta}a.
\tag{20}
\]

The comparison follows by minimizing the quadratic form \(\int v(1+v)^{-2}(J-t)^2d\mu\) over \(t\), then using (9)–(10).

Also

\[
|q_k(b)-m_b|\leq C_{K,\eta}\sqrt a.
\tag{21}
\]

In fact \(q_k\) is the canonical spin average reweighted by \(f=(1+v)^{-1}\). Since \((1+\eta)^{-1}\leq f\leq1\), centering at \(m_b\) and using the canonical variance proves (21).

Suppose the canonical mean saddle \(m_{b_0}=Q/k\) lies in a prescribed compact set, and (19) holds uniformly on a fixed compact neighborhood of that set inside (2). Equations (20)–(21) and the intermediate value theorem then give the exact spin saddle

\[
b=b_0+O_{K,\eta}(a^{-1/2}).
\tag{22}
\]

The uniform neighborhood hypothesis in this statement matters: \(\delta_b\) depends on the spin tilt, and a bound at the single point \(b_0\) is not substituted for a bound along the interval used to locate the exact saddle.

This supplies individual-coefficient positivity up to a fixed fraction of the inverse of the largest \(\delta_b\) on that neighborhood. For lower degrees \(k<a\), the previous dilute theorem supplies positivity whenever that same compact hypothesis is used: \(k^2\delta_b\leq a^2\sup\delta_b\to0\) by the exponential cap estimate below. Combining the two results covers a whole initial degree range, rather than only a high-degree band.

## Folded coefficient at finite fugacity

At \(b=0\), no spin saddle is needed to analyze total spin modulo \(m\). Fix \(0<y<\sqrt3/2\), choose the count saddle \(\kappa(r,0)=k\), and retain \(rL_0\leq\eta<1\). Put \(D=e^{\mathcal F(r,0)}\) and use \(S_0\) from (6). The one-variable count saddle gives

\[
\mathcal E_k(0)
=\frac{Dr^{-k}}{\sqrt{2\pi S_0}}[1+O_\eta(k^{-1})].
\tag{23}
\]

The error follows from the same symmetric count-angle saddle; \(S_0\asymp_\eta k\).

For a general spin angle, (13) implies a useful integrated estimate:

\[
|\mathcal E_k(x)|\leq C_\eta Dr^{-k}k^{-1/2}
\exp\left[-c_\eta k(1-|\phi_0(x)|)\right]
\leq C_{y,\eta}Dr^{-k}k^{-1/2}
e^{-c_{y,\eta}k\min(a\,\operatorname{dist}(x,\mathbb Z)^2,1)}.
\tag{24}
\]

For the first bound, write \(\phi_0(x)=R e^{i\alpha}\) in (14) before the shear. If \(R\geq1/2\), the count-angle integral is bounded by a Gaussian of width \(k^{-1/2}\), times \(e^{-c k(1-R)}\). If \(R<1/2\), the entire integral is exponentially small in \(k\), and the factor \(k^{-1/2}\) is absorbed by reducing the exponential constant. The second bound uses (9).

For a residue \(s\) modulo \(m\), exact finite Fourier inversion and (23)–(24) yield

\[
\left|\frac{m\mathcal E_k^{[s]}}{Dr^{-k}/\sqrt{2\pi S_0}}-1\right|
\leq O_\eta(k^{-1})
+C_{y,\eta}\sum_{j=1}^{m-1}
e^{-c_{y,\eta}k\min(a\,\operatorname{dist}(j/m,\mathbb Z)^2,1)}.
\tag{25}
\]

The sum is at most

\[
2\sum_{j\geq1}e^{-c_{y,\eta}akj^2/m^2}
+m e^{-c_{y,\eta}k}.
\tag{26}
\]

Consequently there exists \(\zeta_{y,\eta}>0\) such that all residues are strictly positive for sufficiently large \(a\), uniformly when

\[
k\geq a,\qquad k\delta_0\leq\vartheta<1/2,
\qquad m\leq\zeta_{y,\eta}\sqrt{ak}.
\tag{27}
\]

If also \(m^2/(ak)\to0\), then

\[
\mathcal E_k^{[s]}
=\frac{Dr^{-k}}{m\sqrt{2\pi S_0}}[1+o(1)]
\tag{28}
\]

uniformly in the residue. The fixed-density condition remains sufficient; no \(k^2\delta_0\to0\) premise is used. Low degrees can again be covered by the previous [growing-modulus theorem](growing-modulus-route.md), after decreasing the fixed modulus constant if necessary.

## Degree scale and remaining transition

The modular thermal law gives, uniformly on a fixed compact tilted set,

\[
\delta_b\leq C_K e^{-a\rho_\varepsilon(y,b)},
\qquad
\rho_\varepsilon(y,b)
=\pi\left(\frac1{y+b}+\frac1{y-b}-2y\right)
+2\pi(1+12\varepsilon)(y-|b|)>0.
\tag{29}
\]

Thus every degree prefix with \(\limsup a^{-1}\log K_a<\inf_K\rho_\varepsilon\) satisfies the cap condition uniformly, allowing a fixed compact neighborhood as in (22). This doubles the sufficient exponential degree rate in the dilute theorem. At zero tilt, in units of \(c\),

\[
\rho_y=\frac{\pi}{6y}+2\pi\varepsilon y.
\]

The dense folded range includes exponential schedules

\[
\frac{\log m}{c}\to\mu,\qquad
\frac{\log k}{c}\to\sigma,
\qquad 0\leq2\mu<\sigma<\rho_y.
\tag{30}
\]

The exact inequalities (27) also cover fixed and polynomial modulus schedules. At the level of the actual normalized cap \(A_b=M_b/L_b\), (19) permits any fixed fraction \(k/A_b\leq\vartheta<1/2\), with the stated uniform-neighborhood qualification for locating an individual-spin saddle.

No sharp positivity transition at \(k=A_b/2\) is claimed. That fraction comes from the conservative relation (18) and the sufficient analytic restriction \(rL_b<1\). A single fractional cap factor \((1+L_bt)^d\), with noninteger \(d\), has a branch point at negative fugacity \(-L_b^{-1}\); crossing that circle cannot be justified for arbitrary real-weight data by the present Cauchy argument. This is an analytic limitation of this proof.

For comparison, a single cap atom with noninteger mass \(A>0\) gives \((1+Lt)^A\), whose first negative coefficient is at \(k=\lfloor A\rfloor+2\). Its normalized cap mass is exactly \(A\). This elementary real-weight example shows that arbitrary positive cap data do not guarantee positivity beyond degree approximately \(A\), but it lacks the required modular thermal and angular laws. It does not locate a transition for the torus problem or provide a modular violation. The interval between the proved finite-fugacity range and any useful full-class integer obstruction remains open.

## Verification

An independent complete-artifact review accepted the fractional-multiplicity analyticity, integer count-angle shear, global localization, both saddle normalizations, uniform \(O(k^{-1})\) error, saddle availability, folded coefficient bound and doubled exponential degree range. A separate algebra reviewer accepted the exact Hessian, count-constrained derivative, uniform neighborhood hypothesis, folded estimate and degree-scale section. The stated cap example was checked with its nonmodular scope retained. Relative links, control characters, display delimiters and the equation sequence were checked locally. All coefficient extractions occur within a normally convergent fugacity disc and an absolutely convergent angular contour. The only modular inputs are the previously reviewed canonical spin, moment and thermal estimates. Exact \(\mathcal F\), occupation saddle and Hessian are retained throughout; no leading asymptotic is interpreted as a constructed modular spectrum.
