#!/usr/bin/env bash
set -euo pipefail
QWEN4_IMAGE=sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2
if systemctl is-active --quiet ninfer-default.service || systemctl is-enabled --quiet ninfer-default.service; then
  echo "Disable and stop ninfer-default.service before starting Qwen4." >&2; exit 1
fi
awk '/MemAvailable:/ {if ($2 < 104857600) exit 1}' /proc/meminfo || { echo "Need at least 100 GiB available before startup" >&2; exit 1; }
MODEL_DIR=/home/kostadis/qwen4-trial/Qwen4-35B-A3B-FP8
[[ -f "$MODEL_DIR/config.json" ]]
if docker container inspect qwen4-default >/dev/null 2>&1; then
  echo 'Refusing to overwrite existing qwen4-default container' >&2
  exit 1
fi
docker run -d --name qwen4-default --restart no --gpus all --ipc=host \
 --memory 100g --memory-swap 100g --ulimit memlock=-1 --ulimit stack=67108864 \
 -p 192.168.1.147:8001:8000 -p 127.0.0.1:8001:8000 -v "$MODEL_DIR:/models/qwen4:ro" \
 -e VLLM_USE_RUST_FRONTEND=1 -e HF_HUB_OFFLINE=1 \
 "$QWEN4_IMAGE" /models/qwen4 --served-model-name qwen4-35b-a3b-fp8 \
 --trust-remote-code --host 0.0.0.0 --port 8000 --enable-prefix-caching --tensor-parallel-size 1 \
 --max-model-len "${QWEN4_MAX_LEN:-1048576}" --gpu-memory-utilization 0.62 --max-num-seqs 1 \
 --disable-flashinfer-autotune --kv-cache-dtype fp8 \
 --default-chat-template-kwargs '{"enable_thinking":false}' \
 --generation-config vllm --override-generation-config '{"temperature":0.7,"top_p":0.8,"top_k":20,"min_p":0.0,"presence_penalty":1.5,"repetition_penalty":1.0}' \
 --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4 \
 --speculative-config '{"method":"mtp","num_speculative_tokens":1,"index_share_for_mtp_iteration":true}' \
 --engram-config '{"disk_offload":true}'
