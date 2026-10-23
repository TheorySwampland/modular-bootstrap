# A certified exterior cell-moment obstruction

The exact corrected affine-neutral initializer at \(a=4\) has a negative moment on every allowed first cell of spin \(J=3\), and likewise on spin \(J=-3\). The witness is a nonnegative polynomial in the accepted moment coordinate. It therefore obstructs the unmodified positive moment replacement on those cells at degree \(4096\) or higher, independently of the chosen integer-mass endpoint.

The certified interval is

$$
\boxed{
-35654.463<
\int_3^V
\bigl(1-\sqrt{E-3}\bigr)^{4096}
\rho_{*,\pm3}(E)\frac{dE}{\sqrt{E^2-9}}
<-35473.316,
\qquad \frac72\le V\le4.
}
\tag{1}
$$

Here \(\rho_*\) is the actual full exterior density, including the unknown exact neutral inverse correction. The calculation does not replace that correction by a sampled or polynomial approximation. Its certified norm controls its entire possible contribution to (1).

This blocks this particular startup step, not every possible finite startup, every lower-degree moment design, or a future large-charge neutral family. A new compensator must provide at least \(35473.316\) in the displayed moment on each of the two rows before a positive replacement matching that degree can exist. No global positive startup or integral spectrum at \(a=4\) is established.

The [entry](../ENTRY.md) was reread in full. The literal seed and its exact affine projection are from [affine neutral seed](affine-neutral-seed.md); the actual correction bound is from [neutral seed inverse](neutral-seed-inverse.md). The candidate cell and polynomial coordinate are those of [quantitative lower bound](quantitative-lower.md). The retained interval calculation is [neutral-exterior-startup.py](neutral-exterior-startup.py), with output in [neutral-exterior-startup.json](neutral-exterior-startup.json). No helper or separate audit was used.

## The first absent spin row

Use the certified parameters

$$
a=4,\qquad D=\frac35,\qquad C=\frac{36}{25}.
\tag{2}
$$

The compact seed band \(\Omega_C\) contains only rows \(0,\pm1,\pm2\). Write the literal affine-projected source as
\(\sigma=v_a+\delta_{(D,0)}+f\,d\omega\), and let \(q\) be its exact neutral correction. It satisfies all homogeneous row moments through degree two and the homogeneous scalar square-root condition. For every \(E\ge3\), the direct terms \(f_3,q_3\) vanish, and the complete corrected numerator is exactly

$$
\rho_{*,3}(E)=(H\sigma)_3(E)+(Hq)_3(E).
\tag{3}
$$

All continued arithmetic constants cancel by the complete row neutrality; the canonical vacuum quartet remains unchanged. Parity gives the same density on row \(-3\). There is no direct atom in either row before the proposed startup.

The accepted first cell has interval \([3,V]\), with \(V\in[3.5,4]\), and coordinate \(u=\sqrt{E-3}\). Its endpoint is \(h=\sqrt{V-3}\in[1/\sqrt2,1]\). The fixed polynomial

$$
p(u)=(1-u)^{4096}
\tag{4}
$$

is nonnegative throughout every such cell. It is a literal degree-\(4096\) polynomial in the accepted coordinate, rather than an arbitrary localized test outside that moment system.

## Complete finite-source evaluation

The certificate reconstructs the seed from the retained binary coefficient file, interpreting every stored floating value as its exact rational value. It repeats the defining elementary affine projection in Arb arithmetic. The complete source moments of degrees \(0,1,2\) are checked against their exact zero values and then set to zero algebraically. The input file hashes must match the existing seed-profile certificate.

For the physical cosine kernel, retain arithmetic denominators through \(M=200\) and total cosine orders \(3\le n\le80\). Kloosterman sums are evaluated as finite sums of interval cosines. For the fixed output spin \(3\), express the resulting field directly in \(x=E-3=u^2\):

$$
(H\sigma)_3(3+u^2)
=\sum_{k=0}^{80}c_ku^{2k}+\varepsilon_H(u),
\qquad 0\le u\le1.
\tag{5}
$$

The exact source projection removes all lower cosine orders for every arithmetic denominator. The existing complete-source remainder estimates, with the certified bounds
\(V_+<1.377421\times10^9\) and \(M_3<5.393938\times10^9\), give

$$
\sup_{0\le u\le1}|\varepsilon_H(u)|<2434.241.
\tag{6}
$$

The arithmetic part accounts for almost all of this error; the retained cosine Taylor error is below \(2.9\times10^{-13}\). Both are included. The point values
\(c_0=-288149642.53978\ldots\) and
\(c_1=921321488961351.83948\ldots\)
explain the thin negative edge layer, but the obstruction uses its integrated nonnegative polynomial witness, not its pointwise sign.

The row measure is

$$
d\omega_3=\frac{2\,du}{\sqrt{6+u^2}}.
\tag{7}
$$

Expand \((6+u^2)^{-1/2}\) through binomial degree \(40\). Its alternating remainder is bounded by the next term for \(0\le u\le1\). All polynomial moments are integrated without expanding the large power in (4), using

$$
\int_0^1u^m(1-u)^Ndu
=\frac{m!N!}{(m+N+1)!},\qquad N=4096.
\tag{8}
$$

