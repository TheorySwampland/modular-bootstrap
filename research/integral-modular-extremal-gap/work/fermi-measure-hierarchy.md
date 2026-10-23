# Fermi coefficient criterion for an integral modular spectrum

Date: 2026-10-23. Status: a complete nonlinear characterization is derived below. At one fixed temperature, nonnegativity of every fermionic generating coefficient in each integer-spin row forces an arbitrary positive spectral measure to be a locally finite integer counting measure. Combining this criterion with modular compactness gives an exact finite nonlinear hierarchy for the requested integral class. No level has been shown to exclude a new asymptotic gap, and no matching spectral sequence is constructed.

The [entry](../ENTRY.md) was read in full. This route changes the representation of integrality rather than tightening the constants of the existing upper functional or lower construction. It complements the discrete replica analysis in [exterior-power-integrality.md](exterior-power-integrality.md). The new deductions await separate review.

## One temperature criterion

Let \(\mu\) be an arbitrary positive Borel measure on \([b,\infty)\), where \(b\) is finite. Fix \(t_0>0\) and assume only

\[
p_1=\int e^{-2\pi t_0E}\,d\mu(E)<\infty.
\tag{1}
\]

No atomicity or finite total mass is assumed. Set

\[
p_k=\int e^{-2\pi k t_0E}\,d\mu(E),\qquad
D_\mu(z)=\exp\!\left[\int\log(1+z e^{-2\pi t_0E})\,d\mu(E)\right].
\tag{2}
\]

The branch of the logarithm is zero at \(z=0\). Since \(w=e^{-2\pi t_0E}\le B=e^{-2\pi t_0b}\) and \(\int w\,d\mu<\infty\), this defines an analytic function at least on \(\mathbb C\setminus(-\infty,-B^{-1}]\). Uniform domination on each compact subset follows from \(|\log(1+zw)|\le C_Kw\).

Write

\[
D_\mu(z)=\sum_{n\ge0} e_n z^n,\qquad e_0=1.
\]

The coefficients are finite polynomials in the thermal samples, given recursively by

\[
n e_n=\sum_{k=1}^n(-1)^{k-1}p_k e_{n-k}.
\tag{3}
\]

For example,

\[
e_1=p_1,\quad e_2=\frac{p_1^2-p_2}{2},\quad
e_3=\frac{p_1^3-3p_1p_2+2p_3}{6}.
\tag{4}
\]

**Theorem.** Under (1), the following conditions are equivalent:

1. \(\mu\) is a locally finite sum of atoms with positive integer masses, including the possibility \(\mu=0\).
2. \(e_n\ge0\) for every \(n\ge1\).

Thus a single temperature and all its positive integer multiples detect both discreteness and integrality.

The condition can equivalently be weakened to nonnegativity of all sufficiently high coefficients: subtracting a finite Taylor polynomial does not affect the finite-radius argument below. Consequently every nonintegral positive measure has infinitely many strictly negative coefficients.

### Integer measure implies coefficient positivity

For an integer measure, list every unit copy of every atom, with thermal weights \(w_i>0\). Then \(\sum_iw_i<\infty\), and

\[
D_\mu(z)=\prod_i(1+zw_i).
\tag{5}
\]

The product converges uniformly on compact subsets of \(\mathbb C\). Its coefficients are nonnegative elementary symmetric sums; they are finite because \(e_n\le p_1^n/n!\). This proves the forward implication.

### Positive coefficient implies an entire function

