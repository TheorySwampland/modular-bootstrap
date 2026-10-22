# Bessel amplitude of the macroscopic determinant pole

At each nonreal macroscopic determinant pole, the exact paired residue has a uniform quadratic-phase expansion on the genuine scale $H=B-\tau\sqrt a$. The expansion is uniform for $0\le\delta\le c_0\log a$, keeps the possible zero of a branch prefactor, and has a nonzero explicit Bessel coefficient. The real determinant pole near $2B$ has a separate two-wave expansion; its sine factor is retained and may vanish.

These are expansions of the Bessel part of the exact residue. The Padé factors, the source integral, and the spin sum are not replaced by a limiting weight. The precise additional moment statement needed to integrate the expansion is given below.

The [entry](../ENTRY.md) was read in full. The exact branch system and determinant are those of [the shifted radial residual](shifted-radial-residual.md) and [window block transport](window-block-transport.md). The simple-pole residue formula is equation (12a) of [finite-shift pole reduction](finite-shift-pole-reduction.md). The fixed-order sector expansions and the unit-circle polynomial used here were already established in [the radial ratio calculation](radial-ratio-residue.md) and [the rational pole calculation](rational-pole.md). This new deduction awaits independent review.

## Exact branch normalization

Put

$$
B=\beta a,\quad\beta=.36,\quad\Lambda=4\pi B,
\qquad H=B-\tau\sqrt a,\quad L=4\pi H,
\qquad u_H(E)=\sqrt{1-E/H}.
\tag{1}
$$

In a nonreal macroscopic pole neighborhood choose the square root with positive real part. Write $u=u_H(E)$ in the following exact formulas, and retain the actual functions

$$
\begin{gathered}
d_{33}(L)=I_{33}(L)-I_{34}(L),\qquad
\alpha(L)=\frac{d_{33}(L)}{I_{32}(L)-I_{33}(L)},\\
A_L(u)=1+\alpha(L)u^{66},\qquad
B_L(u)=\alpha(L)u+u^{67}-\frac{66\alpha(L)}L u^{65}.
\end{gathered}
\tag{2}
$$

A convenient exact pair is

$$
\begin{aligned}
V_H^+(E)
&=\frac{u^{-34}}{d_{33}(L)}
\left[A_L(u)I_{34}(Lu)-B_L(u)I_{33}(Lu)\right],\\
V_H^-(E)
&=\frac{u^{-34}}{\pi d_{33}(L)}
\left[A_L(u)K_{34}(Lu)+B_L(u)K_{33}(Lu)\right].
\end{aligned}
\tag{3}
$$

The plus branch is the physical entire interior window. The minus branch solves the same balanced Bessel system. Dividing the second branch by $\pi$ merely fixes its normalization; the paired numerator divided by its Wronskian derivative is unchanged by this choice.

Let $\epsilon\in\{+1,-1\}$, set $\alpha_0=67/65$, and define

$$
\begin{aligned}
A_0(u)&=1+\alpha_0u^{66},\\
B_0(u)&=\alpha_0u+u^{67},\\
F_\epsilon(u)&=A_0(u)-\epsilon B_0(u).
\end{aligned}
\tag{4}
$$

Uniformly on every compact subset of $\Re u>0$, the exact branches have the expansion

$$
\boxed{
V_H^\epsilon(E)
=\frac{2L}{67}u^{-69/2}
e^{L(-1+\epsilon u)}
\left[F_\epsilon(u)+\frac{G_\epsilon(u)}L+O(L^{-2})\right].
}
\tag{5}
$$

This is an additive prefactor expansion and remains valid at a zero of $F_\epsilon$. All fixed derivatives in the normalized energy and scale parameters have the corresponding uniform expansion. An explicit first coefficient, useful for retaining such zeros, is

$$
\begin{aligned}
G_\epsilon(u)={}&\frac{4485}{8}F_\epsilon(u)
-33\alpha_0(u^{66}-\epsilon u)
+66\epsilon\alpha_0u^{65}\\
&-\epsilon\frac{4623}{8u}A_0(u)
+\frac{4355}{8u}B_0(u).
\end{aligned}
\tag{6}
$$

Indeed,

$$
\begin{aligned}
d_{33}(L)
&=\frac{e^L}{\sqrt{2\pi L}}\frac{67}{2L}
\left[1-\frac{4485}{8L}+O(L^{-2})\right],\\
\alpha(L)&=\alpha_0\left[1-\frac{33}{L}+O(L^{-2})\right],
\end{aligned}
\tag{7}
$$

