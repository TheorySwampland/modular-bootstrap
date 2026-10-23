# Positive crossing count filter

The natural positive evaluation family whose filtered count is fixed exactly by modularity cannot activate the new arithmetic inequality. This remains true for an arbitrary positive mixture of temperatures in a fixed compact range, for temperatures coalescing with the self-dual point at any speed, and after any allowed common rescaling. The obstruction is uniform over the full positive-real modular class with a proportional shifted gap below $a$.

The main quantitative result is an explicit upper bound for the second filtered moment, $Q_f/S_f=O(a^{-1})$, while the exactly determined first moment is exponentially large. It follows from a concrete majorant built from the first, third, and fifth self-dual derivatives, with the complete vacuum null factor retained. The corresponding transition uncertainty $S_f-Q_f$ is far above the $1/4$ scale where the [localized counting inequality](localized-counting-hierarchy.md) could distinguish integer multiplicities.

The [entry](../ENTRY.md) was read in full. The existing [actual thermal Gaussian limit](thermal-mean-rounding.md) already gives stronger qualitative concentration information; the concentration statement here is not claimed as a new physical phenomenon. The new result is the explicit full-domain moment certificate and its uniform obstruction for the exact-count filter cone. No old functional constant is optimized, and the physical gap bracket is unchanged. These deductions await separate review.

## Exact count family

Fix $0<\kappa<1$, put $g=\kappa a$, and assume the primary measure $\mu$ is positive, supported on $E\ge\max(g,|J|)$ with integer spin, thermally summable at every positive temperature, and exactly modular. Its weights need not be integers or even discrete. Set

$$
A=2\pi a,\qquad b=2\pi g=\kappa A,\qquad x=2\pi E,
\qquad
F_a(y)=\sqrt y\,e^{Ay}(1-e^{-2\pi y})^2.
\tag{1}
$$

For $t>1$, define

$$
\begin{aligned}
h_t(x)&=t^{-1/2}e^{-x/t}-t^{1/2}e^{-tx},\\
B_t&=F_a(t)-F_a(1/t),\\
f_t(E,J)&=\frac{h_t(2\pi E)}{h_t(b)}.
\end{aligned}
\tag{2}
$$

The complete imaginary-axis crossing equation gives the exact moment

$$
S_t:=\int f_t\,d\mu=\frac{B_t}{h_t(b)}.
\tag{3}
$$

For $x>3/2$, $h_t(x)$ is positive and strictly decreasing for every $t>1$. In fact, its positivity and decreasing derivative require, respectively,

$$
x>\frac{\log t}{t-t^{-1}},
\qquad
x>\frac{3\log t}{t-t^{-1}},
\tag{4}
$$

and the two right sides are at most $1/2$ and $3/2$. Thus $0<f_t\le1$ on the entire allowed domain once $b>3/2$.

The continuous limit at $t=1$ is

$$
h_1(x)=(x-\tfrac12)e^{-x},
\qquad
f_1(E,J)=\frac{h_1(2\pi E)}{h_1(b)},
\qquad
S_1=\frac{H_1}{h_1(b)},
\tag{5}
$$

where $H_1=(y\partial_y)F_a(y)|_{y=1}$. The factors $2\log t$ in both numerator and denominator of (2) cancel in this limit. They will also be retained in the uniform estimates below; no separation lower bound on $t-1$ is imposed.

## A finite self-dual moment majorant

Let $D=y\partial_y$ and write

$$
D^n\bigl[\sqrt y\,e^{-xy}\bigr]_{y=1}=e^{-x}p_n(x).
\tag{6}
$$

The recurrence $p_{n+1}=(\tfrac12-x)p_n+xp_n'$ gives

$$
\begin{aligned}
p_1(x)&=\tfrac12-x,\\
p_3(x)&=\tfrac18-\tfrac{13}4x+\tfrac92x^2-x^3,\\
p_5(x)&=\tfrac1{32}-\tfrac{121}{16}x+\tfrac{165}4x^2
-\tfrac{85}2x^3+\tfrac{25}2x^4-x^5.
\end{aligned}
\tag{7}
$$

