---
name: performance-engineering
description: "Internal method for measured CPU/GPU, memory, throughput or latency problems; selected by engineering, ML, CV or frontend owner, or explicit request."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.

# performance-engineering

Run only the procedure the caller selected. Return the evidence, what remains unverified, and when to stop or escalate. Stay within the caller’s scope; do not select or start another owner.

Define target metric, input distribution, hardware/software and budget. Measure reproducible baseline (warmup, synchronization, repetitions and percentile distribution where needed). Profile to identify bottleneck: CPU, IO, allocation, GPU kernel or transfer. Choose smallest hypothesis-driven change. Re-run matched measurement and correctness checks. Report absolute and relative results, variability and unmeasured stages. Use project-supported profilers; see [tool map](references/tools.md). Do not install tools, benchmark unrelated models or run expensive workloads without request. Example: asynchronous CUDA forward time without synchronization is not end-to-end latency; synchronize appropriately or use CUDA events for GPU time and wall clock for the full path.
