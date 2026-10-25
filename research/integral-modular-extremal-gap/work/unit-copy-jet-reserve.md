# A unit-copy reserve for every mixed crossing order

One occupied integer copy at each point of a rectangular energy-spin grid suffices to control a complete next mixed crossing block. Equalizing the thermal weights by giving the grid exponentially growing integer multiplicities is unnecessary: its inverse pays one additional exponential factor. The resulting packets have only polynomial mass, and all orders can be planted simultaneously in an actual canonical integer spectrum at energies linear in the order.

This removes the quadratic energy onset of the particular exponentially weighted packets in [integer circuit reserve](integer-jet-circuit-reserve.md). It does not prove an all-order extension. The certified movement radius is exponentially small in the order, and [finite transport rigidity](finite-transport-rigidity.md) shows that such a complete movement schedule cannot raise a fixed reference's gap. Thus an actual extension must eventually leave these sufficient local radii, use a substantially larger donor reserve, or change the source and controller together.

The [entry](../ENTRY.md) was reread in full. The finite inverse below is a new modification of the occupied-grid argument in the linked circuit note. Literal availability uses its accepted actual canonical cell reserve and prescribed-node construction. No established producer was rerun or independently audited.

## Occupied packet and inverse

Fix a spacing $h>0$, put $q=e^{2\pi h}>1$, and let $N\ge1$. No arithmetic condition on $q$ is needed. Select the following labeled subpacket of an integer spectrum:

$$
P_{N,E_0}=\sum_{j,k=0}^{N}\delta_{(E_0+jh,k)}.
\tag{UJR-1}
$$

Each summand is one actual occupied copy. If another selected packet or the background has a copy at the same location, their integer multiplicities add. Set

$$
r_*=\min\{h/4,1/(4\pi)\},\qquad
E_0-r_*\ge\max\{g,N\},\qquad
W=Nh,\quad \lambda=e^{-2\pi E_0}.
\tag{UJR-2}
$$

Energy movements of magnitude at most $r_*$ keep every selected copy physical and above $g$. With $\xi=(E-E_0)/W$ and $\chi=J/N$, define the normalized moment-change map

$$
\begin{aligned}
\mathcal M_{rs}(u)
&=\lambda^{-1}\int e^{-2\pi E}\xi^r\chi^s\,d(P(u)-P(0))\\
&=\sum_{j,k=0}^{N}q^{-j}
\left[e^{-2\pi u_{jk}}
\left(\frac jN+\frac{u_{jk}}W\right)^r
-\left(\frac jN\right)^r\right]
\left(\frac kN\right)^s,
\qquad 0\le r,s\le N.
\end{aligned}
\tag{UJR-3}
$$

Let $V_N$ have entries $(V_N)_{ij}=(j/N)^i$, let $T_N$ have diagonal $-2\pi$ and subdiagonal $(T_N)_{i,i-1}=i/W$, and put $D_q=\operatorname{diag}(q^{-j})_{j=0}^{N}$. The Jacobian is exactly

$$
D\mathcal M(0)=(T_NV_ND_q)\otimes V_N.
\tag{UJR-4}
$$

Thus removing the multiplicities $q^j$ only inserts the diagonal matrix $D_q$. Its inverse has maximum norm $q^N$.

For completeness, the coefficient sum of the Lagrange polynomial at $j/N$ is at most $(4e)^N$, so $\|V_N^{-1}\|_\infty\le(4e)^N$. The finite triangular inverse gives

$$
\|T_N^{-1}\|_\infty
\le\frac{N+1}{2\pi}\max\{1,(2\pi h)^{-1}\}^{N}.
$$

Consequently, with

$$
B_h=16e^2\max\{1,(2\pi h)^{-1}\},\qquad
K_N=\frac{N+1}{2\pi}(qB_h)^N,
\tag{UJR-5}
$$

the full inverse satisfies $\|(D\mathcal M(0))^{-1}\|_\infty\le K_N$. This remains exponential in $N$.

On the radius-$r_*$ movement ball, the Hessian of each summand before the factor $q^{-j}$ is bounded by $3(2\pi+h^{-1})^2$. The factor is at most one, so a sufficient bound for the entire map is

$$
H_N=3(2\pi+h^{-1})^2(N+1)^2.
\tag{UJR-6}
$$

Indeed $e^{-2\pi u}\le e^{1/2}$, the powers of $j/N+u/(Nh)$ contribute at most $e^{1/4}$, and their first two derivatives cost at most $h^{-1}$ and $h^{-2}$. Each summand depends on only its own energy control.

Define

$$
\rho_N=\min\{r_*,(4K_NH_N)^{-1}\},\qquad
\eta_N=\frac{\rho_N}{2K_N}.
\tag{UJR-7}
$$

