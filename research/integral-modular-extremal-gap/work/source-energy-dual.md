# Dual certificate for the constrained source energy

The exact source-energy objective from [the sharpness note](shaped-sharpness.md) has an attained Hilbert-space dual and an explicit nonnegative primal–dual gap. More concretely, an optimal bounded compensator saturates its permitted amplitude on each target row, with finitely many switching points on every compact target interval, except when an analytic switching function vanishes identically on that row. The switching-point equations, together with certified signs between the roots, are sufficient for global optimality. This gives a finite-parameter candidate mechanism and a certificate for the actual kernel, without replacing the source by its total variation.

No improved numerical gap follows from this note alone. The value of the resulting optimization for the MWK clearing source remains to be established.

## Setup

Use the real Hilbert space $\mathcal H=\mathcal H_{\Omega_B}$, the positive invertible operator $P=I+R_\Omega$, and the actual normalized anchor energy $q_\theta=Q_W(\theta)>0$. Put

$$
 \nu_0=-\sigma_{\rm low}+\delta_{(b,0)},\qquad
 r_0=(R\nu_0)_\Omega,\qquad a_0=6-z_{\nu_0}.
 \tag{1}
$$

Let $T\subset\Omega_B$ be the target and let $h=H_a/4$. Assume $T$ is a finite union of compact physical row intervals, its scalar interval is bounded away from zero, and $h\in L^2(T,d\omega)$ is nonnegative. Nonzero-spin endpoints $e=|J|$ are allowed; their reference measure singularity is integrable. These conditions cover the bounded compensation intervals used in initialization.

The threshold-response column is

$$
 \zeta_J(E)=c_J-t\!\left(P^{-1}R_{\Omega,J}(\cdot,E)\,d\omega\right).
 \tag{2}
$$

It is well defined and bounded on $T$ by the finite-measure inverse estimates. For $w\in L^2(T,d\omega)$ extended by zero, define

$$
 Kw=(R(w\,d\omega))_\Omega=R_\Omega E_Tw,
 \quad r(w)=r_0+Kw,
 \quad a(w)=a_0-\int_T\zeta w\,d\omega.
 \tag{3}
$$

Then the objective and admissible set are exactly

$$
 J(w)=\langle r(w),P^{-1}r(w)\rangle+q_\theta a(w)^2,
 \qquad \mathcal C=\{w\in L^2(T):|w|\le h\text{ a.e.}\}.
 \tag{4}
$$

No boundedness of $t$ on all of $\mathcal H$ is assumed. Only the response column (2), applied on the finite-measure target, enters (3).

## Exact dual

For $f\in\mathcal H$ and $s\in\mathbb R$, define the switching function and dual objective

$$
 \phi_{f,s}(E,J)=(Rf)_J(E)-s\zeta_J(E),
 \tag{5}
$$

$$
 \begin{aligned}
 D(f,s)={}&2\langle f,r_0\rangle+2sa_0
      -\langle f,Pf\rangle-\frac{s^2}{q_\theta}\\
 &\quad-2\int_T h|\phi_{f,s}|\,d\omega.
 \end{aligned}
 \tag{6}
$$

Both extrema in

$$
 \boxed{\min_{w\in\mathcal C}J(w)
              =\max_{f\in\mathcal H,\ s\in\mathbb R}D(f,s)}
 \tag{7}
$$

are attained. The maximizing pair $(f,s)$ is unique. The optimal response $(r(w),a(w))$ is unique, although the compensator itself need not be.

For a direct proof, put

$$
 A w=(P^{-1/2}Kw,-\sqrt{q_\theta}\langle\zeta,w\rangle),
 \qquad b=(P^{-1/2}r_0,\sqrt{q_\theta}a_0).
$$

The box $\mathcal C$ is weakly compact. The operator $K$ is compact because $R_\Omega$ is Hilbert–Schmidt; the second component of $A$ has finite rank. Thus $b+A\mathcal C$ is norm compact and convex. Let $y_*$ be its unique point nearest zero. The projection inequality gives $\langle y_*,y-y_*\rangle\ge0$ for all $y$ in this set. Therefore

$$
 \|y_*\|^2=\max_y\left\{
       2\langle y,b\rangle-\|y\|^2
          -2\int_T h|A^*y|\,d\omega\right\}.
$$

Writing $y=(P^{1/2}f,s/\sqrt{q_\theta})$ gives (6)–(7). This proof does not require an interior point of the $L^2$ box or a Slater condition.

## Optimality and saturation

A feasible $w$ is optimal if and only if, for

$$
 f=P^{-1}r(w),\qquad s=q_\theta a(w),
 \tag{8}
$$

its switching function satisfies

$$
 \begin{cases}
 w=-h,&\phi_{f,s}>0,\\
 w=h,&\phi_{f,s}<0,\\
 |w|\le h,&\phi_{f,s}=0.
 \end{cases}
 \tag{9}
$$

Indeed, the differential of $J$ is $2\int_T\phi_{f,s}\,\delta w\,d\omega$, and minimization of this linear expression over the box gives (9). Convexity makes the condition sufficient as well as necessary.

For each fixed nonzero spin, $\phi_{f,s}(E,J)$ is entire in $E$. In the scalar row it is an entire function of $\sqrt E$, hence is real analytic at every positive energy. On a compact target interval away from scalar zero, a nonidentically-zero switching function has finitely many zeros. Thus every nonexceptional target row of an optimizer has the form

