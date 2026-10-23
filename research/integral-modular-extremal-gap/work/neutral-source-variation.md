# Scalable neutrality and compact-source variation

Date: 2026-10-23. Status: an explicit continuous compact source has exact row neutrality through degree $\lfloor a\rfloor$, exact scalar square-root neutrality, and total-variation rate below the proposed exterior cap. Its arithmetic denominator tail above the fixed cutoff $20$ has a strictly smaller rate than the canonical density at the inner shaped boundary. This source does not clear the interior and is not an initializer. Separate estimates show that fixed-degree neutrality can be imposed on an arbitrary compact source at polynomial cost using outer collars, whereas sufficiently high growing neutrality necessarily violates the variation cap.

The [entry](../ENTRY.md) was read in full. The problem here is the direct affine source formulation in [affine-neutral initialization](affine-neutral-seed.md), with the variation criterion of [neutral exterior control](neutral-seed-tail.md). No old inverse-energy transport or conditional deficit cap is used. New deductions await separate review.

## Normalization

Fix

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
D=\kappa a,\quad C=\beta a,
\qquad s=\frac4{25},\quad z=\frac7{20}.
\tag{1}
$$

The shaped band has row endpoint $\tau_j(b)=b+j^2/(4b)$ for $|j|<2b$. Write the complete polar source and positive-energy compact seed as

$$
v_a=\delta_{(-a,0)}-\delta_{(1-a,1)}-\delta_{(1-a,-1)}
+\delta_{(2-a,0)},
\qquad
\chi=M\delta_{(D,0)}+f\,d\omega,
\qquad \sigma=v_a+\chi.
\tag{2}
$$

The protected coefficient $M$ is retained throughout. The explicit construction below takes $M=1$, and a stated variation estimate also covers other choices. The regular kernel $H$ is the complete absolutely convergent cosine-minus-one series from the affine-neutral note. If the row masses of $\sigma$ and the scalar square-root moment of $\chi$ vanish, its exact completed continuous numerator is

$$
r=f+H\sigma.
\tag{3}
$$

All continued arithmetic terms and the added scalar rank then cancel in the complete source. The threshold cancels because the seed masses are $(-2,1,1)$ on rows $(0,1,-1)$.

## A linear-degree neutral donor

Let $U_n$ be the Chebyshev polynomial of the second kind, orthonormal for the probability measure

$$
d\eta(x)=\frac2\pi\sqrt{1-x^2}\,dx,
\qquad -1<x<1.
$$

Define

$$
\mathcal K_L(x,w)=\sum_{n=0}^LU_n(x)U_n(w).
\tag{4}
$$

For every polynomial $p$ of degree at most $L$ and every complex $w$,

$$
\int p(x)\mathcal K_L(x,w)\,d\eta(x)=p(w).
\tag{5}
$$

This is polynomial reproduction, first on the real interval by orthogonality and then at complex arguments by polynomial identity. If $\rho\ge1$ bounds the modulus of both roots of $\zeta+\zeta^{-1}=2w$, then

$$
|U_n(w)|\le(n+1)\rho^n,
\qquad
\sup_{|x|\le1}|\mathcal K_L(x,w)|
\le(L+1)^3\rho^L.
\tag{6}
$$

Indeed, $U_n(w)=\sum_{k=0}^n\zeta^{n-2k}$, and $|U_n(x)|\le n+1$ on the real interval. In particular, (6) also bounds the total variation of the density in (5).

### Scalar row

Put $u=\sqrt{E/a}$, $l=\sqrt s=2/5$, $h=\sqrt z$, and

$$
x(u)=\frac{2u-l-h}{h-l},\qquad
w_1=x(i),\quad w_2=x\bigl(i\sqrt{1-2/a}\bigr),
\quad w_D=x(\sqrt\kappa).
\tag{7}
$$

Push $\eta$ forward from $x$ to $E=a[(l+h+(h-l)x)/2]^2$, and denote the resulting probability measure on $[sa,za]$ by $\eta_{0,a}$. For any integer $N\ge1$, define the scalar continuous seed by

