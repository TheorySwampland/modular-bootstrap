# Validation record

Checked on 2026-09-23 against the accepted lean-3 snapshot `c8cc5e417794faaaaf953dc744f0c3e021a18955`, recorded in [baseline.json](../baseline.json). The two articles have independent numbering and share one source snapshot and website.

## Mathematical scope

* The gap article gives one direct proof of Theorem 2.2 along the exact sequence `a_K = 100 K / 31`. It includes every sufficiently small positive real proportional gap and every fixed nonnegative gap, the zero endpoint, a unique unit scalar first primary, and full character admissibility of the same permanent spectrum. The former integer teaching model and separate extension chapter are removed.
* The entropy article explains Proposition 2.3 for the stronger fixed-cutoff construction. Its full-state count includes every spin, both descendant towers and the null-subtracted vacuum. For each fixed compact smooth kernel, finite expansion order and compact positive energy-ratio interval, the threshold and error bound are uniform over the prescribed gap and allowed quadrature selectors.
* The fixed-cutoff entropy statement is distinguished from the proportional-gap counterexample. The text does not infer entropy asymptotics for that proportional family, sharp-window or fixed-spin counting, convergence of an infinite expansion, or a complete CFT.
* Independent mathematical review checked the gap proof's constant order, real floor/ceiling schedules, direct threshold transfer, strict node separation, actual unit multiplicity and thermal limit. The common reference estimates are uniform over the marker interval used by the construction.
* Independent review of the entropy proof checked the fixed-start reserve and initial repair budget; signed moment comparison and descendant summation; low-energy reference mass; exact density normalization and cylinder shift; complex Poisson comparison on the full contour; saddle coefficients, Gaussian parity, next-order remainder and positivity before taking logarithms. A Chinese spot-check verified the key quantifiers, energy conventions, coefficients and remainder orders.
* Formal proof validation remains the research unit's responsibility. This task read its accepted source and review record; it did not rerun Lean elaboration or kernel replay.

## Source correspondence

`make source-check` and the source stage of `make all` passed. The source browser reads the pinned Git archive in memory, so concurrent working-tree changes are excluded.

| Check | Gap article | Entropy article |
| --- | ---: | ---: |
| Resolved Lean declarations | 131 | 41 |
| Matched bilingual mathematical fragments | 1,271 | 375 |
| Matched PDF label numbers | 170 | 80 |
| Matched PDF/web theorem and equation numbers | 158 | 74 |
| Checked visible equation references per language | 86 | 32 |

The 172 declaration links resolve to module pages and line anchors in the accepted snapshot. Bilingual labels, references, environments and formal-proof metadata agree within each article. The declaration map records article membership.

## PDF

All four builds passed, using pdfLaTeX for English and XeLaTeX for Chinese. Final logs contain no warnings, overfull or underfull boxes, missing characters, undefined references or repeated labels.

| Article | English page count | Chinese page count |
| --- | ---: | ---: |
| Gap families | 54 | 48 |
| Smooth BTZ entropy | 21 | 18 |

All 141 pages were rendered with Poppler and visually reviewed. Detailed checks covered the main theorems, zero endpoint, thermal estimates, analytic appendix, entropy coefficients and final proofs. Heading reserves keep subsection titles with their following content; single multiline identities use `aligned` so the identity stays on one page. The Chinese source-name and derivative paragraphs were adjusted to remove overflow. Changed pages were rendered and reviewed again.

[output-check.json](output-check.json) records the final PDF hashes and machine checks. The website's four downloads match those PDFs byte for byte. Reproduce those checks with `uv run python script/validate_output.py` after a complete build.

## Web

The site has one bilingual landing page and four article editions: `en/gap/`, `zh/gap/`, `en/entropy/` and `zh/entropy/`. It contains 20 language-switchable page pairs, including each article's index and dependency graph. Old single-article routes and compatibility aliases are absent.

The browser matrix exercised the landing language preference, article/companion/home navigation, theorem and equation anchors across languages, proof expansion by mouse and keyboard, dependency-graph popups, all four PDF downloads, pinned source navigation, 390-pixel mobile layouts and deployment below a nested URL prefix. The gap graph has 38 nodes and 50 edges; the entropy graph has 10 nodes and 9 edges.

Across 36 article reading/index pages, all 3,292 MathJax containers rendered without mathematical or JavaScript errors. Source-page lines for both public results were compared with the pinned Git revision. Detailed browser results and final focused regressions are recorded in [browser-check.json](browser-check.json). The temporary QA server is stopped when testing finishes; use `make serve` for local reading.

Visual review found and corrected a dependency-graph header overlap caused by the added navigation row. A focused regression checked all four graph headers and legend menus at 1,440 and 390 pixels, the final bilingual analytic appendix, and all four final PDF hashes. All 22 browser screenshots were reviewed; the only optional missing resource was the favicon. Temporary QA servers have been stopped.

## Package portability

* Manifest hashes for all four bundled Yurie packages and their MIT license were verified. The four LaTeX recorder files show those packages loaded from this document's `vendor/yurie/` directory, with no personal TeX input outside the document directory.
* The Chinese editions use the TeX distribution's Fandol fonts. Standard TeX packages, Graphviz and the locked Python dependencies remain required.
* All authored source, generated reading artifacts and current validation records are under `doc/modular-bootstrap-conjecture-d/`. Generated PDFs, HTML, auxiliary files and review screenshots are ignored by Git; the reading and update guides describe rebuilding and static hosting.
