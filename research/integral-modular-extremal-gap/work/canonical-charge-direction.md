# Two obstructions to implementing a canonical charge increase

A canonical charge increase \(A>a\), however small, cannot be implemented by a common finite signed boost kernel. It also cannot be treated as a bounded perturbation in the canonical sampling norm used to prove [mixed-polar positivity](mixed-polar-positivity.md). Both statements concern actual finite tests or finite polar measures. Neither statement excludes positive canonical capacity at the new charge.

The [entry](../ENTRY.md) was reread in full. The fixed canonical signed representative is taken from [positive capacity](positive-capacity.md); the mixed-source construction is accepted without rederivation. The `physical_cell` helper supplied the scalar Fourier-zero obstruction and its quantitative form. The thermal norm obstruction below is a separate deduction. No independent review was performed.

## A common boost kernel cannot change the canonical charge

The canonical polar measure is
\[
v_a=\delta_{(-a,0)}
-\delta_{(1-a,1)}
-\delta_{(1-a,-1)}
+\delta_{(2-a,0)},\qquad a>2.
\tag{1}
\]
For a scalar negative energy \(E=-x\), use the coordinate
\[
s_x=\frac12\log x.
\tag{2}
\]
A Lorentz boost sends \(x\) to \(xe^{2t}\) or \(xe^{-2t}\). Consequently the compatible action of a common boost kernel on the scalar polar trace is convolution in \(s\), with the even part of the kernel when the two branches are compressed. Write \(\kappa\) for that effective kernel.

The scalar trace of (1) becomes
\[
\mu_a=\delta_{s_a}+\delta_{s_{a-2}}.
\tag{3}
\]
The boost preserves spin. It also preserves the nonnegative physical cone, so the primary part cannot cancel a residual measure at a negative scalar energy. Therefore a common-kernel implementation of a canonical charge change must satisfy
\[
\kappa*\mu_a=\lambda\mu_A,
\qquad \lambda\ne0.
\tag{4}
\]
Allowing the nonzero overall coefficient \(\lambda\) makes the obstruction stronger than the required unit-vacuum statement.

Define
\[
d_a=s_a-s_{a-2}
=\frac12\log\frac a{a-2},
\qquad
c_a=\frac{s_a+s_{a-2}}2.
\tag{5}
\]
With the Fourier convention \(e^{-i\xi s}\),
\[
\widehat\mu_a(\xi)
=2e^{-ic_a\xi}\cos(d_a\xi/2).
\tag{6}
\]
The function \(d_a\) is strictly decreasing, since
\[
d_a'=-\frac1{a(a-2)}.
\tag{7}
\]
For \(A>a\), evaluate (6) at
\[
\xi_*=\frac{\pi}{d_a}.
\tag{8}
\]
Then
\[
\widehat\mu_a(\xi_*)=0,
\qquad
|\widehat\mu_A(\xi_*)|
=2\cos\!\left(\frac{\pi d_A}{2d_a}\right)>0.
\tag{9}
\]
If \(\kappa\) is any finite signed measure, its Fourier transform is finite and continuous. Fourier transforming (4) and using (9) gives a contradiction. Thus:
\[
\boxed{
A>a>2
\ \Longrightarrow\
\text{no finite signed common boost kernel maps }v_a
\text{ to }\lambda v_A,\quad \lambda\ne0.
}
\tag{10}
\]
This includes positive boost averages, arbitrary finite signed corrections, and kernels of the form \(c\delta_0+\lambda_0w\). No positivity or normalization of \(\kappa\) is assumed.

The same point evaluation excludes compactly supported distribution kernels: their Fourier transforms are entire functions and hence finite at \(\xi_*\). A bounded Fourier multiplier is excluded as well. Away from the zeros of the denominator, its required value would be
\[
m(\xi)
=\lambda e^{-i(c_A-c_a)\xi}
\frac{\cos(d_A\xi/2)}{\cos(d_a\xi/2)}.
\tag{11}
\]
The denominator has a simple zero at \(\xi_*\), while the numerator is nonzero there. The quotient is therefore essentially unbounded in every neighborhood of that point.

There is also a quantitative separation. For every finite signed \(\kappa\),
\[
\boxed{
\|\kappa*\mu_a-\lambda\mu_A\|_{\rm TV}
\ge
2|\lambda|
\cos\!\left(\frac{\pi d_A}{2d_a}\right).
}
\tag{12}
\]
Indeed, the absolute value of a Fourier transform is bounded by total variation, and the transform of the first term vanishes at \(\xi_*\). The same lower bound applies to the scalar negative-energy residual before the change of coordinate.

For \(A=a+\delta\), \(a\to\infty\), and \(0<\delta=o(a)\), equation (7) gives
\[
1-\frac{d_A}{d_a}
=(1+o(1))\frac{\delta}{a}.
\]
Hence (12) becomes
\[
\|\kappa*\mu_a-\lambda\mu_A\|_{\rm TV}
\ge(\pi+o(1))|\lambda|\frac{\delta}{a}.
\tag{13}
\]
At fixed \(a,A\), this is a strictly positive distance from the whole finite signed convolution class, regardless of its kernel norm.

