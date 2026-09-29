# Independent angular closure and coupled-seed review

Date: 2026-09-29. Starting revision: `e3758ec`. The unit [entry](../../../ENTRY.md) and [problem](../../../input/problem.md) were reread. This review independently checks the proposed angular-measure closure and excludes one explicit normalized coupled seed. Both conclusions concern a functional family, not the target spectral class or a new bound on κ.

## Angular support lemma

The signed-measure step needed for the new closure is valid without an eventual-sign hypothesis.

**Lemma.** Let \(\sigma\) be a finite real signed measure on \([0,1]\). If its moments satisfy

\[
\left|\int x^n\,d\sigma(x)\right|\le C(1+n)^M r^n
\qquad(n\ge0),\qquad 0<r<1,
\tag{1}
\]

then \(\sigma\) is supported on \([0,r]\). A bound holding only for sufficiently large integer \(n\) gives the same conclusion.

**Proof.** Write \(m_n=\int x^n d\sigma(x)\). The series

\[
C(z)=\sum_{n\ge0}m_n z^{-n-1}
\tag{2}
\]

converges locally uniformly and defines a holomorphic function on \(|z|>r\). On \(|z|>1\), geometric-series integration gives \(C(z)=\int(z-x)^{-1}d\sigma(x)\). The identity theorem extends this equality to the portions of the upper and lower half-planes with \(|z|>r\). All coefficients are real, so \(C(x)\) is real for real \(x>r\).

Take \(r<a<b\), choosing the endpoints not to be atoms of \(\sigma\). The elementary signed Stieltjes inversion formula gives

\[
\sigma((a,b))
=-\lim_{\epsilon\downarrow0}\frac1\pi
\int_a^b\operatorname{Im} C(x+i\epsilon)\,dx.
\tag{3}
\]

For completeness, inserting the integral representation makes the integrand the Poisson kernel \(\epsilon/[(x-s)^2+\epsilon^2]\); its integral over \((a,b)\), divided by \(\pi\), tends to the interval indicator, with the usual half-values at endpoints. It is bounded by one, so dominated convergence against \(|\sigma|\) proves (3) for a signed measure. Holomorphy and reality of \(C\) across the compact interval \([a,b]\) imply \(\operatorname{Im}C(x+i\epsilon)=O(\epsilon)\) uniformly there. Thus (3) vanishes. Such intervals prove that \(\sigma\) vanishes on \((r,\infty)\), including any putative atom at one. Its support lies in \([0,r]\). Changing finitely many bounds in (1) only enlarges \(C\). ∎

## Application to an angular measure

Use rotated momenta \(u,v\), so \(E=(u^2+v^2)/2\), \(J=uv\), and the Fourier convention \(e^{-2\pi i(uU+vV)}\). Suppose

\[
G(u,v)=e^{-\pi t(u^2+v^2)}\psi(uv),\qquad
\psi(J)=\int e^{2\pi i\nu J}\,d\mu(\nu),\qquad t>0,
\tag{4}
\]

where \(\mu\) is a finite even real signed measure with all absolute polynomial moments. Assume \(\psi\ge0\), \(\psi(n)=0\) for every integer \(n\), and that \(F=\widehat G\) is nonnegative at every integer-spin label above some finite energy threshold.

The previously proved [transverse Poisson bound](../../signed-angular-repair/transverse-poisson.md) implies

\[
|F(0,\sqrt{2E})|\le C'(1+\sqrt E)e^{-2\pi tE}
\tag{5}
\]

for large \(E\). The [exact angular Gaussian transform](../../signed-angular-repair/nonperiodic-seed/REPORT.md) gives

\[
F(0,\sqrt{2E})
=\int b(\nu)e^{-k(\nu)E}\,d\mu(\nu),\quad
b(\nu)=(t^2+\nu^2)^{-1/2},\quad
k(\nu)=\frac{2\pi t}{t^2+\nu^2}.
\tag{6}
\]

