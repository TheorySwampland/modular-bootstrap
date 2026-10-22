# Actual Padé root moments and the complete window through 3.3a

Two actual Padé root moments give a stronger complex denominator bound than root support alone. Applied to the current shifted source, they prove, for all sufficiently large charge,

$$
\boxed{\|P_B^{-1/2}b_{a;\le3.3a}\|\le e^{7.522a}.}
\tag{1}
$$

The same estimate holds for the added complete shell $3.25a<|r|\le3.3a$. Every Eisenstein and cusp column is retained. The exponent is below $4\pi\sqrt{.36}=7.5398223686\ldots$ by more than $.0178$.

The [entry](../ENTRY.md) was read in full. The source is exactly the fixed current member in [the tilted spectral shell](tilted-spectral-shell.md). The new input is a distributional constraint on its actual positive Padé roots. The proof uses the discrete Markov comparison and uniform actual sampling theorem from [Padé root potential](pade-root-potential.md) and [resolvent sampling](resolvent-sampling.md). The contour representation, physical spin entropy, and complete positive-form normalization are those already established in [the adaptive angle theorem](adaptive-spectral-angle.md). This deduction awaits independent review; it does not control the unbounded remaining frequency range.

## Actual root moment

Keep $\beta=.36$, $\kappa=.15$, $s=.23$, $z=.28$, $c=.255$, $d=.025$. Let $r_{i,J}$ be the normalized energy roots of the actual degree-$m$ Padé denominator on row $J$, and put

$$
b=\beta+\frac{j^2}{4\beta},\qquad j=|J|/a,
\qquad y_{i,J}=\frac1{r_{i,J}-\kappa}.
\tag{2}
$$

The exact root comparison brackets this denominator between the positive reference problems with weights $d\mu/(p-1)^{2m+1}$ and $d\mu/(p+1)^{2m+1}$. The reciprocal transformation removes the growing weight in each reference. The strong rational sampling theorem applies to both denominators, whose roots are at or below $1$. Its constants are uniform for $b$ in the compact shifted range.

The same monic-norm and Joukowski argument as in the existing upper-reference proof therefore gives the arcsine law in the normalized reciprocal coordinate for both references. Their normalized energy quantiles are

$$
r_-(t)=z+\frac{b-z}{t},\qquad
r_+(t)=s+\frac{b-s}{t},\qquad
d\omega(t)=\frac{dt}{\pi\sqrt{t(1-t)}}.
\tag{3}
$$

The finite-charge roots obey $r_{-,i}\le r_{i,J}\le r_{+,i}$. Since the functions $(r-\kappa)^{-1}$ and $(r-\kappa)^{-2}$ decrease, the actual denominator consequently satisfies, uniformly in the used rows,

$$
L(b)-o(1)\le\frac1m\sum_i y_{i,J}\le U(b)+o(1),
\qquad
\frac1m\sum_i y_{i,J}^2\le V(b)+o(1),
\tag{4}
$$

where

$$
\begin{aligned}
L(b)&=\frac{1-\sqrt{(b-s)/(b-\kappa)}}{s-\kappa},\\
U(b)&=\frac{1-\sqrt{(b-z)/(b-\kappa)}}{z-\kappa},\\
V(b)&=\frac{1-\sqrt{(b-z)/(b-\kappa)}\,
\frac{2(b-z)+3(z-\kappa)}{2(b-\kappa)}}{(z-\kappa)^2}.
\end{aligned}
\tag{5}
$$

These are elementary arcsine integrals of $t/(A+Bt)$ and its square. They are statements about the actual roots, obtained through the discrete sampling theorem, not by replacing the spectral measure with a continuous one. Uniformity follows from the same compact-shift argument as in the shifted box theorem.

At $b=\beta$, abbreviate

$$
L=2.665052594131\ldots,\quad
U=2.944512308858\ldots,\quad
V=11.345819961030\ldots .
\tag{6}
$$

