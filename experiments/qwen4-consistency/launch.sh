#!/usr/bin/env bash
set -euo pipefail
: "${QWEN4_IMAGE:?Set to the downloaded image digest}"
MODEL_DIR=/home/kostadis/qwen4-trial/Qwen4-35B-A3B-FP8
[[ -f "$MODEL_DIR/config.json" ]]
if docker container inspect qwen4-consistency >/dev/null 2>&1; then
  echo 'Refusing to overwrite existing qwen4-consistency container' >&2
  exit 1
fi
docker run -d --name qwen4-consistency --restart no --gpus all --ipc=host \
 --memory 100g --memory-swap 100g --ulimit memlock=-1 --ulimit stack=67108864 \
 -p 192.168.1.121:8005:8000 -v "$MODEL_DIR:/models/qwen4:ro" \
 -e VLLM_USE_RUST_FRONTEND=1 -e HF_HUB_OFFLINE=1 \
 "$QWEN4_IMAGE" /models/qwen4 --served-model-name qwen4-35b-a3b-fp8 \
 --trust-remote-code --host 0.0.0.0 --port 8000 --enable-prefix-caching --tensor-parallel-size 1 \
 --max-model-len "${QWEN4_MAX_LEN:-1048576}" --gpu-memory-utilization 0.62 --max-num-seqs 1 \
 --disable-flashinfer-autotune --kv-cache-dtype fp8 \
 --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4 \
 --speculative-config '{"method":"mtp","num_speculative_tokens":1,"index_share_for_mtp_iteration":true}' \
 --engram-config '{"disk_offload":true}'
