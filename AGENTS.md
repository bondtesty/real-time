# Working contract

This repository is an integration and measurement lab, not an alternative serving engine or agent framework.

- Prefer an upstream's existing executable, example, SDK, adapter or configuration, in that order. Search and inspect actual upstream interfaces before adding code.
- Choose one component per responsibility; do not stack redundant runtimes. No new capture, transport, scheduler, agent loop, KV manager or tool executor where a compatible upstream exists.
- Only write minimal glue for a demonstrated missing interface, with upstream version, reason and test. Prefer fixes upstream.
- Keep frozen model weights as the research default. Compare existing native duplex models separately from training-free experiments.
- Existing demo/ code is a reference baseline, not the product architecture. Do not expand it into a framework.
- Record exact upstream revisions, setup commands, actual run results and failures. Never equate streaming transport or prefix caching with native input/output interleaving.
- Profile before optimizing; distinguish mock, request-based, streaming-prefill and native duplex results.
