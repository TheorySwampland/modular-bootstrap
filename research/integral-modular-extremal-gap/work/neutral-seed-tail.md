# Exterior control by the total variation of a neutral seed

For an affine-neutral compact seed, the full exterior cost can be bounded directly by its total variation. Continued arithmetic constants and the scalar rank term are absent from the complete source, so the ordinary physical cosine kernel has only polynomial growth on real output rows. This gives a different target from the previous full-inverse energy or positive-deficit moment.

At the proposed cutoffs \(D=.15a\), \(C=.36a\), an exact empty interior and a fixed positive annulus floor would give an actual integral spectrum if the compact seed's total variation has a strict exponential rate below

$$
T_{.36}=4\pi\sqrt{.36}=7.539822\ldots.
$$

The required large-charge family has not been proved. The [certified fixed-charge seed](affine-neutral-seed.md) establishes a genuine feasible annulus at \(a=4\), with corrected total variation below \(1.378\times10^9\). A single such value is not an asymptotic estimate.

The [entry](../ENTRY.md) was reread in full. The exact source normalization is that of [affine neutrality](affine-neutral-seed.md), the continuous residual correction is [neutral seed inversion](neutral-seed-inverse.md), and its general quantitative continuation is [neutral seed propagation](neutral-seed-propagation.md). The final integral transfer uses the actual short-cell schedule in [annulus floor integer transfer](annulus-floor-integer-transfer.md), with the cell-mass upper estimate verified below.

## Exact exterior field

Let \(a>2\), \(0<D<C\), and write

$$
\begin{aligned}
v_a&=\delta_{(-a,0)}-\delta_{(1-a,1)}
-\delta_{(1-a,-1)}+\delta_{(2-a,0)},\\
\chi&=M\delta_{(D,0)}+f\,d\omega,
\qquad M\in\mathbb Z_{>0},\qquad
\operatorname{supp}f\subset\Omega_C,\\
\sigma&=v_a+\chi.
\end{aligned}
\tag{1}
$$

Assume \(\chi\) is an ordinary finite signed measure on the physical cone and

$$
\int d\sigma_J=0\quad\text{for every spin }J,
\qquad
\int\sqrt E\,d\chi_0(E)=0.
\tag{2}
$$

The affine row masses of \(\chi\) are therefore \(-2\) on row zero, \(1\) on each row \(\pm1\), and zero on every other row. They give threshold coefficient \(t(\chi)=6\), cancelling the vacuum's \(-6\). Equation (2) also cancels every continued nonzero-spin coefficient and the added scalar rank. The complete continuous numerator is exactly

