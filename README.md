# Realtime Interaction Lab

Can frozen pretrained LLM/VLM weights plus existing inference engines provide real-time multimodal interaction without additional training? Reuse, measure, then optimize. No claim of parity with Thinking Machines or OpenAI.

## Preferred route: reuse upstream executables

Start with [upstream-first setup](docs/upstream-first.md): NVIDIA Live VLM WebUI for visual interaction, official vLLM-Omni streaming video client for incremental prefill, and OpenRealtime's own companion for interaction orchestration. These are separate evaluation routes, not a mandatory stack. See [AGENTS.md](AGENTS.md) for the reuse-first development contract.

## Reference baseline only: sandbox demo
Python 3.10+, standard library only:
```sh
python demo/server.py
```
Open http://127.0.0.1:8765. Send an instruction and change the screen. The deterministic mock exercises observation handling and stale-action rejection. Only sandbox buttons can be highlighted; no desktop privileges.

For real vision inference, start a compatible vLLM/SGLang OpenAI-style VLM server, then:
```sh
python demo/server.py --endpoint http://127.0.0.1:8000/v1 --model YOUR_SERVED_MODEL
```
Optional VLLM_API_KEY. This is ordinary request-based inference, NOT native duplex. No GPU endpoint was available for validation.

## Reference baseline only: live vision demo (request-based)
Open http://127.0.0.1:8765/vision using the same server. Supports image upload, local video playback, browser screen sharing, and webcam capture. Choose 1/2/4 FPS, analyze a frame or start continuous analysis. The client bounds frame size, coalesces pending ticks, and rejects replies from cancelled capture sessions. No GPU required for mock; real inference needs a compatible vision endpoint. Screen/camera permission is explicit; use localhost or a secure browser context. Capture is local until analysis is requested; frames go to the configured inference endpoint. No real desktop actions or native duplex in this route.

## Native streaming probe
```sh
python demo/stream_probe.py --model Qwen/Qwen3-4B-Instruct-2507 --chunk 64 --delay 0.2
```
Requires a streaming-capable vLLM release, Transformers and GPU. Unexecuted integration probe; inspect installed API, output IDs, input timing and actual KV reuse. Separate from browser demo.

## Upstreams
See [catalog](upstreams.tsv). Candidate URLs require verification; rechecked means checked against public source in prior research, not executed. No third-party code is vendored.
```sh
python sync_upstreams.py
python sync_upstreams.py vllm OpenRealtime pipecat pi-agent-computer-use
python sync_upstreams.py --all
```
Additional leads: [LiveCue](https://mcg-nju.github.io/LiveCue/) and [pi-live-codex](https://pi.dev/packages/pi-live-codex).

See [integration plan](docs/integration.md).
```sh
python -m unittest discover -s tests -v
```
