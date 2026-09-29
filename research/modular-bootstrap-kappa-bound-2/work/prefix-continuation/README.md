# An actual prefix continuation

## Result

At $a=30$ and exact gap $b=6$, the previously certified integer prefix through energy 24 **extends after adding an independent crossing equation**. Every one of its nine integer parity rows is preserved exactly. The new equation is the earlier failure point

\[
z_{147}=\frac{95}{768}+i\frac{679}{768}.
\]

A positive real tail strictly above 24 satisfies all 147 full $S$-crossing samples exactly. Its 147-column crossing matrix is rigorously invertible. The minimum Cardy-scaled coefficient exceeds $0.0026649$, and its augmented crossing/cap neighborhood contains an infinity-norm ball of radius $1.6179\times10^{-25}$ in the normalized coordinates below.

A **second nonempty integer layer** was then frozen through energy 25. Its three new parity rows have

\[
(E,|J|)=(99/4,8),\ (25,8),\ (25,9).
\]

The resulting prefix has 12 parity rows, or 22 signed support points. Restricting it to $E\le24$ gives the old prefix with exactly the same multiplicities. A positive real tail above 25 still solves all 147 sampled equations exactly. It has 268 parity rows, or 513 signed support points, with minimum energy $101/4$, maximum energy 120, and maximum absolute spin 23. Every atom satisfies $E\ge |J|$, every spin is an integer, and the unit scalar pin at $E=6$ is unchanged.

The second-stage reserve contains 147 independent positive columns, all above 25. Including unused thermal cap gives rank 148 and a certified normalized neighborhood radius exceeding $5.25\times10^{-58}$. Its integer-rounding correction changes reserve coefficients by less than $4.677\times10^{-107}$ relative to their initial value.

This is an actual compatible pair of finite prefix stages with one additional exact observation. It is not an all-stage extension theorem, a full modular spectrum, or a bound on $\kappa_*$. A further unfitted point still fails crossing rigorously.

## Fixed input

The immutable prefix is `../prefix-numerics/frozen24-prefix.csv`, SHA-256

```text
562257e31058b1d913cfe99a70c7c5e57f639b8dbb2291aeb8d90b589899b3cf
```

The original 146-point manifest is `../prefix-numerics/pin20-sample.json`, SHA-256

```text
657620e0e78c35042953f30e18bd5c361c15a63a2b0e984dffbf92407079d9ef
```

`stage147-sample.json` retains every old point and appends exactly $z_{147}$. Both verifiers check the old hashes, reconstruct the complete manifest, and include every integer prefix contribution in the exact crossing right-hand side. The final verifier explicitly checks that the new prefix's restriction to $E\le24$ equals the old prefix as a list of exact rational energies, integer spins, and integer multiplicities.

## Search

One bounded search used the same rational support grid as the preceding experiment, restricted to $E>24$: quarter spacing through 40, integer spacing through 100, even energies through 400, and integer spins $0\le J\le\min(E,70)$. It had 16,571 parity columns. An invertible Arb row preconditioner was formed at 640 bits; all 147 equations were retained. HiGHS dual simplex found a positive square support on its first call, in approximately 19 seconds including matrix preparation. The configured solver limit was 60 seconds. No second solver or expansive search was needed.

`stage147-active.csv` records the support discovery result. Its floating-point coefficient column is discarded in the certificate: the exact analytic system on the saved rational support is solved anew with Arb at 2,048 bits. The support has minimum energy $99/4$ and maximum energy 120. Positivity and nonsingularity certify existence of the exact real solution, rather than only small floating-point residuals.

A separate finite QR calculation selected the 147 rational reserve columns above 25 in `layer25-reserve-support.csv`. No further LP was required to freeze the second layer.

## Exact construction

For a sample $z_i=x_i+iy_i$ and its transform $Sz_i=x'_i+iy'_i=-1/z_i$, define

