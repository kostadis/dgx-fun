# Spark 1 Qwen4 deployment

Verified replacement for NInfer on the existing `http://192.168.1.147:8001/v1` endpoint. Current live status is recorded in `../../current-setup.md`.

## Configuration

Official `Qwen/Qwen4-35B-A3B-FP8`, revision `4d35041fcd017a5608bd83bb65388757919d029c`, copied from the tested Spark 2 checkpoint. Runtime image ID `sha256:b20a53a612d55298b1c4fe27af64c9e41216928120adce6166129fbd0cfb56a2` (registry digest `sha256:63a160daa7b2c7eac713d2097c6d84d52d4ccf9a935788acdd610a563d39d286`). Docker save/load preserves the image ID, but may not preserve registry digest metadata.

`launch.sh` creates `qwen4-default`, with 1,048,576 total context, FP8 KV, disk-offloaded Engram, MTP1, one active sequence, prefix caching, GPU memory utilization .62, and a 100 GiB cgroup with no cgroup swap. It binds port 8001 on LAN and loopback. Official custom processor is enabled from the pinned checkpoint. Thinking defaults off at the server and dgxlib; requests can override it. Non-thinking sampler defaults match the earlier trial. Client model ID becomes `qwen4-35b-a3b-fp8`; discovery clients adapt automatically, hardcoded model IDs must change.

This preserves the tested one-sequence configuration rather than the previous NInfer eight-lane concurrency. Larger concurrency is not validated by this deployment.

## Cutover

1. Copy and verify checkpoint and runtime while NInfer remains available.
2. Run `sudo systemctl disable --now ninfer-default.service` on Spark 1. This must stop and disable its supervisor, not merely stop its Docker container.
3. Confirm the old container is stopped and available memory is at least 100 GiB.
4. Run `bash ~/qwen4-trial/launch-spark1.sh`.
5. Verify model discovery, default no-thinking, explicit thinking, structured output/tool calling, streaming and context allocation.
6. After verification, run `docker update --restart=unless-stopped qwen4-default` to persist the new default across host restarts. Verify a controlled container restart.

The initial launch uses no restart policy so failures can be inspected without a restart loop. The earlier NInfer service, container and weights remain available for rollback.

## Rollback

On Spark 1:

```sh
docker update --restart=no qwen4-default
docker stop qwen4-default
sudo systemctl enable --now ninfer-default.service
```

Wait for model discovery to return `qwen3.8-flash-next-ninfer` on :8001. Never start NInfer while Qwen4 is consuming memory. Keep the older `qwen38-flash` vLLM container stopped with restart disabled.

## Deployment verification (December 4, 2026)

All 55 model-file checksums matched; runtime image ID matched the tested Spark 2 image. NInfer is inactive/disabled and retained. Qwen4 is healthy on :8001 with `unless-stopped` restart policy, verified after a controlled restart. The host itself was not rebooted. Default no-thinking, explicit thinking, strict JSON schema and named tool calls passed. A post-restart streamed request used 28,335 input tokens, recovered 5/5 facts, and completed in 10.62 seconds (8.76 seconds to first content). Server usage matched preflight tokenization. Spark 2 Clef remains healthy. Exact requests/responses and final service configuration are in `evidence/`.

The sudo stop/disable step required the user's interactive authentication; the user completed it. No host privilege workaround was used. The previous service and model artifacts were preserved.
