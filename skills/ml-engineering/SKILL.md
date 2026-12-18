---
name: ml-engineering
description: "Machine learning lifecycle: data validation, training, experiment design, model evaluation, PyTorch/classical ML, MLOps, model deployment. For image geometry/detection/segmentation primary tasks use cv-engineering."
---
# ml-engineering

Stay responsible for the requested result. Handle routine tasks directly. For other tasks, read only the needed sibling `SKILL.md` (resolve its path from this skill directory) and relevant references. This is a file read, not a new agent. Use cross-domain method references without starting another owner. User scope, security rules and installed project versions override generic advice. Use cost-aware-delegation only when actual delegation pays off.

Identify the framework version, task, data split, baseline, metric and evaluator, and compute constraints. Check whether the user asked for analysis or an actual run. If DVC, MLflow and Git already track the work, use those records instead of creating parallel registries. Read only the reference needed:
- [Data quality](references/data-quality.md): split leakage, label/feature integrity, class balance.
- [Experiments](references/experiments.md): hypotheses, controlled variables, run lineage, ablations.
- [Training diagnostics](references/training-debug.md): NaN, no learning, divergence, DDP, AMP.
- [Evaluation](references/evaluation.md): independent test, threshold/calibration, paired uncertainty.
- [Deployment](references/deployment.md): parity, quantization, latency, rollback; performance-engineering for profiling.
- [Tool adapters](references/tools.md): official ecosystem links; read only if relevant. HF-specific action uses hf-cli.
For CV geometry use the relevant reference in cv-engineering, not its owner pipeline. No automatic training, cloud jobs, data upload or dependency install. Do not infer experiment success from a single training log; preserve dataset version and exact evaluation protocol.

**Example (illustrative):** To assess a proposed loss change, compare with the baseline under the same split, initialization and evaluation protocol, or explicitly design a multi-factor ablation. If the candidate also uses different data, do not attribute the entire metric change to the loss.

## Before work and at completion
Before substantive work, retrieve up to three matching verified records from an existing relevant, authorized lesson journal. Check scope and versions; skip unrelated journals.

At completion, check the requested result. Report PASS / FINDINGS / ERROR / INCONCLUSIVE / NOT RUN, coverage and limits; a successful command does not prove the whole result. Apply the checkpoint in sibling `engineering-lessons/SKILL.md` yourself. Save only useful evidence-backed observations or compact task outcomes in an existing authorized project journal. Never invent task history, pass off examples as observations, create a journal for trivial work or automatically change global rules.
