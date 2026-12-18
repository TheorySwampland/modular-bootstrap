# Uncertainty theorem source

> Local paper files are available in this directory at commit `becc2de77a8d`.

The exact publisher PDF [bonami-demange-jaming-2003.pdf](https://doi.org/10.4171/RMI/337) was downloaded on 2026-09-29 from [EMS Press](https://ems.press/content/serial-article-files/38036?nt=1). Its bytes have not been edited.

* Article: Aline Bonami, Bruno Demange, Philippe Jaming, “Hermite functions and uncertainty principles for the Fourier and the windowed Fourier transforms,” *Revista Matemática Iberoamericana* **19** (2003), 23–55.
* DOI: [10.4171/RMI/337](https://doi.org/10.4171/RMI/337).
* Source length: 275472 bytes.
* SHA-256: `40a05123ae565024e9ee557b5506bc6823cfc0d000d5e03fb5d870260568896a`.

The only imported mathematical statement is the one-dimensional case of Proposition 3.4, printed page 36, PDF page 14. Its Fourier convention, defined on printed page 23, is \(\widehat f(y)=\int f(x)e^{-2\pi ixy}dx\). For pointwise bounds by degree-\(N\) polynomial factors times Gaussians with exponents \(a,b\), the proposition gives zero when \(ab>1\), and a degree-at-most-\(N\) polynomial times the first Gaussian when \(ab=1\). The application in [the transverse Poisson proof](../transverse-poisson.md) uses \(N=1\), \(a=\beta\), \(b=\alpha\), and separately uses the sharper polynomial-free bound to make the critical polynomial constant.

The publisher's PDF statement, its normalization, and both relevant cases were inspected directly. No inference is taken from a search-result abstract. The present branch's Poisson identity, row bound, marginal reduction, and application to T-null seeds are derived in the local proof.
