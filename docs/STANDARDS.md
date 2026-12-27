# Standards I followed

I followed these rules as well as I could. No one has officially certified this project.

| Standard | Where it is used |
|---|---|
| ISO/IEC 21031:2024, Software Carbon Intensity | `docs/GREEN.md`, `childverse/carbon.py` |
| ISO 8601, dates | Dates written as 2026-12-27 |
| RFC 4180, CSV files | Tables in `data/`. Lines end with LF, because Git prefers it |
| UTF-8 | All text files |
| Frictionless Data Package | `datapackage.json` describes each table and column |
| Citation File Format 1.2.0 | `CITATION.cff` |
| Semantic Versioning 2.0.0 | Version 1.0.0 |
| SPDX licence names | MIT for code, CC-BY-4.0 for text, icons and tables |
| PEP 8 and PEP 257, Python style | The code, except that some lines are longer |
| W3C SVG and WCAG | Each chart in `results/` has a title and a description for screen readers |
| FAIR data | Open formats, clear names, a licence and a source for each number |

For children's data I followed the idea in General comment No. 25 of the UN Committee on the Rights of the Child: collect as little as possible. This project collects none.
