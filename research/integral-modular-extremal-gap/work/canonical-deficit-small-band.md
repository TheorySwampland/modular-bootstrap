# Certified deficit at a small complete band

At $a=3$, $D=.45$, $C=1.08$, protected scalar multiplicity $M=1$, and floor fraction $\varepsilon=1/2$, the actual minimum-energy-anchor MWK initializer has a strictly positive scalar floor deficit throughout

$$
.549\le E\le.551.
$$

A 512-bit Arb certificate gives

$$
\boxed{
\frac12\rho_3^{(1)}(E,0)-r_3^*(E,0)>123000
\quad(.549\le E\le.551),
\qquad
\mathcal M_3^*>6.1\times10^6.
}
\tag{1}
$$

The same full-inverse calculation proves that the denominator-one canonical comparison has negative spin-one numerator at $E=1$ and at the physical interior point $E=1.001$. This second statement is about the comparison, not the full-MWK spinning output. The actual scalar numerator in (1) is positive; its deficit is relative to the prescribed half-canonical floor.

These are finite-charge results. They establish an actual nonzero deficit and invalidate pointwise sign assumptions for the canonical comparison at this charge. They do not prove or disprove the required asymptotic moment cap. No new gap bound follows.

The [entry](../ENTRY.md) was read in full. The [producer](canonical-deficit-small-band.py), [initial numerical record](canonical-deficit-small-band.initial.json), and [full-inverse interval record](canonical-deficit-small-band.certified.json) are retained. The operator, minimum anchor, and source conventions are those of [minimum energy anchor](minimum-energy-anchor.md), [canonical deficit polynomial](canonical-deficit-polynomial.md), and the accepted [canonical completion](../input/paper/appendices/A-canonical-completion.tex). The proof and implementation below are new and await separate review.

## Why the complete band is computable

For $2<a<10/3$, the shaped band $I=\Omega_{.15a}$ contains only the scalar spin row, because $|J|\le2D<1$. Thus at $a=3$,

$$
\mathcal H_I=L^2((0,D),dE/E),\qquad D=.45.
\tag{2}
$$

This is the whole input Hilbert space, rather than a scalar compression of a larger band. The continued constant $2\mathbf1_{JJ'\ne0}\mathcal Z_{J,J'}(1/2)$ vanishes identically whenever its input is in this band. Every remaining arithmetic coefficient is explicit:

$$
\mathcal Z_{0,0}(n+\tfrac12)
=\frac{\zeta(2n)}{\zeta(2n+1)},
\qquad
\mathcal Z_{j,0}(n+\tfrac12)
=\frac{\sigma_{-2n}(|j|)}{\zeta(2n+1)}
\quad(j\ne0,\ n\ge1).
\tag{3}
$$

All arithmetic denominators are retained through these identities. The scalar rank term is also retained. In particular,

