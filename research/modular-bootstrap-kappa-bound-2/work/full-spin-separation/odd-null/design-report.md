# A finite product-filter design experiment

Date: 2026-09-29. At \(A=100\) and proposed gap \(g=80.38\), the tested product-filter designs do not provide a full-spin separator. The comparable-scale design has a rigorous finite positive dual witness, including the mixed basis of 28 angular filters. This excludes every signed coefficient vector on those exact nodes. A broad-node fit passes its finite training objective but fails explicit physical points beyond that training range. No universal gap bound follows from either result.

## Design

The filters are the exact finite-atom functionals \(\mathcal A_{m,r}\) and complete vacua \(K_{m,r}\) in the [odd-window report](REPORT.md). Their direct multiplier is

\[
p_{m,r}(J)=\prod_{k=0}^{m-1}
\left[\cos\frac{LJ}{2m}-\cos\frac{L(2k+1)}{2m}\right]^2,
\quad L=\frac{\pi}{1+r^2},\quad t=\frac{\pi r}{1+r^2}.
\]

All \(4m+1\) Fourier atoms are retained. Exact rational phases identify the integer-spin zeros before numerical evaluation. The comparable-scale grid is

\[
R_{\rm near}=\{0.970,0.975,0.980,0.985,0.990,0.995,1\},
\]

and the broad grid is

\[
R_{\rm broad}=\{0.1,0.15,0.2,0.3,0.4,0.6,0.8,1\}.
\]

For a finite basis indexed by \(i\), all computed complete vacua \(K_i\) are positive. Set \(b_i=a_iK_i\) and normalize the desired vacuum to \(\sum_i b_i=-1\). At a physical sample \(x_a=(E_a,J_a)\), let

\[
M_{ai}=\frac{\mathcal A_i(E_a,J_a)/K_i}{N_a},\qquad N_a>0.
\]

The search maximizes \(\delta\) subject to \(Mb\ge\delta\mathbf1\), \(\sum_i b_i=-1\), and \(|b_i|\le B\). Initially \(N_a\) is chosen from the largest absolute column value using logarithmic evaluation. The rigorous replay uses an exact positive column magnitude as \(N_a\); its being the maximum is unnecessary.

Training points include every integer spin \(0\le J\le E\) at \(E=g+s\), for \(s=0,.01,.1,.5,1,2,4,8,16\). Additional energies run from \(A\) to \(100A\), with low spins, spins near several fixed fractions of \(E\), and exact product-filter nulls near the pure boundary. Negative spin gives the same coefficient. A distinct test set extends to \(200A\). The source records the complete sampling rule, actual points supporting the dual, and all coefficients. The value \(A=100\) is a finite design choice; no assertion about the existential HMR charge threshold is made.

## Result

| Basis on \(R_{\rm near}\) | Training points | Optimized margin | Additional-point minimum | Rigorous dual support |
|---|---:|---:|---:|---:|
| \(m=2\) | 1371 | \(-0.905358035\) | \(-1.126298284\) | 7 |
| \(m=3\) | 1383 | \(-0.824130593\) | \(-1.026738269\) | 7 |
| \(m=5\) | 1631 | \(-0.738199178\) | \(-1.205904065\) | 7 |
| Mixed \(m=1,2,3,5\) | 1722 | \(-0.270782611\) | \(-0.534288822\) | 28 |

The first three searches used \(B=10\), and the mixed search used \(B=1000\). None of their optimal coefficient bounds was active. Selected active and additional test points were recomputed independently of the logarithmic search evaluation at 100 decimal digits.

The numerical margins alone are not the exclusion proof. For each row of the table, the search selects as many physical rows as basis functions. On that square matrix, 512-bit Arb arithmetic verifies nonsingularity and encloses the unique solution of

\[
M^{\mathsf T}\lambda=\mathbf1
\]

in a box whose every component is strictly positive. The smallest component for the mixed 28-node design is greater than \(0.00242023\). Hence, for any real coefficients with \(\sum_i b_i=-1\),

\[
Mb\ge0\quad\Longrightarrow\quad
0\le\lambda^{\mathsf T}Mb=\sum_i b_i=-1,
\]

a contradiction. This drops the coefficient bound entirely. Every dual row obeys \(E\ge\max(g,|J|)\) and integer spin. Equivalently, the finite vacuum vector is represented exactly by a positive measure supported on these finitely many physical points. This measure only matches the listed angular observations. No integer-multiplicity or full-modularity condition is imposed, so this does not construct a target spectrum.

For each of \(m=2,3,5\) on \(R_{\rm broad}\), the solver returns the same vector

\[
b=(-10,-10,-10,29/5,29/5,29/5,29/5,29/5),\qquad \sum_i b_i=-1,
\]

with fitted margin \(5.8\) over 1881, 2022, and 2378 training points, respectively. It is rigorously rejected at both \((E,J)=(20000,0)\) and \((20000,20000)\): Arb encloses the normalized coefficient strictly below zero, close to \(-10\). This rejects those candidates, not all combinations on the broad grid. Analytically, their smallest-node coefficient is negative, so the positive endpoint asymptotic at fixed even spin also forces an eventually negative tail. The extremely different vacuum scales make a finite-cutoff fit especially misleading here; exact spin-null handling and additional energy ranges are essential checks.

## Replay

The [search source](design-search.py) defines the exact atoms, rational nulls, physical samples, and floating-point LP. Its outputs are [individual-degree data](design-near.json), [mixed-degree data](design-mixed.json), and [broad-grid data](design-broad.json). The independent [ball-arithmetic source](design-dual.py) reconstructs the exact functionals from rational parameters and replays the recorded physical dual rows. Its outputs are [individual-degree certificates](design-dual-near.json), [mixed-degree certificate](design-dual-mixed.json), and [broad-candidate rejection](design-dual-broad.json).

```sh
uv run design-search.py --grid near --degree 2 3 5 --bound 10
uv run design-search.py --grid near --degree 1 2 3 5 --mixed --bound 1000
uv run design-search.py --grid broad --degree 2 3 5 --bound 10
uv run design-dual.py design-near.json design-mixed.json design-broad.json
```

Run from this directory. The [independent review](design-review.md) checks the formulas, selected high-precision evaluations, physical support, and the rigorous dual argument. These finite results do not cover other endpoint locations, additional degrees, charge-dependent designs, or a thermal HMR addition. The favorable comparison in the [tail-completion criterion](../tail-repair.md) remains unachieved.
