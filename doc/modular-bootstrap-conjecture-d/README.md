# Conjecture D exposition

A bilingual mathematical exposition of the Conjecture D counterexample and the two gap families of Theorem 2.2 for readers with a mathematical-physics background. The English and Chinese editions develop the theorem, the construction, and the analytic proof in successive layers, with Lean declaration links and a dependency graph in the web edition. See [更新指南 / update guide](UPDATE.md) for maintaining the source, translations and generated output.

## Quick start

From the repository root, with `uv`, `make`, a TeX installation providing `kpsewhich`, and Graphviz installed (`dot` plus its development headers/libraries for `pygraphviz`; a C build toolchain may be needed):

```sh
cd doc/modular-bootstrap-conjecture-d
uv sync
make web
make serve
```

Open <http://127.0.0.1:8000/> for English or <http://127.0.0.1:8000/zh/> for Chinese. The language switch links corresponding pages. No Lean installation or Lean build is needed. To publish the website, upload the entire generated `blueprint/web/` directory to a static web host, including its `zh/` and `source/` directories. Formula rendering loads MathJax from a CDN, so readers need internet access. For a temporary preview accessible from another machine, replace `make serve` with:

```sh
uv run python -m http.server 8000 --bind 0.0.0.0 --directory blueprint/web
```

Choose either the [English PDF](output/pdf/conjecture-d.pdf) or the [中文 PDF](output/pdf/conjecture-d-zh.pdf); they contain the same mathematics. Run `make pdf` to generate both, or `make pdf-en` / `make pdf-zh` for one language. This requires `latexmk`, pdfLaTeX and XeLaTeX, with CTeX, Fandol fonts and the standard packages/fonts from a recent full TeX Live or MacTeX installation (tested with TeX Live 2025). The four Yurie packages are [bundled in this repository](vendor/yurie/README.md) and selected automatically. Generated PDF and HTML files are not committed, so a fresh clone must build them or obtain the built artifacts from a collaborator.

Read Sections 1–2 first for the theorem and construction idea, then Section 9 for the two gap families of Theorem 2.2. Sections 3–8 develop the inherited integer-parameter construction as a teaching model for the proof; Appendix A explains the analysis, and Appendix B gives the correspondence with Lean. The PDF and website contain the same mathematical text; the website also provides expandable proofs, a dependency graph and source links. No prior Lean knowledge is required.

## Entry

* PDF: [English](output/pdf/conjecture-d.pdf), [中文](output/pdf/conjecture-d-zh.pdf).
* TeX entry: [English](blueprint/src/print.tex), [中文](blueprint/src/print-zh.tex); content shared with the web edition: [English](blueprint/src/content.tex), [中文](blueprint/src/zh/content.tex).
* Web entry after building: [English](blueprint/web/index.html), [中文](blueprint/web/zh/index.html).
* Maintenance: [更新指南 / update guide](UPDATE.md).
* Source baseline: [baseline.json](baseline.json).
* Declaration map after building: [work/decl-map.json](work/decl-map.json).
* Validation record: [work/validation.md](work/validation.md).

## Baseline

The mathematical baseline is the accepted Theorem 2.2 result in [lean-3](../../research/modular-bootstrap-conjecture-d-lean-3/output/README.md), pinned in `baseline.json` to the following committed snapshot. Lean is pinned to 4.34.0.

| Record | Value |
| --- | --- |
| Project | `research/modular-bootstrap-conjecture-d-lean-3/output` |
| Source revision | `ca7e442dbfe14e4ce05233aa9f8fc8476f105e54` |
| Project tree | `ca64ae98dae24983d7b461b47748fba4287ee535` |
| Source SHA-256 | `655c3b924246417f8aeda0845cd50be623cd1c7b33942a983d57b638b3f321dd` |

The build reads this revision with `git archive` in memory and hashes its source and configuration, including vendored Lean dependencies. Later commits and uncommitted changes to the research unit do not change the document's baseline or source links. A full clone retains the required Git objects; a shallow clone may need additional history fetched before building. To move to a newly reviewed revision, follow [UPDATE.md](UPDATE.md).