$$
R_{0,0}(E,E')
=12\sqrt{EE'}+
\sum_{n\ge1}
\frac{(-1)^n(4\pi)^{2n}(EE')^n}{(2n)!}
\frac{\zeta(2n)}{\zeta(2n+1)}.
\tag{4}
$$

The annulus at $C=1.08$ has output rows $0,\pm1,\pm2$. The canonical comparison on all these rows uses only (3). The full-MWK scalar output also uses only Ramanujan coefficients. Its nonzero-spin direct MWK density would additionally contain continued vacuum coefficients $\mathcal Z_{j,\pm1}(1/2)$; those values are not supplied or silently omitted here.

## Exact scalar source

For $b=a-2>0$, set

$$
T_n(a,b)=(\sqrt a+\sqrt b)^{2n}+(\sqrt a-\sqrt b)^{2n}.
$$

The full scalar MWK numerator has the absolutely convergent expansion

$$
\boxed{
\rho_a^{\rm MWK}(E,0)
=\sum_{n\ge1}
\frac{(2\pi)^{2n}E^n}{(2n)!\,\zeta(2n+1)}
\left[
4^n(a^n+b^n)\zeta(2n)-2T_n(a,b)
\right].
}
\tag{5}
$$

Indeed, the two scalar vacuum seeds have Ramanujan numerator $\varphi(m)$, while each of the two spin-one null seeds has numerator $\mu(m)$. Their Dirichlet sums are respectively $\zeta(2n)/\zeta(2n+1)$ and $1/\zeta(2n+1)$. Expanding the two hyperbolic cosines and combining all four seeds gives (5). No square-root rank is attached to a censored vacuum seed.

The denominator-one canonical source is obtained by replacing the two zeta factors in (5) by one. Its linear coefficient vanishes. Every later canonical coefficient is positive, and the full-MWK coefficients are positive because their bracket is the canonical bracket plus $4^n(a^n+b^n)(\zeta(2n)-1)$.

At $a=3$, $b=1$, no algebraic root approximation is needed in the source coefficients:

$$
T_0=2,\quad T_1=8,\quad
T_n=8T_{n-1}-4T_{n-2}.
\tag{6}
$$

The computation retains degrees through $N=100$. Define

$$
\mathcal T_K(z)=
\frac{z^{2K+2}}{(2K+2)!}
\left(1-\frac{z^2}{(2K+3)(2K+4)}\right)^{-1},
\tag{7}
$$

when the displayed ratio is below one. It bounds the omitted even exponential series. On $0\le E\le D$, the canonical source tail is at most $\mathcal T_N(4\pi\sqrt{aD})(E/D)^2$, and the full-MWK tail is at most four times this bound. Positivity, the even-binomial identity, and $\zeta(2n)<2$ prove these inequalities. The same formulas with $D$ replaced by a larger scalar output energy bound its direct source tail there.

## A positive finite form controls the full inverse

Write $x=E/D$ and use the exact finite basis

$$
\phi_0(x)=x^{1/2},\qquad
\phi_n(x)=x^n\quad(1\le n\le K),\qquad K=32.
$$

Let $p_0=1/2$, $p_n=n$. Its Gram and integral vectors are

$$
G_{ij}=\frac1{p_i+p_j},\qquad q_i=\frac1{p_i}.
\tag{8}
$$

The truncated kernel is $R_K=\Phi\Lambda\Phi^*$, with

$$
\lambda_0=12D,\qquad
\lambda_n=
\frac{(-1)^n(4\pi D)^{2n}}{(2n)!}
\frac{\zeta(2n)}{\zeta(2n+1)}.
\tag{9}
$$

Arb interval arithmetic certifies all 33 pivots in an $LDL^{\mathsf T}$ factorization of

$$
(1-.03)G+G\Lambda G
\tag{10}
$$

to be strictly positive. Consequently $P_K=I+R_K\ge.03I$ on its exact range. On the orthogonal complement it is the identity.

There is an explicit full-operator comparison. With

$$
T=\mathcal T_K(4\pi D),\qquad A=\frac{2T}{D^2},
$$

formula (4) gives

$$
|R(E,E')-R_K(E,E')|\le AEE',
\qquad
\|R-R_K\|_{\rm HS}\le T.
\tag{11}
$$

The certificate encloses $T<8.454\times10^{-44}$. Thus

$$
\boxed{P_I\ge(.03-T)I>.0299I.}
\tag{12}
$$

This is the step absent from the initial numerical diagnostic. A small kernel tail is not used as an inverse-error bound without (12).

## Affine threshold and capacity error

Let

$$
u=P_I^{-1}\rho|_I,\qquad
h=P_I^{-1}R_I1,\qquad
u_c=-1+h,\qquad
f=P_I^{-1}R_{Ig}.
$$

The scalar constant $1$ is not a Hilbert vector, but $R_I1$ is a convergent Hilbert input. For the finite source $\rho_N$, write

$$
\begin{aligned}
u_K&=\rho_N-\Phi v,
&v&=(I+\Lambda G)^{-1}\Lambda\Phi^*\rho_N,\\
h_K&=\Phi z,
&z&=(I+\Lambda G)^{-1}\Lambda q,\\
f_K&=\Phi f_K^{\rm coef},
&f_K^{\rm coef}&=(I+\Lambda G)^{-1}\Lambda\mathbf1.
\end{aligned}
\tag{13}
$$

All finite solves are interval solves. No quadrature of these input moments or inverse Gram is used.

Put $e=D/\sqrt2=\|E\|_{\mathcal H_I}$, $\lambda=.03-T$, and

$$
L_h=D+e\|h_K\|,
\qquad L_f=D+e\|f_K\|.
$$

The residuals of the last two equations in (13) and (11) yield

$$
\begin{aligned}
\|h-h_K\|&\le A eL_h/\lambda=:\epsilon_h,\\
\|f-f_K\|&\le A eL_f/\lambda=:\epsilon_f,\\
\|u-u_K\|&\le
\bigl(T_{\rm src}/2+Ae^2\|u_K\|\bigr)/\lambda
=: \epsilon_u.
\end{aligned}
\tag{14}
$$

Here $T_{\rm src}$ is the appropriate uniform source tail from (7). Its $L^2(dE/E)$ norm and its ordinary $dE/E$ mass are both at most $T_{\rm src}/2$.

The exact capacity can be evaluated without an exterior arithmetic oracle. Use the admitted unit-origin Laguerre window $U_1=(1-4\pi E)e^{-2\pi E}$ and the identity from [threshold Schur representer](threshold-schur-representer.md). The scalar integrals combine at zero, giving

$$
\boxed{
\mathfrak c_D
=\int_0^D h(E)\frac{dE}{E}
-\gamma-\log(2\pi D)-2
-4\sum_{j\ge1}d(j)
\left[K_0(2\pi j)-4\pi jK_1(2\pi j)\right].
}
\tag{15}
$$

The minus sign before the nonzero-spin sum follows from $\mathfrak c_D=-t(U_1+\mathbf1_Iu_c)$. The coefficient four includes both signs of spin and $c_j=2d(j)$.

The sum is truncated after $j=48$. Using $d(j)\le2\sqrt j$, $K_0(2\pi j)\le e^{-2\pi j}/(2\sqrt j)$ and $K_1(2\pi j)\le e^{-2\pi j}/\sqrt{2j}$ gives the recorded tail below $7.366\times10^{-131}$. The $K_1$ estimate follows from its integral representation, $\cosh t\ge1+t^2/2$, and $\cosh t\le e^{t^2/2}$.

To control the non-Hilbert integral in (15), write $h-h_K=r-R(h-h_K)$, where $|r(E)|\le AEL_h$. Therefore its capacity error is at most

$$
ADL_h+\|R1\|\epsilon_h,
\qquad
\|R1\|\le\|R_K1\|+AeD.
\tag{16}
$$

The same identity evaluated at $g=(D,0)$ bounds the error in $\zeta_D(g)=-1+h(D)$ by $ADL_h+\|R_g\|\epsilon_h$. Also

$$
\tau=t(u\,d\omega)=\int_Iu_c\rho\,d\omega,
$$

so its error is at most

$$
\frac{T_{\rm src}}2(1+\|h_K\|+\epsilon_h)
+\epsilon_h\|\rho_N\|.
\tag{17}
$$

These bounds are used before dividing by the enclosed strictly positive capacity.

## Complete output and interval result

For either source, the scalar-band exterior formula is

$$
\begin{aligned}
r(x)&=\rho(x)-R_xu+M\bigl(R(x,g)-R_xf\bigr)+d\zeta_D(x),\\
\zeta_D(x)&=c_{J_x}+R_x1-R_xh,\\
d&=\frac{\tau-M\zeta_D(g)+s}{\mathfrak c_D},
\qquad
s=\begin{cases}0,&\text{canonical comparison},\\6,&\text{full MWK initializer}.
\end{cases}
\end{aligned}
\tag{18}
$$

The value $s=6$ restores the actual MWK scalar threshold $-6$. The producer keeps it in the full-MWK case.

For an output of shaped height $b_x$, the truncated row error has the bound

$$
|R_x(E')-R_{K,x}(E')|
\le A_xE',
\qquad
A_x=\frac4D\mathcal T_K(4\pi\sqrt{b_xD}).
\tag{19}
$$

Let $N_x$ bound the full row norm using the finite Gram and $A_xe$. The separate errors of $R_xu$, $\zeta_D(x)$ and the protected column are at most

$$
A_xe\|u_K\|+N_x\epsilon_u,
\qquad
A_xL_h+N_x\epsilon_h,
\qquad
A_xL_f+N_x\epsilon_f.
\tag{20}
$$

Equation (18), its interval coefficient $d$, and the direct source remainder then give the full output enclosure. This includes the amplified capacity error; it is not a finite-kernel output with an unchecked anchor coefficient.

The resulting values include:

| Quantity | Certified enclosure, rounded outward |
| --- | ---: |
| $\mathfrak c_D$ | $[1.28121048004033,1.28121048004034]\times10^{-7}$ |
| Canonical-comparison $\tau$ | $[-944.153289121,-944.153289120]$ |
| Full-MWK $\tau$ | $[-957.251176653,-957.251176652]$ |
| Canonical-comparison $r(1,1)$ | $[-1176855.026,-1176855.025]$ |
| Canonical-comparison $r(1.001,1)$ | $[-943456.225,-943456.224]$ |
| Full-MWK $r(.55,0)$ | $[2262027.340,2262027.341]$ |
| Full-MWK $\tfrac12\rho^{(1)}(.55,0)-r(.55,0)$ | $[131732.094,131732.095]$ |

For the whole scalar interval in (1), the finite deficit is a polynomial in $t=\sqrt{E/D}$, including its linear scalar-rank term. The program translates this polynomial to the midpoint of the $t$ interval and sums the absolute higher Taylor coefficients times the corresponding radius powers. It then adds the uniform version of (20) and both source tails. This retains cancellation among the derivatives before taking absolute values. The complete operator and source remainder on this interval is below $1.181\times10^{-29}$.

The recorded deficit interval is contained in $[123240,136760]$. Its certified lower endpoint, the minimum of $e^{4\pi\sqrt{C(C-E)}}$ on the interval, and its exact reference mass $\log(.551/.549)$ give

$$
\int_{.549}^{.551}
 e^{4\pi\sqrt{C(C-E)}}
 \left(\tfrac12\rho_3^{(1)}(E,0)-r_3^*(E,0)\right)_+
\frac{dE}{E}
>6.14\times10^6.
\tag{21}
$$

This proves the conservative statement (1). It is a lower witness for the actual all-spin moment; it is not an upper enclosure of that moment.

## Reproduction and implication

From the research unit directory, the finite certificate is reproduced by

```sh
uv run --with mpmath --with python-flint python work/canonical-deficit-small-band.py --certify --degree 32 --bits 512 --output work/canonical-deficit-small-band.certified.json
```

The executed certificate took about two seconds. The preliminary numerical mode took about six seconds and estimated the canonical comparison's all-spin weighted positive moment as $3.3340\times10^8$. Its sign-grid roots and positive-part quadrature are not certified, and that number is neither the actual full-MWK moment nor an asymptotic estimate. The interval proof does not rely on it.

The comparison's negative spinning output and the actual scalar floor defect are now evaluated facts for a complete inverse, rather than deductions from a conservative propagation envelope. The actual scalar threshold coefficient is negative at this charge; the positive explicit term in its representer decomposition cannot be substituted for the full coefficient here.

The proposed large-charge construction remains undecided. Extending this exact computation beyond $D=1/2$ introduces nonzero input spins and the continued row-constant matrix. The present result does not assign that matrix a value, omit it, or infer a charge-uniform trend from one small-band certificate. No larger-charge scan was performed.
