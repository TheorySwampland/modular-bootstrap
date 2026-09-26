"""Build the two-article landing page and localize each reading edition.

Only generated interface strings are translated here. Mathematical prose lives
in the reviewed TeX sources. HTMLParser preserves script, math and source links.
All URLs are relative so the complete web directory can be hosted at any path.
"""

from __future__ import annotations

import argparse
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "blueprint" / "web"
ARTICLES = ("gap", "entropy")
ARTICLE_TITLE = {
    "gap": {"en": "The gap theorem", "zh": "谱隙定理"},
    "entropy": {"en": "Smoothed BTZ entropy", "zh": "平滑 BTZ 熵"},
}
UI_ZH = {
    "Home": "首页",
    "Contents": "目录",
    "Table of Contents": "目录",
    "Abstract": "摘要",
    "Dependencies": "依赖关系",
    "Dependency graph": "依赖图",
    "Legend": "图例",
    "Uses": "使用的结果",
    "Used by": "用于以下结果",
    "Proves": "证明的结果",
    "Lean declarations": "Lean 声明",
    "Proof": "证明",
    "LaTeX": "正文",
    "Boxes": "矩形",
    "definitions": "定义",
    "Ellipses": "椭圆",
    "theorems and lemmas": "定理与引理",
    "Blue border": "蓝色边框",
    "Orange border": "橙色边框",
    "Blue background": "蓝色背景",
    "Green border": "绿色边框",
    "Green background": "绿色背景",
    "Dark green background": "深绿色背景",
    "Dark green border": "深绿色边框",
    "this is in Mathlib": "已收录于 Mathlib",
}
LEGEND_ZH = {
    "the": "此结果的",
    "statement": "陈述",
    "proof": "证明",
    "of this result is ready to be formalized; all prerequisites are done": "已具备形式化条件，所有前提均已完成",
    "of this result is not ready to be formalized; the blueprint needs more work": "尚不具备形式化条件，蓝图仍需完善",
    "of this result is formalized": "已形式化",
    "of this result and all its ancestors are formalized": "及其全部前提均已形式化",
}
THEOREM_ZH = {
    "Definition": "定义", "Lemma": "引理", "Theorem": "定理",
    "Statement": "陈述", "Proposition": "命题", "Corollary": "推论",
}


class PageInfo(HTMLParser):
    def __init__(self, source: str) -> None:
        super().__init__(convert_charrefs=False)
        self.ids: set[str] = set()
        self.feed(source)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        identity = dict(attrs).get("id")
        if identity:
            self.ids.add(identity)


