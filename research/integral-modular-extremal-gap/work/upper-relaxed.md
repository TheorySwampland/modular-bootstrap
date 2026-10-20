# Upper search with direct real-phase control

Date: 2026-10-20. Status: the rational 26-atom measure, both whole-domain angular covers, and the complete scalar/negative-vacuum certificate are established. Retaining the same HMR positive-kernel and analytic contour premises as the preceding upper theorem, they prove

\[
\boxed{\gamma_{\mathbb Z}\le\gamma_{\mathbb R}
\le\mu(v)<\frac{2328411}{20000000}=0.11642055.}
\]

The reflected coefficient is \(0.1164205426634657176865\ldots\). This improves the preceding rational upper coefficient \(0.11648080\) by \(0.00006025\), and gives \(12\mu(v)-1<0.3970466\). The sharp coefficient is not determined.

## Changed constraint

The earlier fifteen-atom search imposed the whole-real constraint \(P_\nu(z)\ge0.03\). Its rounded candidate had a challenged robust minimum about \(0.02993988\), at \(z\simeq0.10409187\), so this restriction was active. Its vacuum angular net cost was only about \(0.92152\), and its negative-vacuum phase gap about \(0.02810\), leaving substantial slack in those conditions.

The new search removes every \(P\)-positivity and whole-real \(M^+\) condition. It retains both full angular domains, a strict direct negative-vacuum envelope, positive HMR mixing, and \(rH(1-v)<\mu(v)\). Under the retained mass cap \(N\le0.01\), the last inequality is automatic: \(N<1/72\) gives \(r<1/6\), while \(H(1-v)<1-v<1/2\) and \(\mu(v)>1/12\).

The primary angular domain need only extend through a radius strictly larger than the reflected saddle nome. All low-primary and endpoint contours lie below that radius. Thus the new comparison also allows \(R<1/128\), with a fixed interior margin for later scale and rounding perturbations. The vacuum interval follows the target root, and its retained contour height must remain above \(1/2\). Neither domain is replaced by a list of sampled points in any proposed final certificate.

## Initial comparison

The first run retained the old primary radius \(R=1/128\). Completed numerical iterates are preserved in the search artifacts, including failed continuous challenges. In particular, one early candidate had a missed primary peak about \(2.29144\). The later full-radius iterate reached approximately

\[
\mu=0.11646679694,\qquad
\max S_{\rm primary,net}=1.97977,
\qquad \min P_\nu\simeq-0.12648,
\]

with a whole-cell negative-vacuum gap about \(0.02786\). This was numerical evidence that the enlarged class was being used, but this unselected iterate was not certified. The strongest challenged ridge lies near \(r=0.0068717\), slightly above the candidate's required reflected nome \(0.00685859\).

The next sequential run used a self-consistent smaller primary radius, initially \(R=1.001\,q(1-v_{\rm target})\), and preserved the certified fifteen-atom measure as an explicit fallback. The numerical searches used one heavy process at a time. The selected rational radius below strictly contains the certified reflected nome; its strict margin also accommodates the nearby scale family.

## Continuous vacuum envelope

The [new analytic interface](upper-relaxed-interface.md) proves that for every searched shape \(J\ge0,B>0\),

\[
H_{J,B}(s)=\left[(1-s)^3-\frac{Js^2}{256}\right]^2+
\frac{B^2s^4}{65536}
\]

decreases and then increases on \([0,1/4]\). Its exact maximum on any subinterval is therefore attained at an endpoint. With

\[
g(z)=\log(16/z)-\pi K(1-z)/K(z),\qquad g(0)=0,
\]

the negative-vacuum phase is

\[
\Phi^-_{0,\nu}(z)=
-\left(\frac1{12}+6N\right)\log(1-z)-\frac{g(z)}6
+16N\log2+\sum_l n_l\log H_l(z(1-z)).
\]

The function \(g\) is increasing. Thus a closed cell \([l,u]\) is bounded using \(g(l)\), \(\log(1-u)\), and the endpoint maxima of each \(H_l\) on the exact image of that cell under \(z\mapsto z(1-z)\). The bound is affine in the positive strengths. It includes the open cusp through its continuous endpoint value and avoids the earlier coarse common bound \(H<128\).

The new [scalar/envelope driver](upper-relaxed-scalar.py) certifies the rational base measure using 256-bit Arb arithmetic, exact rational endpoint brackets, rigorous AGM enclosures, and an adaptive cover of the entire negative-vacuum segment. It does not test or assume \(P>0\). Its scalar output alone does not establish a new spectral bound: the independent-strength primary and vacuum angular covers remain required.

