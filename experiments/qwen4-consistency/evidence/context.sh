#!/usr/bin/env bash
# Qwen4-35B-A3B-FP8 on one DGX Spark (GB10, 128 GB unified memory), day-0 vLLM image vllm/vllm-openai:qwen4.
#
# PROFILE: CONTEXT (recommended Spark default)
#   n-gram (Engram) table read from the SSD: --engram-config '{"disk_offload":true}'
#   boots at --gpu-memory-utilization 0.62; KV pool ~2.5M tokens at 0.62, 3,145,728 at 0.68
#   costs ~1.5% decode and ~40 ms TTFT on a ~9K-token prompt vs SPEED
# launch/speed.sh is this file with three lines changed: PROFILE, GPU_UTIL and ENGRAM_ARGS.
#
# Knobs (environment, or ~/qwen4/serve.env when run by the systemd unit):
#   HOST_IP     host address the API is published on (default 127.0.0.1 = this machine only)
#   PORT        host port (default 8000)
#   MODEL_DIR   local checkpoint directory (default $HOME/qwen4/Qwen4-35B-A3B-FP8)
#   SERVED      served model name (default qwen4-35b-a3b-fp8)
#   HF_REPO     repo named in the 'download it' hint (default Qwen/Qwen4-35B-A3B-FP8)
#   QWEN4_HOME  where memguard writes its logs (default $HOME/qwen4)
#   IMAGE       container image (default vllm/vllm-openai:qwen4)
#   CONTAINER   container name (default qwen4-vllm; the systemd unit stops this name)
#   GPU_UTIL    --gpu-memory-utilization. Stay at ~0.62-0.68: 0.75 froze the box (GB10 freezes, it does not OOM-kill)
#   MAX_LEN     --max-model-len (default 262144; 1M is untested)
#   MAX_SEQS    --max-num-seqs (default 8)
#   KV_DTYPE    --kv-cache-dtype (default fp8; nvfp4 fails on GB10 with the stock image)
#   MTP_N       MTP draft tokens (default 1; 0 = off; 3 is slower on GB10)
#   MEMGUARD    1 = run launch/memguard.sh next to the server (default 1)
#   DROP_CACHES 1 = drop the page cache before boot (default 1; needs passwordless sudo for tee, else skipped)
#   EXTRA_ARGS  extra vLLM arguments, appended as-is (word-split)
#   DRY_RUN     1 = print the docker command and exit
set -euo pipefail

PROFILE=context
GPU_UTIL="${GPU_UTIL:-0.62}"
ENGRAM_ARGS=(--engram-config '{"disk_offload":true}')

HOST_IP="${HOST_IP:-127.0.0.1}"
PORT="${PORT:-8000}"
MODEL_DIR="${MODEL_DIR:-$HOME/qwen4/Qwen4-35B-A3B-FP8}"
SERVED="${SERVED:-qwen4-35b-a3b-fp8}"
HF_REPO="${HF_REPO:-Qwen/Qwen4-35B-A3B-FP8}"
QWEN4_HOME="${QWEN4_HOME:-$HOME/qwen4}"
IMAGE="${IMAGE:-vllm/vllm-openai:qwen4}"
CONTAINER="${CONTAINER:-qwen4-vllm}"
MAX_LEN="${MAX_LEN:-262144}"
MAX_SEQS="${MAX_SEQS:-8}"
KV_DTYPE="${KV_DTYPE:-fp8}"
MTP_N="${MTP_N:-1}"
MEMGUARD="${MEMGUARD:-1}"
DROP_CACHES="${DROP_CACHES:-1}"
DRY_RUN="${DRY_RUN:-0}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

CMD=(docker run --rm --name "$CONTAINER"
  --gpus all --ipc=host --ulimit memlock=-1 --ulimit stack=67108864
  -p "${HOST_IP}:${PORT}:8000"
  -v "${MODEL_DIR}:/models/qwen4:ro"
  -e VLLM_USE_RUST_FRONTEND=1 -e HF_HUB_OFFLINE=1
  "$IMAGE" /models/qwen4
  --served-model-name "$SERVED"
  --host 0.0.0.0 --port 8000
  --trust-remote-code
  --enable-prefix-caching
  --tensor-parallel-size 1
  --max-model-len "$MAX_LEN"
  --gpu-memory-utilization "$GPU_UTIL"
  --max-num-seqs "$MAX_SEQS"
  --disable-flashinfer-autotune
  --kv-cache-dtype "$KV_DTYPE"
  --enable-auto-tool-choice --tool-call-parser qwen4
  --reasoning-parser qwen4)
if [ "$MTP_N" != "0" ]; then
  CMD+=(--speculative-config "{\"method\":\"mtp\",\"num_speculative_tokens\":${MTP_N},\"index_share_for_mtp_iteration\":true}")
fi
CMD+=(${ENGRAM_ARGS[@]+"${ENGRAM_ARGS[@]}"})
if [ "$KV_DTYPE" = "nvfp4" ]; then
  CMD+=(--attention-config.indexer_kv_dtype fp8)
fi
read -r -a EXTRA <<< "${EXTRA_ARGS:-}"
CMD+=(${EXTRA[@]+"${EXTRA[@]}"})

if [ "$DRY_RUN" = "1" ]; then
  echo "# profile: $PROFILE"
  printf '%q ' "${CMD[@]}"; echo
  exit 0
fi

if [ ! -f "$MODEL_DIR/config.json" ]; then
  echo "No checkpoint at $MODEL_DIR (set MODEL_DIR). Download: hf download $HF_REPO --local-dir $MODEL_DIR" >&2
  exit 1
fi
free_kb=$(df -Pk "$MODEL_DIR" | awk 'NR==2{print $4}')
if [ "${free_kb:-0}" -lt 10485760 ]; then
  echo "warning: less than 10 GB free on the checkpoint's disk" >&2
fi

docker rm -f "$CONTAINER" >/dev/null 2>&1 || true

if [ "$DROP_CACHES" = "1" ]; then
  sync
  echo 3 | sudo -n tee /proc/sys/vm/drop_caches >/dev/null 2>&1 \
    || echo "note: page cache not dropped (needs passwordless sudo for: tee /proc/sys/vm/drop_caches)" >&2
fi

MG_PID=""
cleanup() { if [ -n "$MG_PID" ]; then kill "$MG_PID" 2>/dev/null || true; fi; }
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
if [ "$MEMGUARD" = "1" ]; then
  QWEN4_HOME="$QWEN4_HOME" CONTAINER="$CONTAINER" "$SCRIPT_DIR/memguard.sh" &
  MG_PID=$!
fi

echo "[$PROFILE] serving on http://${HOST_IP}:${PORT}/v1 (model ${SERVED}), util ${GPU_UTIL}" >&2
"${CMD[@]}"