The full vacuum budgets are explicit finite sums,

$$
H_n=D^nF_a(1)
=e^A\sum_{j=0}^2 c_j e^{-2\pi j}p_n(-A+2\pi j),
\qquad(c_0,c_1,c_2)=(1,-2,1).
\tag{8}
$$

Odd crossing gives $\int[-p_n(x)]e^{-x}\,d\mu=H_n$ for $n=1,3,5$. These finite derivative functionals swap with the measure: polynomial factors are absorbed by a slightly smaller positive thermal damping. All spin rows and the whole unbounded energy tail remain present.

The first response is positive, so

$$
d\pi_a(E,J)=\frac{h_1(2\pi E)}{H_1}\,d\mu(E,J)
\tag{9}
$$

is a probability measure. Define

$$
R_2(x)=\frac{-p_3(x)}{x-1/2}
=x^2-4x+\frac54+\frac1{2(x-1/2)},
\tag{10}
$$

$$
R_4(x)=\frac{-p_5(x)}{x-1/2}
=x^4-12x^3+\frac{73}2x^2-23x-\frac{63}{16}
-\frac2{x-1/2}.
\tag{11}
$$

Their exact expectations are $\mathbb E_{\pi_a}R_2=H_3/H_1$ and $\mathbb E_{\pi_a}R_4=H_5/H_1$. For $x\ge b>12$,

$$
R_2(x)\le x^2,
\qquad
R_4(x)\ge x^4-12x^3\ge(1-12/b)x^4.
\tag{12}
$$

For the second inequality, the remaining expression $(73/2)x^2-23x-63/16-2/(x-1/2)$ is positive already for $x\ge1$. Consequently the following is a pointwise inequality on the complete primary half-line:

$$
0\le\left(\frac{x^2}{A^2}-1\right)^2
\le
\frac{R_4(x)}{A^4(1-12/b)}
-\frac{2R_2(x)}{A^2}+1.
\tag{13}
$$

After integration,

$$
\mathbb E_{\pi_a}\left(\frac{E^2}{a^2}-1\right)^2
\le\varepsilon_a,
\qquad
\varepsilon_a=
\frac{H_5}{H_1A^4(1-12/b)}
-\frac{2H_3}{H_1A^2}+1.
\tag{14}
$$

This is an explicit finite-charge bound, containing no unknown inverse constant or assumed spectral density. If its right side were negative at a charge, the three stated crossing equations would already exclude a positive spectrum at that charge.

To display its large-charge size, put $q=e^{-2\pi}$ and $d_0=4\pi q/(1-q)$. Formula (8) gives

$$
\begin{aligned}
H_1&=e^A(1-q)^2(A+\tfrac12+d_0),\\
\frac{H_3}{H_1}&=A^2+(4+2d_0)A+O(1),\\
\frac{H_5}{H_1}&=A^4+(12+4d_0)A^3+O(A^2).
\end{aligned}
\tag{15}
$$

Thus

$$
\varepsilon_a=\frac{4+12/\kappa}{A}+O_\kappa(A^{-2}).
\tag{16}
$$

The null-descendant contribution cancels from this leading coarse bound, but it has not been omitted from any exact equation. For any fixed $\kappa<\lambda<1$, (14) implies

$$
\pi_a\{E<\lambda a\}
\le\frac{\varepsilon_a}{(1-\lambda^2)^2}.
\tag{17}
$$

For the derivative filter $f_1$, equations (13) and (17) can be written directly as a three-jet majorant for $f_1^2$. Indeed, with

$$
F_{a,\lambda}=
\frac{\lambda A-1/2}{b-1/2}
e^{-(\lambda-\kappa)A},
\qquad d_\lambda=(1-\lambda^2)^2,
\tag{18}
$$

