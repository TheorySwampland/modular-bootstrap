# Nonlinear constraint from integer thermal atoms

Checked on 12 September 2026 against the full [entry](../ENTRY.md) and [statement](../input/statement.md). This note supplements [integer-transform-route.md](integer-transform-route.md) and [source-audit.md](source-audit.md). It isolates an exact nonlinear consequence of integer multiplicities, gives its direct modular application and large-\(c\) scale, and records a bounded update of the primary literature. It proves neither conjecture C nor a counterexample.

## Primary mechanism and its scope

[Chiang–Huang–Huang–Li–Rodina–Weng, *The Geometry of the Modular Bootstrap*, arXiv:2308.11692v3](https://arxiv.org/html/2308.11692v3), revised 25 January 2024, remains the current listed version. Section 5.1 expands integer multiplicities into repeated unit contributions and describes their nonconvex Minkowski sum. Section 5.1.1 identifies its two-coordinate boundary; §5.2 treats a lower gap without requiring a state at that endpoint. These ingredients give a nonlinear restriction absent from the positive real-weight cone. The all-spin spectrum projects to the dimension-only integer spectrum used there, so this necessary restriction needs neither parity nor a uniform twist gap.

The higher-dimensional boundary pattern in §5.1.3 is explicitly conjectured. Section 5.3 and §6 leave the effect of growing derivative order at large \(c\) unresolved; §6 also leaves simultaneous spin and multiplicity integrality unexplored. The paper's critical gap near \(c/12\) concerns boundedness of Taylor data, not a proof of the maximal dimension gap.

The following mass-and-energy formulation is derived independently, including its passage to an infinite spectrum. At \(\beta=2\pi\), it is an invertible linear change of the two nonvacuum thermal Taylor coordinates in that construction. No conjecture about higher-dimensional boundaries is used.

## Exact concentration inequality

Let the nonvacuum primary dimensions satisfy \(\Delta_\alpha\geq g>0\), with \(d_\alpha\in\mathbb Z_{>0}\). For \(\beta>0\), define

$$
\mathcal M(\beta)=\sum_\alpha d_\alpha e^{-\beta\Delta_\alpha},
\qquad
\mathcal E(\beta)=\sum_\alpha d_\alpha\Delta_\alpha e^{-\beta\Delta_\alpha},
\qquad
L=e^{-\beta g}.
\tag{1}
$$

All-temperature convergence makes both sums finite. Expand each multiplicity into \(d_\alpha\) unit entries and write

$$
x_i=e^{-\beta\Delta_i}\in(0,L],
\quad
M=\sum_i x_i=\mathcal M(\beta),
\quad
k=\left\lfloor\frac ML\right\rfloor,
\quad
r=M-kL,
\quad
\theta=\frac rL\in[0,1).
\tag{2}
$$

For a finite list and a convex function \(\phi\) on \([0,L]\), with \(\phi(0)=0\), replacing two interior entries \(x,y\) by

$$
\min(L,x+y),\qquad \max(0,x+y-L)
\tag{3}
$$

preserves their sum and does not decrease the sum of their \(\phi\)-values. Iteration leaves \(k\) entries equal to \(L\) and at most one entry \(r\). Thus

$$
\sum_i\phi(x_i)\leq k\phi(L)+\phi(r).
\tag{4}
$$

Apply this first to \(\phi(x)=x\log x\), with \(0\log0=0\). For a countably infinite list the logarithmic sum converges absolutely, since

$$
0\leq-\sum_i x_i\log x_i
=\beta\mathcal E(\beta)
\leq \frac2e\mathcal M(\beta/2)<\infty.
\tag{5}
$$

Finite truncation proves (4) in this case: its right side is continuous as a function of \(M\), including at multiples of \(L\). Consequently

$$
\boxed{
\mathcal E(\beta)\geq
g\mathcal M(\beta)
+\frac{L}{\beta}\theta\log\frac1\theta.
}
\tag{6}
$$

The correction is defined to be zero at \(\theta=0\). Applying the same argument to \(\phi(x)=x^p\), for any real \(p>1\), gives another exact constraint:

$$
\boxed{
\mathcal M(p\beta)
\leq L^p(k+\theta^p)
=L^{p-1}\mathcal M(\beta)-L^p(\theta-\theta^p).
}
\tag{7}
$$

Convergence here follows directly from \(x_i^p\leq L^{p-1}x_i\). Both statements apply to the full all-spin primary spectrum after summing spins, and separately to any selected subset with a known lower dimension bound.

The bounds are sharp among integer spectra constrained only by \(M\) and \(g\): take \(k\) unit states at \(g\), and, when \(r>0\), one at \(-\beta^{-1}\log r\). These can all have spin zero and strictly positive left and right weights. This sharpness example is only kinematic; it does not solve modular crossing.

Exact integrality is essential. A single atom of multiplicity \(3/2\) at \(g\) has \(M=3L/2\), \(\mathcal E=gM\), and \(\mathcal M(p\beta)=3L^p/2\). It violates (6) and (7), whose positive improvements are respectively \(L\log2/(2\beta)\) and \(L^p(1/2-2^{-p})\). In particular, a lower bound of one on each nonzero real multiplicity would not suffice.

The improvement in (7), divided by \(p-1\), tends to \(L\theta\log(1/\theta)\) as \(p\downarrow1\). Differentiating the thermal mass therefore recovers exactly the improvement in (6).

## Exact modular application

Use the unit's convention \(c_L=c_R=c\), \(a=(c-1)/12\), and the reduced thermal function

$$
F(y)=\sqrt y\,|\eta(iy)|^2Z(iy,-iy)
=\sqrt y\,e^{2\pi ay}
\left[(1-e^{-2\pi y})^2+\mathcal M(2\pi y)\right].
\tag{8}
$$

Its exact \(S\) invariance gives \(F(y)=F(1/y)\), hence \(F'(1)=0\). Put

$$
\beta_0=2\pi,\qquad
b=\frac1{4\pi},\qquad
q_0=e^{-2\pi},\qquad
C_a=(a+b)(1-q_0)^2+2q_0(1-q_0).
\tag{9}
$$

Differentiating (8), justified by all-temperature convergence, gives

$$
\mathcal E(\beta_0)
=(a+b)\mathcal M(\beta_0)+C_a.
\tag{10}
$$

The complete vacuum null factor is retained in \(C_a\). Thus, when \(g>a+b\), every member of \(\mathcal T_c\) whose gap is at least \(g\) obeys the nonlinear modular cut

$$
\boxed{
(g-a-b)\mathcal M(\beta_0)
+\frac{e^{-\beta_0g}}{\beta_0}
\left\{e^{\beta_0g}\mathcal M(\beta_0)\right\}
\log\!\frac1{\left\{e^{\beta_0g}\mathcal M(\beta_0)\right\}}
\leq C_a.
}
\tag{11}
$$

Braces denote fractional part, with the zero convention from (6). Omitting its second term gives the positive real-measure upper bound used in [thermal-control.md](thermal-control.md). Equation (11) strengthens that bound whenever the fractional part is nonzero. It is a necessary condition, not a sufficient characterization of integer modular data.

## Scale under a fixed violating gap

Suppose \(c\) ranges through an unbounded sequence and

$$
g\geq(1/12+\varepsilon)c,
\qquad \varepsilon>0.
\tag{12}
$$

At every fixed \(0<y<1\), the already established [thermal estimate](thermal-control.md), equations (7)–(8), implies

$$
\frac1c\log\mathcal M(2\pi y)
=\frac{\pi}{6}(1/y-y)+o(1).
\tag{13}
$$

Set \(\beta=2\pi y\) and denote the additive improvement in (6) by

$$
D_\beta=\frac{L}{\beta}\theta\log\frac1\theta.
\tag{14}
$$

Since \(0\leq\theta\log(1/\theta)\leq1/e\), (12)–(13) give

$$
0\leq\frac{D_\beta}{\mathcal M(\beta)}
\leq\frac{L}{e\beta\mathcal M(\beta)}
\leq\frac1{e\beta}
\exp\!\left\{-c\left[\frac{\pi}{6y}+2\pi\varepsilon y\right]+o(c)\right\}.
\tag{15}
$$

This is the additive improvement to the lower bound on the mean thermal dimension. The dimensionless correction relative to \(g\mathcal M(\beta)\) has an additional factor \(1/g\). For a larger actual gap the upper envelope in (15) is smaller; the exact oscillating fractional-part correction need not be monotone in \(g\).

Likewise, the improvement in (7) obeys

$$
0\leq L^p(\theta-\theta^p)
\leq (p-1)p^{-p/(p-1)}L^p.
\tag{16}
$$

There is no nonzero lower bound on either improvement without controlling the fractional part. Leading exponential thermal asymptotics cannot determine this quantity: resolving a fixed-width window in \(\mathcal M(\beta)/L\) requires absolute control of \(\mathcal M(\beta)\) on the scale \(L\). Equation (15) quantifies how small that scale is relative to the known thermal mass.

This does not prove that every nonlinear integer method is ineffective. It shows why these exact mass-and-energy or two-temperature cuts need additional precision before they can exclude a fixed violating gap. A concrete next target is an exact modular restriction on a joint thermal-data region that avoids the allowed fractional-part bands, or a higher-coordinate integer constraint with a provably larger effect. Neither follows from the leading thermal law alone.

## Bounded current source update

The following primary sources were checked at their latest listed versions on the date above. This update targets possible new gap results and does not repeat the Fourier-quasicrystal or finite integer optimization audits already in [integer-transform-route.md](integer-transform-route.md).

| Primary version | Checked evidence and applicability |
|---|---|
| [Erramilli, *Upgrading Extremal Flows in the Space of Derivatives*, 2604.24839v1](https://arxiv.org/pdf/2604.24839v1), 27 April 2026 | Section 6.4 studies \(c=5\), increasing numerical functional dimension from \(N=7\) to \(22\). The nonlinear extremal-flow equations optimize a finite positive real-weight bootstrap. They do not add an exact integer constraint or prove a large-\(c\) gap theorem. |
| [Ghosh–Kumar–Niarchos–Stergiou, *Neural Spectral Bias and Conformal Correlators II: Modular and Annulus Bootstrap*, 2607.24913v1](https://arxiv.org/pdf/2607.24913v1), 27 July 2026 | Equations (2.11)–(2.12) restrict the torus reconstruction to diagonal kinematics; the adjacent discussion postpones the full-plane extension. Equation (3.6) takes a gap as input. The reconstruction is not a universal all-spin gap bound or a verified complete integer modular spectrum. |
| [Ghosh–Pal, *Pure gravity OPE density for genus-two handlebody in \(\mathrm{AdS}_3\)*, 2608.16985v1](https://arxiv.org/html/2608.16985v1), 17 August 2026 | Equation (51) retains the MWK genus-one partition function; (61) and (79) describe continuous densities. The genus-two construction does not replace them by positive integer discrete torus data. Its higher-genus density conclusions impose a structure outside the unit's torus-only assumptions. |

The arXiv record of [Tierz, 2512.00361](https://arxiv.org/abs/2512.00361), still lists only v1; the formula failures in the existing audit therefore have no revised version to assess. The focused search located no new proof or counterexample covering the full class in the entry. This is a statement about the checked sources, not an exhaustive absence theorem.

## Verification

An independent checker accepted the complete artifact after verifying the convex transfer, the countably infinite limit, sharpness in the kinematic mass-and-cap class, the fractional-multiplicity counterexample, the self-dual vacuum normalization, and the constants in (15)–(16). The coordinate change to the primary geometry source was also checked explicitly. The literature update was separately checked by a source-review agent from primary full text. No finite numerical result or higher-dimensional boundary conjecture is used in (1)–(16).
