# Cost of one scalar thermal projection lift

Date: 2026-09-23. The unweighted Lebesgue projection lift that adds the actual fixed thermal row \(v_{32,a/4}\), while retaining scalar ordinary degree \(\lfloor7a/10\rfloor\) and the square-root row, has a strictly positive relative reserve-cost rate. The proof keeps the actual adjacent-order window, proves that its high-degree coefficient does not cancel, and computes a nonzero residual amplitude at the inner shell endpoint. Thus this particular lift does not have decaying cost. The optimal reserve-weighted scalar correction is a different distance problem, specified at the end.

## Object and result

Use the actual source plus the prescribed ordinary and scalar rank profiles from [the surviving thermal moment theorem](spin-shell-thermal.md):
\[
f_a=n_a+r_a+q_a,\qquad
L=\lfloor7a/10\rfloor,\quad N=L+1,\quad C=a/4.
\]
Its actual thermal defect has the signed asymptotic
\[
\mathfrak d_a=\langle U,f_a\rangle
=-\exp\{Sa+o(a)\},\qquad
S=\frac{4\pi}{\sqrt{10}}+\pi\left(\sqrt{\frac35}-1\right),
\tag{1}
\]
where \(U_J(E)=v_{32,C}(E)\) on the shaped band. This is the source-specific conclusion for the actual already corrected profile; it is not a replacement by a scalar source moment.

Write
\[
\alpha=\frac{2001}{10000},\quad v_+=\frac{2499}{10000},
\quad I_a=(\alpha a,v_+a),\quad
h=\frac{249}{10000},\quad m=\frac9{40},\quad
E=a(m+ht).
\tag{2}
\]
Let \(v_a(E)=v_{32,C}(E)\) on this scalar interval, and let \(\Pi_a^+\) be the orthogonal projection in \(L^2(I_a,dE)\) onto
\[
W_a=\operatorname{span}\{1,E,\ldots,E^L,\sqrt E\}.
\]
Define the exact residual and the proposed thermal lift by
\[
\tau_a=(I-\Pi_a^+)v_a,\qquad
\mathcal T_a=\int_{I_a}\tau_a(E)^2\,dE,
\]
\[
\boxed{p^{\rm th}_{a,0}(E)
=-\frac{\mathfrak d_a}{\mathcal T_a}
E\tau_a(E)\mathbf1_{I_a}(E),\qquad
p^{\rm th}_{a,J}=0\quad(J\ne0).}
\tag{3}
\]
The theorem below proves \(\mathcal T_a>0\) for all sufficiently large a. Whenever it is positive, (3) preserves every ordinary row equation and the input square-root equation, and cancels the actual thermal defect exactly:
\[
\int w(E)p^{\rm th}_{a,0}(E)\,\frac{dE}{E}=0\quad(w\in W_a),
\qquad \langle U,p^{\rm th}_a\rangle=-\mathfrak d_a.
\tag{4}
\]
The numerator factor E implements the physical scalar reference measure. The scalar constant condition remains an ordinary mass equality. The output is a Hilbert numerator on the same open shell, with zero nonzero-spin components and no endpoint atom.

Set \(\theta=7/10\), \(A=1/10\), \(B=249/2500=4h\). Let \(s>0\) be the unique solution of
\[
\theta=\frac{\pi B\sinh s}{2\sqrt{A+B\cosh s}},
\qquad u=e^{-s},\qquad \chi=A+B\cosh s,
\]
\[
\Gamma(\theta)=\pi(\sqrt\chi-1)-\theta s,
\qquad \Delta_0=4\pi(\sqrt\alpha-\sqrt{1/10}).
\tag{5}
\]

