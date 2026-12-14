# Temple of Elemental Evil retrieval with OCRia-nano 1.5

December 13, 2026 · 146 PDF pages · 40 frozen questions

**Use LiteParse directly on the PDF with recursive splitting when context is tight.** At 1,200 tokens the 600-token recursive splitter retrieved six additional complete passages with no losses. At 2,400 tokens it traded three gains for three losses. There is no reason from this trial to replace the structured JSON or force every page through fresh OCR.

## Complete evidence out of 40

| Input | Recursive 600, 1,200 | Recursive 600, 2,400 | Recursive 1,100, 1,200 | Recursive 1,100, 2,400 | Fixed 600, 1,200 | Fixed 600, 2,400 |
|---|---:|---:|---:|---:|---:|---:|
| PyMuPDF text layer | 29 | 36 | 29 | 36 | 26 | 31 |
| LiteParse on PDF | **35** | **36** | **34** | 35 | 25 | 29 |
| LiteParse on 144 DPI images | 30 | 35 | 29 | 36 | 23 | 29 |

Each pair of columns gives the chunk limit and total retrieval budget. The [previous JSON trial](adaptive-chunking-toee-results.md) reached 37 and 40 with recursive 600. Its section hierarchy, headings and wording differ from the PDF. The PDF comparison holds page boundaries, breadcrumbs, queries, embedding digest, ranking and budget packing constant. All three runs used the original Qwen3 0.6B embedding model on Spark 2.

## What changed

- At 1,200 tokens, LiteParse PDF gained the Welcome Wench exit, two Nulb questions, Fragarach, Pouch of Holding and the octagonal chamber. Mean context was 1,143 tokens versus 1,145 for direct extraction. LiteParse produced 1,235 recursive chunks versus 1,852 from the text layer. The result depends on how the splitter handles each format. Fixed windows lost ground.
- At 2,400 tokens, LiteParse PDF gained the traders' response, Nulb expedition and pouch capacity. It lost the trading partners' description, Deggum's tutors and the Water Node air hazard. Both missed the Air Node arrival question.
- For the 29 questions whose evidence matched the JSON in every extraction after reducing text to lowercase ASCII letters and digits, recursive 600 at 1,200 tokens scored 24 direct, 27 PDF and 24 image. At 2,400 the counts were 27, 27 and 25. This is a sensitivity check. It ignores punctuation and signs that can matter in game rules.

## Reliability

The score measures whether retrieval covered the designated region in each extraction. It can credit damaged text. For example, the direct text layer had Id4 where both LiteParse paths recovered 1d4 for the pouch count. On the other hand LiteParse PDF rendered Iuz as luz in the sentence about Senshock's death. Direct extraction and fresh OCR kept Iuz there. A visual check confirmed the scan itself says “is bed” where the JSON describes Rannos as rotund. A new OCR pass cannot restore that missing description from this image.

The nine original answer-check questions had complete regions at 2,400 tokens with recursive 600 for 9/9 direct, 8/9 PDF and 9/9 image. The original reader endpoint refused connections, so this run measured retrieval only. No generated answers were scored. This small single-module sample does not establish a library-wide gain.

[Reproduction protocol](experiments/adaptive-chunking/ocria-protocol.md) · [Aggregate results and paired question IDs](experiments/adaptive-chunking/ocria-results.json) · [Earlier extraction pilot](ocria-nano-1.5-results.md)
