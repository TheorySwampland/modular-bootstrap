# Global real zero and exact resolvent

The finite augmentation in (61) of [rational-energy.md](rational-energy.md) leaves an infinite real spectrum. This note controls that spectrum and proves an exact, convergent partial-fraction formula for its rational projection residual. There is no additional entire remainder. Every sufficiently distant real zero has negative velocity in \(B\); its logarithmic-derivative residue and its rational Legendre response are therefore both positive on the retained source. The bounded part of the real spectrum has a strictly smaller exponential rate.

The resulting full raw residual is eventually positive throughout \(2<E\le\kappa a\). Its exact exponential envelope is the previously identified far-pole limit. This supplies the analytic ingredient for the actual full-source energy calculation; the physical MWK remainder, actual-kernel replacement, cutoff, and anchor are handled in the companion energy argument.

The [entry](../ENTRY.md) was read in full. Only this new note is changed here. The proof uses the exact Bessel identities and finite exceptional-zero bound already established in [wide-zero.md](wide-zero.md) and [rational-pole.md](rational-pole.md).

## Coordinate

Fix the parameters of the rational construction:

$$
\beta=\frac9{25},\qquad
c=\frac{51}{200},\qquad
d=\frac1{40},\qquad
\kappa=\frac3{20},\qquad
\mu=\frac{23}{100},\qquad B=\beta a.
\tag{1}
$$

Use \(\xi=(E/a-c)/d\) for the target coordinate, and reserve \(t\) for the Bessel coordinate:

$$
\lambda=4\pi B,\qquad
w=16\pi^2B(E-B),\qquad
t=\frac w{\lambda^2}=\frac EB-1.
\tag{2}
$$

Set

$$
\begin{aligned}
j_r(w)&=\frac{J_r(\sqrt w)}{(\sqrt w)^r},&
\alpha(\lambda)&=\frac{I_{33}(\lambda)-I_{34}(\lambda)}
                       {I_{32}(\lambda)-I_{33}(\lambda)},\\
A(t,\lambda)&=1-\alpha t^{33},&
N(t,\lambda)&=\alpha-t^{33}-66\alpha\lambda^{-1}t^{32},\\
R_\lambda(w)&=\frac{N(t,\lambda)}{\lambda A(t,\lambda)},&
m(w)&=\frac{j_{34}(w)}{j_{33}(w)}.
\end{aligned}
\tag{3}
$$

Here \(j_r\) is entire, defined by its power series. The exact window formula is

$$
\frac{I_{33}(\lambda)-I_{34}(\lambda)}{\lambda^{34}}
\widetilde v_B(E)
=F_\lambda(w)
:=A(t,\lambda)j_{34}(w)
-\frac{N(t,\lambda)}{\lambda}j_{33}(w).
\tag{4}
$$

The standard fixed-order expansion, with differentiated error, gives

$$
\alpha=\frac{67}{65}+O(\lambda^{-1}),\qquad
\alpha'=O(\lambda^{-2}).
\tag{5}
$$

If \(b_n=j_{33,n}^2\), the Bessel product gives

$$
m(w)=2\sum_{n\ge1}\frac1{b_n-w},\qquad
w m'(w)=\frac12-34m(w)+\frac w2m(w)^2.
\tag{6}
$$

