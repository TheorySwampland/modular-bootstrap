# Thermal escape with exact finite integer jets

At fixed charge and fixed finite self-dual jet order, a positive integer witness with a movable energy frame can have arbitrarily large primary transform at every hotter temperature. An integer packet escaping to high energy produces a vanishing jet error; small movements of old integer atoms repair that error exactly. The existing linear-order witnesses provide the required frame. Consequently finite jet constraints alone do not supply the hotter-temperature bound needed for a uniform compilation of nonlocal functionals by Taylor estimates.

The [entry](../ENTRY.md) was reread in full. The supplied witness and frame are those of [linear integer jets](linear-jet.md); the general argument below states its frame hypothesis separately. This is a fixed-order obstruction to a proposed uniform estimate, not an all-order feasibility advance or a counterexample to [integer jet compactness](integer-jet-compactness.md).

## Finite response and movable frame

Fix $a>0$, a shifted gap $g>0$, and an integer order $N\ge1$. On the physical domain $\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\}$, use the primary crossing column

$$
K_{E,J}(x,y)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{y_S}\,e^{-2\pi y_SE+2\pi ix_SJ},
\qquad (x_S,y_S)=\left(\frac{-x}{x^2+y^2},\frac{y}{x^2+y^2}\right).
\tag{FJTE-1}
$$

Let $k(E,J)$ be the finite real vector of real and imaginary parts of all derivatives $\partial_x^p\partial_y^qK_{E,J}(0,1)$ with $p+q\le N$. The complete vacuum source is the same derivative vector applied to

$$
C_a=K_{-a,0}-K_{1-a,1}-K_{1-a,-1}+K_{2-a,0}.
\tag{FJTE-2}
$$

Discard exact linear relations among the response coordinates: work in coordinates on $L=\operatorname{span}k(\Omega_g)$, of dimension $r$. This means a basis of the actual response span, rather than treating every formally distinct derivative label as independent. Every allowed spectral perturbation has response in $L$; restoring its $r$ coordinates restores the entire selected jet.

Suppose a finite positive integer measure $\mu_0$ solves the complete crossing jet, contains a protected unit atom at $(g,0)$, and has no other atom at energy $g$. Assume that among its other atoms there are $r$ movable groups $(E_i,J_i)$ with fixed positive integer multiplicities $m_i$ such that

$$
\mathsf D=\big[m_i\partial_Ek(E_i,J_i)\big]_{i=1}^r
\quad\text{is invertible in the independent coordinates.}
\tag{FJTE-3}
$$

Each selected energy must have a strict physical inset: choose $\delta>0$ with

$$
E_i-\delta>\max(g,|J_i|)\qquad(1\le i\le r).
\tag{FJTE-4}
$$

The protected atom is excluded from these groups. Coincident labeled groups may be retained during the argument and merged afterward; their multiplicities remain integers.

Define the response change under these movements by

$$
\Phi(u)=\sum_{i=1}^rm_i[k(E_i+u_i,J_i)-k(E_i,J_i)].
\tag{FJTE-5}
$$

The finite-dimensional inverse function theorem gives a neighborhood of zero on which every small target $v\in L$ has a solution $\Phi(u)=v$ with $\|u\|_\infty\le C\|v\|$ and $\|u\|_\infty<\delta$. All constants here may depend on this fixed charge, order, and witness. If $r=0$, every selected response vanishes identically and no correction is needed.

## Integer packet and exact repair

Every coordinate of $k$ has the form

$$
k(E,J)=e^{-2\pi E}P(E,J),\qquad \deg P\le N,
\tag{FJTE-6}
$$

with a vector of real polynomials. To see the degree bound, differentiate either term in (FJTE-1). At $(0,1)$ both exponential phases equal $-2\pi E$. Each differentiation can add at most one factor linear in $E,J$; derivatives landing on the analytic prefactor or on previously differentiated coordinate functions add no spectral degree. Induction on $p+q$ proves (FJTE-6), including the nonlinear $S$ composition.

