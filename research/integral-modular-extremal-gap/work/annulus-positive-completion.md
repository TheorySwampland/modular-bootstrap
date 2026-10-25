# Positive completion on a finite annulus

A threshold-free correction that preserves an already prescribed band can make the continuous numerator positive on a larger finite annulus whenever one explicitly defined inverse threshold mode has both signs. The correction can increase the numerator at every point of that annulus. Its energy is bounded by the squared actual negative deficit divided by a positive Schur constant and a sign-balance factor. This is a statement about the complete signed response, including its direct density.

When the inverse threshold mode has one sign, one scalar inequality is necessary and sufficient for finite-annulus positivity. For the coherently cleared canonical source, its left-hand side is exactly the threshold of the ordinary inverse on the larger band. Neither the useful large-charge size of the sign-balance factor nor the required exterior reserve estimate has been established here. No larger primary gap follows yet.

The later [actual signed-repair theorem](actual-signed-annulus-repair.md) proves that the monotone deficit-filling responses below exceed the proposed reserve for the intrinsic and compact minimum initializers. Their feasibility identities remain valid. A repair within that reserve must also reduce existing positive continuum; the [positive-cone calculation](positive-cone-coercivity.md) gives its exact contact-source form and explains why a uniform cone-coercivity estimate alone cannot certify the cost.

The [entry](../ENTRY.md) was reread in full. The accepted inputs are the full positive band operator, ordinary-measure inverse, threshold functional, and energy-to-exterior estimate in [shaped-inverse.md](shaped-inverse.md). The screened kernel and finite enlargement identity are recorded in [shaped-cutoff-flow.md](shaped-cutoff-flow.md). The present deduction does not replace the full kernel by its arithmetic-free part. It awaits independent review.

## Schur operator and threshold mode

Fix \(0<D<C<\infty\), and write

$$
\begin{aligned}
I&=\Omega_D,\qquad X=\Omega_C\setminus\Omega_D,\\
\Omega_b
&=\{(E,J):E>0,\ E\ge |J|,\
       \sqrt{E+J}+\sqrt{E-J}\le2\sqrt b\},\\
\mathcal H_X&=L^2(X,d\omega),\qquad
d\omega_J(E)=\frac{dE}{\sqrt{E^2-J^2}}.
\end{aligned}
\tag{1}
$$

For \(J=0\), the convention is \(d\omega_0=dE/E\). The annulus has finite reference measure, including at newly opened spin rows. All Hilbert spaces and functions in this note are real. Let \(R\) be the full accepted symmetric kernel and decompose

$$
P_C=I+R_{\Omega_C}
=
\begin{pmatrix}
P_D&B\\
B^*&I_X+R_{X,X}
\end{pmatrix}.
\tag{2}
$$

Its Schur complement is

$$
S=I_X+R_{X,X}-B^*P_D^{-1}B
 =I_X+K_D|_{X\times X}.
\tag{3}
$$

It is bounded, positive, and invertible. Fix any valid lower bound

$$
S\ge\alpha I_X,\qquad \alpha>0.
\tag{4}
$$

For \(w\in\mathcal H_X\), define its band-preserving seed lift by

$$
\mathcal Lw=
\begin{pmatrix}
-P_D^{-1}Bw\\
w
\end{pmatrix}.
\tag{5}
$$

The ordinary inverse estimates make the interior density a finite measure even at the scalar origin. Thus the accepted threshold functional \(t\) is defined on \(\mathcal Lw\,d\omega\). Direct multiplication gives

$$
P_C\mathcal Lw=
\begin{pmatrix}0\\Sw\end{pmatrix},
\qquad
Q(\mathcal Lw)=\langle w,Sw\rangle_X.
\tag{6}
$$

Here \(Q(v)=\langle v,P_Cv\rangle\), equivalently the same global quadratic form on any rectangular band containing the seed support. In particular, \(Sw\) in (6) is the complete positive-energy numerator on \(X\), with the direct seed \(w\) included.

Put

$$
\zeta(x)=c_{J_x}
-t\!\left(P_D^{-1}R(\,\cdot\,,x)|_I\,d\omega\right),
\qquad
c_0=-1,\quad c_J=2d(|J|)\ (J\ne0).
\tag{7}
$$

