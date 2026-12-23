#!/usr/bin/env python3
"""Compile the pilot book from book/book.json into one Markdown edition.

The chapter packages under chapters/ remain the single source of truth. This
script only assembles the edition: it adds the title and edition pages, writes
a contents page, rewrites local image and experiment paths, maps answer links to
the draft-answer appendix, and flattens the configured chapters and appendices.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, NoReturn

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "book" / "book.json"

MARKDOWN_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(\s+\"[^\"]*\")?\)")
HTML_SRC_RE = re.compile(r'(\bsrc=")([^"]+)(")')
LINK_TARGET_RE = re.compile(r"\]\(([^)\s]+)\)")
ANSWER_LINK_RE = re.compile(r"\[([^\]]*?answers\.md[^\]]*?)\]\(answers\.md\)")
HEADING_RE = re.compile(r"(?m)^#\s+(.+?)\s*$")


def fail(message: str) -> NoReturn:
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def slugify(text: str) -> str:
    """Match tools/build_book.py's heading anchors."""
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[-\s]+", "-", text).strip("-")
    return text or "section"


def load_manifest(path: Path) -> dict[str, Any]:
    if not path.is_file():
        fail(f"manifest not found: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid manifest {path}: {exc}")


def source_path(book_dir: Path, relative: str) -> Path:
    path = (book_dir / relative).resolve()
    if not path.is_file():
        fail(f"source file not found: {path}")
    return path


