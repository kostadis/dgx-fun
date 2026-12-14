# Campaign MiniMind learning experiment, v1

User objective: learn by training a small language model from random weights on the campaign world, rather than replace the working production system. This is an exploratory spike.

- Upstream: https://github.com/jingyaogong/minimind at `96de8920ad12d888fb5c1c8ab4a42065f4c2ed98` (Apache-2.0).
- Architecture: MiniMind dense, 8 layers, 768 hidden width; new 8,000-token byte-level BPE vocabulary learned on training documents only. No pretrained model weights. Actual parameter count recorded by runner.
- Sources: read-only snapshot of summaries and NPC dossiers in `~/src/campaigns-public`. Remove HTML provenance comments and YAML front matter; retain prose, quotations and source references. No assistant skills or repository instructions.
- Training: 1,560 documents / 2,890,787 whitespace-delimited words, including generated campaign/document headers.
- Validation: all 159 Hillsfar documents / 233,672 words. Entire campaign held out, including its NPC dossiers. Cross-campaign overlap still exists: this measures unfamiliar-document language modeling, not guaranteed novel-fact reasoning. Repeated material within training is retained for this first experiment.
- Training recipe: sequence length 512, batch 8, AdamW, peak learning rate 0.0003, 50-step warmup, cosine decay, seed 604, BF16 autocast with FP32 parameters, gradient clipping 1.0. Up to two epochs or 90 minutes, whichever occurs first. Time limit checked between training steps; final evaluation/checkpoint may add time.
- Pack documents separated by BOS/EOS into contiguous blocks; discard final incomplete block per split. Blocks shuffled each epoch. Documents can share a block, and long documents span blocks. Model's loss shifts labels internally once.
- Save initial random model and every 250 steps, plus final checkpoint. Each includes optimizer and RNG states; no automatic resume implemented in this spike. Same 64 fixed blocks from each split measure loss at every checkpoint. Six fixed greedy prose-completion prompts, 80 new tokens maximum, reveal evolution. These are not instruction-following/chat evaluations.
- Isolated Spark 2 container, 16 GiB memory cap, 8 CPUs, no network, no restart policy, no service port. Existing CUDA/PyTorch image reused. Clef and Spark 1 Basalt are not stopped or reconfigured; GPU contention is possible while training.
- Remote artifacts: `/home/kostadis/minimind-campaign-v1/run/`; source manifest `sources.json`; corpus `corpus.jsonl`. Model/data/runtime metadata, per-step metrics, evaluation JSON and checkpoint files retained.

Learning questions: Does held-out loss fall? When do recognizable names and grammatical prose appear? Does loss improve while text degenerates into copying or repetition? Accurate recall and cross-campaign reasoning require later, separately scored tests; decreasing loss alone does not establish them.

`prepare.py` creates the immutable input snapshot, `train.py` runs the experiment. Training is confined to the user's private Spark. No external tracking or uploads.
