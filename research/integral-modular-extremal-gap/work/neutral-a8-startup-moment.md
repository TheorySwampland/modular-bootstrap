# Growing-degree exterior moments at a = 8

The original exact corrected initializer at \(a=8\) has a positive degree-80 moment reserve on every first spin-opening cell outside its compact seed band. It also supports the growing degrees $k_j=2\lfloor41j/6\rfloor-2$ on row $|J|=j\ge6$, as proved below. Both statements hold for every candidate endpoint of energy length between \(1/2\) and one. The reserve exceeds \(10^{12}\), so each such cell admits the accepted positive integer moment design once its mass endpoint is chosen. The known negative pointwise edge layers do not prevent this moment result.

The entire exterior on the remaining rows \(|J|\le5\) is pointwise positive. Together with the certified positive annulus, this resolves the initial signed-cell positivity issue at degree 80. It does not certify the modular repairs after those replacements. In particular, no integer completion at \(a=8\) follows until a compatible full repair-error budget is proved.

The [entry](../ENTRY.md) was reread in full. The exact initializer and unknown correction are supplied by [neutral inverse at a = 8](neutral-seed-inverse-a8.md). The complete exterior bound is [neutral seed tail](neutral-seed-tail.md), and the integer moment interface is [quantitative lower bound](quantitative-lower.md). The new elementary interval computation is [neutral-a8-startup-moment.py](neutral-a8-startup-moment.py), with retained [output](neutral-a8-startup-moment.json). No charge scan, full inverse rerun, helper, or independent audit was used.

## Full exterior data

Set \(a=8\), \(C=72/25\), and use the conservative certified corrected seed variation \(V_*<2.946329\times10^{18}\). This includes the otherwise unknown exact inverse correction. Write

$$
b=2\pi\sqrt8,\qquad c=2\pi\sqrt6,\qquad
A=b\bigl(\sqrt{E+j}+\sqrt{E-j}\bigr),\qquad
M_{1/2}\le\sqrt{2C}\,V_*.
\tag{1}
$$

For the exact exterior numerator \(\rho_*\), every row and every physical energy satisfy

$$
|\rho_* -\rho^{(1)}|
\le36\pi\sqrt E\sqrt{2C}\,V_*
+4(\zeta(2)-1)A^2\cosh(A/2),
\quad
\rho^{(1)}=2D_8(E+j)D_8(E-j).
\tag{2}
$$

Both vacuum null factors remain in \(D_8(t)=\cosh(b\sqrt t)-\cosh(c\sqrt t)\). Equation (2) retains every arithmetic denominator. The affine source cancels the continued constants and the scalar rank exactly; no approximation to the actual correction is substituted.

## Rows already present in the compact band

For \(0\le j\le5\), the exterior starts at \(\tau_j(C)=C+j^2/(4C)\). Put \(E_C=C+25/(4C)\), \(x_*=E_C-5>0\), and \(A_*=2b\sqrt C\). The exact identity
\(D_8(t)=\tfrac12e^{b\sqrt t}(1-e^{-(b-c)\sqrt t})(1-e^{-(b+c)\sqrt t})\)
gives

$$
\frac{\rho^{(1)}}{e^A}\ge
\frac12(1-e^{-(b-c)\sqrt{x_*}})^2
(1-e^{-(b+c)\sqrt{x_*}})^2>0.08528.
\tag{3}
$$

Indeed both chiral arguments are at least \(x_*\) on these six exterior rows. The function \(\sqrt E e^{-A}\) decreases along each row, and \(A^2e^{-A/2}\) decreases for \(A>4\). Thus (2), divided by \(e^A\), is at most

$$
36\pi\sqrt{E_C}\sqrt{2C}V_*e^{-A_*}
+4(\zeta(2)-1)A_*^2e^{-A_*/2}<1.145\times10^{-5}.
\tag{4}
$$

Consequently \(\rho_*>0.085e^A\) throughout these exterior rows. Their annulus is already certified positive by the actual source-specific inverse application.

## A positive weighted edge comparison

Let \(j\ge6\), \(E=j+u^2\), and define the positive increasing numerator weight

$$
w_j(u)=e^{b\sqrt{2j+u^2}}\frac{\sinh(cu)}{cu},
\qquad \frac{\sinh(cu)}{cu}\bigg|_{u=0}=1.
\tag{5}
$$

The exact null factors in the large chiral argument, and the positive power-series inequality \(D_8(u^2)\ge4\pi^2u^2\sinh(cu)/(cu)\), show that