**Theorem.** The relative cost of (3) has the exact asymptotic rate
\[
\boxed{\lim_{a\to\infty}\frac1a
\log\|p^{\rm th}_a/H_a\|_\infty
=S-\Gamma(7/10)-4\pi\sqrt\alpha
>\frac{489}{15625}>\frac3{100}.}
\tag{6}
\]
The bound concerns this unweighted projection profile. It neither proves a lower bound for every reserve-weighted correction nor determines the energy or spatial field after thermal matching. It also gives no explicit finite-a onset for the asymptotic inequality.

## Actual high-degree coefficient

On the scalar interval, \(X=1-4E/a=A-Bt\) ranges in \([1/2500,499/2500]\), strictly below the compact cutoff. The exact interior function is
\[
v_a(E)=\frac{P_{32}(X)-Q_{33}(X)}{d_{32}}
-\frac{P_{33}(X)-Q_{34}(X)}{d_{33}},
\]
\[
P_j(X)=X^{j/2}I_j(\pi a\sqrt X),\quad
Q_j(X)=X^{-j/2}I_j(\pi a\sqrt X),\quad
d_j=I_j(\pi a)-I_{j+1}(\pi a).
\tag{7}
\]
All orders in (7) are fixed; the entire continuation of this formula agrees with the physical window throughout \(I_a\). Its normalized Legendre coefficients are
\[
b_{a,k}=\frac{2k+1}{2}\int_{-1}^1
v_a(a(m+ht))P_k(t)\,dt.
\]
The exact derivative identities \(\partial_EP_j=-2\pi P_{j-1}\), \(\partial_EQ_j=-2\pi Q_{j+1}\), and \(P_{-j}=Q_j\) give, for \(k>33\),
\[
\partial_E^kv_a=(-2\pi)^k\mathcal D_{a,k}(X),
\]
\[
\boxed{\mathcal D_{a,k}(X)=
\frac{Q_{k-32}(X)-Q_{k+33}(X)}{d_{32}}
-\frac{Q_{k-33}(X)-Q_{k+34}(X)}{d_{33}}.}
\tag{8}
\]
In particular both compact-seed terms survive as shifted Q functions after differentiation. Rodrigues' formula, with vanishing boundary terms, yields
\[
\boxed{(-1)^kb_{a,k}=
\frac{(2k+1)(\pi ah)^k}{2k!}
\int_{-1}^1(1-t^2)^k\mathcal D_{a,k}(A-Bt)\,dt.}
\tag{9}
\]

