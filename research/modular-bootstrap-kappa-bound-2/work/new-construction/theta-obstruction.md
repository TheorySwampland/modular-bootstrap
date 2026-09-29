# Theta construction obstruction

This note analyzes Narain theta functions, theta cosets, and central-charge reinterpretation as possible new constructions for the spectrum in [the problem](../../input/problem.md). The arguments are elementary and do not use the older repair construction. They exclude several specific mechanisms; they do not bound the optimum over the full spectral class.

Write

\[
a=\frac{c-1}{12},\qquad x=h-\frac a2,\qquad y=\bar h-\frac a2.
\]

A nonvacuum primary contributes \(q^x\bar q^y\) to the reduced partition function \(F=|\eta|^2 Z\). The pure condition is \(x,y\ge0\), and its reduced energy is \(\widehat E=x+y\). The required positive gap is \(x+y\ge\kappa a>0\), with equality somewhere.

## Common obstruction

Suppose \(W\) is a nonzero modular-invariant function with a locally finite, positive, convergent expansion consisting only of nonvacuum characters at the chosen \(c\), and suppose every term obeys \(x,y\ge0\). Then its spectrum must contain \(x=y=0\).

For completeness, let

\[
F(t)=|\eta(it)|^2W(it)=\sum_\alpha d_\alpha e^{-2\pi t\widehat E_\alpha}.
\]

Modular invariance gives \(F(1/t)=tF(t)\). If the minimum reduced energy were \(\epsilon>0\), convergence at any fixed \(t_0>0\) would give

\[
F(u)\le e^{-2\pi(u-t_0)\epsilon}F(t_0)
\quad(u\ge t_0),
\]

and therefore

\[
F(t)=t^{-1}F(1/t)\longrightarrow0
\quad(t\downarrow0).
\]

Any one positive spectral term instead gives \(\liminf_{t\downarrow0}F(t)\ge d_\alpha>0\), a contradiction. Local finiteness makes the minimum attained; uncensored support makes it nonnegative. The zero-energy state is necessarily the scalar \(h=\bar h=a/2\). If its total multiplicity is \(m\), the same argument yields \(F(t)\sim m/t\) as \(t\downarrow0\).

This is a general obstruction to positive, separately modular-invariant additions. Its full treatment is in the [crossing and rigidity analysis](../convex-formulation/duality.md). The applications below explain what the obstruction means for theta constructions.

## Narain origin

For an even self-dual lattice \(\Gamma\) of signature \((1,1)\), with a choice of positive and negative subspaces, define

\[
\Theta_\Gamma(\tau,\bar\tau)
=\sum_{p\in\Gamma}q^{p_L^2/2}\bar q^{p_R^2/2}.
\]

The scalar partition function \(W_\Gamma=\Theta_\Gamma/|\eta|^2\) is modular invariant. At any target \(c>1\), it has the formal nonvacuum-character interpretation

\[
h_p=\frac{c-1}{24}+\frac{p_L^2}{2},\qquad
\bar h_p=\frac{c-1}{24}+\frac{p_R^2}{2}.
\]

The lattice origin supplies one state at \(h=\bar h=(c-1)/24\). Changing the Narain radius changes the nonzero lattice lengths but cannot remove this state. Thus this reinterpretation has reduced gap zero and no target vacuum. Adding it positively to a putative positive-gap target partition function destroys that gap.

Simply deleting the origin is not modular covariant: \(\Theta_\Gamma-1\) fails the weight-\((1/2,1/2)\) transformation because the subtracted constant does not have that weight. A translated lattice can avoid the origin, but modular inversion generally mixes its theta function with other cosets. Positive coefficient completion of this mixing cannot evade the common obstruction.

## Finite discriminant completion

Let \(L\) be an even integral lattice of signature \((1,1)\), and let \(D=L^*/L\). Its coset theta functions obey

\[
\Theta_\mu(-1/\tau,-1/\bar\tau)
=|\tau|\sum_{\nu\in D}S_{\mu\nu}\Theta_\nu(\tau,\bar\tau),
\qquad
S_{\mu\nu}=\frac{e^{-2\pi i b(\mu,\nu)}}{\sqrt{|D|}},
\]

where \(b\) is the discriminant pairing. There is no signature phase because the signature difference is zero.

Consider \(F=\sum_\mu n_\mu\Theta_\mu\), with \(n_\mu\ge0\), and impose coefficient invariance \(n^T S=n^T\), as well as the required \(T\) condition. Its trivial component satisfies

