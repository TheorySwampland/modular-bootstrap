# Exterior sample Bessel estimate for the full response

The physical exterior samples of the complete accepted kernel satisfy a polynomial weighted square-sum bound in the actual shaped energy. Its weights are the energy-cell quadrature weights, with a fixed polynomial tail factor. Positivity controls the continuous observation norm; local analytic approximation transfers it to the samples without using the worst inverse norm in the final estimate.

This supplies a square-sum alternative to the absolute sample criterion in [response interpolation](response-interpolation.md). On every fixed macroscopic energy block, however, its diagonal coefficient norm has the same exponential rate as the absolute coefficient sum. Applying Cauchy–Schwarz alone therefore cannot produce an additional exponential Padé gain on that block. Such a gain would require an estimate retaining correlations between samples, or additional cancellation in the actual source coefficients.

The [entry](../ENTRY.md) was read in full. The inputs are the full-kernel positivity and coercivity bounds in [the shaped inverse](shaped-inverse.md), the actual node count in [the scalar branch calculation](scalar-branch-interpolation.md), and, only for the final two-sided coefficient comparison, the actual zero separation proved in [resolvent sampling](resolvent-sampling.md). No independent-kernel or arithmetic-free model is substituted. This new deduction has not received independent review.

## Statement

Let

$$
\begin{aligned}
\Omega_B
&=\left\{(e,j):e\ge |j|,\quad
\sqrt{e+j}+\sqrt{e-j}\le 2\sqrt B\right\},\\
P_B&=I+R_{\Omega_B},\qquad
Q_B(f)=\langle f,P_Bf\rangle,\qquad
F_J(E)=(Rf)_J(E),\\
\tau_J&=B+\frac{J^2}{4B}.
\end{aligned}
\tag{1}
$$

Here \(f\in L^2(\Omega_B,d\omega)\), \(d\omega_J(E)=dE/\sqrt{E^2-J^2}\), and \(R\) is the complete accepted kernel, including its continued arithmetic term and scalar rank term.

Let \(E_n=E_n(B)>B\) be the increasing simple positive zeros of the actual interior window, and put

$$
\Delta_n=E_{n+1}-E_n.
\tag{2}
$$

Fix \(0<\eta<1\) and \(p>3\). Define the exterior index set and weights by

$$
\begin{aligned}
\mathcal I_{B,\eta}
&=\left\{(J,n):J\in\mathbb Z,\ |J|\le\eta B,\ E_n\ge\tau_J\right\},\\
w_{J,n}^{(p)}
&=\left(\frac B{E_n}\right)^p
\frac{\Delta_n}{\sqrt{E_n^2-J^2}}.
\end{aligned}
\tag{3}
$$

There are \(C_{\eta,p}<\infty\) and \(B_0<\infty\) such that

$$
\boxed{
\sum_{(J,n)\in\mathcal I_{B,\eta}}
w_{J,n}^{(p)}|F_J(E_n)|^2
\le C_{\eta,p}B^5Q_B(f)
}
\qquad(B\ge B_0).
\tag{4}
$$

The power \(5\) is a convenient bound, not an optimal claim. In particular, when \(B=\beta a\) and the source rows satisfy \(|J|\le\kappa a\) with \(\kappa<\beta\), any fixed \(\eta\in(\kappa/\beta,1)\) covers those rows.

The condition \(E_n\ge\tau_J\) is essential to this proof. The first nonscalar samples can lie inside \(\Omega_B\); they retain their separate propagation cost and are not included in (4).

## Cell geometry

The uniform actual zero count gives

$$
E_n=B+\frac{n^2}{16B}
+O\left(\frac{n+1}{B}\right),
\tag{5}
$$

with a constant independent of large \(B\) and of \(n\). Thus

$$
E_n\asymp B+\frac{n^2}{B},\qquad
0<\Delta_n\le C\frac{n+1}{B}
\le C\sqrt{\frac{E_n}{B}},\qquad
\frac{\Delta_n}{E_n}\le\frac CB.
\tag{6}
$$

The upper bound for \(\Delta_n\) follows by subtracting the two estimates in (5); the error terms have size \(O((n+1)/B)\). No lower spacing bound is needed for (4).

For each \((J,n)\in\mathcal I_{B,\eta}\), use the right-hand cell

$$
I_{J,n}=[E_n,E_{n+1}].
\tag{7}
$$

Cells in one row have disjoint interiors, and the entire cell is in the physical exterior. For \(E\in I_{J,n}\), (6) and \(|J|\le\eta B\) give, uniformly,

$$
\left(\frac BE\right)^p\frac1{\sqrt{E^2-J^2}}
\asymp_{\eta,p}
\left(\frac B{E_n}\right)^p
\frac1{\sqrt{E_n^2-J^2}}.
\tag{8}
$$