monotonicity gives $f_1(x)\le F_{a,\lambda}+\mathbf1_{x<\lambda A}$. Multiplying (13) by $h_1(x)/h_1(b)$ therefore gives

$$
f_1(x)^2\le\frac1{h_1(b)}
\left[
\left(F_{a,\lambda}+\frac1{d_\lambda}\right)(-p_1(x))e^{-x}
-\frac{2(-p_3(x))e^{-x}}{A^2d_\lambda}
+\frac{(-p_5(x))e^{-x}}{A^4(1-12/b)d_\lambda}
\right].
\tag{19}
$$

This is a concrete full-domain functional certificate, rather than an inferred Gaussian approximation. Its exact vacuum budget is the corresponding bound $Q_1/S_1\le F_{a,\lambda}+\varepsilon_a/d_\lambda$.

## Uniform coalescing-temperature control

Fix $T>1$, allow arbitrary $1<t\le T$, and assume $b>\max(12,T)$. Set

$$
C_T=2+4T^{3/2},
\qquad
\delta_a=
\frac{C_T\varepsilon_a}{(1-\lambda^2)^2}
+\frac{\lambda A}{b-1/2}
e^{-(\lambda-\kappa)A/T}.
\tag{20}
$$

**Theorem.** For every such spectrum and every $1\le t\le T$,

$$
S_t\ge\frac{S_1}{C_T},
\qquad
0\le\frac{Q_t}{S_t}\le\delta_a,
\qquad
Q_t=\int f_t^2\,d\mu.
\tag{21}
$$

In particular, $\delta_a=O_{\kappa,\lambda,T}(a^{-1})$ uniformly even when $t-1$ is arbitrarily small and depends on charge.

**Proof.** Write $s=\log t$. The exact integral representation

$$
h_t(x)=\int_{-s}^{s}
(xe^r-\tfrac12)e^{r/2}e^{-xe^r}\,dr
\tag{22}
$$

retains the vanishing factor as $s\downarrow0$. Its integrand is positive for $x\ge b>T$. Dividing by $h_1(x)$, the negative-$r$ portion is bounded by $e^{x(1-e^{-|r|})}$; the positive-$r$ portion is bounded by $2T^{3/2}$. Consequently,

$$
\frac{h_t(x)}{h_1(x)}
\le(1+2T^{3/2})\int_0^s e^{x(1-e^{-v})}\,dv.
\tag{23}
$$

The vacuum derivative is positive at every $y>0$, with exact logarithmic derivative

$$
D\log F_a(y)=\tfrac12+Ay+
\frac{4\pi y e^{-2\pi y}}{1-e^{-2\pi y}}.
\tag{24}
$$

For $y\ge1$ and sufficiently large $A$, this gives

$$
\frac{DF_a(y)}{H_1}\ge\frac12e^{A(y-1)}.
\tag{25}
$$

Integrating only the positive half of the exact identity $B_t=\int_{-s}^{s}DF_a(e^v)\,dv$ yields

$$
\frac{B_t}{H_1}\ge\frac12\int_0^s e^{A(e^v-1)}\,dv.
\tag{26}
$$

For $x\le\lambda A<A$, $x(1-e^{-v})\le A(e^v-1)$. Comparing (23) and (26) proves

$$
\frac{H_1h_t(x)}{B_th_1(x)}\le C_T
\qquad(b\le x\le\lambda A).
\tag{27}
$$

The same comparison at $x=b<A$ gives $S_t/S_1\ge C_T^{-1}$. Thus no uncontrolled $s^{-1}$ factor appears in either estimate.

The probability measure $d\pi_t=h_t(x)d\mu/B_t$ has low-energy mass at most $C_T$ times that in (17). On the complementary set $x\ge\lambda A$, monotonicity and concavity give a uniform bound for the normalized filter. More explicitly, set $\zeta_t=\log t/(t-t^{-1})\le1/2$. Then