For complex normalized energy parameter $t$, set $w=t+\kappa$. Jensen's inequality gives the exact identity and upper bound

$$
\frac1m\log\left|\frac{Q_J(-t)}{Q_J(\kappa)}\right|
=\frac1{2m}\sum_i\log|1+wy_{i,J}|^2
\le\frac12\log\left[1+2\operatorname{Re}w\,\overline y
+|w|^2\overline{y^2}\right].
\tag{7}
$$

When $\operatorname{Re}w<0$, insert the lower mean in (4); when it is nonnegative, insert the upper mean. The second moment always uses its upper bound. This preserves a genuine actual-root constraint in the complex numerator estimate.

## Uniform physical-spin reduction

Choose $\chi=4/5$, $s_\chi=3/5$, $\theta=\arccos(-4/5)$, and use the hyperbolic contour

$$
t=-\chi v+i s_\chi\sqrt{v^2-j^2},\qquad v\ge j.
\tag{8}
$$

Define the scalar reference quadratic

$$
S(v)=1+2(\kappa-\chi v)M(v)
+(\kappa^2-2\kappa\chi v+v^2)V,
\quad
M(v)=\begin{cases}U,&v\le3/16,\\L,&v\ge3/16.\end{cases}
\tag{9}
$$

The two pieces agree at $3/16=\kappa/\chi$. All their coefficients are explicit radicals from (5).

The spin shift can be absorbed using the actual source entropy. The functions $U(b),V(b)$ decrease, while

$$
|L'(b)|=\frac1{2\sqrt{b-s}(b-\kappa)^{3/2}}<15.
\tag{10}
$$

For negative $\operatorname{Re}w$, replacing $L(b)$ by $L(\beta)$ therefore adds at most $(50/3)vj^2$ inside the quadratic in (7). For nonnegative $\operatorname{Re}w$, the scalar quadratic already bounds it above. Direct quadratic algebra gives

$$
\sup_{v\ge3/16}\frac v{S(v)}<.4.
\tag{11}
$$

Thus the extra Padé potential, multiplied by $m/a\to\lambda=.227$, is less than $.76j^2$. The $o(1)$ in (4) remains uniform after taking the logarithm: $S(v)$ is bounded below by a positive constant times $1+v^2$.

The other spin effects are controlled by the preceding contour geometry. In the notation of the adaptive-angle note,

$$
T_j(v)\ge T_0(v),\qquad
\nu\log\frac{C_0(v)}{C_j(v)}<2.672j^2.
\tag{12}
$$

The remaining turning factors have degree $K/a\to k_0=.0001$. Their root-location ratio is at most the scalar ratio times $e^{2j^2}$, so their additional rate is at most $.0002j^2$. These three losses total less than $4j^2$, while the actual source obeys $\Phi_j(x)\le\Phi_0(x)-21j^2$. Consequently the scalar envelope below is a valid uniform upper bound for every used row.

For the complex Legendre estimate,

$$
|p|^2\ge\frac{s_\chi^2(c^2-\kappa^2)}{d^2}=24.4944,
\qquad
\operatorname{Re}\operatorname{arcosh}p
\ge\log(2C_j/d)-.0105.
\tag{13}
$$

For a rational verification of the last error, use $|p|^{-2}<.041$ and $\sqrt{1-|p|^{-2}}>.979$. The logarithmic error is then at most $41/3917<.0105$.

## Analytic contour enclosure

Write

$$
\begin{gathered}
R(v)=\sqrt{v^2-2\beta\chi v+\beta^2},\qquad
C(v)=\sqrt{v^2-2c\chi v+c^2},\\
T(v)=\sqrt{\frac\beta2[R(v)+\beta-\chi v]},\qquad
G(v)=\frac{\sqrt{S(v)}}{C(v)}.
\end{gathered}
\tag{14}
$$

