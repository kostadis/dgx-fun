# Campaign review and memory paper

- `paper.md`: canonical editable manuscript.
- `paper.tex`: editable LaTeX source generated from the manuscript.
- `../../../output/pdf/campaign-review-memory-paper.pdf`: current 14-page PDF, compiled with LuaLaTeX on Spark 2.
- `build_latex.py`: regenerate LaTeX from Markdown. Direct edits to `paper.tex` will be replaced if this is rerun.
- `build_pdf.py`: earlier ReportLab fallback; not the compiler used for the current PDF.
- `sources.json`: hashed experiment source records.
- `evidence/clef-mem0-report.json`: preserved aggregate from the original experiment's temporary directory.
- `evidence/paper.log`: successful TeX compiler log.
- `verification.json`: manuscript and PDF checks.
- `latex-build.json`: compiler image and artifact hashes.

## Rebuild

With TeX installed locally:

```bash
python docs/papers/campaign-review-memory/build_latex.py
cd docs/papers/campaign-review-memory
latexmk -lualatex -interaction=nonstopmode -halt-on-error paper.tex
```

The existing image is on **Spark 2**, `texlive/texlive:latest`. Its recorded digest is `sha256:16c556aeb4095b47245fcd05db47061529e5df8fc8c04d97fb0f049055244526`.

For an isolated Docker build, place `paper.tex` in a temporary directory on Spark 2, then run from that directory:

```bash
docker run --rm --network none --user "$(id -u):$(id -g)" \
  -e HOME=/tmp -v "$PWD:/work" -w /work \
  texlive/texlive@sha256:16c556aeb4095b47245fcd05db47061529e5df8fc8c04d97fb0f049055244526 \
  latexmk -lualatex -interaction=nonstopmode -halt-on-error paper.tex
```

No permanent container or service change is required. This is an arXiv-style private draft, not an arXiv submission. Authorship and public data release have not been assigned. The paper distinguishes historical topic detection from exact remedy correctness and does not claim a controlled production cost comparison.
