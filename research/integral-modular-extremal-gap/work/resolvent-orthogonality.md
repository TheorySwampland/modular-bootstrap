# Positive resolvent and weighted Padé projection

The complete real logarithmic-derivative spectrum has exactly one residue sign change for all sufficiently large \(a\). After removing that one linear factor, the full spectrum is a positive Stieltjes measure. Its weighted Padé approximant has a unique denominator with all zeros strictly to the right of the physical target, and its error is an exact positive quadratic integral multiplied by a known interpolation polynomial.

The construction is implemented by the existing ordinary Legendre transport projection, with only one additional projection degree and the already bounded exceptional-zero degree. It does not capture an \(O(a)\) prefix of real poles, does not require a finite truncation of the real spectrum, and leaves no uncontrolled entire remainder.

This note proves the structural statement and the exact transport interface. The companion [actual Padé transport](frobenius-transport.md) proves the exponential box bound at \(m=\lfloor a/5\rfloor\) and bounds its complete derivative-window pairing. The full inverse-energy cap remains unproved. Sharper degree and error estimates reduce to the denominator and error potentials displayed below.

The [entry](../ENTRY.md) was read in full. The starting point is the genus-zero product and global real-zero theorem in [real-zero.md](real-zero.md). Only this new note is changed here; no numerical scan is used.

## Exact residue function

Keep

$$
\beta=\frac9{25},\qquad c=\frac{51}{200},\qquad
d=\frac1{40},\qquad b=\frac cd=\frac{51}{5},
\qquad B=\beta a,
\tag{1}
$$

and use

$$
\lambda=4\pi B,\qquad
w=16\pi^2B(E-B),\qquad
t=w/\lambda^2=E/B-1,\qquad
\xi=(E/a-c)/d.
\tag{2}
$$

The exact Bessel quotient notation is

$$
\begin{aligned}
\alpha(\lambda)
&=\frac{I_{33}(\lambda)-I_{34}(\lambda)}
        {I_{32}(\lambda)-I_{33}(\lambda)},\\
A(t,\lambda)&=1-\alpha t^{33},\\
N(t,\lambda)&=\alpha-t^{33}-66\alpha\lambda^{-1}t^{32},\\
R_\lambda(w)&=\frac{N(t,\lambda)}{\lambda A(t,\lambda)},\\
m(w)&=\frac{j_{34}(w)}{j_{33}(w)},\qquad
j_r(w)=\frac{J_r(\sqrt w)}{(\sqrt w)^r}.
\end{aligned}
\tag{3}
$$

Thus

$$
\widetilde v_B(E)
=\frac{\lambda^{34}}{I_{33}(\lambda)-I_{34}(\lambda)}
\left[A j_{34}-\frac N\lambda j_{33}\right].
\tag{4}
$$

The fixed-order Bessel asymptotic gives

$$
\alpha=\alpha_0+O(\lambda^{-1}),\qquad
\alpha'=O(\lambda^{-2}),\qquad \alpha_0=\frac{67}{65}.
\tag{5}
$$

Write \(A_t,N_t\) for derivatives in \(t\), and \(A_{\lambda|t},N_{\lambda|t}\) for derivatives in \(\lambda\) with \(t\) fixed. Define three explicit polynomials in \(t\):

$$
\begin{aligned}
J_\lambda(t)&=N_tA-NA_t,\\
H_\lambda(t)
&=A^2+tN^2-\lambda^{-1}\bigl[68NA+2tJ_\lambda\bigr],\\
K_\lambda(t)
&=-NA-2tJ_\lambda
+\lambda\bigl(N_{\lambda|t}A-NA_{\lambda|t}\bigr).
\end{aligned}
\tag{6}
$$