The function \(\zeta\) is bounded on this finite annulus, and the ordinary finite-measure calculation yields

$$
t(\mathcal Lw\,d\omega)=\langle\zeta,w\rangle_X.
\tag{8}
$$

Assume \(\zeta\ne0\), and define

$$
h=S^{-1}\zeta,\qquad
\gamma=\langle\zeta,S^{-1}\zeta\rangle_X>0,
\qquad
\theta_*=\frac{\mathcal Lh}{\gamma}.
\tag{9}
$$

Then

$$
t(\theta_*\,d\omega)=1,\qquad
(P_C\theta_*)|_I=0,\qquad
(P_C\theta_*)|_X=\frac{\zeta}{\gamma},
\qquad
Q(\theta_*)=\frac1\gamma.
\tag{10}
$$

Among all lifts \(\mathcal Lw\) with threshold one, \(\theta_*\) has the least energy: Cauchy–Schwarz in the \(S\) inner product gives
\(1=\langle\zeta,w\rangle^2\le\gamma\langle w,Sw\rangle\), with equality precisely at \(w=h/\gamma\).

For every \(w\), the threshold-free seed

$$
\eta_w=\mathcal Lw-\langle\zeta,w\rangle_X\theta_*
\tag{11}
$$

has zero complete numerator on \(I\), zero threshold, and complete numerator

$$
Tw\quad\hbox{on }X,\qquad
T=S-\frac{\zeta\otimes\zeta}{\gamma}.
\tag{12}
$$

Its exact energy is

$$
Q(\eta_w)=\langle w,Tw\rangle_X
=\min_{s\in\mathbb R}\langle w-sh,S(w-sh)\rangle_X.
\tag{13}
$$

Consequently,

$$
T\ge0,\qquad
\ker T=\mathbb Rh,\qquad
\operatorname{Ran}T=h^\perp.
\tag{14}
$$

For the last assertion, if \(y\perp h\), then
\(\langle\zeta,S^{-1}y\rangle=\langle h,y\rangle=0\), and therefore

$$
T(S^{-1}y)=y,\qquad
\eta_{S^{-1}y}=\mathcal L(S^{-1}y),\qquad
Q(\eta_{S^{-1}y})=\langle y,S^{-1}y\rangle
\le\alpha^{-1}\|y\|^2.
\tag{15}
$$

If \(\zeta=0\), (8) already makes every lift threshold-free, and \(S\) maps onto all of \(\mathcal H_X\). In that exceptional case every finite-annulus target is attainable directly by (6), without an anchor or a scalar compatibility condition.

## Exact positivity criterion

Let \(r_0\in\mathcal H_X\) be the actual continuous numerator before this annulus correction. Let \(f_*\in\mathcal H_X\) be the desired floor and set

$$
f=r_0-f_*,
\qquad
\beta=\langle h,f\rangle.
\tag{16}
$$

A threshold-free lift preserving \(I\) produces a numerator at least \(f_*\) almost everywhere on \(X\) if and only if there is a \(p\in\mathcal H_X\), \(p\ge0\), such that

$$
\langle h,p\rangle=\beta.
\tag{17}
$$

Indeed, its required response is \(y=p-f\), and (14)–(15) show that this response is attainable exactly when \(y\perp h\). Thus:

* If both \(h_+\) and \(h_-\) are nonzero, positivity is feasible for every \(r_0\) and every floor \(f_*\).
* If \(h\ge0\) and \(h\ne0\), positivity is feasible exactly when \(\beta\ge0\).
* If \(h\le0\) and \(h\ne0\), positivity is feasible exactly when \(\beta\le0\).

Here \(h_+=\max(h,0)\) and \(h_-=\max(-h,0)\). These conditions include equality. For example, in the second case one may take \(p=\beta h/\|h\|^2\), including \(p=0\) when \(\beta=0\), and then lift \(S^{-1}(p-f)\). Strict positivity of the scalar pairing is not needed when arbitrary signed seeds are permitted.

This is a finite-annulus statement. It does not require the seed to be positive, and it does not assert that the induced response remains positive outside \(\Omega_C\).

## Explicit deficit correction