These are the product and recurrence identities used in the earlier local theorem. The underlying product and large-zero asymptotic are recorded in [DLMF §10.21](https://dlmf.nist.gov/10.21).

## Positive real zero

For all sufficiently large \(B\), every zero of \(\widetilde v_B\) with \(E>B\) is simple. If \(w_n(\lambda)\) is such a zero in the \(w\)-coordinate, then

$$
\boxed{
|w_n'(\lambda)|\le C
\quad\text{uniformly in \(n\) and large \(\lambda\)}.
}
\tag{7}
$$

In physical coordinates this says

$$
\boxed{
E_n'(B)=1-t_n+O(\lambda^{-1}),
\qquad t_n=\frac{E_n(B)}B-1,
}
\tag{8}
$$

uniformly over the entire infinite positive spectrum. Moreover, \(w_n'(\lambda)<0\) whenever \(t_n\ge2\), so

$$
E_n'(B)<1-t_n\le-1
\qquad(E_n(B)\ge3B).
\tag{9}
$$

To prove these statements, first use the existing local theorem on \(0<w\le2\lambda^2/3\). It proves simplicity and (7) there. It remains to cover a compact middle region and the infinite outer region.

On \(1/2\le t\le2\), the limiting polynomials

$$
A_0(t)=1-\frac{67}{65}t^{33},\qquad
N_0(t)=\frac{67}{65}-t^{33}
\tag{10}
$$

have no common real zero. Consequently

$$
A^2+tN^2\ge c_1>0
\qquad(1/2\le t\le2)
\tag{11}
$$

for all sufficiently large \(\lambda\). At a window zero for which \(A j_{33}\ne0\), one has \(m=R\), and (6) implies

$$
m'
=\frac{1-68R+wR^2}{2w}
\ge\frac{1+wR^2}{4w}
=\frac{A^2+tN^2}{4\lambda^2tA^2}.
\tag{12}
$$

The inequality is uniform even when \(A\) is small: the ratio of \(68|R|\) to \(1+wR^2\) is \(O(\lambda^{-1})\), uniformly over real \(R\), because \(w\ge\lambda^2/2\).

Writing subscripts \(t\) and \(\lambda|t\) for the indicated partial derivatives gives

$$
\partial_wR
=\frac{N_tA-NA_t}{\lambda^3A^2},
\tag{13}
$$

and, at fixed \(w\),

$$
\partial_\lambda R
=\frac{
-NA-2t(N_tA-NA_t)
+\lambda(N_{\lambda|t}A-NA_{\lambda|t})
}{\lambda^2A^2}.
\tag{14}
$$

All numerators in (13)–(14) are bounded on the compact \(t\)-interval. Equations (11)–(14) therefore yield

$$
\frac{|\partial_wR|}{m'}\le\frac C\lambda,\qquad
\left|\frac{\partial_\lambda R}{m'-\partial_wR}\right|\le C.
\tag{15}
$$

Thus \(f=m-R\) has positive derivative at every such zero, and implicit differentiation gives (7).

There is one division exception. The unique positive zero of \(A\) may coincide with a Bessel pole \(j_{33}=0\). At that point (4), rather than \(f\), must be differentiated. The no-common-zero argument for \(A,N\) gives \(N>c>0\) there for large \(\lambda\), and \(j_{33}'=-j_{34}/2\). Hence

$$
\partial_wF
=\left(\lambda^{-2}A_t+\frac{N}{2\lambda}\right)j_{34}\ne0.
\tag{16}
$$

Also \(\partial_\lambda F=(\partial_\lambda A|w)j_{34}\), with
\(\partial_\lambda A|w=66/\lambda+O(\lambda^{-2})\). Thus the exceptional zero is simple and still has \(|w_n'|\le C\). If \(A=0\) but \(j_{33}\ne0\), (4) is nonzero.

For the outer region \(t\ge2\), use the exact convergent expansion

$$
\begin{aligned}
R_\lambda(w)
={}&\frac1{\alpha\lambda}+\frac{66}{w}
-\frac{\alpha^2-1}{\alpha\lambda}
  \sum_{j\ge1}\alpha^{-j}t^{-33j}\\
&+\frac{66}{\lambda^2}
  \sum_{j\ge1}\alpha^{-j}t^{-(33j+1)}.
\end{aligned}
\tag{17}
$$

The geometric sums and their first derivatives show, uniformly for \(t\ge2\),

$$
\frac{c_2}{\lambda}\le R\le\frac{C_2}{\lambda},
\qquad
|\partial_wR|\le C\lambda^{-3}.
\tag{18}
$$

At a zero, (6) and \(w\ge2\lambda^2\) give \(m'\ge c_3\lambda^{-2}\). More precisely, \(m'\ge R^2/4\) for large \(\lambda\). Differentiating (17) at fixed \(w\) gives

$$
\partial_\lambda R
=-\frac1{\alpha\lambda^2}
+O(\lambda^{-3})
+O(\lambda^{-2}t^{-33}),
\tag{19}
$$

where the last term has an absolute coefficient bounded by a fixed multiple of
\(\sum_{j\ge1}(66j+1)\alpha^{-j}2^{-33(j-1)}\). Its leading factor \(2^{-33}\) makes it smaller than, for example, \(1/(4\alpha\lambda^2)\) once \(\lambda\) is large. Consequently

$$
\partial_\lambda R<-c_4\lambda^{-2},\qquad
m'-\partial_wR>c_5\lambda^{-2}.
\tag{20}
$$

This proves both (7) and \(w_n'<0\) in the outer region. Finally, from \(E=B+w/(4\pi\lambda)\),

$$
E_n'(B)=1-\frac{w_n}{\lambda^2}+\frac{w_n'}{\lambda},
\tag{21}
$$

which proves (8)–(9).

## Other real zero

For all sufficiently large \(B\), the complete real zero set below \(B\) consists of the forced zero \(E=0\) and the two simple origin zeros

$$
E_\pm(B)=\frac{9\pm\sqrt{33}}{8\pi}+O(B^{-1}).
\tag{22}
$$

There is no negative real zero. The local disk theorem already excludes \(w\le0\) with \(|w|\le2\lambda^2/3\). For
\(-2\lambda^2\le w\le-2\lambda^2/3\), put \(u=\sqrt{-w}/\lambda\). The uniform modified-Bessel asymptotic in [rational-pole.md](rational-pole.md) reduces the zero equation on the positive compact \(u\)-interval to

$$
P(u)=u^{67}-\frac{67}{65}u^{66}+\frac{67}{65}u-1.
\tag{23}
$$

All roots of \(P\) lie on the unit circle, and its only positive root is the triple root \(u=1\). Rouché's theorem gives exactly three window zeros near this point. The fixed-energy expansion identifies them as \(0,E_-,E_+\), with no other zero on the compact interval.

For \(w\le-2\lambda^2\), set \(r=-t\ge2\). Directly from (3),

$$
R_\lambda(w)
=\frac{\alpha+r^{33}-66\alpha\lambda^{-1}r^{32}}
       {\lambda(1+\alpha r^{33})}
\ge\frac{\alpha^{-1}-33/\lambda}{\lambda}.
\tag{24}
$$

On the other hand,

$$
m(w)
=\frac{I_{34}(\lambda\sqrt r)}
       {\lambda\sqrt r\,I_{33}(\lambda\sqrt r)}
<\frac1{\lambda\sqrt r}
\le\frac1{\sqrt2\,\lambda}.
\tag{25}
$$

The strict ratio bound \(I_{\nu+1}(x)<I_\nu(x)\), for \(x>0\) and \(\nu>-1/2\), follows from the positive integral representation: the ratio equals the expectation of the integration variable in \((-1,1)\). Since \(\alpha^{-1}\to65/67>1/\sqrt2\), (24)–(25) exclude every remaining negative \(w\).

The fixed-energy expansion is positive for any fixed \(E>2\) once \(B\) is large. Since there is no zero between \(E_+(B)\) and \(B\), it follows that

$$
\widetilde v_B(E)=v_B(E)>0
\qquad(2<E<B).
\tag{26}
$$

## Uniform count

Except for the interval containing the unique positive zero of \(A\), each complete interval \((b_n,b_{n+1})\) contains exactly one positive window zero. Indeed, \(m-R\) tends from \(-\infty\) to \(+\infty\) across that interval. Every zero has positive derivative by the preceding argument, so two zero crossings on the same pole-free interval are impossible. Splitting the exceptional interval at the pole of \(R\) changes the count by at most a fixed number; the coincidence in (16) also changes it by at most one.

The first interval and any incomplete endpoint interval have the same fixed bound. Consequently there is an absolute integer \(C\), independent of large \(B\), such that the ordered positive zero sequence satisfies

$$
b_{\max(1,n-C)}\le w_n(\lambda)\le b_{n+C},
\tag{27}
$$

with the finitely many initial lower bounds replaced by \(0\) when necessary. Since
\(b_n=\pi^2n^2+O(n+1)\), this gives

$$
\boxed{
w_n(\lambda)=\pi^2n^2+O(n+1)
}
\tag{28}
$$

uniformly in \(n\) and large \(\lambda\). In target coordinates

$$
p_{n,a}=\frac{E_n(\beta a)/a-c}{d}
=p_0+C_0(n/a)^2+O((n+1)/a^2),
\quad
p_0=\frac{21}{5},\quad C_0=\frac{125}{18}.
\tag{29}
$$

In particular,

$$
p_{n,a}\asymp1+(n/a)^2,\qquad
\sum_{n\ge1}\frac1{1+p_{n,a}}\le Ca.
\tag{30}
$$

Every fixed \(p_*>p_0\) has a window zero at distance \(O(a^{-1})\), and every fixed bounded interval contains \(O(a)\) zeros. The residue of the logarithmic derivative at a positive zero is

$$
r_{n,a}=-\frac{E_n'(\beta a)}d,\qquad
|r_{n,a}|\le C(1+p_{n,a}),
\tag{31}
$$

and

$$
r_{n,a}>1/d>0
\qquad(p_{n,a}>33).
\tag{32}
$$

Here \(p=33\) is exactly \(E=3B\). The bound (31) remains uniform for arbitrarily large \(n\), which is essential for summing the infinite resolvent.

## Genus-zero product

Let \(H_B(E)\) be the monic polynomial whose zeros are \(E_-(B),E_+(B)\) and every nonreal zero of \(\widetilde v_B\), counted with multiplicity. The preceding finite-pole theorem gives

$$
k:=\deg H_B\le68,\qquad k\ \text{even},
\tag{33}
$$

and every nonreal zero obeys \(|E-B|<2B\). For fixed \(B\), (4) is a polynomial combination of entire Bessel quotients. Thus

$$
|\widetilde v_B(E)|
\le C_B(1+|E|)^C\exp(C_B\sqrt{|E|}),
\tag{34}
$$

so its entire order is at most \(1/2\). Hadamard factorization below order one has a genus-zero product and a constant prefactor; see, for example, the primary proof in [Tao's factorization notes, Theorem 22](https://terrytao.wordpress.com/2020/12/23/246b-notes-1-zeroes-poles-and-factorisation-of-meromorphic-functions/). Therefore

$$
\boxed{
\widetilde v_B(E)=C(B)\,E\,H_B(E)
\prod_{n\ge1}\left(1-\frac E{E_n(B)}\right).
}
\tag{35}
$$

No exponential factor depending on \(E\) is allowed by the order bound. The product converges normally because of (28). The prefactor is
\(C(B)=\widetilde v_B'(0)/H_B(0)\ne0\).

The polynomial \(H_B\) has locally analytic coefficients in \(B\). Nonreal roots may collide with each other, but their cluster product remains analytic. They cannot cross the real axis: all real roots have just been proved simple, so a conjugate pair cannot reach one without creating multiplicity. The large-\(B\) bounds also prevent a root escaping to infinity in a fixed local \(B\)-interval.

Every positive zero is simple and hence locally analytic in \(B\). The velocity bound (8) and the count (28) imply that the differentiated logarithm of (35) converges locally uniformly in \(B,E\), away from its poles:

$$
\partial_B\log\widetilde v_B(E)
=\frac{C'(B)}{C(B)}
+\frac{\partial_BH_B(E)}{H_B(E)}
+\sum_{n\ge1}
\frac{E\,E_n'(B)}{E_n(B)(E_n(B)-E)}.
\tag{36}
$$

On every fixed local \(B,E\)-compact set, the \(n\)-th summand is \(O(n^{-2})\). This proves the derivative interchange directly and avoids an unspecified entire term in a Mittag-Leffler construction.

At \(B=\beta a\), define

$$
\ell_a(\xi)
=\left.
\partial_\gamma
\log\widetilde v_{\gamma a}(a(c+d\xi))
\right|_{\gamma=\beta}.
\tag{37}
$$

In target coordinates, (36) is the exact regularized resolvent

$$
\boxed{
\ell_a(\xi)
=a\frac{C'}C
+a\frac{\partial_BH_B(E)}{H_B(E)}
+\sum_{n\ge1}r_{n,a}
\left[
\frac1{\xi-p_{n,a}}+\frac1{p_{n,a}+c/d}
\right].
}
\tag{38}
$$

The second term in each bracket is necessary for convergence. Indeed, it equals \(-aE_n'/E_n\) after multiplication by \(r_{n,a}\), and combines with the pole term to reproduce (36).

## Exact rational residual

Use the actual zero factors of the finite augmentation:

$$
\begin{aligned}
M&=\lfloor\mu a\rfloor,&
D_a(\xi)&=\prod_{j=1}^M(p_{j,a}-\xi),\\
L_a(\xi)&=(ad)^{-k}H_{\beta a}(a(c+d\xi)),&
\widehat D_a&=D_aL_a,\qquad N=M+k.
\end{aligned}
\tag{39}
$$

Thus \(L_a\) is precisely the monic exceptional-zero polynomial in (58) of [rational-energy.md](rational-energy.md). It is positive on the retained source and target, and \(D_a\) is also positive there.

Let \(\Pi_N\) be ordinary Legendre projection of degree \(N\) on \([-1,1]\), and set

$$
\widehat{\mathscr L}_aF(\xi)
=F(\xi)-\frac{\Pi_N(\widehat D_aF)(\xi)}{\widehat D_a(\xi)}.
\tag{40}
$$

Multiplication by \(\widehat D_a\) turns every constant in (38) into a polynomial of degree at most \(N\). It also turns \((\partial_BH_B)/H_B\) into a polynomial of degree at most \(N-1\), and removes the first \(M\) positive poles. Therefore (38) gives the exact identity

$$
\boxed{
\widehat{\mathscr L}_a\ell_a(\xi)
=\sum_{n>M}
r_{n,a}\frac{\widehat D_a(p_{n,a})}{\widehat D_a(\xi)}
\left[
F_{p_{n,a}}(\xi)-\Pi_NF_{p_{n,a}}(\xi)
\right],
\qquad
F_p(\xi)=\frac1{\xi-p}.
}
\tag{41}
$$

There is no analytic remainder. This statement also covers multiple nonreal roots without assigning them individual velocities: the polynomial \(H_B\) removes their complete rational logarithmic derivative at once.

The derivation initially applies to the normally convergent regularized series on the target and any retained-source compact set. Projection has finite rank, so it commutes with that convergence. The next bound proves absolute uniform convergence of the resulting unregularized residual series over the whole retained source.

## Infinite-tail bound

Write a source point as \(\xi=-u=-\cosh g\). Throughout \(2<E\le\kappa a\), \(g\) lies in a fixed compact subinterval of \((0,\infty)\):

$$
\operatorname{arcosh}(21/5)\le g\le\operatorname{arcosh}(51/5).
\tag{42}
$$

The exact Christoffel-Darboux formula gives, for \(p>1\),

$$
F_p(-u)-\Pi_NF_p(-u)
=(-1)^N\frac{N+1}{u+p}
\left[P_{N+1}(u)Q_N(p)+P_N(u)Q_{N+1}(p)\right].
\tag{43}
$$

Every term in brackets is positive. Put
\(\varphi(p)=p+\sqrt{p^2-1}\). The positive integral representations give

$$
P_N(\cosh g)\le e^{Ng},\qquad
Q_N(p)=\int_0^\infty
\bigl(p+\sqrt{p^2-1}\cosh v\bigr)^{-N-1}\,dv.
\tag{44}
$$

For \(p\ge p_0>1\), the ratio \(\sqrt{p^2-1}/\varphi(p)\) is uniformly bounded below. Using \(\cosh v-1\ge v^2/2\) in (44) gives

$$
Q_N(p)\le
\frac{C}{\sqrt{N+1}}\varphi(p)^{-N-1}.
\tag{45}
$$

These standard integral representations are recorded in [DLMF §14.12](https://dlmf.nist.gov/14.12). Combining them with (43), uniformly over unbounded \(p\ge p_0\), yields

$$
\left|F_p(-u)-\Pi_NF_p(-u)\right|
\le
C\sqrt{N+1}\,
\frac{e^{Ng}}{(1+p)^2\varphi(p)^N}.
\tag{46}
$$

For \(p>p_{M,a}\), exact finite-product monotonicity gives

$$
\frac{d}{dp}\log\frac{|D_a(p)|}{\varphi(p)^M}
=\sum_{j=1}^M\frac1{p-p_{j,a}}
-\frac{M}{\sqrt{p^2-1}}>0.
\tag{47}
$$

The expression inside the logarithm tends to \(2^{-M}\), so

$$
\frac{|D_a(p)|}{\varphi(p)^M}\le2^{-M}.
\tag{48}
$$

All exceptional zeros have bounded target modulus: the nonreal bound gives \(|\zeta|<33\), while the two origin zeros are near \(-51/5\). Thus, uniformly in \(a\) and \(p\ge p_0\),

$$
\frac{|L_a(p)|}{\varphi(p)^k}\le C.
\tag{49}
$$

On the retained source, the two origin factors are at distance at least \(c/a\); all nonreal factors have a fixed positive separation by the earlier origin-contour theorem. Hence \(L_a(\xi)^{-1}\le\operatorname{poly}(a)\) there.

Equations (30)–(31), (46), and (48)–(49) now give the absolute, uniform bound

$$
\boxed{
\sum_{n>M}
\left|
r_{n,a}\frac{\widehat D_a(p_{n,a})}{\widehat D_a(\xi)}
\bigl[F_{p_{n,a}}-\Pi_NF_{p_{n,a}}\bigr](\xi)
\right|
\le
\operatorname{poly}(a)\,
\frac{2^{-M}e^{Mg}}{D_a(\xi)}.
}
\tag{50}
$$

The summable factor left after applying these inequalities is
\((1+p_{n,a})^{-1}\), whose sum is \(O(a)\). This controls the complete infinite spectrum; no truncation in \(n\), or bound valid only for fixed scaled poles, is being used.

## Sign and exact envelope

For every remaining positive pole \(p>p_{M,a}\), the sign of \(D_a(p)\) is \((-1)^M\). Also \(L_a(p)>0\): its two real origin factors and every conjugate pair are positive. Since \(N-M=k\) is even, (43) implies

$$
\frac{\widehat D_a(p)}{\widehat D_a(\xi)}
\bigl[F_p(\xi)-\Pi_NF_p(\xi)\bigr]>0
\qquad(2<E\le\kappa a).
\tag{51}
$$

In particular, every term in (41) with \(p>33\) is strictly positive by (32).

Define

$$
\begin{aligned}
V(\xi)&=\int_0^\mu\log(p_0+C_0v^2-\xi)\,dv,\\
W(p)&=\int_0^\mu\log(p-p_0-C_0v^2)\,dv,\\
\mathcal A(p)&=W(p)-\mu\operatorname{arcosh}p
\qquad(p>p_0+C_0\mu^2).
\end{aligned}
\tag{52}
$$

The global count (29) gives \(\log D_a(\xi)=aV(\xi)+O(1)\) uniformly on the source and target. At every fixed \(p\) to the right of the captured zeros, it also gives
\(\log|D_a(p)|=aW(p)+O(1)\).
The potential is strictly increasing:

$$
\mathcal A'(p)
=\int_0^\mu
\left[
\frac1{p-p_0-C_0v^2}
-\frac1{\sqrt{p^2-1}}
\right]dv>0,\qquad
\lim_{p\to\infty}\mathcal A(p)=-\mu\log2.
\tag{53}
$$

For the bounded part \(p_{M,a}<p\le33\), replace (48) by the sharper bound

$$
\frac{|D_a(p)|}{\varphi(p)^M}
\le\frac{|D_a(33)|}{\varphi(33)^M}
=\exp\{a\mathcal A(33)+O(1)\}.
\tag{54}
$$

There are only \(O(a)\) such poles and their residues are bounded. Therefore their entire signed contribution is at most

$$
\operatorname{poly}(a)\,
\frac{e^{Mg}}{D_a(\xi)L_a(\xi)}
e^{a\mathcal A(33)}.
\tag{55}
$$

Now choose any fixed \(p_*>33\). By (29), there is a real window zero \(p_{n(a),a}=p_*+O(a^{-1})\). Its residue is positive and bounded below, while \(L_a(p_{n(a),a})\) is bounded below by a fixed positive constant. The positive fixed-argument asymptotics of \(P_N,Q_N\), uniformly over the compact \(g\)-range (42), yield a lower bound for this single far term:

$$
\operatorname{poly}(a)^{-1}
\frac{e^{Mg}}{D_a(\xi)L_a(\xi)}
e^{a\mathcal A(p_*)}.
\tag{56}
$$

All the other far terms are positive. Because
\(\mathcal A(p_*)>\mathcal A(33)\), (56) dominates the whole bounded signed contribution (55), uniformly on the retained source. Consequently

$$
\boxed{
\widehat{\mathscr L}_a\ell_a(\xi)>0
\qquad(2<E\le\kappa a)
}
\tag{57}
$$

for all sufficiently large \(a\).

For every fixed \(x\in(0,\kappa]\), or uniformly on a compact subinterval of that range, (50) gives the upper rate and (56) gives a lower rate. Letting the fixed \(p_*\) tend to infinity after taking the asymptotic limit yields

$$
\boxed{
\lim_{a\to\infty}\frac1a
\log\widehat{\mathscr L}_a\ell_a(\xi(x))
=-V(\xi(x))+\mu g(x)-\mu\log2,
\qquad
g(x)=\operatorname{arcosh}\frac{c-x}{d}.
}
\tag{58}
$$

The same upper envelope is uniform down to the retained physical cutoff \(E=2\). The lower statement suffices uniformly near \(x=\kappa\), where the MWK source exponent is maximal.

Multiplying by the positive interior window and the denominator-one MWK density therefore gives the raw source rate

$$
S_\infty
=\Phi(\kappa)-V(\xi(\kappa))
+\mu g(\kappa)-\mu\log2,
\quad
\Phi(x)=4\pi\sqrt x
+4\pi\bigl(\sqrt{\beta(\beta-x)}-\beta\bigr).
\tag{59}
$$

After the standard derivative-window energy normalization, this is

$$
4\pi\beta+S_\infty
=8.15605023122\ldots
>4\pi\sqrt\beta.
\tag{60}
$$

Equation (60) is now supported by a noncancelling aggregate real-spectrum calculation, rather than by a selected pole or an absolute-value envelope. Applying it to the complete actual objective still uses the full-source and actual-kernel transfer stated in the companion argument. The proof here supplies the previously missing exact resolvent, uniform infinite-tail bound, and eventual source-wide sign.