Every target vector $b$ with $\|b\|_\infty\le\eta_N$ has an exact solution $\mathcal M(u)=b$ with $\|u\|_\infty\le\rho_N$. To see this, write $\mathcal M(u)=Ju+R(u)$ and iterate $u=J^{-1}b-J^{-1}R(u)$. The first term is at most $\rho_N/2$, the remainder at most $K_NH_N\rho_N^2/2\le\rho_N/8$, and the Lipschitz constant at most $K_NH_N\rho_N\le1/4$. Every selected multiplicity remains one.

## Full leading crossing block

Let $N$ be odd. Set $b_{rs}=0$ for $r+s<N$, choose the $N+1$ entries with $r+s=N$, and set the remaining tensor entries to zero. This preserves every lower raw mixed thermal moment exactly. Hence it preserves every lower genuine mixed crossing jet, including the reflected term and the factor $\sqrt y$.

Writing $w=y-1$, the leading primary coefficient is

$$
[w^rx^s]\,\Delta T
=\frac{(-2\pi W)^r(2\pi iN)^s}{r!s!}\lambda b_{rs},
\qquad r+s=N.
\tag{UJR-8}
$$

The affine translation $E=E_0+W\xi$ contributes only lower moments, which vanish. The physical $S$ map has linear part $(x,w)\mapsto(-x,-w)$ at the self-dual point. Its leading crossing block is therefore twice (UJR-8), with the complete original vacuum left unchanged.

Put $b_h=2\pi\min\{1,h\}$. Since $r!s!\le N!\le N^N$, every compatible real crossing coefficient vector

$$
a_{rs}=i^{-s}[w^rx^s]\,\Delta\mathcal D,
\qquad r+s=N,
$$

with

$$
\boxed{\max_{r+s=N}|a_{rs}|\le\mathcal R_{N,E_0},\qquad
\mathcal R_{N,E_0}=2e^{-2\pi E_0}\eta_N b_h^N}
\tag{UJR-9}
$$

is attainable while all lower mixed jets remain fixed. This normalization is the ordinary Taylor coefficient in $(x,w)$, not an unnormalized derivative or an independently rescaled Laguerre coefficient.

For all sufficiently large $N$, the second branch in (UJR-7) applies, and

$$
\boxed{
\mathcal R_{N,E_0}
=\frac{\pi^2}{3(2\pi+h^{-1})^2}
(N+1)^{-4}e^{-2\pi E_0}
\left[\frac{b_h}{(qB_h)^2}\right]^N.
}
\tag{UJR-10}
$$

In particular the complete next-block radius is $e^{-2\pi E_0-O_h(N)}$ up to a polynomial factor. The extra inverse factor $q^N$ is paid twice in this sufficient nonlinear radius; no exponentially large packet multiplicity is paid.

## Simultaneous actual planting at linear energy

Fix the established construction range $0<\kappa\le0.142351$, $R>\kappa$, and $v\ge1$. For all sufficiently large $a$, prescribe (UJR-1) for every $N\ge1$ at

$$
E_N=Ra+vN.
\tag{UJR-11}
$$

The physical inset in (UJR-2) holds. The complete prescribed measure is locally finite, and its total count below $X$ is at most $C_{h,v}(1+X)^3$. Thus every positive-temperature transform converges.

Consider any current design cell of length at most one on a fixed integer-spin row, with left endpoint $L$. A given grid contributes at most $\lceil1/h\rceil+1$ of its energy locations. If it contributes, then $N\le(L+1)/v$. Hence its total prescribed mass, counting all grid labels, obeys

$$
M_{\mathrm{cell}}\le C_{h,v}(L+1).
\tag{UJR-12}
$$

The accepted actual reserve in that cell is at least

$$
\frac{c}{(L+1)(a+L+2)^{14}}
e^{2\pi\sqrt{2aL}}.
\tag{UJR-13}
$$

Every cell meeting a grid has $L\ge Ra-O(1)$. Consequently (UJR-12) is less than half of both (UJR-13) and the cell mass, uniformly over every such cell, when $a$ is sufficiently large. At fixed admissible charge, the same comparison follows after increasing the common onset in (UJR-11).

The accepted prescribed-node lemma therefore installs all these actual unit copies while preserving the cell masses and all moments required by the canonical producer. Admissible integer-mass endpoints can avoid the polynomially many prescribed locations in each endpoint interval. The original modular repair and its summable tail estimates then produce an actual positive integer canonical spectrum containing every prescribed grid at its exact location.

Combining (UJR-10) and (UJR-11), the resulting sufficient radius has the form

$$
\boxed{
\mathcal R_{N,E_N}
=c_h(N+1)^{-4}
e^{-2\pi Ra-\Lambda_{h,v}N},\qquad
\Lambda_{h,v}=2\pi v+2\log(qB_h)-\log b_h.
}
\tag{UJR-14}
$$

This is an actual simultaneous availability theorem in the established construction range. It does not install those grids in an arbitrary independently supplied higher-gap modular spectrum. The finite-witness grafting interface in the circuit note applies unchanged: beyond a sufficiently late cutoff, this prepared canonical tail can be appended to a finite higher-gap witness whose occupied old frame then repairs the fixed old jet by small movements.