Suppose that \(h_+\ne0\) and \(h_-\ne0\). Only the actual negative deficit is needed for an energy estimate. Put

$$
d=(f_*-r_0)_+=f_-,
\qquad
u=\langle h_+,d\rangle,\quad
v=\langle h_-,d\rangle.
\tag{18}
$$

If \(u\ge v\), define

$$
y=d+\frac{u-v}{\|h_-\|^2}h_-.
\tag{19}
$$

If \(u<v\), use

$$
y=d+\frac{v-u}{\|h_+\|^2}h_+.
\tag{20}
$$

Both formulas give

$$
y\ge d\ge0,\qquad
\langle h,y\rangle=0,\qquad
r_0+y\ge f_*.
\tag{21}
$$

Thus the actual complete response raises the numerator at every point of \(X\). The compensating negative response required by modularity is allowed outside \(\Omega_C\), where its size must still be controlled.

The norm estimate is sharper than a triangle inequality. In case (19),

$$
\begin{aligned}
\|y\|^2
&=\|d\|^2+\frac{u^2-v^2}{\|h_-\|^2}\\
&\le
\frac{\|h\|^2}{\|h_-\|^2}\|d\|^2,
\end{aligned}
\tag{22}
$$

because \(u\le\|h_+\|\|d\|\). The analogous estimate holds with the signs exchanged in (20). Define the sign-balance factor and the resulting cost constant by

$$
\chi=\frac{\min(\|h_+\|^2,\|h_-\|^2)}{\|h\|^2}>0,
\qquad
c_{\rm pos}=\alpha\chi.
\tag{23}
$$

The explicit threshold-free seed
\(\eta=\mathcal L(S^{-1}y)\) therefore satisfies

$$
\boxed{
Q(\eta)\le
\frac{\|(f_*-r_0)_+\|^2}{c_{\rm pos}}.
}
\tag{24}
$$

No sum of absolute input-column bounds appears in (24). The quantities are the actual signed coherent field, the exact Schur operator, and its exact inverse threshold mode.

## Least energy and obstacle equation

Among all feasible final annulus numerators, the least energy is the minimum

$$
\min_{\substack{p\ge0\\\langle h,p\rangle=\beta}}
\frac12\langle p-f,S^{-1}(p-f)\rangle.
\tag{25}
$$

The feasible set is closed and convex. Whenever it is nonempty, the positive bounded inverse \(S^{-1}\) makes the objective coercive and strictly convex. Hence (25) has a unique minimizer. Its doubled minimum is the least seed energy among the threshold-free lifts producing the required floor.

In the mixed-sign case, it can also be obtained from the obstacle problem

$$
\min_{w\ge0}
\left\{\frac12\langle w,Tw\rangle+\langle f,w\rangle\right\}.
\tag{26}
$$

Indeed, for \(w\ge0\),

$$
\begin{aligned}
\langle w,Tw\rangle
&\ge\alpha\,\operatorname{dist}(w,\mathbb Rh)^2\\
&\ge\alpha
\frac{\min(\|h_+\|^2,\|h_-\|^2)}{\|h\|^2}\|w\|^2
=c_{\rm pos}\|w\|^2.
\end{aligned}
\tag{27}
$$

The second inequality follows from
\(|\langle h,w\rangle|
\le\max(\|h_+\|,\|h_-\|)\|w\|\).
Thus (26) has a minimizer by weak compactness. Its variational inequality is exactly

$$
q=f+Tw\ge0,\qquad w\ge0,\qquad
\langle w,q\rangle=0.
\tag{28}
$$

For example, testing against \(0\) and \(2w\) gives the last equality; testing against \(w+v\), \(v\ge0\), gives \(q\ge0\). The response \(Tw\) therefore produces the desired floor. Complementarity gives

$$
\langle w,Tw\rangle=-\langle f,w\rangle
\le\|f_-\|\|w\|,
\qquad
Q(\eta_w)\le\frac{\|f_-\|^2}{c_{\rm pos}}.
\tag{29}
$$