Here is the noncancellation needed in (9). For \(\vartheta=k/a\) in a compact neighborhood of \(7/10\), put
\[
D_\vartheta(X)=\sqrt{\vartheta^2+\pi^2X},\quad
q_\vartheta(X)=\frac{\pi}{\vartheta+D_\vartheta(X)},\quad
F_\vartheta(X)=D_\vartheta(X)+\vartheta\log q_\vartheta(X).
\]
The uniform large-order expansion [DLMF 10.41.3 and 10.41.7](https://dlmf.nist.gov/10.41#ii), restricted to positive arguments in compact subsets, gives for each fixed integer c
\[
Q_{k+c}(X)=\frac{q_\vartheta(X)^c}
{\sqrt{2\pi a}\,D_\vartheta(X)^{1/2}}
e^{aF_\vartheta(X)}[1+O(a^{-1})].
\tag{10}
\]
This is uniform in the stated \(\vartheta,X\) ranges. The fixed-order expansion [DLMF 10.40.1](https://dlmf.nist.gov/10.40#i), through its first correction, gives
\[
d_j=\frac{2j+1}{2\pi a}
\frac{e^{\pi a}}{\sqrt{2\pi^2a}}[1+O(a^{-1})].
\tag{11}
\]
Both primary formulas were checked on 2026-09-23. The extra order retained in (11) is necessary because the leading terms cancel in the difference defining \(d_j\).

The positive common factor in (10)–(11) leaves exactly
\[
\mathcal A(q)=\frac{q^{-32}-q^{33}}{65}
-\frac{q^{-33}-q^{34}}{67}
=\frac{q^{-33}}{4355}
[65q^{67}-67q^{66}+67q-65].
\tag{12}
\]
On a fixed small neighborhood of \(\vartheta=7/10\), one has \(q_\vartheta(X)>1\) uniformly on the whole scalar shell. For example \(2/3\le\vartheta\le3/4\), \(X<1/5\), and \(\pi>3\) imply \(X+2\vartheta/\pi<1\); the positive root of \(Xq^2+(2\vartheta/\pi)q-1=0\) is therefore greater than one. For the bracket \(G(q)\) in (12),
\[
G(1)=G'(1)=0,\qquad
G''(q)=287430q^{64}(q-1)>0\quad(q>1).
\]
Thus \(\mathcal A(q)>0\), uniformly away from zero on the compact range in question. It follows that
\[
\mathcal D_{a,k}(X)=a\mathcal J_\vartheta(X)
e^{a(F_\vartheta(X)-\pi)}[1+O(a^{-1})],
\qquad \mathcal J_\vartheta(X)>0,
\tag{13}
\]
with a smooth positive prefactor. This proves noncancellation for the actual adjacent window; no individual Q term substitutes for it.

## Coefficient saddle and its tail

The integral phase in (9) is
\[
\Phi_\vartheta(t)=\vartheta\log(1-t^2)+F_\vartheta(A-Bt).
\]
It is strictly concave: the logarithmic term is strictly concave, while
\[
F_\vartheta'(X)=\frac{\pi^2}{2(\vartheta+D_\vartheta(X))}>0,
\qquad F_\vartheta''(X)<0.
\]
Its unique maximum lies in \((-1,0)\). Define \(s(\vartheta)>0\) by (5) with \(\theta\) replaced by \(\vartheta\), and set \(u(\vartheta)=e^{-s(\vartheta)}\). The right side of the saddle equation increases strictly from zero to infinity; its derivative has the sign of
\(2A\cosh s+B(\cosh^2s+1)>0\).
Direct substitution shows that the maximum is \(t=-u(\vartheta)\). At this point
\[
q_\vartheta(A+Bu)=\chi^{-1/2},\quad
D_\vartheta(A+Bu)=\pi\sqrt\chi-\vartheta,\quad
1-u^2=2u\sinh s.
\]
Consequently Stirling's formula and the Laplace expansion of (9), with (13), give
\[
\boxed{(-1)^kb_{a,k}
=aK(\vartheta)e^{a\Gamma(\vartheta)}[1+O(a^{-1})],
\qquad K(\vartheta)>0.}
\tag{14}
\]
The smooth prefactor K is bounded above and below on a fixed neighborhood of \(7/10\). The errors are uniform there: the strict interior maximum stays away from the endpoints, its second derivative stays negative, and the amplitudes in (13) have uniform smooth bounds. Outside any fixed small neighborhood of the maximum the phase has a uniform gap. Taylor expansion on that neighborhood and a Gaussian integral prove the stated Laplace error. No integral is evaluated numerically.

The rate also has the exact minimization formula
\[
\Gamma(\vartheta)=\min_{s\ge0}
\left\{\pi(\sqrt{A+B\cosh s}-1)-\vartheta s\right\},
\qquad \Gamma'(\vartheta)=-s(\vartheta).
\tag{15}
\]
Write \(\vartheta_N=N/a\) and \(B_{a,N}=(-1)^Nb_{a,N}>0\) for sufficiently large a. For every fixed \(K_0>0\), (14)–(15) imply, uniformly for integers \(0\le\ell\le K_0\log a\),
\[
\frac{(-1)^{N+\ell}b_{a,N+\ell}}{B_{a,N}}
=u(\vartheta_N)^\ell
\left[1+O\left(\frac{1+\ell^2}{a}\right)\right].
\tag{16}
\]

A bound on the entire remaining tail is needed for the endpoint below. On the Bernstein ellipse \(\rho=e^{s(\vartheta_N)}\), the exact positive power series of the fixed-order P and Q functions in (7) give
\[
\sup|v_a|\le C_1a^{3/2}
e^{\pi a(\sqrt{A+B\cosh s(\vartheta_N)}-1)}.
\]
The ellipse parameter stays in a fixed compact subset of \((1,\infty)\). Chebyshev coefficient bounds followed by Legendre orthogonality, as in the surviving-moment theorem, therefore yield
\[
\boxed{\frac{|b_{a,N+\ell}|}{B_{a,N}}
\le C_2a^{3/2}(1+\ell/a)u(\vartheta_N)^\ell
\qquad(\ell\ge0).}
\tag{17}
\]
This estimate uses an entire-function bound for fixed orders, not a large-order approximation outside its uniform range.

## Removing the square-root projection

Put \(z=m/h=750/83\) and \(r=z-\sqrt{z^2-1}\in(1/20,1/16)\). The exact coefficients from [the scalar rank lift](spin-shell-rank.md) obey
\[
\sqrt{z+t}=\sum_{k\ge0}c_kP_k(t),\quad
c_k=(-1)^{k-1}C_k,\quad C_k>0\ (k\ge1),
\]
\[
\frac18\frac{r^k}{k}\le C_k\le10\frac{r^k}{k}.
\tag{18}
\]
Its Rodrigues integral has the unique nondegenerate maximum \(t=-r\), by the identity
\[
r-\frac{1-t^2}{2(z+t)}=\frac{(t+r)^2}{2(z+t)}.
\]
Laplace's method in that positive integral gives
\[
C_k=K_g\frac{r^k}{k}[1+O(k^{-1})],\qquad K_g>0.
\tag{19}
\]
In particular \(C_{N+\ell}/C_N=r^\ell[1+O((1+\ell)/N)]\) on a logarithmic range, and (18) gives the global bound \(C_{N+\ell}/C_N\le80r^\ell\).

The polynomial residuals of v and g on the shell are
\[
v_a-\Pi_Lv_a=\sum_{k\ge N}b_{a,k}P_k(t),\qquad
\sqrt E-\Pi_L\sqrt E=\sqrt{ah}\sum_{k\ge N}c_kP_k(t).
\]
Thus the augmented residual is exactly
\[
\tau_a(a(m+ht))=\sum_{k\ge N}(b_{a,k}-\eta_ac_k)P_k(t),
\]
\[
\eta_a=
\frac{\sum_{k\ge N}b_{a,k}c_k/(2k+1)}
{\sum_{k\ge N}c_k^2/(2k+1)}.
\tag{20}
\]
The factor \(\sqrt{ah}\) has canceled in this expression for the projection coefficient.

All following infinite-sum limits are justified by splitting at \(\ell=K_0\log a\). On the first part, (16) and (19) are uniform. On the tail, (17) and the global bound after (19) apply; choose a fixed sufficiently large \(K_0\) so that the polynomial factor \(a^{3/2}\) is absorbed by \(u(\vartheta_N)^{K_0\log a}\). This controls endpoint sums, squared sums, and mixed covariance sums simultaneously. It avoids any unproved interchange over orders with \(k/a\to\infty\).

Let \(u=u(7/10)\). The resulting projection constant and residual coefficients are
\[
\eta_a=-\frac{B_{a,N}}{C_N}
\left[\frac{1-r^2}{1-ur}+o(1)\right],\qquad
\mathcal A_*:=\frac{1-r^2}{1-ur},
\]
\[
\frac{b_{a,N+\ell}-\eta_ac_{N+\ell}}
{(-1)^{N+\ell}B_{a,N}}
\longrightarrow u^\ell-\mathcal A_*r^\ell.
\tag{21}
\]
Here \(u>1/6>r\). To verify the first strict inequality without a saddle computation, evaluate the increasing right side of (5) at \(s=\log6\). It exceeds
\[
\frac{(157/50)(249/2500)(35/6)}{4(16/25)}
=\frac{91217}{128000}>\frac7{10},
\]
using \(A+B\cosh(\log6)=4071/10000<(16/25)^2\). Hence the actual saddle has \(s<\log6\).

Orthogonality, (20)–(21), and two elementary geometric sums give
\[
\boxed{\frac{\mathcal T_a}{(ah/N)B_{a,N}^2}
\longrightarrow
\sum_{\ell\ge0}(u^\ell-\mathcal A_*r^\ell)^2
=\frac{(u-r)^2}{(1-u^2)(1-ur)^2}>0.}
\tag{22}
\]
At the inner shell endpoint, \(P_k(-1)=(-1)^k\). The same justified sum gives the stronger endpoint conclusion
\[
\boxed{\frac{\tau_a(\alpha a)}{B_{a,N}}
\longrightarrow
\frac1{1-u}-\frac{\mathcal A_*}{1-r}
=\frac{u-r}{(1-u)(1-ur)}>0.}
\tag{23}
\]
The value means the continuous extension from the interior. Also \(\|\tau_a\|_{\infty,I_a}=O(B_{a,N})\), by the same absolute-sum estimates and \(|P_k|\le1\). In particular projecting away g does not remove the leading endpoint amplitude or change the exponential norm scale.

## Relative cost and a rational positive margin

Equations (14) and (22) give
\[
\frac1a\log B_{a,N}\longrightarrow\Gamma(7/10),\qquad
\frac1a\log\mathcal T_a\longrightarrow2\Gamma(7/10).
\]
On the scalar shell,
\[
H_{a,0}(E)=\frac{\epsilon_0}{(a+E+1)^{10}}
e^{4\pi\sqrt{aE}}.
\]
The denominator is polynomial in a uniformly on the shell. The upper bound \(\|\tau_a\|_\infty=O(B_{a,N})\), the lower reserve exponent \(4\pi\sqrt\alpha\), and the nonzero inner endpoint amplitude (23) imply
\[
\lim_{a\to\infty}\frac1a
\log\left\|\frac{E\tau_a(E)}{H_{a,0}(E)}\right\|_{\infty,I_a}
=\Gamma(7/10)-4\pi\sqrt\alpha.
\tag{24}
\]
For the lower bound it suffices to take the limit of the continuous quotient as \(E\downarrow\alpha a\). Assigning zero values at the endpoints does not change its essential supremum, because every interior neighborhood has positive reference measure. Combining (1), (3), (22) and (24) proves the equality in (6).

Its positive sign needs no numerical saddle evaluation. By (15), with \(\chi_6=4071/10000\),
\[
\Gamma(7/10)\le\pi(\sqrt{\chi_6}-1)-\frac7{10}\log6.
\]
Therefore the rate in (6) is at least
\[
-\Delta_0+\pi(\sqrt{3/5}-\sqrt{\chi_6})+\frac7{10}\log6.
\tag{25}
\]
The rational comparisons
\[
\sqrt{3/5}>\frac{1549}{2000},\quad
\sqrt{\chi_6}<\frac{6381}{10000},\quad
\pi>\frac{157}{50},\quad
\Delta_0<\frac{33}{20},\quad \log6>\frac{179}{100}
\]
give the strict lower bound
\[
-\frac{33}{20}
+\frac{157}{50}\left(\frac{1549}{2000}-\frac{6381}{10000}\right)
+\frac7{10}\frac{179}{100}
=\frac{489}{15625}>\frac3{100}.
\tag{26}
\]
For \(\Delta_0\), use \(\sqrt\alpha<44733/100000\), \(\sqrt{1/10}>31622/100000\), and \(\pi<22/7\). For the logarithm, the positive series \(\log x=2\sum_{j\ge0}[(x-1)/(x+1)]^{2j+1}/(2j+1)\) gives
\[
\log2>\frac23+\frac2{81}+\frac2{1215},\qquad
\log3>1+\frac1{12}+\frac1{80}+\frac1{448};
\]
their sum exceeds \(179/100\). These are exact arithmetic bounds, not decimal observations. A bounded replay is:

```sh
uv run --no-project python -B - <<'PY'
from fractions import Fraction as F
alpha, chi = F(2001, 10000), F(4071, 10000)
assert F(1549, 2000)**2 < F(3, 5)
assert F(6381, 10000)**2 > chi
assert F(44733, 100000)**2 > alpha
assert F(31622, 100000)**2 < F(1, 10)
assert 4*F(22, 7)*(F(44733, 100000)-F(31622, 100000)) < F(33, 20)
log_lower = F(2, 3)+F(2, 81)+F(2, 1215)+1+F(1, 12)+F(1, 80)+F(1, 448)
assert log_lower > F(179, 100)
margin = -F(33, 20)+F(157, 50)*(F(1549, 2000)-F(6381, 10000))+F(7, 10)*F(179, 100)
assert margin == F(489, 15625) > F(3, 100)
assert chi < F(16, 25)**2
assert F(157, 50)*F(249, 2500)*F(35, 6)/(4*F(16, 25)) == F(91217, 128000) > F(7, 10)
print("PASS: exact positive rate margin and endpoint noncancellation separation")
PY
```

## Remaining weighted problem

The density \(p^{\rm th}_{a,0}/E\) in (3) uniquely minimizes its unweighted \(L^2(I_a,dE)\) norm among densities preserving \(W_a\) and canceling \(\mathfrak d_a\). This follows from Cauchy–Schwarz in the orthogonal complement of \(W_a\). That variational statement does not minimize \(\|p/H\|_\infty\).

For the latter problem, define the exact positive capacity
\[
\mathfrak C_a=\inf_{w\in W_a}
\int_{I_a}\frac{H_{a,0}(E)}{E}|v_a(E)-w(E)|\,dE.
\tag{27}
\]
The independence proved by (22) makes this distance positive for all sufficiently large a. Hahn–Banach duality for the finite-dimensional annihilator gives
\[
\boxed{\inf_{p}\|p/H\|_\infty
=\frac{|\mathfrak d_a|}{\mathfrak C_a},}
\tag{28}
\]
where p is scalar, vanishes outside \(I_a\), preserves \(W_a\), and cancels the same actual defect. The finite measure in (27) is exactly \((H/E)dE\); a bounded dual density produces an admissible Hilbert numerator on this shell. Finite-dimensional closedness ensures positive distance, and the norm-preserving Hahn–Banach extension supplies a minimizing bounded density.

A strict negative asymptotic cost rate in (28) requires a sufficiently larger exponential capacity than the source rate S. The unweighted norm and endpoint calculation above do not determine that reserve-weighted distance. Thus the proved obstruction is precise: the canonical unweighted Riesz lift has growing relative cost, while an optimized weighted lift requires an additional quantitative approximation theorem for (27). Canceling this single thermal row would still not, by itself, certify the full inverse energy, the inverse-response row, or the actual spatial field.

## Review

An independent derivation checked the actual four-Q coefficient, the positive adjacent-order factor, the coefficient saddle and prefactor, the square-root projection constants, and the logarithmic tail argument. The completed note then passed that reviewer's full read-only regression, including the actual source-defect normalization, the inner-endpoint essential-supremum argument, the strict rational margin, and the weighted capacity and its attainment. The parent independently read the entire proof, checked the cited DLMF primary formulas, and replayed the embedded exact arithmetic. Both complete reviews passed without mathematical corrections.

The embedded `Fraction` replay was executed successfully; it verifies the finite rational inequalities, rather than the analytic source theorem or asymptotic expansions. No source integral, numerical quadrature, parameter scan or inverse computation was performed. Promotion changed only local links and added this review record. The unweighted projection obstruction and the unresolved reserve-weighted problem remain explicitly separate.
