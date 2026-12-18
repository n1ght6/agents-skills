# Symptom-led diagnosis
- NaN/Inf: reproduce first failing batch; check inputs/targets, first nonfinite output/loss/gradient, AMP scale and numerically sensitive exp/log/division. Compare FP32 on same batch; distinguish overflow from bad target. Do not merely lower LR without evidence.
- Loss stagnant: confirm optimizer sees intended trainable params, nonzero gradient, LR schedule, train/eval modes, targets/assignment; attempt tiny-set overfit if requested. Verify tiny-set success is sanity, not generalization.
- Validation degrades: verify metric/eval preprocessing/split; slice errors and compare train/val distribution before regularization advice.
- DDP hangs: record rank logs, world size, sampler, batch parity, collective order, timeout; isolate single GPU and minimal process group only under authorized compute. No kill other users' jobs.
- OOM: record peak allocated/reserved memory, shape, dtype, batch, activation lifetime and optimizer state. Diagnose before precision/checkpointing changes; check metric and speed after.
Use installed PyTorch docs/version, actual traceback and repeatable observations. Profiling belongs to performance-engineering. Bad: changing five knobs after a NaN; good: isolate first nonfinite tensor and add a finite-input regression check.
