# Finite prefix with a positive real tail

## Result

At $a=30$ and exact shifted gap $b=6$, the integer prefix in `frozen24-prefix.csv` has a unit scalar pin at $E=6$ and eight additional parity rows at energies $45/2,91/4,91/4,93/4,47/2,47/2,95/4,24$. It has 16 signed support points. A strictly positive real tail above $H=24$ satisfies **146 full $S$-crossing samples exactly**, including the previously unfitted point $63/512+(1831/2048)i$ and the thermal anchor $2i$. All spins are integers and every support point obeys $E\ge |J|$.

The tail has 271 parity rows, or 514 signed support points, with $97/4\le E\le120$ and $|J|\le23$. The prefix is integer; the tail weights are exact positive real numbers defined by finite analytic linear systems. The balls in `frozen24-tail.csv` enclose those exact weights. Their displayed midpoints are not substituted as exact coefficients.

The direct Arb thermal computation certifies

\[
P(1/2)<M_{30,6,2}(0),\qquad
M_{30,6,2}(0)-P(1/2)>5.8673\times10^{139}.
\]

The cap is approximately $1.06216\times10^{164}$, the integer prefix contributes approximately $1.01481\times10^{112}$, and the total real tail mass is approximately $5.64095\times10^{327}$. These large but finite masses are reported explicitly.

A positive 146-column reserve above 24 has full crossing rank. Together with the unused cap it gives an invertible 147-dimensional correction system. Its certified neighborhood contains the closed infinity-norm ball of radius $6.84\times10^{-59}$ in the normalized coordinates defined below. Thus the witness has a quantitative finite reserve, rather than positivity and rank alone.

This is one finite prefix extension. It neither proves full modularity nor supplies an all-stage extension argument or a new bound on $\kappa$. A fixed independent unfitted point still has a large absolute crossing error.

## Sample

`pin20-sample.json` stores all 146 rational sample points. They consist of the earlier 121 samples, the previously worst holdout point, and 24 new rational local samples. Every equation is retained. Opposite spins receive equal weights, so the imaginary part of every full crossing equation vanishes identically; the 146 real equations enforce the remaining part.

The positive-real LP first found a square support for the pin-only prefix with strict cutoff 20. Its minimum tail energy is actually $45/2$. `pin20-certificate.json` certifies the resulting exact linear-system solution. The LP's approximate coefficients are used only to discover support, and are discarded by certification.

The new frozen prefix is derived from that feasible real witness. It is **not** the unrelated old 121-sample candidate's integer prefix. Attempts to preserve the old low rows at cutoff 24 or 25 returned numerical solver failures; a pin-only cutoff-25 finite-grid LP returned infeasibility. None of these outcomes excludes a continuum tail.

| Search | Frozen prefix | Strict tail cutoff | Finite-grid outcome |
|---|---|---:|---|
| `pin20` | Unit pin | 20 | Positive exact 146-row real witness certified |
| `pin25` | Unit pin | 25 | Grid LP infeasible; no continuum conclusion |
| `low24` | Old integer rows through 24 | 24 | HiGHS returned “Not Set” |
| `low25` | Old integer rows through 25 | 25 | HiGHS returned “Unknown” |

Each search has a saved summary, exact prefix, and exact sample manifest. Discovery used one finite rational support grid and a 60-second solver limit per case. No continuum dual certificate is claimed.

## Exact construction

For $z_i=x_i+iy_i$, write $S z_i=x'_i+iy'_i=-1/z_i$, and define

