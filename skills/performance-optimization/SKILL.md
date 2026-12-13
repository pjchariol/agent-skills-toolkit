---
name: performance-optimization
description: Investigate and improve software performance using measurements. Use for latency, throughput, memory, profiling, benchmarking, and validation of optimization proposals.
---

# Performance Optimization

Relate optimization to a measurable user or system objective. Identify the
metric, workload, target, and constraints such as memory or correctness.

## Establish a baseline

- Record the current implementation and the conditions under which the
  measurements were collected. Distinguish reported numbers, measurements
  taken during the task, and estimates.
- Use a representative workload and identify what the metric includes. For
  latency, distinguish queueing and service time when that affects the
  investigation. Check that throughput and errors remain comparable.
- Profile or instrument the relevant path to identify where the cost occurs.
  Treat suspected bottlenecks as hypotheses until evidence supports them.

Read [benchmark design](references/benchmark-design.md) when planning
comparative measurements, interpreting noisy results, or checking
load-dependent tradeoffs.

## Compare changes

1. Select one change that addresses the observed cost. State the expected
   improvement, possible tradeoffs, and the correctness checks that must
   still pass.
2. Compare baseline and candidate under equivalent inputs, load, runtime
   settings, and environment. Repeat measurements and account for warm-up
   and variance when they affect the result.
3. Report the observed change and any impact on the other constraints.
   If the results are noisy or inconclusive, state what further measurement
   would resolve the uncertainty.

When measurement is unavailable, provide a profiling or benchmark plan and
qualify any theoretical analysis. Follow the authorized scope for code or
environment changes.