This recovers (24) while minimizing energy. To see the optimality directly, let \(y'=p'-f\) be any other feasible response. Since \(y'\perp h\),
\(\langle y',S^{-1}Tw\rangle=\langle y',w\rangle\).
Then positivity of \(p'\) and complementarity imply
\(\langle y'-Tw,S^{-1}Tw\rangle=\langle p',w\rangle\ge0\), which is the variational inequality for (25). Different minimizing \(w\) can differ by a multiple of \(h\), but they give the same seed and the same final numerator.

The equality case in the one-sign criterion does not require existence of a nonnegative obstacle multiplier. The direct signed lift in (15) already establishes its feasibility.

## Coherent source identity

The scalar budget in (16) is explicit for the shared-anchor clearing operation. Let the old positive-energy measure on \(\Omega_C\) have arbitrary finite measure on \(I\) and density \(\rho_X\,d\omega\) on \(X\). Let \(\sigma\) be the prescribed measure on \(I\), such as one scalar unit atom at the desired gap. Write

$$
w_D=\mathcal I_D(\sigma-\mu_{\rm old}|_I),
\qquad
r_{\rm raw}=\rho_X+(Rw_D)|_X,
\tag{30}
$$

where \(\mathcal I_D\) is the accepted ordinary-measure inverse. The coherent initializer using the complete minimum-energy anchor \(\mathscr C[\theta_*\,d\omega]\) has numerator

$$
r_0=r_{\rm raw}-t(w_D)\frac{\zeta}{\gamma}
\quad\hbox{on }X.
\tag{31}
$$

The direct anchor density is included through (10). Now impose \(\sigma\) on \(I\) and zero measure on \(X\) by the larger ordinary inverse:

$$
w_C=\mathcal I_C(\sigma-\mu_{\rm old}|_{\Omega_C}).
\tag{32}
$$

Ordinary block elimination, valid with the atoms retained in the interior measure, gives

$$
w_C=w_D+\mathcal L(-S^{-1}r_{\rm raw}),
\qquad
t(w_C)=t(w_D)-\langle h,r_{\rm raw}\rangle.
\tag{33}
$$

Since \(\langle h,\zeta\rangle=\gamma\), equations (31)–(33) prove

$$
\boxed{
\langle h,r_0\rangle=-t(w_C),
\qquad
\beta=-t(w_C)-\langle h,f_*\rangle.
}
\tag{34}
$$

Thus a one-sign obstruction is the threshold budget of the actual full-band inverse source. No Hilbert norm has been assigned to its prescribed atom.

## Exterior cost and missing estimate

The seed in (24) is supported in \(\Omega_C\). Outside \(\Omega_C\), its complete response is \(R\eta\), because there is no direct seed there. The accepted energy-to-exterior argument, [equation (21) of the shaped inverse note](shaped-inverse.md#complete-exterior-estimate), gives uniformly over the physical exterior and all integer spins

$$
|(R\eta)_J(E)|
\le \operatorname{poly}(C,E)e^{o(C)}\sqrt{Q(\eta)}.
\tag{35}
$$

For \(D=\kappa a\), \(C=\beta a\), the new perturbation consequently fits a canonical exterior reserve with a strict exponential margin if

$$
\limsup_{a\to\infty}\frac1a
\log\left(
\frac{\|(f_*-r_0)_+\|}{\sqrt{\alpha\chi}}
\right)
<4\pi\sqrt\beta.
\tag{36}
$$

This statement also requires the initial coherent field to have the corresponding reserve margin outside \(\Omega_C\); (36) controls the added annulus correction only. A floor with sufficient positive cell reserve is needed on the annulus before applying the accepted integral tail construction. Mere almost-everywhere nonnegativity is not a replacement for that reserve hypothesis.

The available general inverse bound proves \(\alpha>0\) at each finite charge but does not give a useful value in (36). No uniform lower bound for \(\chi\), or even sign mixing of the actual \(h\) for a useful pair \((\kappa,\beta)\), is proved here. If \(h\) has one sign, equation (34) gives the exact feasibility test, but its required threshold sign is likewise unevaluated.

The new conclusion is therefore finite-annulus feasibility with a concrete signed-response energy bound. The remaining large-charge task is to estimate the actual deficit, Schur constant, and inverse threshold mode together, or to exploit the least-energy problem (25) more sharply than the bound (24).
