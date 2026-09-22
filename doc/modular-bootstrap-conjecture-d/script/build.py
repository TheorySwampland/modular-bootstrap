"""Build the document without rebuilding or modifying its Lean baseline."""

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


def run(command: list[str], cwd: Path = ROOT, env: dict[str, str] | None = None) -> None:
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=cwd, env=env, check=True)


def pdf(language: str) -> None:
    auxiliary = SOURCE / ".aux"
    auxiliary.mkdir(exist_ok=True)
    environment = os.environ.copy()
    # Prefer the reviewed package snapshot; an empty path component retains
    # the TeX distribution's default search path for standard dependencies.
    environment["TEXINPUTS"] = os.pathsep.join(
        [str(ROOT / "vendor" / "yurie"), environment.get("TEXINPUTS", ""), ""]
    )
    chinese = language == "zh"
    stem = "print-zh" if chinese else "print"
    engine = "xelatex" if chinese else "pdflatex"
    if shutil.which(engine) is None:
        raise SystemExit(f"The {language} PDF build requires {engine} from a TeX installation.")
    run(
        [
            "latexmk",
            "-xelatex" if chinese else "-pdf",
            f"-{engine}={engine} -synctex=1 -interaction=nonstopmode -halt-on-error %O %S",
            "-output-directory=.aux",
            f"{stem}.tex",
        ],
        SOURCE,
        env=environment,
    )
    output = ROOT / "output" / "pdf"
    output.mkdir(parents=True, exist_ok=True)
    target = "conjecture-d-zh" if chinese else "conjecture-d"
    shutil.copy2(auxiliary / f"{stem}.pdf", output / f"{target}.pdf")
    shutil.copy2(auxiliary / f"{stem}.synctex.gz", output / f"{target}.synctex.gz")
    print(f"PDF: {output / f'{target}.pdf'}")


def web() -> None:
    if shutil.which("kpsewhich") is None:
        raise SystemExit("The web build requires kpsewhich from a TeX installation to resolve nested TeX inputs.")
    # The leanblueprint CLI assumes a Lake project at the Git repository root.
    # This standalone document uses its plasTeX plugin directly instead.
    run(["plastex", "-c", "plastex.cfg", "web.tex"], SOURCE)
    run(["plastex", "-c", "plastex-zh.cfg", "web-zh.tex"], SOURCE)
    run([sys.executable, str(ROOT / "script" / "localize_web.py")])
    source_browser = ROOT / "script" / "source_browser.py"
    if not source_browser.exists():
        raise SystemExit("The HTML was built, but script/source_browser.py is required for working Lean source links.")
    run([sys.executable, str(source_browser)])
    print(f"HTML: {WEB / 'index.html'}")


def checkdecls() -> None:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--lean-project", type=Path, required=True)
    options = parser.parse_args(sys.argv[2:])
    project = options.lean_project.resolve()
    executable = project / ".lake" / "build" / "bin" / "checkdecls"
    if not executable.is_file():
        raise SystemExit(f"Optional checkdecls requires an already built executable: {executable}")
    # This optional command only invokes an already available checkdecls executable.
    # It does not install Lake dependencies or initiate a project build.
    run(
        ["lake", "env", str(executable), str(ROOT / "blueprint" / "lean_decls")],
        project,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=("pdf", "pdf-en", "pdf-zh", "web", "all", "serve", "checkdecls"))
    options, remainder = parser.parse_known_args()
    if options.target == "checkdecls":
        checkdecls()
        return
    if remainder:
        parser.error(f"unrecognized arguments: {' '.join(remainder)}")
    if options.target in ("pdf", "pdf-en", "pdf-zh", "web", "all"):
        run([sys.executable, str(ROOT / "script" / "source_browser.py"), "--check-only"])
    if options.target in ("pdf", "pdf-en", "all"):
        pdf("en")
    if options.target in ("pdf", "pdf-zh", "all"):
        pdf("zh")
    if options.target in ("web", "all"):
        web()
    if options.target == "serve":
        if not (WEB / "index.html").exists():
            parser.error("Build the HTML with 'make web' first.")
        run([sys.executable, "-m", "http.server", "8000", "--bind", "127.0.0.1", "--directory", str(WEB)])


if __name__ == "__main__":
    main()
