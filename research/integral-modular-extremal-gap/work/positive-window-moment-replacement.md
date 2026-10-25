# Positive replacement matching actual window moments

A positive replacement supported strictly above the shaped gap can match the canonical row mass and two actual cold-window moments exactly, while changing only a strict subband. The construction uses three positive atoms per changed row and retains the canonical outer annulus. Its source variation is strictly below the exterior reserve, so its raw exterior field is affordable.

The next actual window nevertheless proves that this design has an unaffordable full inverse cost. The obstruction has a fixed sign on every changed integer-spin row. It comes from the variance of the two warm atoms after weighting by the first window, rather than from a phase-sensitive Gaussian quadrature saddle. Matching two physical windows does not make this positive replacement affordable.

The [entry](../ENTRY.md) was reread in full. The exact canonical measure is from [shaped positive quadrature](shaped-positive-quadrature-gap.md). The actual order-$32$ odd windows, retaining both $Hf$ and $f$, are those in [threshold source reduction](threshold-source-reduction.md) and [the positive-annulus window argument](neutral-dual-bound.md). The ordinary inverse and its source seminorm are those in [the quadrature source reduction](positive-quadrature-source.md). The deductions below use no numerical producer and await independent review.

## A strict subband and actual tests

Fix

$$
\kappa=\frac3{20},\qquad \beta=\frac9{25},\qquad
b=\frac{27}{100},\qquad D=\kappa a,\qquad C=\beta a,
\qquad d=\sqrt\kappa,\qquad L=\sqrt b.
\tag{PWM-1}
$$

Change only rows $|J|\le2\kappa a$. On each such row put $j=|J|/a$, $v_0=\sqrt{j/2}$ and

$$
x_j(v)=v^2+\frac{j^2}{4v^2},\qquad
E=a x_j(v),\qquad v_0\le v\le L.
\tag{PWM-2}
$$

Let $\mu_{a,J}$ be the exact leading canonical row measure restricted to this interval. All changed energies satisfy

$$
\frac Ea\le b+\frac{\kappa^2}{b}
=\frac{53}{150}<\beta.
\tag{PWM-3}
$$

Thus the three actual windows
$F_{k,a}(E)=-U_{C+k}(E)$, $k=0,1,2$, use their cold formulas on the whole changed support. The cutoff shifts $1$ and $2$ are fixed physical energy shifts.

Write the fixed-order cold action and its cutoff derivative as

$$
u_\beta(x)=4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr),
\qquad
s_\beta(x)=\partial_\beta u_\beta(x)
=4\pi\left[\frac{2\beta-x}{2\sqrt{\beta(\beta-x)}}-1\right].
\tag{PWM-4}
$$

On compact positive-energy subintervals of the cold region, the exact window, including its compact term, has a positive smooth prefactor times $a e^{a u_\beta(x)}$. For each fixed $k$, its ratio therefore obeys

$$
\frac{F_{k,a}(ax)}{F_{0,a}(ax)}
\longrightarrow e^{k s_\beta(x)}
\quad\text{uniformly with any fixed number of derivatives.}
\tag{PWM-5}
$$

This is the usual fixed-order modified Bessel expansion applied to the actual difference $Hf-f$. Its leading factor is strictly positive on those subintervals because $0<1-x/\beta<1$. No positive transform is substituted for the physical window.

## A warm saddle on every changed row

The exponent of the canonical row measure multiplied by $F_{0,a}$ is

$$
\Phi_j(v)=4\pi v+u_\beta(x_j(v)).
\tag{PWM-6}
$$

It is strictly concave for $v>v_0$: $x_j'\ge0$, $x_j''>0$, $u_\beta'<0$ and $u_\beta''<0$. Its derivative is positive at $v=d$ and negative at $v=L$, uniformly for $0\le j\le2\kappa$.
Here are explicit endpoint comparisons. At $v=d$, writing $q=j/(2\kappa)$, the square of the subtracted term in $\Phi_j'(d)/(4\pi)$ is

$$
\frac{\kappa\beta(1-q^2)^2}
{\beta-\kappa(1+q^2)}
\le\frac9{35}<1,
\qquad 0\le q\le1.
\tag{PWM-7}
$$

The left side decreases with $q^2$. At $v=L$, put $q=j/(2b)\le5/9$. The analogous expression increases with $q^2$ and satisfies

$$
\frac{b\beta(1-q^2)^2}{\beta-b(1+q^2)}
\ge\frac{27}{25}>1.
\tag{PWM-8}
$$

Consequently there is a unique maximizer $v_s(j)\in(d,L)$. It depends continuously on $j$ and stays a fixed positive distance from both endpoints. Put $\Lambda_j=\Phi_j(v_s(j))$.
Since $x_j(v)\ge v^2$ and $u_\beta$ decreases,