For $R$ above the old support, append the scalar packet

$$
\nu_R=d_R\delta_{(R,0)},\qquad
d_R=\left\lfloor e^{2\pi R}R^{-N-2}\right\rfloor.
\tag{FJTE-7}
$$

For sufficiently large $R$, $d_R$ is a positive integer and its complete jet defect satisfies

$$
v_R:=d_Rk(R,0),\qquad \|v_R\|=O(R^{-2}).
\tag{FJTE-8}
$$

Solve $\Phi(u_R)=-v_R$ using (FJTE-5). Then $\|u_R\|_\infty=O(R^{-2})$, and the measure obtained by these old-energy movements and the addition of $\nu_R$ has exactly the same selected crossing jets as $\mu_0$. Its vacuum stays unchanged, its gap remains exactly $g$ with the same protected unit atom, and all spins and multiplicities stay integral. The inset (FJTE-4) preserves the uncensored physical support. Each resulting measure $\mu_R$ is finite and therefore thermally summable at every positive temperature.

Nevertheless, writing $P_\mu(t)=\int e^{-2\pi tE}\,d\mu$, positivity gives, for every fixed $0<t<1$,

$$
P_{\mu_R}(t)\ge d_Re^{-2\pi tR}
\sim e^{2\pi(1-t)R}R^{-N-2}\longrightarrow\infty.
\tag{FJTE-9}
$$

The same sequence works for all fixed hotter temperatures. The old moved contribution stays bounded and converges to its original value, so the escaping packet supplies the divergence.

For a specified temperature $t<1$, an alternative is to choose $t<s<1$ and the integer count $d_R=\lceil e^{2\pi sR}\rceil$. Then

$$
\|v_R\|=O\!\left(R^Ne^{-2\pi(1-s)R}\right),\qquad
P_{\mu_R}(t)\ge e^{2\pi(s-t)R}.
\tag{FJTE-10}
$$

The same inverse-function repair now has exponentially small energy movements. More generally, a fixed finite block with spectral polynomial degree $k$ uses the power $R^{-k-2}$ in (FJTE-7).

## A supplied witness range

The frame assumption is provided by the existing [linear-jet construction](linear-jet.md), not inferred from jet feasibility alone. For every sufficiently large real $a$ and $1\le N\le a/50$, that construction gives gap $g=a/2$, a protected unit scalar, and movable integer anchors near $E=a$ with $|J|\ll a$. Its energy Jacobian is invertible on the complete rectangular moment block $e^{-2\pi E}E^pJ^q$, $0\le p,q\le N$. Its final exponentially small correction preserves this invertibility by the same contraction estimates.

By (FJTE-6), the actual crossing responses are linear combinations of that block. Projecting its surjective energy Jacobian onto the independent crossing coordinates gives a spanning set; selecting $r$ independent columns yields (FJTE-3). The core anchors have the strict inset (FJTE-4). The general fixed-$\kappa$ version likewise supplies these hypotheses for $g=\kappa a$, $0<\kappa<1$, and $N\le\epsilon(\kappa)a$ at sufficiently large charge. The stronger [reflected physical-grid frame](self-dual-grid-frame.md) provides another available source of such witnesses.

Fix one such $a,N$ before sending $R$ to infinity. There is then no finite bound on $P_\mu(t)$, for any fixed $t<1$, over integer measures satisfying that exact finite jet, the physical support conditions, and the protected gap. In particular, factorial moment estimates available only through a finite order cannot justify exchanging the hot-temperature transform with a uniform finite-jet Taylor approximation. A successful polynomial compilation may still exist, but requires additional control such as a global sign argument on the primary tail.

The all-level compactness theorem uses a different limit: the matched order tends to infinity at fixed compact charge range, and factorial bounds yield a hotter transform for the limiting measure itself. Here the matched order stays fixed; $\mu_R$ converges vaguely to the original finite witness while its hotter transforms diverge. No all-level sequence, modular completion, improved spectral slope, or failure of that compactness theorem is asserted.
