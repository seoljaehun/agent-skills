"""DocFlow: read-only structural and ID checks for project/research Markdown.

Use an absolute path to this script from any working directory:
  python /absolute/skill/path/scripts/validate_documents.py --project-root DIR --check-ids docs/a.md ...

No external dependencies. Checks supported inline links and # headings outside
fenced code, not full Markdown syntax. ID checks use the documented fixed prefixes;
unreadable ID-scan files produce warnings. Does not validate scientific meaning.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlparse


HEADING_RE = re.compile(r"^#{1,6}\s+\S", re.MULTILINE)
PLACEHOLDER_RE = re.compile(r"\{\{[^{}\n]+\}\}")
LINK_RE = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)")
ID_RE = re.compile(r"(?<![A-Za-z0-9])(?:NFR|CON|DEC|EXP|MET|FR|RQ|H)-\d{3,}(?![A-Za-z0-9])")
TABLE_ID_RE = re.compile(r"^\|\s*((?:NFR|CON|DEC|EXP|MET|FR|RQ|H)-\d{3,})\s*\|")
EXPERIMENT_ID_RE = re.compile(r"^[-*]\s*(?:\*\*)?ID(?:\*\*)?\s*:\s*(EXP-\d{3,})\b", re.IGNORECASE)
DECISION_ID_RE = re.compile(r"^#{1,6}\s+(DEC-\d{3,})\b")


def visible_lines(content: str):
    """Yield (line number, text) outside fenced code blocks."""
    fence_char = None
    fence_length = 0
    for number, line in enumerate(content.splitlines(), 1):
        fence = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            token = fence.group(1)
            if fence_char is None:
                fence_char, fence_length = token[0], len(token)
            elif (
                token[0] == fence_char
                and len(token) >= fence_length
                and not fence.group(2).strip()
            ):
                fence_char, fence_length = None, 0
            continue
        if fence_char is None:
            yield number, line


def document_ids(path: Path):
    """Extract canonical ID definitions and all references, preserving locations.

    A first-column ID in a Markdown table, `- ID: EXP-001`, or an `## DEC-001`
    heading defines an ID. Other appearances are references. This deliberately
    leaves ambiguous natural-language definitions for human review.
    """
    try:
        content = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        return [], [], str(exc)

    definitions, mentions = [], []
    for number, line in visible_lines(content):
        first_cell = TABLE_ID_RE.match(line)
        experiment = EXPERIMENT_ID_RE.match(line.strip())
        decision = DECISION_ID_RE.match(line)
        declared = first_cell or experiment or decision
        if declared:
            definitions.append((declared.group(1), path, number))
        for match in ID_RE.finditer(line):
            mentions.append((match.group(0), path, number))
    return definitions, mentions, None


def check_identifiers(root: Path, requested: set[Path]):
    """Scan existing project docs; unresolved references are warnings only."""
    sources = set(requested)
    for subfolder in ("docs", "research"):
        base = root / subfolder
        if base.is_dir():
            sources.update(file.resolve() for file in base.rglob("*.md") if file.is_file())

    definitions = defaultdict(list)
    mentions = defaultdict(list)
    errors, warnings = [], []
    for path in sorted(sources):
        if not path.is_file() or not path.is_relative_to(root):
            continue
        declared, referenced, read_failure = document_ids(path)
        if read_failure is not None:
            warnings.append(
                f"WARNING {path.relative_to(root)}: cannot read for ID scan "
                f"({read_failure}); ID scan coverage is incomplete"
            )
            continue
        for ident, source, line in declared:
            definitions[ident].append((source, line))
        for ident, source, line in referenced:
            mentions[ident].append((source, line))

    for ident, locations in sorted(definitions.items()):
        if len(locations) > 1:
            detail = ", ".join(f"{path.relative_to(root)}:{line}" for path, line in locations)
            errors.append(f"ERROR duplicate ID definition {ident}: {detail}")
    for ident, locations in sorted(mentions.items()):
        if ident not in definitions:
            path, line = locations[0]
            warnings.append(
                f"WARNING {path.relative_to(root)}:{line}: unresolved ID reference {ident} "
                f"(check whether it belongs to a different document set)"
            )
    return errors, warnings


def find_problems(path: Path, root: Path) -> list[str]:
    problems: list[str] = []
    if not path.is_file():
        return [f"ERROR {path}: file does not exist"]
    if path.suffix.lower() != ".md":
        return [f"ERROR {path}: not a Markdown (.md) document"]

    try:
        content = path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as exc:
        return [f"ERROR {path}: cannot read UTF-8 Markdown ({exc})"]

    if not content.strip():
        problems.append(f"ERROR {path}: document is empty")
    visible = list(visible_lines(content))
    body = "\n".join(line for _, line in visible)
    if not HEADING_RE.search(body):
        problems.append(f"ERROR {path}: Markdown heading is missing")

    for number, line in visible:
        for match in PLACEHOLDER_RE.finditer(line):
            problems.append(f"ERROR {path}:{number}: unresolved placeholder {match.group()}")

        for match in LINK_RE.finditer(line):
            raw_target = match.group(1).strip()
            if not raw_target:
                continue  # Empty destinations have no file path to check.
            # Supported inline links: <space-containing path> or path + title.
            target = raw_target[1:].split(">", 1)[0] if raw_target.startswith("<") else raw_target.split()[0]
            if not target or target.startswith("#"):
                continue
            parsed = urlparse(target)
            if parsed.scheme or target.startswith("//") or re.match(r"^[A-Za-z]:[\\/]", target):
                continue  # External links are deliberately not fetched or validated.
            link_path = unquote(parsed.path)
            if not link_path:
                continue
            resolved = (root / link_path.lstrip("/")) if link_path.startswith("/") else (path.parent / link_path)
            if not resolved.exists():
                problems.append(f"ERROR {path}:{number}: broken relative link {target}")

    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="DocFlow: validate Markdown body structure, supported local links, and optional IDs (read-only).",
        epilog=(
            "Checks # headings and supported inline file links outside fenced code. "
            "ID prefixes: FR/NFR/CON/DEC/RQ/H/EXP/MET (3+ digits). "
            "Reference-style links, images, anchors, remote URLs, and custom IDs "
            "are not fully checked; see references/validation.md. "
            "WARNING exits 0; BLOCKED exits 1."
        ),
    )
    parser.add_argument("--project-root", type=Path, required=True, help="Root directory for project-relative paths")
    parser.add_argument("--check-ids", action="store_true", help="Check duplicates and references across docs/ and research/")
    parser.add_argument("documents", nargs="+", type=Path, help="Markdown files relative to the project root")
    args = parser.parse_args(argv)

    root = args.project_root.expanduser().resolve()
    if not root.is_dir():
        print(f"ERROR {root}: project root does not exist")
        return 1

    all_problems: list[str] = []
    selected: set[Path] = set()
    for candidate in args.documents:
        path = candidate.expanduser().resolve() if candidate.is_absolute() else (root / candidate).resolve()
        if not path.is_relative_to(root):
            all_problems.append(f"ERROR {path}: file is outside project root")
            continue
        selected.add(path)
        all_problems.extend(find_problems(path, root))

    id_warnings: list[str] = []
    if args.check_ids:
        id_errors, id_warnings = check_identifiers(root, selected)
        all_problems.extend(id_errors)

    if all_problems:
        print("\n".join(all_problems))
        if id_warnings:
            print("\n".join(id_warnings))
        print(f"BLOCKED: {len(all_problems)} structural issue(s) across {len(args.documents)} document(s)")
        return 1
    if id_warnings:
        print("\n".join(id_warnings))
        print(f"WARNING: {len(id_warnings)} ID check warning(s) need review; other checks passed")
        return 0
    print(f"PASS: structural checks passed for {len(args.documents)} document(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
