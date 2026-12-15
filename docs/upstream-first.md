# Upstream-first executable routes

These routes were checked against upstream public documentation on 2026-12-15, not executed on GPU. Use separate environments for incompatible dependencies. Review licenses, dependencies and remote-code trust before installing. Bind local services to localhost where supported.

## A. Visual interaction baseline — use NVIDIA's UI directly

Source: https://github.com/NVIDIA-AI-IOT/live-vlm-webui/blob/main/README.md

```sh
pip install live-vlm-webui
live-vlm-webui
```

Open https://localhost:8090 and configure an existing supported VLM backend (vLLM, Ollama or compatible cloud API) according to the upstream guide. This is the preferred initial visual UI, not the custom demo. The upstream quickstart confirms webcam streaming and live analysis; verify other capture sources on the installed version. No native interleaving claim.

## B. Streaming video prefill — use the official vLLM-Omni client

Source: https://github.com/vllm-project/vllm-omni/blob/main/docs/serving/video_stream_api.md

```sh
python sync_upstreams.py vllm-omni
cd upstreams/vllm-omni
```

Install matching vLLM-Omni dependencies per its upstream installation guide. The documented server uses Qwen3-Omni-30B-A3B-Instruct and the qwen3_omni_moe.yaml deployment. This model may exceed local 5090 memory; do not assume it fits. The documented client command, once a compatible server is running:

```sh
python examples/online_serving/qwen3_omni/streaming_video_client.py \
  --url ws://localhost:8000/v1/video/chat/stream \
  --video /path/to/video.mp4 \
  --query "Describe what is happening in the video."
```

Use this client unchanged first. It demonstrates buffered video queries and incremental prefill, not arbitrary mid-decode visual injection.

## C. Interactive runtime — use OpenRealtime's own companion

Source: https://github.com/bojieli/OpenRealtime/

```sh
python sync_upstreams.py OpenRealtime
cd upstreams/OpenRealtime
go build -o openrealtime ./cmd/openrealtime
```

Follow its quickstart for provider credentials and local services before running the companion. Upstream documents Linux/Go 1.26+ for the default room and alternative local model composition. Video and computer use require capable deployments and negotiated extensions; do not assume the hosted binding exposes them.

Pipecat/LiveKit remain alternatives, not layers to add automatically. Pi and desktop extensions remain candidates for later tool integration, after actual API inspection.

## Acceptance

Record upstream commit or package version, model, backend, hardware, test command, observed capabilities and latency. Only after an upstream route runs successfully, identify the smallest missing adapter. The first research comparison is ordinary VLM request versus upstream streaming prefill versus verified frozen-model interleaving.
