# Validation record

Checked on 2026-09-23 against the accepted lean-3 Theorem 2.2 snapshot `ca7e442dbfe14e4ce05233aa9f8fc8476f105e54`, recorded in [baseline.json](../baseline.json).

## Mathematical scope

* The main statement covers every sufficiently small positive real proportional gap and every fixed nonnegative gap, including zero, along the exact charge sequence `a_K = 100 K / 31`. The sufficiently large index threshold may depend on the chosen parameter.
* The first primary is a unique scalar with actual multiplicity one, and the same spectrum satisfies full character admissibility. The text distinguishes shifted energy from cylinder energy.
* Sections 3–8 retain the inherited integer construction as a teaching model. Section 9 supplies the real-parameter construction, strict first-state separation, direct zero-endpoint transfer, complete limiting spectrum and family limits.
* An independent mathematical review checked the new statement and proof against the accepted contract and construction. It checked floor and ceiling bounds, constants fixed before the real ratio, the transfer sign and threshold coefficient, reference and initialization budgets, and the singleton occurrence fiber. No substantive issue remained.
* The new construction is mapped in [lean3-gap-family-map.md](lean3-gap-family-map.md). The older repair, initial-quadrature and iteration maps are marked as historical accounts of the inherited machinery. Neither the subsequent entropy claim nor the stronger common-threshold fixed-cutoff interface is included.
* Formal proof validation remains the research unit's responsibility. This task read its accepted review and audit record; it did not rerun Lean elaboration or kernel replay.

## Source correspondence

* `make source-check` passed: all 139 referenced Lean declarations were located without ambiguity, and both editions' labels, references and environments agree.
* All 1,356 mathematical fragments agree between the editions, allowing translated text within formulas and terminal punctuation. A separate translation review checked the new proof's wording and mathematical meaning.
* The source browser reads the committed Git tree in memory, excluding later worktree changes. Its tree and source/configuration hash match the recorded baseline, including vendored Lean dependencies.
* All 139 declaration links resolve to an existing module page and line anchor. Browser checks also compared the public family theorem and zero-gap source pages line by line with the pinned Git revision.

## PDF

* Both builds passed using pdfLaTeX for English and XeLaTeX for Chinese. Final logs contain no warnings, overfull or underfull boxes, missing characters, undefined references or repeated labels.
* The final English PDF has 56 pages; the Chinese PDF has 51. All pages were rendered with Poppler and visually reviewed. Detailed checks covered the main theorem, Section 9, the zero endpoint and the source correspondence appendix. The final pagination adjustment keeps the Chinese fixed-gap subsection heading with its lemma.
* All 181 labelled section, theorem and equation numbers match between the PDFs. The 167 extractable labelled theorem/equation numbers match both web editions; visible equation references also match the PDF numbers. Multiline identities use `aligned` inside `equation` to keep their rows together and their numbering consistent across renderers.
* [bilingual-check.json](bilingual-check.json) records the counts and final PDF hashes.

## Web

* The plasTeX/leanblueprint build generated both editions and 13 pairs of language-switchable pages, including the index and dependency graph.
* Browser checks exercised bidirectional language switching with the new theorem, chapter and equation anchors, zero-endpoint proof expansion by mouse and keyboard, pinned source navigation, a dependency-graph popup, 390-pixel mobile layouts and deployment under a nested URL prefix.
* Across all 24 reading pages, 2,712 mathematical expressions rendered without MathJax or JavaScript errors. The graph contains 41 nodes and 55 edges. The only console 404 was the optional favicon.
* Detailed results are in [bilingual-browser-check.json](bilingual-browser-check.json). Its temporary server was stopped; use `make serve` for the reading server on port 8000.

## Package portability

* Manifest hashes for all four bundled Yurie packages and their MIT license were rechecked. Both current LaTeX recorder files show these packages loaded from this document's `vendor/yurie/` directory and no personal TeX inputs outside the document directory.
* The Chinese PDF embeds the distribution's Fandol fonts. Standard TeX distribution packages and fonts remain required.
* [vendor-check.json](vendor-check.json) preserves the earlier 2026-09-22 isolated-build test for the unchanged package bundle: empty personal TeX trees, a clean auxiliary directory and identical rendering of the then-current 47-page English PDF. That page count and raster comparison are historical, not a comparison of the new manuscript.
* [browser-check.json](browser-check.json) likewise preserves the earlier single-language browser test. The current bilingual browser record above supersedes it for this edition.
