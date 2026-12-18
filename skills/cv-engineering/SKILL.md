---
name: cv-engineering
description: "Computer vision engineering: image datasets, annotation, YOLO, OBB, detection, segmentation, matting, image transforms, CV model evaluation and inference. Includes computer vision / компьютерное зрение / разметка."
---
# cv-engineering

Stay responsible for the requested result. Handle routine tasks directly. For other tasks, read only the needed sibling `SKILL.md` (resolve its path from this skill directory) and relevant references. This is a file read, not a new agent. Use cross-domain method references without starting another owner. User scope, security rules and installed project versions override generic advice. Use cost-aware-delegation only when actual delegation pays off.

First inspect the actual image and annotation formats, coordinate conventions and installed model versions. Choose the reference that answers the current question:
- [Data and annotation](references/data.md): exact/near duplicates, grouped splits, suspect galleries, label noise.
- [Geometry](references/geometry.md): OBB, image transforms, masks and alpha. Run `scripts/audit_yolo_obb.py` only for confirmed normalized 4-corner YOLO OBB format.
- [Evaluation](references/evaluation.md): rotated IoU, errors, calibration, boundaries and slices.
- [Implementation and deployment](references/pipeline.md): shape/color/coordinate contracts, two-stage crop pipeline and latency.
- [Ecosystem adapters](references/tools.md): official CV tools, only if compatible.
For training failure, experimental design, general split quality or deployment read the corresponding `ml-engineering/references/*.md` directly; do not launch a second owner. For OBB/segmentation changes verify geometry on independently known cases and actual visual samples. Do not overwrite labels, start training or upload imagery merely to audit. Keep proposed edits separate from accepted ground truth.

**Example (illustrative):** If a flipped OBB looks wrong, read the geometry reference and use independent corner fixtures to check the transform. Do not change the model, launch training or rewrite labels to make the check pass. A review of mask quality may need overlays of actual images rather than a training experiment.

## Before work and at completion
Before substantive work, retrieve up to three matching verified records from an existing relevant, authorized lesson journal. Check scope and versions; skip unrelated journals.

At completion, check the requested result. Report PASS / FINDINGS / ERROR / INCONCLUSIVE / NOT RUN, coverage and limits; a successful command does not prove the whole result. Apply the checkpoint in sibling `engineering-lessons/SKILL.md` yourself. Save only useful evidence-backed observations or compact task outcomes in an existing authorized project journal. Never invent task history, pass off examples as observations, create a journal for trivial work or automatically change global rules.
