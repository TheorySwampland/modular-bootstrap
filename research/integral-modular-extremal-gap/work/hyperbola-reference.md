# MWK reference obstruction to finite cusp phase

The canonical MWK vacuum reference cannot satisfy the continuous-reference identity required by the finite cusp phase construction in [hyperbola interpolation](hyperbola-interpolation.md), equation (37). At any fixed prime spin, its divisor-translation difference has a nonzero, eventually negative term of Cardy size. A finite sum of cusp cosines cannot reproduce it.

This is an exclusion of that construction ansatz, before scalar inversion. It does not use the invalid separation of an infinite positive Narain tower from its signed reference. It neither excludes general integral modular spectra nor improves the current bound on \(\gamma_{\mathbb Z}\).

The [entry](../ENTRY.md) was read in full. The canonical kernel and its vacuum continuation are accepted inputs from [the supplied paper](../input/README.md). The rapidity comparison and resulting obstruction below are new deductions. No independent review or numerical calculation was used.

## Canonical reference input

Fix \(a=(c-1)/12>2\). The complete vacuum has seeds

$$
(-a,0),\qquad (1-a,1),\qquad(1-a,-1),\qquad(2-a,0)
\tag{1}
$$

with coefficients \(1,-1,-1,1\). Write the nonzero-row MWK measure as

$$
dR_j(E)=\rho_{a,j}^{\mathrm{MWK}}(E)
\frac{dE}{\sqrt{E^2-j^2}},\qquad E>|j|.
\tag{2}
$$

It has no nonzero-spin edge atom. The density is smooth in the interior. These facts follow from the accepted [canonical completion](../input/paper/appendices/A-canonical-completion.tex), including its continuation to the four seeds in (1).

The denominator-one term of the canonical kernel is

$$
\begin{aligned}
\rho_{a,j}^{(1)}(E)
&=2D_a(E+j)D_a(E-j),\\
D_a(z)
&=\cosh(2\pi\sqrt{az})
-\cosh(2\pi\sqrt{(a-2)z}).
\end{aligned}
\tag{3}
$$

The full reference splits as

$$
\rho_{a,j}^{\mathrm{MWK}}(E)
=\rho_{a,j}^{(1)}(E)+\rho_{a,j}^{\mathrm{rem}}(E),
\qquad
|\rho_{a,j}^{\mathrm{rem}}(E)|
\le C_{a,j}(1+E)e^{2\pi\sqrt{aE}}.
\tag{4}
$$

For the fixed-spin result here, the constant may depend on \(a,j\). This version holds for every fixed \(a>2\). It follows directly from the same argument as the stronger uniform bound `global-mwk-remainder-bound` in the accepted [vacuum estimate](../input/paper/appendices/D-global-estimates.tex).

For completeness, the [canonical kernel](../input/paper/sections/03-local-repair.tex), equation `repair-Q-kernel`, has a denominator-\(m\) bracket \(\cosh u_m\cosh v_m-1\) for these seeds. Its arguments satisfy

$$
u_m+v_m\le\frac{4\pi\sqrt{aE}}m,\qquad
u_m^2+v_m^2\le\frac{8\pi^2aE}{m^2}.
\tag{5}
$$