class LocalizedPage(HTMLParser):
    def __init__(self, source: str, article: str, language: str, filename: str, anchors: list[str]) -> None:
        super().__init__(convert_charrefs=False)
        self.article = article
        self.language = language
        self.filename = filename
        self.anchors = anchors
        self.result: list[str] = []
        self.in_script = False
        self.in_legend = False
        self.inserted_switch = False
        self.feed(source)
        self.close()

    def alternate(self, language: str) -> str:
        if language == self.language:
            return self.filename
        return f"../../{language}/{self.article}/{self.filename}"

    def navigation(self) -> str:
        companion = "entropy" if self.article == "gap" else "gap"
        title = ARTICLE_TITLE[companion][self.language]
        chinese = self.language == "zh"
        home = "两篇文稿" if chinese else "Both articles"
        pdf = "下载 PDF" if chinese else "Download PDF"
        suffix = "-zh" if chinese else ""
        label = "文稿导航" if chinese else "Article navigation"
        return (
            f'<nav class="article-navigation" aria-label="{label}">'
            f'<a href="../../index.html" data-site-home="true">{home}</a>'
            f'<a href="../{companion}/index.html" data-companion="true">{title}</a>'
            f'<a href="../../pdf/{self.article}{suffix}.pdf" data-pdf="true">{pdf}</a>'
            "</nav>"
        )

    def switch(self) -> str:
        links = []
        for language, title in (("en", "English"), ("zh", "中文")):
            attributes = ' aria-current="page"' if language == self.language else ' data-language-target="true"'
            links.append(f'<a href="{self.alternate(language)}" lang="{language}" hreflang="{language}"{attributes}>{title}</a>')
        return '<nav class="language-switch" aria-label="Language / 语言">' + "".join(links) + "</nav>"

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "html":
            attributes["lang"] = "zh-CN" if self.language == "zh" else "en"
            attrs = list(attributes.items())
            self.result.append("<html" + "".join(f' {key}="{html.escape(value or "", quote=True)}"' for key, value in attrs) + ">")
        else:
            self.result.append(self.get_starttag_text())
        if tag in ("script", "style"):
            self.in_script = True
        if tag == "dl" and "legend" in (attributes.get("class") or "").split():
            self.in_legend = True
        if tag == "header" and not self.inserted_switch:
            # Only enhance the first site-wide header, not modal headers.
            self.inserted_switch = True
            self.result.append(self.switch())
            self.result.append(self.navigation())

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.result.append(self.get_starttag_text())

    def handle_endtag(self, tag: str) -> None:
        if tag == "head":
            for language in ("en", "zh"):
                self.result.append(f'<link rel="alternate" hreflang="{language}" href="{self.alternate(language)}" />\n')
        if tag == "body":
            self.result.append('<script type="application/json" id="language-anchors">' + json.dumps(self.anchors) + '</script>\n<script src="js/reading.js"></script>\n')
        self.result.append(f"</{tag}>")
        if tag in ("script", "style"):
            self.in_script = False
        if tag == "dl":
            self.in_legend = False

    def handle_data(self, data: str) -> None:
        if self.language == "zh" and not self.in_script:
            stripped = data.strip()
            translation = UI_ZH.get(stripped)
            if self.in_legend:
                translation = LEGEND_ZH.get(stripped, translation)
            match = re.fullmatch(r"(Definition|Lemma|Theorem|Statement|Proposition|Corollary)\s+([A-Z0-9.]+)", stripped)
            if match:
                translation = THEOREM_ZH[match[1]] + " " + match[2]
            if translation is not None:
                data = data.replace(stripped, translation, 1)
        self.result.append(data)

    def handle_entityref(self, name: str) -> None:
        self.result.append(f"&{name};")

    def handle_charref(self, name: str) -> None:
        self.result.append(f"&#{name};")

    def handle_comment(self, data: str) -> None:
        self.result.append(f"<!--{data}-->")

    def handle_decl(self, decl: str) -> None:
        self.result.append(f"<!{decl}>")


def localize_article(article: str) -> int:
    english = {path.name: path for path in (WEB / "en" / article).glob("*.html")}
    chinese = {path.name: path for path in (WEB / "zh" / article).glob("*.html")}
    if english.keys() != chinese.keys():
        raise SystemExit(f"The {article} editions have different pages: {sorted(english.keys() ^ chinese.keys())}")
    if not english:
        raise SystemExit(f"Build both {article} HTML editions before localizing the interface.")
    for filename, english_path in sorted(english.items()):
        sources = {"en": english_path.read_text(), "zh": chinese[filename].read_text()}
        if any('class="language-switch"' in source for source in sources.values()):
            raise SystemExit("Language navigation is already present; rebuild with 'make web' before postprocessing.")
        common = PageInfo(sources["en"]).ids & PageInfo(sources["zh"]).ids
        # Parser-generated IDs can shift after prose edits. Preserve only explicit
        # TeX labels; other positions safely switch to the corresponding page.
        anchors = sorted(identity for identity in common if ":" in identity)
        for language, path in (("en", english_path), ("zh", chinese[filename])):
            page = LocalizedPage(sources[language], article, language, filename, anchors)
            path.write_text("".join(page.result))
    for directory in (WEB / "en" / article, WEB / "zh" / article):
        (directory / "js").mkdir(exist_ok=True)
        shutil.copy2(ROOT / "blueprint" / "src" / "reading.js", directory / "js" / "reading.js")
    return len(english)


def bilingual(english: str, chinese: str) -> str:
    return (
        f'<span data-language="en" lang="en">{html.escape(english)}</span>'
        f'<span data-language="zh" lang="zh-CN" hidden>{html.escape(chinese)}</span>'
    )


