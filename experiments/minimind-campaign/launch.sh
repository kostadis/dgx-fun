#!/usr/bin/env bash
# Run on Spark 2 after copying the prepared /home/kostadis/minimind-campaign-v1 directory.
set -euo pipefail
[[ ! -e /home/kostadis/minimind-campaign-v1/run ]]
awk '/MemAvailable:/ {if ($2 < 20971520) exit 1}' /proc/meminfo
docker run -d --name minimind-campaign-v1 --restart no --gpus all \
 --network none --memory 16g --memory-swap 16g --cpus 8 --shm-size 1g \
 -e HF_HUB_OFFLINE=1 -e TRANSFORMERS_OFFLINE=1 \
 -v /home/kostadis/minimind-campaign-v1:/work -w /work \
 --entrypoint python3 sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2 \
 -u /work/train.py
