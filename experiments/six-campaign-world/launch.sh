#!/usr/bin/env bash
set -euo pipefail
awk '/MemAvailable:/ {if ($2 < 33554432) exit 1}' /proc/meminfo
name="six-campaign-${1:-all}"
docker run -d --name "$name" --restart no --gpus all --network none \
 --memory 24g --memory-swap 24g --cpus 8 --shm-size 1g \
 -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 \
 -v /home/kostadis/six-campaign-world-v1:/work \
 -v /home/kostadis/campaign-training-comparison-v1/base:/work/base:ro \
 -w /work --entrypoint python3 \
 sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2 \
 -u /work/run.py "${1:-all}"
