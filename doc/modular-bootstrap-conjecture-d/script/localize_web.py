"""Add paired-language navigation and localize plasTeX's English interface.

Only generated interface strings are translated here. Mathematical prose lives
in the reviewed TeX sources. HTMLParser preserves script, math and source links.
All URLs are relative so the complete web directory can be hosted at any path.
"""

from __future__ import annotations

import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil


ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "blueprint" / "web"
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
    def __init__(self, source: str, language: str, filename: str, anchors: list[str]) -> None:
        super().__init__(convert_charrefs=False)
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
        return ("zh/" if self.language == "en" else "../") + self.filename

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
            # Insert last in the first, site-wide header, not in modal headers.
            self.inserted_switch = True
            self.result.append(self.switch())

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


def main() -> None:
    english = {path.name: path for path in WEB.glob("*.html")}
    chinese = {path.name: path for path in (WEB / "zh").glob("*.html")}
    if english.keys() != chinese.keys():
        raise SystemExit(f"The language editions have different pages: {sorted(english.keys() ^ chinese.keys())}")
    if not english:
        raise SystemExit("Build both HTML editions before localizing the interface.")
    for filename, english_path in sorted(english.items()):
        sources = {"en": english_path.read_text(), "zh": chinese[filename].read_text()}
        if any('class="language-switch"' in source for source in sources.values()):
            raise SystemExit("Language navigation is already present; rebuild with 'make web' before postprocessing.")
        common = PageInfo(sources["en"]).ids & PageInfo(sources["zh"]).ids
        # Parser-generated IDs can shift after prose edits. Preserve only explicit
        # TeX labels; other positions safely switch to the corresponding page.
        anchors = sorted(identity for identity in common if ":" in identity)
        for language, path in (("en", english_path), ("zh", chinese[filename])):
            page = LocalizedPage(sources[language], language, filename, anchors)
            path.write_text("".join(page.result))
    for directory in (WEB, WEB / "zh"):
        shutil.copy2(ROOT / "blueprint" / "src" / "reading.js", directory / "js" / "reading.js")
    print(f"Localized {len(english)} page pairs with relative language links.")


if __name__ == "__main__":
    main()
