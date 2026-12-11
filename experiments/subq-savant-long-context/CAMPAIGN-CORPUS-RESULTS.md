# Savant over the published campaign summaries

Savant answered all 13 questions on both the three-campaign corpus and the full published summary library. The full library reached **3,104,879 input tokens**. Its one citation error was on the question that joined facts from two campaigns. The three-campaign run cited both supporting chapters correctly.

| Input scope | Summary files | Reported input tokens | First visible answer | Total | Complete answers | Complete supporting citations |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ToDQ, Storm Giants, Out of the Abyss | 240 | 1,252,411 | 135.90 s | 147.92 s | 13/13 | 13/13 |
| All ten campaigns | 563 | 3,104,879 | 173.18 s | 189.22 s | 13/13 | 12/13 |

## What the run recovered

- **ToDQ.** Savant distinguished the blue-dragon kill that Milo and Malfire shared from Stroud’s later shot that killed Glazhael. It also recovered Protanther’s alliance condition from the chess scene.
- **Storm Giants.** Savant connected the coin that Serissa gave the party to Drylund’s disclosure of the Morkoth and the later breaking of Hekaton’s chains. In a separate answer it reported Lord Zymorven’s death while preserving that his son’s fate was unconfirmed.
- **Out of the Abyss.** Savant distinguished Kalan’s decoy key from the genuine one entrusted to Tadric and joined Lanniver’s terms at the feast with the party’s later acceptance.
- **Cross-campaign evidence.** The question joined Malfire’s description of the Emerald Enclave split in `todq/061` with Daz’s later recollection in `out-of-the-abyss/075`. Both answers recovered the requested facts. The full-library answer cited `todq/035` in place of `todq/061`. Chapter 035 describes a voyage, so it cannot verify Malfire’s account of the split.

## Corpus and method

The inputs came from the public Git revision `2306d310602a3742d7ea7d9febcb473f7742b99b`. The focused scope contained 73 ToDQ, 91 Storm Giants, and 76 Out of the Abyss summaries. The full scope retained those documents and added the published summaries for seven other campaigns. Only tracked summary files entered the prompts. Each chapter was labeled with a campaign ID and chapter number. [Published snapshot](https://github.com/kostadis/campaigns-public/tree/2306d310602a3742d7ea7d9febcb473f7742b99b)

The two requests used `subq-savant-1.4`, Chat Completions, `reasoning_effort: low`, and a 16,384-token completion allowance. Both finished normally and reported zero cached input. The questions and expected sources were set before either call. Answers were manually checked for all requested facts and chapter support. Each scope ran once, so the observed timing difference is descriptive. The full library fit within the 4M context window without filling it. [Separate synthetic test near 4M](CONTEXT-LIMIT-RESULTS.md)

This result supports using the three-campaign bundle when those are the campaigns in scope. It answered the same questions with fewer prompt tokens and the correct cross-campaign citation. The full library can be useful for questions whose campaign is uncertain. Verify cited chapters before relying on multi-chapter or multi-campaign joins.

See [the runner and question key](campaign_corpus.py) and the [request receipts](measurements.json). Run the script against a checkout containing the pinned revision with `--scope focus` or `--scope all` and a receipt path supplied to `--out`.
