# Validation record

Checked on 2026-09-22 against the source baseline recorded in [baseline.json](../baseline.json).

## Source correspondence

* `make source-check` passed: 107 fully qualified Lean declarations were located, TeX references resolved, and the source/configuration digest matched the recorded baseline.
* All 107 generated source links have an existing module page and line anchor.
* An independent exposition review checked the theorem's quantifiers, central-charge convention, initial atom, repair mechanism, quadrature, parameter order, iteration and limiting argument against the accepted lean-2 construction. The resulting terminology and notation corrections are incorporated.
* This is an exposition and source-correspondence check. Formal proof validation remains the responsibility of the research unit's [recorded audit](../../../research/modular-bootstrap-conjecture-d-lean-2/work/STATE.md); this document task did not rerun Lean elaboration.

## PDF

* pdfLaTeX/latexmk compilation passed. The final log contains no warnings, overfull or underfull boxes, undefined references, or repeated labels.
* The final PDF has 47 pages, including its title page and two-page table of contents. All pages were rendered with Poppler and visually inspected for clipping, formula overflow, spacing and pagination.
* 137 extractable theorem and equation numbers were compared between the PDF and HTML editions, with no differences.

## Package portability

* The four packages in `vendor/yurie/` and their MIT license match the upstream snapshot and manifest hashes. The LaTeX recorder identified no other personal TeX dependencies.
* A complete PDF rebuild with a fresh auxiliary directory and empty `TEXMFHOME`, `TEXMFLOCAL`, `TEXMFCONFIG` and `TEXMFVAR` trees passed under TeX Live 2025. The recorder confirms that all four Yurie packages came from this repository, with no inputs from personal directories outside this document.
* Extracted PDF text is unchanged. All 47 pages rendered identically before and after vendoring at a comparison resolution of 700 pixels on the longer side. The final LaTeX log has no warnings.
* The structured result is in [vendor-check.json](vendor-check.json). Standard TeX distribution packages and fonts are still required.

## Web

* The web edition rebuilt successfully after the dependency changes. Removing `kpsewhich` from the executable search path produces an explicit prerequisite error before rendering, preventing plasTeX from silently skipping nested inputs.
* The plasTeX/leanblueprint build passed. A browser check found 152 typeset mathematical expressions and no rendering errors on the repair page.
* Proof expansion, a declaration-to-source jump including its target line, and a dependency-graph popup were exercised in a browser. The graph contains 36 nodes and 46 edges.
* The browser's structured results are recorded in [browser-check.json](browser-check.json). Its port 8765 belonged to the temporary test server; use `make serve` for the reading server on port 8000.