\[
n_0=\frac1{\sqrt{|D|}}\sum_{\mu\in D}n_\mu.
\]

Consequently every nonzero such combination has \(n_0>0\) and contains the origin. Neither a single nontrivial shifted coset nor a positive union avoiding the trivial coset solves the modular-invariance condition.

There are two qualifications.

* This is a statement about a **linear invariant vector of indefinite-lattice theta functions**. It should not be confused with the matrix modular-invariance condition for a sesquilinear expression in holomorphic theta functions.
* Theta functions can have linear dependencies, for example \(\Theta_\mu=\Theta_{-\mu}\). Coefficient invariance is a convenient sufficient construction condition; function invariance need not force it for every redundant presentation. The common obstruction applies directly to the function and removes this possible loophole whenever its total spectrum is positive, locally finite, and uncensored.

For comparison, let \(\theta^L_\mu\) and \(\theta^R_\nu\) be holomorphic theta vectors of equal rank, and consider

\[
F=\sum_{\mu,\nu}M_{\mu\nu}\theta^L_\mu\overline{\theta^R_\nu},\qquad M_{\mu\nu}\ge0.
\]

With column-vector conventions, coefficient invariance means

\[
M=S_L^T M\overline{S_R}.
\]

The trivial columns of the finite Fourier matrices have constant positive entries after the common weight phases are separated. Hence

\[
M_{00}=\frac{1}{\sqrt{|D_L||D_R|}}\sum_{\mu,\nu}M_{\mu\nu}>0
\]

for every nonzero coefficient-invariant matrix of this type. Thus the matrix argument also forces a trivial/trivial theta term, but it uses a different invariance equation. Rank one on each side supplies exactly the reduced weight needed here. For higher ranks, additional factors are needed before the expression can be a target reduced partition function; the matrix identity alone does not establish a target spectral gap.

## Central-charge reinterpretation

A tempting approach is to take a known modular-invariant partition function at some \(c_0\) and reinterpret exactly the same function at a continuous target \(c\). A leading term originally of weight \(h\) then has target weight

\[
h'=h+\frac{c-c_0}{24},
\]

as follows from matching \(h-c_0/24=h'-c/24\). In particular, the old identity has target weight \((c-c_0)/24\), whereas the target nonvacuum threshold is \((c-1)/24\). The difference is

\[
\frac{c-c_0}{24}-\frac{c-1}{24}
=-\frac{c_0-1}{24}.
\]

For \(c_0>1\), increasing \(c\) therefore leaves the old identity strictly below the required nonvacuum threshold, and it ceases to be the target identity. No amount of increasing \(c\) repairs this difference. For \(c_0=1\), it lies exactly at threshold and still does not supply the target identity. A reinterpretation of an existing vacuum module also introduces the \((1-q)\) subtraction when expressed in generic nonvacuum characters; one cannot assume all reinterpreted coefficients remain positive.

The \(d\)-boson Narain function makes the issue explicit:

\[
Z_d=\frac{\Theta_{d,d}}{|\eta|^{2d}},\qquad
|\eta|^2Z_d=\frac{\Theta_{d,d}}{|\eta|^{2(d-1)}}.
\]

Its leading reduced left exponent is \(-(d-1)/24\), so its target left weight is \((c-d)/24\), below threshold by \((d-1)/24\) when \(d>1\). This discrepancy is independent of the target central charge and of the Narain moduli.

One could try to remove the reinterpreted leading sector and add the correct target vacuum. Such replacement is no longer a simple reinterpretation and requires a new simultaneous modular completion. Neither removing the lattice origin nor adding the target vacuum character alone supplies one.

## Scope

These obstructions cover positive modular-invariant theta additions, positive finite-discriminant completions, and central-charge reinterpretation of fixed partition functions. They do not exclude a signed modular deformation \(\delta Z\) whose negative terms cancel parts of a starting spectrum while \(Z+\delta Z\) remains positive. They also do not exclude a genuinely new construction in which the polar vacuum and the entire nonvacuum spectrum are solved for together. The difference of two positive-gap solutions would itself be a signed homogeneous modular invariant, outside the positivity hypothesis above.

The conclusions hold at every real \(c>1\) where the stipulated character decomposition is used. They do not assume integer central charge, and they do not supply a universal upper bound on \(\kappa_*\).
