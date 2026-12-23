#!/usr/bin/env python3
"""Validate the pilot HTML and PDF outputs against the manifest."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

try:
    import pymupdf
except ImportError:  # pragma: no cover - friendly CLI error
    print(
        "error: pymupdf is required.\n"
        "Install it with:  python -m pip install pymupdf",
        file=sys.stderr,
    )
    raise SystemExit(2)

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "book" / "book.json"


def trim_dimensions(trim: str) -> tuple[float, float]:
    """Return expected page dimensions in PDF points for a manifest trim."""
    value = trim.strip().lower().replace("×", "x").replace(" ", "")
    aliases = {
        "a3": (297 / 25.4 * 72, 420 / 25.4 * 72),
        "a4": (210 / 25.4 * 72, 297 / 25.4 * 72),
        "a5": (148 / 25.4 * 72, 210 / 25.4 * 72),
        "letter": (8.5 * 72, 11 * 72),
        "legal": (8.5 * 72, 14 * 72),
        "tabloid": (11 * 72, 17 * 72),
    }
    if value in aliases:
        return aliases[value]
    match = re.fullmatch(r"(\d+(?:\.\d+)?)x(\d+(?:\.\d+)?)", value)
    if match:
        return (float(match.group(1)) * 72, float(match.group(2)) * 72)
    raise ValueError(f"unsupported trim value: {trim!r}")


def slugify(text: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[-\s]+", "-", text).strip("-")
    return text or "section"


def manifest_headings(manifest: dict) -> list[str]:
    headings: list[str] = []
    preface = manifest.get("preface")
    if preface:
        headings.append(str(preface.get("heading", "")))
    for part in manifest.get("parts", []):
        for chapter in part.get("chapters", []):
            headings.append(str(chapter.get("heading", "")))
    for appendix in manifest.get("appendices", []):
        headings.append(str(appendix.get("heading", "")))
    return [heading for heading in headings if heading]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the pilot book build")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--html", type=Path, default=ROOT / "book.html")
    parser.add_argument("--pdf", type=Path, default=ROOT / "book.pdf")
    args = parser.parse_args(argv)

    manifest_path = args.manifest.expanduser().resolve()
    if not manifest_path.is_file():
        print(f"FAIL\n- manifest missing: {manifest_path}")
        return 1
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    project_root = manifest_path.parent.parent
    output = str(manifest.get("output") or "book")
    md_path = project_root / f"{output}.md"
    html_path = args.html.expanduser().resolve()
    pdf_path = args.pdf.expanduser().resolve()

    problems: list[str] = []
    headings = manifest_headings(manifest)

    for label, path in (("compiled Markdown", md_path), ("HTML", html_path), ("PDF", pdf_path)):
        if not path.is_file():
            problems.append(f"{label} missing: {path}")
        elif path.stat().st_size <= 512:
            problems.append(f"{label} is too small: {path}")

    if md_path.is_file():
        text = md_path.read_text(encoding="utf-8")
        for heading in headings:
            if f"# {heading}" not in text and f"## {heading}" not in text:
                problems.append(f"compiled Markdown missing heading: {heading}")
        if "](answers.md)" in text:
            problems.append("compiled Markdown still contains an unresolved answers.md link")
        if "../../../control-systems-lab" in text:
            problems.append("compiled Markdown still contains a source-relative experiment link")
        if "$$" in text and not html_path.is_file():
            problems.append("compiled Markdown contains math but no rendered HTML exists")

    if html_path.is_file():
        text = html_path.read_text(encoding="utf-8")
        title = str(manifest.get("title", ""))
        if title and title not in text:
            problems.append("HTML title page does not contain the book title")
        for heading in headings:
            anchor = slugify(heading)
            if f'id="{anchor}"' not in text:
                problems.append(f"HTML missing anchor for {heading!r}: #{anchor}")
        for source in re.findall(r'\bsrc="([^"]+)"', text):
            if source.startswith(("http://", "https://", "data:")):
                continue
            if not (html_path.parent / source).resolve().is_file():
                problems.append(f"HTML image missing: {source}")
        if 'href="answers.md"' in text:
            problems.append("HTML still links to answers.md")
        if md_path.is_file() and "$$" in md_path.read_text(encoding="utf-8") and "<math" not in text:
            problems.append("HTML contains no rendered MathML despite math in the manuscript")
        if re.search(r"@@MATH_\d+@@", text):
            problems.append("HTML still contains unresolved math placeholders")

    if pdf_path.is_file():
        try:
            doc = pymupdf.open(pdf_path)
        except Exception as exc:  # noqa: BLE001 - local validation boundary
            problems.append(f"PDF cannot be opened: {exc}")
            doc = None
        if doc is not None:
            if doc.page_count < 1:
                problems.append("PDF has no pages")
            trim = str(manifest.get("trim") or "")
            if trim:
                try:
                    expected_width, expected_height = trim_dimensions(trim)
                except ValueError:
                    problems.append(f"manifest trim is not supported: {trim!r}")
                else:
                    sizes = {
                        (round(page.rect.width, 2), round(page.rect.height, 2))
                        for page in doc
                    }
                    wrong_sizes = [
                        (width, height)
                        for width, height in sizes
                        if abs(width - expected_width) > 1
                        or abs(height - expected_height) > 1
                    ]
                    if wrong_sizes:
                        problems.append(
                            f"PDF page size {sorted(wrong_sizes)} pt does not match "
                            f"manifest trim {trim!r} "
                            f"({expected_width:.2f} x {expected_height:.2f} pt)"
                        )
            pdf_text = re.sub(
                r"\s+",
                " ",
                " ".join(page.get_text() for page in doc),
            )
            title = str(manifest.get("title", ""))
            if title and title not in pdf_text:
                problems.append("PDF text does not contain the book title")
            for heading in headings:
                if re.sub(r"\s+", " ", heading) not in pdf_text:
                    problems.append(f"PDF text missing heading: {heading}")
            outline = doc.get_toc()
            if not outline:
                problems.append("PDF has no outline")
            elif len(outline) < len(headings):
                problems.append(
                    f"PDF outline has {len(outline)} entries; expected at least {len(headings)}"
                )
            doc.close()

    if problems:
        print("FAIL")
        for problem in problems:
            print(f"- {problem}")
        return 1

    pages = pymupdf.open(pdf_path).page_count
    print("PASS")
    print(f"- HTML: {html_path} ({html_path.stat().st_size / 1024:.1f} KB)")
    print(f"- PDF:  {pdf_path} ({pdf_path.stat().st_size / 1024:.1f} KB, {pages} pages)")
    print(f"- Headings verified: {len(headings)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
