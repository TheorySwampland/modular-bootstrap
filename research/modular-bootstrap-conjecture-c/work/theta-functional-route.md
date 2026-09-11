# Theta annihilator and its convergence boundary

Date: 11 September 2026. Scope: the [authoritative Conjecture C](../input/source/notes/conjectures/conjectures.tex), using the scalar-functional convention in [scalar-functional-route.md](scalar-functional-route.md).

## Result

The proposed Mellin ansatz

$$
\Psi(s)=\zeta^*(2s-1)s(s-1)(s-\tfrac12)
\tag{1}
$$

does define a nonzero, noncompact height functional that exactly annihilates every ordinary modular $L^2$ remainder. Its constant and Eisenstein contributions vanish without an omitted residue.

It does not give a universally convergent positive scalar sum rule. The explicit primary kernel is

$$
k(E)=
\frac{t^2}{32\sinh^2(t/2)}
\left[3-t\coth(t/2)\right],
\qquad t=2\pi\sqrt{2E},\quad E>0.
\tag{2}
$$

This is exactly minus $3/8$ times the second real-radius derivative of the existing logarithmic kernel at radius one. The ordinary vacuum integral is finite only for $1<c<7$, and diverges at and above $c=7$. Every nonzero finite polynomial extension of (1) retains that convergence boundary.

A further obstruction applies to a specified general theta-seed class: a nonzero seed with Gaussian envelopes $e^{-\pi Ay}$ and $e^{-\pi B/y}$ requires $AB\leq1$. Therefore no nonzero seed in that class has both strict Gaussian margins $A,B>2a$, where $a=(c-1)/12$, when $c\geq7$. This statement concerns those sufficient endpoint bounds, rather than all possible integrable annihilators.

## Mellin inversion

Use

$$
\zeta^*(z)=\pi^{-z/2}\Gamma(z/2)\zeta(z),
\qquad
D=y\frac{d}{dy},
\qquad
\theta(y)=\sum_{n\in\mathbb Z}e^{-\pi n^2y}.
\tag{3}
$$

The Mellin convention and scalar functional are

$$
\Psi(s)=\int_0^\infty\psi(y)y^{s-2}\,dy,
\qquad
\mathcal L_\psi(F_0)=
\int_0^\infty\psi(y)F_0(y)\frac{dy}{y^2},
\tag{4}
$$

where $F_0$ is the scalar Fourier mode of the reduced partition function.

For $\operatorname{Re}s>1$,

$$
\begin{aligned}
\psi_0(y)&=\sqrt y\sum_{n\geq1}e^{-\pi n^2y}
=\frac{\sqrt y}{2}[\theta(y)-1],\\
\int_0^\infty\psi_0(y)y^{s-2}\,dy
&=\zeta^*(2s-1).
\end{aligned}
\tag{5}
$$

Integration by parts sends $D$ to $1-s$ in this convention. Thus, with $H(s)=s(s-1)(s-1/2)$, the desired height weight is

$$
\psi=H(1-D)\psi_0
=-D(D-1)(D-\tfrac12)\psi_0.
\tag{6}
$$

The integrations by parts are ordinary convergent operations first in $\operatorname{Re}s>1$. They give

$$
\boxed{
\psi(y)=\sqrt y\sum_{n\geq1}e^{-x_n}
\left(x_n^3-3x_n^2+\frac34x_n\right),
\qquad x_n=\pi n^2y.
}
\tag{7}
$$

Jacobi inversion gives

$$
\psi_0(y)=\frac12-\frac{\sqrt y}{2}
+\sum_{n\geq1}e^{-\pi n^2/y}.
\tag{8}
$$

The operator in (6) kills the two displayed power terms. Applying it to the remaining sum yields the second convergent representation

$$
\boxed{
\psi(y)=\sum_{n\geq1}e^{-z_n}
\left(-z_n^3+\frac92z_n^2-3z_n\right),
\qquad z_n=\frac{\pi n^2}{y}.
}
\tag{9}
$$

Both representations and their fixed derivatives converge normally on compact positive height intervals. Their endpoint asymptotics are

$$
\begin{aligned}
\psi(y)&\sim\pi^3y^{7/2}e^{-\pi y},
&&y\to\infty,\\
\psi(y)&\sim-\pi^3y^{-3}e^{-\pi/y},
&&y\downarrow0.
\end{aligned}
\tag{10}
$$

Consequently the Mellin integral of $\psi$ is entire. Equality with (1), initially proved in a half-plane, holds everywhere by continuation. The zero at $s=1$ cancels the pole of $\zeta^*(2s-1)$ there, and the zero at $s=1/2$ cancels its other pole. These cancellations remove the power terms in (8); they do not turn the Gaussian in $\sqrt y$ into a Gaussian in $y$.

