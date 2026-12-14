# Basalt Qwen4 trial

User requested testing Basalt as an alternative to the deployed Qwen4 vLLM service. Run on Spark 1, retaining and restoring `qwen4-default`; Spark 2 Clef stays untouched. Preparation runs while vLLM is live. No campaign files or production client defaults change.

Pin Basalt v0.7.1 ARM64 release SHA256 `3107ab4d3bf323c0e22cd127d12a354bb54ff530709621ab65ec1f0b427a3dd9`, and jesdga/Qwen4-35B-A3B-Basalt revision `8d5b27684bcfd9c4950f443ac727a8802716aa4d`, pack SHA256 `82d6bdee6ec49ecf56ba38c55265d698d0954070ca8089c368820c14bfdd9371`.

Compare the complete practical configurations: current official FP8 vLLM/MTP1 versus Basalt NVFP4/int8/DFlash2. Model precision, drafting, KV format and runtime differ. This is not an isolated engine-only speed or accuracy comparison. Basalt uses 1,048,576 context, one active request, int8 KV, RAM n-gram lookup, explicit reserve for OS memory. Run in an isolated temporary container on :8005 with no restart policy and 100 GiB memory limit/no cgroup swap. Restore vLLM on :8001 afterwards.

Measure three fixed short requests (prose, Python code, structured output), each twice in order, at temperature zero, seed 604, 384 output-token cap, thinking disabled. Record full streaming events, request, latency to first token, total time, usage, completion length and finish. Capped output measures serving throughput only, not program correctness. Same requests run against both engines. Model-native tokenization may differ; compare content and actual usage, and distinguish wall throughput from generation throughput.

Then replay the full frozen production prompt/context/3,702-word Phandalin target three times on Basalt, with the same messages, 32,000 output allowance and no-thinking sampler used by the previous vLLM Qwen4 experiment. No retrieval, trimming, current-session transcript, scoring labels or selected retries. Manually score all twelve historical correction topics and three rejected topics, allowing explicitly qualified partial topic detection and noting protected alias/event errors. Compare with the already archived vLLM Qwen4 results; these are not randomized contemporary quality controls. Preserve incomplete trials as failures, not zero accuracy.

Validate API thinking suppression before scored calls, and perform a multi-position synthetic retrieval test to check long-context operation. Context capacity is not reasoning quality. Capture sampled host memory, startup logs, image/pack hashes and final restoration health. No deployment promotion is authorized by this experiment alone.
