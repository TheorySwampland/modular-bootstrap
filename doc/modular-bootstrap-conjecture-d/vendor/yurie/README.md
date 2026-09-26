# Yurie package snapshot

These five unmodified LaTeX packages are the complete set of personal TeX dependencies loaded by these articles: `yurie.sty`, `yurie-math.sty`, `yurie-phy.sty`, `yurie-thm.sty`, and `yurie-dev.sty`.

Source: [Yurie-LaTeXTool](https://github.com/yuriever/Yurie-LaTeXTool), commit `5d0541b4792b85e7bf76ba198c40ad835f9c04ce`, directory `LaTeXMacro/Package`. The upstream [MIT license](LICENSE) is copied unchanged. [manifest.json](manifest.json) records the source revision and SHA-256 hashes; there are no local package modifications.

`make pdf` prepends this directory to `TEXINPUTS`, so it uses this snapshot even if a different Yurie version is installed on the reader's machine. No personal TeX directory or separate Yurie installation is needed.

All four PDF editions follow the reference article template by calling `\yurieDev{ref}`. This gives the page a pale green background (`#f3f9f3`), places a muted green page number (`#779977`) near the upper left, and crops 6.5% from each edge of the original paper width or height. Cropping changes the visible PDF page without changing the text layout, theorem numbering, or pagination. The `ref` setting preserves citation commands; the package's annotation and endnote features are not used. The website uses the same background and accent colors without imitating printed page boundaries.

Standard dependencies remain supplied by the TeX distribution. The document was tested with TeX Live 2025. A full TeX Live or MacTeX installation includes the required packages and fonts; a minimal installation may need extra packages, particularly `zref-clever`, `mathdots`, `mleftright`, `adjustbox` (for `trimclip`), `needspace`, and the `mathabx`, `txfonts`, and `bbold` fonts.

To update this snapshot, copy the five files and license from a reviewed upstream revision, update the manifest hashes, and rebuild the PDF with an empty personal TeX tree. Check the LaTeX recorder file for the selected package paths and compare a representative page in each language before accepting the update.