Consequently \(w_{J,n}^{(p)}\) is comparable to the integral of this weighted reference measure on its actual cell.

## Continuous exterior observation

Extend \(f\) by zero into any rectangular band of cutoff \(W\ge2B\). Its quadratic energy remains \(Q_B(f)\). The accepted positivity estimate is

$$
\|P_Wf\|^2
\le\|P_W\|Q_B(f)
\le CW^3Q_B(f).
\tag{9}
$$

On the exterior of \(\Omega_B\), \(P_Wf=Rf\). Therefore, for every \(k\ge0\),

$$
\sum_J
\int_{\substack{2^kB\le E\le2^{k+1}B\\
(E,J)\notin\Omega_B}}
|F_J(E)|^2\,d\omega_J(E)
\le C(2^kB)^3Q_B(f).
\tag{10}
$$

In (10), the sum may be restricted to any collection of physical rows. This all-row observation estimate avoids a separate factor for the number of source rows.

## Local analytic transfer

Fix a Bernstein ellipse parameter \(\rho>1\), independent of \(B,J,n\), around the interval (7). By (6), every point \(z\) of this ellipse satisfies

$$
\operatorname{Re}z-|J|\ge c_\eta E_n,\qquad
|\operatorname{Im}z|\le C_\rho\Delta_n
\tag{11}
$$

for sufficiently large \(B\). In particular, the scalar square root has a consistent analytic branch there. Moreover,

$$
|\operatorname{Im}\sqrt{z\pm J}|
\le C_{\eta,\rho}\frac{\Delta_n}{\sqrt{E_n}}.
\tag{12}
$$

The shaped input obeys

$$
\sqrt{e+j}+\sqrt{e-j}\le2\sqrt B.
\tag{13}
$$

Equations (6), (12), and (13) show that the exponential factor of every denominator-\(m\) cosine term is bounded by

$$
\exp\left[
\frac{C_{\eta,\rho}}m
\frac{\sqrt B\,\Delta_n}{\sqrt{E_n}}
\right]
\le e^{C_{\eta,\rho}/m}.
\tag{14}
$$

The subtracted cosine product supplies the same \(m^{-2}\) summability used in the accepted full-kernel estimates. Its remaining dependence on \(B,E_n\) is polynomial. The continued arithmetic term is independent of output energy and has the accepted polynomial bound on these rows. The scalar term \(12\mathbf1_{J=0}\sqrt z\,M(f)\) is analytic on this ellipse and also has a polynomial bound times \(\|f\|\). Hence, for fixed constants \(C,d\),

$$
\sup_{\text{ellipse about }I_{J,n}}|F_J(z)|
\le C B^d(1+E_n)^d e^{CB}\sqrt{Q_B(f)}.
\tag{15}
$$

Here the sole exponential factor comes from the preliminary coercive inequality \(\|f\|\le e^{CB}\sqrt{Q_B(f)}\). It will be removed by approximation rather than included in the final sample bound.

Fix \(K>0\). Standard polynomial approximation on this fixed ellipse gives a polynomial \(q_{J,n}\), of degree at most

$$
N_n=\left\lceil C_1B+C_2\log(E_n/B)\right\rceil,
\tag{16}
$$

such that

$$
\sup_{I_{J,n}}|F_J-q_{J,n}|
\le \epsilon_n,\qquad
\epsilon_n=e^{-B}(E_n/B)^{-K}\sqrt{Q_B(f)}.
\tag{17}
$$

Constants \(C_1,C_2\) are fixed after \(\eta,\rho,K\) are fixed. To see (16) directly, the approximation remainder is at most the right-hand side of (15) times \(C_\rho\rho^{-N_n}\). The factor \(B^{2d}\) is absorbed by increasing \(C_1B\), and the remaining power of \(E_n/B\) is absorbed by \(C_2\log(E_n/B)\).

The Legendre endpoint inequality on an interval of length \(\Delta_n\) is

$$
|q_{J,n}(E_n)|^2
\le\frac{(N_n+1)^2}{\Delta_n}
\int_{I_{J,n}}|q_{J,n}(E)|^2\,dE.
\tag{18}
$$

Using (8), (17), and (18), one obtains

$$
\begin{aligned}
w_{J,n}^{(p)}|F_J(E_n)|^2
&\le C(N_n+1)^2
\int_{I_{J,n}}
\left(\frac BE\right)^p|F_J(E)|^2\,d\omega_J(E)\\
&\quad+C(N_n+1)^2w_{J,n}^{(p)}\epsilon_n^2.
\end{aligned}
\tag{19}
$$

The cells are disjoint in each row. On the dyadic energy block \(E\asymp2^kB\), their degrees satisfy \(N_n+1\le C(B+k+1)\). Summing the first term of (19) and applying (10) gives

