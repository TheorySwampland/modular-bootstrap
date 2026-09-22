#!/usr/bin/env python3
"""Check blueprint references and build a local browser of their Lean source.

This checks source names and file identity, not Lean elaboration or equivalence
between the informal statements and their formal counterparts.
"""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import html
import io
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tarfile


DOCUMENT = Path(__file__).resolve().parents[1]
REPOSITORY = DOCUMENT.parents[1]
DEFAULT_PROJECT = "research/modular-bootstrap-conjecture-d-lean-3/output"
SOURCE = DOCUMENT / "blueprint/src"
WEB = DOCUMENT / "blueprint/web/source"
BASELINE = DOCUMENT / "baseline.json"
ARTICLES = ("gap", "entropy")


def git(*arguments: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(REPOSITORY), *arguments], text=True
    ).strip()


@dataclass(frozen=True)
class SourceSnapshot:
    project: str
    revision: str
    tree: str
    files: dict[str, bytes]


def read_source(project: str, revision: str) -> SourceSnapshot:
    """Read one committed source tree in memory, without using the worktree."""
    path = PurePosixPath(project)
    if path.is_absolute() or ".." in path.parts or path.as_posix() in {"", "."}:
        raise RuntimeError("The baseline project must be a path relative to the repository")
    project = path.as_posix()
    commit = git("rev-parse", "--verify", "--end-of-options", f"{revision}^{{commit}}")
    tree = git("rev-parse", f"{commit}:{project}")
    archive = subprocess.check_output(
        ["git", "-C", str(REPOSITORY), "archive", "--format=tar", f"{commit}:{project}"]
    )
    files = {}
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as members:
        for member in members:
            relative = PurePosixPath(member.name)
            if not member.isfile() or ".lake" in relative.parts:
                continue
            if relative.suffix not in {".lean", ".json", ".toml"} and relative.name != "lean-toolchain":
                continue
            source = members.extractfile(member)
            if source is None:
                raise RuntimeError(f"Cannot read committed source: {relative}")
            files[relative.as_posix()] = source.read()
    if "lean-toolchain" not in files:
        raise RuntimeError(f"No lean-toolchain in {commit}:{project}")
    return SourceSnapshot(project, commit, tree, files)


def source_digest(snapshot: SourceSnapshot) -> str:
    """Hash the accepted project's source/configuration, including vendored Lean."""
    digest = hashlib.sha256()
    # Match the original Path-based ordering, including a directory's contents
    # before a sibling file whose stem is that directory's name.
    for relative in sorted(snapshot.files, key=PurePosixPath):
        digest.update(relative.encode())
        digest.update(b"\0")
        digest.update(snapshot.files[relative])
        digest.update(b"\0")
    return digest.hexdigest()


def record_baseline(project: str, revision: str, replace: bool = False) -> None:
    if BASELINE.exists() and not replace:
        raise RuntimeError("baseline.json already exists; use --refresh-baseline only after reviewing source changes")
    snapshot = read_source(project, revision)
    if replace:
        names, problems = references()
        index = declaration_index(snapshot)
        for name in names:
            if name not in index or index[name].get("ambiguous"):
                problems.append(f"Lean declaration missing or ambiguous: {name}")
        if problems:
            raise RuntimeError("Cannot refresh the baseline:\n" + "\n".join(problems))
    baseline = {
        "project": snapshot.project,
        "source_mode": "git-commit",
        "source_revision": snapshot.revision,
        "repository_commit": git("rev-parse", "HEAD"),
        "project_tree": snapshot.tree,
        "last_project_commit": git("log", "-1", "--format=%H", snapshot.revision, "--", snapshot.project),
        "lean_toolchain": snapshot.files["lean-toolchain"].decode().strip(),
        "source_sha256": source_digest(snapshot),
        "scope": "Committed source and configuration of the accepted Lean output; proof validation is recorded by that research unit. Subsequent worktree changes are excluded.",
    }
    BASELINE.write_text(json.dumps(baseline, indent=2) + "\n")
    print(f"Recorded baseline {snapshot.revision[:12]} ({snapshot.project})")