$$
f_0\,d\omega_0=
\left[-M\mathcal K_{2N}(x,w_D)
-\operatorname{Re}\mathcal K_{2N}(x,w_1)
-\operatorname{Re}\mathcal K_{2N}(x,w_2)\right]d\eta_{0,a}.
\tag{8}
$$

Equation (8) defines the scalar density by the displayed pushforward measure.

For $p(u)$ of degree at most $2N$, reproduction gives

$$
\int p(\sqrt{E/a})\,d\chi_0(E)
=-\operatorname{Re}p(i)
-\operatorname{Re}p\bigl(i\sqrt{1-2/a}\bigr).
\tag{9}
$$

For $p(u)=u^{2k}$, this is precisely the negative of the two scalar vacuum moments, after dividing by $a^k$. For $p(u)=u$, its right side vanishes. Consequently

$$
\int E^k\,d\sigma_0(E)=0\quad(0\le k\le N),
\qquad
\int\sqrt E\,d\chi_0(E)=0.
\tag{10}
$$

The imaginary interpolation arguments in (7) are an algebraic device for evaluating polynomials. No imaginary primary or modified vacuum is introduced. Taking real parts is essential: it makes the seed a real signed measure and gives the required zero odd-$u$ moments.

### Null spin row

For each row $J=1,-1$, push $\eta$ forward by $E=a(s+z+(z-s)x)/2$, obtaining $\eta_{1,a}$. Put

$$
w_{\rm null}=\frac{2(1/a-1)-s-z}{z-s},
\qquad
f_{\pm1}d\omega_{\pm1}
=\mathcal K_N(x,w_{\rm null})\,d\eta_{1,a}.
\tag{11}
$$

Then

$$
\int E^k\,d\chi_{\pm1}(E)=(1-a)^k
\quad(0\le k\le N),
\tag{12}
$$

which cancels the negative vacuum null atom on each of these two rows. All other seed rows are zero. Equations (10) and (12) prove complete row neutrality through degree $N$.

For sufficiently large $a$, all three donor intervals lie in $\Omega_C\setminus\Omega_D$: $z<\beta$ and $s>\kappa$, while $\tau_1(D)=\kappa a+O(a^{-1})$. The densities are ordinary continuous functions, supported away from every physical edge and vanishing at their donor endpoints. This follows from the factor $\sqrt{1-x^2}$ in $\eta$ and the smooth positive change of variable. In particular, the construction does not leave additional atoms besides the protected one.

### Variation rate

The simple strict bounds $h-l>19/100$ and $h+l<1$ give

$$
|w_1|,|w_2|<\frac{\sqrt5}{19/100}<12,
\qquad \rho(w_1),\rho(w_2)<25,
\tag{13}
$$

using $\rho(w)\le |w|+\sqrt{|w|^2+1}<2|w|+1$. Since $\sqrt\kappa>19/50$, one has $1<|w_D|<23/19<5/4$, hence $\rho(w_D)<2$. Also $|w_{\rm null}|<251/19$, so $\rho(w_{\rm null})<27$ for sufficiently large $a$.

Thus the complete positive-energy seed, including its atom, obeys

$$
\boxed{
\begin{aligned}
V:=\|\chi\|_{\rm TV}
\le{}&M+M(2N+1)^3\,4^N\\
&+2(2N+1)^3\,25^{2N}
+2(N+1)^3\,27^N.
\end{aligned}}
\tag{14}
$$

Take $N=\lfloor a\rfloor$ and $M=1$, or more generally $M=e^{o(a)}$. Then

$$
\boxed{
\limsup_{a\to\infty}\frac{\log V}{a}
\le2\log25=6.437751\ldots
<4\pi\sqrt\beta=7.539822\ldots.
}
\tag{15}
$$

The elementary upper bound in (15) is deliberately not optimized. Its significance is that a nonzero linear neutrality order and the scalar square-root condition are affordable simultaneously under the direct variation cap. Unlike the earlier positive-density transport, the objects reproduced here are the complete negative-energy vacuum quartet and the protected atom, and the claimed cost is the literal compact source variation. No inverse-energy estimate is inferred from it.

