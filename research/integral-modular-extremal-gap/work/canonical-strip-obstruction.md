# Obstruction to exact canonical replacement on an inner annulus

Replacing both signs of the initial continuum by the exact canonical density on $\Omega_{.3a}\setminus\Omega_{.15a}$ has an affordable compact energy realization. Nevertheless, no completion of that prescribed strip can be positive on the remaining annulus while retaining the proposed source budget. Two cold windows require the outer positive measure to reproduce the moment ratio of mass below its support.

Thus deleting the leading positive and negative cold mass is necessary but not sufficient. The retained positive inner profile must also contain a noncanonical component of a specified window size. This excludes one explicit replacement family, not every local redistribution and not the full modular spectral class.

The [entry](../ENTRY.md) was reread in full. The complete cold-window identity and uniform ratio estimate are from [window-family redistribution](window-family-redistribution.md). Ordinary-measure and form-density source costs are treated in [local redistribution necessity](local-redistribution-necessity.md). The candidate's compact anchor is [intrinsic initialization](intrinsic-initialization.md), and the final constructive interface would be [energy-only integer transfer](energy-floor-integer-transfer.md). No old numerical certificate is used; these new deductions await independent review.

## Prescribed canonical strip

Fix

$$
\kappa=\frac3{20},\qquad d=\frac3{10},\qquad
\beta=\frac9{25},\qquad
D=\kappa a,\quad B=da,\quad C=\beta a,
\qquad T=4\pi\sqrt\beta=\frac{12\pi}{5}.
\tag{CSO-1}
$$

Write $I=\Omega_D$, $A=\Omega_B\setminus\Omega_D$, and $Y=\Omega_C\setminus\Omega_B$. The protected scalar atom at $(D,0)$ has unit mass. Suppose an actual completed source retains the original vacuum and zero scalar threshold, has only this atom on $I$, and has positive-energy measure

$$
d\mu_a=\rho_a^{(1)}\,d\omega\quad\hbox{on }A,
\qquad
\mu_a|_Y\ge0.
\tag{CSO-2}
$$

The second measure may have atoms. The first equality specifies the whole measure on $A$, so it admits neither additional atoms nor a different continuum there.

Allow an admitted decomposition of the source, excluding the protected atom, into

$$
\chi_a-\delta_{(D,0)}
=\alpha_a+v_a\,d\omega,\qquad
\operatorname{supp}\alpha_a\subset\Omega_C,\qquad
\Lambda_a=1+\|\alpha_a\|_{\rm TV}+\sqrt{Q(v_a)}.
\tag{CSO-3}
$$

The density $v_a$ may have an admitted noncompact form tail. The obstruction applies if

$$
\limsup_{a\to\infty}a^{-1}\log\Lambda_a\le T.
\tag{CSO-4}
$$

In particular, it applies to a compact ordinary density with root-energy rate at most $T$, or to an ordinary compact measure with variation rate at most $T$. No Hilbert norm is assigned to an atom. All pairings below use the actual completed kernel and threshold.

## Cold moment after subtracting the strip

For $\kappa<b<\beta$, use the fixed order-$32$ unit-origin window and put

$$
K_{a,b}(E,J)=
\begin{cases}
-e^{4\pi ba}U_{ba}(E),&E<ba,\\
0,&E\ge ba,
\end{cases}
\qquad
h_b(x)=4\pi\sqrt{b(b-x)}.
\tag{CSO-5}
$$

On every fixed macroscopic interval above the scalar origin this weight is nonnegative for all sufficiently large $a$. Its exponential action at $E=ax<ba$ is $h_b(x)$.

The full odd-window identity gives the cold moment of the final positive-energy measure as the canonical cold moment plus an error of rate at most $T$. Use the same decomposition as in (WFR-5): the removed output tail is bounded by $e^{o(a)}\Lambda_a$, the threshold term has rate $4\pi b$, and the protected atom has rate $h_b(\kappa)$. The full vacuum remainder has upper action $4\pi\sqrt{b(b+1/4)}$. All the latter rates are below $T$ for the probes used below. The microscopic noncanonical sign region of the unit window also has smaller action.

