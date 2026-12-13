# Design and interpret a benchmark

## Define the comparison before measuring

Record the baseline and candidate, input distributions and sizes, concurrency,
measurement boundary, correctness checks, and minimum meaningful improvement.
Keep the build mode, runtime, data, and dependency conditions equivalent, or
document differences and their likely effect. Distinguish cold-start behavior
from steady state when both matter.

Repeat runs and alternate the order of comparisons if the machine or workload
can drift. Warm up the runtime or caches for a steady-state measurement. Keep
unfavorable observations and explain any exclusions. Record sample size and
dispersion alongside the summary that fits the goal. Avoid strong claims about
tail percentiles when there are few samples.

## Find where the cost moved

Select the observation that could distinguish competing explanations. Break
down queueing and service time for latency, or inspect resource limits and
contention when throughput stops increasing. For an algorithm comparison,
vary input sizes or distributions and define the cost model before inferring
how the result scales.

Check correctness and relevant tradeoffs alongside the target metric. A cache
can change memory use or data freshness, and a faster request path can shift
work into a queue. Compare throughput and errors at equivalent load before
claiming a latency win.

When a measured difference is within ordinary run-to-run variation, record
it as inconclusive. State what extra observation would resolve it or whether
the measured objective already gives a reason to stop.
