# Realtime Interaction Lab

Can frozen pretrained LLM/VLM weights plus existing inference engines provide real-time multimodal interaction without additional training? Reuse, measure, then optimize. No claim of parity with Thinking Machines or OpenAI.

## Run the sandbox demo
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
