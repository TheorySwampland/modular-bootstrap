# Independent observation-geometry review

## Verdict

Lacia independently reviewed [universal-residual.md](universal-residual.md), [vacuum-fiber.md](vacuum-fiber.md), and [jet-frame.md](jet-frame.md), including the actual-vacuum embedding and the Laguerre thermal-cap correction. A second reviewer checked the complete jet argument, and a further read-only check covered its off-center remainder. No substantive mathematical defect was found.

The actual-vacuum construction is a fixed-stage obstruction inside a verified positive-real fiber. The Laguerre result is a constructive correction for an actual nearby-shell discrepancy, with an explicit reserve cost. These statements have different scopes and are compatible. Neither proves an all-stage integer spectrum or a value of $\kappa_*$.

Two hypothesis clarifications were requested in the jet note: the lower protected prefix must already be integer before calling the whole rounded prefix integer, and differences of full residuals must be stated on the source's convergence domain. The finite signed correction itself converges at every positive temperature. Both clarifications are now incorporated in the source. These are domain clarifications, rather than changes to any kernel identity or constant.

## Universal residual

The polynomial measure annihilates the requested observations for the stated reason. A root of multiplicity $d_j+1$ at both $e^{-2\pi y_j}$ and $e^{-2\pi y'_j}$ makes the scalar Laplace transform vanish to that order at both heights. Multiplying by the square-root factor and composing with either smooth height map preserves vanishing of every mixed derivative of total order at most $d_j$. This includes off-axis points. The scalar perturbation is real on the physical upper half-plane, so its imaginary crossing derivatives vanish identically.

The cap root at $e^{-2\pi s}$ annihilates the signed thermal value exactly. Normalizing by the coefficient $\ell^1$ norm gives total variation one; the norm identity follows from the alternating coefficients of a polynomial with positive roots. Repeated and clustered old heights cause no difficulty.

The minimax constant $2(L/4)^m$ is correct for a monic polynomial on an interval of length $L$. In the cancellation estimate, the choice $DA=\log(4/L)+\log T_2$ gives exactly

\[
\frac{T_2}{2}e^{-DE_m}\theta^{-m}
=\frac{\theta}{2}e^{-Db}T_2^{-m}<\frac12.
\]

The inverse-temperature exponential, factor $1/\sqrt{t_*}$, and coefficient normalization then give the stated $c_b e^{-Cm}$ lower bound. The selected new point may depend on the old geometry; the manuscript correctly does not claim a universal fixed point.

The tail estimate is uniform in integer spin because every angular phase equals one on the imaginary axis. The minimum available damping is $2\pi(T_2^{-1}-s)>0$. A difference of two positive measures with thermal cap $M$ has weighted variation at most $2M$, so the delayed-correction conclusion follows when $H/m\to\infty$.

The conditional positive embedding also checks. Smoothing multiplies the Laplace transform by a positive decreasing factor, preserves the zero orders, and can only decrease the direct-to-inverted cancellation ratio. Domination by $\tau_m|\widetilde\xi_m|$ is sufficient for both signs to remain positive. The proposed density lower bound supplies precisely the stated exponentially small amplitude. Merely positive density would not suffice, and the manuscript explicitly retains this quantitative reserve hypothesis and the amplitude cost in the final exponent.

The generic Jordan pair need not have the prescribed vacuum values. That limitation is stated correctly and is resolved only for the concrete fixed-stage construction in the next note.

## Actual vacuum fiber

The important step is the common compensation through the existing finite reserve. It does not assume that the seed contains an atom wherever a negative packet coefficient is located.

The signed scalar packet has total variation one and zero old crossing vector and signed thermal value. Consequently its positive and negative Jordan pieces have identical old vectors and identical thermal values. Adding the same positive geometric tail to both pieces preserves those equalities. The same reserve correction can therefore be applied to both candidates.

For the actual manifest, all original and inverted heights lie between $1/2$ and $2$. The added positive measure has mass at most two, so the displayed bounds $|a_i|<6$ and $q<2$ are valid. Therefore the perturbation has normalized infinity norm below $6\times10^{-60}$, strictly inside the previously certified radius $6.84\times10^{-59}$. The old reserve and unused-cap variables each retain at least half their positive margin.

The first 146 rows cancel the added crossing vector against the prescribed vacuum right-hand side. The last row compensates the thermal coordinate and leaves a positive unused-cap variable. This proves actual vacuum feasibility and the strict cap, not just agreement between two arbitrary old observation vectors. Every compensation atom is above energy 24, so the exact old integer prefix and unit gap pin remain unchanged.

The packet polynomial has the stated 183 distinct height roots. Its transform vanishes at every old and inverted height, independently of the off-axis angular coordinates because its spin is zero. The common geometric tail has transform

\[
\sum_{m\ge1}2^{-m}e^{-2\pi v(303+m)}
=\frac{e^{-608\pi v}}{2-e^{-2\pi v}}.
\]

It has positive mass above every finite cutoff, local finiteness, and convergence at every positive temperature. The remaining correction is finite. Thus the sources genuinely possess removable positive high-energy tails; the later conclusion is not an append-only observation about a finite spectrum.

The conservative signal constants were checked algebraically. At $t_*=7/4$, the inverse polynomial has one negative factor and 182 positive factors. The lower bounds on their magnitudes imply

\[
\frac{\text{absolute direct term}}{\text{absolute inverted term}}
<200e^{-112}<\frac12.
\]

Using $L<2^{183}$ gives the intermediate coefficient bound $\frac16 10^{-366}$ in the packet lower bound. Together with $e^{-960\pi/7}>10^{-188}$, this yields the strict $10^{-555}$ packet signal and $10^{-615}$ difference between the scaled candidates.

At least one fixed member of the pair has residual magnitude above half that difference. A signed correction above $H$ satisfies the weighted-variation estimate with rate $\pi/7$. At $H=4100$ the necessary correction norm is greater than $3.2800\times10^{183}$, whereas $2M<2.2\times10^{164}$. The lower bound only grows with $H$. A cap-preserving positive tail replacement has signed norm at most $2M$, so it is excluded for that member at every larger cutoff as well.

This conclusion freezes a positive-real core. Above 24 that core need not be integer. It does not refute arbitrary integer-prefix selection schemes or show that every member of the finite vacuum fiber is obstructed.

## Laguerre cap correction

The Laguerre normalization, orthogonality, and exact self-dual thermal identity are consistent. The Gaussian translation argument proves $|e^{-x/2}L_n(x)|\le1$ with the stated normalization.

The reproducing kernel matches $e^{-\lambda E}p(E)$ for every polynomial of degree at most $d$. Its extra $L_{d+1}$ mode is orthogonal to all these polynomial rows, so the cap can be restored without changing them. The Laplace transform of that extra mode is $q_s^{d+1}/(\lambda+\sigma)$.

The potentially dangerous denominator in the cap coefficient is handled correctly. The numerator is the same Taylor remainder, and evaluation at $q_s=-r$ gives a positive integral remainder. After multiplication by $e^{\lambda v}$, each integrand has exponential rate

\[
\lambda\frac{1-rt}{1+rt}\in[\sigma,\lambda]
\]

and a polynomial with nonnegative coefficients dominated termwise by $L_{d+1}(-2\lambda v)$. This proves both the coefficient bound and all the derivative majorants. No independent $|q_s|^{-d-1}$ amplification is justified or needed.

The cumulative shell integration by parts correctly retains the endpoint term $K_{d,0}D(H)$. The estimate uses the cumulative discrepancy bound, not an unjustified bound on total variation. The same coefficientwise argument gives the explicit decaying envelope. Each lift has finite unweighted variation, and its thermal norm has the claimed exponentially small factor at the cutoff.

The density estimate has the stated constant:

\[
\mathcal B_d\le2\lambda q_0(d+2)
\exp\!\left[\lambda\ell+2\sqrt{2\lambda(d+1)\ell}\right].
\]

For fixed shell width and $d\le\nu H$, the strict reserve condition is exactly $16\pi\nu\ell<c^2$. Polynomial factors from spin count or projection do not change this strict leading-exponent condition. The existence of such a reserve in a vacuum-feasible all-stage source remains an explicit additional obligation.

## Crossing projection and remainder

The orthogonal projection argument is residual-specific and valid. The coefficient vector $c$ is already an explicit preimage of the actual shell discrepancy under the finite crossing/cap map $B$. Projecting onto the real row space preserves $Bc$ and contracts its Euclidean norm. This does not require full output rank or surjectivity for arbitrary desired residuals.

Applying Cauchy–Schwarz to the finite Laguerre expansion gives exactly the additional factor $\sqrt{S(d+2)}$ in the density bound. The projection acts only on the selected spin sectors, so purity is preserved above the cutoff. It allows primary-transform drift while retaining the requested crossing jet and cap.

The unprojected off-center identity follows by evaluating the same finite expansion at $q_t=(t-1)/(t+1)$. Vandermonde's identity proves the coefficientwise majorant for $L_{n+l}(-x)$; the resulting generating series and its derivatives converge locally uniformly for $|q_t|<1$. This supports the derivative bound needed for the cumulative shell error, including its endpoint contribution. Real angular phases have modulus one, giving the stated sum over spin sectors.

The manuscript correctly does not transfer this unprojected remainder bound to the projected correction. Its separate finite transform formula must be used after projection. Neither formula proves that the cumulative errors in newly introduced derivatives can be repaired at every later stage. That unresolved inheritance problem is not hidden by the local reserve estimate.

## Arithmetic replay

A separate 2,304-bit replay of `certify_vacuum_fiber.py` passed, writing only `/tmp/modular-vacuum-fiber-adaptive-review-2304.json`. It recomputed the original finite prefix certificate in a temporary directory and returned

\[
|R_{\mu^+}(7i/4)-R_{\mu^-}(7i/4)|
\approx1.43024958611\times10^{-539},
\]

with conservative necessary delayed-correction norm

\[
3.28003041452\times10^{183}.
\]

The mathematical review above is essential: the verifier does not explicitly enumerate the infinitely many weights or numerically replace the exact compensation formula. Their positivity and old equations follow from the uniform finite-reserve theorem and the exact packet identities.

Replay command from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/observation-geometry/certify_vacuum_fiber.py --precision 2304 --output /tmp/modular-vacuum-fiber-adaptive-review-2304.json
```

Only this distinct review file was written in the research unit. The source arguments and canonical numerical artifacts were not edited, and no commit was made.

## Source binding

The reviewed source and canonical certificate SHA-256 values are:

| Artifact | SHA-256 |
|---|---|
| `universal-residual.md` | `66a37ff6f4608ed9f960c3cb6523ca3b33b1878b4cf540ac729ae4f42588c3f3` |
| `vacuum-fiber.md` | `31906cab0b956441f6f846ec9a8929093f791529c8fafe084c7218bd9a2ddbb1` |
| `jet-frame.md` | `f43f10cc8b8c4d182dffae0602d988d3d4918f25fcc33eb11b66def5a1f2fb81` |
| `certify_vacuum_fiber.py` | `450a05ebc112a0de9f77493e74320c2b50479a801f19aace689890e4c1d7c2eb` |
| `vacuum-fiber-certificate.json` | `81afafda1e407bd8c5e3e8abe4dac8b4e8d433605828f33580c761e5cd96cfa2` |

The later `interpolation-compatibility.md` is outside this three-file review.
