---
base_model: Qwen/Qwen4-35B-A3B
license: apache-2.0
license_link: LICENSE
tags:
- basalt
- qwen4
- moe
library_name: basalt
---

![Basalt](assets/basalt-banner.png)

# Qwen4-35B-A3B for Basalt, on Blackwell

Website: [basalt.jgulfo.com](https://basalt.jgulfo.com)

Model file for [Basalt](https://github.com/jesdga95/basalt), a local inference engine for NVIDIA Blackwell GPUs (sm_120)
with an OpenAI- and Anthropic-compatible API. Basalt runs Qwen4-35B-A3B on one Blackwell card: every expert on a 32 GB card,
and on a 16 GB card the experts that do not fit stay in system RAM. Up to 64 requests run at once.
The NVFP4 file needs Basalt 0.7.0 or later, the MXFP8 file Basalt 0.7.2 or later.

One self-contained file: weights, the tokenizer and chat protocol, the vision tower, the model's own MTP drafter with its
draft vocabulary and RadixArk's DFlash 2 drafter, built from Qwen's official BF16 checkpoint ([Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)).
The MTP drafter carries Qwen's updated MTP weights of 2026-12-07; every other tensor is unchanged from the previous file.
Every tensor is stored in one form: calibrated NVFP4 experts, an IQ4_NL n-gram table, int8 dense projections, an int8 output
head, FP8 hyper-connection rows and a quantized drafter.

| file | size | experts | dense |
|---|---:|---|---|
| `Qwen4-35B-A3B-NVFP4.basalt` | 34.4 GB (32.0 GiB) | NVFP4, calibrated | int8 |
| `Qwen4-35B-A3B-MXFP8.basalt` | 61.9 GB (57.6 GiB) | MXFP8 | Q8_0 |

SHA-256: NVFP4 `09bc931b1a7b8e2544fcc2b9d8c567f72e778fd4b4cbad0d7c21f7a74e3d07c0`, MXFP8 `70435cdeaa6df633b8244d4b0ae115926338e8c713f7007f22d8def74e6b73c6`

The MXFP8 file is for cards with the room for it (a 96 GB card holds every expert): closer to BF16, slower. [Below](#the-mxfp8-file).

- **Context:** up to 1,048,576 tokens (`--max-context`, default 8,192); `--kv int8` shrinks the cache.
- **Drafters:** on one card the DFlash 2 drafter is the default, and multi-card modes use the MTP drafter; `--drafter mtp` picks MTP on one card too. Drafted tokens are verified, so the output is the model's own: greedy output is bitwise the same with drafting on or off. `--spec 0` turns drafting off.
- **Images and video:** images up to 16,384 merged tokens, video 12,288 by default (`--video-max-tokens` up to 262,144).
- **Cards:** one Blackwell card; 16 GB cards keep the remaining experts in RAM.
- **DFlash 2:** [RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2) (Apache-2.0), 0.8 GB of BF16 as released, stored with Q8_0 projections in this file; drafts a block of 7 tokens per pass.

## What is in the file

| part | format |
|---|---|
| Routed experts (256 per layer, top 8) | NVFP4, rounded from BF16 against statistics of each expert's inputs (weighted scales and GPTQ error feedback) |
| Attention, GDN, QSA and shared-expert matrices, indexer q and k | int8 rows with one FP32 scale per row |
| Router, GDN alpha/beta | BF16 |
| Hyper-connections (4 streams, rank 256) | FP8 (E4M3) rows with one BF16 scale each |
| Per-layer n-gram table | IQ4_NL (read from the SSD, or from RAM with `--ple-io ram`) |
| Output head | int8 rows with one FP32 scale per row |
| Token embedding | Q8_0 |
| MTP drafter | the model's own layer: Q8_0 and BF16 dense, Q2_0 experts, plus a draft vocabulary |
| DFlash 2 drafter | RadixArk's block drafter: fc, attention and MLP projections Q8_0, convolutions and selector BF16 |
| Vision tower | BF16 (F32 norms and biases) |

## Quantization

How each part of the language model is stored:

| part | format | bits per weight |
|---|---|---:|
| Routed experts (256 per layer, top 8) | NVFP4 | 4.5 |
| Attention, GDN, QSA and shared-expert matrices | int8 | 8.0 |
| Per-layer n-gram table (20.5B parameters, about 20 GiB as BF16) | IQ4_NL | 4.5 |
| Output head | int8 | 8.0 |
| Token embedding | Q8_0 | 8.5 |

Average bits per weight over the language model, counted from the file's tensors (each weight once, in the form the engine
reads it; the drafters and the vision tower are left out):
about 4.7 with the n-gram table and about 4.8 without it.

**The n-gram table.** Qwen4 adds, at one layer, an embedding looked up by the last three tokens: each n-gram is hashed into 16
heads of about 10 million rows each, and the rows are added to that layer's input. It is a lookup table, not a matrix multiply, so
it is large (20.5B of the model's parameters) but only a few rows are read per token. It does not need to sit in VRAM, so
`--ple-io ram` keeps it in system RAM (about 11 GiB in this file) and reads rows from there; the default reads them directly from the file on
the SSD. RAM is faster for the lookups, if you have the memory. Each block of 32 values in the table takes the signed scale of least
squared error.

**The experts.** Each 16 values take the UE4M3 scale of least squared error weighted by the mean square of that column's
inputs, and the columns are rounded in order with the error fed forward (GPTQ). The statistics come from calibration
conversations (smoltalk, aya_dataset's non-English rows and self-oss-instruct-sc2) that are not part of the quality suite below.

### Quality

Against the same model in vLLM at BF16 as the reference, teacher-forced over all 417 conversations of the quality suite
(205,459 scored assistant tokens), `--kv int8`, `--ple-io ram`. KLD is the mean KL divergence from the reference, top-1 is how
often the most likely token matches:

| Kind | Tokens | KLD mean | Top-1 | PPL ratio |
|---|---:|---:|---:|---:|
| chat | 92,124 | 0.0962 | 91.36% | 1.066 |
| multilingual | 33,823 | 0.1236 | 91.19% | 1.080 |
| code | 59,558 | 0.0144 | 97.62% | 1.009 |
| reasoning | 10,732 | 0.0187 | 97.79% | 1.011 |
| tools | 5,211 | 0.0549 | 96.45% | 1.029 |
| long | 4,011 | 0.0558 | 94.32% | 1.042 |
| **all** | 205,459 | **0.0711** | **93.67%** | 1.047 |

Chat and multilingual conversations are the weak spot (about 91% top-1); code and reasoning stay above 97%. Decoding feeds the
experts 16-bit activations: 4-bit activations there would cost KLD 0.107 and 1.5 points of top-1, so Basalt does not use them.

The expert rounding against Model Optimizer's rule, over the chat and multilingual conversations and 20 code conversations
(139,711 tokens), with Q6_K or Q8_0 dense projections and the same n-gram table:

| Experts | KLD mean | Top-1 | chat KLD | multilingual KLD | code KLD |
|---|---:|---:|---:|---:|---:|
| Model Optimizer's rule | 0.1191 | 90.87% | 0.1230 | 0.1488 | 0.0197 |
| Error feedback (this file's experts) | 0.0966 | 91.86% | 0.0980 | 0.1256 | 0.0157 |

### Benchmarks

Run with the experts rounded by Model Optimizer's rule, thinking on, the model's default sampling, one
run each, no answer cut off by the token limit:

| benchmark | score |
|---|---:|
| AIME 2025 | 29/30 |
| AIME 2026 | 28/30 |
| HMMT Feb 2026 | 29/33 |

Needle in a haystack passes at 10%, 50% and 90% depth for 150K, 250K, 500K and 900K tokens (same build).

## The MXFP8 file

The same model with 8-bit weights where the NVFP4 file has 4-bit ones, built in one command from the same checkpoint
([model file](https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md#the-8-bit-pack)). The tokenizer,
vision tower and both drafters are as in the NVFP4 file.

| part | format |
|---|---|
| Routed experts | MXFP8: E4M3 with one power-of-two scale per 32 values, rounded once from BF16; prompts run them on the FP8 tensor cores |
| Attention, GDN, QSA and shared-expert matrices | Q8_0 (int8 with one FP16 scale per 32 values) |
| Hyper-connections | int8 with one scale per 32 values |
| Indexer q and k, output head | int8 rows with one FP32 scale per row |
| Per-layer n-gram table | Q8_0 (about 20 GiB, read from the SSD, or from RAM with `--ple-io ram`) |

Quality, the same suite and reference as above:

| Kind | Tokens | KLD mean | Top-1 | PPL ratio |
|---|---:|---:|---:|---:|
| chat | 92,124 | 0.0528 | 93.65% | 1.018 |
| multilingual | 33,823 | 0.0656 | 93.72% | 1.016 |
| code | 59,558 | 0.0080 | 98.28% | 1.002 |
| reasoning | 10,732 | 0.0113 | 98.23% | 1.004 |
| tools | 5,211 | 0.0404 | 97.14% | 1.015 |
| long | 4,011 | 0.0320 | 95.41% | 1.013 |
| **all** | 205,459 | **0.0390** | **95.37%** | 1.012 |

On the same suite Unsloth's UD-Q8_K_XL GGUF (BF16 attention, Q8_0 experts) scores KLD 0.0330 and 95.78% top-1 in llama.cpp.

Speed on an RTX 5090 at 400 W, which holds about 86% of this file's experts (the rest run from RAM), `--kv int8 --ple-io ram`,
DFlash 2: decode 432 / 863 / 346 tok/s (conversation / structured output / prose), 32K prompt read 21,104 tok/s. A card
that holds every expert should run faster (not measured).

## Speed

RTX 5090 at 400 W, `--kv int8`, `--ple-io ram`. One request at a time, decode tok/s:

| test | drafter off (`--spec 0`) | MTP (`--drafter mtp`) | DFlash 2 (default) |
|---|---:|---:|---:|
| Conversation | 312 | 433 | 469 |
| Structured output | 313 | 593 | 1,060 |
| Prose | 312 | 385 | 346 |

With Qwen's updated MTP weights (2026-12-07), MTP decode against the previous weights, same build, A B B A: conversation
460 to 529, structured output 636 to 1,052, prose 399 to 437 tok/s. DFlash 2 and greedy output are unchanged.

Concurrent structured-output requests of 4096 tokens each with the default
drafter, aggregate tok/s while all run:

| requests | 1 | 4 | 8 | 32 |
|---|---:|---:|---:|---:|
| tok/s | 1,032 | 2,388 | 3,458 | 5,585 |

Prompt read, 32K tokens: 31,173 tok/s.

## Run

```sh
hf download jesdga/Qwen4-35B-A3B-Basalt Qwen4-35B-A3B-NVFP4.basalt --local-dir models
bin/basalt serve models/Qwen4-35B-A3B-NVFP4.basalt
```

For the MXFP8 file, download `Qwen4-35B-A3B-MXFP8.basalt` instead.

Add `--ple-io ram` to keep the n-gram table in RAM. Build it yourself: [model file](https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md).
More: [Qwen4-35B-A3B on Basalt](https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md).

## License

Qwen4-35B-A3B is released by Qwen under Apache-2.0. This file is a modified (quantized and repacked) form of the original
weights, distributed under the same license. This is not an official Qwen release. The Basalt engine is MIT.

RadixArk's DFlash 2 drafter is Apache-2.0.