## Certification criterion

The final candidate satisfies all of the following:

* Exact rational shape and weight input, an interval vacuum-root bracket, and a certified reflected coefficient below the claimed rational bound.
* Whole-domain primary and vacuum angular bounds for independent relative strength perturbations, with the actual contour nomes strictly inside their stated rational radial domains.
* The full negative-vacuum envelope, the relaxed scalar mass inequality, the favorable mixing range, and the retained contour-sheet condition.

The [enlarged closure theorem](real-phase-relaxation.md#replacement-theorem) and its local three-scale donor cycle then give the limiting all-dimension exclusion. A separately optimized finite three-scale scalar family is not required for that limiting conclusion. The same published positive HMR kernel premise is retained. No finite-grid dual or sampled continuous challenge is treated as an optimality certificate.

## Frozen rational measure

The completed reduced-radius comparison reached about \(0.11645276\). Adding shapes with \(J<11000\) did not give those shapes any mass in the best solution. A final controlled width expansion from \(B\ge200\) to \(B\ge50\) produced the selected candidate. Its very small \(B=50\) atom still has a significant angular effect. Later pricing trials with missed primary maxima above two, and attempted pruning to 25, 22, and 21 atoms, are retained as failed exploration. No failed trial is used in the certificate.

The exact selected input is [upper-relaxed-candidate-26.json](upper-relaxed-candidate-26.json), frozen with SHA-256 `e471086ac4d5002c68f555e6cf4f98aad91c2e50cf410ed2f708bdc1e01236f5`. Its common weight denominator is \(10^{12}\):

| \(J\) | \(B\) | Weight numerator |
| --- | --- | --- |
| 12000 | 20000 | 55819867 |
| 13000 | 18000 | 26907043 |
| 13000 | 20000 | 3384188 |
| 16000 | 18000 | 178753238 |
| 16511 | 15118 | 50393403 |
| 17603 | 14172 | 34744649 |
| 18000 | 13000 | 6766589 |
| 19658 | 10386 | 26594897 |
| 20000 | 13000 | 189381744 |
| 20116 | 9599 | 8389228 |
| 21029 | 7269 | 7182872 |
| 21166 | 6780 | 6598610 |
| 21296 | 6371 | 1879371 |
| 21673 | 4660 | 1424362 |
| 21795 | 12059 | 40088376 |
| 21882 | 3224 | 749055 |
| 22000 | 9000 | 171077402 |
| 22221 | 2985 | 1735848 |
| 22250 | 50 | 237456 |
| 22375 | 200 | 859489 |
| 22500 | 200 | 6209391 |
| 22798 | 674 | 36917650 |
| 23000 | 1500 | 54494998 |
| 23000 | 2500 | 63679029 |
| 23000 | 4000 | 91594739 |
| 23000 | 6000 | 162774008 |

The total mass is \(N=614318751/500000000000=0.001228637502\). Integer rounding and exact-weight challenges are recorded in [upper-relaxed-freeze.json](upper-relaxed-freeze.json); unsuccessful pruning is recorded in [upper-relaxed-prune.json](upper-relaxed-prune.json). The slightly lower sampled secondary coefficient in [upper-relaxed-secondary-26.json](upper-relaxed-secondary-26.json) was not selected because its primary angular margin was smaller. These search records remain numerical evidence only.

## New scalar certificate

The executed [scalar record](upper-relaxed-scalar.json) is `PASS`. It uses the frozen exact input, 256-bit Arb arithmetic, and rigorous 24-step AGM enclosures. Its rational root bracket has opposite stationary signs and width below \(10^{-35}\). Conservative summaries are:

| Quantity | Certified value or bound |
| --- | --- |
| Reflected coefficient | \(\mu(v)=0.1164205426634657176865\ldots<2328411/20000000\) |
| Vacuum nome | \(0.1381288076547125269896\ldots\in(0.1381288076,0.1381288077)\) |
| Reflected primary nome | \(0.0068347535148172058022\ldots<6841133/10^9\) |
| Vacuum contour height | \(0.6301162686057142361\ldots>1/2\) |
| Vacuum mixing value \(G_0(v)\) | \(<0.011092821<1/85\) |
| Scalar margin \(\mu-rH(1-v)\) | \(>0.1095272\) |
| Vacuum saddle phase | \(>0.09395330\) |
| Whole negative-vacuum phase | \(<0.08038568\) |
| Negative-vacuum rate gap | \(>0.01356762>1/100\) |
| Old-class diagnostic \(P_\nu(1-v)\) | \(<-0.15826242\) |

The negative-vacuum certificate covers the entire closed interval \([0,896405081953/10^{12}]\), whose upper endpoint exceeds the root, using six accepted cells, eleven visited nodes, and zero pending cells. It uses the endpoint maximum and monotone-\(g\) bound derived above. The last row follows from the exact root identity in [measure-dual.md](measure-dual.md); it certifies that this measure is outside the old \(P\)-positive class. That sign is a diagnostic and is not an assumption of the enlarged exclusion theorem.

## New angular certificate

For independent \(u_l\in[0.999n_l,1.001n_l]\), the completed primary certificate proves the net inequality

\[
\sum_lu_l\bigl(G_l(r,x)-48\bigr)<\frac{399}{200},
\qquad 0<r\le\frac{6841133}{10^9},\quad -1\le x\le1.
\]

Its [new driver](upper-relaxed-cover.py) uses the accepted exact Fourier expansion through degree 24 and its analytic infinite tail, with Cauchy radius \(1/1000\). It retains the centered finite-numerator enclosure and positive real sum-of-squares denominator from the preceding measure work. The net expression keeps each strength inside its whole atom: if the inherited enclosure supplies \(L_l\le\overline L_l\) and \(G_l=p(r)L_l\), it sums the upper endpoints of \(u_l[p(r)\overline L_l-48]\). Thus the same independent strength multiplies both terms. The analytic cusp prefix, rational adaptive rectangles, negative-cosine identity, and pending-only continuation all remain explicit in the output. No earlier accepted rectangle is replayed.

The final [primary record](upper-relaxed-primary-4.json) has `complete: true`, 2,753,033 visited nodes, 1,376,517 accepted leaves, and zero pending rectangles. Its four stream segments retain all earlier accepted leaves and exact producer hashes. Every accepted leaf used the centered enclosure; the separately prepared total-derivative variant is not part of this proof.

The completed vacuum certificate proves the raw bound

\[
\sum_lu_lG_l(r,x)<2,
\qquad \frac{1381288076}{10^{10}}\le r\le
\frac{1381288077}{10^{10}},\quad -1\le x\le1.
\]

The final [vacuum record](upper-relaxed-vacuum-narrow.json) has `complete: true` and zero pending rectangles. It uses degree 48, Cauchy radius \(1/20\), and 160-bit Arb arithmetic. Its final [producer](upper-relaxed-vacuum-cheap.py) first calls the original cached `Certificate.radial/angular/evaluate` path with the retained separate-tail sum-of-squares denominator, then uses the existing centered enclosure on failure. The final seven angular-strip roots cover the entire stated radial interval times \([0,1]\); 105 new nodes produce 56 accepted leaves, of which 47 use the original raw enclosure and nine use the centered fallback. Reflection gives the negative-cosine half. No correlated derivative bound is used.

The resulting damping margins are

\[
\delta_P=\frac1{200},\qquad
\delta_V=48(0.999N)
=0.058915625495904>0.
\]

The final vacuum interval is deliberately narrow but has a strictly positive width and contains the certified saddle nome in its interior. The closure theorem permits arbitrarily small fixed scale neighborhoods. Its eventual integer-power rounding can likewise be made arbitrarily small by increasing charge. The independent \(0.1\%\) angular boxes contain those smaller neighborhoods. No effective charge threshold or fixed scale spacing is asserted here.

## Cover lineage

All continuations process only saved pending rectangles. Accepted streams remain unchanged. The final primary chain is:

| Record | New nodes | New accepted leaves | Pending at checkpoint |
| --- | ---: | ---: | ---: |
| [primary](upper-relaxed-primary.json) | 500000 | 249983 | 35 |
| [primary-2](upper-relaxed-primary-2.json) | 1500000 | 750009 | 17 |
| [primary-3](upper-relaxed-primary-3.json) | 500000 | 250002 | 13 |
| [primary-4](upper-relaxed-primary-4.json) | 253033 | 126523 | 0 |

Every primary segment proves the same net target \(399/200\), on the unchanged radial domain. The analytic prefix covers \(0<r\le10^{-4}\) with net upper bound below \(-0.03989774155\). The largest recorded rectangle upper endpoint is below \(1.994999992<399/200\).

The vacuum chain first used a needlessly broad radial interval, then retained every accepted record while restricting only the pending rectangles:

| Record | Radial domain | Raw target | New nodes | New accepted leaves | Pending |
| --- | --- | ---: | ---: | ---: | ---: |
| [vacuum](upper-relaxed-vacuum.json) | \([0.138,0.1383]\) | \(3/2\) | 1000000 | 499985 | 31 |
| [vacuum-2](upper-relaxed-vacuum-2.json) | same | \(2\) | 52000 | 26002 | 27 |
| [vacuum-restricted](upper-relaxed-vacuum-restricted.json) | \([0.13812,0.13814]\) | \(2\) | 31961 | 15972 | 24 |
| [vacuum-narrow](upper-relaxed-vacuum-narrow.json) | \([0.1381288076,0.1381288077]\) | \(2\) | 105 | 56 | 0 |

An earlier raw \(3/2\) bound remains valid at target \(2\). For each radial restriction, if old accepted and pending rectangles cover the old domain, their intersections with the new radial interval cover the new domain. Old accepted inequalities remain valid on every subset, so only pending intersections require additional proof. Exact source rectangles, original pending-list hashes, clipped roots, and discarded empty intersections are recorded. Closed zero-width intersections are retained. The first restriction discards 20 empty pending intersections and leaves seven roots; the second discards 17 and again leaves seven roots. No earlier accepted cell is recomputed.

The final cumulative vacuum counts, 1,084,066 nodes and 542,015 accepted records, include earlier records outside the final narrow interval. They are not a partition count for that interval. The 56 final leaves cover its seven starting strips completely. The broader preliminary domains are not asserted to have complete covers.

The producer SHA-256 values are:

* [Scalar/envelope](upper-relaxed-scalar.py): `83f3ecdf91ac7eff8ee4cdbb9b1eaccaa15e7d9796d45f40d02e9d7c9ffe7c8c`.
* [All primary segments](upper-relaxed-cover.py): `b852a33f929abc5f06f5af6563f392d3f0d7170b66ed4d6e0791b27bcbc5131a`.
* [Initial vacuum](upper-shape-cover.py): `352d2d1a707d5d2a29fc7365856a3d68c6203bee7304749d53099a31b84b8666`.
* [Vacuum target continuation](upper-relaxed-vacuum-cover.py): `fb091ea5a91ab9d4fdc590950bf771685b08a5627c54dd9d5d45a421e4643130`.
* [First vacuum restriction](upper-relaxed-vacuum-restricted.py): `8d261c28f41653fb81be3d499c53f87d1616187bd37d8e53553e8e34de9cd9a3`.
* [Final vacuum restriction](upper-relaxed-vacuum-cheap.py): `536ab53ce8cc6fe4cd938788644570a292348735f610f26041047f413d5ab843`.

Every angular record also includes the imported Fourier/tail source hash `a98c023a8722071359ba22fcb80065136bc043c54879aa8414a415a003fb7c0a`, the exact input hash, the other imported producer hashes, and its uncompressed rectangle-stream hash. Each successor records predecessor metadata and stream hashes. The largest compressed segment is about 24 MiB; no split archive is required.

The [correlated derivative variant](upper-relaxed-cover-correlated.py) and its [pending-cell probe record](upper-relaxed-cover-correlated-plan.json) are exploratory. Some raw bounds improved, but the probes did not justify using that extra path in the accepted covers. Every vacuum continuation records `correlation: none`; no accepted leaf uses a correlated derivative enclosure.

## All-dimension application

The scalar data are for the exact rational base measure. Their strict margins persist for sufficiently small independent strength variations, including the entire negative-vacuum envelope: each real kernel is continuous jointly in the shape, strength, and real coordinate on the compact envelope interval, including its explicitly evaluated cusp limit. The vacuum stationary root is simple by the full angular damping, so it and its reflected coefficient also vary continuously. The fixed \(0.1\%\) angular boxes contain these smaller strength neighborhoods.

For any \(\varepsilon>0\), choose \(z_b<1-v\) sufficiently close to \(1-v\), a target \(\mu_0<\mu(v)+\varepsilon\) with \(M_\nu(z_b)<\mu_0\), and a mixing parameter strictly between \(G_0(z_b)\) and the nearby vacuum values. The two angular domains contain the required contours with strict radial margins. Three sufficiently close positive scales \(L_1=1-2\eta,L_2=1-\eta,L_3=1\), their integer ceiling powers at large charge, and fixed rational exponential weights then stay within the preserved neighborhoods.

The direct real-phase theorem discards the nonnegative first real integral exactly, including for the complete vacuum. For low primaries the scalar inequality \(rH(1-v)<\mu(v)\), preserved at the chosen nearby endpoint, makes the negative real phase smaller than the positive saddle phase. The certified whole negative-vacuum envelope gives the corresponding vacuum separation. Above both channel thresholds the exact positive real formula handles the whole unbounded primary range. The local three-scale cycle has gain \(12N\eta\log2+O(\eta^2)>0\); its positive donors dominate the one-sided negative bound in each endpoint layer. Thus the same finite functional is positive on the vacuum and every dimension at or above \(\mu_0c\), uniformly for sufficiently large real charge. The accepted fixed-charge swapping theorem excludes that gap. Letting \(\varepsilon\downarrow0\) yields the limiting coefficient.

This argument uses no whole-real sign of \(P_\nu\), no global monotonicity of \(M^+_\nu\), and no upper bound on the positive first real integral. It retains the HMR positive-kernel and analytic contour premises stated in [real-phase-relaxation.md](real-phase-relaxation.md).

## Reproduction

The following commands concern only the new frozen input and write to a fresh reproduction directory. A budgeted incomplete cover exits with status two; its successor continues only the saved pending list. The two vacuum continuations that were stopped gracefully are reproduced with their exact recorded node counts, so the same subdivision partitions are obtained without reproducing wall-clock stop timing. Metadata timing, stop-reason fields, and gzip headers can differ; the source and bound computations are unchanged. No accepted historical certificate was rerun while producing the result above.

```sh
UPPER_WORK=research/integral-modular-extremal-gap/work
UPPER_SHAPE="$UPPER_WORK/upper-relaxed-candidate-26.json"
UPPER_OUT="$UPPER_WORK/reproduction-upper-relaxed"
mkdir "$UPPER_OUT"

uv run --with python-flint python "$UPPER_WORK/upper-relaxed-scalar.py" \
    --shape "$UPPER_SHAPE" --v-lower 8964/10000 --v-upper 89641/100000 \
    --envelope-gap 1/100 --primary-r-upper 6841133/1000000000 \
    --mu-upper 2328411/20000000 --output "$UPPER_OUT/upper-relaxed-scalar.json"

uv run --with python-flint python "$UPPER_WORK/upper-relaxed-cover.py" \
    --shape "$UPPER_SHAPE" --bound 399/200 --uncertainty 1/1000 \
    --r-upper 6841133/1000000000 --limit 500000 \
    --output "$UPPER_OUT/upper-relaxed-primary.json"
uv run --with python-flint python "$UPPER_WORK/upper-relaxed-cover.py" \
    --shape "$UPPER_SHAPE" --resume-from "$UPPER_OUT/upper-relaxed-primary.json" \
    --output "$UPPER_OUT/upper-relaxed-primary-2.json" --limit 1500000
uv run --with python-flint python "$UPPER_WORK/upper-relaxed-cover.py" \
    --shape "$UPPER_SHAPE" --resume-from "$UPPER_OUT/upper-relaxed-primary-2.json" \
    --output "$UPPER_OUT/upper-relaxed-primary-3.json" --limit 500000
uv run --with python-flint python "$UPPER_WORK/upper-relaxed-cover.py" \
    --shape "$UPPER_SHAPE" --resume-from "$UPPER_OUT/upper-relaxed-primary-3.json" \
    --output "$UPPER_OUT/upper-relaxed-primary-4.json" --limit 500000

uv run --with python-flint python "$UPPER_WORK/upper-shape-cover.py" \
    --shape "$UPPER_SHAPE" --mode vacuum --r-lower 69/500 --r-upper 1383/10000 \
    --bound 3/2 --limit 1000000 --output "$UPPER_OUT/upper-relaxed-vacuum.json"
uv run --with python-flint python "$UPPER_WORK/upper-relaxed-vacuum-cover.py" \
    --shape "$UPPER_SHAPE" --resume-from "$UPPER_OUT/upper-relaxed-vacuum.json" \
    --output "$UPPER_OUT/upper-relaxed-vacuum-2.json" --bound 2 \
    --limit 52000 --correlation none
uv run --with python-flint python "$UPPER_WORK/upper-relaxed-vacuum-restricted.py" \
    --resume-from "$UPPER_OUT/upper-relaxed-vacuum-2.json" \
    --output "$UPPER_OUT/upper-relaxed-vacuum-restricted.json" \
    --r-lower 3453/25000 --r-upper 6907/50000 --limit 31961
uv run --with python-flint python "$UPPER_WORK/upper-relaxed-vacuum-cheap.py" \
    --resume-from "$UPPER_OUT/upper-relaxed-vacuum-restricted.json" \
    --output "$UPPER_OUT/upper-relaxed-vacuum-narrow.json" \
    --r-lower 1381288076/10000000000 --r-upper 1381288077/10000000000 \
    --radial-balance 1/100000000 --limit 300000
```