They have degrees at most \(64,67,66\), respectively. In particular, \(H_\lambda\) and \(K_\lambda\) are entirely explicit functions of \(\lambda,\alpha,\alpha'\).

At a positive window zero with \(A j_{33}\ne0\), use

$$
m=R,\qquad
w m'=\frac12-34m+\frac w2m^2.
\tag{7}
$$

A direct calculation gives

$$
m'-\partial_wR
=\frac{H_\lambda(t)}{2\lambda^2tA^2},
\qquad
\partial_\lambda R\big|_w
=\frac{K_\lambda(t)}{\lambda^2A^2}.
\tag{8}
$$

Consequently the zero velocity in the \(w\)-coordinate is

$$
w_n'(\lambda)=e_\lambda(t_n),
\qquad
e_\lambda(t)=\frac{2tK_\lambda(t)}{H_\lambda(t)}.
\tag{9}
$$

This identity extends across the only quotient exception, \(A=0=j_{33}\). Indeed, direct differentiation of (4) at that point gives

$$
w_n'
=\frac{2(2tA_t-\lambda A_{\lambda|t})}
       {N+2A_t/\lambda},
\tag{10}
$$

which is exactly the continuous value of (9). Thus (9) applies to every positive real zero.

The residue in the logarithmic derivative with respect to \(\gamma=B/a\) is

$$
r_{n,a}=-\frac{E_n'(\beta a)}d
=\frac{t_n-1-\lambda^{-1}e_\lambda(t_n)}d.
\tag{11}
$$

Equivalently, all residues are values of the one rational function

$$
\boxed{
r_\lambda(t)
=\frac{P_\lambda(t)}{dH_\lambda(t)},\qquad
P_\lambda(t)=(t-1)H_\lambda(t)-\frac{2t}{\lambda}K_\lambda(t),
}
\tag{12}
$$

whose numerator has degree at most 68.

## One sign change

For all sufficiently large \(\lambda\),

$$
H_\lambda(t)\ge c_0(1+t)^{67}>0
\qquad(t\ge0),
\tag{13}
$$

and

$$
\sup_{t\ge0}
\bigl(|e_\lambda(t)|+|e_\lambda'(t)|\bigr)\le C.
\tag{14}
$$

Here and below the constants are independent of \(a\). To prove (13), take the coefficientwise limit in (6):

$$
H_0(t)
=\bigl(1-\alpha_0t^{33}\bigr)^2
+t\bigl(\alpha_0-t^{33}\bigr)^2.
\tag{15}
$$

It is strictly positive for \(t\ge0\). At \(t=0\) its value is one; at \(t>0\), vanishing would force
\(t^{33}=\alpha_0^{-1}=\alpha_0\), which is impossible. Its degree is 67 and its leading coefficient is one. Therefore \(H_0(t)/(1+t)^{67}\) has a positive minimum on the compactified half-line. Coefficientwise \(O(\lambda^{-1})\) convergence now proves (13).

The coefficients of \(K_\lambda\) and its first derivative are uniformly bounded and its degree is at most 66. The quotient rule, together with (13), bounds both \(2tK_\lambda/H_\lambda\) and its derivative on the whole half-line. This proves (14), including the unbounded spectral region.

Define

$$
\chi_\lambda(t)=t-1-\lambda^{-1}e_\lambda(t).
\tag{16}
$$

Then \(\chi_\lambda(0)=-1\), \(\chi_\lambda(t)\to+\infty\), and
\(\chi_\lambda'(t)=1+O(\lambda^{-1})>0\) uniformly on \([0,\infty)\).
There is therefore exactly one zero \(\tau_\lambda>0\), with

$$
\tau_\lambda=1+O(\lambda^{-1}).
\tag{17}
$$

Set

$$
q_a=\frac{\beta(1+\tau_\lambda)-c}{d}
=\frac{93}{5}+O(a^{-1}),
\tag{18}
$$

and, for \(t\ne\tau_\lambda\), define

$$
\eta_\lambda(t)
=\frac{\chi_\lambda(t)}{t-\tau_\lambda}
=1-\frac{e_\lambda(t)-e_\lambda(\tau_\lambda)}
         {\lambda(t-\tau_\lambda)}.
\tag{19}
$$

At \(t=\tau_\lambda\), use the continuous value \(\chi_\lambda'(\tau_\lambda)\). The mean-value theorem and (14) give the uniform estimate

$$
\eta_\lambda(t)=1+O(\lambda^{-1})>0
\qquad(t\ge0).
\tag{20}
$$

If \(p_{n,a}\) is the target-coordinate location of the \(n\)-th positive window zero, put

$$
h_{n,a}=\frac1\beta\eta_\lambda(t_n).
\tag{21}
$$

The entire infinite residue sequence then has the exact factorization

$$
\boxed{
r_{n,a}=(p_{n,a}-q_a)h_{n,a},
\qquad
h_{n,a}=\beta^{-1}\bigl(1+O(a^{-1})\bigr)>0,
}
\tag{22}
$$

uniformly in \(n\). A zero with \(p_{n,a}=q_a\) simply has zero residue; the positive weight \(h_{n,a}\) is still defined by continuity.

This is an exact sign classification, not an approximation that replaces the actual residues by their leading large-\(a\) values.

## Positive Stieltjes function

Let \(\mathsf H_B(E)\) be the monic polynomial containing the two nonzero origin zeros and every nonreal window zero, with multiplicity. The existing theorem gives \(\deg\mathsf H_B=k\le68\), with \(k\) even, and

$$
\widetilde v_B(E)
=C(B)E\mathsf H_B(E)
\prod_{n\ge1}\left(1-\frac E{E_n(B)}\right).
\tag{23}
$$

Write

$$
L_a(\xi)=(ad)^{-k}\mathsf H_{\beta a}(a(c+d\xi)).
\tag{24}
$$

This is the finite exceptional-zero polynomial already used in the corrected transport. It is positive on the target \([-1,1]\) and on the retained source \(2<E\le\kappa a\).

Define the positive, generally infinite-mass measure

$$
\mu_a=\sum_{n\ge1}h_{n,a}\delta_{p_{n,a}},
\qquad
F_a(\xi)=\int\frac{d\mu_a(p)}{p-\xi}
=\sum_{n\ge1}\frac{h_{n,a}}{p_{n,a}-\xi}.
\tag{25}
$$

The global zero count gives

$$
p_{n,a}\asymp1+(n/a)^2,\qquad
\int\frac{d\mu_a(p)}{1+p}\le Ca.
\tag{26}
$$

Thus \(F_a\) is a well-defined Stieltjes function, locally uniformly off the real spectral support. On the source and target it is positive and \(O(a)\).

The regularized real part of the logarithmic derivative is

$$
\sum_{n\ge1}r_{n,a}
\left[\frac1{\xi-p_{n,a}}+\frac1{p_{n,a}+b}\right].
\tag{27}
$$

Substitute (22) before separating the summands. The exact scalar identity

$$
(p-q)\left[\frac1{\xi-p}+\frac1{p+b}\right]
=\frac{q-\xi}{p-\xi}-\frac{q+b}{p+b}
\tag{28}
$$

has absolutely summable right-hand terms. Therefore

$$
\boxed{
\ell_a(\xi)
=C_a+\frac{J_a(\xi)}{L_a(\xi)}
+(q_a-\xi)F_a(\xi),
\qquad \deg J_a\le k-1,
}
\tag{29}
$$

where

$$
C_a=a\frac{C'(\beta a)}{C(\beta a)}
-(q_a+b)F_a(-b),
\qquad
\frac{J_a(\xi)}{L_a(\xi)}
=a\frac{\partial_B\mathsf H_B(a(c+d\xi))}
         {\mathsf H_B(a(c+d\xi))}
\bigg|_{B=\beta a}.
\tag{30}
$$

The scalar \(C_a\) and the finite rational term are removed exactly by the eventual polynomial projection. Neither needs a separate exponential estimate. The factor \(q_a-\xi\) is positive and uniformly bounded above and below on both source and target.

Equation (29) is the promised conversion of the actual full signed real resolvent into one positive Stieltjes function. No real pole has been removed in making this conversion.

## Weighted Padé theorem

The following elementary form of the Markov–Padé mechanism includes the infinite-mass measure in (25).

Let \(\mu\) be a positive measure with infinite support contained in \([p_*,\infty)\), where \(p_*>1\), and suppose

$$
\int\frac{d\mu(p)}{1+p}<\infty.
\tag{31}
$$

Put \(F(z)=\int(p-z)^{-1}d\mu(p)\). Let \(\rho\) be any finite positive measure with full support on \([-1,1]\). For every integer \(m\ge0\), there is a unique pair of real polynomials

$$
Q_m\ \text{monic of degree }m,\qquad \deg A_m\le m,
\tag{32}
$$

satisfying

$$
\boxed{
\int_{-1}^1
\bigl[Q_m(x)F(x)-A_m(x)\bigr]P(x)\,d\rho(x)=0
\qquad(\deg P\le2m).
}
\tag{33}
$$

Every zero of \(Q_m\) is simple and lies in the interior of the convex hull of \(\operatorname{supp}\mu\), hence strictly to the right of \(1\).

There are exactly \(2m+1\) simple zeros \(x_{1,m},\ldots,x_{2m+1,m}\) of \(Q_mF-A_m\) in \((-1,1)\). Define

$$
W_m(z)=\prod_{j=1}^{2m+1}(z-x_{j,m}).
\tag{34}
$$

Then \(Q_m\) is the monic degree-\(m\) orthogonal polynomial for the positive measure \(d\mu/W_m\):

$$
\boxed{
\int Q_m(p)P(p)\frac{d\mu(p)}{W_m(p)}=0
\qquad(\deg P\le m-1).
}
\tag{35}
$$

Its exact approximation error is

$$
\boxed{
F(z)-\frac{A_m(z)}{Q_m(z)}
=\frac{W_m(z)}{Q_m(z)^2}
\int
\frac{Q_m(p)^2}{(p-z)W_m(p)}\,d\mu(p).
}
\tag{36}
$$

In particular,

$$
F(z)-A_m(z)/Q_m(z)<0
\qquad(z<-1).
\tag{37}
$$

The connection between multipoint Padé denominators and positive orthogonality is classical; see [Gonchar and López Lagomasino's primary paper](https://www.mathnet.ru/php/archive.phtml?jrnid=sm&option_lang=eng&paperid=2537&wshow=paper). The proof below supplies the exact weighted formulation and the noncompact, infinite-mass extension needed here; no convergence theorem for a compactly supported surrogate measure is being substituted.

### Existence and orthogonality

Before normalization, (33) is a homogeneous system of \(2m+1\) real linear equations in \(2m+2\) coefficients. It has a nonzero solution \((Q,A)\), with both degrees at most \(m\). The error \(E=QF-A\) cannot vanish identically: otherwise \(F\) would be rational, contrary to its positive measure having infinite support. Orthogonality against all degree-\(2m\) polynomials forces at least \(2m+1\) sign changes of \(E\) in \((-1,1)\).

Select \(2m+1\) such zeros and let \(W\) be their monic product. Since \(p>1\), \(W(p)>0\) on the spectral support. Polynomial interpolation at these target zeros gives the exact identity

$$
\frac{E(z)}{W(z)}
=\int\frac{Q(p)}{(p-z)W(p)}\,d\mu(p).
\tag{38}
$$

Here is a direct way to justify the identity despite infinite total mass. For each \(p\), interpolate the function \(Q(z)/(p-z)\) at the zeros of \(W\). Its interpolation error is
\(W(z)Q(p)/[W(p)(p-z)]\). The interpolating polynomial is a finite linear combination of values that are \(O((1+p)^{-1})\), so all terms can be integrated under (31). At the interpolation nodes \(QF=A\), and the interpolation polynomial of \(A\) is \(A\) itself. This proves (38) without separating divergent polynomial moments.

Along \(z=-R\), \(F(-R)\to0\) by dominated convergence using (31). Hence \(E(-R)=O(R^m)\) and
\(E(-R)/W(-R)=O(R^{-m-1})\).
The measure \(Q\,d\mu/W\) has finite absolute moments through order \(m\), because its largest required power is \(O((1+p)^{-1})\). Expanding its Cauchy transform at \(-\infty\) in (38) therefore shows that its first \(m\) moments vanish. This is (35).

If \(\deg Q<m\), one may take \(P=Q\) in (35), obtaining
\(\int Q^2\,d\mu/W=0\), a contradiction. Thus \(\deg Q=m\). Standard positivity now gives \(m\) simple real zeros in the interior of the convex hull of the support: otherwise multiplying \(Q\) by the polynomial of its sign-changing support zeros, of degree less than \(m\), contradicts (35). All needed integrals are finite by (31).

### Uniqueness and square

Normalize \(Q\) to be monic. If two normalized solutions existed, their difference would satisfy (33) with denominator degree less than \(m\). Repeating the preceding sign-change argument would contradict positivity. This proves uniqueness.

To obtain (36), multiply the integral in (38) by \(Q(z)\), then replace \(Q(z)\) by \(Q(p)\). The difference is the integral of \(Q(p)\) times
\((Q(p)-Q(z))/(p-z)\), a polynomial in \(p\) of degree at most \(m-1\), and vanishes by (35). The square integral converges absolutely: its integrand is \(O((1+p)^{-2})\,d\mu(p)\) at infinity.

For every real \(z<p_*\), the integral in (36) is strictly positive. On \((-1,1)\), \(Q_m\) has no zero. Thus (36) proves that the selected target zeros are simple and are the entire target zero set. For \(z<-1\), the odd-degree monic polynomial \(W_m(z)\) is negative, proving (37).

This also shows why the sign follows from the whole spectrum. Individual terms in a partial-fraction expansion with the new denominator can have alternating signs; their exact aggregate is the quadratic integral in (36).

## Exact transport implementation

Apply the theorem to \(F_a\) in (25) with the target weight

$$
\boxed{
d\rho_a(x)=L_a(x)(q_a-x)\,dx,\qquad -1\le x\le1.
}
\tag{39}
$$

This is a positive weight. More strongly, there are fixed constants \(0<c<C<\infty\) such that

$$
c\le L_a(x)(q_a-x)\le C
\qquad(-1\le x\le1)
\tag{40}
$$

for all sufficiently large \(a\). The origin factors lie near \(-b\); every nonreal zero is separated from the target by the earlier complete origin-contour theorem; their number is at most 66 and their target moduli are bounded. Hence each finite factor has uniform upper and lower bounds on the target.

Let \((Q_{m,a},A_{m,a})\) be the unique pair from (33) for this weight. Put

$$
D_{m,a}=L_aQ_{m,a},\qquad
n=m+k+1,\qquad
m\ge k+1.
\tag{41}
$$

Define

$$
B_{m,a}
=C_aL_aQ_{m,a}
+J_aQ_{m,a}
+L_a(\xi)(q_a-\xi)A_{m,a}(\xi).
\tag{42}
$$

This is a polynomial of degree at most \(n\). By (29),

$$
D_{m,a}\ell_a-B_{m,a}
=L_a(\xi)(q_a-\xi)
\bigl[Q_{m,a}F_a-A_{m,a}\bigr].
\tag{43}
$$

The right side is orthogonal, with ordinary Lebesgue measure on the target, to every polynomial of degree at most \(2m\). Since \(n\le2m\), ordinary Legendre projection therefore gives the exact identity

$$
\boxed{
\Pi_n(D_{m,a}\ell_a)=B_{m,a}.
}
\tag{44}
$$

Consequently the rational transport residual is precisely

$$
\boxed{
\begin{aligned}
\ell_a(\xi)
-\frac{\Pi_n(D_{m,a}\ell_a)(\xi)}{D_{m,a}(\xi)}
&=(q_a-\xi)
\left[F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}\right]\\
&=(q_a-\xi)\frac{W_{m,a}(\xi)}{Q_{m,a}(\xi)^2}
\int\frac{Q_{m,a}(p)^2}
{(p-\xi)W_{m,a}(p)}\,d\mu_a(p).
\end{aligned}
}
\tag{45}
$$

Thus the existing unweighted Legendre kernel implements the weighted Padé construction exactly. The exceptional degree \(k\le68\) is bounded, and the projection uses only one degree more than \(\deg D_{m,a}\).

Every zero of \(Q_{m,a}\) is real and greater than \(p_0=21/5\). Both source and target are therefore free of denominator zeros. On the retained source, \(\xi<-1\) and \(q_a-\xi>0\), so the complete residual in (45) is strictly negative.

The explicit actual-kernel transport is

$$
\boxed{
w^{\mathrm P}_J(E)
=\frac{\sqrt{E^2-J^2}}{ad}
\frac{D_{m,a}(\xi(E/a))}{q_{\beta,J}(E)}
\int_{y>2}
K_n(\xi(E/a),\xi(y/a))
\frac{q_{\beta,J}(y)}{D_{m,a}(\xi(y/a))}
\,d\sigma_J(y).
}
\tag{46}
$$

It has the same target support and source rows as the earlier construction. Its exact weighted moment identity holds for every polynomial of degree at most \(n\), and (45) is its exact raw logarithmic-derivative residual. The fixed source block \(E\le2\) remains in the full initialization and is treated by the already established low-source estimate.

## Amplitude and error interface

The new denominator has an elementary pointwise ratio bound. If \(u\in[-1,1]\), \(\xi\le-21/5\), and \(\zeta>21/5\), then

$$
0<\frac{\zeta-u}{\zeta-\xi}\le1.
\tag{47}
$$

Multiplying over the zeros of \(Q_{m,a}\) gives

$$
\boxed{
\left|\frac{Q_{m,a}(u)}{Q_{m,a}(\xi)}\right|\le1.
}
\tag{48}
$$

The same ratio for \(L_a\) is polynomially bounded in \(a\) on the retained source, as in the previous finite augmentation. Therefore (46) satisfies the unconditional coarse bound

$$
|w^{\mathrm P}_J(E)|
\le\operatorname{poly}(a)
\frac{\sqrt{E^2-J^2}}{ad\,|q_{\beta,J}(E)|}
\int_{y>2}
|K_n(\xi(E/a),\xi(y/a))|\,|q_{\beta,J}(y)|
\,d|\sigma_J|(y).
\tag{49}
$$

There is no additional exponential growth from the Padé denominator. The sharper ratio in (48), rather than its upper bound one, is the quantity that can improve the box potential. Equation (49) alone is not a proof of the required box margin at an arbitrarily chosen linear degree.

The exact error is also a positive variational quantity. Define

$$
\mathcal N_{m,a}
=\int Q_{m,a}(p)^2\frac{d\mu_a(p)}{W_{m,a}(p)}.
\tag{50}
$$

This is finite, and orthogonality gives

$$
\mathcal N_{m,a}
=\min_{\substack{P\text{ monic}\\\deg P=m}}
\int P(p)^2\frac{d\mu_a(p)}{W_{m,a}(p)}.
\tag{51}
$$

For \(\xi<-1\),

$$
0<
\left|
F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}
\right|
\le
\frac{|W_{m,a}(\xi)|}
     {Q_{m,a}(\xi)^2(p_0-\xi)}
\mathcal N_{m,a}.
\tag{52}
$$

Since all target interpolation nodes lie in \((-1,1)\),

$$
W_{m,a}(p)\ge(p-1)^{2m+1}\qquad(p\ge p_0).
\tag{53}
$$

Taking the trial polynomial \(P(p)=(p-p_0)^m\) in (51), and using (26), gives the elementary finite-\(a\) bound

$$
\mathcal N_{m,a}
\le\int\frac{d\mu_a(p)}{p-1}\le Ca.
\tag{54}
$$

Together with \(|Q_{m,a}(\xi)|\ge(p_0-\xi)^m\) and
\(|W_{m,a}(\xi)|\le(1-\xi)^{2m+1}\), this yields

$$
\boxed{
\left|
F_a(\xi)-\frac{A_{m,a}(\xi)}{Q_{m,a}(\xi)}
\right|
\le Ca
\left(\frac{1-\xi}{p_0-\xi}\right)^{2m+1},
\qquad \xi<-1.
}
\tag{55}
$$

This bound is uniform over the retained source. It is deliberately coarse; it does not exploit the spectral density, the actual interpolation-node distribution, or the denominator ratio in (48).

The precise next task is to control two compatible quantities for a common degree \(m=m(a)\): the source-to-target denominator potential from (48), and the positive quadratic error potential in (45) or (52). The whole real spectrum is now represented by one positive measure and one signed error formula. Any subsequent rate estimate can use that formula directly, without testing individual real poles or assuming a cancellation among them.