The formal meaning is described in [HUMAN-REVIEW.md](../../research/modular-bootstrap-conjecture-d-lean-3/output/HUMAN-REVIEW.md). The research unit's [validation record](../../research/modular-bootstrap-conjecture-d-lean-3/work/STATE.md) supplies its formal verification status; this documentation task does not rerun that proof audit. These repository links open the current files, while the document and generated source browser use the pinned revision above.

Theorem 2.2 gives two families along the exact sequence $a_K=100K/31$: a shifted gap $\kappa a_K$ for every sufficiently small positive real $\kappa$, and an arbitrary fixed shifted gap $\delta\ge0$, including zero. Each sufficiently large index has a pure admissible spectrum with a unique scalar first primary of multiplicity one. The threshold may depend on the chosen $\kappa$ or $\delta$. The exposition preserves the inherited integer-parameter construction in Sections 3–8 and explains the extension to these two families in Section 9. It covers neither the entropy claim in Proposition 2.3 nor the stronger fixed-cutoff interface in which one common threshold $K_0(B)$ works for every gap in $[0,B)$.

## Build

Run from this directory:

```sh
uv sync
make source-check
make pdf
make web
make serve
```

The English PDF uses pdfLaTeX; the Chinese PDF uses XeLaTeX with CTeX and the distribution's Fandol fonts. Both use SyncTeX and an `.aux` output directory, then copy the reading artifacts into `output/pdf/`. The template is adapted from `/Users/Reiko/Project/yuriever-dev/template/article.tex`, using the bundled `yurie` package family and `yurie-thm`. The template path records provenance and is not a build dependency. Its shared theorem numbering, title page, table of contents and equation numbering are retained; the development-mode page crop is not enabled. The build prepends `vendor/yurie/` to `TEXINPUTS`, so the reviewed package snapshot takes precedence over any personal installation.

The web edition uses the `leanblueprint` plasTeX plugin, Graphviz and the same mathematical text, with a separate minimal preamble. This documentation directory is outside the Lake project, so the build invokes plasTeX directly rather than the `leanblueprint` CLI's project-initialization assumptions. Python dependencies are managed by `uv` and pinned in `uv.lock`. The web build needs `kpsewhich` from a TeX installation to locate nested inputs; it does not run pdfLaTeX or load the Yurie packages. Poppler is used for PDF inspection.

The source browser is local: declaration links open a line-numbered copy of the referenced Lean module from the recorded baseline. It does not depend on a published doc-gen website. Serve the web directory with `make serve` for the complete blueprint interface.

## Correspondence check

`make source-check` checks the pinned Git snapshot's source hash, locates the fully qualified Lean declarations referenced by `\lean`, detects repeated labels, and verifies ordinary and blueprint cross-references in both languages. It also compares mathematical expressions, references and environment counts between the translations, allowing translated prose within mathematical `\text{...}` nodes. It is a source-level check, not Lean elaboration or an automatic assessment of translation accuracy or equivalence with formal statements. After reviewing changes to the accepted Lean source and updating both editions, use the baseline-refresh workflow in [UPDATE.md](UPDATE.md).

The blueprint graph records the mathematical dependencies chosen for the exposition. Its completion annotations are editorial mappings to the accepted formal results; they do not replace the unit's build and axiom audit. Mathematical symbols and proof explanations remain independent of the source's implementation names.

An optional check against an existing compiled Lean project is available:

```sh
make checkdecls LEAN_PROJECT=<compiled-project-directory>
```

That directory must already provide the `checkdecls` executable. This target neither builds the Lean project nor installs its dependencies; the document task uses the source-level check above.

## Writing convention

* State the physical or mathematical purpose before introducing an analytic device.
* Prefer established terminology and standard notation; write out expressions used only a few times when that is clearer.
* Keep the main theorem, proof mechanism, and quantitative estimates at distinct but connected reading depths.
* Preserve the exact hypotheses, endpoint conventions, choice of parameters and convergence statements of the accepted construction.
* Keep Lean navigation and build details in this README, the web interface and the correspondence appendix.