and the first relative Bessel coefficients are $-(4n^2-1)/(8Lu)$ for $I_n$ and the opposite sign for $K_n$. Substitution into (3) gives (5)–(6).

## Macroscopic determinant location

Use $t_E=E/B-1$ only in this section. The limiting determinant is

$$
\mathcal P_0(t_E)=(t_E-1)H_0(t_E),\qquad
H_0(-u^2)=F_+(u)F_-(u).
\tag{8}
$$

The established unit-circle theorem says that $-F_+(u)$ has a triple root at $u=1$ and 64 other simple roots, all on $|u|=1$. Also $F_-(u)=F_+(-u)$. The two factors have no common root: a common root would require $A_0=B_0=0$, whereas $A_0=0$ is incompatible with $|u|=1$ and $\alpha_0>1$.

Consequently the nonreal macroscopic determinant limits are simple. For each one choose the unique representative

$$
u_*=e^{i\theta},\qquad\Re u_*>0,\qquad\Im u_*\ne0.
\tag{9}
$$

Exactly one of $F_+(u_*)$ and $F_-(u_*)$ vanishes. The actual determinant has one simple zero $\zeta_a$ near it, and

$$
u_a=\sqrt{1-\zeta_a/B}=u_*+O(a^{-1}),
\qquad
\zeta_a=\beta a(1-u_*^2)+O(1).
\tag{10}
$$

These statements follow from coefficientwise expansions of the fixed-degree determinant and the simple-root theorem. The remaining macroscopic limit is the simple real root $t_E=1$, treated separately below. The three origin limits are not covered by (9); their separate origin expansion is retained.

Thus every nonreal macroscopic pole is eventually simple. No surviving principal part is dropped by assuming this: it is a consequence of its simple limiting determinant root. The general principal-part formula below also records how to keep higher multiplicity if it is needed outside this regime.

## Quadratic phase on the genuine scale

For a fixed nonreal pole in (9), define

$$
h=\frac{u_*+u_*^{-1}}2=\cos\theta>0,
\qquad s_\epsilon=-1+\epsilon h,
\qquad
C(u_*)=-\frac{\pi(1-u_*^2)^2}{2\beta u_*^3}
=\frac{2\pi\sin^2\theta}{\beta u_*}.
\tag{11}
$$

The exact branch phase is

$$
\phi_\epsilon(H,E)
=-4\pi H+\epsilon4\pi\sqrt{H(H-E)}.
\tag{12}
$$

At $E=\zeta_a+\delta$, Taylor expansion around $(B,\zeta_a)$ gives

$$
\begin{aligned}
\phi_\epsilon(B-\tau\sqrt a,\zeta_a+\delta)
-\phi_\epsilon(B,\zeta_a)
={}&-4\pi s_\epsilon\tau\sqrt a
+\epsilon C(u_*)\tau^2
-\epsilon\frac{2\pi}{u_*}\delta\\
&+O_T\left(\frac{1+\delta}{\sqrt a}+\frac{\delta^2}{a}\right).
\end{aligned}
\tag{13}
$$

The estimate is uniform for $0\le\tau\le T$ and $0\le\delta\le c_0\log a$, for every fixed $T,c_0$. It also holds after any fixed number of $\tau$ derivatives. The relevant exact derivatives are

$$
\partial_H\phi_\epsilon
=4\pi\left[-1+\epsilon\frac{u+u^{-1}}2\right],\quad
\partial_E\phi_\epsilon=-\epsilon\frac{2\pi}u,\quad
\partial_H^2\phi_\epsilon
=-\epsilon\frac{\pi(1-u^2)^2}{Hu^3}.
\tag{14}
$$

The third scale derivative is $O(a^{-2})$ on a fixed pole neighborhood, the mixed derivative is $O(a^{-1})$, and the second energy derivative is $O(a^{-1})$. These give the stated remainder; replacing $u_a$ by $u_*$ contributes only another $O_T((1+\delta)/\sqrt a)$.

Conjugate poles have the same real linear slope and conjugate quadratic coefficients. Their imaginary parts are nonzero:

$$
\Im C(e^{i\theta})=-\frac{2\pi}{\beta}\sin^3\theta\ne0.
\tag{15}
$$

The actual canonical normalization multiplies a scale-$H$ column by $e^{4\pi H}$ instead of $e^{4\pi B}$. Relative to the latter, it contributes $e^{-4\pi\tau\sqrt a}$. Thus the normalized plus and minus linear exponents are respectively $-4\pi h\tau\sqrt a$ and $+4\pi h\tau\sqrt a$; their quadratic coefficients in (13) are unchanged.