$$
\Lambda_j\le\Lambda_0,
\qquad
v_s(0)=\sqrt{\frac{\beta}{1+\beta}},
\qquad
\Lambda_0=4\pi\bigl(\sqrt{\beta(1+\beta)}-\beta\bigr).
\tag{PWM-9}
$$

On a fixed neighborhood of these saddles the exact canonical null factors have a uniformly positive smooth prefactor, and the physical row measure is $2dv/v$. Laplace concentration is therefore uniform in $j$. In particular, with

$$
m_{a,J}=\int d\mu_{a,J},\qquad
A_{k,a,J}=\int F_{k,a}(E)\,d\mu_{a,J}(E),\qquad
r_j(v)=e^{s_\beta(x_j(v))},
\tag{PWM-10}
$$

one has

$$
\begin{aligned}
m_{a,J}&=e^{[4\pi L+o(1)]a},&
A_{0,a,J}&=e^{[\Lambda_j+o(1)]a}>0,\\
\frac{A_{1,a,J}}{A_{0,a,J}}&\longrightarrow r_j(v_s(j)),&
\frac{A_{2,a,J}}{A_{0,a,J}}&\longrightarrow r_j(v_s(j))^2.
\end{aligned}
\tag{PWM-11}
$$

All limits here are uniform over the changed rows. The possible opposite sign of $F_{0,a}$ near the scalar origin is exponentially negligible; it is not treated as a positive probability density there. A uniform bound by a polynomial times $e^{a\Phi_j(v)}$, followed by localization to the warm saddle, proves (PWM-11). The endpoint estimate for $m_{a,J}$ is uniform because its canonical null factors are nonzero at $v=L$ throughout $0\le j\le2\kappa$.

## An exact positive three-node rule

Choose one sufficiently small fixed $\eta>0$ and set

$$
v_-=v_s(j)-\eta,\qquad
v_+=v_s(j)+\eta,\qquad v_e=L,
\qquad E_i=a x_j(v_i).
\tag{PWM-12}
$$

The choice is uniform in $j$ and puts both warm nodes strictly between $d$ and $L$. Also choose $\eta$ small enough that

$$
\Lambda_j-u_\beta(x_j(v_i))<4\pi L-c
\qquad(i=-,+)
\tag{PWM-13}
$$

for some fixed $c>0$. This is possible by continuity: at $\eta=0$ the left side is $4\pi v_s(j)$, uniformly below $4\pi L$.

For each actual charge and row, define

$$
\begin{aligned}
B_i&=F_{0,a}(E_i)-F_{0,a}(E_e),\\
R_i&=\frac{F_{1,a}(E_i)-F_{1,a}(E_e)}{B_i},\\
N_0&=A_{0,a,J}-m_{a,J}F_{0,a}(E_e),\\
R_*&=\frac{A_{1,a,J}-m_{a,J}F_{1,a}(E_e)}{N_0}.
\end{aligned}
\tag{PWM-14}
$$

For all sufficiently large $a$, these quantities obey $B_i>0$, $N_0>0$ and $R_-<R_*<R_+$. To see this, the edge terms are exponentially smaller than the corresponding warm terms, since $\Phi_j(L)<\Lambda_j$. Equations (PWM-5) and (PWM-11) give
$R_i\to r_j(v_i)$ and $R_*\to r_j(v_s(j))$.
The function $r_j$ is strictly increasing on the warm interval because $s_\beta'(x)>0$ and $x_j'(v)>0$ there. The separation is uniform in $j$.

Define the actual weights

$$
\begin{aligned}
q_-&=\frac{N_0(R_+-R_*)}{B_-(R_+-R_-)},&
q_+&=\frac{N_0(R_*-R_-)}{B_+(R_+-R_-)},\\
q_e&=m_{a,J}-q_--q_+,&
Q_{a,J}&=q_-\delta_{E_-}+q_+\delta_{E_+}+q_e\delta_{E_e}.
\end{aligned}
\tag{PWM-15}
$$

The first two weights are positive. Their rates are $\Lambda_j-u_\beta(x_j(v_i))$, so (PWM-13) gives $(q_-+q_+)/m_{a,J}\to0$ exponentially and proves $q_e>0$. The three equations solved by (PWM-15) are exact:

$$
Q_{a,J}(1)=m_{a,J},\qquad
Q_{a,J}(F_{0,a})=A_{0,a,J},\qquad
Q_{a,J}(F_{1,a})=A_{1,a,J}.
\tag{PWM-16}
$$

Let $\sigma_a=\sum_{|J|\le2\kappa a}(Q_{a,J}-\mu_{a,J})$, and leave all other canonical mass unchanged. The resulting head is nonnegative, has no measure in $\Omega_D$, and retains the canonical annulus outside $\Omega_{ba}$. Its weights are positive real numbers. Its source has zero mass on every row and satisfies