$$
f_t(x)=e^{-(x-b)/t}
\frac{1-e^{-(t-t^{-1})(x-\zeta_t)}}
{1-e^{-(t-t^{-1})(b-\zeta_t)}}
\le e^{-(x-b)/t}\frac{x-\zeta_t}{b-\zeta_t}.
\tag{28}
$$

At $x=\lambda A$ this is at most the second term in (20), and $f_t$ decreases thereafter. Since $Q_t/S_t=\mathbb E_{\pi_t}f_t$, splitting at $\lambda A$ proves (21). The limit $t=1$ follows by continuity or directly from (19). $\square$

The exact first moment satisfies

$$
S_1=
\frac{(1-q)^2(A+1/2+d_0)}{\kappa A-1/2}
e^{(1+\kappa)A}
=\frac{(1-q)^2}{\kappa}
e^{2\pi(1+\kappa)a}[1+O_\kappa(a^{-1})].
\tag{29}
$$

This is exponentially larger than the arithmetic scale.

## Positive mixture and rescaling

Let $\sigma_a$ be any probability measure on $[1,T]$, allowed to depend on the charge, and set

$$
f(E,J)=\int_{[1,T]}f_t(E,J)\,d\sigma_a(t).
\tag{30}
$$

There is no bound on the number of temperatures or on their separation. The filter remains between zero and one, and its first moment is fixed exactly by the corresponding mixture of the vacuum ratios (3). Jensen's inequality and (21) give

$$
S_f\ge S_1/C_T,
\qquad
Q_f\le\int Q_t\,d\sigma_a(t)
\le\delta_a\int S_t\,d\sigma_a(t)=\delta_a S_f.
\tag{31}
$$

For every integer $k\ge0$, the localized counting expression obeys

$$
\mathcal I_k[f]
=S_f-Q_f+(S_f-k)(S_f-k-1)
\ge S_f(1-\delta_a)-\frac14.
\tag{32}
$$

The right side tends to infinity uniformly over the entire real modular class and all mixtures (30). Hence no three-functional exclusion using this filter can extract an arithmetic contradiction from a nonempty real feasible set: the arithmetic inequality is already strictly true there.

Common rescaling does not evade the conclusion. Let $\widetilde f=\eta f$ with $0\le\eta\le1$. If $\eta S_f<1$, the strongest inequality has $k=0$, and

$$
\mathcal I_0[\widetilde f]
=\eta^2(S_f^2-Q_f)
\ge\eta^2S_f(S_f-\delta_a)\ge0
\tag{33}
$$

at sufficiently large charge. If $\eta S_f\ge1$, its transition uncertainty is

$$
\eta S_f-\eta^2Q_f
\ge\eta S_f(1-\delta_a)\ge1-\delta_a>\frac14.
\tag{34}
$$

Thus every integer shift again passes. The zero filter is trivially nonrestrictive. Equations (30)–(34) cover the full positive cone of these crossing responses after normalization to $0\le f\le1$.

## Remaining mechanism

The failure is specific and quantitative: a positive crossing response necessarily retains a hot thermal component. Its vacuum-fixed count is exponentially large, whereas its squared filter only samples a vanishing fraction of that count. Even perfect knowledge of $S_f$ modulo one cannot compensate for the large transition uncertainty. Temperature coalescence and a growing positive family do not remove this component.

The theorem does not cover signed combinations whose cancellation creates a genuine near-indicator filter, filters with angular dependence, an unbounded temperature range, or cold observations whose moments are bounded separately rather than fixed by one positive crossing identity. These are substantive escapes from the proved cone. A useful successor must bound the full primary response after such cancellation and retain the exact vacuum budget; positivity of the final filter alone is not enough to inherit (31), and no assertion is made that every signed family fails.

The [finite physical separator](local-atomic-separation.md) remains relevant because it explicitly suppresses transition mass around an isolated cluster. What is missing is a uniform modular theorem forcing its localized first and second moments in a forbidden arithmetic region. The present calculation supplies actual complete moment bounds for a natural candidate family and rules that family out; it does not supply the missing localized exclusion or determine the sharp gap constant.
