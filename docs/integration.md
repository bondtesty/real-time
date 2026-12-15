# Integration and evidence plan

1. Confirm the installed vLLM StreamingInput API using the native probe. Reference: https://vllm.ai/blog/2026-01-31-streaming-realtime and https://github.com/vllm-project/vllm/blob/main/vllm/v1/engine/async_llm.py. Record version, output IDs, input arrival times and cached-token metrics. Test 1, 8 and 32-token chunks. Do not infer cache semantics from request ID.
2. Reuse OpenRealtime if its protocol covers the target; Pipecat is a fallback, not an additional required layer.
3. Reuse Pi and desktop extensions after checking OS support. AmphionLive documents Pi integration. Do not add another tool runner unnecessarily.
4. Connect native sessions to image events after validating position handling and output commit rules. Audio is another event source. No model training.
5. Measure reaction latency p50/p95, stale-action rate, completion, input rate and GPU cost. Compare request-per-event, persistent sessions and chunk sizes. Log raw traces. Never label mock or HTTP request paths native duplex.
6. Profile before optimizing Python, IPC or kernels. Preserve sequence semantics. Test in a bounded sandbox before granting desktop permissions.