\[
\begin{aligned}
k_i(E,J)&=\sqrt{y_i}e^{-2\pi y_iE}\cos(2\pi x_iJ)
-\sqrt{y'_i}e^{-2\pi y'_iE}\cos(2\pi x'_iJ),\\
\lambda_i&=\exp\!\left[-\frac{60\pi}{\min(y_i,y'_i)}\right],\\
C(E,J)&=\exp\!\left[2\pi\sqrt{30}\,(\sqrt{E+J}+\sqrt{E-J})\right].
\end{aligned}
\]

A column has entries $\lambda_iC(E,J)k_i(E,J)$. Its coefficient $u$ represents total physical weight $Cu$; for $J>0$ each sign receives half that total. Equal opposite-spin weights make every imaginary crossing equation identically zero. The vacuum and all nine old prefix rows remain fixed in the exact right-hand side $b$.

Let $A$ be the 147-column matrix of the newly discovered tail and $B$ the 147-column reserve matrix above 25. Both are certified invertible. The first continuation is $u^{(0)}=A^{-1}b>0$. To prepare the second layer, set

\[
\varepsilon=10^{-40},\qquad
u=u^{(0)}-\varepsilon A^{-1}B\mathbf1.
\]

The original tail coefficient changes are below $4.386\times10^{-36}$ relative. All remain positive. Adding the reserve coefficients $\varepsilon\mathbf1$ keeps all 147 equations exact.

For each of the three original tail atoms with $24<E\le25$, take the certified unique floor of its exact per-sign physical weight. The new integer layer is recorded in `frozen25-prefix.csv`. Let $d_j$ be the total weight removed from atom $j$, divided by $C_j$. The final reserve coefficients are

\[
v=\varepsilon\mathbf1+B^{-1}\sum_{24<E_j\le25}A_jd_j.
\]

This reserve correction cancels the rounding error exactly. All reserve coefficients remain positive, with

\[
\max_j\frac{|v_j-\varepsilon|}{\varepsilon}
<4.677\times10^{-107}.
\]

The remaining original tail coefficients stay at $u_j$. Duplicate support points are combined by adding their positive physical weights.

`stage147-tail.csv` and `frozen25-tail.csv` contain interval enclosures of exact real weights defined by these formulas. Their decimal midpoints are not asserted to be exact solutions, and the positive real tails are not claimed to have integer multiplicities. Both frozen prefixes do have exact positive integer multiplicities.

## Cap and reserve

Both stages directly verify the complete primary thermal sum, including their integer prefix and real tail, against

\[
M=M_{30,6,2}(0)
=\frac{\sqrt2\,[V(2i)-V(i/2)]}{1-2e^{-18\pi}},
\]

where

\[
V(x+iy)=\sqrt y\,e^{60\pi y}
\left(1-2e^{-2\pi y}\cos(2\pi x)+e^{-4\pi y}\right).
\]

The cap is approximately $1.06216\times10^{164}$, and the strict slack is greater than $5.8673\times10^{139}$. After freezing through 25, the integer prefix contributes approximately $8.63739\times10^{112}$ to $P(1/2)$; the total real tail mass is approximately $5.64095\times10^{327}$. No strict-height compact-tail theorem is applied to the anchor at $2i$; its nonzero cap-normalized limit is compatible with this direct finite-support computation.

The 147 crossing coordinates use the factors $\lambda_i$ above. The additional coordinate is available cap divided by the fixed number $M$. On reserve coefficients $v$ and unused normalized cap $h=(M-P(1/2))/M$, put $t_j=C_je^{-\pi E_j}/M$. The correction system and inverse are

\[
T=\begin{pmatrix}B&0\\t^T&1\end{pmatrix},\qquad
T^{-1}=\begin{pmatrix}B^{-1}&0\\-t^TB^{-1}&1\end{pmatrix}.
\]

The first-stage neighborhood is computed by the same formula with $A$ and $u^{(0)}$ replacing $B$ and $v$. Half the minimum of each positive coordinate divided by its inverse-row $\ell^1$ bound gives the final radius. Every simultaneous change of all 148 normalized right-hand sides of infinity norm at most $5.25\times10^{-58}$ leaves at least half of every reserve coefficient and unused cap. The support and all frozen integers remain fixed.

The second layer's crossing-rounding error norm is below $6.146\times10^{-150}$; its removed thermal mass divided by $M$ is below $4.412\times10^{-198}$. Their combined infinity norm divided by the unrounded certified radius, approximately $5.2500337625\times10^{-58}$, is below $1.171\times10^{-92}$. The same conservative ratio bound also holds with the displayed radius $5.25\times10^{-58}$. This finite budget is recomputed for all 147 equations; no old 146-row radius is reused to justify the added equation.

## Remaining failure

The previous failure point is now fitted exactly. To keep the scope explicit, the final verifier evaluates the fixed rational point

\[
z_{\rm test}=\frac{31}{256}+i\frac{359}{384},
\]

which is absent from all 147 samples. It certifies

\[
R(z_{\rm test})>9.6349\times10^{73},\qquad
\frac{R(z_{\rm test})}{\max(V(z_{\rm test}),V(Sz_{\rm test}))}
>7.1632\times10^{-13}.
\]

This is a single failure check, not a bound on an independent region. No new broad holdout scan was performed. The result supports one genuine finite continuation and one further freezing step; it supplies no stage-uniform feasibility or reserve estimate.

## Reproduction

From the repository root, verify the first continuation without changing canonical output:

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/prefix-continuation/continue.py --output-dir /tmp/modular-stage147-replay
```

Verify the second frozen layer:

```sh
uv run --with numpy==2.5.3 --with scipy==1.18.1 --with python-flint==0.9.0 python research/modular-bootstrap-kappa-bound-2/work/prefix-continuation/layer.py --output-dir /tmp/modular-layer25-replay
```

Both commands default to 2,048-bit Arb precision and support `--precision 2304`. They use saved rational support, without rerunning discovery. The mathematical certificate fields and output CSV bytes reproduce at the same precision; `elapsed_seconds` may vary in the second-stage certificate. Higher precision reproduces the integer prefix exactly while tightening real-weight enclosure balls.

The certificates include source and data SHA-256 values. The old prefix and manifest hashes are checked on every run, and bytecode writes are disabled before importing the immutable earlier numerical module. Discovery is reproducible with `continue.py --discover` and `layer.py --discover`; support choices can vary by floating-point library, so the saved support is authoritative for deterministic verification.

See `review.md` and the retained `complex_review.py` for the independent audit and replay using complex exponentials and separately expanded positive and negative spins.