def load_figure_links(project_root: Path) -> dict[Path, str] | None:
    registry_path = project_root / "figure-links.json"
    if not registry_path.is_file():
        return None
    try:
        registry = json.loads(registry_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid figure-links registry {registry_path}: {exc}")
    base = registry.get("publicBaseUrl")
    lab_root = project_root.parent / "control-systems-lab"
    mapping: dict[Path, str] = {}
    for entry in registry.get("figures", []):
        model_path = str(entry.get("modelPath", "")).lstrip("/")
        if not model_path:
            continue
        target = (lab_root / model_path).resolve()
        if base:
            url = f"{str(base).rstrip('/')}/{model_path}"
        else:
            url = Path(os.path.relpath(target, project_root)).as_posix()
        mapping[target] = url
    return mapping


def rewrite_local_images(
    text: str, source: Path, output_dir: Path
) -> str:
    def replace(match: re.Match[str]) -> str:
        target = match.group(2)
        if target.startswith(("http://", "https://", "data:", "#")):
            return match.group(0)
        resolved = (source.parent / target).resolve()
        if not resolved.is_file():
            fail(f"missing image referenced from {source}: {target}")
        relative = Path(os.path.relpath(resolved, output_dir)).as_posix()
        return f"![{match.group(1)}]({relative}{match.group(3) or ''})"

    def replace_html_src(match: re.Match[str]) -> str:
        target = match.group(2)
        if target.startswith(("http://", "https://", "data:", "#")):
            return match.group(0)
        resolved = (source.parent / target).resolve()
        if not resolved.is_file():
            fail(f"missing image referenced from {source}: {target}")
        relative = Path(os.path.relpath(resolved, output_dir)).as_posix()
        return f"{match.group(1)}{relative}{match.group(3)}"

    text = MARKDOWN_IMAGE_RE.sub(replace, text)
    return HTML_SRC_RE.sub(replace_html_src, text)


def rewrite_experiment_links(
    text: str, source: Path, figure_links: dict[Path, str] | None
) -> str:
    if not figure_links:
        return text

    def replace(match: re.Match[str]) -> str:
        target = match.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            return match.group(0)
        resolved = (source.parent / target).resolve()
        replacement = figure_links.get(resolved)
        if replacement:
            return f"]({replacement})"
        return match.group(0)

    return LINK_TARGET_RE.sub(replace, text)


def rewrite_answer_links(text: str, appendix_anchor: str) -> str:
    return ANSWER_LINK_RE.sub(
        f"[the draft answers](#{appendix_anchor})", text
    )


def first_h1(text: str) -> str:
    match = HEADING_RE.search(text)
    return match.group(1).strip() if match else ""


def title_page(manifest: dict[str, Any]) -> str:
    title = html.escape(str(manifest.get("title", "")))
    subtitle = html.escape(str(manifest.get("subtitle", "")))
    scope = html.escape(str(manifest.get("scope", "")))
    status = html.escape(str(manifest.get("status", "")))
    year = html.escape(str(manifest.get("year", "")))
    author = html.escape(str(manifest.get("author", "")))
    lines = [
        '<section class="title-page">',
        f'  <p class="title-kicker">{subtitle}</p>' if subtitle else "",
        f"  <h1>{title}</h1>",
        f'  <p class="title-scope">{scope}</p>' if scope else "",
        f'  <p class="title-author">{author}</p>' if author else "",
        f'  <p class="title-status">{status}</p>' if status else "",
        f'  <p class="title-year">{year}</p>' if year else "",
        "</section>",
    ]
    return "\n".join(line for line in lines if line)


def edition_note(manifest: dict[str, Any]) -> str:
    title = html.escape(str(manifest.get("title", "")))
    subtitle = html.escape(str(manifest.get("subtitle", "")))
    edition = html.escape(str(manifest.get("edition", "")))
    scope = html.escape(str(manifest.get("scope", "")))
    status = html.escape(str(manifest.get("status", "")))
    rights = html.escape(str(manifest.get("rights", "")))
    isbn = html.escape(str(manifest.get("isbn", "")))
    trim = html.escape(str(manifest.get("trim", "")))
    year = html.escape(str(manifest.get("year", "")))
    author = html.escape(str(manifest.get("author", "")))
    publisher = html.escape(str(manifest.get("publisher", "")))

    lines = [
        '<section class="edition-note">',
        "  <h1>Edition note</h1>",
        f'  <p class="edition-title"><strong>{title}</strong><br>'
        f"{subtitle} · {scope}<br>{edition} · {year}</p>",
    ]
    if author:
        lines.append(f'  <p class="edition-meta">Author: {author}</p>')
    if publisher:
        lines.append(f'  <p class="edition-meta">Publisher: {publisher}</p>')
    lines.append(f"  <p><strong>Status:</strong> {status}.</p>")
    lines.append(f"  <p>{rights}</p>")
    lines.append(
        f'  <p class="edition-meta">ISBN: {isbn}<br>Draft page size: {trim}</p>'
    )
    lines.append("</section>")
    return "\n".join(lines)


def contents_page(manifest: dict[str, Any]) -> str:
    preface = manifest.get("preface") or {}
    lines = [
        '<nav class="toc" aria-label="Contents">',
        '  <h1 id="contents">Contents</h1>',
    ]
    if preface:
        heading = str(preface.get("heading", ""))
        label = str(preface.get("toc") or heading)
        lines.append('  <ul class="toc-list">')
        lines.append(
            f'    <li><a href="#{slugify(heading)}">{html.escape(label)}</a></li>'
        )
        lines.append("  </ul>")

    for part in manifest.get("parts", []):
        part_title = str(part.get("title", ""))
        if part_title:
            lines.append(
                f'  <p class="toc-part">{html.escape(part_title)}</p>'
            )
        lines.append('  <ul class="toc-list">')
        for chapter in part.get("chapters", []):
            heading = str(chapter.get("heading", ""))
            label = str(chapter.get("toc") or heading)
            lines.append(
                f'    <li><a href="#{slugify(heading)}">{html.escape(label)}</a></li>'
            )
        lines.append("  </ul>")

    appendices = manifest.get("appendices", [])
    if appendices:
        lines.append('  <p class="toc-part">Appendices</p>')
        lines.append('  <ul class="toc-list">')
        for appendix in appendices:
            heading = str(appendix.get("heading", ""))
            label = str(appendix.get("toc") or heading)
            lines.append(
                f'    <li><a href="#{slugify(heading)}">{html.escape(label)}</a></li>'
            )
        lines.append("  </ul>")

    lines.append("</nav>")
    return "\n".join(lines)


def compile_chapter(
    source: Path,
    heading: str,
    output_dir: Path,
    figure_links: dict[Path, str] | None,
    appendix_anchor: str,
) -> str:
    text = source.read_text(encoding="utf-8").strip()
    actual = first_h1(text)
    if actual != heading:
        fail(
            f"chapter heading mismatch in {source}: expected {heading!r}, found {actual!r}"
        )
    text = rewrite_local_images(text, source, output_dir)
    text = rewrite_experiment_links(text, source, figure_links)
    text = rewrite_answer_links(text, appendix_anchor)
    return text


def compile_appendix(
    appendix: dict[str, Any],
    book_dir: Path,
    output_dir: Path,
    figure_links: dict[Path, str] | None,
    appendix_anchor: str,
) -> str:
    heading = str(appendix.get("heading", ""))
    parts = [f"# {heading}", ""]
    sources = appendix.get("sources")
    if sources is None:
        # Accept the standard single-file shape too.
        file_name = appendix.get("file")
        if not file_name:
            fail(f"appendix {heading!r} has neither sources nor file")
        sources = [{"file": file_name, "heading": heading}]

    for item in sources:
        source = source_path(book_dir, str(item["file"]))
        source_heading = str(item.get("heading") or "")
        text = source.read_text(encoding="utf-8").strip()
        actual = first_h1(text)
        if source_heading and actual != source_heading:
            fail(
                f"appendix source heading mismatch in {source}: "
                f"expected {source_heading!r}, found {actual!r}"
            )
        if not source_heading:
            fail(f"appendix source has no configured heading: {source}")
        text = text.replace(f"# {actual}", f"## {source_heading}", 1)
        text = rewrite_local_images(text, source, output_dir)
        text = rewrite_experiment_links(text, source, figure_links)
        text = rewrite_answer_links(text, appendix_anchor)
        parts.extend([text, ""])
    return "\n".join(parts).strip()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compile the pilot edition to a single Markdown file"
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=DEFAULT_MANIFEST,
        help="book/book.json manifest",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="compiled Markdown output (default: <output>.md at the project root)",
    )
    args = parser.parse_args(argv)

    manifest_path = args.manifest.expanduser().resolve()
    manifest = load_manifest(manifest_path)
    book_dir = manifest_path.parent
    project_root = manifest_path.parent.parent
    output_name = str(manifest.get("output") or "book")
    output_path = (
        args.out.expanduser().resolve()
        if args.out
        else (project_root / f"{output_name}.md")
    )
    output_dir = output_path.parent
    figure_links = load_figure_links(project_root)

    appendices = manifest.get("appendices", [])
    appendix_anchor = slugify(
        str(appendices[0].get("heading", "")) if appendices else "appendices"
    )

    pieces = [
        title_page(manifest),
        edition_note(manifest),
        contents_page(manifest),
    ]

    preface = manifest.get("preface")
    if preface:
        preface_path = source_path(book_dir, str(preface.get("file", "")))
        preface_text = preface_path.read_text(encoding="utf-8").strip()
        expected = str(preface.get("heading", ""))
        if first_h1(preface_text) != expected:
            fail(
                f"preface heading mismatch in {preface_path}: "
                f"expected {expected!r}, found {first_h1(preface_text)!r}"
            )
        pieces.append(
            rewrite_local_images(preface_text, preface_path, output_dir)
        )

    chapter_count = 0
    for part in manifest.get("parts", []):
        for chapter in part.get("chapters", []):
            chapter_path = source_path(book_dir, str(chapter.get("file", "")))
            pieces.append(
                compile_chapter(
                    chapter_path,
                    str(chapter.get("heading", "")),
                    output_dir,
                    figure_links,
                    appendix_anchor,
                )
            )
            chapter_count += 1

    appendix_count = 0
    for appendix in appendices:
        pieces.append(
            compile_appendix(
                appendix,
                book_dir,
                output_dir,
                figure_links,
                appendix_anchor,
            )
        )
        appendix_count += 1

    compiled = "\n\n".join(pieces).strip() + "\n"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(compiled, encoding="utf-8")
    print(
        f"Wrote {output_path} "
        f"({len(compiled.splitlines())} lines, "
        f"{chapter_count} chapters, {appendix_count} appendices)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
