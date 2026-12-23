# Reference finder index

[`index.json`](index.json) is the machine-readable index of control-system concepts and principles in the five supplied reference PDFs. [`index.csv`](index.csv) is a flat export of the same records for spreadsheets.

The index is a finding aid. Read a summary first, open only the cited PDF pages, and verify the page when a fact, sign, unit, or derivation matters.

## Sources and lookup material

All `pdf_pages` values in the index are 1-based physical PDF page positions, inclusive. They are not printed page numbers.

| Code | Source | PDF | Companion summary | PDF pages | How page locations were seeded | Back-of-book index |
|---|---|---|---|---:|---|---|
| N | Nise, *Control Systems Engineering*, 7th ed. | `ControlSystemsEngineering.pdf` | [control-systems-engineering.md](control-systems-engineering.md) | 943 | Embedded contents and bookmarks | PDF pp. 915–939; printed page + 20 = PDF page |
| O | Ogata, *Modern Control Engineering*, 5th ed. | `ModernControlEngineering.pdf` | [modern-control-engineering.md](modern-control-engineering.md) | 905 | Embedded contents and bookmarks | PDF pp. 897–905; printed page + 11 = PDF page |
| D | Dorf & Bishop, *Modern Control Systems*, 12th ed. | `Modran control System_904.pdf` | [modern-control-systems.md](modern-control-systems.md) | 1112 | Printed contents; printed page + 26 = PDF page | PDF pp. 1097–1108; printed page + 26 = PDF page |
| B | Burns, *Advanced Control Engineering*, 1st ed. | `Advanced Control Engineering.pdf` | [advanced-control-engineering.md](advanced-control-engineering.md) | 465 | Embedded contents and bookmarks | No subject index in the supplied PDF |
| S | Sundaram, ECE 380 Control Systems course notes, 2014 | `ece380_ControlSystems_notes.pdf` | [ece380-control-systems-notes.md](ece380-control-systems-notes.md) | 171 | Printed contents; printed page + 8 = PDF page | No subject index in the supplied PDF |

The PDFs are local-only and excluded from Git because they are third-party copyrighted works. The index, source table, and summaries are original finding aids.

## JSON structure

Top-level fields:

- `schema_version`, `generated`, `canonical_file`, and `flat_export`;
- `page_numbering` and `locator_policy` — the page conventions and how references were selected;
- `sources` — code, citation, PDF file, page count, printed/PDF offset, locator basis, back-index coordinates, companion summary, and source note;
- `concepts` — the searchable records.

Each concept has:

- `id` — stable slug;
- `topic_group`;
- `concept`;
- `principle` — a short engineering statement in our own words;
- `keywords` — search synonyms;
- `outline_chapters` — matching chapter numbers in [OUTLINE.md](../OUTLINE.md);
- `references` — one or more source locations, each with `source`, `chapter`, `section`, `pdf_pages`, and `role`.

A concept has exactly one `role: primary` reference. The others are `supporting` and are useful for comparison, alternative notation, or verification.

## Using the index

Filter on `concept`, `keywords`, `topic_group`, `outline_chapters`, or a reference’s `source`. For example, with Python:

```python
import json
from pathlib import Path

index = json.loads(Path("references/index.json").read_text(encoding="utf-8"))
for item in index["concepts"]:
    if "routh" in item["id"].lower() or any("routh" in k.lower() for k in item["keywords"]):
        print(item["id"], item["concept"], item["references"])
```

The back-of-book indexes are useful when the section range is broad or another term is needed. For a printed index page number `p`, use `p + printed_to_pdf_offset`. Burns and the ECE notes have no subject index, so use their embedded contents or search the PDF directly.

## Coverage limits

The five sources support most of the classical and state-space core. They do not give a complete treatment of adaptive control, networked or hierarchical control, safety certification and professional practice, or embedded hardware implementation. Those topics require synthesis from additional, explicitly recorded sources. The index records only concepts that have a reference location in these PDFs; it does not manufacture coverage.

## Maintenance

The 55 concepts and 207 source references were seeded from the PDFs’ own contents/bookmarks; back-of-book index ranges and printed/PDF offsets are recorded where present. Page starts and chapter boundaries were checked against the source PDFs. If a PDF is replaced, recheck its page count, locator basis, offset, and back-index range before trusting the page numbers. Do not add a concept without an inspected source location.