The analytic function in (2) has no singularity on the positive real axis. If all Taylor coefficients are nonnegative, its power series therefore has infinite radius of convergence by the Pringsheim principle; see [Flajolet–Sedgewick, Theorem IV.3](https://algo.inria.fr/flajolet/Teach/fascII.pdf).

Here is the short argument needed in this application. Suppose the radius were a finite \(R>0\). Analyticity through \(R\) bounds the derivatives there by \(|D_\mu^{(k)}(R)|/k!\le M\rho^{-k}\) for some \(\rho>0\). For every fixed \(k\), monotone convergence of the nonnegative differentiated series as \(r\uparrow R\) identifies its sum with \(D_\mu^{(k)}(R)\). Consequently, for \(0<\delta<\rho\), Tonelli's theorem and the binomial formula give

\[
\sum_{n\ge0}e_n(R+\delta)^n
=\sum_{k\ge0}\frac{\delta^k}{k!}D_\mu^{(k)}(R)<\infty,
\]

contradicting the radius \(R\). Hence \(D_\mu\) is entire.

### Entire logarithmic derivative forces counting mass

Push \(\mu\) forward under \(E\mapsto w=e^{-2\pi t_0E}\), retaining the name \(\mu\) on \((0,B]\). The finite positive measure

\[
d\nu(w)=w\,d\mu(w)
\]

has no atom at zero. On the cut plane,

\[
\frac{D_\mu'(z)}{D_\mu(z)}
=\int\frac{w}{1+zw}\,d\mu(w).
\tag{6}
\]

The left side is meromorphic on all of \(\mathbb C\). Its poles are simple, and their residues are the positive integer orders of the corresponding zeros of \(D_\mu\). Because the right side is analytic away from the negative cut, every zero of \(D_\mu\) lies on that cut.

For \(s\notin[0,B]\), define the Cauchy transform of the finite measure \(\nu\):

\[
T(s)=\int\frac{d\nu(w)}{s-w}
=\frac1s\frac{D_\mu'(-1/s)}{D_\mu(-1/s)}.
\tag{7}
\]

On any compact interval inside \((0,B]\) containing no transformed zero of \(D_\mu\), the last expression continues analytically across the real line and is real there. The Stieltjes inversion formula therefore gives zero \(\nu\)-mass on that interval. Explicitly, at continuity endpoints,

\[
\nu((u,v))=-\lim_{\epsilon\downarrow0}\frac1\pi
\int_u^v\operatorname{Im}T(x+i\epsilon)\,dx;
\tag{8}
\]

this follows directly by integrating the Poisson kernel against the finite measure \(\nu\).

If \(D_\mu\) has a zero of order \(m\) at \(z=-1/w_*\), then (7) has residue \(m w_*\) at \(s=w_*\). Thus \(\nu\) has mass \(m w_*\) there, and \(\mu\) has mass exactly \(m\). Zeros of a nonzero entire function cannot accumulate at a finite point. It follows that \(\mu\) has only finitely many atoms in each interval \([\epsilon,B]\), all of integer mass. Pulling back to energy proves the reverse implication and local finiteness. There is no additional mass at infinite energy: \(\nu(\{0\})=0\) by its definition. \(\square\)

## Spin resolution

For the modular problem, put \(a=(c-1)/12\) and let

\[
\Omega_g=\{(E,J):E\ge\max(g,|J|),\ J\in\mathbb Z\}.
\]

Allow an arbitrary positive Borel measure \(\mu\) on \(\Omega_g\), with all-temperature thermal convergence. Write its spin-row restrictions as \(\mu_J\), and define

\[
p_{J,k}=\int e^{-2\pi k t_0E}\,d\mu_J(E),\qquad
n e_{J,n}=\sum_{k=1}^n(-1)^{k-1}p_{J,k}e_{J,n-k}.
\tag{9}
\]

The preceding theorem gives the exact equivalence

\[
\boxed{\mu\text{ is an integer counting measure on }\Omega_g
\quad\Longleftrightarrow\quad
e_{J,n}\ge0\ \text{for every }J\in\mathbb Z,\ n\ge1.}
\tag{10}
\]

Only finitely many spin rows meet a bounded energy band, so rowwise local finiteness implies full local finiteness. No parity assumption is needed.

The row samples are determined by the primary transform:

\[
P_\mu(x+iy)=\int e^{-2\pi yE+2\pi ixJ}\,d\mu(E,J),\qquad
p_{J,k}=\int_0^1 e^{-2\pi iJx}P_\mu(x+ik t_0)\,dx.
\tag{11}
\]

Using only the unrefined \(J\)-sum would establish integer multiplicity of each aggregate energy level. Fractional masses on different spin rows at the same energy could then be hidden. Equation (10) keeps the required joint multiplicity.

The vacuum is excluded from (9). Its signed null-state subtraction is not a positive counting measure. Modularity is imposed separately on the full reduced partition function

\[
F_{a,\mu}(\tau)=\sqrt y\,[V_a(\tau)+P_\mu(\tau)],\qquad
V_a(\tau)=e^{2\pi ay}|1-e^{2\pi i\tau}|^2.
\tag{12}
\]

In particular, neither \(D_{\mu_J}\) nor its coefficient \(e_{J,n}\) is asserted to be a modular partition function.

## Finite nonlinear completion

Fix a compact charge-parameter interval \(K=[a_-,a_+]\subset(0,\infty)\) and a continuous function \(g:K\to(0,\infty)\). Let \(g_0=\min_Kg>0\). Choose a countable dense set of points \(\tau_j\in\mathbb H\), including every \(iy\) with integer \(y\ge2\), and enumerate it once. Fix \(t_0>0\).

**Theorem.** The following statements are equivalent.

1. For some \(a\in K\), an admissible integral spectrum has shifted gap at least \(g(a)\).
2. For every positive integer \(N\), there are \(a_N\in K\) and a finite positive **real-weighted** measure \(\mu_N\) supported on \(\Omega_{g(a_N)}\) such that

    \[
    |F_{a_N,\mu_N}(\tau_j)-F_{a_N,\mu_N}(-1/\tau_j)|\le N^{-1},
    \qquad j\le N,
    \tag{13}
    \]

    and

    \[
    e_{J,n}(\mu_N)\ge-N^{-1},\qquad |J|\le N,\quad1\le n\le N.
    \tag{14}
    \]

The atoms in statement 2 need not have integer masses. They may depend on \(N\), and the same statement would hold if arbitrary positive measures were permitted instead.

**Proof.** An exact integer spectrum can be truncated at sufficiently large energy to make every crossing residual in (13) small. Truncation preserves integer multiplicity, so all its coefficients in (14) are nonnegative. This proves necessity.

For sufficiency, the imaginary-axis crossing samples give automatic thermal bounds, exactly as in [integrality transfer](integrality-transfer.md#compact-charge-window). The argument uses positivity, not integer mass: for \(P_N(y)=P_{\mu_N}(iy)\) and an eventually included integer \(y\),

\[
\left(1-y e^{-2\pi g_0(y-1/y)}\right)P_N(1/y)
\le \max_{a\in K}|yV_a(iy)-V_a(i/y)|+\frac{\sqrt y}{N}.
\tag{15}
\]

Choose \(y\) large enough that the parenthesis is positive. For any prescribed \(t>0\), it can also be chosen with \(1/y\le t\). This bounds \(P_N(t)\) uniformly on the tail of the sequence. Hence a subsequence has \(a_N\to a_*\in K\) and positive vague limit \(\mu_*\), supported on \(\Omega_{g(a_*)}\). At this stage the limit may still be continuous.

For every \(t>0\),

\[
\int_{E>L}e^{-2\pi tE}\,d\mu_N
\le e^{-\pi tL}P_N(t/2).
\tag{16}
\]

The uniform bound at \(t/2\) therefore promotes vague convergence to convergence of all thermal transforms, uniformly on compact subsets of \(\mathbb H\), and of each row sample \(p_{J,k}\). Since each \(e_{J,n}\) is a finite polynomial in those samples, (14) implies \(e_{J,n}(\mu_*)\ge0\) for every fixed row and order. Equation (10) now makes \(\mu_*\) an integer counting measure.

Taking limits in (13) gives \(S\)-invariance on the dense set and hence everywhere by continuity. Integer spin gives \(T\)-invariance. The vacuum alone is not modular for \(a_*>0\), so \(\mu_*\ne0\). Thermal convergence, uncensored support, local finiteness, and the unique vacuum follow from the construction. This proves sufficiency. \(\square\)

### Finite variable bound

At level \(N\), the observations consist of at most \(2N\) real crossing components and \(N(2N+1)\) real row samples \(p_{J,k}\). Their total dimension is

\[
m_N=2N^2+3N.
\tag{17}
\]

For a fixed \(a_N\), conic Carathéodory reduction replaces any finite real-weighted feasible measure by one with at most \(m_N\) atoms and exactly the same observation vector. This follows by deleting a positive coefficient along a linear dependence until at most \(m_N\) columns remain. All polynomials in (14) are unchanged. To turn an all-level hierarchy of general positive measures into the finite-atomic version, use a measure feasible at level \(2N\), truncate and approximate its finitely many level-\(N\) observations, and then apply the reduction. Continuity of the finitely many coefficient polynomials lets the approximation fit inside the unused \(1/(2N)\) tolerance.

Thus the hierarchy has finitely many real energy and multiplicity variables and finitely many integer-spin labels at each level. It does not require a preset energy grid or integer multiplicity variables. The energies and spin labels are unbounded, and the crossing functions are exponential rather than polynomial in those variables; (17) is not a claim of an immediately decidable semialgebraic program. The new algebraic feature is that every multiplicity condition is a polynomial inequality in finitely many thermal samples.

## A continuum diagnostic

The criterion detects more than noninteger total mass. Let the thermal weight variable have the continuous measure \(d\mu(w)=4\,dw\) on \([1/2,1]\). Its total mass is the integer two, but

\[
p_k=\frac4{k+1}(1-2^{-k-1}),\qquad
(e_0,e_1,e_2,e_3,e_4)
=\left(1,\frac32,\frac{13}{24},0,-\frac1{5760}\right).
\tag{18}
\]

The fourth condition excludes it. These fractions were evaluated directly with rational arithmetic using the recurrence (3). Multiplying every \(w\) by a fixed \(r\in(0,1)\) places the corresponding energy measure above a strictly positive gap and multiplies \(e_n\) by \(r^n\), leaving the violation intact. This is an illustration of the measure criterion, not a modular counterexample.

## Consequence for the research objective

For any fixed compact charge window with a positive required shifted gap, failure of integral modular existence is witnessed by some finite level of (13)–(14). Otherwise the theorem would construct an exact integral limit. This is a completeness statement for nonlinear exclusion, including the passage from continuous measures to the specified discrete class.

For a proposed lower slope \(r>1/12\), one can instead choose compact windows \(K_m\) whose lower endpoints tend to infinity and impose \(g_m(a)=r(12a+1)-a>0\). Feasibility of every level inside each fixed window produces an exact admissible sequence with slope at least \(r\). As in the existing compactness criterion, charge must remain bounded while the hierarchy level tends to infinity inside one window. Finite data whose charges escape with their accuracy do not meet this requirement.

The hierarchy exposes a new possible mechanism for an integrality-sensitive bound: combine modular crossing with spin-resolved coefficient positivity rather than only a linear positive-real cone. Its effectiveness at large charge remains open. The companion replica analysis shows why unfiltered hot-temperature coefficients can remain positive through exponentially large orders even for nonintegral spectra. Localized or spin-resolved constraints, and control of the near-extremal spectrum, are therefore substantive targets. No asymptotic certificate or all-level feasibility argument is supplied here, so the physical bracket and the unresolved status of \(\gamma_{\mathbb Z}\) are unchanged.
