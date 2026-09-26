"""Check the four built editions and record their current artifact identities.

This complements source checks and visual/browser review; it does not run Lean.
"""

from __future__ import annotations

from datetime import datetime
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

import source_browser as source


ROOT = source.DOCUMENT


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class NumberParser(HTMLParser):
    """Read explicit theorem/equation captions and visible equation references."""

    def __init__(self) -> None:
        super().__init__()
        self.divs: list[str | None] = []
        self.capture: tuple[str, str, list[str]] | None = None
        self.numbers: dict[str, str] = {}
        self.references: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "div":
            self.divs.append(attributes.get("id"))
        classes = (attributes.get("class") or "").split()
        if tag == "span" and any(c.endswith("_thmlabel") or c == "equation_label" for c in classes):
            label = next((item for item in reversed(self.divs) if item), "")
            self.capture = ("span", label, [])
        elif tag == "a" and "eqref" in classes:
            label = unquote(urlsplit(attributes.get("href") or "").fragment)
            self.capture = ("a", label, [])

    def handle_data(self, data: str) -> None:
        if self.capture:
            self.capture[2].append(data)

    def handle_endtag(self, tag: str) -> None:
        if self.capture and tag == self.capture[0]:
            kind, label, chunks = self.capture
            value = "".join(chunks).strip()
            if kind == "a":
                self.references.append((label, value))
            elif label and not label.startswith("a000"):
                self.numbers[label] = value
            self.capture = None
        if tag == "div" and self.divs:
            self.divs.pop()


def validate_article(article: str) -> dict[str, object]:
    names, problems = source.article_references(article)
    require(not problems, "\n".join(problems))
    labels, numbers, editions = {}, {}, {}
    for language in ("en", "zh"):
        stem = article + ("-zh" if language == "zh" else "")
        auxiliary = source.SOURCE / ".aux" / stem
        log = auxiliary.with_suffix(".log").read_text()
        warnings = re.findall(r"^.*(?:Warning|Overfull|Underfull|Missing character|undefined|multiply defined).*$", log, re.M)
        require(not warnings, f"{stem}: LaTeX warning: {warnings}")
        labels[language] = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^{}]*)\}", auxiliary.with_suffix(".aux").read_text()))
        parser = NumberParser()
        pages = sorted((ROOT / "blueprint/web" / language / article).glob("sec-*.html"))
        require(bool(pages), f"{stem}: no reading pages")
        for page in pages:
            parser.feed(page.read_text())
        for label, value in [*parser.numbers.items(), *parser.references]:
            require(labels[language].get(label) == value,
                    f"{stem}: HTML {label}={value}, PDF={labels[language].get(label)}")
        numbers[language] = parser.numbers
        pdf = ROOT / "output/pdf" / f"{stem}.pdf"
        digest = sha256(pdf)
        require(sha256(ROOT / "blueprint/web/pdf" / pdf.name) == digest, f"{stem}: stale PDF download")
        info = subprocess.check_output(["pdfinfo", "-box", str(pdf)], text=True)
        page_count = re.search(r"^Pages:\s+(\d+)", info, re.M)
        require(page_count is not None, f"{stem}: PDF page count missing")
        boxes = {}
        for name in ("MediaBox", "CropBox"):
            match = re.search(rf"^{name}:\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)", info, re.M)
            require(match is not None, f"{stem}: PDF {name} missing")
            boxes[name] = [float(value) for value in match.groups()]
        left, bottom, right, top = boxes["MediaBox"]
        inset_x, inset_y = (right - left) * 0.065, (top - bottom) * 0.065
        expected_crop = [left + inset_x, bottom + inset_y, right - inset_x, top - inset_y]
        require(all(abs(actual - expected) < 0.02 for actual, expected in zip(boxes["CropBox"], expected_crop)),
                f"{stem}: PDF crop does not match the reference template: {boxes['CropBox']}")
        recorder = auxiliary.with_suffix(".fls").read_text().splitlines()
        personal = [line for line in recorder if line.startswith("INPUT /Users/") and not line.startswith(f"INPUT {ROOT}/")]
        require(not personal, f"{stem}: personal TeX input: {personal}")
        for package in ("yurie.sty", "yurie-math.sty", "yurie-phy.sty", "yurie-thm.sty", "yurie-dev.sty"):
            require(f"INPUT {ROOT / 'vendor/yurie' / package}" in recorder, f"{stem}: bundled {package} not loaded")
        editions[language] = {"pdf_pages": int(page_count[1]), "pdf_sha256": digest,
                              "pdf_first_page_crop_box": boxes["CropBox"],
                              "html_reading_pages": len(pages), "equation_references_checked": len(parser.references)}
    require(labels["en"] == labels["zh"], f"{article}: PDF label numbers differ between languages")
    require(numbers["en"] == numbers["zh"], f"{article}: HTML label numbers differ between languages")
    return {"lean_declarations": len(names),
            "mathematical_fragments": source.mathematical_fragments(source.article_texts(article)["en"]).total(),
            "pdf_label_numbers_matched": len(labels["en"]),
            "pdf_html_numbers_matched": len(numbers["en"]), "editions": editions}


def main() -> None:
    baseline = json.loads(source.BASELINE.read_text())
    report = {"date": datetime.now().astimezone().date().isoformat(),
              "source_revision": baseline["source_revision"], "source_sha256": baseline["source_sha256"],
              "articles": {article: validate_article(article) for article in source.ARTICLES}}
    declarations = json.loads((ROOT / "work/decl-map.json").read_text())
    for name, entry in declarations.items():
        page = (ROOT / "blueprint/web/source/module" / (entry["file"] + ".html")).read_text()
        require(f'id="L{entry["line"]}"' in page, f"Missing source anchor for {name}")
        require(baseline["source_revision"][:12] in page, f"Wrong source revision for {name}")
    manifest = json.loads((ROOT / "vendor/yurie/manifest.json").read_text())
    for filename, digest in manifest["sha256"].items():
        require(sha256(ROOT / "vendor/yurie" / filename) == digest, f"Vendor hash changed: {filename}")
    report.update({"source_links_checked": len(declarations), "vendor_hashes_verified": True,
                   "personal_tex_inputs_outside_document": [], "final_latex_warnings": [],
                   "visual_review": "Recorded separately in work/validation.md",
                   "browser_record": "work/browser-check.json"})
    (ROOT / "work/output-check.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