def mask_comments(text: str) -> str:
    """Preserve line positions while masking Lean's nested block/line comments."""
    out: list[str] = []
    position = 0
    depth = 0
    string = False
    while position < len(text):
        pair = text[position : position + 2]
        char = text[position]
        if depth:
            if pair == "/-":
                depth += 1
                out.extend("  ")
                position += 2
            elif pair == "-/":
                depth -= 1
                out.extend("  ")
                position += 2
            else:
                out.append("\n" if char == "\n" else " ")
                position += 1
        elif string:
            out.append("\n" if char == "\n" else " ")
            if char == "\\" and position + 1 < len(text):
                out.append(" ")
                position += 2
            else:
                if char == '"':
                    string = False
                position += 1
        elif pair == "/-":
            depth = 1
            out.extend("  ")
            position += 2
        elif pair == "--":
            end = text.find("\n", position)
            end = len(text) if end < 0 else end
            out.extend(" " * (end - position))
            position = end
        elif char == '"':
            string = True
            out.append(" ")
            position += 1
        else:
            out.append(char)
            position += 1
    return "".join(out)


def declaration_index(snapshot: SourceSnapshot) -> dict[str, dict[str, object]]:
    index: dict[str, dict[str, object]] = {}
    command = re.compile(
        r"^\s*(?:(?:noncomputable|private|protected|public|unsafe|partial)\s+)*"
        r"(namespace|section|end|theorem|lemma|def|abbrev|structure|class|opaque|axiom|inductive)"
        r"(?:[ \t]+([^\s(:=]+))?"
    )
    for relative, content in sorted(snapshot.files.items()):
        if not relative.startswith(("ConjectureD/", "BTZEntropy/")) or not relative.endswith(".lean"):
            continue
        stack: list[tuple[str, str]] = []
        for number, line in enumerate(mask_comments(content.decode()).splitlines(), 1):
            line = re.sub(r"^\s*(?:@\[[^\]]*\]\s*)+", "", line)
            match = command.match(line)
            if not match:
                continue
            kind, name = match.groups()
            if kind in {"namespace", "section"}:
                stack.append((kind, name or ""))
                continue
            if kind == "end":
                if stack:
                    stack.pop()
                continue
            if not name:
                continue
            name = name.split(".{", 1)[0]
            namespace = ".".join(value for key, value in stack if key == "namespace")
            full = name.removeprefix("_root_.") if name.startswith("_root_.") else ".".join(filter(None, [namespace, name]))
            entry = {"file": relative, "line": number, "kind": kind}
            if full in index and index[full] != entry:
                # Private helpers can legitimately repeat across modules; only
                # public declarations actually requested by the blueprint matter.
                index[full]["ambiguous"] = True
            else:
                index[full] = entry
    return index


def tex_document(path: Path, seen: set[Path] | None = None) -> str:
    seen = set() if seen is None else seen
    path = path.resolve()
    if path in seen:
        raise RuntimeError(f"Repeated or cyclic TeX input: {path}")
    seen.add(path)
    text = path.read_text()
    text = re.sub(r"(?<!\\)%[^\n]*", "", text)
    def expand(match: re.Match[str]) -> str:
        target = SOURCE / match.group(1)
        if target.suffix != ".tex":
            target = target.with_suffix(".tex")
        return tex_document(target, seen)
    return re.sub(r"\\input\{([^}]+)\}", expand, text)


def document_references(text: str) -> tuple[list[str], list[str]]:
    names = sorted({
        name.strip()
        for group in re.findall(r"\\lean\{([^}]+)\}", text)
        for name in group.split(",") if name.strip()
    })
    labels = re.findall(r"\\label\{([^}]+)\}", text)
    problems = []
    for label in sorted(set(labels)):
        if labels.count(label) > 1:
            problems.append(f"Duplicate label: {label}")
    for group in re.findall(r"\\(?:eqref|ref|uses|proves)\{([^}]+)\}", text):
        for label in group.split(","):
            if label.strip() not in labels:
                problems.append(f"Undefined reference: {label.strip()}")
    return names, sorted(set(problems))


def mathematical_fragments(text: str) -> Counter[str]:
    """Compare notation while allowing translated prose inside math text nodes."""
    fragments = re.findall(r"(?<!\\)\$([^$]+)(?<!\\)\$", text)
    fragments.extend(re.findall(r"\\\[(.*?)\\\]", text, re.DOTALL))
    fragments.extend(re.findall(r"\\\((.*?)\\\)", text, re.DOTALL))
    display = re.compile(
        r"\\begin\{(equation\*?|align\*?|gather\*?|multline\*?|displaymath)\}"
        r"(.*?)\\end\{\1\}", re.DOTALL
    )
    fragments.extend(body for _, body in display.findall(text))
    normalized = []
    for fragment in fragments:
        fragment = re.sub(r"\\text\{[^{}]*\}", "", fragment)
        fragment = re.sub(r"\\label\{[^{}]*\}", "", fragment)
        fragment = re.sub(r"[.,;，。；]\s*$", "", fragment.strip())
        normalized.append(re.sub(r"\s+", "", fragment))
    return Counter(normalized)


