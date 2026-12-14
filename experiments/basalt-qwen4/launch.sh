#!/usr/bin/env bash
set -euo pipefail
if [[ $(docker inspect qwen4-default --format '{{.State.Running}}') != false ]]; then
 echo 'Stop qwen4-default before starting Basalt' >&2; exit 1
fi
awk '/MemAvailable:/ {if ($2 < 104857600) exit 1}' /proc/meminfo
[[ $(sha256sum /home/kostadis/basalt-trial/Qwen4-35B-A3B-NVFP4.basalt | cut -d' ' -f1) == 82d6bdee6ec49ecf56ba38c55265d698d0954070ca8089c368820c14bfdd9371 ]]
docker run -d --name basalt-qwen4 --restart no --gpus all --ipc=host \
 --memory 100g --memory-swap 100g --ulimit memlock=-1 --ulimit stack=67108864 \
 -p 192.168.1.147:8005:8005 -v /home/kostadis/basalt-trial:/trial \
 --entrypoint bash sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2 \
 -lc 'cd /trial/basalt-v0.7.1-linux-arm64 && exec bin/basalt serve --config /trial/config.json --api-key-file /trial/api-key'