\[
\begin{aligned}
k_i(E,J)&=\sqrt{y_i}e^{-2\pi y_iE}\cos(2\pi x_iJ)
 -\sqrt{y'_i}e^{-2\pi y'_iE}\cos(2\pi x'_iJ),\\
\lambda_i&=\exp\!\left(-\frac{60\pi}{\min(y_i,y'_i)}\right),\\
C(E,J)&=\exp\!\left(2\pi\sqrt{30}\,[\sqrt{E+J}+\sqrt{E-J}]\right).
\end{aligned}
\]

A positive-spin column represents the total weight of its parity pair, so each sign has half that weight. A scalar column represents its sole weight. For either kind, the coefficient variable $u$ represents total weight $C(E,J)u$. The matrices below have entries $\lambda_i C(E,J)k_i(E,J)$, and the exact right-hand side subtracts the fixed vacuum and unit pin.

Let $A\in\mathbb R^{146\times146}$ be the pin-only feasible support matrix from `pin20-active.csv`, and let $B\in\mathbb R^{146\times146}$ use `reserve-support.csv`, whose energies are all strictly above 24. Arb certifies that both are invertible. Set

\[
u^{(0)}=A^{-1}b,\qquad
\varepsilon=10^{-40},\qquad
u=u^{(0)}-\varepsilon A^{-1}B\mathbf1.
\]

All coordinates of $u$ remain positive. Their largest relative change is less than $3.128\times10^{-37}$. Adding reserve coefficients $\varepsilon\mathbf1$ restores the original crossing equations exactly.

For every original support point at $E\le24$, freeze the floor of its exact per-sign weight, with the same integer on both signs. The eight resulting integers, together with the unchanged pin, are saved in `frozen24-prefix.csv`. The floor is certified to be unique; none is inferred from a rounded decimal midpoint. Let $d_j\ge0$ denote the removed total weight divided by its reference $C_j$. Define the final reserve coefficients by

\[
v=\varepsilon\mathbf1+B^{-1}\sum_{E_j\le24}A_jd_j.
\]

The other original coefficients remain $u_j$. This formula cancels the rounding error exactly. Arb certifies $v_j>0$, with

\[
\max_j\frac{|v_j-\varepsilon|}{\varepsilon}
 <2.909\times10^{-101}.
\]

This ratio concerns the reserve's scaled coefficients, not a crossing residual, relative vacuum error, or new $\kappa$ resolution. Equal support coordinates are combined when writing the tail CSV.

## Reserve neighborhood

The 146 crossing right-hand sides use the individual factors $\lambda_i$ above. The additional coordinate is the available thermal cap divided by the fixed positive number $M=M_{30,6,2}(0)$. A neighborhood bound in these coordinates is not an unscaled absolute crossing bound.

Keep the integer prefix and the remaining original tail coefficients fixed. Let

\[
t_j=\frac{C_j e^{-\pi E_j}}M,\qquad
h=\frac{M-P(1/2)}M>0.
\]

The reserve coefficients $v_j$ and unused normalized cap $h$ solve a system with matrix and inverse

\[
T=\begin{pmatrix}B&0\\t^T&1\end{pmatrix},\qquad
T^{-1}=\begin{pmatrix}B^{-1}&0\\-t^TB^{-1}&1\end{pmatrix}.
\]

The verifier bounds every inverse row in $\ell^1$ and computes half the smallest positive variable divided by its corresponding inverse-row norm. Thus any simultaneous perturbation of all 147 normalized right-hand-side coordinates of infinity norm at most $6.84\times10^{-59}$ leaves at least half of every reserve coefficient and half the unused cap. The support, integer prefix, pin, and purity remain fixed.

The measured local crossing rounding error is less than $1.743\times10^{-144}$; the normalized thermal rounding error is less than $2.058\times10^{-195}$. Their joint infinity norm is less than $2.546\times10^{-86}$ times the unrounded interval-certified radius, approximately $6.846151\times10^{-59}$; using the conservative displayed radius $6.84\times10^{-59}$ instead gives a ratio below $2.549\times10^{-86}$. This gives an explicit rounding budget for this finite layer. It supplies no lower bound on reserve size at later stages or after adding arbitrary new equations.

The cap is also evaluated directly as

\[
M_{30,6,2}(0)
=\frac{\sqrt2\,[V(2i)-V(i/2)]}{1-2e^{-18\pi}},\qquad
V(x+iy)=\sqrt y\,e^{60\pi y}
\bigl(1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y}\bigr).
\]

No compact-tail theorem with a strict height margin is applied to the anchor. Its cap-normalized kernel has the nonzero limit

\[
e^{\pi E}k_{2i}(E,J)=\sqrt2e^{-3\pi E}-1/\sqrt2.
\]

The direct finite-support calculation and finite reserve matrix are valid in the presence of this anchor limit.

## Unfitted failure

A fixed 2,400-point rational grid, disjoint from all 146 samples, was evaluated for the pin-only real witness and saved in `pin20-holdout.json`. After freezing the layer, the same representative worst point remains unfitted:

\[
z=\frac{95}{768}+i\frac{679}{768},\qquad
|R(z)|>4.1357\times10^{81},\qquad
\frac{|R(z)|}{\max(V(z),V(Sz))}>6.0183\times10^{-10}.
\]

The new certificate evaluates this point directly with interval arithmetic and excludes zero. The normalized residual is smaller than the earlier 121-sample candidate's representative maximum, but full crossing still fails decisively. Such relative errors do not resolve the exponentially smaller normalized contribution of the unit gap pin.

## Reproduction

From the repository root, a deterministic verification of the frozen rational support takes roughly eight seconds on the original machine. It does not rerun the LP or QR discovery. To keep all canonical output files unchanged, use a separate output directory:

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/prefix-numerics/reserve.py --output-dir /tmp/modular-prefix-verification
```

The default precision is 2,048 bits. An independent 2,304-bit replay is obtained by adding `--precision 2304`. The integer prefix must reproduce byte-for-byte. The real-tail balls and numerical certificates can tighten or change their display precision on replay; the exact analytic definition is unchanged.

`frozen24-certificate.json` binds the verifier source, imported source, rational support files, sample manifest, prefix CSV, and tail enclosure CSV by SHA-256. It records the rank, positive margins, direct cap, rounding budget, fitted residual enclosures, and the unfitted failure. The old immutable source CSV and sample hashes are also checked by `primal.inputs` before every run. Interval linear solving certifies invertibility and encloses the unique exact solution of each square subsystem; fitted residual balls containing zero are supplementary checks, not the sole existence argument.

For exploratory reproduction, `primal.py --name <name> --prefix <pin|old-low> --cutoff <cutoff>` rebuilds the bounded grid LP, while `reserve.py --discover` regenerates a rational reserve basis before certification. Floating-point support choices may vary by numerical library; the saved support makes the certificate replay independent of those choices.

See `review.md` for the independent mathematical audit and higher-precision replay.