$$
\operatorname{supp}\sigma_a\subset\Omega_{ba},\qquad
\int U_C\,d\sigma_a=\int U_{C+1}\,d\sigma_a=0,\qquad
\lim_{a\to\infty}\frac1a\log\|\sigma_a\|_{\rm TV}
=4\pi\sqrt b<T.
\tag{PWM-17}
$$

The total variation equals twice the removed canonical mass, since the new part is atomic. The accepted full physical kernel estimate therefore makes the raw exterior response exponentially smaller than the canonical envelope on $\Omega_C^c$. Scalar square-root neutrality is unnecessary for that conclusion.

## The next actual window detects a variance

Write $r_-=r_j(v_-)$, $r_s=r_j(v_s(j))$, and $r_+=r_j(v_+)$. After weighting the new atoms by $F_{0,a}$ and dividing by $A_{0,a,J}$, the edge atom has exponentially vanishing mass. The warm masses tend to

$$
\omega_- =\frac{r_+-r_s}{r_+-r_-},\qquad
\omega_+ =\frac{r_s-r_-}{r_+-r_-}.
\tag{PWM-18}
$$

They are positive and uniformly separated from zero. By (PWM-5) and (PWM-11), the next exact moment error obeys

$$
\begin{aligned}
\frac{Q_{a,J}(F_{2,a})-A_{2,a,J}}{A_{0,a,J}}
&\longrightarrow
\omega_-r_-^2+\omega_+r_+^2-r_s^2\\
&=(r_s-r_-)(r_+-r_s)>0.
\end{aligned}
\tag{PWM-19}
$$

The positive lower bound is uniform in $j$. Thus all changed rows have the same eventual sign. The scalar row supplies the maximal action in (PWM-9), and the $O(a)$ rows cost only polynomial factors. Consequently

$$
\int U_{C+2}\,d\sigma_a<0,
\qquad
\lim_{a\to\infty}\frac1a
\log\left|\int U_{C+2}\,d\sigma_a\right|=\Lambda_0.
\tag{PWM-20}
$$

There is no oscillatory subsequence qualification in this conclusion.

## Full inverse obstruction

Take the genuine zero-origin odd window and its compact part

$$
W_a=U_{C+2}-2U_{C+1}+U_C,
\qquad W_a(0)=0,
\qquad
G_a=\mathbf1_{0<E<C}W_a,
\qquad T_a=W_a-G_a.
\tag{PWM-21}
$$

The physical disk $E<C$ is contained in $\Omega_C$, so $G_a$ is an admitted Hilbert test there. Its scalar origin is integrable because the constant terms cancel. The exact full-kernel window identity gives $(1+R)W_a=0$.

The exterior tail has the accepted weighted decay

$$
\int |T_a|\sqrt E\,d\omega
\le e^{-4\pi C+o(a)},
\qquad
Q_C(G_a)=Q(T_a)\le e^{-8\pi C+o(a)}.
\tag{PWM-22}
$$

The fixed cold sliver $C\le E<C+2$ is retained here. Its Bessel argument is $O(\sqrt a)$, so it changes only the $o(a)$ term. Beyond it, the fixed-order oscillatory tails have more than the required all-spin weighted integrability. Positivity and compact exhaustion justify the quadratic-form equality, exactly as for the accepted zero-origin window tests.

Because (PWM-3) puts the whole discrepancy in $E<C$, its pairing with $G_a$ equals (PWM-20), by the two exact cancellations in (PWM-17). The full zero-mode identity and symmetry give

$$
\int (RG_a)\,d\sigma_a
=-\int G_a\,d\sigma_a-\int T_a(R\sigma_a)\,d\omega.
\tag{PWM-23}
$$

The last integral is bounded by the physical full-kernel estimate and (PWM-17), (PWM-22). Its upper rate is $4\pi\sqrt b-4\pi\beta$, strictly below $\Lambda_0$. Thus it cannot cancel (PWM-20).

Apply the actual source duality on $\Omega_C$, with $P_C=1+R_C$:

$$
\boxed{
\begin{aligned}
\liminf_{a\to\infty}\frac1a
\log\sqrt{Q_C(P_C^{-1}(R\sigma_a)_C)}
&\ge \Lambda_0+4\pi\beta\\
&=4\pi\sqrt{\beta(1+\beta)}
=8.7928683054\ldots>T.
\end{aligned}}
\tag{PWM-24}
$$

No Hilbert norm has been assigned to the source atoms. The test is the ordinary Hilbert vector $G_a$, and the dual numerator in (PWM-23) pairs its continuous response with the finite measure $\sigma_a$.

This excludes the nonraw-budget criterion for the displayed positive three-node family at every sufficiently large charge. Its raw field, strict subband support, positive head and two exact physical-window moments are all compatible with an exponentially excessive inverse cost. Other positive moment designs, growing mode families and estimates using cancellation beyond that nonraw budget are outside this obstruction.