The prior quadratic Cardy restriction used an occupied packet containing $q^N$ or more copies. The packet (UJR-1) contains only $(N+1)^2$ copies, so that premise is absent. There is no conflict between the prior necessity for those packets and the linear-energy preparation proved here.

## What moving-temperature truncation supplies

There is a direct comparison with the actual inherited coefficients of a tail graft. Let an exact positive finite-jet witness satisfy the genuine equations through odd order $n$, with $a\ge2$ and a uniform gap above $1/(4\pi)$. Let $\nu$ be an actual canonical reference at the same charge. Cut both at

$$
L=n/\pi.
\tag{UJR-15}
$$

Replace the old witness's tail above $L$ by the reference tail there, keeping its vacuum and head unchanged. This is a positive integer measure when both inputs are integral. Its degree-$m$ crossing defect, for $m\le n$, is precisely the difference of the two removed-tail coefficient vectors; no polar source remains in that identity.

Choose $t_*<1$, $0<\eta<(1-t_*)^2/4$, and assume $n\ge\pi a/t_*^2$ is sufficiently large. The [moving-temperature Laguerre theorem](moving-temperature-laguerre-truncation.md), applied separately to the two actual tails, gives

$$
\int_{u>4n}u^k e^{-u/2}\,d\mu
\le C_\eta n\sqrt{n/a}(4n)^k
e^{-2n+4\sqrt{\pi an}},\qquad
0\le k\le\eta n,
\tag{UJR-16}
$$

and the same bound for $\nu$, where $u=4\pi E$.

The genuine mixed-column majorant (FJMA-7)--(FJMA-8) in [finite-jet modular accuracy](finite-jet-modular-accuracy.md) has $Q(z)=(z+z^2)/(1-2z-2z^2)$ and $C_0(z)=2/[(1-z)(1-2z-2z^2)]$. Since $Q(z)\le2z$ and $C_0(z)$ is bounded for $0\le z\le1/32$, choose $z=m/(8n)$ for $1\le m\le\eta n< n/4$. Only moments through $m$ enter its degree-$m$ Taylor coefficient. Substituting (UJR-16) yields the fully normalized bound

$$
\boxed{
\max_{r+s=m}|[w^rx^s]\mathcal D_{\mathrm{graft}}|
\le C_\eta n\sqrt{n/a}
\exp\left[-2n+4\sqrt{\pi an}
+m\log\frac{8en}{m}\right].
}
\tag{UJR-17}
$$

Indeed the sum of the coefficient majorants weighted by $z^{r+s}$ is at most the prefactor in (UJR-16) times $C_0(z)e^{4nQ(z)}$, and $4nQ(z)\le m$. Dividing the selected coefficient by $z^m$ gives (UJR-17). This comparison retains the reflected term, all angular directions, and the correct ordinary Taylor normalization.

A unit-copy order-$m$ controller placed wholly above the same cutoff has $E_0\ge L$. Its sufficient radius is (UJR-10). Dividing the bound in (UJR-17) by that radius introduces, in addition to polynomial factors,

$$
\exp\left[
4\sqrt{\pi an}
+m\log\frac{8en}{m}
+m\log\frac{(qB_h)^2}{b_h}
+2\pi(E_0-L)
\right].
\tag{UJR-18}
$$

Thus the available moving-temperature estimate does not certify even this late-tail graft inside the unit-copy radius. The leading thermal factor $e^{-2n}$ occurs on both sides and cancels. Equation (UJR-18) compares a sufficient error bound with a sufficient response radius; it is not a lower bound on the actual inherited defect. Correlated cancellation or an earlier occupied core can improve a finite step.

## All-order limitation

There is a sharper statement about using the guaranteed radii at every order. The inverse radius in (UJR-7) satisfies

$$
\rho_N=\exp[-\alpha_hN+O_h(\log(N+1))],
\qquad \alpha_h=\log(qB_h)>0.
\tag{UJR-19}
$$

The unit grids have polynomially many copies. Therefore a schedule in which every grid's final net movements stay within a constant multiple of (UJR-19) has finite total energy transport, $\sum_{N,j,k}|u_{Njk}|<\infty$. By the linked finite transport theorem, a compact head replacement followed only by those movements cannot change the thermal spectrum while preserving exact modularity and a positive gap. The atomic theorem needs no upper energy bound on these controllers; placing the same polynomial packets still farther out does not remove this summability obstruction.

In particular, start from the prepared canonical reference, replace its head to raise the gap, and suppose successive odd-block corrections leave the lower genuine jets exact. If every stage could be completed within these radii, the locally stabilizing positive integer limit would have all crossing jets zero and would be modular. The transport theorem rules out its changed first energy. At least one required stage must therefore fail the certified budget, or the construction must eventually use movements outside the stated envelope. This conclusion includes all inherited correlations; it does not follow from comparing separate absolute coefficient estimates.

The linear-energy reserve is an improvement in literal controller availability. Its small local inverse balls alone cannot provide the missing all-level construction.
