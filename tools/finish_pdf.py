#!/usr/bin/env python3
"""Finish the pilot PDF: contents page numbers, folios, and an outline.

The source PDF is the direct browser print of the HTML build. This pass does not
reflow text. It numbers pages from the Contents page onward, overlays page
numbers beside the Contents entries, and writes a chapter-level PDF outline.
"""

from __future__ import annotations

import argparse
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


def load_manifest(path: Path) -> list[dict[str, str]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    entries: list[dict[str, str]] = []
    preface = data.get("preface")
    if preface:
        entries.append(
            {
                "display": preface.get("toc") or preface.get("heading", "Preface"),
                "search": preface.get("heading", "Preface"),
            }
        )
    for part in data.get("parts", []):
        for chapter in part.get("chapters", []):
            display = chapter.get("toc") or (
                f"{chapter.get('number', '')}. {chapter.get('title', '')}".strip()
            )
            search = chapter.get("heading") or display
            entries.append({"display": display, "search": search})
    for appendix in data.get("appendices", []):
        display = appendix.get("toc") or (
            f"{appendix.get('letter', 'A')}. {appendix.get('title', '')}".strip()
        )
        search = appendix.get("heading") or (
            f"Appendix {appendix.get('letter', 'A')}. "
            f"{appendix.get('title', '')}"
        )
        entries.append({"display": display, "search": search})
    return entries


def find_contents_start(doc: pymupdf.Document) -> int:
    for i in range(2, min(24, doc.page_count)):
        text = doc[i].get_text()
        if re.search(r"(?m)^\s*Contents\s*$", text):
            return i
    raise RuntimeError("could not find the Contents page")


def find_contents_end(
    doc: pymupdf.Document, start: int, entries: list[dict[str, str]]
) -> int:
    end = start
    for i in range(start + 1, min(start + 4, doc.page_count)):
        text = doc[i].get_text().lower()
        hits = sum(
            1 for entry in entries if entry["display"][:30].lower() in text
        )
        if hits >= 2:
            end = i
        else:
            break
    return end


def find_title_pages(
    doc: pymupdf.Document, entries: list[dict[str, str]], content_start: int
) -> dict[str, int]:
    pages: dict[str, int] = {}
    for entry in entries:
        needle = entry["search"][:40]
        for i in range(content_start, doc.page_count):
            if doc[i].search_for(needle):
                pages[entry["display"]] = i + 1
                break
        else:
            raise RuntimeError(
                f"could not locate heading in PDF: {entry['search']!r}"
            )
    return pages


def toc_rows(
    doc: pymupdf.Document, start: int, end: int
) -> list[tuple[int, pymupdf.Rect, str]]:
    rows: list[tuple[int, pymupdf.Rect, str]] = []
    for page_index in range(start, end + 1):
        data = doc[page_index].get_text("dict")
        for block in data.get("blocks", []):
            for line in block.get("lines", []):
                text = "".join(
                    span.get("text", "") for span in line.get("spans", [])
                ).strip()
                if text:
                    rows.append((page_index, pymupdf.Rect(line["bbox"]), text))
    return rows


def overlay_toc_numbers(
    doc: pymupdf.Document,
    rows: list[tuple[int, pymupdf.Rect, str]],
    title_pages: dict[str, int],
) -> None:
    for display, page_no in title_pages.items():
        probe = display[:32].lower()
        match = None
        for page_index, rect, text in rows:
            if probe in text.lower().replace("\u00ad", ""):
                match = (page_index, rect)
                break
        if not match:
            raise RuntimeError(f"could not match Contents entry: {display!r}")
        page_index, rect = match
        page = doc[page_index]
        label = str(page_no)
        width = pymupdf.get_text_length(label, fontname="helv", fontsize=9)
        x = page.rect.width - 50 - width
        page.insert_text(
            (x, rect.y1 - 1.5),
            label,
            fontname="helv",
            fontsize=9,
            color=(0.15, 0.15, 0.15),
        )


def add_folios(doc: pymupdf.Document, start_page_index: int) -> None:
    for i in range(start_page_index, doc.page_count):
        page = doc[i]
        label = str(i + 1)
        width = pymupdf.get_text_length(label, fontname="helv", fontsize=8.5)
        x = (page.rect.width - width) / 2
        y = page.rect.height - 24
        page.draw_line(
            (x - 10, y - 6),
            (x + width + 10, y - 6),
            color=(0.6, 0.6, 0.6),
            width=0.4,
        )
        page.insert_text(
            (x, y),
            label,
            fontname="helv",
            fontsize=8.5,
            color=(0.3, 0.3, 0.3),
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Number and outline the pilot PDF")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    args = parser.parse_args(argv)

    input_path = args.input.expanduser().resolve()
    output_path = args.output.expanduser().resolve()
    manifest_path = args.manifest.expanduser().resolve()
    if not input_path.is_file():
        print(f"error: input PDF not found: {input_path}", file=sys.stderr)
        return 1

    entries = load_manifest(manifest_path)
    doc = pymupdf.open(input_path)
    contents_start = find_contents_start(doc)
    contents_end = find_contents_end(doc, contents_start, entries)
    content_start = contents_end + 1
    title_pages = find_title_pages(doc, entries, content_start)
    rows = toc_rows(doc, contents_start, contents_end)

    overlay_toc_numbers(doc, rows, title_pages)
    add_folios(doc, contents_start)

    outline = [[1, display, page] for display, page in title_pages.items()]
    doc.set_toc(outline)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path, garbage=4, deflate=True)
    doc.close()

    print(f"Wrote {output_path}")
    print(f"Contents pages: {contents_start + 1}-{contents_end + 1}")
    print(f"Outline entries: {len(outline)}")
    print(f"Total pages: {pymupdf.open(output_path).page_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