def landing_page() -> None:
    title_en = "The spectral gap and BTZ entropy"
    title_zh = "谱隙与 BTZ 熵"
    descriptions = {
        "gap": (
            "Constructing modular invariant spectra at every sufficiently large real central charge: the two prescribed gap families, the counterexample to Conjecture D, and the proof of Theorem 2.2.",
            "如何在每个充分大的实数中心荷处构造模不变谱：两类可指定的谱隙族、猜想 D 的反例，以及定理 2.2 的证明。",
        ),
        "entropy": (
            "One fixed-gap family with the BTZ entropy expansion for every fixed smooth kernel: full-state counting, the uniform construction, and the saddle analysis in Proposition 2.3.",
            "同一固定谱隙族如何对每个固定平滑核满足 BTZ 熵展开：完整态计数、一致构造，以及命题 2.3 的鞍点分析。",
        ),
    }
    cards = []
    for article, number_en, number_zh in (
        ("gap", "Theorem 2.2", "定理 2.2"),
        ("entropy", "Proposition 2.3", "命题 2.3"),
    ):
        title = ARTICLE_TITLE[article]
        cards.append(
            '<article class="article-card">'
            f'<p class="article-number">{bilingual(number_en, number_zh)}</p>'
            f'<h2>{bilingual(title["en"], title["zh"])}</h2>'
            f'<p>{bilingual(*descriptions[article])}</p>'
            '<div class="article-links">'
            f'<a class="edition-link" href="en/{article}/index.html" lang="en" hreflang="en">Read in English</a>'
            f'<a class="edition-link" href="zh/{article}/index.html" lang="zh-CN" hreflang="zh">阅读中文版</a>'
            '</div><div class="article-links pdf-links">'
            f'<a href="pdf/{article}.pdf" lang="en" hreflang="en">English PDF</a>'
            f'<a href="pdf/{article}-zh.pdf" lang="zh-CN" hreflang="zh">中文 PDF</a>'
            '</div></article>'
        )
    source_label = bilingual("Proof source", "证明源码")
    intro = bilingual(
        "Two companion articles for mathematical physicists. Start with the spectral construction, then study the smooth high-energy count of a fixed-gap family. Each article develops its proof from the physical picture to the analytic estimates.",
        "两篇面向数学物理读者的配套文稿。先理解谱的构造，再研究固定谱隙族的高能平滑态计数；每篇均从物理图景出发，逐层展开到分析估计。",
    )
    footer = bilingual(
        "Each reading edition links to its companion article, PDF, and formal proof. You can switch language within a section without losing an explicitly labeled theorem or equation.",
        "正文提供配套文稿、PDF 与形式化证明的链接。切换语言时，会保留当前带有明确标签的定理或公式位置。",
    )
    source = f'''<!DOCTYPE html>
<html lang="en" data-title-en="{title_en}" data-title-zh="{title_zh}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Two bilingual expositions of the spectral gap theorem and smoothed BTZ entropy, with complete analytic proofs and links to Lean declarations.">
<title>{title_en}</title>
<link rel="stylesheet" href="landing.css">
<script src="landing.js" defer></script>
</head>
<body class="site-home">
<div class="site-shell">
<header class="site-header">
<p class="site-kicker">{bilingual("Modular bootstrap", "模自举")}</p>
<nav class="language-switch" aria-label="Language / 语言">
<button type="button" data-site-language="en" aria-pressed="true" lang="en">English</button>
<button type="button" data-site-language="zh" aria-pressed="false" lang="zh-CN">中文</button>
</nav>
</header>
<main>
<h1 class="site-title">{bilingual(title_en, title_zh)}</h1>
<p class="site-intro">{intro}</p>
<div class="article-grid">{"".join(cards)}</div>
</main>
<footer class="site-footer"><p>{footer}</p><a href="source/find/index.html">{source_label}</a></footer>
</div>
</body>
</html>
'''
    WEB.mkdir(parents=True, exist_ok=True)
    (WEB / "index.html").write_text(source)
    for name in ("landing.css", "landing.js"):
        shutil.copy2(ROOT / "blueprint" / "src" / name, WEB / name)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--article", choices=ARTICLES, action="append", help="Localize one article; repeat to select both. Defaults to both.")
    options = parser.parse_args()
    for article in dict.fromkeys(options.article or ARTICLES):
        count = localize_article(article)
        print(f"Localized {article}: {count} page pairs with relative language links.")
    landing_page()
    print(f"Landing page: {WEB / 'index.html'}")


if __name__ == "__main__":
    main()