## Fixed arithmetic cutoff

Let a compact source satisfy the complete row moment conditions through $N$. On physical output $(e,j)$, the cosine product's Taylor coefficient at total order $n$ is polynomial in each fixed input row energy of degree at most $n$. Thus all coefficients through $N$ cancel in $\sigma$ before summing denominators.

For the positive-energy seed above, $E\le za$. The real cosine remainder through degree $2N$ is bounded by the next power divided by $(2N+2)!$, without a hyperbolic factor. For the four polar atoms, use the same power times the hyperbolic cosine. For an arithmetic cutoff $m_0\ge1$, summing $|S(j,J;m)|/m\le1$ and $\sum_{m>m_0}m^{-2N-2}\le[(2N+1)m_0^{2N+1}]^{-1}$ gives

$$
\boxed{
\begin{aligned}
|H_{m>m_0}\sigma(e,j)|
\le\frac{2}{(2N+2)!(2N+1)m_0^{2N+1}}
\bigg[&V(4\pi\sqrt{zae})^{2N+2}\\
&+4(4\pi\sqrt{ae})^{2N+2}
\cosh\!\left(\frac{4\pi\sqrt{ae}}{m_0+1}\right)\bigg].
\end{aligned}}
\tag{16}
$$

The inequality retains every polar null term, every input row, and every output spin. It uses the real physical bound on positive-energy inputs only where justified; replacing the first term by a hyperbolic bound would lose useful exponential room.

On $\Omega_C$, every output has $e\le2\beta a$. Put $A_+=4\pi\sqrt{2\beta z}$ and $A_v=4\pi\sqrt{2\beta}$. Stirling's formula, (15), $N=\lfloor a\rfloor$, and the fixed choice $m_0=20$ imply

$$
\limsup_{a\to\infty}\frac1a
\log\sup_{\Omega_C}|H_{m>20}\sigma|
\le\max\left\{
2\log25+2\left[1+\log\frac{A_+}{40}\right],
2\left[1+\log\frac{A_v}{40}\right]+\frac{A_v}{21}
\right\}.
\tag{17}
$$

Since $A_+<32/5$ and $A_v<11$, a convenient coarse bound is

$$
\boxed{
\limsup a^{-1}\log\sup_{\Omega_C}|H_{m>20}\sigma|
\le2+4\log2<4.773
<4\pi\sqrt\kappa.
}
\tag{18}
$$

For the second branch in (17), $A_v/40<1/3$ and $\log3>1$ already give an upper bound $11/21$, well below (18). The exact descriptive values of the two branches are $4.743715\ldots$ and $-0.136456\ldots$. The strict comparison in (18) does not rely on those decimals: $\pi>3.14$ and $\sqrt\kappa>.387$ give $4\pi\sqrt\kappa>4.8607$.

This supplies a scalable source for which a fixed number of arithmetic denominators suffices at a rate below the inner-boundary Cardy exponent. It does not bound the retained denominator-one through denominator-twenty field by that exponent, and does not make their signed sum positive.

## Why this donor does not clear the interior

The continuous density in (8) and (11) is supported strictly outside $\Omega_D$. Hence its interior output is $H(v_a+\chi)$ alone. This cannot vanish identically on even the scalar interval $(0,D)$.

For fixed $a>2$, the scalar induced field is entire in its output energy. Vanishing on that interval would force it to vanish everywhere. But as $e\to+\infty$, the complete vacuum field has leading term

$$
\rho_a^{(1)}(e,0)
=2\left[\cosh(2\pi\sqrt{ae})
-\cosh(2\pi\sqrt{(a-2)e})\right]^2,
\tag{19}
$$

of rate $e^{4\pi\sqrt{ae}}$. Its higher-denominator remainder has at most polynomial prefactors times $e^{2\pi\sqrt{ae}}$. The physical compact seed satisfies $|H\chi(e,0)|\le36\pi\sqrt e\int\sqrt E\,d|\chi|$, only polynomial growth in $e$. Thus the entire field is nonzero, a contradiction.