Subtracting the exact strip in (CSO-2) therefore yields

$$
\begin{aligned}
M_a(b)&:=\int_Y K_{a,b}\,d\mu_a\\
&=I_a(b)+O_a(b)+\mathcal E_a(b),\\
I_a(b)&=\int_I K_{a,b}\rho_a^{(1)}\,d\omega,\qquad
O_a(b)=\int_Y K_{a,b}\rho_a^{(1)}\,d\omega,\\
|\mathcal E_a(b)|&\le e^{Ta+o(a)}.
\end{aligned}
\tag{CSO-6}
$$

The protected atom has been included in the error after subtraction. The integrals only see $E<ba<C$, so there is no unspecified exterior measure in their left sides.

The two canonical actions are explicit. In shaped radius
$s=(E+\sqrt{E^2-J^2})/(2a)$, the canonical action is $4\pi\sqrt s$. At fixed $s$, the cold weight is largest on the scalar row, where $E=sa$. The scalar objective
$4\pi[\sqrt s+\sqrt{b(b-s)}]$
has its maximum at $s=b/(1+b)$.

If $\kappa<b/(1+b)<d<b$, the maximum on $I$ occurs at $s=\kappa$, whereas the maximum on $Y$ occurs at $s=d$. Scalar intervals approaching these endpoints supply matching lower rates; the positive vacuum null factors do not vanish there. Hence

$$
\begin{aligned}
I_a(b)&=e^{F(b)a+o(a)}>0\quad\hbox{eventually},
&F(b)&=4\pi\sqrt\kappa+h_b(\kappa),\\
O_a(b)&=e^{J(b)a+o(a)},
&J(b)&=4\pi\sqrt d+h_b(d).
\end{aligned}
\tag{CSO-7}
$$

The upper estimate includes every integer spin. A possible sign contribution near the scalar origin of $I_a$ is strictly subleading.

## Two incompatible positive moments

Choose the two fixed rational probes

$$
b_1=\frac{61}{200}=.305,\qquad
b_2=\frac{31}{100}=.31.
\tag{CSO-8}
$$

Both satisfy the saddle ordering above, and

$$
F(b_i)>\max\{T,J(b_i)\},\qquad i=1,2.
\tag{CSO-9}
$$

These are strict algebraic inequalities. After division by $4\pi$, the inner expressions are
$\sqrt{15}/10+\sqrt{1891}/200$ and
$\sqrt{15}/10+\sqrt{31}/25$.
The outer expressions are
$\sqrt{30}/10+\sqrt{61}/200$ and
$\sqrt{30}/10+\sqrt{31}/100$.
The rational brackets
$3.872<\sqrt{15}<3.873$,
$5.477<\sqrt{30}<5.478$,
$5.567<\sqrt{31}<5.568$,
$7.810<\sqrt{61}<7.811$, and
$43.485<\sqrt{1891}<43.486$
prove (CSO-9) by squaring rational endpoints. Their approximate actions are

$$
\begin{array}{c|cc}
&b_1&b_2\\ \hline
F(b)&7.5992171141\ldots&7.6655980302\ldots\\
J(b)&7.3736171115\ldots&7.5825505562\ldots
\end{array}
\qquad T=7.5398223686\ldots.
\tag{CSO-10}
$$

Thus (CSO-6) implies $M_a(b_i)=e^{F(b_i)a+o(a)}$.

Every point of $Y$ has $E\ge da$. The uniform cold-window ratio estimate, including the turning region of the smaller window, gives

$$
K_{a,b_1}(E,J)
\le
\exp\!\left\{a[h_{b_1}(d)-h_{b_2}(d)]+o(a)\right\}
K_{a,b_2}(E,J)
\quad\hbox{on }Y.
\tag{CSO-11}
$$