The compatible polar action is an explicit hypothesis. An independently assigned continuation of a noncompact operator need not satisfy the convolution identity (4), and is not covered. Nor does the argument exclude a general spin-dependent positive reweighting of the primary measure, followed by an independently constructed canonical correction.

## An upward charge change is unbounded in the old canonical norm

Fix the exactly canonical signed primary representative
\[
\xi_a=q_a\beta
\]
from [positive capacity](positive-capacity.md). It has a positive gap \(g_*>0\), all-temperature absolute convergence, and a compact negative part \(\xi_a^-\). It is eventually positive. The sampling norm is
\[
\mathcal N_a(f)=\int|f|\,d|\xi_a|.
\tag{14}
\]
For a canonical charge \(s>2\), write
\[
V_s(y)=e^{2\pi sy}(1-e^{-2\pi y})^2,
\qquad
b_s(f)=-\langle f,v_s\rangle.
\tag{15}
\]

Consider the actual finite radial crossing tests
\[
f_y(E,J)=e^{-2\pi yE}-y^{-1}e^{-2\pi E/y},
\qquad 0<y<1.
\tag{16}
\]
Their vacuum budgets are exactly
\[
b_s(f_y)=y^{-1}V_s(1/y)-V_s(y)
\sim y^{-1}e^{2\pi s/y}
\qquad(y\downarrow0).
\tag{17}
\]
For sufficiently small \(y\),
\[
y^{-1}e^{-2\pi(1/y-y)g_*}<1,
\tag{18}
\]
so \(0\le f_y(E,J)\le1\) throughout the support of \(\xi_a\). Exact canonical crossing and the Jordan decomposition then give
\[
\begin{aligned}
\mathcal N_a(f_y)
&=\int f_y\,d|\xi_a|\\
&=b_a(f_y)+2\int f_y\,d\xi_a^-\\
&=b_a(f_y)+O(1)
\sim y^{-1}e^{2\pi a/y}.
\end{aligned}
\tag{19}
\]
The \(O(1)\) term is bounded by \(2\|\xi_a^-\|_{\rm TV}\). Compactness of the negative part makes this quantity finite.

For every fixed \(A>a\), equations (17)–(19) imply
\[
\frac{b_A(f_y)}{\mathcal N_a(f_y)}
\sim e^{2\pi(A-a)/y}\longrightarrow\infty,
\tag{20}
\]
and likewise
\[
\frac{(b_A-b_a)(f_y)}{\mathcal N_a(f_y)}
\sim e^{2\pi(A-a)/y}\longrightarrow\infty.
\tag{21}
\]
Thus \(b_A\) and \(b_A-b_a\) are unbounded on the finite physical test space equipped with \(\mathcal N_a\). In particular, there is no estimate
\[
|(b_A-b_a)(f)|\le C(a,A)\mathcal N_a(f)
\tag{22}
\]
with finite \(C(a,A)\), even before asking that the constant vanish as \(A\downarrow a\).

The conclusion still applies to an asymptotic choice \(A-a=o(a)\): at each fixed charge with \(A>a\), the allowed finite tests include arbitrarily small \(y\). A small parameter change does not give a uniform perturbation estimate over this family.

There is an equivalent measure obstruction. No exactly canonical signed primary measure \(\eta_A\) at charge \(A>a\) can satisfy
\[
|\eta_A|\le M|\xi_a|
\tag{23}
\]
for a finite constant \(M\). If it did, exact crossing would give
\[
|b_A(f_y)|=\left|\int f_y\,d\eta_A\right|
\le M\mathcal N_a(f_y),
\]
contradicting (20). This excludes positive as well as signed bounded corrections relative to the old canonical magnitude.

More generally, the same thermal argument applies to a positive-gap envelope \(\omega\) whose thermal mass has rate at most \(a\):
\[
\limsup_{y\downarrow0}
y\log\!\left(\int e^{-2\pi yE}\,d\omega\right)
\le2\pi a.
\tag{24}
\]
Its \(L^1\) norm on the tests (16) is at most its thermal mass, whereas (17) has the strictly larger rate \(A\). A bounded multiplier of such an envelope cannot supply the target budget.

## Consequence for the positive direction

The common-kernel approach cannot convert the mixed polar datum into a canonical shifted vacuum, even after allowing signed finite corrections to the kernel. Separately, the old canonical sampling norm cannot justify a charge perturbation by continuity or by a small bounded-error estimate.

These are not negative capacity certificates. In particular, the tests in (16) are nonnegative on the retained primary support, and their new-charge budgets are large and positive. They expose a missing upper norm bound, rather than a violation of one-sided positivity.

A direct positive canonical construction at \(A>a\) remains possible. It must use a primary transformation beyond a common boost convolution, and any argument based on bounded density must employ an envelope with enough thermal growth for the new charge. The all-angular one-sided capacity inequality for such an envelope remains unproved here. No new canonical absolutely continuous spectrum or integrality transfer follows.
