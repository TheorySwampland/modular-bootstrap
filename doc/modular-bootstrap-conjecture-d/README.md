# Modular bootstrap exposition

Two companion articles for mathematical physicists, each available in English and Chinese. Both develop the mathematical argument in layers and require no Lean knowledge. The website adds expandable proofs, a dependency graph, language switching and links to the accepted formal source.

## Reading

| Article | Question | PDF | TeX entry |
| --- | --- | --- | --- |
| Gap families and Conjecture D | How can a modular invariant spectrum with positive integer multiplicities have a prescribed first primary? Theorem 2.2 and its counterexample consequence. | [English](output/pdf/gap.pdf), [中文](output/pdf/gap-zh.pdf) | [English](blueprint/src/gap.tex), [中文](blueprint/src/gap-zh.tex) |
| Smooth BTZ entropy | Why do the constructed fixed-cutoff spectra reproduce the BTZ prediction to every finite order after smoothing? Proposition 2.3. | [English](output/pdf/entropy.pdf), [中文](output/pdf/entropy-zh.pdf) | [English](blueprint/src/entropy.tex), [中文](blueprint/src/entropy-zh.tex) |

Start with the statement and construction overview of the gap article. Its proof covers every sufficiently large real parameter $a$, with $c=12a+1$. The entropy article explains how one fixed-gap family has both gap limits and the prescribed entropy expansion for every fixed smooth kernel and finite order. The stronger fixed-cutoff construction supplies the uniform estimates used in its smooth comparison and saddle analysis. The two PDFs have independent numbering; their English and Chinese editions contain the same mathematics.

## Quick start

Install `uv`, `make`, Graphviz and a recent full TeX Live or MacTeX distribution. Graphviz must provide `dot` and the headers/libraries used by `pygraphviz`; building that dependency may require a C toolchain. TeX must provide `kpsewhich`, `latexmk`, pdfLaTeX, XeLaTeX, CTeX and Fandol fonts. The five Yurie packages and their license are [bundled here](vendor/yurie/README.md).

From the repository root:

```sh
cd doc/modular-bootstrap-conjecture-d
uv sync
make all
make serve
```

Open <http://127.0.0.1:8000/>. The landing page links both articles, both languages and all four PDFs. No Lean installation or Lean build is required. Generated PDFs, HTML, auxiliary files and screenshots are ignored by Git; a fresh clone builds them using the commands above.

## Build

Run these commands from this directory:

```sh
make source-check
make pdf
make web
uv run python script/validate_output.py
```

To rebuild a selected PDF:

```sh
uv run python script/build.py pdf --article gap --language en
uv run python script/build.py pdf --article entropy --language zh
```

English uses pdfLaTeX and Chinese uses XeLaTeX with TeX's Fandol fonts. Both use the bundled Yurie style and write SyncTeX/auxiliary files under `blueprint/src/.aux/`. Four reading PDFs are written to `output/pdf/`. The article template derives from Owner's Yurie article template; that personal template path is not a runtime dependency.

All four PDFs adopt the template's `yurie-dev` setting `\yurieDev{ref}`: a pale green page, muted green page numbers near the upper left, and cropped outer margins. The crop preserves the underlying text layout and pagination. The website uses the same color palette with its normal scrolling layout.

The website uses the `leanblueprint` plasTeX plugin and the same article content. Python dependencies are pinned in `uv.lock`. Run `make all` before publication so the site and downloadable PDFs correspond to the same text.

The output validator checks PDF/web numbering, bilingual structure, source links, download hashes and bundled style files. Its current report is `work/output-check.json`; visual and browser review are recorded separately.

## Hosting

Upload the entire generated `blueprint/web/` directory to a static host. Preserve `en/`, `zh/`, `source/`, `pdf/` and all generated assets. Relative links support hosting below a URL prefix. The site loads MathJax from a CDN, so formula rendering requires internet access.

For a temporary preview accessible from another machine:

```sh
uv run python -m http.server 8000 --bind 0.0.0.0 --directory blueprint/web
```

`make serve` binds only to the local machine. The public reading paths are `en/gap/`, `zh/gap/`, `en/entropy/` and `zh/entropy/`.

## Baseline

Both articles use the committed lean-3 output at `ac9346665002e365ed2eaacc71bf0da5117ab849`, which includes Theorem 2.2 and Proposition 2.3 for all sufficiently large real charges. [baseline.json](baseline.json) records the exact Git revision, project tree, Lean toolchain and source/configuration digest. The build reads that snapshot with `git archive` in memory; later research commits and uncommitted changes do not change the formal source displayed by the website. A full clone retains the needed Git objects; a shallow clone may need the relevant history fetched.

The current research project is the Lake package `modular_bootstrap`, with `GapFamily` for gap families and `BTZEntropy` for smooth entropy. It provides [the gap-family statement review](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/doc/human-review-gap-family.md), [the BTZ-entropy statement review](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/doc/human-review-btz-entropy.md) and [its verification record](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/work/STATE.md). These repository links open the current files; the website's source browser uses the pinned revision. Document checks do not repeat the formal build or axiom audit.

The entropy result concerns fixed-width smooth counting of all spins, descendants and the vacuum module. It gives an asymptotic expansion to every finite order, uniformly on positive compact energy-ratio intervals and within the specified construction class. It does not assert convergence of the expansion, sharp-window asymptotics, fixed-spin entropy or existence of a complete CFT.

## Maintenance

* [更新指南](UPDATE.md): edit an article, update the source baseline and publish a consistent build.
* [Validation](work/validation.md): checks performed on the current four PDFs and website.
* `blueprint/src/gap/` and `blueprint/src/entropy/`: independent article content; each has its Chinese counterpart under `zh/`.
* `blueprint/src/macros/`, `vendor/yurie/`, `script/`: shared typesetting and build support.

Prefer standard notation and explain the purpose of an analytic device before its estimates. Keep the theorem, proof mechanism and detailed bounds at connected reading depths. Source names and formal verification details belong in the correspondence appendix and web navigation.