## Vanishing branch prefactor

Let $\epsilon_*$ be the sign for which $F_{\epsilon_*}(u_*)=0$. The zero is simple, and

$$
u_H(\zeta_a+\delta)-u_*
=-\frac{1-u_*^2}{2\beta u_*}\frac{\tau}{\sqrt a}
+O_T\left(\frac{1+\delta}{a}\right).
\tag{16}
$$

Therefore the reduced prefactor of that branch begins with

$$
-\frac{1-u_*^2}{2\beta u_*}
F_{\epsilon_*}'(u_*)\frac{\tau}{\sqrt a}
+O_T\left(\frac{1+\delta}{a}\right).
\tag{17}
$$

The other branch has the nonzero leading prefactor $F_{-\epsilon_*}(u_*)$. Equation (17) is an additive statement and remains valid at $\tau=0$. For relative asymptotics below, take $\tau\in[\tau_0,T]$ with $\tau_0>0$.

The exact base amplitude at the determinant zero is also controlled; its leading prefactor is not allowed to disappear into an unspecified error. Write the exact reduced factors in (5) as $\mathcal A_\epsilon(u,L)$, so that

$$
V_B^\epsilon(E)
=\frac{2\Lambda}{67}u^{-69/2}e^{\Lambda(-1+\epsilon u)}
\mathcal A_\epsilon(u,\Lambda).
\tag{18}
$$

Let $\mathscr W=V_B^+\partial_\Lambda V_B^-
-V_B^-\partial_\Lambda V_B^+$, with energy held fixed in the parameter derivative. At its zero $\zeta_a$,