Since \(|S(j,j';m)|/m\le1\),

$$
|\cosh u_m\cosh v_m-1|
\le\frac{C_a E}{m^2}
e^{4\pi\sqrt{aE}/m}.
\tag{6}
$$

Summing \(m\ge2\) gives (4). The continued arithmetic term is independent of \(E\) at fixed spins and is absorbed into its constant. The subtraction of one is retained throughout; it supplies the summable \(m^{-2}\) factor. No estimate of an unregularized Kloosterman sum is used.

Pass to rapidity,

$$
r_j(u)=\rho_{a,j}^{\mathrm{MWK}}(j\cosh u),
\qquad j\ge1,\quad u\ge0.
\tag{7}
$$

Then \(dR_j=r_j(u)\,du\). Its probability-normalized even extension has density \(r_j(|u|)/2\).

## Prime-row mismatch

For a prime \(p\), define, on \(u>\log p\),

$$
M_p(u)=r_p(u)-r_1(u+\log p)-r_1(u-\log p).
\tag{8}
$$

Put

$$
z=e^{u/2},\qquad
A_p=2\pi\sqrt{2ap},\qquad
B_p=2\pi\sqrt{2(a-2)p},\qquad
k_\pm=\frac{A_p\pm B_p}{2}.
\tag{9}
$$

Thus \(k_->0\) and \(k_+>A_p/2\).

**Theorem.** At every fixed \(a>2\) and prime \(p\),

$$
\boxed{
M_p(u)
=-\frac{k_-^2}{2}(1-p^{-2})
e^{-u}\exp\!\left(k_+e^{u/2}\right)
\left(1+O_{a,p}(e^{-u})\right)
}
\qquad (u\to\infty).
\tag{10}
$$

In particular, \(M_p(u)\) tends to minus infinity faster than any fixed exponential in \(u\). The corresponding mismatch of probability-normalized even densities is \(M_p/2\).

To prove the theorem, first use the exact elementary identity

$$
\begin{aligned}
r_p^{(1)}(u)
={}&\cosh(A_pz)+\cosh(A_p/z)
+\cosh(B_pz)+\cosh(B_p/z)\\
&-2\cosh(k_+z)\cosh(k_-/z)
-2\cosh(k_-z)\cosh(k_+/z).
\end{aligned}
\tag{11}
$$

It follows from (3), using
\(\sqrt{p\cosh u\pm p}=\sqrt{p/2}(z\pm z^{-1})\)
and the product formula for hyperbolic cosines.

For the translated row \(r_1^{(1)}(u+\log p)\), every growing argument \(A_pz,B_pz,k_\pm z\) in (11) is unchanged, while every decaying argument \(A_p/z,B_p/z,k_\pm/z\) is divided by \(p\). For \(r_1^{(1)}(u-\log p)\), every growing argument is divided by \(p\), while every decaying argument is unchanged.

Consequently the terms \(\cosh(A_pz)\) and \(\cosh(B_pz)\), which contain the largest diagonal Cardy growth, cancel exactly in (8). The only remaining term with rate \(k_+z\) is

$$
-2\cosh(k_+z)
\left[\cosh(k_-/z)-\cosh(k_-/(pz))\right].
\tag{12}
$$

Its bracket is

$$
\cosh(k_-/z)-\cosh(k_-/(pz))
=\frac{k_-^2}{2}(1-p^{-2})z^{-2}
+O_{a,p}(z^{-4}).
\tag{13}
$$

Every other denominator-one term has a growing argument bounded by

$$
\max\{A_p/p,k_-,k_+/p\}\,z\le\frac{A_p}{2}z,
\tag{14}
$$

and its other factors stay bounded. This includes the uncancelled diagonal terms at arguments \(A_pz/p\) and \(B_pz/p\).

It remains to control the actual higher-denominator reference, rather than only (3). The three energies appearing in (8) are

$$
E_p=\frac p2(z^2+z^{-2}),\qquad
E_+=\frac12(pz^2+p^{-1}z^{-2}),\qquad
E_-=\frac12(p^{-1}z^2+pz^{-2}).
\tag{15}
$$

By (4), their combined remainder is

$$
O_{a,p}\!\left(z^2e^{A_pz/2}\right).
\tag{16}
$$

Indeed, \(2\pi\sqrt{aE_p}\) and \(2\pi\sqrt{aE_+}\) equal \(A_pz/2+O_{a,p}(z^{-3})\), while the exponent for \(E_-\) is smaller. Combining (12)–(16) gives

$$
\begin{aligned}
M_p(u)
={}&-\frac{k_-^2}{2}(1-p^{-2})z^{-2}e^{k_+z}
\left(1+O_{a,p}(z^{-2})\right)\\
&+O_{a,p}\!\left(z^2e^{A_pz/2}\right).
\end{aligned}
\tag{17}
$$

The ratio of the last line to the displayed leading magnitude is
\(O_{a,p}(z^4e^{-B_pz/2})\). It tends to zero exponentially in \(z\), proving (10).

The coefficient in (10) is nonzero because \(a>2\) and \(p>1\). It originates from the two off-diagonal null seeds \((1-a,\pm1)\). Dropping either null term, comparing only the leading vacuum exponential, or retaining only logarithmic Cardy asymptotics would miss this obstruction.

## Failure of the finite cusp identity

For a finite collection of parity-even cusp forms, let \(a_n(j)\) be their normalized Fourier coefficients and \(r_n\) their positive real spectral parameters. Equation (37) of [hyperbola interpolation](hyperbola-interpolation.md), with the even-density normalization accounted for, would require

$$
M_p(u)
=\sum_{n=1}^N b_n
\left[\tau_{ir_n}(p)-a_n(p)\right]\cos(r_nu),
\qquad
\tau_{ir}(p)=2\cos(r\log p).
\tag{18}
$$

For every fixed \(a,p,N\), the right side is bounded on the real rapidity axis. Equation (10) contradicts it.

Thus the finite cusp phase ansatz cannot satisfy the common continuous Eisenstein condition for the canonical MWK reference, for any fixed \(a>2\). This obstruction is independent of the candidate gap. It does not require positivity or integer multiplicity after the candidate has been assumed to be a locally finite purely atomic measure: the necessary split into atomic and absolutely continuous parts already forces (18).

Allowing \(N=N(a)\) to grow with central charge does not help if it is finite at each \(a\). The contradiction is obtained by sending \(u\to\infty\) at that fixed \(a\). Coefficients of arbitrarily large but finite size also do not help.

Finite exceptional or generalized spectral terms would grow at most as a polynomial times a fixed exponential in \(u\), and so cannot cancel (10) either. No assumption of simple cusp eigenvalues is used.

## Requirement on an infinite extension

The theorem does not justify taking the atomic part of an arbitrary infinite cusp expansion. That operation may fail to commute with its distributional limit, just as the scalar positive-tower split failed in the preceding note.

There are nevertheless precise necessary consequences.

* An absolutely summable cosine correction in (18), or any extension that is uniformly bounded on the real rapidity axis, still fails.
* More generally, an extension for which the continuous-reference correction has a bounded primitive fails. Integrating (10) yields
    \[
    \int^{u}M_p(v)\,dv
    \sim-\frac{k_-^2(1-p^{-2})}{k_+}
    e^{-3u/2}\exp(k_+e^{u/2}),
    \tag{19}
    \]
    which is unbounded with a fixed eventual sign.
* If the atomic/continuous split continues to be valid and the cusp correction is separately a tempered distribution in rapidity, it also fails: finite translation differences remain tempered, whereas the eventually one-signed function (10) is not tempered. For example, its pairing with a fixed nonnegative compact bump translated to \(u=U\) grows faster than every polynomial in \(U\).

An infinite construction therefore needs more than adding further bounded smooth phase oscillations while preserving the same termwise interpretation. It must either develop a singular inverse-rapidity cusp component that changes the atomic splitting, use a summation in which the separately displayed cusp and continuous parts are not tempered, or change the reference so that its continuous divisor mismatch is cancelled by an additional term. Such changes require their own convergence argument. None is supplied here.

The obstruction also survives a fixed finite sum of canonical completions of finite signed uncensored seed measures supported in bounded energy bands. Beyond those bands, the direct seed measures vanish. The accepted compact-input kernel estimate `repair-compact-kernel-bound` gives an induced rapidity density \(O_\sigma(\sqrt E)\) for each such correction. Its contribution to (8) is therefore \(O_{\sigma,p}(e^{u/2})\), negligible compared with (10). Any scalar threshold term has no effect on this nonzero-spin comparison. Reference atoms in the bounded input bands do not affect taking the continuous part on the sufficiently high tail. This extension concerns finite bounded-support corrections; no uniform bound or interchange for an infinite repair family is asserted.

The useful conclusion is now stronger than the earlier unsolved compatibility interface: for the accepted canonical MWK vacuum, the finite cusp version is excluded by the continuous nonzero-spin reference alone. The obstruction that an infinite extension must overcome is the explicit null-seed mismatch (10), without any appeal to a scalar light-atom exclusion.
