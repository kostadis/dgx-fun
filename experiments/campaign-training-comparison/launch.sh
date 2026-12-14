#!/usr/bin/env bash
# On Spark 2 after staging pinned weights, data and scripts.
set -euo pipefail
awk '/MemAvailable:/ {if ($2 < 33554432) exit 1}' /proc/meminfo
docker run -d --name campaign-qwen-comparison --restart no --gpus all \
 --network none --memory 24g --memory-swap 24g --cpus 8 --shm-size 1g \
 -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 \
 -v /home/kostadis/campaign-training-comparison-v1:/work -w /work \
 --entrypoint python3 sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2 \
 -u /work/run.py all