def article_texts(article: str) -> dict[str, str]:
    return {
        language: tex_document(SOURCE / article / prefix / "content.tex")
        + "\n" + tex_document(SOURCE / article / prefix / "abstract.tex")
        for language, prefix in (("en", ""), ("zh", "zh"))
    }


def article_references(article: str) -> tuple[list[str], list[str]]:
    texts = article_texts(article)
    problems = []
    names = set()
    for language, text in texts.items():
        selected, issues = document_references(text)
        names.update(selected)
        problems.extend(f"{article}/{language}: {issue}" for issue in issues)
    # Each article has its own labels and mathematical narrative; compare its
    # translations, never the independent articles against one another.
    for command in ("label", "lean", "uses", "proves", "ref", "eqref", "begin", "end"):
        pattern = rf"\\{command}\{{([^}}]+)\}}"
        entries = {language: Counter(re.findall(pattern, text)) for language, text in texts.items()}
        if entries["en"] != entries["zh"]:
            missing = list((entries["en"] - entries["zh"]).elements())
            extra = list((entries["zh"] - entries["en"]).elements())
            problems.append(f"{article}: Translation mismatch in {command}: missing={missing}, extra={extra}")
    mathematics = {language: mathematical_fragments(text) for language, text in texts.items()}
    if mathematics["en"] != mathematics["zh"]:
        missing = list((mathematics["en"] - mathematics["zh"]).elements())
        extra = list((mathematics["zh"] - mathematics["en"]).elements())
        problems.append(f"{article}: Translation mismatch in mathematics: missing={missing}, extra={extra}")
    return sorted(names), sorted(set(problems))


def references() -> tuple[list[str], list[str]]:
    names: set[str] = set()
    problems = []
    for article in ARTICLES:
        selected, issues = article_references(article)
        names.update(selected)
        problems.extend(issues)
    return sorted(names), sorted(set(problems))


STYLE = """
body{max-width:76rem;margin:2rem auto;padding:0 1.5rem;font:16px/1.55 system-ui;color:#263238;background:#fafafa}
a{color:#175b91}code,pre{font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
pre{font-size:13px;overflow-x:auto;background:white;border:1px solid #ddd;padding:1rem}
.line{display:block;min-height:1.55em}.line:target{background:#fff3b8}.number{display:inline-block;color:#888;min-width:4em;text-align:right;margin-right:1.5em;text-decoration:none;user-select:none}
.meta{font-size:.9rem;color:#53636c}li{margin:.3rem 0}
"""


def page(title: str, body: str) -> str:
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)}</title><style>{STYLE}</style></head><body>{body}</body></html>'