$$
\rho^{(1)}(j+u^2,j)\ge c_0u^2w_j(u),
\qquad
c_0=4\pi^2(1-e^{-(b-c)\sqrt{12}})
(1-e^{-(b+c)\sqrt{12}})>39.468.
\tag{6}
$$

For all \(u\ge0\), one has \(e^{bu/2}/[\sinh(cu)/(cu)]<3\). For \(u\le1/10\), use \(e^{b/20}<3\); for \(u\ge1/10\), use the upper bound \(2c/[e(c-b/2)(1-e^{-c/5})]<3\). Also \(A^2\le4b^2E\). These bounds reduce (2) to

$$
|\rho_* -\rho^{(1)}|\le\epsilon_j w_j(u),
\qquad
\epsilon_j=
36\pi\sqrt{2C}V_*\sqrt{j+1}\,e^{-8\pi\sqrt j}
+48(\zeta(2)-1)b^2j\,e^{-4\pi\sqrt j}.
\tag{7}
$$

The functions \(\sqrt E e^{-b\sqrt{E+j}}\) and \(Ee^{-b\sqrt{E+j}/2}\) decrease for \(E\ge j\ge6\). Each term in (7) decreases with \(j\). The retained interval calculation gives \(\epsilon_j\le\epsilon_6<3.887\times10^{-6}\). Thus a single finite comparison controls every row and arbitrarily large output energy.

The actual measure weight in the \(u\) coordinate is

$$
W_j(u)=\frac{2w_j(u)}{\sqrt{2j+u^2}}.
\tag{8}
$$

It is increasing: the exponential's logarithmic derivative dominates that of the denominator, and \(\sinh(cu)/(cu)\) is increasing. Equations (6)–(8) imply
\(d\mu_{*,j}\ge(c_0u^2-\epsilon_j)W_j(u)du\).

## Degree-80 cell reserve

