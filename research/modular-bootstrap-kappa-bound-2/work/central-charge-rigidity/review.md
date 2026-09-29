# Independent review

The finite holomorphic rank obstruction and logarithmic primary counting law are valid under the exact spectrum assumptions in [the problem](../../input/problem.md). This review derives both statements independently. They constrain possible construction mechanisms; neither statement determines the optimal gap or excludes the required family when its holomorphic rank is infinite and its high energy levels move on their natural scale.

## Holomorphic rank

Write \(a=(c-1)/12>0\), and complexify the physical partition function by introducing \(w=-\bar\tau\in\mathbb H\):

\[
\mathcal Z(\tau,w)=\chi_0(\tau)\chi_0(w)+\sum_\alpha d_\alpha\chi_{h_\alpha}(\tau)\chi_{\bar h_\alpha}(w).
\]

This is holomorphic on \(\mathbb H^2\). Indeed, on a compact set with both imaginary parts at least \(\delta>0\), the absolute value of the primary series is bounded by a constant times \(\sum_\alpha d_\alpha e^{-2\pi\delta\Delta_\alpha}\). The factors \(\eta^{-1}\) are bounded on compact sets, and the remaining shifts only change the constant. The assumed thermal summability therefore gives normal convergence.

For \(\gamma=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)\), define

\[
\gamma^\#=\begin{pmatrix}A&-B\\-C&D\end{pmatrix}.
\]

Physical modular invariance extends to the holomorphic identity

