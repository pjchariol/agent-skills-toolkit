---
name: local-inference
description: Plan or evaluate local model inference. Use to check hardware fit, runtime compatibility, privacy boundaries, and performance on representative workloads.
---

# Local Inference

Identify the machine, intended workload, context size, concurrency,
latency goal, and what data must remain local.

- Estimate model weights and runtime memory separately. Consider
  quantization, context-dependent cache, other processes, and available
  acceleration. Treat estimates as preliminary until measured.
- Compare runtimes and model formats using verified version, hardware,
  and license information. Separate likely compatibility from what has
  been tested on this environment.
- Start with a small representative workload. Measure load time, response
  latency, throughput, peak memory, and output usefulness as relevant.
  Compare settings under similar conditions and distinguish warm and cold runs.
- Check where inputs, outputs, telemetry, and caches go. If access is
  intended to remain local, verify the listening scope before connecting
  other clients. Install software or change settings within the approved scope.

Read [memory and workload fit](references/memory-and-workload.md) when
estimating capacity, diagnosing an unexpected memory limit, or comparing local
configurations.
