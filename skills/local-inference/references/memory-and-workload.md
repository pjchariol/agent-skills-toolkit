# Check local memory and workload fit

## Build a memory estimate

Account for loaded weights, runtime buffers, context-dependent cache, and
concurrent sessions, using the actual format and runtime where known.
Keep downloaded size separate from resident memory and peak memory.
Identify whether weights, cache, or operations are placed on the CPU or
accelerator. Record estimates as assumptions until measured.

Measure a representative input and output length with the intended
concurrency. Check load time, time to first output, generation rate, and
peak memory as relevant. Separate cold and warm runs. Compare output quality
on a task that matters before choosing a lower precision setting for speed
or memory alone.

## Verify what remains local

Map where requests, model files, prompts, logs, and generated content go.
Check the runtime's actual listeners, caches, and configured integrations.
Use only approved changes and identify any feature that calls an external
service before relying on a local-only assumption.