def build_browser(selected: dict[str, dict[str, object]], baseline: dict[str, object], snapshot: SourceSnapshot) -> None:
    WEB.mkdir(parents=True, exist_ok=True)
    modules = {str(entry["file"]) for entry in selected.values()}
    expected = {WEB / "module" / (relative + ".html") for relative in modules}
    for old in (WEB / "module").rglob("*.html"):
        if old not in expected:
            old.unlink()
    for relative in sorted(modules):
        target = WEB / "module" / (relative + ".html")
        target.parent.mkdir(parents=True, exist_ok=True)
        depth = len(Path(relative).parts)
        back = "../" * depth + "find/"
        site = "../" * (depth + 1)
        article_links = " · ".join(
            f'<a href="{site}{language}/{article}/index.html" lang="{language}">{title}</a>'
            for language, article, title in (("en", "gap", "Gap families"), ("zh", "gap", "谱隙族"),
                                             ("en", "entropy", "Smooth BTZ entropy"), ("zh", "entropy", "平滑 BTZ 熵"))
        )
        code = "".join(
            f'<span class="line" id="L{i}"><a class="number" href="#L{i}">{i}</a>{html.escape(line)}</span>'
            for i, line in enumerate(snapshot.files[relative].decode().splitlines(), 1)
        )
        target.write_text(page(relative,
            f'<nav aria-label="Article"><a href="{back}">Declaration index</a> · {article_links}</nav><h1>{html.escape(relative)}</h1>'
            f'<p class="meta">Lean {html.escape(str(baseline["lean_toolchain"]))}; source commit {snapshot.revision[:12]}; source snapshot {str(baseline["source_sha256"])[:16]}.</p>'
            f'<pre>{code}</pre>'))
    article_names = {article: set(article_references(article)[0]) for article in ARTICLES}
    selected = {name: {**entry, "articles": [article for article in ARTICLES if name in article_names[article]]}
                for name, entry in selected.items()}
    data = {}
    for name, entry in selected.items():
        data[name] = {**entry, "url": f'../module/{entry["file"]}.html#L{entry["line"]}'}
    (WEB / "decl-data.json").write_text(json.dumps(data, indent=2) + "\n")
    find = WEB / "find"
    find.mkdir(exist_ok=True)
    links = "".join(f'<li><a href="{html.escape(str(entry["url"]))}">{html.escape(name)}</a></li>' for name, entry in data.items())
    # Embedded data makes both fragment navigation and the index work offline,
    # without a fetch blocked by a browser's file:// security policy.
    embedded = json.dumps(data).replace("<", "\\u003c")
    script = rf"""<script>
const declarationData={embedded};
function locate(){{
  const fragment=decodeURIComponent(location.hash.replace(/^#doc\//,''));
  if(fragment && declarationData[fragment]) location.replace(declarationData[fragment].url);
  else if(fragment) document.getElementById('status').textContent='Declaration not found: '+fragment;
}}
addEventListener('hashchange',locate);locate();
</script>"""
    (find / "index.html").write_text(page("Lean declaration index",
        '<nav aria-label="Article"><a href="../../index.html">Reading guide / 阅读入口</a> · '
        '<a href="../../en/gap/index.html" lang="en">Gap families</a> · '
        '<a href="../../zh/gap/index.html" lang="zh-CN">谱隙族</a> · '
        '<a href="../../en/entropy/index.html" lang="en">Smooth BTZ entropy</a> · '
        '<a href="../../zh/entropy/index.html" lang="zh-CN">平滑 BTZ 熵</a></nav>'
        '<h1>Formal source</h1><p id="status">These links locate the declarations referenced in the exposition. They display the accepted source snapshot; this browser does not run Lean.</p>'
        f'<ul>{links}</ul>{script}'))
    (DOCUMENT / "work/decl-map.json").write_text(json.dumps(selected, indent=2) + "\n")
    (DOCUMENT / "blueprint/lean_decls").write_text("\n".join(sorted(selected)) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--check-only", action="store_true")
    actions.add_argument("--record-baseline", action="store_true")
    actions.add_argument("--refresh-baseline", action="store_true",
                         help="Replace the baseline after reviewing accepted source changes and both translations")
    parser.add_argument("--source-revision", metavar="COMMIT",
                        help="Accepted commit to pin when recording or refreshing a baseline (default: HEAD)")
    parser.add_argument("--project", metavar="REPOSITORY_PATH",
                        help=f"Lean project to pin when recording or refreshing a baseline (default: {DEFAULT_PROJECT})")
    parser.add_argument("--article", choices=ARTICLES,
                        help="Check one article with --check-only (default: both)")
    args = parser.parse_args()
    if args.article and not args.check_only:
        parser.error("--article requires --check-only; baseline and source-browser updates cover both articles")
    if args.record_baseline or args.refresh_baseline:
        record_baseline(args.project or DEFAULT_PROJECT, args.source_revision or "HEAD", replace=args.refresh_baseline)
        return 0
    if args.source_revision or args.project:
        parser.error("--source-revision and --project require --record-baseline or --refresh-baseline")
    baseline = json.loads(BASELINE.read_text())
    snapshot = read_source(baseline["project"], baseline["source_revision"])
    if snapshot.tree != baseline["project_tree"] or source_digest(snapshot) != baseline["source_sha256"]:
        raise RuntimeError("The committed Lean source does not match baseline.json. Review the recorded revision, project tree, and digest before refreshing the baseline.")
    names, problems = article_references(args.article) if args.article else references()
    index = declaration_index(snapshot)
    selected = {}
    for name in names:
        if name not in index:
            problems.append(f"Lean declaration not located: {name}")
        elif index[name].get("ambiguous"):
            problems.append(f"Lean declaration has ambiguous source locations: {name}")
        else:
            selected[name] = index[name]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    if not args.check_only:
        build_browser(selected, baseline, snapshot)
    scope = args.article or "both articles"
    print(f"Checked {len(names)} Lean declarations, {scope}: bilingual TeX references and mathematics, and source commit {snapshot.revision[:12]} (worktree changes excluded).")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
