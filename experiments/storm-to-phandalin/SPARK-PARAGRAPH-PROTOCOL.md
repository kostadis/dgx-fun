# Spark full-context paragraph replay

Reuse the frozen production-paragraph request from `phandalin-production-paragraph-v1/request.json` without changing either system or user text. Single 94-word target plus the full reconstructed production context (~74,025 words). User authorized private Spark inference. Live discovery found Spark 1 `qwen3.8-flash-next-ninfer`, advertised 262144-token context; Spark 2's recorded Inkling endpoint at :8004 refused connection. Do not change services.

Run three sequential Qwen requests, thinking enabled through dgxlib's model registry, registered output-token budget, native chat template and default sampler. Preserve SSE events, usage, output, finish reason, latency and hashes. Require normal stop and nonempty final output. No truncation of inputs or output-based retries. This changes model/backend and native generation controls; Qwen's thinking toggle is not claimed equivalent to Sol's medium setting. Three samples are a pilot, not a reliability estimate. Repeated context may benefit from prefix caching, so separate first-token and total latency and report warm-run effects as possible.

Manually score the same two historical distinctions: component source versus repair site; escaping Margaster's repair claim versus unrestricted restoration/town freedom (including the separate magical lock). Record coaching and spelling as secondary checks. Preserve extra findings, especially challenges to played discovery events or approved aliases. Topic detection is not exact edit equivalence or overall accuracy. Compare with the one completed Sol medium production-paragraph response; do not claim repeated Sol reliability.

## User-requested thinking-off comparison

During the first thinking-on run, the user requested an additional no-thinking experiment. Run three further requests with identical content and output budget, changing only enable_thinking to false. Execute after the thinking-on series to avoid self-contention. Preserve both sets; report sample variability and latency separately.
