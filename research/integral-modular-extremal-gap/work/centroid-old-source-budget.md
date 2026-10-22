# Centroid old source budget

This note gives an exact nonlinear certificate against a proposed simultaneous repair of old and new crossing equations. The certificate uses the actual old first-$S$ source produced by centroid rounding and the actual thermal mass of the available donor nodes. If those donors cannot repair this one old coordinate, adding a growing mixed Laguerre block cannot make the update feasible.

The statement concerns centroid rounding of complete unit-mass cells and a specified donor pool with bounded energy movements. It is not an obstruction to all quantization schemes or to integral modular spectra.

## Old coordinate and actual source

Set

$$
\beta=2\pi,\qquad q_0=\frac1{2\beta}=\frac1{4\pi},\qquad
f(E)=(E-q_0)e^{-\beta E}.
\tag{1}
$$

This is the nonvacuum kernel of the first imaginary-axis $S$ derivative constraint in reduced energy $E=\Delta-a$. It is independent of spin. Its required value is fixed by the vacuum, so every successful update must restore this coordinate along with all other old and new equations.

Let $\nu_i$ be a complete quantile cell of mass one, supported on an allowed energy interval $[\ell_i,u_i]$ in a fixed spin row. Define its actual centroid and variance by

$$
m_i=\int E\,d\nu_i(E),\qquad
\sigma_i^2=\int(E-m_i)^2\,d\nu_i(E).
$$

Replace $\nu_i$ by the single integer atom $\delta_{m_i}$. This preserves the cell's total mass and keeps its energy inside its support interval. Its contribution to the old residual is

$$
f(m_i)-\int f(E)\,d\nu_i(E)=-J_i,
\qquad
J_i:=\int f(E)\,d\nu_i(E)-f(m_i).
\tag{2}
$$

Let $b_{\mathrm{known}}$ denote the signed contribution of all other known effects to this same residual, including any residual already present before these cell replacements. With the convention that a residual is the current spectral sum minus its required value, the full old source before donor motion is

$$
b_0=b_{\mathrm{known}}-\sum_iJ_i.
\tag{3}
$$

Thus the required increase in this coordinate is $-b_0=\sum_iJ_i-b_{\mathrm{known}}$. The known offset is retained throughout; the cell contribution is not treated as the whole source unless that offset is actually zero.

## Measured Jensen loss

Direct differentiation gives

$$
f'(E)=(3/2-\beta E)e^{-\beta E},
$$