$$
\begin{aligned}
&\sum_{(J,n)\in\mathcal I_{B,\eta}}
(N_n+1)^2
\int_{I_{J,n}}
\left(\frac BE\right)^p|F_J(E)|^2\,d\omega_J(E)\\
&\hspace{2cm}\le
CB^3Q_B(f)
\sum_{k\ge0}(B+k+1)^2\,2^{(3-p)k}
\le C_pB^5Q_B(f).
\end{aligned}
\tag{20}
$$

Cells meeting a dyadic endpoint are harmless: by (6), they lie in the union of at most two neighboring dyadic blocks. No repeated observation factor grows with \(B\).

For the error term, (8) and disjointness give

$$
\sum_{(J,n)\in\mathcal I_{B,\eta}}
(N_n+1)^2w_{J,n}^{(p)}\epsilon_n^2
\le C B^3e^{-2B}Q_B(f).
\tag{21}
$$

Indeed there are \(O(B)\) rows, while in each row the relevant integral is bounded by a constant times
\(\int_1^\infty(B+\log x+1)^2x^{-p-2K}\,dx/x\).
Equations (19)–(21) prove (4).

## Coefficient consequence

For any coefficient family supported on the exterior indices, define

$$
\mathcal C_{B,p}(c)^2
=\sum_{(J,n)\in\mathcal I_{B,\eta}}
\frac{|c_{J,n}|^2}{w_{J,n}^{(p)}}.
\tag{22}
$$

Whenever this is finite, Cauchy–Schwarz and (4) yield the full-response estimate

$$
\boxed{
\left|\sum_{(J,n)\in\mathcal I_{B,\eta}}
c_{J,n}(Rf)_J(E_n)\right|
\le C_{\eta,p}B^{5/2}\mathcal C_{B,p}(c)
\sqrt{Q_B(f)}.
}
\tag{23}
$$

Thus the exterior part of the exact interpolation identity has an inverse-free diagonal square-sum criterion. Its finite coordinates, scalar branch deficit, and any interior sample contribution must still be controlled separately. Formula (23) does not discard any of those terms.

## Exponential-rate comparison on a macroscopic block

Fix \(\Lambda>1\), and restrict the coefficient support to

$$
\mathcal I_{B,\eta,\Lambda}
=\{(J,n)\in\mathcal I_{B,\eta}:E_n\le\Lambda B\}.
\tag{24}
$$

The actual separation theorem supplies a positive lower bound for successive gaps in

$$
z_n=4\pi\sqrt{B(E_n-B)}.
\tag{25}
$$

It also supplies \(z_1\ge c>0\). Together with \(z_n\asymp n+1\), this implies

$$
\Delta_n
=\frac{(z_{n+1}-z_n)(z_{n+1}+z_n)}
{16\pi^2B}
\ge c\frac{n+1}{B}.
\tag{26}
$$

The distinction matters: (26) uses the proved phase/separation estimate, and does not follow from bounded counting discrepancy alone.

On (24), \(n\le C_\Lambda B\), there are \(O_{\eta,\Lambda}(B^2)\) indices, and (6), (26) imply

$$
c_{\eta,p,\Lambda}B^{-2}
\le w_{J,n}^{(p)}
\le C_{\eta,p,\Lambda}B^{-1},\qquad
\sum_{\mathcal I_{B,\eta,\Lambda}}w_{J,n}^{(p)}
\le C_{\eta,p,\Lambda}B.
\tag{27}
$$

Put

$$
\mathcal A_B(c)=
\sum_{\mathcal I_{B,\eta,\Lambda}}|c_{J,n}|.
\tag{28}
$$

The lower weight bound and Cauchy–Schwarz give the two-sided comparison

$$
\boxed{
cB^{-1/2}\mathcal A_B(c)
\le\mathcal C_{B,p}(c)
\le CB\,\mathcal A_B(c).
}
\tag{29}
$$

For coefficients on a single row, the lower prefactor in (29) can be replaced by a constant, since that row's total quadrature weight is bounded. For either version, the two norms have the same exponential rate in \(B\), and hence in \(a\) when \(B=\beta a\).

Multiplying either norm by the polynomial observation factors in the physical sample bound does not change this conclusion on (24). Therefore a generic diagonal square-sum estimate cannot improve an absolute coefficient estimate by \(e^{-ca}\), \(c>0\), on the \(O(a)\) relevant samples per row in a fixed macroscopic block.

This is a limitation of that norm replacement, not a lower bound on the actual signed contraction. An estimate of its true sample Gram, a restriction imposed by the physical response space, or cancellation making the actual coefficients smaller can still have an exponential effect. The infinite tail also requires its own quantitative source estimate; (29) is not an assertion about arbitrary families with unbounded effective support.