This avoids cancellation among the enormous monomial coefficients of \((1-u)^{4096}\). The result for the finite polynomial field is

$$
I_{m fin}=-35563.8897694612105432499271372\ldots.
\tag{9}
$$

The full source-field and measure-expansion errors in this integral sum to less than \(0.486\). The binomial-measure error itself is below \(1.02\times10^{-199}\); the bound in (6), multiplied by \(2/[\sqrt6(N+1)]\), supplies the main error.

## Retaining the unknown exact correction

The profile and neutral inverse certificates give

$$
\|q\|_{H_C}\le11181\|r\|_{H_D}
<878.420684.
\tag{10}
$$

No coefficients or pointwise values of \(q\) are inferred from this bound. Instead, the physical cosine kernel satisfies the elementary full-series estimate

$$
|H_{jJ}(E,E')|\le36\pi\sqrt{EE'}
\quad(E\ge|j|,\ E'\ge|J|).
\tag{11}
$$

For example, bound each cosine-minus-one term by the minimum of its quadratic bound and two, use \(|S(j,J;m)|\le m\), and split the denominator sum at a constant multiple of \(\sqrt{EE'}\). This gives (11) uniformly in both spins and every arithmetic denominator. Neutrality makes this the relevant complete correction kernel; no continued coefficient remains to be bounded separately.

Weighted Cauchy–Schwarz then gives

$$
\begin{aligned}
\int\sqrt{E'}\,|q|d\Omega
&\le\|q\|_{H_C}\,B_C,\\
B_C^2
&=\frac23C^{3/2}
+2\sqrt{\tau_1(C)^2-1}
+2\sqrt{\tau_2(C)^2-4},\\
\int\sqrt{E'}\,|q|d\Omega&<1998.458002.
\end{aligned}
\tag{12}
$$

The factors two on nonzero rows are the actual parity multiplicities, and the scalar term uses the inverse scalar weight \(w_0^{-1}=\sqrt E\). On \(3\le E\le4\), equations (11)–(12) imply \(|Hq|<452040.551\). Its entire possible contribution to (9) is therefore bounded by

$$
\left|\int_0^1p(u)(Hq)_3(3+u^2)
\frac{2du}{\sqrt{6+u^2}}\right|
<90.088.
\tag{13}
$$

This bound applies to the actual continuous inverse correction, including the infinite Neumann correction in its definition. It is not merely an error estimate for a chosen finite approximation to \(q\).

## Every candidate endpoint and the required compensation

To pass from the unit \(u\)-interval to any accepted endpoint \(h\ge1/\sqrt2\), bound the remaining tail by the absolute sum of the field-polynomial coefficients, (6), and the full correction bound. Its common factor is

$$
\int_{1/\sqrt2}^1(1-u)^Ndu
=\frac{(1-1/\sqrt2)^{N+1}}{N+1}.
\tag{14}
$$

The certified resulting endpoint error is below \(9.83\times10^{-2170}\). Combining (9), the full source error, (13), and (14) gives the more precise common bounds
\(-35654.46265514415\ldots\) and
\(-35473.31688377827\ldots\), which imply (1). The calculation uses \(1024\)-bit Arb intervals throughout its new arithmetic.

Every positive measure on \([3,V]\) has nonnegative action on (4). Hence no positive measure, whether atomic, integral, or continuous, can match all the current cell moments through degree \(4096\). In particular, the accepted unit-node design cannot be applied to this unmodified cell at that degree. Choosing a different allowed integer-mass endpoint does not help, since the same witness and bound apply to all of them.

If a later compensating change \(\Delta\mu_3\) is to remove this particular obstruction before the replacement, it must satisfy

$$
\Delta\mu_3(p)>35473.316,
\qquad
(\Delta\mu_3)_+([3,V])>35473.316,
\tag{15}
$$

where the second inequality follows from \(0\le p\le1\). The same demand holds independently on row \(-3\). This is a necessary local moment budget. It does not specify a globally modular compensator, show that filling only this moment suffices, or justify adding a positive homogeneous measure.

The obstruction concerns the first cell in the first spin row absent from \(\Omega_C\). Other exterior rows and lower-degree designs have not been certified here. The accepted tail degree is \(\lceil C_{m deg}(a+L)\rceil\); if its required value on this cell is at least \(4096\), the displayed unmodified startup is impossible. No assertion is made that every possible usable degree must be that large. A finite edge fill, a different initialization, or a modified startup remains possible.

## Reproduction and frozen scope

From the repository root, run

```sh
uv run --with numpy --with python-flint python research/integral-modular-extremal-gap/work/neutral-exterior-startup.py
```

The output records the source, profile, and inverse hashes; the finite-field moment; every arithmetic, Taylor, measure, inverse-correction, and endpoint error; and the final two-sided interval. Its status is `NEGATIVE_CELL_MOMENT` only when the full upper bound is strictly negative. The unknown inverse correction is never exported or treated as explicit data.

This closes a concrete finite-exterior obstruction and a compensator demand. It does not establish global nonexistence, refute an asymptotic neutral-family criterion, or alter the asymptotic gap bracket. The branch stops at this retained certificate; no lower-degree search or additional audit was performed.