$$
f''(E)=\beta(\beta E-5/2)e^{-\beta E},\qquad
f'''(E)=\beta^2(7/2-\beta E)e^{-\beta E}.
\tag{4}
$$

Taylor's formula with integral remainder gives the exact cell identity

$$
J_i=\int(E-m_i)^2
\left[\int_0^1(1-t)
f''\bigl(m_i+t(E-m_i)\bigr)\,dt\right]d\nu_i(E).
\tag{5}
$$

The first-order term vanishes because $m_i$ is the centroid. Consequently

$$
J_i\ge\frac12\left(\inf_{E\in[\ell_i,u_i]}f''(E)\right)\sigma_i^2.
\tag{6}
$$

In particular, if $\ell_i\ge7/(2\beta)$, then $f''$ is positive and decreasing throughout the cell, and

$$
\boxed{
J_i\ge\frac\beta2(\beta u_i-5/2)e^{-\beta u_i}\sigma_i^2\ge0.
}
\tag{7}
$$

These losses add with the same sign across spin rows because (1) has no spin-parity factor. The quantities $\sigma_i^2$ are the variances of the actual cells. No lower bound on them is assumed; a zero-variance cell produces no Jensen loss.

Define the measured variance lower budget

$$
\mathcal J_{\mathrm{var}}
=\frac\beta2\sum_i(\beta u_i-5/2)e^{-\beta u_i}\sigma_i^2,
\tag{8}
$$

under the stated endpoint hypothesis. Then $-b_0\ge\mathcal J_{\mathrm{var}}-b_{\mathrm{known}}$.

## Exact donor capacity

Let the available donors have actual initial energies $E_j\ge R$ and fixed positive integer multiplicities $d_j$. Allow each donor, or any split group of its identical copies, to move by at most $h$ in energy. Assume

$$
R-h>\frac3{2\beta}.
\tag{9}
$$

The function $f$ is decreasing throughout every permitted movement interval. Even if all support restrictions on the proposed final nodes are relaxed, the maximum possible increase is therefore bounded by

$$
\mathcal C_{\mathrm{exact}}
=\sum_jd_j\bigl[f(E_j-h)-f(E_j)\bigr].
\tag{10}
$$

Additional gap or spin restrictions can only reduce this capacity. This is a nonlinear finite-movement bound; it does not linearize the donor map or assume a Jacobian estimate.

For $0<s<\beta$, let the actual donor thermal mass be

$$
T_s=\sum_jd_je^{-sE_j}.
\tag{11}
$$

Using

$$
f(E-h)-f(E)
=e^{-\beta E}\left[(E-q_0)(e^{\beta h}-1)-he^{\beta h}\right]
\le(e^{\beta h}-1)Ee^{-\beta E},
$$

and assuming additionally $R\ge1/(\beta-s)$, gives

$$
\boxed{
\mathcal C_{\mathrm{exact}}
\le\mathcal C_s:=(e^{\beta h}-1)R T_s e^{-(\beta-s)R}.
}
\tag{12}
$$

Indeed, $E e^{-(\beta-s)E}$ is decreasing for $E\ge R$. An explicitly known individual movement limit $h_j$ can instead be used directly in (10).

## Nonlinear infeasibility certificate

If the actual required increase satisfies

$$
\boxed{-b_0>\mathcal C_{\mathrm{exact}},}
\tag{13}
$$

then the proposed donor pool cannot repair the old first-$S$ coordinate. Hence it cannot simultaneously repair the old and growing new block.

A sufficient certificate using only the measured variance budget, known offset, and actual thermal mass is

$$
\boxed{
\mathcal J_{\mathrm{var}}-b_{\mathrm{known}}>
(e^{\beta h}-1)R T_s e^{-(\beta-s)R}.
}
\tag{14}
$$

If only $|b_{\mathrm{known}}|\le K$ is known, replacing the left side by $\mathcal J_{\mathrm{var}}-K$ remains sufficient. The exact source in (13) may give a stronger certificate than its variance lower bound.

The assertion is one-sided: failure of (13) or (14) does not prove that a repair exists. It only says that this old-coordinate capacity test has not excluded it.

## Prefix and donor separation

Suppose the centroid cells form a prefix with

$$
\ell_i\ge L_0>\frac7{2\beta},\qquad
u_i\le\rho R,\qquad 0<\rho<1.
$$

Set

$$
V_R=\sum_i\sigma_i^2,\qquad
c_0=\frac\beta2(\beta L_0-5/2)>0.
$$

Then

$$
\mathcal J_{\mathrm{var}}\ge c_0e^{-\beta\rho R}V_R.
\tag{15}
$$

Thus an actionable sufficient condition for failure of a repair using only the distant donors is

$$
V_R>
\frac{e^{\beta\rho R}}{c_0}
\left[(e^{\beta h}-1)R T_s e^{-(\beta-s)R}
+b_{\mathrm{known}}\right].
\tag{16}
$$

This is a threshold on measured cell variance, not a claimed universal variance floor. The ratio $\rho=1/40$ gives the proposed prefix-to-donor separation without changing the exact criterion.

## Optional canonical reserve bound

The previous statements use the actual donor mass $T_s$ and require no canonical reserve model. The following specialization is justified only when the donor pool is known to obey the displayed thermal cap, for example because it is a submeasure of an exact modular positive spectrum with reduced gap $E\ge B>0$.

With $a=(c-1)/12$, exact thermal crossing gives

$$
T_s\le
\frac{\beta/s}{1-r_s}\exp\left(\frac{\beta^2a}{s}\right),\qquad
r_s=\frac\beta s
\exp\left[-B\left(\frac{\beta^2}{s}-s\right)\right],
\tag{17}
$$

whenever $0<s<\beta$ and $r_s<1$. A current reserve obtained by rounding or bounded transport does not automatically obey (17). Such a reserve needs its actual value in (11), or a separately proved reserve bound. The canonical cap must not be substituted merely because it holds for the intended modular target.

For $R>a$, choose $s_R=\beta\sqrt{a/R}$, provided the earlier conditions hold. Equations (12) and (17) give

$$
\mathcal C_{s_R}\le
\frac{(e^{\beta h}-1)R\sqrt{R/a}}{1-r_{s_R}}
\exp[-\beta R+2\beta\sqrt{aR}].
\tag{18}
$$

When $b_{\mathrm{known}}=0$, equations (15) and (18) therefore exclude the update if

$$
\boxed{
V_R>
\frac{(e^{\beta h}-1)R\sqrt{R/a}}
{c_0(1-r_{s_R})}
\exp[-\beta(1-\rho)R+2\beta\sqrt{aR}].
}
\tag{19}
$$

A nonzero known offset must still be included as in (16).

### Fixed charge tail

For fixed $a>0$, fixed $B>0$, $R\to\infty$, and $h=O(\sqrt R)$, one has $r_{s_R}\to0$. The donor capacity in (18) has exponent

$$
-\beta R+O(\sqrt R),
$$

while the variance threshold in (19) has exponent

$$
-\beta(1-\rho)R+O(\sqrt R).
\tag{20}
$$

For $\rho=1/40$, the latter is $-(39/40)\beta R+O(\sqrt R)$. Whether the actual $V_R$ exceeds this threshold remains a question about the actual input cells.

### Charge proportional to donor energy

When $a$ is comparable to $R$, the square-root term in (18) is order $R$ and cannot be absorbed into $O(\sqrt R)$. If $a/R\to\theta$, $h=o(R)$, and the prefactors are subexponential, the donor-capacity exponent is

$$
\beta R(-1+2\sqrt\theta),
$$

which is negative only for $\theta<1/4$. The variance-threshold exponent is

$$
\beta R[-(1-\rho)+2\sqrt\theta],
\tag{21}
$$

which is negative only for

$$
\theta<\frac{(1-\rho)^2}{4}.
$$

For $\rho=1/40$, this boundary is $1521/6400$. At or beyond these regimes the exact measured-source and capacity formulas must be compared directly; there is no universal claim that distant donors are insufficient when $R$ is comparable to $a$.

## Scope

The Jensen sign depends on choosing each replacement at its centroid. Median, half-integer-CDF, and other quantile choices need not have the same sign. Correlated choices of prefix nodes can deliberately cancel the old first-$S$ source before any distant donor correction is attempted. Existing treatments of first-row-preserving replacement and the transfer of thermal bias are [thermal-mean-rounding.md](thermal-mean-rounding.md) and [thermal-pair-obstruction.md](thermal-pair-obstruction.md); those remedies are not redeveloped here.

The certificate therefore rules out a specified centroid-prefix update when its measured old source exceeds the specified donor capacity. It does not rule out correlated prefix construction, a different reserve, longer movements, or integral modular spectra. Its force is that one actual old coordinate can exclude a simultaneous growing-block repair without invoking the smallest eigenvalue of the new block or a generic worst-case source estimate.