For $E\ge b_1a$ the smaller weight is zero. Below that energy, the difference
$h_{b_1}(x)-h_{b_2}(x)$ decreases in $x$, so its maximum over $x\ge d$ is at $d$. The fixed-order Bessel bounds give only polynomial losses, even at the smaller turning point; the larger window remains a fixed distance inside its cold region.

Positivity of $\mu_a|_Y$ forces

$$
F(b_1)-F(b_2)
\le h_{b_1}(d)-h_{b_2}(d).
\tag{CSO-12}
$$

But the left side equals $h_{b_1}(\kappa)-h_{b_2}(\kappa)$, which is strictly larger since $\kappa<d$. The strict gap is approximately $.1425525285\ldots$. This contradiction proves that (CSO-2)--(CSO-4) cannot hold along an unbounded charge family.

## A quantitative noncanonical requirement

Permit a deviation from the prescribed strip:
$\delta_a=\mu_a|_A-\rho_a^{(1)}\mathbf1_A d\omega$.
Choose a fixed small $\epsilon>0$ below the strict ratio gap in (CSO-12), and put

$$
c_a=\exp\!\left\{a[h_{b_1}(d)-h_{b_2}(d)+\epsilon]\right\},
\qquad
D_i(a)=\int_A K_{a,b_i}\,d\delta_a.
\tag{CSO-13}
$$

For all sufficiently large $a$, (CSO-11) holds with factor $c_a$. Using (CSO-6) with the additional term $-D_i$ and the positivity inequality $M_a(b_1)\le c_aM_a(b_2)$ gives

$$
\boxed{
D_1(a)-c_aD_2(a)
\ge e^{F(b_1)a+o(a)}.}
\tag{CSO-14}
$$

Indeed $c_aI_a(b_2)$ has smaller action than $I_a(b_1)$. Both outer canonical terms have upper action at most $J(b_1)+\epsilon<F(b_1)$ if $\epsilon$ is also chosen below that margin. The source errors remain smaller since $h_{b_1}(d)-h_{b_2}(d)+\epsilon<0$. The positive leading term therefore cannot cancel. This is a necessary signed moment of the retained inner deviation, not merely an absolute distance from the canonical profile.

## Affordable realization does not give the missing sign

The exact strip itself has a compact energy realization. On $\Omega_B$, prescribe the positive-energy response
$\delta_{(D,0)}+\rho_a^{(1)}\mathbf1_A d\omega$.
Relative to the full MWK input, its ordinary band source is
$\delta_{(D,0)}-\rho_a^{(1)}\mathbf1_I d\omega-(\rho_a^{\rm MWK}-\rho_a^{(1)})\mathbf1_{\Omega_B}d\omega$.
Apply the actual ordinary inverse there and the compact minimum anchor $\theta_{B,C}$ to restore source threshold six.

The leading canonical inner source has complete density root-energy upper action

$$
G_{\rm strip}=4\pi\left[\sqrt\kappa+\sqrt{d(d-\kappa)}\right]
=\frac{\pi}{5}(2\sqrt{15}+3\sqrt2)
<\frac{12\pi}{5}=T.
\tag{CSO-15}
$$

The bound follows from the full directional column estimate: on a source point of shaped height $s\le\kappa$, the action is at most
$4\pi[\sqrt s+\sqrt{d(d-s)}]$,
increasing up to $\kappa$ because $d/(1+d)>\kappa$. The direct density term has smaller rate. The full remainder costs at most $2\pi\sqrt d+4\pi d<G_{\rm strip}$, and the protected unit's regular column and constant anchor are smaller as well. The normalized threshold-price estimate gives the same source action minus $4\pi d$ for the threshold coefficient; multiplication by the compact anchor's root-energy rate $4\pi d$ restores the bound (CSO-15). Ordinary regularity and scalar-origin cancellation are those of the accepted complete inverse and anchor. The unit atom is excluded from the density energy throughout.