Push the finite real measure \(b\mu\) forward under \(x=e^{-k(\nu)}\). Its moments are (6) at integer \(E=n\). The lemma, with \(r=e^{-2\pi t}\), therefore restricts its support to \(x\le r\), equivalently to \(k\ge2\pi t\).

There is no cancellation gap in pulling this support restriction back to \(\mu\): both \(b\) and \(k\) are even, \(b\) is strictly positive at every finite frequency, and \(k\) is injective on \([0,\infty)\). Evenness of \(\mu\) means that the two aliases \(\nu\) and \(-\nu\) add instead of canceling. In more formal terms, first push \(\mu\) to \([0,\infty)\) under absolute value, where it determines \(\mu\) uniquely, and then use the injective map \(x=e^{-k}\). Consequently

\[
\operatorname{supp}\mu\subseteq
\begin{cases}
[-\sqrt{1-t^2},\sqrt{1-t^2}],&0<t<1,\\
\{0\},&t=1,\\
\varnothing,&t>1.
\end{cases}
\tag{7}
\]

For \(t\ge1\), \(\psi(0)=0\) already forces \(\mu=0\). The remaining case has support in \([-R,R]\) with \(R<1\).

Since \(\psi\) is nonnegative and differentiable, each integer zero is a local minimum, and \(\psi'(n)=0\). Hence all Fourier coefficients of both circle measures

\[
\pi_*\mu,\qquad \pi_*(\nu\mu),\qquad
\pi:\mathbb R\longrightarrow\mathbb R/\mathbb Z,
\tag{8}
\]

vanish. Fourier uniqueness for finite measures on the circle gives that both measures are zero. This uniqueness follows, for example, by density of trigonometric polynomials in continuous functions on the circle.

Here is the alias argument including endpoints. On the measurable circle representative \(x\in[0,1)\), define \(\mu_+\) from the restriction of \(\mu\) to \([0,1)\), and define \(\mu_-\) by transporting its restriction to \((-1,0)\) through \(\nu\mapsto\nu+1\). There are no atoms at \(\pm1\), because \(R<1\). Equation (8) says, as signed measures,

\[
\mu_++\mu_-=0,
\qquad x\mu_++(x-1)\mu_-=0.
\tag{9}
\]

Multiplying the first equality by the bounded function \(x\) and subtracting the second gives \(\mu_-=0\), and then \(\mu_+=0\). Thus \(\mu=0\).

**Review verdict.** The proposed closure is correct under the displayed hypotheses. Every nonzero nonnegative T-null seed of the separable form (4) has negative Fourier action on an admissible integer-spin label above every finite energy threshold, for every \(t>0\). Unbounded tails with infinitely many sign changes do not escape the theorem. Nonnegativity of the total seed is essential to the derivative-zero argument; evenness of the angular measure is essential to the simple no-cancellation pullback used here. No uniformity in charge-dependent parameters is required, because the argument holds at each fixed charge.

One can also handle a real nonnegative \(\psi\) represented by a finite Hermitian complex measure with the same moment condition. Replace it by \(\psi_{\rm e}(J)=[\psi(J)+\psi(-J)]/2\). This preserves nonnegativity, nontriviality, and the integer zeros, and its representing measure is even and real. Its transformed action is the average of the original actions at \(J\) and \(-J\). Thus assumed global nonnegativity passes to this average and contradicts the result above. This extension does not impose parity on the spectrum.

## Normalized coupled seed

Consider the proposed nonseparable construction, with \(t,\beta>0\),

\[
H(v)=v^4e^{-\pi\beta v^2},\qquad
Z_t(v)=\frac{1-e^{-\pi v^2/t}}{2\sqrt t},\qquad
G(u,v)=e^{-\pi tu^2}H(v)\frac{\sin^2(\pi uv)}{Z_t(v)}.
\tag{10}
\]

The value on \(v=0\) is defined by smooth continuation. This is a nonnegative Schwartz seed, it vanishes at integer spin, and its \(u\)-marginal is exactly \(H(v)\). The marginal can therefore evade the preceding scalar-tail obstruction. However, the complete joint Fourier transform cannot be nonnegative above any finite gap. The same is true after the symmetry repair

\[
G_{\rm sym}(u,v)=\frac12[G(u,v)+G(v,u)].
\tag{11}
\]

Write

\[
Q(v)=\frac{v^4e^{-\pi\beta v^2}}{1-e^{-\pi v^2/t}}.
\tag{12}
\]

Integrating the Gaussian in \(u\) first gives the exact formula

\[
F(U,V)=\int_{\mathbb R}B_U(v)e^{-2\pi iVv}\,dv,
\quad
B_U(v)=Q(v)e^{-\pi U^2/t}
\left[1-e^{-\pi v^2/t}\cosh\!\left(\frac{2\pi Uv}{t}\right)\right].
\tag{13}
\]

The apparent singularity of \(Q\) at zero is removable. Its nearest poles below the real axis are

\[
z=\sqrt t(1-i),\qquad -\overline z=\sqrt t(-1-i),
\tag{14}
\]

and the next poles below the axis have imaginary part \(-\sqrt{2t}\). At any nonzero pole \(w\),

\[
\operatorname{Res}_{v=w}Q(v)
=\frac{t}{2\pi}w^3e^{-\pi\beta w^2},
\]

so, as \(U\to0\),

\[
\operatorname{Res}_{v=z} B_U(v)
=C_{t,\beta}U^2+O(U^4),\qquad
C_{t,\beta}=-\frac\pi t z^5e^{-\pi\beta z^2}
=4\pi t^{3/2}(1-i)e^{2\pi i\beta t}\ne0.
\tag{15}
\]

The residue at \(-\overline z\) is the negative complex conjugate, because \(B_U\) is even and real on the real line.

Fix any integer \(j\ne0\), set \(U=j/y\), and let \(y\to+\infty\). Choose \(\eta\) strictly between \(\sqrt t\) and \(\sqrt{2t}\). Moving the integration contour in (13) to imaginary part \(-\eta\) crosses exactly the two poles in (14). Along that line, the Gaussian numerator of \(Q\) and the additional Gaussian in (13) give an integrable majorant uniformly for \(|U|\le1\); the denominator has no zero on the contour and tends to one at either end. The shifted integral is therefore \(O(e^{-2\pi\eta y})\). The clockwise contour contributes minus \(2\pi i\) times the residue sum. Substituting (15) yields

\[
\begin{aligned}
F(j/y,y)
={}&\frac{4\pi j^2}{y^2}e^{-2\pi\sqrt t\,y}
\operatorname{Im}\!\left(C_{t,\beta}e^{-2\pi i\sqrt t\,y}\right)\\
&+O\!\left(y^{-4}e^{-2\pi\sqrt t\,y}\right)
+O(e^{-2\pi\eta y}).
\end{aligned}
\tag{16}
\]

The leading coefficient is a nonzero sine wave with phase \(2\pi\beta t-\pi/4-2\pi\sqrt t\,y\). There are unbounded real sequences of \(y\) at which it is strictly negative and bounded away from zero after division by its amplitude. The errors in (16) are then smaller than the leading term. Every corresponding label has integer spin \(j\) and energy \((y^2+j^2/y^2)/2\to\infty\). Thus even a fixed nonzero spin detects infinitely many negative actions.

Symmetrization does not remove them. From (13), or directly from the Gaussian integral,

\[
F(U,V)=e^{-\pi U^2/t}\widehat Q(V)
-\int_{\mathbb R}Q(v)e^{-\pi(U-v)^2/t}\cos(2\pi Vv)\,dv.
\tag{17}
\]

On the real line, \(|Q(v)|\le C(1+|v|^4)e^{-\pi\beta v^2}\). Completing the square bounds the exchanged coefficient by

\[
|F(y,j/y)|
\le C_1e^{-\pi y^2/t}
+C_2(1+y^4)e^{-\pi\beta y^2/(1+\beta t)}.
\tag{18}
\]

It is Gaussian-small compared with the oscillatory exponential tail in (16). Therefore \(\widehat G_{\rm sym}(j/y,y)=[F(j/y,y)+F(y,j/y)]/2\) is negative on the same sufficiently large subsequence.

This coupled-family obstruction holds for every \(t,\beta>0\), including the broad-Gaussian regime \(t<1\). It uses neither a finite energy scan nor an assumption about spectral swapping. The normalization that prescribes one marginal introduces off-real poles; a nonzero fixed spin uncovers their oscillatory Fourier residue. The proof does not exclude other coupled constructions whose marginal normalization is entire or cancels these poles.

## Check boundary

The signed support lemma and the alias calculation are complete independent derivations and approve the parent's angular closure. The coupled calculation is an additional analytic result supplied for further independent review. No numerical sample is used to infer either asymptotic or global sign statement. No canonical result, archive, or κ bound is changed by this file.

A normalization diagnostic used `uv run --with mpmath python` at 75 decimal digits, evaluating (13) directly on the real line for \(t=1/4\), \(\beta=2\), \(j=1\). Quadrature on \([0,8]\), doubled by evenness, gave the following comparison with the exact contribution of the two nearest residues. The leading expansion (16) is not used in the residue column.

| \(y\) | Direct \(F(1/y,y)\) | Two nearest residues |
| --- | --- | --- |
| 10 | \(4.8785563377115\times10^{-15}\) | \(4.8786276421775\times10^{-15}\) |
| 11 | \(-1.7284636158328\times10^{-16}\) | \(-1.7284648586962\times10^{-16}\) |
| 12 | \(6.2277151002670\times10^{-18}\) | \(6.2277088804141\times10^{-18}\) |
| 13 | \(-2.2768495167482\times10^{-19}\) | \(-2.2768489806336\times10^{-19}\) |

This confirms the Fourier normalization and residue sign. The direct integral's omitted real tail is Gaussian-small for these parameters; the table is a diagnostic, not a certified interval calculation or the proof of an unbounded sign-changing sequence.

## Final report review

The completed [main report](REPORT.md), including its chirped example (13)–(18) and coupled summary (19)–(22), was read and independently checked. **Verdict: PASS.**

For the chirped seed, the inverse complex Gaussian has phase \(\theta-d\nu^2\), and multiplication by \(\sin^2(\pi J)\) gives precisely the half-density minus the two quarter-shifts. The shifted chirped envelope dominates the unchirped envelope because \(\pi^2/s>q\); its additive error estimate remains valid at cosine zeros. The displayed sequence therefore proves infinitely many sign changes. The choice \(s=\beta=\pi t/(16A)\) gives \(q=8\pi A/t\), a strict margin over the stated sufficient interchange threshold. Positivity, all integer zeros, the Gaussian momentum bound, and the complete vacuum sign are preserved.

For the coupled summary, \(\gamma>t\) absorbs the real factor \(v^4\) into the isotropic envelope of exponent \(t\). Direct differentiation of the Gaussian Fourier transform gives \(\widehat H(y)\sim\gamma^{-9/2}y^4e^{-\pi y^2/\gamma}\); symmetrization supplies exactly the additional factor \(1/2\) in the report. The inequality \(\gamma^2>1+\gamma t\) makes the opposite marginal's exponent \(\gamma/(1+\gamma t)\) strictly larger than \(1/\gamma\), while \(\gamma t<1\) makes the surviving scalar tail faster than the Poisson row bound. The example \((t,\gamma)=(1/4,2)\) satisfies all three inequalities. Equation (22) agrees with the complete contour derivation above, including its constant and both remainder terms.

The report author separately reviewed the coupled contour proof and reported agreement on the residue, downward-contour sign, uniform remainder, and exchanged Gaussian bound. Thus that additional analytic result has now received independent review. The final report consistently distinguishes the excluded functional classes from the spectral problem, makes no stronger claim for arbitrary coupled seeds, and asserts no new κ bound.
