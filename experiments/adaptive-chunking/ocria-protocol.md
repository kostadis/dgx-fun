# Temple PDF retrieval trial

Run from this directory with the pinned upstream checkout and frozen private fixture described in [the original experiment](README.md). The three scripts reuse the existing runner. Local copies of the module, its extractions, embeddings and retrieved text stay under ignored `raw/ocria/`. The public result contains counts and question IDs.

The source is the 146-page T1–4 notes PDF, SHA-256 `be19d40866b4ce40b30db9289632d73cf8f19b4b61a5e79e4a78a48acd777472`. Use a Python environment with PyMuPDF and the existing runner dependencies. The December 13 run used LiteParse 2.23.4, OCRia-nano 1.5.0, ONNX Runtime 1.31.1 and Poppler 26.01.0. Use the same HOME for model installation and extraction.

```bash
lit models pull ocria-nano
python3 ocria_extract.py "$PDF" "$(command -v lit)"
for arm in direct lit image
do
    python3 ocria_trial.py "$arm" retrieve
done
python3 ocria_summary.py
```

Each PDF page becomes a document with the same module and page-number prefix. The three inputs are default PyMuPDF text, LiteParse Markdown on the original page, and LiteParse Markdown on a 144 DPI Poppler PNG. The final arm forces fresh OCR. Page boundaries prevent chunks crossing pages. This changes the structure from the 31-section JSON pilot. Use the within-PDF comparison for extraction effects.

The runner matches each designated quote by unique ten-character fragments in lowercased ASCII alphanumeric text, then aligns nearby text and maps endpoints back to original characters. Two questions share a sword passage spanning two pages and a third question also crosses a page. Splitting these at the page breaks yields 45 fragments from 42 designated spans. Two boundary adjustments address the spelling of a name and an extra adjective in the scan. Where a neighboring HTML table interrupts the cloak description, both prose fragments are required and table content is excluded. These choices use the source passages independently of retrieval rank. Inspect private alignment.json for transcription differences before interpreting a hit. A matched region can contain errors or omit facts.

The original runner embeds with qwen3-embedding:0.6b on Spark 2, ranks by cosine similarity, and packs whole chunks from the first 20 under each o200k token budget. The 600-token recursive splitter is the primary comparison because it tied for best on the JSON pilot. The 1,100-token variant and fixed windows check sensitivity. All designated fragments must be fully covered by the selected chunks. No score is a measure of generated-answer accuracy.