The explicit family therefore supplies exact affine constraints, controlled variation, and a controlled arithmetic tail, but fails exact interior clearance. Adding an interior correction can change its variation rate and its annulus sign. Those costs must be established separately; (15) is not a construction of an admissible spectrum.

## Fixed-degree projection on every row

There is a complementary uniform estimate for the original constraints of orders $0,1,2$. Restrict to the allowed sparse charge sequence

$$
2\beta a\in\mathbb Z.
\tag{20}
$$

For every active row $|j|<2C$, use the outer collar parameterized by

$$
b\in[C-1/4,C-1/32],\qquad
E=\tau_j(b),\qquad d\omega_j=\frac{db}{b}.
\tag{21}
$$

For large $a$, this collar is in $\Omega_C\setminus\Omega_D$. Since $|j|\le2C-1$, its distance from the row birth $b=|j|/2$ is at least $1/4$.

Choose three fixed separated nonnegative smooth bumps in the $b$ interval, normalized to probability measures for $db/b$. On nonzero rows match the three normalized moments $1,E/a,(E/a)^2$. The derivative

$$
\frac{d(E/a)}{db}
=\frac{1-j^2/(4b^2)}a\ge\frac{c}{a^2}
\tag{22}
$$

is uniform over these collars. The moment matrix determinant is the integral of the Vandermonde product of three independently sampled ordered energies. Their normalized gaps are bounded below by $c/a^2$, so the determinant is at least $c a^{-6}$. Its cofactors are bounded independently of $a$.

On the scalar row use four fixed separated bumps and moments $1,\sqrt{E/a},E/a,(E/a)^2$. With $u=\sqrt{E/a}$, their determinant is the integral of

$$
\det(1,u_i,u_i^2,u_i^4)_{i=1}^4
=\left(\prod_{i<j}(u_j-u_i)\right)\left(\sum_i u_i\right).
\tag{23}
$$

Now the $u$ gaps are bounded below by $c/a$, again giving determinant at least $c a^{-6}$. The bumps have densities at most $Ca$ relative to $d\omega$ because their $b$ widths are fixed and $b\asymp a$.

These elementary matrices yield the following actual projection. Given any ordinary compact seed $\chi$ of variation $V$ supported in $\Omega_C$, with its protected atom kept fixed, there is a continuous collar density $q$ such that $v_a+\chi+q\,d\omega$ has zero row moments through order two and $\int\sqrt E\,d(\chi+q\,d\omega)_0=0$, with

$$
\boxed{
\|q\,d\omega\|_{\rm TV}\le C_1a^6(V+1),
\qquad \|q\|_\infty\le C_2a^7(V+1).
}
\tag{24}
$$

The constants depend only on the fixed cutoffs and chosen bump templates. To see the stated dependence on $V$, divide each order-$k$ target by $a^k$, and the square-root target by $\sqrt a$. Their absolute sum over all rows is at most a fixed multiple of $V+1$. The inverse-matrix bounds above can therefore be summed over rows without multiplying by an exponential number of constraints. The four vacuum coefficients contribute only a fixed amount to these normalized targets.

### Canonical capacity and introduced response

On the complete collars (21), put $t_\pm=E\pm j$. Then

$$
t_\pm=\left(\sqrt b\pm\frac{j}{2\sqrt b}\right)^2,
\qquad
\min(t_+,t_-)\ge\frac1{16C},
\qquad \max(t_+,t_-)\le4C.
\tag{25}
$$

For $t$ in that interval, $X=2\pi\sqrt{at}$ is bounded below by a positive constant, while $X-2\pi\sqrt{(a-2)t}$ is between $c/a$ and a fixed constant. The integral formula for the difference of two hyperbolic cosines therefore gives

$$
D_a(t)\ge c a^{-1}e^{2\pi\sqrt{at}}.
$$

Also $2\pi\sqrt a(\sqrt{t_+}+\sqrt{t_-})=4\pi\sqrt{ab}=4\pi\sqrt\beta\,a-O(1)$. Thus the actual full-null denominator-one numerator satisfies the uniform collar floor

