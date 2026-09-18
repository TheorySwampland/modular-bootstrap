# Modular bootstrap research

English research records on two-dimensional conformal field theory and the large-central-charge modular bootstrap.

Last researched: **2026-09-09**. Throughout the main survey, **c_L = c_R = c**, so the total central charge is **2c**. Results about dimension gaps, scalar gaps, twist gaps, and different chiral algebras are recorded separately.

## Research notes

- [Conjectures: compiled PDF](notes/conjectures/conjectures.pdf) and [standalone LaTeX source](notes/conjectures/conjectures.tex) — definitions, Conjectures A/B/C/C-sharp/D/D-sharp, BTZ interpretation, and torus spectra for pure gravity; manuscript updated 13 September 2026.
- [Large-c modular bootstrap: research survey](notes/large-c-modular-bootstrap.md) — conventions, results, methods, reading route, and research questions.
- [A precise conjecture for the optimal large-c bound](notes/optimal-bound-conjecture.md) — spinless optimization, a discrete spectrum with full modular invariance, separate conjectures for their asymptotic bounds, and implications for massless BTZ.
- [Mathematical well-posedness audit](notes/conjecture-rigor-audit.md) — definitions, quantifiers, gap extraction, the original four conjectures, and an addendum for D/D-sharp.
- [Source and claim audit](notes/source-audit.md) — search scope and checks on stronger or very recent claims.
- [BibTeX bibliography](references.bib) — references used in the notes; years refer to first arXiv submission unless otherwise specified.

## Repository layout

```text
.
├── README.md
├── Makefile
├── references.bib
└── notes/
    ├── large-c-modular-bootstrap.md
    ├── optimal-bound-conjecture.md
    ├── conjecture-rigor-audit.md
    ├── source-audit.md
    └── conjectures/
        ├── conjectures.tex
        └── conjectures.pdf
```

## Build the manuscript

Reading the Markdown notes or the checked-in PDF requires no build tools.
To rebuild the manuscript, use `make` and a TeX Live or MacTeX installation
with `latexmk`, pdfLaTeX, and the packages listed in the LaTeX preamble.

Run these commands from the repository root:

```sh
make pdf
```

The rebuilt PDF is written to `build/conjectures/conjectures.pdf`, with
auxiliary files in the same ignored directory. The manuscript includes its
own bibliography; editing `references.bib` does not automatically change
the manuscript's references.

After reviewing the rebuilt PDF, refresh the versioned reading copy with:

```sh
make update-pdf
```

Use `make clean` to remove generated build files. The versioned PDF in
`notes/conjectures/` is preserved. Run `make help` to list the commands.

## Version-control conventions

- Track research notes, LaTeX sources, the bibliography, and the main
  reading PDF. When revising the manuscript, commit the source and its
  reviewed PDF together.
- Keep operating-system metadata, editor temporary files, and LaTeX
  auxiliary files out of Git; the root `.gitignore` defines these rules.
- `notes/conjectures/snapshots/` and `notes/conjectures/latexdiff/` are local
  working archives excluded from Git. They remain on disk but are absent
  from a clone; use commits to preserve revisions in the repository.
- Use UTF-8 and LF line endings. `.editorconfig` records editing defaults,
  and `.gitattributes` configures text normalization and LaTeX/Markdown
  diffs while treating PDFs as binary files.

Review a change before committing it:

```sh
git status --short
git diff
git add <changed-files>
git diff --cached
git commit -m "Describe the research or maintenance change"
```