$$
\boxed{
\mathcal A_{\epsilon_*}(u_a,\Lambda)
=\frac{k_{\epsilon_*}(u_*)}{\Lambda}+O(\Lambda^{-2}),
\qquad
k_\epsilon(u)
=-\epsilon\frac{(1-u^2)F_\epsilon'(u)}{2(u^2+1)}\ne0.
}
\tag{19}
$$

To derive this, set $v(u)=(1-u^2)/(2u)$, so $\partial_\Lambda u=v(u)/\Lambda$ at fixed energy. After dividing the Wronskian by its common nonzero factor, its equation at the pole reads

$$
0=-2h\mathcal A_+\mathcal A_-
+\mathcal A_+\partial_\Lambda\mathcal A_-
-\mathcal A_-\partial_\Lambda\mathcal A_+.
\tag{20}
$$

Since $\partial_\Lambda\mathcal A_\epsilon
=v(u_*)F_\epsilon'(u_*)/\Lambda+O(\Lambda^{-2})$, solving (20) gives (19). Here $u_*^2+1\ne0$ and $u_*^2\ne1$, so the coefficient is nonzero. In particular, both exact base branches are nonzero at every nonreal macroscopic pole for sufficiently large $a$.

## Paired simple-pole residue

Set

$$
f=V_B^+(\zeta_a),\quad g=V_B^-(\zeta_a),\quad
\mathscr W'_E=\partial_E\mathscr W(\zeta_a),
\qquad
\mathcal J_a(H,\delta)
=\frac{gV_H^+(\zeta_a+\delta)-fV_H^-(\zeta_a+\delta)}{\mathscr W'_E}.
\tag{21}
$$

This quotient is invariant under every constant invertible change of the two branch solutions, provided the same change is made at the base and target scales. It therefore agrees with the paired quotient in the exact residue formula, regardless of the companion branch's constant normalization.

Equations (19)–(20), differentiated in energy, give the useful nonzero limit

$$
\frac{fg}{\mathscr W'_E}
=-\epsilon_*\frac{1-u_*^2}{16\pi h^2}+O(a^{-1}).
\tag{22}
$$

Indeed, after removing the same common factor as in (20), the leading energy derivative of the Wronskian is

$$
\frac{4\pi h}{\Lambda u_*}
F_{-\epsilon_*}(u_*)F_{\epsilon_*}'(u_*)+O(\Lambda^{-2}).
\tag{23}
$$

For the vanishing branch, the ratio of its target and base amplitudes is

$$
\frac{V_H^{\epsilon_*}(\zeta_a+\delta)}{V_B^{\epsilon_*}(\zeta_a)}
=e^{\phi_{\epsilon_*}(H,\zeta_a+\delta)-\phi_{\epsilon_*}(B,\zeta_a)}
\left[8\pi\epsilon_*h\tau\sqrt a+O_T(1+\delta)^2\right].
\tag{24}
$$

For the other branch the square bracket is $1+O_T((1+\delta)^2/\sqrt a)$. The minus target branch dominates the plus target branch uniformly for $\tau\in[\tau_0,T]$: their exponential ratio contains $e^{8\pi h\tau\sqrt a}$, which absorbs every polynomial prefactor and every power of $a$ introduced by $\delta\le c_0\log a$.

Combining (13), (21)–(24) proves

$$
\boxed{
\begin{aligned}
\mathcal J_a(B-\tau\sqrt a,\delta)
={}&D(u_*)a^{r/2}\tau^r
\exp\!\left[
4\pi(1+h)\tau\sqrt a-C(u_*)\tau^2
+\frac{2\pi}{u_*}\delta\right]\\
&\times\left[1+O_{\tau_0,T,c_0}\left(\frac{(1+\delta)^2}{\sqrt a}\right)\right],
\end{aligned}
}
\tag{25}
$$

where

$$
(r,D(u_*))=
\begin{cases}
\left(0,\dfrac{1-u_*^2}{16\pi h^2}\right),&F_+(u_*)=0,\\[6pt]
\left(1,\dfrac{1-u_*^2}{2h}\right),&F_-(u_*)=0.
\end{cases}
\tag{26}
$$

Both constants are nonzero. Thus the possible branch-prefactor zero survives as a factor $\tau$ and a known power of $a$ in the complete paired residue; it is not a missing nonvanishing hypothesis. The error in (25) is uniform through $\delta=c_0\log a$ and after any fixed number of $\tau$ derivatives.

For a simple pole off the shifted positive spectral support, its actual target-coordinate coefficient is exactly

$$
c_q(H,\delta)
=\frac{P_\delta(q)U_\delta(q)e_r(q)}{ad}
\mathcal J_a(H,\delta),
\qquad q=\frac{\zeta_a+\delta-ac}{ad}.
\tag{27}
$$

All factors outside $\mathcal J_a$ are independent of $H$. They remain the actual translated Padé and source factors. Equation (25) may therefore be inserted in (27) before integration, with the error measured against their absolute weighted integral.

## The real macroscopic pole

The determinant root with $\zeta_a/B=2+O(a^{-1})$ is simple, but $u_*=i$ lies on the boundary of the preceding one-wave sector. The plus modified-Bessel expansion cannot be used there as though it were a single dominant exponential.

Instead use the two outgoing Hankel solutions. Near the upper imaginary $u$ axis, the pure plus wave is obtained by the constant branch change $V^+\mapsto V^+-iV^-$ with the normalization in (3); the minus wave remains $V^-$. Their fixed-order large-argument expansions have phases $L(-1\pm u)$ and reduced leading factors $F_\pm(u)$ as above. The paired quotient (21) is unchanged by this basis change.

Both $F_+(i)$ and $F_-(i)$ are nonzero. In the outgoing basis the Wronskian equation has leading factor $-2hF_+F_-$, where $h(i)=0$ and $h'(i)=1$. Thus

$$
\frac{fg}{\mathscr W'_E}=i\beta a[1+O(a^{-1})].
\tag{28}
$$

The two target-to-base ratios have equal real linear slope, and

$$
C(i)=-\frac{2\pi i}{\beta},\qquad\frac{2\pi}{i}=-2\pi i.
\tag{29}
$$

Consequently the same paired quotient has the additive expansion

$$
\boxed{
\begin{aligned}
\mathcal J_a(B-\tau\sqrt a,\delta)
=i\beta a e^{4\pi\tau\sqrt a}
\bigg[&e^{-2\pi i\tau^2/\beta+2\pi i\delta}
-e^{2\pi i\tau^2/\beta-2\pi i\delta}\\
&+O_{T,c_0}\left(\frac{(1+\delta)^2}{\sqrt a}\right)\bigg].
\end{aligned}
}
\tag{30}
$$

This holds uniformly for bounded $\tau$ and $0\le\delta\le c_0\log a$. The leading bracket equals $2i\sin(2\pi\delta-2\pi\tau^2/\beta)$ and may vanish. Both waves must therefore remain as separate columns when using this expression in a finite-family evaluation argument.

If a real determinant pole coincides with an actual spectral node, the full rational model is interpreted through its original Laurent expansion. The off-support factorization (27) is used only where its hypotheses hold, or after a justified removable continuation. The Bessel quotient (30) itself does not divide by the physical branch value and remains valid in an outgoing basis.

## Multiplicity and absolute moment requirement

For a determinant zero of multiplicity $h$ in a regime where simplicity has not been established, write its local denominator as $(E-\zeta)^h w(E)$ with $w(\zeta)\ne0$. Every coefficient of its complete principal part is a finite linear combination of

$$
\left.\partial_E^k\left[
\frac{\text{exact numerator}(H,E,\delta)}{w(E)}\right]\right|_{E=\zeta},
\qquad 0\le k<h,
\tag{31}
$$

with the factorials and the conversion $E-\zeta=ad(\xi-q)$ retained. The differentiated versions of (5) and (13) apply to these terms in a fixed nonreal sector. They give exponential factors multiplied by finite polynomials in the scale parameter; derivatives can increase the first nonzero prefactor order. There is no step that discards a multiple pole or assumes that its leading coefficient is nonzero. In the nonreal and real macroscopic regimes classified in (8)–(10), simplicity already reduces this bookkeeping to (27) and (30).

The origin column has its separate full-spin noncancellation calculation in [the integrated origin column](integrated-origin-column.md). For a nonreal pole, define the exact $H$-independent complex measure in the physical shift variable by

$$
\begin{aligned}
d\mathfrak m_{u,a}(\delta)
={}&e^\Lambda\sum_{J\ne0}
\frac{P_{\delta_J}(q_J)U_{\delta_J}(q_J)e_{r_J}(q_J)}{ad}\\
&\quad\times
\left[\int
\frac{\Pi_B(E-\delta_J)}{P_{\delta_J}(E)}
\mathcal K_N(q_J,\xi(E))\,d\mu_{a,J}^{>}(E)\right]
\delta_{\delta_J}(d\delta),\\
q_J={}&\frac{\zeta_a+\delta_J-ac}{ad}.
\end{aligned}
\tag{31a}
$$

Here $\mathcal K_N$ is the exact Legendre residual kernel from the pole-reduction note, and $\mu_{a,J}^{>}$ is the complete retained MWK row, including its remainder. Thus the actual base-normalized integrated pole column is exactly $\int\mathcal J_a(H,\delta)\,d\mathfrak m_{u,a}(\delta)$. Its canonical normalization differs by the common factor $e^{4\pi H-\Lambda}$. No limit or positivity assumption occurs in (31a). Define

$$
L_{u,a}=\int e^{2\pi\delta/u}\,d\mathfrak m_{u,a}(\delta),
\qquad
T_{u,a}=\int (1+\delta)^2e^{2\pi\Re(u^{-1})\delta}
\,d|\mathfrak m_{u,a}|(\delta).
\tag{32}
$$

On $\delta\le c_0\log a$, (25) gives the integrated expansion with additive error bounded by its displayed common $a,\tau$ factor times $O(a^{-1/2}T_{u,a})$. Thus a nonzero normalized limiting amplitude requires, for a chosen normalization $A_{u,a}$,

$$
A_{u,a}^{-1}L_{u,a}\longrightarrow L_u\ne0,
\qquad
a^{-1/2}T_{u,a}/|A_{u,a}|\longrightarrow0,
\tag{33}
$$

as well as a negligible omitted shift tail in the same normalization. Bounded physical shifts need only the corresponding finite-interval moments. For the real pole, keep the two moments with factors $e^{\pm2\pi i\delta}$ separately. No positivity of a real origin weight implies the complex moment statements (33).

There is a useful full-physical-shift branch envelope for checking the tail requirement. Since $\delta\le a/64$ and $|u_*|=1$,

$$
|u_H(\zeta_a+\delta)|
\ge\sqrt{1-\frac1{64\beta}-o(1)},
\qquad
\frac{2\pi}{|u_H(\zeta_a+\delta)|}<6.43
\tag{34}
$$

for sufficiently large $a$, uniformly in bounded $\tau$. Integrating the energy derivative of the phase in (14) gives a branch envelope with the factor $e^{6.43\delta+O_T(\sqrt a)}$, times a fixed polynomial in $a$ and the base exponential normalization. The nonreal pole neighborhoods stay a fixed distance from the turning point throughout this physical shift range. The real pole uses its bounded oscillatory Hankel waves instead. The quadratic expansion (25), however, is asserted only on the logarithmic shift range; (34) is an upper envelope, not that expansion extended to macroscopic shifts.

The [translated Padé stability theorem](translated-pade-stability.md) establishes the needed type of absolute exponential-moment control for the real origin weights. A corresponding bound and noncancellation statement for a complex macroscopic weight, if required, remains an independent source-and-Padé calculation. The present Bessel calculation neither assumes such a statement nor changes the exact integrated column.