$$
\boxed{\rho_a^{(1)}(E,j)\ge c a^{-2}e^{4\pi\sqrt\beta\,a}.}
\tag{26}
$$

If $V$ has rate strictly below $4\pi\sqrt\beta$, both the direct projection density and its regular induced field are exponentially small relative to (26). The latter assertion follows from the complete physical kernel bound:

$$
|Hq(e,j)|\le36\pi\sqrt{2Ce}\,\|q\,d\omega\|_{\rm TV},
\qquad
\sup_{\Omega_C}|Hq|\le C_3a^7(V+1).
\tag{27}
$$

Thus fixed-degree affine neutrality does not by itself require a higher exponential variation rate and can use real canonical capacity on these outer collars. It does introduce the nonzero interior response $Hq$, because $q$ is supported outside the interior. Equation (27) can be much larger than the inner-annulus floor and does not preserve an existing exact empty band. Before neutrality is imposed, an $H$-only ansatz need not equal the full canonical completion; the continued terms cancel only after the complete affine conditions hold. No conclusion about an old physical density is drawn by silently dropping that distinction.

## Necessary variation scale

Two lower bounds delimit the remaining problem. First, any compact seed whose completed density is exactly zero on $\Omega_D$ must satisfy

$$
\boxed{\liminf_{a\to\infty}a^{-1}\log\|\chi\|_{\rm TV}
\ge4\pi\sqrt\kappa.}
\tag{28}
$$

The [direct lower bound](neutral-seed-tail.md) proves (28) by integrating the exact scalar interior equation over a fixed-width interval just below $D$, retaining the full vacuum remainder and the compact source's physical response. Its stronger finite-charge form is $V\ge c a^{-1}e^{4\pi\sqrt\kappa\,a}$. At the present inner cutoff the necessary rate is $4.866934411168335\ldots$. It applies to a complete empty-interior initializer, not to the donor in (8)--(11).

Second, suppose neutrality is imposed through a growing ordinary row degree $N$. On the scalar support $0\le E\le C$, the polynomial $P(E)=T_N(2E/C-1)$ has absolute value at most one. The two positive scalar vacuum terms have the same Chebyshev sign at their negative arguments. Exact scalar neutrality consequently gives

$$
\begin{aligned}
V\ge\left|\int P\,d\chi_0\right|
={}&\cosh\!\left(N\operatorname{arcosh}(1+2/\beta)\right)\\
&+\cosh\!\left(N\operatorname{arcosh}(1+2/\beta-4/(\beta a))\right).
\end{aligned}
\tag{29}
$$

The protected atom is included in $\chi_0$, so it has not been omitted or treated as a free moment. The null rows cannot cancel this rowwise scalar obligation. If $N/a\to\lambda$, (29) implies

$$
\liminf a^{-1}\log V\ge\lambda\operatorname{arcosh}(1+2/\beta).
\tag{30}
$$

At $\beta=.36$, a strict subcap family must therefore have

$$
\boxed{\lambda<\frac{4\pi\sqrt\beta}
{\operatorname{arcosh}(1+2/\beta)}
=2.936535\ldots.}
\tag{31}
$$

This is a universal obstruction for growing complete neutrality, not a bound on one polynomial ansatz. The explicit degree $N=\lfloor a\rfloor$ family lies within it. Neutrality beyond the permitted scale cannot be used to make arithmetic tails arbitrarily cheap while retaining the required compact-source variation.

## Remaining initializer

The explicit donor meets the affine conditions and variation cap and makes the high-denominator tail affordable with a fixed cutoff. It deliberately leaves the decisive retained-field problem unsolved. The polynomial-cost collar projection likewise solves finite neutrality while displaying the response it adds in the interior. Neither result supplies the simultaneous exact empty band and fixed positive annulus floor required by [neutral exterior control](neutral-seed-tail.md#integral-transfer-criterion).

The outstanding target is a source-specific interior correction and annulus sign argument whose additional variation stays below $4\pi\sqrt\beta$. The universal lower bound (28), explicit source upper bound (15), and degree obstruction (31) give concrete scales for that problem. No improved admissible sequence or new physical gap bound is asserted.