## Exact annihilation on the remainder space

The scattering coefficient is

$$
\varphi(s)=\frac{\zeta^*(2s-1)}{\zeta^*(2s)}.
\tag{11}
$$

Since $H(1-s)=-H(s)$ and $\zeta^*(1-2s)=\zeta^*(2s)$, one has the exact meromorphic identity

$$
\Psi(s)+\varphi(s)\Psi(1-s)=0.
\tag{12}
$$

Moreover,

$$
\Psi(0)=0,\qquad
\Psi(\tfrac12)=\frac18.
\tag{13}
$$

The second value follows from $\zeta^*(z)\sim-1/z$ at $z=0$.

This annihilation is an actual bounded operator statement. By (10), $\psi\in L^2((0,\infty),dy/y^2)$. For an ordinary modular $L^2$ function $R$, let $m$ be its constant spectral component. The [scalar norm identity](remainder-rate-route.md#exact-scalar-norm-identity) gives

$$
\left|\int_0^\infty\psi(y)[R_0(y)-m]\frac{dy}{y^2}\right|
\leq\sqrt2\|\psi\|_{L^2(dy/y^2)}\|R\|_{L^2(\mathcal F)}.
\tag{14}
$$

The constant term is killed by $\Psi(0)=0$. Smooth canonical Eisenstein packets are killed by (12), and cusp forms have zero scalar mode. Density and (14) therefore prove

$$
\mathcal L_\psi(R_0)=0
\quad\text{for every ordinary modular }R\in L^2(\mathcal F).
\tag{15}
$$

In particular, this applies to the ordinary cutoff remainder at every $c$. It does not justify splitting (15) into two separately divergent actions on the full partition function and its vacuum completion.

## Primary kernel and the old radius derivative

Define

$$
k(E)=\int_0^\infty
\psi(y)y^{-3/2}e^{-2\pi Ey}\,dy.
\tag{16}
$$

Equation (10) proves that this ordinary integral converges for real $E$ precisely when $E>-1/2$, and is holomorphic for $\operatorname{Re}E>-1/2$.

The direct termwise integral of (7) is invalid. Its $n$th term would be

$$
\frac{2n^6}{(n^2+2E)^3}
-\frac{3n^4}{(n^2+2E)^2}
+\frac{3n^2}{4(n^2+2E)},
\tag{17}
$$

which tends to $-1/4$ as $n\to\infty$. Summing these expressions would lose the cancellation at small height. One can differentiate in $E$ first, sum the resulting convergent series, and restore $k(0)=1/8$ using (13). The following radius derivation avoids that intermediate divergent series entirely.

Put

$$
R_u(y)=
\frac{e^u\theta(e^{2u}/y)-e^{-u}\theta(e^{-2u}/y)}
{2\sinh u}-1.
\tag{18}
$$

The value at $u=0$ is removable. In $\operatorname{Re}s<1/2$, termwise integration of the convergent theta expressions gives

$$
\int_0^\infty R_u(y)y^{s-2}\,dy
=2\zeta^*(2s-1)
\frac{\sinh((2s-1)u)}{\sinh u}.
\tag{19}
$$

The second derivative of the ratio at zero is $(8/3)H(s)$. Therefore Mellin injectivity gives

$$
\psi(y)=\frac3{16}
\left.\partial_u^2R_u(y)\right|_{u=0}.
\tag{20}
$$

For $E>0$, the convergent elementary Gaussian integral gives

$$
\int_0^\infty y^{-3/2}e^{-2\pi Ey}R_u(y)\,dy
=-2\mathcal F(t,e^u),
\qquad t=2\pi\sqrt{2E},
\tag{21}
$$

where $\mathcal F$ is the logarithmic kernel in [scalar-functional-route.md](scalar-functional-route.md#source-and-normalization). Endpoint domination is uniform for $u$ in a small real neighborhood of zero, so two derivatives may pass through this integral. Hence

$$
\boxed{
k(E)=-\frac38
\left.\partial_u^2\mathcal F(t,e^u)\right|_{u=0}.
}
\tag{22}
$$

Expanding the logarithms, now in an absolutely convergent positive-$t$ series, gives

$$
k(E)=\frac{t^2}{8}
\sum_{n\geq1}n e^{-nt}(3-nt).
\tag{23}
$$

The geometric-series identities for $\sum n q^n$ and $\sum n^2q^n$ yield (2).

The function $t\coth(t/2)$ increases strictly from $2$ to infinity. Thus $k$ has precisely one positive-energy zero, specified by

$$
t_*\coth(t_*/2)=3,\qquad
E_*=\frac{t_*^2}{8\pi^2}
\approx0.08402213475.
\tag{24}
$$

It is positive below this zero and negative above it. Its tail is

$$
k(E)\sim-\frac18t^3e^{-t}.
\tag{25}
$$

For a fixed violating gap $E\geq\varepsilon c+1/12$, the reversed functional $-\psi$ therefore has a positive primary kernel at all sufficiently large $c$. Its rate is still the one already encountered in the logarithmic scalar functional.

## Vacuum action and the absence of a gap contradiction

The scalar reduced vacuum is

$$
V_{c,0}(y)=
\sqrt y\left[e^{2\pi ay}+e^{2\pi(a-2)y}\right].
\tag{26}
$$

For $1<c<7$, both terms have ordinary finite action:

$$
\mathcal L_\psi(V_{c,0})=k(-a)+k(2-a).
\tag{27}
$$

For $-1/2<E<0$, put $\vartheta=2\pi\sqrt{-2E}\in(0,2\pi)$. The same holomorphic kernel gives

$$
k(E)=
\frac{\vartheta^2}{32\sin^2(\vartheta/2)}
\left[3-\vartheta\cot(\vartheta/2)\right].
\tag{28}
$$

Here $\vartheta\cot(\vartheta/2)<2$ and $\sin(\vartheta/2)<\vartheta/2$, so $k(-a)>1/8$. Also $2-a>3/2$, which implies $t(2-a)>10$ and

$$
|k(2-a)|\leq\frac14t^3e^{-t}
\leq250e^{-10}<\frac1{16}.
\tag{29}
$$

Thus the vacuum action in (27) is positive. The high-energy primary kernel has the opposite sign. Reversing the functional reverses both signs, so this one functional does not give a vacuum-positive, primary-positive gap exclusion even in its finite-vacuum regime.

For $c\geq7$, the obstruction is more basic. Its vacuum integrand obeys

$$
\psi(y)V_{c,0}(y)y^{-2}
\sim\pi^3y^2e^{-\pi(1-2a)y},
\qquad y\to\infty.
\tag{30}
$$

At $c=7$, the integrand grows as a positive multiple of $y^2$; above $7$, it grows exponentially. Therefore the ordinary vacuum action diverges. Since the full physical scalar partition function is positive and contains this vacuum contribution, its large-height integral also diverges. This conclusion does not rely on replacing a discrete spectrum by a continuous Cardy density.

The continuation of the expression (28) beyond $E=-1/2$ is not the integral (16). In particular, a continued vacuum value cannot be inserted into a positive ordinary sum rule. The exact remainder identity (15) remains valid, but its separately divergent vacuum-completion and full-spectrum terms must remain combined.

No bound at $g=(1/12+\varepsilon)c$ follows.

## Finite polynomial extension

Let $H$ be any nonzero polynomial satisfying

$$
H(1-s)=-H(s),\qquad H(0)=H(1)=0.
\tag{31}
$$

It automatically vanishes at $1/2$. Its degree $m$ is odd and at least three. If $h_m$ is its leading coefficient, set $\psi_H=H(1-D)\psi_0$. Its two leading endpoint terms are

$$
\begin{aligned}
\psi_H(y)&\sim
h_m\sqrt y\,(\pi y)^m e^{-\pi y},
&&y\to\infty,\\
\psi_H(y)&\sim
-h_m(\pi/y)^m e^{-\pi/y},
&&y\downarrow0.
\end{aligned}
\tag{32}
$$

The nonzero leading polynomial cannot annihilate the entire first theta harmonic. In particular, its vacuum integrand is asymptotic to

$$
h_m\pi^m y^{m-1}e^{-\pi(1-2a)y}.
\tag{33}
$$

Thus every member of this finite polynomial class has the same strict $c<7$ vacuum boundary. Allowing the polynomial degree and coefficients to depend on $c$ does not change the fixed-$c$ divergence.

## Gaussian envelope obstruction for a general theta seed

The following statement goes beyond polynomial $H$ but has its own explicit class assumption. Let $f$ be an even Schwartz function on $\mathbb R$ such that $f(0)=\widehat f(0)=0$, with

$$
\widehat f(\xi)=\int_{\mathbb R}f(x)e^{-2\pi ix\xi}\,dx.
\tag{34}
$$

Define

$$
\Phi_f(t)=\sum_{n\geq1}f(nt),\qquad
\psi_f(y)=\sqrt y\,\Phi_f(\sqrt y).
\tag{35}
$$

Poisson summation gives the exact relations

$$
\Phi_f(t)=t^{-1}\Phi_{\widehat f}(1/t),
\qquad
\psi_f(y)=\Phi_{\widehat f}(1/\sqrt y).
\tag{36}
$$

Suppose, for some $A,B>0$ and polynomial prefactors,

$$
\begin{aligned}
|\psi_f(y)|&\leq C y^N e^{-\pi Ay},
&&y\geq1,\\
|\psi_f(y)|&\leq C y^{-N}e^{-\pi B/y},
&&0<y\leq1.
\end{aligned}
\tag{37}
$$

**Proposition.** If $AB>1$, then $f=0$, hence $\psi_f=0$.

To prove it, Möbius inversion gives

$$
f(t)=\sum_{m\geq1}\mu_{\mathrm M}(m)\Phi_f(mt).
\tag{38}
$$

Schwartz decay makes the underlying double sum absolutely convergent: grouping by the product of the two indices leaves a divisor-count factor, dominated by an arbitrarily high inverse power. The first bound in (37) therefore transfers to a polynomial-times-$e^{-\pi At^2}$ bound on $f(t)$ at large $t$. Equations (36) and the second bound in (37), followed by the same inversion for $\widehat f$, give the corresponding polynomial-times-$e^{-\pi Bt^2}$ bound on $\widehat f(t)$. Evenness extends them to both tails.

The polynomial-envelope Hardy theorem now gives $f=0$ when $AB>1$. The convention and precise result are [Bonami–Demange–Jaming, arXiv:math/0102111v1, 14 February 2001, Proposition 3.3, printed p. 9](https://arxiv.org/pdf/math/0102111v1). Thus cancellations within the theta sum cannot evade this particular bound.

At fixed $c$, positivity and thermal modular invariance supply the majorants

$$
\begin{aligned}
F_0(y)&=O(\sqrt y\,e^{2\pi ay}),
&&y\to\infty,\\
F_0(y)&=O(y^{-1/2}e^{2\pi a/y}),
&&y\downarrow0.
\end{aligned}
\tag{39}
$$

For example, positivity gives $F_0(y)\leq F(iy)+2\sqrt y\,e^{2\pi(a-1)y}$; the extra vacuum-null term does not change either rate in (39). Consequently $A>2a$ and $B>2a$ are sufficient strict margins for absolute convergence of the scalar height pairing. When $c\geq7$, these margins imply $AB>1$, so no nonzero seed in the stated class possesses both.

This is a theorem about simultaneous Gaussian envelopes for Schwartz theta lifts. The strict margins are sufficient criteria, not necessary conditions for every individual absolutely integrable functional. The argument does not show that every exact scalar annihilator has the representation (35), and it does not exclude other endpoint behavior or regularized pairings.

For the explicit construction, the seed is

$$
f(x)=e^{-\pi x^2}
\left[(\pi x^2)^3-3(\pi x^2)^2+\frac34\pi x^2\right],
\tag{40}
$$

which has $f(0)=\widehat f(0)=0$ and rates $A=B=1$. This realizes the critical Gaussian product while retaining the vacuum divergence already proved in (30).

## Source comparison and verification

The normalized theta seed \(R_u\) in (18) is the bracket in [Benjamin–Chang–Fitzpatrick–Ramella, arXiv:2505.18314v1, §2, equation (2.6)](https://arxiv.org/html/2505.18314v1#S2), with \(r=e^u\); its logarithmic primary action is evaluated in equations (2.7)–(2.8). Equation (22) identifies the present annihilator with its second log-radius derivative at \(r=1\). Section 3.3 gives a complementary derivation that cancels the zeta-residue powers; its generic functional constraints (3.37) alone retain the mean term in (3.39). The exact ordinary \(L^2\) annihilation in (15) is proved above independently of a regulated full partition-function interchange.

[Benjamin–Chang, arXiv:2208.02259v2, 20 September 2022, §3.3 and §4](https://arxiv.org/html/2208.02259v2) discusses general Schwartz theta seeds and explicitly separates the polynomial primary-density growth in the $U(1)^c$ problem from the Virasoro convergence obstruction near $c=7$. Its all-$c$ scalar applications do not supply convergence for the Virasoro primary measure in C. These sections and the cited Hardy proposition were inspected for this note.

The inverse Mellin operator, both endpoint polynomials, primary kernel, exact second-radius-derivative identity, sign change, finite-vacuum action, and polynomial-extension obstruction were independently checked. The bounded $L^2$ extension received a separate check. The general theta-seed Gaussian-envelope theorem was independently reviewed, including the height prefactor, absolute Möbius inversion, Fourier convention and distinction between sufficient margins and arbitrary integrability.

The useful output is an exact noncompact annihilator with a fully exposed convergence boundary, together with a qualified theta-seed obstruction. Neither gives the universally convergent positive functional or the gap contradiction still needed for Conjecture C.
