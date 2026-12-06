#!/usr/bin/env python3
"""Render top-level Markdown Mermaid fences with an existing local Mermaid CLI."""

import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import NamedTuple, Sequence


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
MARKDOWN_SUFFIXES = {".md", ".markdown"}


class Diagram(NamedTuple):
    """A fenced Mermaid block and its opening line."""

    line: int
    source: str
    closed: bool


def extract_diagrams(markdown: str) -> list[Diagram]:
    """Extract top-level fences, ignoring examples inside other code fences."""
    diagrams: list[Diagram] = []
    fence = ""
    start = 0
    indent = 0
    is_mermaid = False
    body: list[str] = []
    for number, line in enumerate(markdown.splitlines(), 1):
        match = FENCE.match(line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                if is_mermaid:
                    diagrams.append(Diagram(start, "\n".join(body), True))
                fence = ""
            elif is_mermaid:
                leading_spaces = len(line) - len(line.lstrip(" "))
                body.append(line[min(indent, leading_spaces):])
        elif match and not (match[1][0] == "`" and "`" in match[2]):
            fence = match[1]
            indent = match.start(1)
            info = match[2].strip().split()
            is_mermaid = bool(info and info[0].lower() == "mermaid")
            start = number
            body = []
    if fence and is_mermaid:
        diagrams.append(Diagram(start, "\n".join(body), False))
    return diagrams


def collect_files(paths: Sequence[str]) -> tuple[list[Path], list[str]]:
    """Collect Markdown files recursively, deduplicating overlapping inputs."""
    files: set[Path] = set()
    errors: list[str] = []
    for raw in paths:
        path = Path(raw)
        try:
            if path.is_dir():
                files.update(p.resolve() for p in path.rglob("*") if p.is_file() and p.suffix.lower() in MARKDOWN_SUFFIXES)
            elif path.is_file() and path.suffix.lower() in MARKDOWN_SUFFIXES:
                files.add(path.resolve())
            else:
                errors.append(f"{path}: expected a Markdown file or directory")
        except OSError as exc:
            errors.append(f"{path}: {exc}")
    return sorted(files), errors


def render_diagram(source: str, executable: str, timeout: float) -> tuple[str, str]:
    """Render one trusted local source to a temporary SVG; return status and detail."""
    try:
        with tempfile.TemporaryDirectory(prefix="mermaid-check-") as directory:
            input_path = Path(directory) / "diagram.mmd"
            output_path = Path(directory) / "diagram.svg"
            input_path.write_text(source + "\n", encoding="utf-8")
            result = subprocess.run(
                [executable, "-i", str(input_path), "-o", str(output_path)],
                capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout, check=False,
            )
            if result.returncode:
                detail = (result.stderr.strip() or result.stdout.strip() or f"exit {result.returncode}")
                return "FAIL", detail[-3000:]
            if not output_path.is_file() or output_path.stat().st_size == 0:
                return "FAIL", "renderer returned success without a nonempty SVG"
            return "PASS", "local render succeeded"
    except subprocess.TimeoutExpired:
        return "FAIL", f"render timed out after {timeout:g}s"
    except OSError as exc:
        return "SKIP", f"could not execute or prepare renderer: {exc}"


def main(argv: Sequence[str] | None = None) -> int:
    """Run the scoped renderer check; return 0=success, 1=failure, 2=unavailable."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="Markdown files or directories (recursive)")
    parser.add_argument("--timeout", type=float, default=30.0, help="seconds per render (default: 30)")
    args = parser.parse_args(argv)
    if not 0 < args.timeout < float("inf"):
        parser.error("--timeout must be positive and finite")

    files, errors = collect_files(args.paths)
    executable = shutil.which("mmdc")
    counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
    for error in errors:
        print(f"ERROR {error}")
    for path in files:
        try:
            diagrams = extract_diagrams(path.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeError) as exc:
            errors.append(str(exc))
            print(f"ERROR {path}: {exc}")
            continue
        for diagram in diagrams:
            if not diagram.closed:
                status, detail = "FAIL", "unclosed Mermaid fence"
            elif not diagram.source.strip():
                status, detail = "FAIL", "empty Mermaid block"
            elif executable is None:
                status, detail = "SKIP", "mmdc not found; rendering was not performed"
            else:
                status, detail = render_diagram(diagram.source, executable, args.timeout)
            counts[status] += 1
            print(f"{status} {path}:{diagram.line}: {detail}")

    total = sum(counts.values())
    print(f"{len(files)} Markdown files; {total} top-level Mermaid blocks; "
          f"{counts['PASS']} rendered, {counts['FAIL']} failed, {counts['SKIP']} skipped; {len(errors)} input errors")
    if not total and not errors:
        print("No top-level Mermaid blocks found; nothing rendered.")
    print("Scope: top-level fences only; visual inspection and destination compatibility are separate checks.")
    if errors or counts["FAIL"]:
        return 1
    return 2 if counts["SKIP"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
