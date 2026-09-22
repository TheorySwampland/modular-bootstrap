"""Build the two bilingual articles from one accepted Lean source snapshot."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "blueprint" / "src"
WEB = ROOT / "blueprint" / "web"
PDF = ROOT / "output" / "pdf"
ARTICLES = ("gap", "entropy")
LANGUAGES = ("en", "zh")


def run(command: list[str], cwd: Path = ROOT, env: dict[str, str] | None = None) -> None:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=cwd, env=env, check=True)


def stem(article: str, language: str) -> str:
    return article + ("-zh" if language == "zh" else "")


def discard_generated(path: Path) -> None:
    """Remove a generated directory before rebuilding so removed pages stay gone."""
    if not path.exists():
        return
    if path != WEB and WEB not in path.parents:
        raise ValueError(f"Refusing to remove a directory outside the generated website: {path}")
    if shutil.which("trash"):
        run(["trash", str(path)])
    else:
        shutil.rmtree(path)


def pdf(article: str, language: str) -> None:
    auxiliary = SOURCE / ".aux"
    auxiliary.mkdir(exist_ok=True)
    environment = os.environ.copy()
    environment["TEXINPUTS"] = os.pathsep.join(
        [str(ROOT / "vendor" / "yurie"), environment.get("TEXINPUTS", ""), ""]
    )
    chinese = language == "zh"
    name = stem(article, language)
    engine = "xelatex" if chinese else "pdflatex"
    if shutil.which(engine) is None:
        raise SystemExit(f"The {language} PDF build requires {engine} from a TeX installation.")
    run(
        [
            "latexmk",
            "-xelatex" if chinese else "-pdf",
            f"-{engine}={engine} -synctex=1 -interaction=nonstopmode -halt-on-error %O %S",
            "-output-directory=.aux",
            f"{name}.tex",
        ],
        SOURCE,
        env=environment,
    )
    PDF.mkdir(parents=True, exist_ok=True)
    for extension in ("pdf", "synctex.gz"):
        shutil.copy2(auxiliary / f"{name}.{extension}", PDF / f"{name}.{extension}")
    print(f"PDF: {PDF / f'{name}.pdf'}")


def web(articles: tuple[str, ...]) -> None:
    if shutil.which("kpsewhich") is None:
        raise SystemExit("The web build requires kpsewhich from a TeX installation.")
    # Every website exposes all four downloads, including a partial article build.
    missing = [PDF / f"{stem(article, language)}.pdf" for article in ARTICLES for language in LANGUAGES
               if not (PDF / f"{stem(article, language)}.pdf").is_file()]
    if missing:
        raise SystemExit("Build all four PDFs with 'make pdf' before 'make web'. Missing: "
                         + ", ".join(path.name for path in missing))
    if articles != ARTICLES:
        missing_editions = [f"{language}/{article}" for article in ARTICLES if article not in articles
                            for language in LANGUAGES if not (WEB / language / article / "index.html").is_file()]
        if missing_editions:
            raise SystemExit("Build the complete website with 'make web' before updating one article. Missing: "
                             + ", ".join(missing_editions))
    if articles == ARTICLES:
        discard_generated(WEB)
    else:
        for article in articles:
            for language in LANGUAGES:
                discard_generated(WEB / language / article)
    # plasTeX automatically imports every other .paux in its working directory.
    # Keep editions independent: archive generated cross-reference data outside
    # that directory before and after each parse.
    auxiliary = SOURCE / ".aux"
    auxiliary.mkdir(exist_ok=True)
    def archive_paux() -> None:
        for path in SOURCE.glob("*.paux"):
            path.replace(auxiliary / path.name)
    archive_paux()
    # leanblueprint's CLI assumes Lake at the Git root; use its plasTeX plugin.
    for article in articles:
        for language in LANGUAGES:
            name = stem(article, language)
            try:
                run(["plastex", "-c", f"{name}.cfg", f"{name}-web.tex"], SOURCE)
            finally:
                archive_paux()
    command = [sys.executable, str(ROOT / "script" / "localize_web.py")]
    if len(articles) == 1:
        command.extend(["--article", articles[0]])
    run(command)
    run([sys.executable, str(ROOT / "script" / "source_browser.py")])
    downloads = WEB / "pdf"
    downloads.mkdir(parents=True, exist_ok=True)
    for article in ARTICLES:
        for language in LANGUAGES:
            name = stem(article, language)
            shutil.copy2(PDF / f"{name}.pdf", downloads / f"{name}.pdf")
    print(f"HTML: {WEB / 'index.html'}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=("pdf", "web", "all", "source-check", "serve"))
    parser.add_argument("--article", choices=ARTICLES, help="Build one article (default: both)")
    parser.add_argument("--language", choices=LANGUAGES, help="Build one PDF language (default: both)")
    parser.add_argument("--port", type=int, default=8000, help="Local server port (serve only)")
    options = parser.parse_args()
    if options.language and options.target != "pdf":
        parser.error("--language applies only to PDF builds; the website requires both translations")
    if options.article and options.target in ("source-check", "serve"):
        parser.error("--article applies only to all, pdf, and web")
    articles = (options.article,) if options.article else ARTICLES
    languages = (options.language,) if options.language else LANGUAGES
    if options.target in ("pdf", "web", "all", "source-check"):
        command = [sys.executable, str(ROOT / "script" / "source_browser.py"), "--check-only"]
        if options.target == "pdf" and options.article:
            command.extend(["--article", options.article])
        run(command)
    if options.target in ("pdf", "all"):
        for article in articles:
            for language in languages:
                pdf(article, language)
    if options.target in ("web", "all"):
        web(articles)
    if options.target == "serve":
        if not (WEB / "index.html").is_file():
            parser.error("Build the website with 'make all' first.")
        run([sys.executable, "-m", "http.server", str(options.port), "--bind", "127.0.0.1", "--directory", str(WEB)])


if __name__ == "__main__":
    main()