\[
\mathcal Z(\gamma\tau,\gamma^\#w)=\mathcal Z(\tau,w).
\]

To justify this extension, the difference of the two sides is holomorphic and vanishes on \(w=-\bar\tau\). In local coordinates \(u=(\tau-w)/2\), \(v=(\tau+w)/(2i)\), this is an open subset of the real \((u,v)\) plane. The one variable identity theorem applied successively to the two coordinates implies local, hence global, vanishing. In particular, \(S\) acts on both variables, while \(T\) acts as \((\tau,w)\mapsto(\tau+1,w-1)\). Using the same \(T\) action on both variables would be incorrect.

Suppose the left section space

\[
V=\operatorname{span}\{\mathcal Z(\mathord\cdot,w):w\in\mathbb H\}
\]

were finite dimensional. This includes every proposed finite separable holomorphic factorization \(\mathcal Z=\sum_{j=1}^r f_j(\tau)g_j(w)\). The preceding identity shows that composition with every modular transformation preserves \(V\), because

\[
\mathcal Z(\gamma\tau,w)=\mathcal Z(\tau,(\gamma^\#)^{-1}w).
\]

The vacuum belongs to \(V\). In fact,

\[
e^{-\pi ct/12}\mathcal Z(\tau,it)\longrightarrow\chi_0(\tau)
\]

uniformly on compact subsets of \(\mathbb H\). To see this explicitly, put \(B(t)=\prod_{m\ge1}(1-e^{-2\pi mt})^{-1}\). The normalized right primary character is \(B(t)e^{-2\pi t\bar h}\), while the normalized right vacuum character is \(B(t)(1-e^{-2\pi t})\to1\). For a fixed compact left set and fixed \(t_0>0\), the nonvacuum sum at \(t\ge t_0\) is at most its absolutely convergent mixed-temperature bound at \(t_0\), multiplied by \(B(t)e^{-\pi a(t-t_0)}\), since \(\bar h\ge a/2\). Finite dimensional subspaces of holomorphic functions are closed for compact convergence: evaluations at a suitable finite set of points recover their basis coefficients continuously. Thus the displayed limit lies in \(V\).

However, the modular orbit of this vacuum has infinite dimension. The standard eta transformation gives, for every integer \(n\),

\[
\eta(\tau)\chi_0(ST^n\tau)=e^{-\pi in/12}H(\tau+n),
\qquad
H(z)=(-iz)^{-1/2}\left[e^{\pi ia/z}-e^{\pi i(a-2)/z}\right].
\]

Any finite linear relation between these orbit functions is impossible. At \(\tau=-n+iy\), the corresponding term satisfies

\[
H(iy)=y^{-1/2}e^{\pi a/y}(1-e^{-2\pi/y})\longrightarrow+\infty,
\]

whereas every other term \(H(m-n+iy)\), \(m\ne n\), remains bounded as \(y\downarrow0\). Multiplication by the nonzero function \(\eta\) preserves a relation, so this limit forces its coefficient of the \(n\)-th term to vanish. Repeating for each term proves linear independence. It contradicts finite dimensionality of \(V\).

The boundary argument deliberately uses divergence rather than classifying the origin as an isolated essential singularity: the square root has a branch point, so the latter terminology would require qualification. The conclusion is that every target spectrum has infinite holomorphic separation rank. It applies to finite holomorphic character or block factorizations, including factorizations after multiplying by the separable nonvanishing factor \(\eta(\tau)\eta(w)\). It does not exclude finite formulas built from functions that themselves have infinite separation rank, nonholomorphic kernels, or infinite character sums. The exact pure spectrum assumptions provide the positivity and right primary weight gap used in the quantitative vacuum extraction. More generally, strictly positive individual right weights with suitable domination suffice; nonvacuum states of right weight zero would change the extracted function.

## Primary counting

Let

\[
P(s)=\sum_\alpha d_\alpha e^{-2\pi s\widehat E_\alpha},
\qquad
Q_a(s)=e^{2\pi as}(1-e^{-2\pi s})^2.
\]

The reduced thermal \(S\) identity is exactly

\[
P(s)=s^{-1}P(1/s)+s^{-1}Q_a(1/s)-Q_a(s).
\]

Purity gives \(\widehat E_\alpha\ge0\), so \(P(1/s)\le P(1)\) for \(s\le1\), even if a zero-energy primary exists. Therefore

\[
P(s)\sim s^{-1}e^{2\pi a/s}\qquad(s\downarrow0).
\]

Set \(L(t)=P(t/(2\pi))\) and \(A=4\pi^2a\). Thus \(\log L(t)=A/t+o(t^{-1})\). The following argument supplies the logarithmic Tauberian step without a regularity assumption on individual degeneracies.

For \(N(E)=\sum_{\widehat E_\alpha\le E}d_\alpha\), positivity gives \(N(E)\le e^{tE}L(t)\). Taking \(t=\sqrt{A/E}\) proves

\[
\limsup_{E\to\infty}\frac{\log N(E)}{\sqrt E}\le2\sqrt A.
\]

For the reverse bound, use the tilted probability measure assigning mass \(d_\alpha e^{-t\widehat E_\alpha}/L(t)\) to each primary energy. Fix \(0<\delta<1\). For sufficiently small fixed \(\epsilon>0\), the upper-tail Chernoff bound at \((1+\delta)A/t^2\) has logarithm at most

\[
\frac A t\left[\frac1{1-\epsilon}-1-\epsilon(1+\delta)\right]+o(t^{-1}),
\]

and the lower-tail bound at \((1-\delta)A/t^2\) has logarithm at most

\[
\frac A t\left[\frac1{1+\epsilon}-1+\epsilon(1-\delta)\right]+o(t^{-1}).
\]

Both square brackets are strictly negative. Consequently the tilted mass in that window tends to one exponentially fast in \(1/t\). Removing the Boltzmann factor on this window yields

\[
N((1+\delta)A/t^2)\ge e^{(1-\delta)A/t}L(t)(1-o(1)).
\]

After division by \(\sqrt{(1+\delta)A/t^2}\), this gives a lower limit at least \((2-\delta)\sqrt A/\sqrt{1+\delta}\). Letting \(\delta\downarrow0\) proves

\[
\boxed{\log N(E)\sim4\pi\sqrt{aE}.}
\]

This is a cumulative counting statement; it does not imply a pointwise density or a uniform asymptotic for the degeneracy of an individual level.

## Charge rigidity

List the primary energies with multiplicity in nondecreasing order as \(E_n(a)\). Inverting the preceding upper and lower bounds on \(N\), without assuming simple eigenvalues, gives

\[
E_n(a)\sim\frac{(\log n)^2}{16\pi^2a},
\qquad
\frac{E_n(a')}{E_n(a)}\longrightarrow\frac a{a'}.
\]

The orientation of the charge ratio matters: larger \(a\) means a denser spectrum and smaller energy at a fixed large ordinal index. Thus two different central charges cannot be related by bounded, or asymptotically sublinear, displacement of their ordered primary energies while preserving multiplicity. The conclusion also holds for a multiplicity-preserving matching whose relative energy displacement tends uniformly to zero outside finite energy sets, by directly squeezing the two counting functions. It does not obstruct a charge-dependent family with energy displacements proportional to the high energy levels.

If two primary counting measures on the common \((\widehat E,J)\) space differ by finite total variation, then \(|P_a(s)-P_{a'}(s)|\) is bounded by that variation for all \(s>0\). The proved small-\(s\) asymptotic forces \(a=a'\). For equal \(a\), the existing finite total variation modular rigidity theorem then forces equality of the measures. This final equal-charge step uses the previously established modular rigidity result; the counting argument alone only establishes equality of the charge.
