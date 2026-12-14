# OCRia-nano 1.5 on RPG pages

December 13, 2026 · Local CPU pilot

**Use LiteParse on original PDFs for searchable scans.** Keep PyMuPDF for clean text and use Granite Docling 2B for difficult tables. Preserve the page image for map labels, read-aloud boundaries and verification. For retrieval, keep page IDs with the text and test whether the new extraction improves evidence recall before rebuilding an index.

## Method

I reused the [Granite pilot](granite-docling-v2-spark-results.md) manifest and visual reference. Twelve pages came from a scan with an OCR layer (*Temple of Elemental Evil*), twelve from digital PDFs (*Bane of the Tradeways* and *Vampire Church*). I ran LiteParse 2.23.4 with OCRia-nano 1.5.0 and ONNX Runtime 1.31.1 on a Ryzen 9 5900XT, with six concurrent CLI processes, one invocation per page. Each invocation used `lit parse INPUT --ocr-backend ocria-nano --format markdown -q -o OUTPUT`, adding `--target-pages N` for PDFs (one-based). No DPI override.

| Input | Nonempty outputs | Wall time | Pages/s |
| --- | ---: | ---: | ---: |
| Existing 144 DPI PNGs | 24/24 | 15.70 s | 1.53 |
| Original PDFs | 24/24 | 11.27 s | 2.13 |

One run per input, including CLI startup and file I/O, excluding installation and prior PNG rendering. PDF mode can use embedded text. Only the PNG run isolates recognition from the PDF text layer. Local outputs are under `output/granite-docling-v2-pilot/{ocria,ocria-pdf}/`, respectively.

[LlamaIndex's benchmark](https://www.llamaindex.ai/blog/introducing-ocria-nano-1-5) used 32 workers on 16 cores and 500 documents split evenly between OCR and digital inputs. Its 26.4 pages/s is a different workload. Its Granite comparison uses 500M, whereas the earlier Spark pilot preferred 2B for difficult pages. The [weights](https://huggingface.co/llamaindex/OCRia-nano) have a separate modified OpenRAIL license with commercial restrictions.

## Selected checks against the existing reference

- **Temple p. 24** — Both paths recovered 1d8 where direct extraction read Id8. Rolls 2, 4, 5 and 8 retained the correct creatures, counts and area references. The PDF result preserved the sampled bugbear statistics but joined several creatures in one paragraph. The encounter list was readable. Granite 2B gave explicit table cells.
- **Temple pp. 8, 48, 110, 140** — PDF mode kept goodwife and the heading sequence but lost box boundaries. Door damage, prisoner HP and XP, the per-turn to per-round change and the one-line shift survived. The map returned noisy fragments without reliable key placement.
- **Vampire Church p. 2** — PDF mode preserved 12/12 scaling rows. Image mode preserved 10/12. Level 7 became 1 and level 11 was blank with a corrupted recommended level.
- **Vampire Church pp. 4 and 10** — PDF mode fused 5th with the Decanter Devil table header and placed the barbed devil in a header cell. A parser reading data cells would lose that pairing. Both paths preserved 4d10 and ray of enfeeblement, two earlier Granite 500M errors.

These are selected checks, not a corpus accuracy estimate. No downstream retrieval or human correction time was measured.