The root moments replace the old growing Padé factor by $\lambda\log G(v)$. Retain the turning factor separately, using its exact scalar ratio maximum $M_R=\sup R/C=1.5798699995\ldots<1.58$. With $\mu=\lambda+k_0=.2271$ and $\nu=.2272$, the whole-source phase is at most

$$
\mathcal B+\lambda\log G(v)
-4\pi[T(v)-\beta s_\chi],
\tag{15}
$$

where

$$
\begin{aligned}
\mathcal B={}&B_0+4\pi\beta(1-s_\chi)
+k_0\log\frac{M_R}{\beta-\kappa}
-\nu\log(2/d)\\
&+(\mu-\nu)\log(c s_\chi)+.0105\nu\\
={}&5.095201308971\ldots<5.09521.
\end{aligned}
\tag{16}
$$

All finite factors, actual zero perturbations, source integration and integer multiplicity have the same uniform polynomial prefactors as in the preceding signed contour theorem. Equation (15) changes only the Padé estimate.

The needed rational-function bounds are

$$
G(v)<7\quad(v\ge0),\qquad
\sup_{v\ge3/8}G(v)<4.424,\qquad
\sup_{v\ge9/20}G(v)<3.795.
\tag{17}
$$

They require only quadratic algebra. For a quadratic numerator $av^2+bv+c_0$ over $v^2+dv+e$, the derivative numerator is

$$
(ad-b)v^2+2(ae-c_0)v+(be-c_0d).
\tag{18}
$$

Apply (18) to the two pieces of $G^2$. On the second piece its only stationary point beyond $3/16$ is a minimum; its limiting value is $V$. Thus the tail maxima in (17) occur at the displayed left endpoints or infinity. The actual endpoint values are $4.4233415806\ldots$ and $3.7941347361\ldots$, both above $\sqrt V$. The global bound $G<7$ follows also by checking positivity of the two quadratics $49C(v)^2-S(v)$.

The product action decreases up to $v=2\beta\chi=.576$. Split the contour into

$$
[0,3/8],\qquad[3/8,9/20],\qquad[9/20,\infty).
\tag{19}
$$

Use respectively the global ratio bound, the first tail bound, and the second tail bound from (17). On the first two intervals retain the product penalty at the right endpoint. The constants in (16)–(17) give strict phase enclosures, respectively,

$$
5.36606,\qquad
5.37681,\qquad
5.39796.
\tag{20}
$$

Here the elementary product penalties are

$$
4\pi[T(3/8)-\beta s_\chi]>.170878,
\quad
4\pi[T(9/20)-\beta s_\chi]>.055971,
\tag{21}
$$

Thus $5.39796$ is a common strict bound. On the last interval the nonnegative difference $T(v)-\beta s_\chi$ is retained in addition to that bound, giving integrability against every fixed polynomial prefactor. This is an analytic enclosure of the unbounded contour, not a sampled spectral estimate.

## Complete inverse-energy consequence

The branch rotation contributes $e^{|r|\arccos(.8)}$, and the direct source moment retains rate $T_{\rm box}=4\pi\sqrt{.28}$. Therefore the complete signed scalar and nonscalar sample sums have rate at most

$$
\max\{T_{\rm box},\ 5.39796+\rho\arccos(.8)\}
\tag{22}
$$

uniformly for $|r|\le\rho a$ and all used rows. At $\rho=3.3$, using $\arccos(.8)<.643502$ gives

$$
5.39796+3.3(.643502)=7.5215166<7.522.
\tag{23}
$$

The accepted full positive form and the polynomial cusp/Eisenstein coefficient bound now transfer this signed-row estimate to (1), with only a polynomial cost. Its strict margin absorbs that cost. The same argument gives the added complete shell bound

$$
\boxed{\|P_B^{-1/2}b_{a;(3.25,3.3]}\|\le e^{7.522a}.}
\tag{24}
$$

This is a quantitative use of the actual Padé root distribution for the unchanged source. The two-moment Jensen bound still loses information about individual root locations and source phases; no conclusion for the whole remaining finite middle range or the unbounded tail follows from it.
