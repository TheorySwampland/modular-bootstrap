"""Keep plasTeX 3.1 equation numbering consistent with the pdfLaTeX edition.

plasTeX treats ``cases`` as a numbered equation array and captures the numeric
section format in ``numberwithin`` before ``appendix`` changes it to a letter.
These parser-only corrections leave the mathematical TeX source unchanged.
"""

from plasTeX.Packages.amsmath import _AMSEquationStar
from plasTeX.Packages.article import appendix as ArticleAppendix


class cases(_AMSEquationStar):
    """The rows of a cases expression never have their own equation numbers."""


class appendix(ArticleAppendix):
    def invoke(self, tex):
        result = super().invoke(tex)
        context = self.ownerDocument.context
        context["theequation"].format = context["thesection"].format + ".${equation}"
        return result