$$
 w_J(E)=\sigma_k h_J(E),\qquad
 x_k<E<x_{k+1},\qquad \sigma_k\in\{-1,1\}.
 \tag{10}
$$

The signs change only at odd-order zeros of $\phi$. Zeros of even order need not introduce a change of sign. No uniform upper bound on the number of zeros is asserted.

The exception is precise: if an optimizer is strictly inside its amplitude box on a positive-measure subset of a row where $h>0$, then that row's switching function must vanish identically. In the scalar row this exception is impossible when $s\ne0$, because

$$
 (Rf)_0(0)=0,\qquad \zeta_0(0)=-1,
 \qquad \phi_{f,s}(0,0)=s.
 \tag{11}
$$

Consequently an unsaturated scalar row of positive measure forces $s=0$, or equivalently $z_{\nu_w}=6$: the separate threshold anchor contribution must vanish exactly. This conclusion uses the actual scalar normalization, rather than a generic convex-program argument.

## Finite switching-point characterization

Fix the number of switching points, their ordered positions $x_i$ in the interiors of the target intervals, and the initial sign in each row. Equation (10) defines a feasible candidate. Its integrals against the actual kernel give $r(w)$ and $a(w)$, and (8) then determines $f$ and $s$.

Assume $h_J$ is continuous and positive at an interior switching point $x_i>|J|$, and write $\sigma_-$ for the sign just to its left. Moving the switch gives the exact derivative

$$
 \frac{\partial J}{\partial x_i}
  =\frac{4\sigma_-h_J(x_i)}{\sqrt{x_i^2-J^2}}
        \phi_{f,s}(x_i,J).
 \tag{12}
$$

Thus every freely moving switch satisfies $\phi_{f,s}(x_i,J)=0$. More usefully, solving these equations and verifying

$$
 \sigma_k\phi_{f,s}(E,J)\le0
       \quad\text{on every interval }(x_k,x_{k+1})
 \tag{13}
$$

proves global optimality over the entire infinite-dimensional box. A second-derivative test is unnecessary. Formula (12) is only asserted at interior switches where the reference density is finite; a switch approaching a spin edge is treated by its one-sided integral variation.

This characterization does not presuppose that the global optimizer has few switches. It makes any successfully found finite-switch candidate fully certifiable, and the analytic argument proves that every nonexceptional exact optimum has some finite-switch representation on the stated target.

## Exact residual certificate

For every feasible $w$ and every $(f,s)$, set $\epsilon=r(w)-Pf$ and $a=a(w)$. Direct expansion gives

$$
 \boxed{\begin{aligned}
 J(w)-D(f,s)
 ={}&\langle\epsilon,P^{-1}\epsilon\rangle
       +\frac{(q_\theta a-s)^2}{q_\theta}\\
 &+2\int_T\bigl[h|\phi_{f,s}|+w\phi_{f,s}\bigr]\,d\omega.
 \end{aligned}}
 \tag{14}
$$

Every term is nonnegative. If $f$ and $s$ satisfy (8) exactly, the entire error is the explicit complementarity integral. For a saturated candidate, its contribution on an interval with sign $\sigma$ is

$$
 2h(|\phi|+\sigma\phi)=4h\max\{\sigma\phi,0\}.
 \tag{15}
$$

Hence only the portions with a wrong switching sign contribute to its optimality defect.

If a rigorous lower bound $P\ge\alpha I$ is available, an approximate solve gives the usable bound

$$
 J(w)-D(f,s)\le
 \alpha^{-1}\|\epsilon\|^2
   +\frac{(q_\theta a-s)^2}{q_\theta}
   +2\int_T[h|\phi|+w\phi]\,d\omega.
 \tag{16}
$$

The established qualitative coercivity supplies such an $\alpha$ abstractly. A numerical certificate using (16) must supply an effective certified value or an independently bounded residual inverse energy; the unknown constant in an $e^{CB}$ estimate is not a numerical enclosure. The exact identity (14) remains valid without that additional numerical input.

## Energy-budget obstruction

The dual can also be normalized into a single-test certificate. For $(f,s)\ne(0,0)$, put

$$
 n(f,s)=\langle f,Pf\rangle+s^2/q_\theta,
 \quad d(f,s)=\langle f,r_0\rangle+sa_0
               -\int_T h|\phi_{f,s}|\,d\omega.
$$

Optimizing the nonnegative scale of $(f,s)$ in (6) gives

$$
 \min_{\mathcal C}J
   =\sup_{(f,s)\ne0}\frac{[d(f,s)]_+^2}{n(f,s)}.
 \tag{17}
$$

In particular, $d(f,s)>\sqrt{E_*n(f,s)}$ rules out every admissible compensator with $J\le E_*$. The underlying column functional is

$$
 \ell_{f,s}(\nu)=\int\phi_{f,s}\,d\nu,
 \qquad
 d(f,s)=\ell_{f,s}(\nu_0)+6s
               -\int_T h|\phi_{f,s}|\,d\omega.
 \tag{18}
$$

The last term is the exact maximum cancellation allowed by the target reserve. This resembles a bootstrap separation functional, but it excludes only this source-energy budget and this compensation box. It is not a universal modular-spectrum upper bound. Conversely, a feasible compensator with a certified upper bound on $J$ can be inserted into the sufficient initialization criterion of the sharpness note. Neither direction replaces the full source-energy estimate by a statement about individual columns.
