# MiniMind continuation: six total epochs

Continue v1's final two-epoch checkpoint for four further epochs. This exploratory run retains the exact tokenizer, token arrays, document split, architecture, FP32 parameters/BF16 computation, batch size eight and 512-token window. Load model, AdamW optimizer and RNG states. New epoch shuffle seeds 606–609. Parent checksum recorded at startup. No new source data or external model weights.

New lower learning-rate schedule: 50-step warmup to 0.0001 then cosine decay to 0.00001 over 4,244 additional steps. This tests a continuation recipe; it is not a controlled comparison changing only training duration.

Save baseline and each epoch (six total epochs at the end), including optimizer/RNG state. Fixed 64-block train/validation evaluation remains identical to v1. At each evaluation, generate the same six prompts with (a) greedy argmax and (b) temperature 0.8, top-k 40 sampling with a dedicated per-prompt seed 1604 + prompt index. No repetition penalty; maximum 80 generated tokens. Sampling RNG is isolated from training. Compare both decoding methods at the parent checkpoint as well as after continued training.

Finite job: four more epochs or 90 minutes, checked between steps; final checkpoint adds overhead. Network disabled, 16 GiB memory cap, 8 CPUs, restart disabled. Existing services unchanged. Source `extend.py`; Spark 2 artifacts `/home/kostadis/minimind-campaign-v1/run-extended/`. Preserve v1 outputs. Treat invented statements and citation-like text as generated fiction, not canon.

## Retry after host reboot

The initial continuation was interrupted by a host reboot before completing its first additional epoch (container exit 255, OOMKilled=false; last printed step 880). Root cause of reboot not established. SSH recovered after reboot. The original two-epoch checkpoint is intact. A separate `minimind-campaign-extended-retry` container restarts the identical continuation schedule into `run-extended-retry`; original interrupted artifacts are preserved. Memory cap reduced to 8 GiB/no swap, with >=12 GiB available-memory preflight. Post-start available memory measured ~59 GiB. Output directory is selected by `MINIMIND_OUTPUT`; training/evaluation logic unchanged.
