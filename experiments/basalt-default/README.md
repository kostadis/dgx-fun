# Spark 1 Basalt default

Promotes the tested Basalt v0.7.1 ARM64 Qwen4 configuration to LAN and loopback port 8001. Served model ID: `qwen4-35b-a3b-basalt`. The existing private-LAN API access behavior is preserved (no required API key); Docker publishes only the Spark LAN address and loopback. No client-specific configuration was rewritten. Clients with hardcoded model IDs must use the new ID; discovery clients can select it automatically.

Configuration: native 1,048,576-token total context, one active request, thinking off by default with explicit override supported, int8 KV, NVFP4 model pack, DFlash2, n-gram table in RAM, dynamic vision, 16 GiB GPU reserve plus 8 GiB RAM reserve. Container memory limit 100 GiB, no cgroup swap. This is the same tested inference configuration; promotion changes the model alias, endpoint and access settings.

Artifacts stay under `~/basalt-trial` on Spark 1. `default-config.json` is the live config; `launch-default.sh` creates the container. The isolated Python environment and pinned runtime are retained. Model and runtime hashes, provenance and performance results are in [the trial](../basalt-qwen4/RESULTS.md).

After API validation, enable startup with `docker update --restart=unless-stopped basalt-default`. Docker restart policy handles process exits and host startup; a controlled container restart is verified, not a host reboot.

## Rollback

On Spark 1:

```sh
docker update --restart=no basalt-default
docker stop basalt-default
docker update --restart=unless-stopped qwen4-default
docker start qwen4-default
```

Wait for `qwen4-35b-a3b-fp8` to respond on :8001. Keep NInfer's system service disabled and all other model containers stopped. Do not start both engines together.

## Verified deployment

December 8, 2026: model discovery, default no-thinking, explicit thinking, strict JSON schema and named tool calls passed. After controlled restart, a 28,335-token streamed retrieval recovered 5/5 facts in 4.48 seconds with matching input usage. Basalt is running with `unless-stopped`; vLLM is stopped with restart `no`. Spark 2 Clef remains healthy. Evidence is retained in `evidence/`.