The strict inequality in (CSO-15) is equivalent to
$2\sqrt{15}+3\sqrt2<12$; after squaring it reduces to $\sqrt{30}<11/2$.
Thus this candidate meets the energy cap and has the desired strip exactly, but its remaining annulus must have a negative part. No further positive outer completion within the same source budget can repair it while keeping the strip unchanged.

## Both signs are displaced to the new boundary

The affordable realization above has a more precise actual failure. Denote its continuum by $r_a^{\rm strip}$. Set $G=G_{\rm strip}$ and fix

$$
0<\delta<
\min\left\{\beta-d,\ \left(\frac G{4\pi}\right)^2-d\right\}.
\qquad
Y_{a,\delta}=Y\cap\{da<E<(d+\delta)a\}.
\tag{CSO-16}
$$

The interval for $\delta$ is nonempty because $G>4\pi\sqrt d$. For this specified family, replace the error rate $T$ in (CSO-6) by its smaller actual density-energy rate $G$. If $d<b_1<b_2$ are sufficiently close to $d$, then $F(b_i)>G$ and $F(b_i)>J(b_i)$, since $F(d)=G>J(d)=4\pi\sqrt d$.

Choose the ratio factor as in (CSO-13), with an arbitrarily small positive exponent allowance below the corresponding strict ratio gap. The function $K_{a,b_1}-c_aK_{a,b_2}$ is nonpositive on $Y$, supported at $E<b_2a$, and its pairing with $r_a^{\rm strip}$ is $e^{F(b_1)a+o(a)}>0$. Thus its negative part has ordinary mass at least
$e^{[F(b_1)-h_{b_1}(d)-\epsilon]a+o(a)}$
in $Y_{a,\delta}$. Letting both probes decrease to $d$ and then $\epsilon$ decrease to zero, after the charge limit, gives lower rate $G$.

For the positive part, the single-window identity has
$\int_YK_{a,b}r_a^{\rm strip}d\omega=e^{F(b)a+o(a)}>0$.
The weight is nonnegative on $Y$ and has maximum rate $h_b(d)$, so the same limiting argument gives positive-mass lower rate $G$. The local form observation bounds the correction's physical $L^2$ norm by $e^{Ga+o(a)}$. The canonical term on (CSO-16) has rate at most $4\pi\sqrt{d+\delta}<G$, and the full remainder is smaller. Polynomial physical volume then supplies matching upper mass bounds and both $L^2$ lower bounds. Therefore

$$
\boxed{
\begin{aligned}
\lim a^{-1}\log\int_{Y_{a,\delta}}(r_a^{\rm strip})_\pm\,d\omega&=G,\\
\lim a^{-1}\log\|(r_a^{\rm strip})_\pm\|_{L^2(Y_{a,\delta})}&=G.
\end{aligned}}
\tag{CSO-17}
$$

In particular, the candidate's density root-energy upper rate in (CSO-15) is attained. The conclusion does not select a fixed spin or a shrinking collar.

The outer propagation weight on $Y$ has maximum action $h_\beta(d)$ and approaches that maximum in these collars. Its actual weighted deficit consequently obeys, for each fixed $0\le\varepsilon<1$,

$$
\lim a^{-1}\log
\int_Y e^{4\pi\sqrt{C(\tau_J(C)-E)}}
(\varepsilon\rho_a^{(1)}-r_a^{\rm strip})_+\,d\omega
=G+h_\beta(d)>T.
\tag{CSO-18}
$$

The upper estimate uses $(\varepsilon\rho_a^{(1)}-r_a^{\rm strip})_+\le|r_a^{\rm strip}-\rho_a^{(1)}|$ and the local energy bound. The lower estimate follows from (CSO-17), letting a fixed collar shrink only after taking the charge limit. Exact canonical replacement has moved the leading two-sign continuum to its new boundary, with a larger deficit cost; it has not completed positivity.

An obstacle construction may still succeed because its retained inner profile need not equal the canonical density. Equation (CSO-14) specifies one correlation that such a profile must carry. A positive quadrature replacement or another local redistribution can likewise remain available if it supplies that correlation and its full energy estimate.