Let \(p\ge0\) have degree at most \(k=80\) on \([0,h]\). The \(n=41\) point Gauss–Legendre rule integrates both \(p\) and \(up\) exactly, since their degrees are at most \(80\) and \(81=2n-1\). Its weights are positive. The first node is at least \(h/[n(n+1)]\): the bound \(|P_n'|\le n(n+1)/2\), together with \(|P_n(-1)|=1\), gives this after rescaling the first root to \([0,h]\). Hence the mean of \(u\) under \(p\,du\) is at least that node. Jensen's inequality gives

$$
\int_0^h u^2p\,du\ge
\frac{h^2}{n^2(n+1)^2}\int_0^h p\,du,
\qquad n=41,\ k=80.
\tag{9}
$$

Increasing weights preserve this lower bound: under the probability measure proportional to \(p\,du\), \(u^2\) and \(W_j\) have nonnegative covariance. Apply (9) with the actual weight (8). On an accepted first cell, \(h^2\in[1/2,1]\), so

$$
\int p\,d\mu_{*,j}
\ge\left(\frac{c_0}{2n^2(n+1)^2}-\epsilon_j\right)
\int_0^h W_jp\,du.
\tag{10}
$$

For \(n=41\), the parenthesis exceeds \(2.76\times10^{-6}\), uniformly in \(j\ge6\). The elementary Markov estimates \(\sup p\le4k^2h^{-1}\int p\) and \(\operatorname{Var}p\le2k^2\sup p\) give \(\int p\ge h\operatorname{Var}p/(8k^4)\). Since \(\inf W_j=\sqrt{2/j}\,e^{8\pi\sqrt j}\), (10) yields the literal reserve

$$
\boxed{
\int p\,d\mu_{*,j}\ge
\frac{(c_0/(2n^2(n+1)^2)-\epsilon_6)e^{8\pi\sqrt j}}
{8k^4\sqrt j}\operatorname{Var}p
>10^{12}\operatorname{Var}p,
\qquad n=41,\ k=80,\ j\ge6.
}
\tag{11}
$$

The minimum of the displayed lower bound occurs at \(j=6\). It includes both signs of spin by parity. The cell mass is positive and enormous already at energy endpoint \(j+1/2\). On the candidate endpoint interval \([j+1/2,j+1]\), equations (6)–(7) give pointwise positive density with integral exceeding one. The continuous cumulative mass therefore crosses integers there. Each resulting integer-mass cell meets the accepted unit-node criterion at degree 80, with positive inset available.

For the original continuum beyond the first cell, \(u^2\ge1/2\) and the same comparison is pointwise positive. The low rows have the stronger positivity (3)–(4). These statements concern the original exact corrected initializer, before the new modular cell repairs are added.

## The precise remaining repair inequality

Replacing a cell by a positive integer design changes its full modular source. The accepted complete repair bound has the form

$$
|\mathcal R_{C_L,J}[\nu_L](E)|
\le C_0\|\nu_L\|_{\rm TV}\sqrt{C_L}\,2^{-k_L}
e^{C_1C_L}\sqrt E\,e^{C_2\sqrt E},
\qquad C_L=L+2, E>C_L.
\tag{12}
$$

It includes the direct anchor. The current calculation gives no finite numerical values for its repair constants at the relevant cutoffs. A fixed degree 80 does not offset the \(e^{C_1C_L}\) factor in an infinite schedule. The generic degree \(k_L=\lceil A(a+L)\rceil\) used in the existing tail proof need not fit the finite first-cell positivity budget just established.

More specifically, a direct iteration preserving (10) would need the previously generated complete repairs to satisfy, on each opening cell,

$$
\sup_{0\le u\le1}
\frac{\left|\sum_{\text{earlier }L}
\mathcal R_{C_L,j}[\nu_L](j+u^2)\right|}{w_j(u)}
<\frac{c_0}{2n_j^2(n_j+1)^2}-\epsilon_j,
\tag{13}
$$

with \(n_j=\lceil(k_j+2)/2\rceil\), or a corresponding direct moment bound. At the first uncontrolled row \(j=6\), the proved budget for \(k_j=80\) is only the explicit coefficient greater than \(2.76\times10^{-6}\) in (10), while its large positive raw moment reserve is multiplied by the same weight. No bound for the left side of (13) follows merely from positivity of the initial cells. Raising the moment degree also reduces its right side.

Thus the exact initializer has useful initial moment positivity with a uniform all-spin proof. The growing-degree extension below does not bound the left side of (13). What remains is a compatible, summable complete-repair estimate through the finite startup, followed by entry into the accepted eventual tail invariant. That inequality is not certified here. No integer spectrum, improved gap bound, or global startup success is claimed.

The retained 256-bit Arb computation checks the strict constants in (3)–(4), (6)–(7), and (10)–(11) against the certified corrected variation, with the inverse artifact hash recorded. The branch stops at this initial-moment theorem and the explicit missing inequality (13).

## A growing degree on every opening row

The same finite certificate implies a linear degree schedule without further numerical tests. Each term of $j^4\epsilon_j$ decreases for $j\ge6$: its two logarithmic derivatives are

$$
\frac4j+\frac1{2(j+1)}-\frac{4\pi}{\sqrt j}<0,
\qquad
\frac5j-\frac{2\pi}{\sqrt j}<0.
\tag{14}
$$

Therefore $\epsilon_j\le\epsilon_6(6/j)^4$. Choose

$$
n_j=\left\lfloor\frac{41j}{6}\right\rfloor,
\qquad k_j=2n_j-2.
\tag{15}
$$

The Gauss argument in (9) applies to degree $k_j$. Since $n_j\le41j/6$ and $n_j+1\le42j/6$,

$$
\frac{c_0}{2n_j^2(n_j+1)^2}-\epsilon_j
\ge\left(\frac{c_0}{2\cdot41^2\cdot42^2}-\epsilon_6\right)
\left(\frac6j\right)^4.
\tag{16}
$$

Write the positive parenthesis as $m_6>2.7684\times10^{-6}$. Repeating (11), and using $k_j\le82j/6$, gives raw reserve at least

$$
\frac{m_6(6/j)^4e^{8\pi\sqrt j}}
{8(82j/6)^4\sqrt j}.
\tag{17}
$$

This increases for $j\ge6$, since its logarithmic derivative is $4\pi/\sqrt j-17/(2j)>0$. At $j=6$ it equals $(80/82)^4$ times the certified degree-80 reserve in (11), hence still exceeds $10^{12}$. Every original opening cell therefore supports the degree in (15), with a uniform positive unit-design reserve. The degree starts at $80$ and grows linearly with spin.

This extension supplies an actual growing moment capacity for the original continuum. It does not show that its particular slope pays the complete repair constants in (12), or that earlier repairs preserve the signed margin (16). Those remain the precise integer-startup obligations. No new interval computation or charge scan was used for this deduction.
