# Validation record

Checked on 2026-09-26 against lean-3 snapshot `ac9346665002e365ed2eaacc71bf0da5117ab849`, recorded in [baseline.json](../baseline.json). The gap and entropy articles remain independent bilingual documents with one shared website. This update uses targeted visual review, as requested by Owner.

## Mathematical scope

* Theorem 2.2 now covers every sufficiently large real $a$, with exact central charge $c=12a+1$. Both the proportional and fixed-gap statements, parameter estimates, construction and limits use this real parameter. Integer moment degrees and layer indices still use floor or ceiling operations. Choosing the family pointwise does not assert continuity in the charge or gap.
* Proposition 2.3 is stated directly for each fixed nonnegative gap: one family has the exact gap, both gap limits, and every fixed-kernel, finite-order smooth entropy expansion. The family is chosen before the kernel and order. A separate theorem gives the stronger uniform construction at fixed cutoff; taking $B=\delta+1$ and one selector proves the direct statement.
* The all-spin observable, descendant count, cylinder-energy shift, prescribed coefficients and analytic proof remain explicit. The text does not infer entropy asymptotics for the proportional-gap family, sharp windows, fixed-spin counting, convergence of an infinite expansion, or a complete CFT.
* The source correspondence uses the new direct entropy endpoint and removes three retired gap bindings. The human Conjecture D corollary follows from the current proportional family. The corresponding paper snapshot is `9116027bf2876591a0283459e8a1dd0d26270f43`; the text distinguishes the implemented coefficient algorithm from Appendix F's alternative coefficient formulas.
* Article review checked the changed quantifiers and proof steps against the accepted contracts. Formal proof validation remains the research unit's responsibility; this task did not rerun Lean elaboration or kernel replay.

## Source correspondence

The source stage of `make all` passed. It reads the pinned Git archive in memory, excluding concurrent working-tree changes. All 171 declaration links resolve to module pages and line anchors in that snapshot.

| Check | Gap article | Entropy article |
| --- | ---: | ---: |
| Resolved Lean declarations | 128 | 43 |
| Matched bilingual mathematical fragments | 1,279 | 404 |
| Matched PDF label numbers | 170 | 82 |
| Matched PDF/web theorem and equation numbers | 158 | 76 |
| Checked visible equation references per language | 86 | 34 |

Bilingual labels, references, environments and proof metadata agree within each article. [output-check.json](output-check.json) records the current machine checks and artifact hashes.

## PDF

All four builds passed, using pdfLaTeX for English and XeLaTeX for Chinese. Final logs contain no warnings, overfull or underfull boxes, missing characters, undefined references or repeated labels. Long source identifiers have explicit line-break opportunities.

| Edition | Page count | Physical pages visually sampled |
| --- | ---: | --- |
| Gap, English | 54 | 6 |
| Gap, Chinese | 49 | 5, 6 |
| Entropy, English | 22 | 4, 5, 20, 21 |
| Entropy, Chinese | 19 | 4, 18 |

These nine pages were rendered with `pdftoppm -cropbox` and inspected for the updated theorem statements, final entropy proofs, source correspondence, formula visibility and page numbering. No clipping or overlap was found in the sample. This was not a full-page visual audit. Rendered samples are kept under the ignored `work/render/update-20260926/` directory.

All editions use the reference template's `yurie-dev` setting `\yurieDev{ref}`: pale green paper, muted green page numbers near the upper left and the default outer-margin crop. The checked first-page CropBox is `[39.78, 51.48, 572.22, 740.52]`, a 6.5% inset on each side of the underlying letter page. The text layout remains unchanged by cropping. Each web download matches its reading PDF byte for byte.

## Web

The lightweight browser run scanned all 36 reading and index pages: 3,366 MathJax containers rendered without mathematical or JavaScript errors. It checked all four PDF downloads and bidirectional language anchors for the gap theorem, direct entropy theorem and uniform strengthening. Their source links reached the correct declarations, and the displayed source matched the pinned Git revision.

The changed entropy dependency graph was sampled: 11 nodes, 10 edges and a working theorem popup. Four screenshots covered the landing page, both English main theorems and the Chinese entropy theorem at a 390-pixel viewport. The pale green theme, navigation and statement text remained legible; wide formulas retain their local horizontal scrolling container.

[browser-check.json](browser-check.json) records this run's results and hashes. The earlier exhaustive interaction and nested-prefix deployment checks were not repeated. The only optional missing resource was the favicon. The temporary QA server has been stopped; use `make serve` for local reading.

## Package portability

* All five bundled Yurie packages and their MIT license match [the manifest](../vendor/yurie/manifest.json). The LaTeX recorder files show the bundled packages loaded from `vendor/yurie/`, with no personal TeX input outside this document directory. The newly included `yurie-dev.sty` is unmodified upstream source.
* Chinese editions use the TeX distribution's Fandol fonts. Standard TeX packages, Graphviz and the locked Python dependencies remain required.
* Authored source, generated reading artifacts and validation records stay under `doc/modular-bootstrap-conjecture-d/`. Generated PDF, HTML, auxiliary files and screenshots are ignored by Git. The reading and update guides describe rebuilding and static hosting.
