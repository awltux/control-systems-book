#!/usr/bin/env python3
"""Build the pilot book: compile Markdown, render HTML and PDF, then validate."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "book" / "book.json"


def run(command: list[str]) -> None:
    print("+", " ".join(command))
    subprocess.run(command, cwd=ROOT, check=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Build the pilot edition as HTML and PDF"
    )
    parser.add_argument(
        "--browser",
        help="Path to Chrome, Edge, or Chromium for PDF generation",
    )
    args = parser.parse_args(argv)

    if not MANIFEST.is_file():
        print(f"error: manifest not found: {MANIFEST}", file=sys.stderr)
        return 1
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    output = str(manifest.get("output") or "book")
    title = str(manifest.get("title") or "Book")
    subtitle = str(manifest.get("subtitle") or "")
    trim = str(manifest.get("trim") or "A4")
    if shutil.which("node") is None:
        print("error: Node.js is required to prepare static math rendering.", file=sys.stderr)
        return 1

    document_title = f"{title} ({subtitle})" if subtitle else title
    raw_pdf = ROOT / f"{output}.raw.pdf"
    final_pdf = ROOT / f"{output}.pdf"
    math_md = ROOT / f"{output}.math.md"
    math_map = ROOT / f"{output}.math.json"

    run([sys.executable, "tools/compile_book.py"])
    run(
        [
            "node",
            "tools/prepare_math.mjs",
            "--input",
            f"{output}.md",
            "--output",
            str(math_md),
            "--map",
            str(math_map),
        ]
    )

    build_command = [
        sys.executable,
        "tools/build_book.py",
        "--input",
        str(math_md),
        "--html",
        f"{output}.html",
        "--pdf",
        str(raw_pdf),
        "--title",
        document_title,
        "--css",
        "book/book.css",
        "--math-map",
        str(math_map),
        "--trim",
        trim,
        "--verbose",
    ]
    if args.browser:
        build_command.extend(["--browser", args.browser])
    run(build_command)

    run(
        [
            sys.executable,
            "tools/finish_pdf.py",
            "--input",
            str(raw_pdf),
            "--output",
            str(final_pdf),
            "--manifest",
            str(MANIFEST),
        ]
    )
    raw_pdf.unlink(missing_ok=True)

    run(
        [
            sys.executable,
            "tools/validate_book.py",
            "--manifest",
            str(MANIFEST),
            "--html",
            f"{output}.html",
            "--pdf",
            str(final_pdf),
        ]
    )
    math_md.unlink(missing_ok=True)
    math_map.unlink(missing_ok=True)
    print("Build complete.")
    print(f"  HTML: {ROOT / (output + '.html')}")
    print(f"  PDF:  {ROOT / (output + '.pdf')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