$$
r=f+H\sigma,
\qquad
H_{jJ}(E,E')=
2\sum_{m\ge1}\frac{S(j,J;m)}m
\left[
\cos\frac{2\pi\sqrt{(E+j)(E'+J)}}m
\cos\frac{2\pi\sqrt{(E-j)(E'-J)}}m-1
\right].
\tag{3}
$$

The field at the four polar inputs is defined by its entire cosine series. The unit vacuum and the protected atom remain literal direct terms. Extra moment conditions of orders one and two can improve finite arithmetic-tail certification, but the exterior estimate here needs only (2).

Set

$$
V=\|\chi\|_{\rm TV},\qquad
M_{1/2}=\int\sqrt E\,d|\chi|(E,J),\qquad
S_j(E)=\sqrt{E+j}+\sqrt{E-j},\qquad
A=2\pi\sqrt a S_j(E).
\tag{4}
$$

Since every physical point of \(\Omega_C\) has \(E\le2C\), one has \(M_{1/2}\le\sqrt{2C}\,V\).

## Polynomial physical response

For physical input and output, put
\[
u=2\pi\sqrt{(E+j)(E'+J)},\qquad
v=2\pi\sqrt{(E-j)(E'-J)}.
\]
These numbers are real, and Cauchy–Schwarz gives \(|u|+|v|\le z:=4\pi\sqrt{EE'}\). Also
\[
|\cos(u/m)\cos(v/m)-1|
\le\min\{2,z^2/(2m^2)\}.
\]
Using \(|S(j,J;m)|\le m\) and comparing the decreasing positive summand with its integral on \((0,\infty)\) gives

$$
|H_{jJ}(E,E')|
\le2\sum_{m\ge1}\min\{2,z^2/(2m^2)\}
\le4z\le36\pi\sqrt{EE'}.
\tag{5}
$$

The final constant is deliberately generous. Therefore, on every physical output row,

$$
|(H\chi)(E,j)|\le36\pi\sqrt E\,M_{1/2}.
\tag{6}
$$

This is an absolute all-denominator estimate of the physical compact source. No cancellation among its coefficients is needed after their total variation has been taken. The algebraic cancellation of the continued part must already have been imposed on the full source as in (2).

## Complete vacuum remainder

The denominator-one contribution of \(Hv_a\) is exactly

$$
\rho_a^{(1)}(E,j)
=2D_a(E+j)D_a(E-j),\qquad
D_a(t)=\cosh(2\pi\sqrt{at})
-\cosh(2\pi\sqrt{(a-2)t}).
\tag{7}
$$

In particular, both null factors survive. At each polar input, the sum of the absolute imaginary cosine phases is at most \(A\). The four vacuum atoms and the kernel's prefactor two imply

$$
\begin{aligned}
|(H_{m\ge2}v_a)(E,j)|
&\le8\sum_{m\ge2}\bigl[\cosh(A/m)-1\bigr]\\
&\le4\bigl(\zeta(2)-1\bigr)A^2\cosh(A/2).
\end{aligned}
\tag{8}
$$

Here \(\cosh t-1\le(t^2/2)\cosh t\) and \(m\ge2\) give the second line. This retains all arithmetic denominators and all spin rows, including the exponentially thin edge regions. It does not assert that their remainder is positive.

Outside \(\Omega_C\), the direct density \(f\) is zero. Combining (6)–(8) proves the exact finite-charge estimate

$$
\boxed{
|r(E,j)-\rho_a^{(1)}(E,j)|
\le36\pi\sqrt E\,M_{1/2}
+4\bigl(\zeta(2)-1\bigr)A^2\cosh(A/2).
}
\tag{9}
$$

The same bound applies to \(H\sigma-\rho_a^{(1)}\) inside the compact band; there the separate direct density \(f\) must still be retained.

## Uniform charge-scale envelope

Let \(C=\beta a\), with fixed \(\beta>0\), and suppose a family of exact seeds satisfies

$$
\limsup_{a\to\infty}\frac1a\log V_a=v<T_\beta,
\qquad T_\beta=4\pi\sqrt\beta.
\tag{10}
$$

The limit can be restricted to any unbounded set of charges. On \(\Omega_C^c\), the shaped condition gives

$$
A\ge T_\beta a,
\qquad E\le\frac{A^2}{8\pi^2a},
\qquad M_{1/2}\le\sqrt{2\beta a}\,V_a.
\tag{11}
$$

For any fixed \(\xi>0\), divide (9) by
\[
H_{a,j}^{\xi}(E)
=\xi(a+E+1)^{-10}e^A.
\]
All prefactors become fixed polynomials in \(a\) and \(A\). Their product with \(e^{-A}\) or \(e^{-A/2}\) is decreasing after a fixed polynomial degree, while the lower endpoint in (11) grows linearly with charge. Consequently

$$
\boxed{
\limsup_{a\to\infty}\frac1a
\log\sup_{\Omega_{\beta a}^c}
\frac{|r-\rho_a^{(1)}|}{H^\xi}
\le\max\{v-T_\beta,-T_\beta/2\}<0.
}
\tag{12}
$$

This is uniform over arbitrarily large output energy and every physical integer spin. No compact-output truncation or spinning edge exception is left. For any fixed charge and compact seed, (9) also implies that this ratio tends to zero as \(E\to\infty\), uniformly over \(|j|\le E\). The onset can depend on the actual seed and charge.

## Integral transfer criterion

For the specific proposed improvement, fix \(\kappa=.15\), \(\beta=.36\), and a fixed \(0<\vartheta<1\). Suppose that on an unbounded set of sufficiently large charges there are affine-neutral compact seeds as in (1)–(2) with

$$
\begin{aligned}
M&\in\mathbb Z_{>0},\qquad D=\kappa a,
\qquad \chi\text{ supported in }\Omega_{\beta a},\\
r&=0\quad\text{on }\Omega_D,\\
r&\ge\vartheta\rho_a^{(1)}
\quad\text{on }\Omega_{\beta a}\setminus\Omega_D,\\
\limsup a^{-1}\log\|\chi\|_{\rm TV}&<T_\beta.
\end{aligned}
\tag{13}
$$

The protected scalar atom is kept separately when stating the density equation \(r=0\). Assume the remaining seed is an ordinary density, as in the certified construction; the direct coefficient of that atom is the prescribed positive integer \(M\).

Equation (12) supplies the exterior error condition in annulus floor integer transfer, for every fixed sufficiently small \(\xi\), once the charge is large. Its cell-mass upper budget also follows from the present hypotheses, even if a pointwise upper bound on \(f\) is not separately specified. On the compact annulus, \(A\le T_\beta a\), and (6)–(8) bound the field by a polynomial times \(V_a+e^{T_\beta a}\). Its reference volume is polynomial in \(a\): the scalar annulus is bounded away from zero and every nonzero-spin edge is integrable. The direct measure contributes at most \(V_a\). Thus

$$
\|r\,d\omega\|_{{\rm TV},\,\Omega_{\beta a}\setminus\Omega_D}
\le e^{(T_\beta+o(1))a}.
\tag{14}
$$

This bounds the initial mass of every design cell in the compact annulus. Outside it, the pointwise canonical envelope from (12) gives the usual Cardy cell bound. The proof of the short-cell transfer uses this upper envelope only to bound each cell's total variation before multiplying it by the complete moment-repair error. Replacing that step by (14), with any fixed \(K_0>T_\beta\), gives the same estimate. Its fixed linear moment degree can absorb that finite exponential cost. The lower annulus floor, signed edge-cell moment positivity, protected shaped interior, and summable complete tail corrections are unchanged.

Therefore (13) implies actual positive discrete integral modular spectra on that unbounded charge set, with exact shifted gap \(.15a\). In particular,

$$
\boxed{\quad
\text{Hypotheses (13)}
\quad\Longrightarrow\quad
\gamma_{\mathbb Z}\ge\frac{1.15}{12}=\frac{23}{240}.
\quad}
\tag{15}
$$

This is a conditional construction criterion. It does not assert any part of the unproved large-charge family in (13).

## What the executed seed establishes

At \(a=4\), the literal affine-projected seed has \(V<1.377421\times10^9\). Its exact continuous correction has weighted norm less than \(11181\cdot.078564<900\). In the weighted space of the finite inverse, the total variation embedding has squared constant

$$
\int_{\Omega_C}w^{-1}d\Omega
=2\sqrt C+2\log(2C)+2\log C<6
\qquad(C=1.44).
\tag{16}
$$

The additional seed variation is therefore below \(900\sqrt6\), giving the conservative corrected bound \(V_*<1.378\times10^9\). The complete annihilation and annulus floor are already certified. Formula (9) now supplies an explicit full exterior error envelope for this same exact seed, including its otherwise implicit right-inverse correction.

That finite-charge envelope eventually becomes small relative to the canonical reference. It does not prove the finite exterior startup needed for integral completion at \(a=4\), and its polynomial prefactors must not be dropped when testing a finite cutoff. The numerical value \(a^{-1}\log V_*\) is also not a bound along an unbounded sequence. The current gap bracket therefore remains unchanged.

The general [neutral propagation bound](neutral-seed-propagation.md) controls the variation added by an exact residual correction. It gives an explicit additional cost of the form \(\sqrt{6C}\,\Lambda(D)\|r\|\), where \(\Lambda(D)\le e^{O(D)}\) at fixed \(C/D>1\). To use (13), that actual correction cost and the annulus error must be paid together with the candidate seed; a small sampled residual alone does not suffice.

The derivation here retains the complete vacuum, the entire arithmetic series, the ordinary compact source variation and all output spins. No numerical scan or independent audit was performed.

## Necessary variation rate

The total variation required to clear the interior has its own exponential lower bound. Fix $0<\kappa<\beta$ and suppose an affine-neutral seed supported in $\Omega_{\beta a}$ has exact zero continuous density throughout $\Omega_{\kappa a}$. Then for all sufficiently large charges, with a constant depending only on these two fixed ratios,

$$
\boxed{V_a\ge c_{\kappa,\beta}a^{-1}
e^{4\pi\sqrt\kappa\,a}.}
\tag{17}
$$

This conclusion needs no positivity outside the cleared band. It applies to the actual seed after its exact residual correction, rather than to an uncorrected collocation profile.

To prove it, use only the scalar interval $I_a=[\kappa a-1,\kappa a]$, with its upper endpoint excluded if needed to leave the protected atom separate. For sufficiently large $a$, both scalar null factors in (7) have a uniform positive relative size on this interval. More explicitly, if $\alpha=2\pi\sqrt{aE}$ and $b=2\pi\sqrt{(a-2)E}$, then

$$
D_a(E)=\tfrac12e^\alpha
(1-e^{-(\alpha-b)})(1-e^{-(\alpha+b)}),
\qquad
\alpha-b\ge2\pi\sqrt{E/a}\ge\pi\sqrt{2\kappa}.
\tag{18}
$$

Also $4\pi\sqrt{aE}\ge4\pi\sqrt\kappa\,a-4\pi/\sqrt\kappa$. Consequently, for some $c_\kappa>0$,

$$
\int_{I_a}\rho_a^{(1)}(E,0)\frac{dE}{E}
\ge\frac{c_\kappa}{a}e^{4\pi\sqrt\kappa\,a}.
\tag{19}
$$

By (8), the absolute integral of the remaining vacuum denominators on this same interval is $O_\kappa(ae^{2\pi\sqrt\kappa\,a})$, hence is at most half the right side of (19) eventually. Meanwhile, (6) and the compact support give

$$
\begin{aligned}
\int_{I_a}|H\chi(E,0)|\frac{dE}{E}
&\le36\pi\sqrt{2\beta a}\,V_a
\int_{\kappa a-1}^{\kappa a}\frac{dE}{\sqrt E}\\
&\le72\pi\sqrt{\beta/\kappa}\,V_a,
\end{aligned}
\tag{20}
$$

where $a\ge2/\kappa$ suffices for the last inequality. The absolute integral of the direct scalar source on $I_a$ is at most $V_a$. Integrating the exact equation $f+Hv_a+H\chi=0$ there now proves (17), with the fixed factor $1+72\pi\sqrt{\beta/\kappa}$ absorbed into its constant.

Thus every exact family meeting (13) must lie within the necessary and sufficient-budget window

$$
4\pi\sqrt\kappa
\le\liminf_{a\to\infty}a^{-1}\log V_a
\le\limsup_{a\to\infty}a^{-1}\log V_a
<4\pi\sqrt\beta.
\tag{21}
$$

At the proposed ratios, the endpoints are $4.866934411\ldots$ and $7.539822369\ldots$. The lower endpoint is a necessary source cost; it is not an attained rate or a new obstruction to the proposed gap. Finite-charge variation values cannot be compared with the asymptotic lower inequality without retaining its charge-dependent prefactor.

The subsequent [universal window obstruction](neutral-universal-variation.md) strengthens this necessary lower endpoint to $4\pi\sqrt{\kappa(1+\kappa)}$, independently of the chosen donor and without assuming annulus positivity. It applies to the final compact source after every cancellation. Consequently the strict exterior-cap criterion above requires $\beta>\kappa(1+\kappa)$; at $\kappa=.15$ the necessary source rate is $5.2192057\ldots$. The sufficient exterior estimate and the unproved construction premise remain unchanged.
